"""Project runtime contract tests.

Run with: python checks/test_runtime_contract.py
"""
from __future__ import annotations

import importlib
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HYDRAULIC_TESTS = (
    ROOT / "checks" / "hidrolik_ag_testleri.py",
    ROOT / "checks" / "hidrolik_testleri.py",
)
REQUIRED_MODULES = ("cadquery", "OCP", "fluids", "numpy")


def test_runtime_dependencies_are_importable() -> None:
    missing = []
    for module_name in REQUIRED_MODULES:
        try:
            importlib.import_module(module_name)
        except Exception as exc:  # pragma: no cover - diagnostic path
            missing.append(f"{module_name}: {exc}")
    assert not missing, "Eksik runtime bağımlılıkları: " + "; ".join(missing)


def test_hydraulic_scripts_exit_zero_under_legacy_encoding() -> None:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "cp1254"
    env["PYTHONUTF8"] = "0"
    failures = []
    for script in HYDRAULIC_TESTS:
        completed = subprocess.run(
            [sys.executable, str(script)],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            encoding="cp1254",   # cocuk surec cp1254'e zorlaniyor; ust surecin yerel kodlamasina (Linux: UTF-8/ASCII) birakma
            timeout=180,
        )
        if completed.returncode != 0:
            failures.append(
                f"{script.name}: exit={completed.returncode}\n"
                f"stdout={completed.stdout[-1000:]}\n"
                f"stderr={completed.stderr[-1000:]}"
            )
    assert not failures, "Hidrolik test komutları başarısız:\n" + "\n".join(failures)


if __name__ == "__main__":
    test_runtime_dependencies_are_importable()
    test_hydraulic_scripts_exit_zero_under_legacy_encoding()
    print("Runtime sözleşmesi YEŞİL.")
