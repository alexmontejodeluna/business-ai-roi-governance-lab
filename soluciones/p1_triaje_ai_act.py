"""Solución docente · Práctica 1."""

from __future__ import annotations

from pathlib import Path

from roi_gov_lab.ai_act import evaluate_ai_act_triage


def audit_ai_act(cases_path: Path) -> dict:
    return evaluate_ai_act_triage(cases_path)
