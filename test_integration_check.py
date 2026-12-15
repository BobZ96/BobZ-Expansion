"""Synthetic tests. No game or external project required."""
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from integration_check import check


class IntegrationCheck(unittest.TestCase):
    def test_names(self):
        for name in ("Gogosz Patch", "GOGOSZ_v2.1.exe", "Transfer Patch", "Transferpatch",
                     "TheBest", "the-best 2026", "TheBest Patch"):
            self.assertEqual(check(name, None, {})[0], 1, name)

    def test_unrelated(self):
        for name in ("BobZ Expansion", "FL Mod Studio", "The Best League", "Gogosz compatibility notes"):
            self.assertEqual(check(name, None, {})[0], 0, name)

    def test_synthetic_digest(self):
        digest = hashlib.sha256(b"synthetic example").hexdigest()
        self.assertEqual(check("", digest, {})[0], 2)
        self.assertEqual(check("Example", digest, {digest: "TheBest"}), (1, "TheBest"))

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "sample.dat"
            sample.write_bytes(b"synthetic example")
            for args, code in [(["--copy", sample], 2), (["--target", "Gogosz Patch"], 1),
                               (["--target", "Example"], 0), (["--sha256", "bad"], 2)]:
                result = subprocess.run([sys.executable, "-B", Path(__file__).with_name("integration_check.py"),
                                         *args], capture_output=True)
                self.assertEqual(result.returncode, code)
            self.assertEqual(sample.read_bytes(), b"synthetic example")


if __name__ == "__main__":
    unittest.main()
