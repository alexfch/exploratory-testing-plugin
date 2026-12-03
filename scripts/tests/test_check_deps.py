import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_deps  # noqa: E402


class CheckDepsTest(unittest.TestCase):
    def test_reports_only_missing_packages(self):
        required = {"sys": "present", "no_such_module_here": "absent"}
        self.assertEqual(check_deps.missing_packages(required), ["absent"])

    def test_command_uses_the_running_python(self):
        text = check_deps.install_instructions(["pyyaml"], "/opt/my python/bin/python3", managed=False)
        self.assertIn("'/opt/my python/bin/python3' -m pip install pyyaml", text)

    def test_managed_python_gets_a_venv(self):
        text = check_deps.install_instructions(["pyyaml"], "/usr/bin/python3", managed=True)
        self.assertIn("-m venv", text)
        self.assertIn("pip install pyyaml jsonschema", text)  # a new venv needs all of them


if __name__ == "__main__":
    unittest.main()
