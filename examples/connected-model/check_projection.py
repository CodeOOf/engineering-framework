#!/usr/bin/env python3
"""Prove this fixture's native semantics survive a deliberately limited projection."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
SUMMARY = HERE.parents[1] / 'qualification/connected-model-v0.4.0/summary.json'
ROOT = 'Fixture::context::station'
INPUTS = {'ConnectivityProbe.java', 'qualify.py', 'runtime-pins.json',
          'architecture/model/Concepts.sysml', 'architecture/model/System.sysml'}
CHILDREN = {ROOT + '::' + name for name in ('a', 'b', 'adapter', 'primary', 'spare')}
WRONG = {'b-input-identity', 'reverse-impact-both-consumers'}
RUNTIME = {'jarSHA256', 'libraryTreeSHA256', 'releaseMetadataSHA256',
           'javaSHA256', 'javacSHA256', 'libraryFileCount'}
SVG_NS = 'http://www.w3.org/2000/svg'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def regular(path):
    path = Path(path).absolute()
    if '..' in path.parts or any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('Input traversal or symlink refused')
    if not path.is_file():
        raise ValueError('Missing regular qualification input')
    return path


def directory(path):
    path = Path(path).absolute()
    if '..' in path.parts or any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError('Input directory traversal or symlink refused')
    if not path.is_dir():
        raise ValueError('Missing qualification input directory')
    return path.resolve(strict=True)


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON key')
        result[key] = value
    return result


def read_json(path):
    return json.loads(regular(path).read_text(encoding='utf-8'), object_pairs_hook=unique)


def safe_output(path, protected):
    path = Path(path).absolute()
    if '..' in path.parts or any(p.is_symlink() for p in (path, *path.parents)) or path.exists():
        raise ValueError('Output must be new, without traversal or symlinked ancestors')
    result = path.resolve()
    if any(result.is_relative_to(Path(p).resolve()) for p in protected):
        raise ValueError('Output cannot be inside protected qualification inputs')
    return result


def canonical(rows):
    return sorted(json.dumps(row, sort_keys=True) for row in rows)


def criteria(rows):
    names = {row['criterion'] for row in rows}
    if len(names) != len(rows):
        raise ValueError('Duplicate semantic failure criterion')
    return names


def cases_by_name(rows):
    result = {row['name']: row for row in rows}
    if len(result) != len(rows):
        raise ValueError('Duplicate native suite case')
    return result


def suite_identity(suite, summary, pins):
    if (suite['status'] != 'passed' or suite.get('sourceUnchanged') is not True
            or suite.get('runtimeUnchanged') is not True):
        raise ValueError('Supplied native suite is incomplete or inputs changed')
    if suite['sourceSHA256'] != summary['inputSHA256']:
        raise ValueError('Supplied suite native source identity differs')
    expected_runtime = {name: pins[name] for name in RUNTIME}
    if (suite['runtime'] != expected_runtime
            or {name: summary['runtime'][name] for name in RUNTIME} != expected_runtime):
        raise ValueError('Supplied suite runtime identity differs')
    recorded, supplied = cases_by_name(summary['cases']), cases_by_name(suite['cases'])
    if supplied.keys() != recorded.keys():
        raise ValueError('Supplied native suite case inventory differs')
    for name, actual in supplied.items():
        expected = recorded[name]
        if (actual['expectedExit'] != expected['expectedExit']
                or actual['actualExit'] != expected['expectedExit']
                or actual.get('processGroupCleared') is not True
                or actual['sourceSHA256'] != expected['sourceSHA256']
                or actual['nativeStatus'] != expected['nativeStatus']
                or actual['semanticStatus'] != expected['semanticStatus']
                or canonical(actual['diagnostics']) != canonical(expected['diagnostics'])
                or criteria(actual['semanticFindings']) != criteria(expected['semanticFindings'])):
            raise ValueError('Supplied suite case outcome differs from the accepted signature')
    return recorded, supplied


def retained_outcome(report, expected):
    if (report['nativeStatus'] != expected['nativeStatus']
            or report['semanticStatus'] != expected['semanticStatus']
            or report['exitCode'] != expected['expectedExit']
            or canonical(report['diagnostics']) != canonical(expected['diagnostics'])
            or criteria(report['semanticFindings']) != criteria(expected['semanticFindings'])):
        raise ValueError('Native report differs from the accepted case result')
    if expected['expectedExit'] == 1:
        if report['semanticStatus'] != 'not_run_after_native_failure':
            raise ValueError('Connectivity ran after native failure')
    else:
        checks = report['graph']['checks']
        failed = [row for row in checks if not row['passed']]
        if not checks or criteria(failed) != criteria(expected['semanticFindings']):
            raise ValueError('Native semantic checks differ from the accepted failure set')


def inspect(report, name):
    expected_failures = set() if name == 'baseline' else WRONG
    graph = report['graph']
    if (report['nativeStatus'] != 'passed' or report['diagnostics']
            or report['semanticStatus'] != ('passed' if name == 'baseline' else 'refused')
            or report['exitCode'] != (0 if name == 'baseline' else 2)):
        raise ValueError('Unexpected native or semantic result')
    failed_rows = [c for c in graph['checks'] if not c['passed']]
    failed = {c['criterion'] for c in failed_rows}
    findings = {f['criterion'] for f in report['semanticFindings']}
    if (not graph['checks'] or failed != expected_failures or findings != expected_failures
            or len(failed_rows) != len(expected_failures)
            or len(report['semanticFindings']) != len(expected_failures)):
        raise ValueError('Unexpected semantic failure set')
    if graph['root'] != ROOT:
        raise ValueError('Unexpected projection subject')
    nodes = {node['identity']: node for node in graph['nodes']}
    if len(nodes) != len(graph['nodes']) or ROOT not in nodes:
        raise ValueError('Missing or duplicated native node identity')
    visible = [e for e in graph['relationships']
               if e['source'] == ROOT and e['relationship'] == 'composite-part']
    if len(visible) != 5 or {e['target'] for e in visible} != CHILDREN:
        raise ValueError('Unexpected native composition selection')
    for identity in CHILDREN:
        node = nodes[identity]
        if node['kind'] != 'PartUsage' or not node['composite'] or node['owner'] != ROOT:
            raise ValueError('Projection selection is not native owned part composition')
    omitted = [e for e in graph['relationships'] if e['relationship'] == 'FeatureValue:fixed-reference']
    bindings = {b['feature']: b for b in graph['bindings']}
    if len(omitted) != 6 or len(bindings) != 6 or len(graph['bindings']) != 6:
        raise ValueError('Expected all six unsupported native bindings')
    if {(e['source'], e['target']) for e in omitted} != {(b['feature'], b['target']) for b in bindings.values()}:
        raise ValueError('Omitted relationships do not match native binding evidence')
    if any(not b['fixedOwnedValue'] or not b['reference'] or b['composite']
           or b['expressionKind'] != 'FeatureReferenceExpression' for b in bindings.values()):
        raise ValueError('Unsupported native binding representation')
    target = ROOT + ('::primary' if name == 'baseline' else '::spare')
    if bindings[ROOT + '::b::input']['target'] != target:
        raise ValueError('Expected primary versus spare binding difference is absent')
    return {'subject': ROOT, 'nodes': [ROOT, *sorted(CHILDREN)],
            'visibleRelationships': sorted(visible, key=lambda e: e['target']),
            'unsupportedRelationships': sorted(omitted, key=lambda e: (e['source'], e['target'])),
            'bindings': bindings}


def render(projection):
    """Fixture-only structural picture. Binding edges are deliberately unsupported."""
    ET.register_namespace('', SVG_NS)
    svg = ET.Element(f'{{{SVG_NS}}}svg', {'viewBox': '0 0 1000 300', 'width': '1000', 'height': '300', 'role': 'img',
                                       'aria-labelledby': 'title description'})
    ET.SubElement(svg, 'title', {'id': 'title'}).text = 'Limited station structural projection'
    ET.SubElement(svg, 'desc', {'id': 'description'}).text = (
        'Only the root and its directly owned composite parts are shown. '
        'Six native reference-value bindings are unsupported and omitted. '
        'This synthetic projection is not a complete model or SysML graphical conformance claim.')
    ET.SubElement(svg, 'rect', {'width': '1000', 'height': '300', 'fill': '#ffffff'})
    def text(x, y, value, size='16'):
        ET.SubElement(svg, 'text', {'x': str(x), 'y': str(y), 'font-family': 'sans-serif',
                                  'font-size': size, 'fill': '#172b4d', 'text-anchor': 'middle'}).text = value
    text(500, 28, 'LIMITED structural projection — native composition only', '20')
    ET.SubElement(svg, 'rect', {'x': '360', 'y': '52', 'width': '280', 'height': '50',
                               'rx': '5', 'fill': '#e8eef7', 'stroke': '#334e68'})
    text(500, 84, 'station')
    for index, edge in enumerate(projection['visibleRelationships']):
        x = 30 + index * 195
        ET.SubElement(svg, 'path', {'d': f'M 500 102 V 132 H {x + 80} V 165',
                                  'fill': 'none', 'stroke': '#334e68',
                                  'data-relationship': edge['relationship'],
                                  'data-source': edge['source'], 'data-target': edge['target']})
        ET.SubElement(svg, 'rect', {'x': str(x), 'y': '165', 'width': '160', 'height': '55',
                                   'rx': '5', 'fill': '#f4f6f8', 'stroke': '#334e68'})
        text(x + 80, 199, edge['target'].rsplit('::', 1)[1])
    text(500, 255, 'Unsupported: six reference-value bindings. Retain the native model and semantic findings.')
    text(500, 280, 'An identical picture cannot establish identical binding correctness.', '14')
    return ET.tostring(svg, encoding='utf-8', xml_declaration=True) + b'\n'


def qualify(native_evidence, output, fixture=HERE, summary_path=SUMMARY):
    fixture, native_evidence = directory(fixture), directory(native_evidence)
    output = safe_output(output, [fixture, native_evidence, Path(summary_path).parent])
    summary_path = regular(summary_path)
    summary_bytes = summary_path.read_bytes()
    summary = json.loads(summary_bytes, object_pairs_hook=unique)
    if summary['status'] != 'passed' or not summary['sourceUnchanged'] or not summary['runtimeUnchanged']:
        raise ValueError('Native qualification is not a current recorded pass')
    if set(summary['inputSHA256']) != INPUTS:
        raise ValueError('Unexpected original native input selection')
    protected = {'qualification/summary.json': summary_path}
    expected_hashes = {'qualification/summary.json': hashlib.sha256(summary_bytes).hexdigest()}
    for name, expected in summary['inputSHA256'].items():
        path = regular(fixture / name)
        if sha(path) != expected:
            raise ValueError('Native source hash drift')
        protected['fixture/' + name] = path
        expected_hashes['fixture/' + name] = expected
    suite_path = regular(native_evidence / 'result.json')
    suite_bytes = suite_path.read_bytes()
    suite = json.loads(suite_bytes, object_pairs_hook=unique)
    pins = read_json(fixture / 'runtime-pins.json')
    records, supplied = suite_identity(suite, summary, pins)
    suite_sha = hashlib.sha256(suite_bytes).hexdigest()
    protected['evidence/result.json'] = suite_path
    expected_hashes['evidence/result.json'] = suite_sha
    projections, reports = {}, {}
    for name in records:
        entry, actual = records[name], supplied[name]
        path = regular(native_evidence / name / 'native/stdout.log')
        report_bytes = path.read_bytes()
        if hashlib.sha256(report_bytes).hexdigest() != actual['reportSHA256']:
            raise ValueError('Native report hash mismatch')
        report = json.loads(report_bytes, object_pairs_hook=unique)
        retained_outcome(report, entry)
        model_name = 'models' if name == 'plural-layout' else 'model'
        model = native_evidence / name / 'architecture' / model_name
        entries = list(model.iterdir())
        actual_files = {p.name for p in entries if p.is_file()}
        if actual_files != set(entry['sourceSHA256']) or len(entries) != len(actual_files):
            raise ValueError('Native case source inventory differs')
        for source, expected in entry['sourceSHA256'].items():
            source_path = regular(model / source)
            if sha(source_path) != expected:
                raise ValueError('Native case source hash drift')
            protected[f'evidence/{name}/{model_name}/{source}'] = source_path
            expected_hashes[f'evidence/{name}/{model_name}/{source}'] = expected
        protected[f'evidence/{name}/native/stdout.log'] = path
        expected_hashes[f'evidence/{name}/native/stdout.log'] = actual['reportSHA256']
        reports[name] = report
        if name in ('baseline', 'wrong-binding'):
            projections[name] = inspect(report, name)
    first, second = projections['baseline'], projections['wrong-binding']
    left, right = first['bindings'], second['bindings']
    different = {key for key in left.keys() | right.keys() if left.get(key) != right.get(key)}
    if different != {ROOT + '::b::input'}:
        raise ValueError('Native reports differ beyond the intended binding')
    before = {name: sha(path) for name, path in protected.items()}
    if before != expected_hashes:
        raise ValueError('Pinned input changed while loading evidence')
    pictures = {name: render(projection) for name, projection in projections.items()}
    if pictures['baseline'] != pictures['wrong-binding']:
        raise ValueError('Binding leaked into the deliberately limited structural picture')
    for picture in pictures.values():
        relationships = ET.fromstring(picture).iter()
        if {e.attrib['data-relationship'] for e in relationships if 'data-relationship' in e.attrib} != {'composite-part'}:
            raise ValueError('Unexpected relationship in limited presentation')
    output.mkdir(parents=True, exist_ok=False)
    for name, picture in pictures.items():
        with (output / (name + '.svg')).open('xb') as handle:
            handle.write(picture)
    after = {name: sha(path) for name, path in protected.items()}
    if before != after:
        raise ValueError('Native sources or evidence changed during projection')
    result = {'schema': 1, 'status': 'passed', 'scope': 'bounded synthetic presentation omission',
              'projectorSHA256': sha(Path(__file__)), 'sourceAndEvidenceUnchanged': True,
              'protectedInputSHA256': before, 'identicalLimitedPictures': True,
              'suppliedSuiteReportSHA256': suite_sha,
              'recordedSuiteReportSHA256': summary['suiteReportSHA256'],
              'nativeEvidenceKind': ('recorded-native-suite' if suite_sha == summary['suiteReportSHA256']
                                     else 'fresh-native-suite'),
              'priorRawReportHashesMatch': {name: supplied[name]['reportSHA256'] == records[name]['rawReportSHA256']
                                           for name in ('baseline', 'wrong-binding')},
              'svgSHA256': hashlib.sha256(pictures['baseline']).hexdigest(),
              'nativeOutcomes': {'baseline': 'passed', 'wrong-binding': 'semantic_refused'},
              'bindingDifference': {'feature': ROOT + '::b::input', 'baseline': ROOT + '::primary',
                                    'wrong-binding': ROOT + '::spare'},
              'supportedRelationshipKinds': ['composite-part'],
              'unsupportedRelationshipKinds': ['FeatureValue:fixed-reference'],
              'selection': 'Root and directly owned composite parts; other concerns stay in native evidence',
              'otherUnprojectedRelationshipKinds': sorted({e['relationship'] for name in projections
                  for e in reports[name]['graph']['relationships']} - {'composite-part', 'FeatureValue:fixed-reference'}),
              'unsupportedRelationships': {name: p['unsupportedRelationships'] for name, p in projections.items()},
              'limits': ['Fixture-only limited projection, not a general renderer or complete model',
                         'No particular product graphical capability or SysML graphical conformance claim',
                         'Native validation and semantic refusal remain authoritative; picture equality is insufficient']}
    (output / 'result.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native-evidence', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    if sys.platform != 'linux':
        parser.error('Qualification runs in Linux only')
    try:
        result = qualify(args.native_evidence, args.output)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f'projection: {error}\n')
    print('Passed limited projection check: identical pictures, distinct native binding verdicts.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
