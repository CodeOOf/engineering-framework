#!/usr/bin/env python3
"""Qualify this synthetic fixture with pinned native APIs; not a general model checker."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE / 'architecture/model'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree_hash(root):
    digest = hashlib.sha256()
    files = sorted(root.rglob('*'))
    for path in files:
        if path.is_symlink():
            raise ValueError('Symlink in pinned input')
        if path.is_file():
            digest.update(path.relative_to(root).as_posix().encode())
            digest.update(b'\0')
            digest.update(path.read_bytes())
            digest.update(b'\0')
    return digest.hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def run(argv, folder, timeout):
    """Retain child results and verify that this child's process group is gone."""
    folder.mkdir()
    started = time.monotonic()
    with (folder / 'stdout.log').open('w') as stdout, (folder / 'stderr.log').open('w') as stderr:
        child = subprocess.Popen([str(x) for x in argv], stdout=stdout, stderr=stderr,
                                 start_new_session=True)
        timed_out, interrupted = False, None
        try:
            child.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
        except BaseException as error:
            interrupted = error
        finally:
            try:
                os.killpg(child.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait(timeout=5)
            # A descendant may outlive the immediate child but still belongs to this owned group.
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
    try:
        os.killpg(child.pid, 0)
        cleared = False
    except ProcessLookupError:
        cleared = True
    result = {'argv': [str(x) for x in argv], 'exit': child.returncode,
              'timeout': timed_out, 'elapsedSeconds': round(time.monotonic() - started, 3),
              'pid': child.pid, 'processGroupCleared': cleared,
              'interrupted': type(interrupted).__name__ if interrupted else None}
    write_json(folder / 'command.json', result)
    if interrupted:
        raise interrupted
    if timed_out or not cleared:
        raise RuntimeError('Child incomplete or process group cleanup unverified')
    return result


def change(source, before, after):
    if source.count(before) != 1:
        raise ValueError('Mutation preimage must be unique')
    return source.replace(before, after)


def accept(name, expected, raw):
    diagnostics = raw['diagnostics']
    if expected == 1:
        wanted = [
            {'file': 'model/System.sysml', 'origin': 'fixture', 'severity': 'error',
             'code': 'org.eclipse.xtext.diagnostics.Diagnostic.Linking',
             'message': "Couldn't resolve reference to Type 'MissingResource'.", 'line': 12, 'column': 26},
            {'file': 'model/System.sysml', 'origin': 'fixture', 'severity': 'error',
             'code': 'validateOccurrenceUsageType_',
             'message': 'An occurrence, item or part must be typed by occurrence definitions.',
             'line': 12, 'column': 13}]
        if (raw['nativeStatus'] != 'rejected' or raw['semanticStatus'] != 'not_run_after_native_failure'
                or sorted(diagnostics, key=lambda d: d['code']) != sorted(wanted, key=lambda d: d['code'])):
            raise RuntimeError('Unresolved control differs from its exact native reference/type-loss signature')
    elif diagnostics or raw['nativeStatus'] != 'passed':
        raise RuntimeError('Expected native-valid fixture has unexpected native diagnostics')
    elif expected == 2:
        wanted = {'orphan': {'selected-root-path:Fixture::orphan'},
                  'wrong-binding': {'b-input-identity', 'reverse-impact-both-consumers'},
                  'duplicate-definition': {'authoritative-resource-definition'}}[name]
        actual = {f['criterion'] for f in raw['semanticFindings']}
        if actual != wanted or raw['semanticStatus'] != 'refused':
            raise RuntimeError('Semantic refusal differs from the exact intended failing criteria')
    elif raw['semanticStatus'] != 'passed' or not all(c['passed'] for c in raw['graph']['checks']):
        raise RuntimeError('Positive semantic checks did not all pass')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--toolchain', required=True, type=Path)
    parser.add_argument('--jdk', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path, help='new retained output directory')
    args = parser.parse_args()
    if sys.platform != 'linux':
        parser.error('Qualification runs in Linux only')
    for key in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS', 'JDK_JAVA_OPTIONS', 'JDK_JAVAC_OPTIONS'):
        if os.environ.get(key):
            parser.error(f'Unexpected ambient Java option: {key}')
    if '..' in args.output.parts:
        parser.error('Output traversal is not allowed')
    candidate = args.output.absolute()
    if candidate.exists() or any(p.is_symlink() for p in (candidate, *candidate.parents)):
        parser.error('Output must be new and have no symlinked ancestors')
    out = candidate.resolve()
    if out.is_relative_to(HERE) and not out.is_relative_to(HERE / 'artifacts'):
        parser.error('Keep output outside authored fixture inputs')
    pins = json.loads((HERE / 'runtime-pins.json').read_text())
    home = args.toolchain.resolve(strict=True)
    jdk = args.jdk.resolve(strict=True)
    jar = home / 'kernel.jar'
    libraries = home / 'sysml.library'
    java, javac = jdk / 'bin/java', jdk / 'bin/javac'
    sources = [HERE / 'qualify.py', HERE / 'ConnectivityProbe.java', HERE / 'runtime-pins.json',
               *sorted(ROOT.glob('*.sysml'))]
    if len(list(ROOT.glob('*.sysml'))) != 2 or any(p.is_symlink() for p in sources):
        parser.error('Expected exactly two regular native fixture sources')
    before = {p.relative_to(HERE).as_posix(): sha(p) for p in sources}

    def runtime():
        return {'jarSHA256': sha(jar), 'libraryTreeSHA256': tree_hash(libraries),
                'releaseMetadataSHA256': sha(home / 'release.json'),
                'javaSHA256': sha(java), 'javacSHA256': sha(javac),
                'libraryFileCount': len([p for p in libraries.rglob('*') if p.is_file()])}

    installed = runtime()
    if installed != {k: pins[k] for k in installed}:
        parser.error('Installed runtime differs from reviewed pins; no build or native run started')
    out.mkdir(parents=True)
    report = {'schema': 1, 'status': 'incomplete', 'sourceSHA256': before,
              'runtime': installed, 'cases': [], 'scope': 'synthetic static native connectivity'}
    try:
        classes, temp = out / 'classes', out / 'temp'
        classes.mkdir()
        temp.mkdir()
        compiled = run([javac, '-J-Xmx256m', '-encoding', 'UTF-8', '-cp', jar, '-d', classes,
                        HERE / 'ConnectivityProbe.java'], out / 'compile', 90)
        if compiled['exit']:
            raise RuntimeError('Native probe compilation failed')
        report['classSHA256'] = {p.relative_to(classes).as_posix(): sha(p)
                                 for p in sorted(classes.rglob('*.class'))}
        report['javaVersion'] = run([java, '-version'], out / 'java-version', 20)
        concepts = (ROOT / 'Concepts.sysml').read_text()
        system = (ROOT / 'System.sysml').read_text()
        wrong = change(system, 'part b : Consumer {\n                ref part :>> input = primary;',
                       'part b : Consumer {\n                ref part :>> input = spare;')
        copied = change(concepts, '    part def AlternativeResource;',
                        '    part def AlternativeResource;\n    part def CopiedResource;')
        duplicate = change(system, 'part spare : Resource;', 'part spare : CopiedResource;')
        missing = change(system, 'part spare : Resource;', 'part spare : MissingResource;')
        extra = change(system, '            part b : Consumer {',
                       '            part c : Consumer {\n                ref part :>> input = primary;\n'
                       '                ref part :>> peer = a;\n            }\n            part b : Consumer {')
        orphaned = change(system, '    private import Concepts::*;',
                          '    private import Concepts::*;\n    part orphan : Resource;')
        cases = [('baseline', concepts, system, 0, False, 2),
                 ('orphan', concepts, orphaned, 2, True, 2),
                 ('orphan-corrected', concepts, system, 0, False, 2),
                 ('wrong-binding', concepts, wrong, 2, False, 2),
                 ('wrong-binding-corrected', concepts, system, 0, False, 2),
                 ('duplicate-definition', copied, duplicate, 2, False, 2),
                 ('duplicate-corrected', concepts, system, 0, False, 2),
                 ('unresolved-reference', concepts, missing, 1, False, 2),
                 ('unresolved-corrected', concepts, system, 0, False, 2),
                 ('plural-layout', concepts, system, 0, False, 2),
                 ('extra-consumer', concepts, extra, 0, False, 3),
                 ('final', concepts, system, 0, False, 2)]
        for name, defs, body, expected, orphan, count in cases:
            case = out / name
            model = case / 'architecture' / ('models' if name == 'plural-layout' else 'model')
            model.mkdir(parents=True)
            (model / 'Concepts.sysml').write_text(defs)
            (model / 'System.sysml').write_text(body)
            hashes = {p.name: sha(p) for p in sorted(model.iterdir())}
            command = run([java, '-Xmx768m', '-XX:ActiveProcessorCount=2',
                           f'-Djava.io.tmpdir={temp}', '-cp', f'{classes}:{jar}',
                           'ConnectivityProbe', home, case / 'architecture', str(orphan).lower(),
                           str(count)], case / 'native', 180)
            raw = json.loads((case / 'native/stdout.log').read_text())
            item = {'name': name, 'expectedExit': expected, 'actualExit': command['exit'],
                    'sourceSHA256': hashes, 'reportSHA256': sha(case / 'native/stdout.log'),
                    'processGroupCleared': command['processGroupCleared'],
                    'nativeStatus': raw['nativeStatus'], 'semanticStatus': raw['semanticStatus'],
                    'diagnostics': raw['diagnostics'], 'semanticFindings': raw.get('semanticFindings', [])}
            report['cases'].append(item)
            write_json(out / 'result.json', report)
            if command['exit'] != expected:
                raise RuntimeError(f'{name}: unexpected native/semantic outcome')
            accept(name, expected, raw)
            if {p.name: sha(p) for p in model.iterdir()} != hashes:
                raise RuntimeError('Native run modified fixture bytes')
            print(f'{name}: expected exit {expected}, observed {command["exit"]}', flush=True)
        report['sourceUnchanged'] = before == {p.relative_to(HERE).as_posix(): sha(p) for p in sources}
        report['runtimeUnchanged'] = runtime() == installed
        if not report['sourceUnchanged'] or not report['runtimeUnchanged']:
            raise RuntimeError('Qualification inputs changed during run')
        report['status'] = 'passed'
    except BaseException as error:
        report['error'] = str(error)
        report['status'] = 'failed'
        raise
    finally:
        write_json(out / 'result.json', report)
    print(f'Passed {len(report["cases"])} scoped native fixture cases; retained {out}', flush=True)


if __name__ == '__main__':
    main()
