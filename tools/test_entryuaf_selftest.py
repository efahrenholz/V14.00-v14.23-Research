#!/usr/bin/env python3
"""Gate the concurrent AIO entry-UAF harness (exploit/native/entryuaf.js).

Two checks, following tools/test_probe_js_syntax.py's convention:

1. Parse-check the payload as a CLASSIC script. boot.js loads it through
   load_script(), so the browser treats it as a classic <script> -- top-level
   await and module syntax are rejected. `node --check` mirrors that.

2. Run tools/tests/entryuaf_selftest.js, the offline verification suite that
   evaluates entryuaf.js inside a vm with a fake stage + scripted fake kernel
   and dry-runs both race arms. Skipped when node is absent, exactly like the
   probe-syntax tests.

Neither check touches hardware: the whole point is that the harness is
verified on the build box, and the console bench only fires it.
"""

import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAYLOAD = ROOT / "exploit" / "native" / "entryuaf.js"
SELFTEST = ROOT / "tools" / "tests" / "entryuaf_selftest.js"

SUMMARY_RE = re.compile(r"== (\d+) passed, (\d+) failed ==")


@unittest.skipUnless(shutil.which("node"), "node not installed")
class EntryUafHarnessTests(unittest.TestCase):
    def test_payload_parses_as_a_classic_script(self):
        self.assertTrue(PAYLOAD.is_file(), PAYLOAD)
        result = subprocess.run(
            ["node", "--check", str(PAYLOAD)],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_selftest_passes(self):
        self.assertTrue(SELFTEST.is_file(), SELFTEST)
        result = subprocess.run(
            ["node", str(SELFTEST)],
            capture_output=True, text=True, timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + "\n" + result.stderr)
        match = SUMMARY_RE.search(result.stdout)
        self.assertIsNotNone(match, result.stdout[-400:])
        passed, failed = int(match.group(1)), int(match.group(2))
        self.assertEqual(failed, 0, result.stdout[-2000:])
        # A floor, not an exact count: catches a self-test that silently ran
        # nothing (e.g. an early throw before the assertions).
        self.assertGreaterEqual(passed, 40, result.stdout[-400:])


if __name__ == "__main__":
    unittest.main()