"""CLI reproducible para business-ai-roi-governance-lab."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from roi_gov_lab.ai_act import evaluate_ai_act_triage
from roi_gov_lab.charts import render_overview_chart
from roi_gov_lab.checker import run_checks
from roi_gov_lab.pilot_gate import evaluate_pilot_release_gate
from roi_gov_lab.roi_audit import evaluate_roi_portfolio

ROOT = Path(__file__).resolve().parents[2]
RESULTS_PATH = ROOT / "results" / "metrics.json"
CHART_PATH = ROOT / "assets" / "roi_governance_overview.png"


def compute_all_metrics(root: Path = ROOT) -> dict:
    d_dir = root / "data"
    return {
        "workshop": "Gobernanza EU AI Act y Auditoría de ROI Real en Empresas (8 horas)",
        "regulatory_baseline": [
            "Regulation (EU) 2024/1689 (EU AI Act)",
            "Regulation (EU) 2026/1744 (Digital Omnibus on AI, in force 27 Jul 2026)",
        ],
        "synthetic_disclaimer": "100% synthetic cases, pilot reports, and cost parameters (seed=20261215).",
        "lab1_ai_act": evaluate_ai_act_triage(d_dir / "ai_act_cases.json"),
        "lab2_roi": evaluate_roi_portfolio(d_dir / "roi_business_cases.json"),
        "lab3_pilot_gate": evaluate_pilot_release_gate(d_dir / "pilot_reports.json"),
    }


def cmd_build_fixtures(_: argparse.Namespace) -> int:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from scripts.build_gov_fixtures import build_all

    print(json.dumps(build_all(), indent=2, ensure_ascii=False))
    return 0


def cmd_run_benchmark(_: argparse.Namespace) -> int:
    metrics = compute_all_metrics(ROOT)
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    render_overview_chart(metrics, CHART_PATH)
    print(f"Saved metrics -> {RESULTS_PATH}")
    print(f"Saved chart   -> {CHART_PATH}")
    return 0


def cmd_verify_saved(_: argparse.Namespace) -> int:
    if not RESULTS_PATH.exists():
        print(f"Missing saved benchmark file: {RESULTS_PATH}", file=sys.stderr)
        return 1
    saved = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    fresh = compute_all_metrics(ROOT)
    if saved != fresh:
        print("MISMATCH between results/metrics.json and fresh execution!", file=sys.stderr)
        return 1
    print("OK: saved deterministic metrics match fresh execution 100%.")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    ok, items = run_checks(args.target, ROOT)
    passed = sum(1 for i in items if i["passed"])
    for item in items:
        print(f"[{'PASS' if item['passed'] else 'FAIL'}] {item['lab']}: {item['detail']}")
    print(f"Summary ({args.target}): {passed}/{len(items)} PASS")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="roi-gov-lab", description="EU AI Act & ROI Governance Lab CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build-fixtures")
    sub.add_parser("run-benchmark")
    sub.add_parser("verify-saved")
    p_chk = sub.add_parser("check")
    p_chk.add_argument("--target", choices=["practicas", "soluciones"], required=True)

    args = parser.parse_args(argv)
    if args.command == "build-fixtures":
        return cmd_build_fixtures(args)
    if args.command == "run-benchmark":
        return cmd_run_benchmark(args)
    if args.command == "verify-saved":
        return cmd_verify_saved(args)
    if args.command == "check":
        return cmd_check(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
