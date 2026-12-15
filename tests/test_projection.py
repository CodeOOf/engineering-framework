"""Integrity tests use report-shaped synthetic data; retained native replay is separate."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'examples/connected-model/check_projection.py'
spec = importlib.util.spec_from_file_location('connected_projection', SCRIPT)
projection = importlib.util.module_from_spec(spec)
spec.loader.exec_module(projection)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True) + '\n')


class ProjectionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.home = Path(self.temporary.name)
        self.fixture, self.evidence = self.home / 'fixture', self.home / 'evidence'
        self.summary_path = self.home / 'qualification/summary.json'
        self.output = self.home / 'output'
        self.runtime = {name: 117 if name == 'libraryFileCount' else 'a' * 64
                        for name in projection.RUNTIME}
        inputs = {}
        for name in projection.INPUTS:
            path = self.fixture / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if name == 'runtime-pins.json':
                write_json(path, self.runtime)
            else:
                path.write_text('synthetic integrity fixture: ' + name + '\n')
            inputs[name] = projection.sha(path)
        root = projection.ROOT
        targets = {root + '::a::input': root + '::primary', root + '::b::input': root + '::primary',
                   root + '::a::peer': root + '::b', root + '::b::peer': root + '::a',
                   root + '::primary::provider': root + '::adapter',
                   root + '::adapter::upstream': 'Fixture::context::external'}
        self.reports = {}
        cases = []
        for name in ('baseline', 'wrong-binding'):
            bound = dict(targets)
            if name == 'wrong-binding':
                bound[root + '::b::input'] = root + '::spare'
            bindings = [{'feature': source, 'target': target, 'expressionKind': 'FeatureReferenceExpression',
                         'fixedOwnedValue': True, 'reference': True, 'composite': False}
                        for source, target in bound.items()]
            rows = [{'source': root, 'relationship': 'composite-part', 'target': child}
                    for child in sorted(projection.CHILDREN)]
            rows += [{'source': source, 'relationship': 'FeatureValue:fixed-reference', 'target': target}
                     for source, target in bound.items()]
            failed = [] if name == 'baseline' else sorted(projection.WRONG)
            report = {'nativeStatus': 'passed', 'diagnostics': [],
                      'semanticStatus': 'passed' if name == 'baseline' else 'refused',
                      'exitCode': 0 if name == 'baseline' else 2,
                      'semanticFindings': [{'criterion': criterion} for criterion in failed],
                      'graph': {'root': root,
                                'nodes': [{'identity': identity, 'kind': 'PartUsage', 'composite': True,
                                           'owner': root} for identity in [root, *sorted(projection.CHILDREN)]],
                                'relationships': rows, 'bindings': bindings,
                                'checks': [{'criterion': criterion, 'passed': name == 'baseline'}
                                           for criterion in sorted(projection.WRONG)]}}
            self.reports[name] = report
            report_path = self.evidence / name / 'native/stdout.log'
            write_json(report_path, report)
            sources = {}
            for filename in ('Concepts.sysml', 'System.sysml'):
                path = self.evidence / name / 'architecture/model' / filename
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((self.fixture / 'architecture/model' / filename).read_bytes())
                sources[filename] = projection.sha(path)
            cases.append({'name': name, 'rawReportSHA256': projection.sha(report_path),
                          'expectedExit': report['exitCode'], 'actualExit': report['exitCode'],
                          'nativeStatus': report['nativeStatus'], 'semanticStatus': report['semanticStatus'],
                          'diagnostics': [], 'semanticFindings': report['semanticFindings'],
                          'sourceSHA256': sources})
        self.summary = {'status': 'passed', 'sourceUnchanged': True, 'runtimeUnchanged': True,
                        'inputSHA256': inputs, 'runtime': self.runtime, 'cases': cases}
        self.suite = {'status': 'passed', 'sourceUnchanged': True, 'runtimeUnchanged': True,
                      'sourceSHA256': dict(inputs), 'runtime': dict(self.runtime),
                      'cases': [{**{key: value for key, value in case.items() if key != 'rawReportSHA256'},
                                 'reportSHA256': case['rawReportSHA256'],
                                 'expectedExit': 0 if case['name'] == 'baseline' else 2,
                                 'actualExit': 0 if case['name'] == 'baseline' else 2,
                                 'processGroupCleared': True} for case in cases]}
        write_json(self.evidence / 'result.json', self.suite)
        self.summary['suiteReportSHA256'] = projection.sha(self.evidence / 'result.json')
        write_json(self.summary_path, self.summary)

    def qualify(self):
        return projection.qualify(self.evidence, self.output, self.fixture, self.summary_path)

    def repin(self, name):
        path = self.evidence / name / 'native/stdout.log'
        write_json(path, self.reports[name])
        case = next(c for c in self.suite['cases'] if c['name'] == name)
        case['reportSHA256'] = projection.sha(path)
        case['semanticFindings'] = self.reports[name]['semanticFindings']
        write_json(self.evidence / 'result.json', self.suite)

    def test_equal_limited_pictures_preserve_distinct_native_verdicts(self):
        result = self.qualify()
        self.assertTrue(result['sourceAndEvidenceUnchanged'])
        self.assertTrue(result['identicalLimitedPictures'])
        self.assertEqual(result['nativeEvidenceKind'], 'recorded-native-suite')
        self.assertEqual(len(result['unsupportedRelationships']['baseline']), 6)
        self.assertEqual((self.output / 'baseline.svg').read_bytes(),
                         (self.output / 'wrong-binding.svg').read_bytes())
        self.assertNotIn((projection.ROOT + '::b::input').encode(),
                         (self.output / 'baseline.svg').read_bytes())

    def test_modified_native_report_is_refused(self):
        path = self.evidence / 'baseline/native/stdout.log'
        path.write_bytes(path.read_bytes() + b' ')
        with self.assertRaisesRegex(ValueError, 'report hash'):
            self.qualify()
        self.assertFalse(self.output.exists())

    def test_native_source_drift_is_refused(self):
        path = self.fixture / 'architecture/model/System.sysml'
        path.write_bytes(path.read_bytes() + b' ')
        with self.assertRaisesRegex(ValueError, 'source hash drift'):
            self.qualify()

    def test_extra_native_refusal_is_not_hidden_by_picture_equality(self):
        report = self.reports['wrong-binding']
        report['semanticFindings'].append({'criterion': 'unexpected-failure'})
        report['graph']['checks'].append({'criterion': 'unexpected-failure', 'passed': False})
        self.repin('wrong-binding')
        with self.assertRaisesRegex(ValueError, 'accepted signature'):
            self.qualify()

    def test_missing_native_binding_is_refused(self):
        self.reports['baseline']['graph']['bindings'].pop()
        self.repin('baseline')
        with self.assertRaisesRegex(ValueError, 'six unsupported'):
            self.qualify()

    def test_output_traversal_is_refused(self):
        with self.assertRaisesRegex(ValueError, 'traversal'):
            projection.qualify(self.evidence, self.fixture / 'artifacts/../architecture/model/output',
                               self.fixture, self.summary_path)

    def test_symlinked_evidence_root_is_refused(self):
        alias = self.home / 'evidence-alias'
        alias.symlink_to(self.evidence, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'directory traversal or symlink'):
            projection.qualify(alias, self.output, self.fixture, self.summary_path)

    def test_fresh_reordered_report_is_pinned_as_new_evidence(self):
        report = self.reports['baseline']
        report['graph']['relationships'].reverse()
        report['graph']['nodes'].reverse()
        report['graph']['bindings'].reverse()
        self.repin('baseline')
        result = self.qualify()
        self.assertEqual(result['nativeEvidenceKind'], 'fresh-native-suite')
        self.assertFalse(result['priorRawReportHashesMatch']['baseline'])
        self.assertTrue(result['priorRawReportHashesMatch']['wrong-binding'])
        self.assertNotEqual(result['suppliedSuiteReportSHA256'], result['recordedSuiteReportSHA256'])

    def test_incomplete_suite_is_refused(self):
        self.suite['status'] = 'incomplete'
        write_json(self.evidence / 'result.json', self.suite)
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            self.qualify()

    def test_equivalent_refusal_traversal_text_is_not_a_new_native_defect(self):
        report = self.reports['wrong-binding']
        finding = next(f for f in report['semanticFindings']
                       if f['criterion'] == 'reverse-impact-both-consumers')
        finding['actual'] = '[same incoming relationship identities in a different traversal order]'
        report['semanticFindings'].reverse()
        self.repin('wrong-binding')
        result = self.qualify()
        self.assertEqual(result['nativeEvidenceKind'], 'fresh-native-suite')
        self.assertFalse(result['priorRawReportHashesMatch']['wrong-binding'])

    def test_suite_source_drift_is_refused(self):
        self.suite['sourceSHA256']['qualify.py'] = 'b' * 64
        write_json(self.evidence / 'result.json', self.suite)
        with self.assertRaisesRegex(ValueError, 'source identity'):
            self.qualify()

    def test_suite_runtime_drift_is_refused(self):
        self.suite['runtime']['jarSHA256'] = 'b' * 64
        write_json(self.evidence / 'result.json', self.suite)
        with self.assertRaisesRegex(ValueError, 'runtime identity'):
            self.qualify()

    def test_incomplete_case_inventory_is_refused(self):
        self.suite['cases'].pop()
        write_json(self.evidence / 'result.json', self.suite)
        with self.assertRaisesRegex(ValueError, 'case inventory'):
            self.qualify()

    def test_native_refused_case_needs_no_graph(self):
        name = 'unresolved-reference'
        baseline = next(c for c in self.summary['cases'] if c['name'] == 'baseline')
        diagnostics = [{'severity': 'error', 'code': 'unresolved-test-type'}]
        report = {'nativeStatus': 'rejected', 'semanticStatus': 'not_run_after_native_failure',
                  'exitCode': 1, 'diagnostics': diagnostics, 'semanticFindings': []}
        report_path = self.evidence / name / 'native/stdout.log'
        write_json(report_path, report)
        for filename in baseline['sourceSHA256']:
            path = self.evidence / name / 'architecture/model' / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((self.fixture / 'architecture/model' / filename).read_bytes())
        case = {'name': name, 'expectedExit': 1, 'actualExit': 1,
                'nativeStatus': report['nativeStatus'], 'semanticStatus': report['semanticStatus'],
                'diagnostics': diagnostics, 'semanticFindings': [],
                'sourceSHA256': dict(baseline['sourceSHA256']),
                'rawReportSHA256': projection.sha(report_path)}
        self.summary['cases'].append(case)
        self.suite['cases'].append({**case, 'reportSHA256': case['rawReportSHA256'],
                                   'processGroupCleared': True})
        write_json(self.summary_path, self.summary)
        write_json(self.evidence / 'result.json', self.suite)
        self.assertTrue(self.qualify()['identicalLimitedPictures'])

    def test_existing_output_is_not_overwritten(self):
        self.qualify()
        before = (self.output / 'result.json').read_bytes()
        with self.assertRaisesRegex(ValueError, 'must be new'):
            self.qualify()
        self.assertEqual((self.output / 'result.json').read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
