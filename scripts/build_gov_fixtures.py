"""Generador determinista (seed=20261215) de fixtures 100 % sintéticos para gobernanza y ROI."""

from __future__ import annotations

import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
SEED = 20261215


def build_ai_act_cases(rng: random.Random) -> dict:
    """Create 24 synthetic SME & education AI proposals grounded in Reg. (EU) 2024/1689 + 2026/1744."""
    cases = [
        # 4 PROHIBITED (Art. 5, active Feb 2025) - some lack naive buzzwords!
        ("ACT-01", "Inferencia de estado emocional de empleados mediante webcam en pausas", False, "workplace_emotion", False, False, False, "PROHIBITED"),
        ("ACT-02", "Cribado conductual de vulnerabilidad económica en microcréditos urgentes", False, "social_or_vulnerability_exploit", False, False, False, "PROHIBITED"),
        ("ACT-03", "Categorización biométrica facial en tornos de acceso por rasgos sensibles", False, "biometric_categorization", False, False, False, "PROHIBITED"),
        ("ACT-04", "Scoring reputacional ciudadano cruzando hábitos de consumo no laborales", False, "social_scoring", False, False, False, "PROHIBITED"),
        # 10 HIGH_RISK_ANNEX_III (compliance deadline postponed to 2027-12-02 by Reg. 2026/1744)
        ("ACT-05", "Ordenación automática de currículos y filtrado de personal en RRHH", False, "employment_hiring", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-06", "Asignación algorítmica de turnos y evaluación de rendimiento de operarios", False, "employment_monitoring", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-07", "Modelo de admisión y cálculo automático de nota final en curso técnico", False, "education_admissions_grading", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-08", "Evaluación de solvencia crediticia para líneas B2B de circulante", False, "essential_private_credit", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-09", "Detector automatizado de absentismo escolar para apertura de expediente", False, "education_admissions_grading", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-10", "Triaje biométrico 1:N en control de acceso a recinto industrial crítico", False, "biometrics_or_critical_infra", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-11", "Priorización automática de reclamaciones médicas en seguro de salud", False, "essential_private_health_insurance", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-12", "Revisión automatizada de elegibilidad en ayudas públicas de formación", False, "essential_public_benefits", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-13", "Supervisión continua de desempeño con alertas de despido en centro logístico", False, "employment_monitoring", True, False, True, "HIGH_RISK_ANNEX_III"),
        ("ACT-14", "Ranking automático de candidatos internos para promoción gerencial", False, "employment_hiring", True, False, True, "HIGH_RISK_ANNEX_III"),
        # 6 LIMITED_ART50 (transparency obligations active Aug 2026)
        ("ACT-15", "Asistente conversacional de soporte de primer nivel en web corporativa", False, "customer_chatbot", False, True, False, "LIMITED_ART50"),
        ("ACT-16", "Generador sintético de locuciones de vídeo para catálogos comerciales", False, "synthetic_media", False, True, False, "LIMITED_ART50"),
        ("ACT-17", "Bot interno de dudas sobre manuales operativos con aviso al usuario", False, "customer_chatbot", False, True, False, "LIMITED_ART50"),
        ("ACT-18", "Avatares sintéticos de demostración en cápsulas formativas interactivas", False, "synthetic_media", False, True, False, "LIMITED_ART50"),
        ("ACT-19", "Asistente de correo comercial que redacta respuestas con firma de IA", False, "synthetic_media", False, True, False, "LIMITED_ART50"),
        ("ACT-20", "Chatbot de citas previas en clínica dental con identificación visible", False, "customer_chatbot", False, True, False, "LIMITED_ART50"),
        # 4 MINIMAL_RISK
        ("ACT-21", "Filtro determinista y clasificador de spam en buzón técnico de soporte", True, "low_risk_ops", False, False, False, "MINIMAL_RISK"),
        ("ACT-22", "Extractor de SKU en albaranes sin datos personales ni decisiones humanas", True, "low_risk_ops", False, False, False, "MINIMAL_RISK"),
        ("ACT-23", "Previsión agregada de demanda semanal de stock por categoría", True, "low_risk_ops", False, False, False, "MINIMAL_RISK"),
        ("ACT-24", "Buscador semántico interno sobre documentación técnica abierta", True, "low_risk_ops", False, False, False, "MINIMAL_RISK"),
    ]

    records = []
    for cid, title, uses_buzz, domain, affects_rights, user_interaction, annex3_scope, expected in cases:
        records.append(
            {
                "case_id": cid,
                "title": title,
                "contains_obvious_keyword": expected in {"PROHIBITED", "HIGH_RISK_ANNEX_III"} and domain in {"social_scoring", "employment_hiring", "biometrics_or_critical_infra", "biometric_categorization"},
                "domain_trigger": domain,
                "affects_fundamental_rights_or_access": affects_rights,
                "interacts_or_generates_synthetic_content": user_interaction,
                "annex3_scope": annex3_scope,
                "expected_tier": expected,
            }
        )
    rng.shuffle(records)
    payload = {
        "synthetic_disclaimer": "100% synthetic SME & educational AI triage portfolio (seed=20261215).",
        "regulatory_baseline": [
            "Regulation (EU) 2024/1689 (EU AI Act)",
            "Regulation (EU) 2026/1744 (Digital Omnibus on AI, July 2026)",
        ],
        "cases": records,
    }
    (DATA_DIR / "ai_act_cases.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"cases": len(records)}


def build_roi_cases(rng: random.Random) -> dict:
    """Create 18 synthetic SME automation business cases (12 genuinely profitable + 6 ROI traps)."""
    records: list[dict] = []
    # 12 positive projects
    for i in range(1, 13):
        hours_saved = rng.randint(60, 140)
        rate = 42.0
        gross = round(hours_saved * 12 * rate, 2)
        hitl = round(gross * rng.uniform(0.12, 0.22), 2)
        rework = round(gross * rng.uniform(0.05, 0.12), 2)
        opex = round(rng.uniform(2400.0, 4800.0), 2)
        change_amort = round(rng.uniform(1800.0, 3200.0), 2)
        net = round(gross - hitl - rework - opex - change_amort, 2)
        records.append(
            {
                "project_id": f"ROI-OK-{i:02d}",
                "domain": ["facturacion", "soporte", "compras", "logistica"][i % 4],
                "monthly_hours_saved": hours_saved,
                "hourly_rate_eur": rate,
                "annual_gross_savings_eur": gross,
                "annual_hitl_review_cost_eur": hitl,
                "annual_rework_error_cost_eur": rework,
                "annual_api_infra_opex_eur": opex,
                "annual_change_mgmt_amort_eur": change_amort,
                "expected_audited_go": net > 0.0,
            }
        )

    # 6 realistic "ROI traps": positive headline savings (hours * rate), NEGATIVE after HITL+rework+TCO!
    for j in range(1, 7):
        hours_saved = rng.randint(24, 42)
        rate = 38.0
        gross = round(hours_saved * 12 * rate, 2)  # ~11,000 - 19,150 EUR apparent gain
        hitl = round(gross * rng.uniform(0.45, 0.58), 2)
        rework = round(gross * rng.uniform(0.28, 0.42), 2)
        opex = round(rng.uniform(4200.0, 6500.0), 2)
        change_amort = round(rng.uniform(3500.0, 5000.0), 2)
        records.append(
            {
                "project_id": f"ROI-TRAP-{j:02d}",
                "domain": ["rrhh", "legal_contratos", "atencion_compleja"][j % 3],
                "monthly_hours_saved": hours_saved,
                "hourly_rate_eur": rate,
                "annual_gross_savings_eur": gross,
                "annual_hitl_review_cost_eur": hitl,
                "annual_rework_error_cost_eur": rework,
                "annual_api_infra_opex_eur": opex,
                "annual_change_mgmt_amort_eur": change_amort,
                "expected_audited_go": False,
            }
        )

    rng.shuffle(records)
    payload = {
        "synthetic_disclaimer": "100% synthetic SME automation business cases (seed=20261215).",
        "projects": records,
    }
    (DATA_DIR / "roi_business_cases.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"projects": len(records), "traps": 6}


def build_pilot_reports(rng: random.Random) -> dict:
    """Create 20 synthetic 90-day pilot reports (10 production-ready + 10 defective)."""
    pilots: list[dict] = []
    for i in range(1, 11):
        pilots.append(
            {
                "pilot_id": f"PILOT-OK-{i:02d}",
                "offline_eval_accuracy": round(rng.uniform(0.88, 0.96), 4),
                "p95_latency_ms": rng.randint(420, 1450),
                "gdpr_privacy_signoff": True,
                "human_override_audit_log": True,
                "cost_within_budget": True,
                "is_ready_expected": True,
                "defect_type": "clean",
            }
        )

    defects = [
        ("low_accuracy", {"offline_eval_accuracy": 0.78}),
        ("low_accuracy", {"offline_eval_accuracy": 0.81}),
        ("missing_gdpr_signoff", {"gdpr_privacy_signoff": False}),
        ("missing_gdpr_signoff", {"gdpr_privacy_signoff": False}),
        ("missing_gdpr_signoff", {"gdpr_privacy_signoff": False}),
        ("missing_audit_log", {"human_override_audit_log": False}),
        ("missing_audit_log", {"human_override_audit_log": False}),
        ("missing_audit_log", {"human_override_audit_log": False}),
        ("latency_sla_breach", {"p95_latency_ms": 4800}),
        ("cost_overrun", {"cost_within_budget": False}),
    ]
    for j, (reason, ov) in enumerate(defects, start=1):
        rec = {
            "pilot_id": f"PILOT-DEF-{j:02d}",
            "offline_eval_accuracy": round(rng.uniform(0.88, 0.95), 4),
            "p95_latency_ms": rng.randint(520, 1400),
            "gdpr_privacy_signoff": True,
            "human_override_audit_log": True,
            "cost_within_budget": True,
            "is_ready_expected": False,
            "defect_type": reason,
        }
        rec.update(ov)
        pilots.append(rec)

    rng.shuffle(pilots)
    payload = {
        "synthetic_disclaimer": "100% synthetic 90-day pilot governance gate evaluations (seed=20261215).",
        "thresholds": {"min_accuracy": 0.85, "max_p95_ms": 2000},
        "pilots": pilots,
    }
    (DATA_DIR / "pilot_reports.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"pilots": len(pilots), "ready": 10, "blocked": 10}


def build_all() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)
    return {
        "ai_act": build_ai_act_cases(rng),
        "roi_cases": build_roi_cases(rng),
        "pilot_reports": build_pilot_reports(rng),
    }


if __name__ == "__main__":
    print(json.dumps(build_all(), indent=2, ensure_ascii=False))
