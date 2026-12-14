"""Pruebas del Lab 2: auditoría de ROI real (TCO + HITL + retrabajo)."""

from __future__ import annotations

from pathlib import Path

from roi_gov_lab.roi_audit import evaluate_roi_portfolio

ROOT = Path(__file__).resolve().parents[1]


def test_audited_roi_blocks_all_negative_hitl_traps() -> None:
    res = evaluate_roi_portfolio(ROOT / "data" / "roi_business_cases.json")
    assert res["n_projects"] == 18
    assert res["n_roi_traps"] == 6

    naive = res["naive_hours_times_rate"]
    audited = res["audited_tco_plus_hitl"]
    assert naive["false_go_traps_approved"] == 6
    assert audited["false_go_traps_approved"] == 0
    assert audited["projects_approved"] == 12
    assert res["trap_overstatement_eur"] > 0.0
