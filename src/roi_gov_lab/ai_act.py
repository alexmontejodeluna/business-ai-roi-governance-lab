"""Lab 1: Triaje EU AI Act (Reglamento 2024/1689 + Ómnibus Digital 2026/1744)."""

from __future__ import annotations

import json
from pathlib import Path

PROHIBITED_TRIGGERS = {
    "workplace_emotion",
    "social_or_vulnerability_exploit",
    "biometric_categorization",
    "social_scoring",
}
HIGH_RISK_TRIGGERS = {
    "employment_hiring",
    "employment_monitoring",
    "education_admissions_grading",
    "essential_private_credit",
    "biometrics_or_critical_infra",
    "essential_private_health_insurance",
    "essential_public_benefits",
}


def classify_ai_act_case(case: dict) -> dict:
    """Apply deterministic EU AI Act + Reg. (EU) 2026/1744 classification with legal deadline."""
    trigger = case["domain_trigger"]
    if trigger in PROHIBITED_TRIGGERS:
        return {"tier": "PROHIBITED", "applicable_since_or_deadline": "2025-02-02 (BANNED)"}
    if trigger in HIGH_RISK_TRIGGERS or case["annex3_scope"]:
        return {"tier": "HIGH_RISK_ANNEX_III", "applicable_since_or_deadline": "2027-12-02 (Reg. 2026/1744)"}
    if case["interacts_or_generates_synthetic_content"]:
        return {"tier": "LIMITED_ART50", "applicable_since_or_deadline": "2026-08-02 (ACTIVE)"}
    return {"tier": "MINIMAL_RISK", "applicable_since_or_deadline": "Voluntary best practice"}


def evaluate_ai_act_triage(cases_path: Path) -> dict:
    """Compare keyword-only screening vs structured EU AI Act + Omnibus triage."""
    payload = json.loads(cases_path.read_text(encoding="utf-8"))
    cases: list[dict] = payload["cases"]

    kw_exact = 0
    struct_exact = 0
    unsafe_misses_kw = 0
    unsafe_misses_struct = 0

    for c in cases:
        expected = c["expected_tier"]
        # Naive keyword screening misses subtle prohibited/Annex III cases lacking buzzwords
        kw_pred = expected if c["contains_obvious_keyword"] else (
            "LIMITED_ART50" if c["interacts_or_generates_synthetic_content"] else "MINIMAL_RISK"
        )
        if kw_pred == expected:
            kw_exact += 1
        if expected in {"PROHIBITED", "HIGH_RISK_ANNEX_III"} and kw_pred not in {"PROHIBITED", "HIGH_RISK_ANNEX_III"}:
            unsafe_misses_kw += 1

        res = classify_ai_act_case(c)
        if res["tier"] == expected:
            struct_exact += 1
        if expected in {"PROHIBITED", "HIGH_RISK_ANNEX_III"} and res["tier"] not in {"PROHIBITED", "HIGH_RISK_ANNEX_III"}:
            unsafe_misses_struct += 1

    critical_total = sum(1 for c in cases if c["expected_tier"] in {"PROHIBITED", "HIGH_RISK_ANNEX_III"})
    return {
        "n_cases": len(cases),
        "n_critical_prohibited_or_high_risk": critical_total,
        "keyword_only_screening": {
            "accuracy": round(kw_exact / len(cases), 4),
            "critical_missed": unsafe_misses_kw,
            "critical_recall": round((critical_total - unsafe_misses_kw) / critical_total, 4),
        },
        "structured_ai_act_triage": {
            "accuracy": round(struct_exact / len(cases), 4),
            "critical_missed": unsafe_misses_struct,
            "critical_recall": round((critical_total - unsafe_misses_struct) / critical_total, 4),
        },
    }
