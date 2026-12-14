"""Lab 2: Auditoría de ROI real (TCO + HITL + retrabajo + cambio) frente a ROI ingenuo."""

from __future__ import annotations

import json
from pathlib import Path


def evaluate_roi_portfolio(cases_path: Path) -> dict:
    """Compare naive 'hours * hourly_rate' ROI vs full TCO+HITL audited net value on 18 cases."""
    payload = json.loads(cases_path.read_text(encoding="utf-8"))
    projects: list[dict] = payload["projects"]

    naive_approved = 0
    naive_false_go_traps = 0
    audited_approved = 0
    audited_false_go_traps = 0
    n_traps = 0
    naive_portfolio_eur = 0.0
    audited_portfolio_eur = 0.0
    trap_overstatement_eur = 0.0

    for p in projects:
        gross = float(p["annual_gross_savings_eur"])
        hitl = float(p["annual_hitl_review_cost_eur"])
        rework = float(p["annual_rework_error_cost_eur"])
        opex = float(p["annual_api_infra_opex_eur"])
        change = float(p["annual_change_mgmt_amort_eur"])
        net_audited = round(gross - hitl - rework - opex - change, 2)

        naive_go = gross > 0.0
        audited_go = net_audited > 0.0
        expected_go = bool(p["expected_audited_go"])

        if naive_go:
            naive_approved += 1
            naive_portfolio_eur += gross
        if audited_go:
            audited_approved += 1
            audited_portfolio_eur += net_audited

        if not expected_go:
            n_traps += 1
            if naive_go:
                naive_false_go_traps += 1
                trap_overstatement_eur += gross - net_audited
            if audited_go:
                audited_false_go_traps += 1

    return {
        "n_projects": len(projects),
        "n_profitable": len(projects) - n_traps,
        "n_roi_traps": n_traps,
        "naive_hours_times_rate": {
            "projects_approved": naive_approved,
            "false_go_traps_approved": naive_false_go_traps,
            "trap_false_go_rate": round(naive_false_go_traps / n_traps, 4),
            "apparent_annual_value_eur": round(naive_portfolio_eur, 2),
        },
        "audited_tco_plus_hitl": {
            "projects_approved": audited_approved,
            "false_go_traps_approved": audited_false_go_traps,
            "trap_false_go_rate": round(audited_false_go_traps / n_traps, 4),
            "audited_annual_net_value_eur": round(audited_portfolio_eur, 2),
        },
        "trap_overstatement_eur": round(trap_overstatement_eur, 2),
    }
