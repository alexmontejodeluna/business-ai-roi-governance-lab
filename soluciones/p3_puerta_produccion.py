"""Solución docente · Práctica 3."""

from __future__ import annotations

from pathlib import Path

from roi_gov_lab.pilot_gate import evaluate_pilot_release_gate


def evaluate_release_gate(pilots_path: Path) -> dict:
    return evaluate_pilot_release_gate(pilots_path)
