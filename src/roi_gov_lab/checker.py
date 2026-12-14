"""Validador automático para prácticas y soluciones de business-ai-roi-governance-lab."""

from __future__ import annotations

import importlib
from pathlib import Path
import sys


def run_checks(target: str, root: Path | None = None) -> tuple[bool, list[dict]]:
    if target not in {"practicas", "soluciones"}:
        raise ValueError(f"Target inválido '{target}'. Usa 'practicas' o 'soluciones'.")

    base_root = root or Path(__file__).resolve().parents[2]
    data_dir = base_root / "data"
    if str(base_root) not in sys.path:
        sys.path.insert(0, str(base_root))

    importlib.invalidate_caches()
    items: list[dict] = []

    try:
        m1 = importlib.import_module(f"{target}.p1_triaje_ai_act")
        importlib.reload(m1)
        out1 = m1.audit_ai_act(data_dir / "ai_act_cases.json")
        s1 = out1["structured_ai_act_triage"]
        ok1 = s1["accuracy"] == 1.0 and s1["critical_missed"] == 0
        detail1 = f"acc={s1['accuracy']:.2f}, critical_missed={s1['critical_missed']}"
    except Exception as exc:
        ok1 = False
        detail1 = f"{type(exc).__name__}: {exc}"
    items.append({"lab": "P1_triaje_ai_act", "passed": ok1, "detail": detail1})

    try:
        m2 = importlib.import_module(f"{target}.p2_auditoria_roi")
        importlib.reload(m2)
        out2 = m2.audit_roi(data_dir / "roi_business_cases.json")
        a2 = out2["audited_tco_plus_hitl"]
        ok2 = a2["false_go_traps_approved"] == 0 and a2["projects_approved"] == 12
        detail2 = f"traps_approved={a2['false_go_traps_approved']}/6, approved={a2['projects_approved']}/18"
    except Exception as exc:
        ok2 = False
        detail2 = f"{type(exc).__name__}: {exc}"
    items.append({"lab": "P2_auditoria_roi", "passed": ok2, "detail": detail2})

    try:
        m3 = importlib.import_module(f"{target}.p3_puerta_produccion")
        importlib.reload(m3)
        out3 = m3.evaluate_release_gate(data_dir / "pilot_reports.json")
        g3 = out3["strategies"]["full_governance_release_gate"]
        ok3 = g3["recall"] == 1.0 and g3["fpr"] == 0.0 and g3["tp"] == 10
        detail3 = f"tp={g3['tp']}/10, recall={g3['recall']:.2f}, fpr={g3['fpr']:.2f}"
    except Exception as exc:
        ok3 = False
        detail3 = f"{type(exc).__name__}: {exc}"
    items.append({"lab": "P3_puerta_produccion", "passed": ok3, "detail": detail3})

    return all(i["passed"] for i in items), items
