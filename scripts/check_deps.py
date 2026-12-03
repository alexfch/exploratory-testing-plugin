#!/usr/bin/env python3
"""Check that the Python packages the plugin's scripts need are installed. Standard library only.

Exit 0: all present. Exit 2: something is missing; the commands to install it are printed.
It never installs anything itself.
"""
import importlib
import os
import shlex
import sys
import sysconfig

# import name -> pip name
REQUIRED = {"yaml": "pyyaml", "jsonschema": "jsonschema"}
VENV = "~/.exploratory-testing-venv"


def missing_packages(required=REQUIRED):
    missing = []
    for module, package in required.items():
        try:
            importlib.import_module(module)
        except ImportError:
            missing.append(package)
    return missing


def externally_managed():
    """True when pip refuses to install into this Python (PEP 668)."""
    in_venv = sys.prefix != sys.base_prefix
    return not in_venv and os.path.exists(os.path.join(sysconfig.get_path("stdlib"), "EXTERNALLY-MANAGED"))


def install_instructions(packages, python, managed):
    names = " ".join(packages)
    if not managed:
        return f"Install with:\n  {shlex.quote(python)} -m pip install {names}"
    return (
        "This Python does not allow installing packages directly. Use a virtual environment:\n"
        f"  {shlex.quote(python)} -m venv {VENV}\n"
        f"  {VENV}/bin/python3 -m pip install {' '.join(REQUIRED.values())}\n"
        f"  source {VENV}/bin/activate\n"
        "Then start your agent from that same terminal, so that `python3` is the environment's Python."
    )


def main():
    missing = missing_packages()
    if not missing:
        print(f"OK: required Python packages are installed ({sys.executable})")
        return 0
    print(f"FAIL: missing Python packages: {', '.join(missing)} (checked {sys.executable})")
    print(install_instructions(missing, sys.executable, externally_managed()))
    return 2


if __name__ == "__main__":
    sys.exit(main())
