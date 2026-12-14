"""Visualización en PNG sobre fondo blanco de gobernanza EU AI Act y ROI real."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def render_overview_chart(metrics: dict, out_path: Path) -> Path:
    """Render 3-panel white-background summary PNG dynamically from metrics.json."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.9,
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(15.6, 5.2), dpi=300, facecolor="#ffffff")
    fig.subplots_adjust(top=0.80, bottom=0.19, left=0.055, right=0.975, wspace=0.28)

    # Panel 1: EU AI Act Risk Triage
    ax1 = axes[0]
    ax1.set_facecolor("#ffffff")
    a1 = metrics["lab1_ai_act"]
    labels1 = ["Palabras\nclave", "Triaje EU AI Act\n+ Ómnibus 2026"]
    acc1 = [a1["keyword_only_screening"]["accuracy"] * 100.0, a1["structured_ai_act_triage"]["accuracy"] * 100.0]
    crit1 = [a1["keyword_only_screening"]["critical_recall"] * 100.0, a1["structured_ai_act_triage"]["critical_recall"] * 100.0]
    x1 = np.arange(len(labels1))
    w1 = 0.34
    b1a = ax1.bar(x1 - w1 / 2, acc1, width=w1, label="Exactitud global (%)", color="#64748b", zorder=3)
    b1c = ax1.bar(x1 + w1 / 2, crit1, width=w1, label="Cobertura Art.5/Anexo III", color="#0f766e", zorder=3)
    ax1.set_xticks(x1)
    ax1.set_xticklabels(labels1, fontsize=9)
    ax1.set_ylim(0, 122)
    ax1.set_ylabel("Puntuación (%)", fontsize=9.2, fontweight="bold", color="#1e293b")
    ax1.set_title("Lab 1: Triaje EU AI Act (n=24)\n2024/1689 + Ómnibus 2026/1744", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.1)
    for bar, val in zip(b1a, acc1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#334155")
    for bar, val in zip(b1c, crit1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#115e59")

    # Panel 2: Naive ROI vs Audited TCO+HITL False-GO traps
    ax2 = axes[1]
    ax2.set_facecolor("#ffffff")
    r2 = metrics["lab2_roi"]
    labels2 = ["ROI ingenuo\n(horas × tarifa)", "ROI auditado\n(TCO + HITL + error)"]
    traps_rate = [r2["naive_hours_times_rate"]["trap_false_go_rate"] * 100.0, r2["audited_tco_plus_hitl"]["trap_false_go_rate"] * 100.0]
    bars2 = ax2.bar(labels2, traps_rate, color=["#dc2626", "#0f766e"], width=0.52, zorder=3)
    ax2.set_ylim(0, 120)
    ax2.set_ylabel("% de trampas ROI aprobadas", fontsize=9.2, fontweight="bold", color="#1e293b")
    ax2.set_title("Lab 2: Auditoría ROI (n=18, 6 trampas)\nEvita proyectos con valor neto < 0", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax2.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    for bar, val in zip(bars2, traps_rate):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color="#0f172a")

    # Panel 3: 90-day Pilot Release Gate
    ax3 = axes[2]
    ax3.set_facecolor("#ffffff")
    g3 = metrics["lab3_pilot_gate"]["strategies"]
    labels3 = ["Solo métrica\naccuracy >=85%", "Puerta completa\nRGPD + SLA + HITL"]
    rec3 = [g3["accuracy_only_gate"]["recall"] * 100.0, g3["full_governance_release_gate"]["recall"] * 100.0]
    f1_3 = [g3["accuracy_only_gate"]["f1"] * 100.0, g3["full_governance_release_gate"]["f1"] * 100.0]
    x3 = np.arange(len(labels3))
    w3 = 0.34
    b3r = ax3.bar(x3 - w3 / 2, rec3, width=w3, label="Bloqueo fallos (%)", color="#f59e0b", zorder=3)
    b3f = ax3.bar(x3 + w3 / 2, f1_3, width=w3, label="F1 (%)", color="#2563eb", zorder=3)
    ax3.set_xticks(x3)
    ax3.set_xticklabels(labels3, fontsize=9)
    ax3.set_ylim(0, 122)
    ax3.set_ylabel("Puntuación (%)", fontsize=9.2, fontweight="bold", color="#1e293b")
    ax3.set_title("Lab 3: Paso a producción (n=20)\n10 listos · 10 bloqueables", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax3.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    ax3.legend(loc="upper left", frameon=False, fontsize=8.3)
    for bar, val in zip(b3r, rec3):
        ax3.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#92400e")
    for bar, val in zip(b3f, f1_3):
        ax3.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1e3a8a")

    fig.suptitle(
        "Gobernanza EU AI Act (2024/1689 + Ómnibus 2026/1744) y ROI Real en Empresas · 100 % sintético",
        fontsize=11.8,
        fontweight="bold",
        color="#0f172a",
        y=0.955,
    )
    fig.text(
        0.5,
        0.03,
        f"Triaje crítico: {crit1[0]:.1f}% -> {crit1[1]:.1f}% | Trampas ROI bloqueadas: 6/6 (sobrestimación evitada {r2['trap_overstatement_eur']:,.0f} €) | Gate: 100% F1",
        ha="center",
        fontsize=8.5,
        color="#475569",
    )

    fig.savefig(out_path, dpi=300, facecolor="#ffffff")
    plt.close(fig)
    return out_path
