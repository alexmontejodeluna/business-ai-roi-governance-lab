"""Pruebas del Lab 1: triaje EU AI Act + Ómnibus Digital (UE) 2026/1744."""

from __future__ import annotations

from pathlib import Path

from roi_gov_lab.ai_act import evaluate_ai_act_triage

ROOT = Path(__file__).resolve().parents[1]


def test_structured_triage_catches_all_prohibited_and_annex3_cases() -> None:
    res = evaluate_ai_act_triage(ROOT / "data" / "ai_act_cases.json")
    assert res["n_cases"] == 24
    assert res["n_critical_prohibited_or_high_risk"] == 14

    kw = res["keyword_only_screening"]
    st = res["structured_ai_act_triage"]
    assert kw["critical_missed"] > 0
    assert st["accuracy"] == 1.0
    assert st["critical_missed"] == 0
