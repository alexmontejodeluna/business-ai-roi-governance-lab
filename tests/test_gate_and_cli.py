"""Pruebas del Lab 3 (release gate), checker y CLI verify-saved."""

from __future__ import annotations

from pathlib import Path

from roi_gov_lab.checker import run_checks
from roi_gov_lab.cli import main

ROOT = Path(__file__).resolve().parents[1]


def test_checker_and_verify_saved() -> None:
    ok_sol, items_sol = run_checks("soluciones", ROOT)
    assert ok_sol is True
    assert all(i["passed"] for i in items_sol)

    ok_prac, items_prac = run_checks("practicas", ROOT)
    assert ok_prac is False
    assert all(not i["passed"] for i in items_prac)

    assert main(["verify-saved"]) == 0
