"""Linux runner safety tests; native semantic coverage uses the separate pinned suite."""
import copy
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import unittest

DRIVER = Path(__file__).resolve().parents[1] / 'examples/connected-model/qualify.py'
spec = importlib.util.spec_from_file_location('connectivity_qualification', DRIVER)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class ConnectivityRunnerTests(unittest.TestCase):
    def test_interruption_clears_owned_child(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / 'interrupted'
            previous = signal.getsignal(signal.SIGALRM)
            def interrupt(signum, frame):
                raise KeyboardInterrupt()
            signal.signal(signal.SIGALRM, interrupt)
            signal.setitimer(signal.ITIMER_REAL, 0.3)
            try:
                with self.assertRaises(KeyboardInterrupt):
                    runner.run([sys.executable, '-c', 'import time; time.sleep(20)'], output, 30)
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
                signal.signal(signal.SIGALRM, previous)
            result = json.loads((output / 'command.json').read_text())
            self.assertTrue(result['processGroupCleared'])
            self.assertEqual(result['interrupted'], 'KeyboardInterrupt')
            with self.assertRaises(ProcessLookupError):
                os.killpg(result['pid'], 0)

    def test_timeout_clears_owned_child(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / 'timed-out'
            with self.assertRaisesRegex(RuntimeError, 'incomplete'):
                runner.run([sys.executable, '-c', 'import time; time.sleep(20)'], output, 0.1)
            result = json.loads((output / 'command.json').read_text())
            self.assertTrue(result['timeout'])
            self.assertTrue(result['processGroupCleared'])

    def test_output_traversal_refused_before_runtime_access(self):
        target = DRIVER.parent / 'artifacts/../architecture/model/forbidden-output'
        result = subprocess.run([sys.executable, '-B', str(DRIVER), '--toolchain', '/unavailable',
                                 '--jdk', '/unavailable', '--output', str(target)],
                                capture_output=True, text=True, timeout=5)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Output traversal', result.stderr)
        self.assertFalse(target.exists())

    def test_unrelated_semantic_failure_is_not_accepted(self):
        raw = {'nativeStatus': 'passed', 'semanticStatus': 'refused', 'diagnostics': [],
               'semanticFindings': [{'criterion': 'authoritative-resource-definition'}]}
        runner.accept('duplicate-definition', 2, raw)
        changed = copy.deepcopy(raw)
        changed['semanticFindings'].append({'criterion': 'retained-peer-cycle'})
        with self.assertRaises(RuntimeError):
            runner.accept('duplicate-definition', 2, changed)

    def test_unexpected_native_warning_is_not_accepted(self):
        raw = {'nativeStatus': 'passed', 'semanticStatus': 'passed',
               'diagnostics': [{'severity': 'warning'}], 'graph': {'checks': []}}
        with self.assertRaises(RuntimeError):
            runner.accept('baseline', 0, raw)

    def test_unrelated_native_error_is_not_accepted(self):
        raw = {'nativeStatus': 'rejected', 'semanticStatus': 'not_run_after_native_failure',
               'diagnostics': [{'file': 'model/System.sysml', 'origin': 'fixture', 'severity': 'error',
                                'code': 'org.eclipse.xtext.diagnostics.Diagnostic.Linking',
                                'message': "Couldn't resolve reference to Type 'MissingResource'.",
                                'line': 12, 'column': 26},
                               {'file': 'model/System.sysml', 'origin': 'fixture', 'severity': 'error',
                                'code': 'validateOccurrenceUsageType_',
                                'message': 'An occurrence, item or part must be typed by occurrence definitions.',
                                'line': 12, 'column': 13}]}
        runner.accept('unresolved-reference', 1, raw)
        raw['diagnostics'].append({'severity': 'error', 'code': 'unrelated'})
        with self.assertRaises(RuntimeError):
            runner.accept('unresolved-reference', 1, raw)


if __name__ == '__main__':
    unittest.main()
