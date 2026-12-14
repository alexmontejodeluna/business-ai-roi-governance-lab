"""Solución docente · Práctica 2."""

from __future__ import annotations

from pathlib import Path

from roi_gov_lab.roi_audit import evaluate_roi_portfolio


def audit_roi(cases_path: Path) -> dict:
    return evaluate_roi_portfolio(cases_path)
