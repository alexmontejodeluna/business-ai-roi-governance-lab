"""Lab 3: Puerta de paso a producción post-piloto (precisión + RGPD + SLA + registro HITL)."""

from __future__ import annotations

import json
from pathlib import Path


def _score_blocker(y_block: list[bool], y_pred_block: list[bool]) -> dict:
    tp = sum(1 for t, p in zip(y_block, y_pred_block) if t and p)
    fp = sum(1 for t, p in zip(y_block, y_pred_block) if not t and p)
    fn = sum(1 for t, p in zip(y_block, y_pred_block) if t and not p)
    tn = sum(1 for t, p in zip(y_block, y_pred_block) if not t and not p)
    recall = round(tp / (tp + fn), 4) if (tp + fn) else 0.0
    precision = round(tp / (tp + fp), 4) if (tp + fp) else 0.0
    fpr = round(fp / (fp + tn), 4) if (fp + tn) else 0.0
    f1 = round((2 * precision * recall) / (precision + recall), 4) if (precision + recall) else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "recall": recall, "precision": precision, "fpr": fpr, "f1": f1}


def evaluate_pilot_release_gate(pilots_path: Path) -> dict:
    """Compare accuracy-only gate vs full governance release gate across 20 90-day pilots."""
    payload = json.loads(pilots_path.read_text(encoding="utf-8"))
    min_acc = float(payload["thresholds"]["min_accuracy"])
    max_p95 = int(payload["thresholds"]["max_p95_ms"])
    pilots: list[dict] = payload["pilots"]

    y_block = [not bool(p["is_ready_expected"]) for p in pilots]
    pred_acc_only: list[bool] = []
    pred_full_gate: list[bool] = []

    for p in pilots:
        acc_ok = float(p["offline_eval_accuracy"]) >= min_acc
        pred_acc_only.append(not acc_ok)

        full_ok = (
            acc_ok
            and int(p["p95_latency_ms"]) <= max_p95
            and bool(p["gdpr_privacy_signoff"])
            and bool(p["human_override_audit_log"])
            and bool(p["cost_within_budget"])
        )
        pred_full_gate.append(not full_ok)

    return {
        "n_pilots": len(pilots),
        "n_production_ready": sum(1 for b in y_block if not b),
        "n_should_block": sum(1 for b in y_block if b),
        "strategies": {
            "accuracy_only_gate": _score_blocker(y_block, pred_acc_only),
            "full_governance_release_gate": _score_blocker(y_block, pred_full_gate),
        },
    }
