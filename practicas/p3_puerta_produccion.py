"""Práctica 3: Puerta de paso a producción post-piloto (precisión + RGPD + SLA + HITL)."""

from __future__ import annotations

from pathlib import Path


def evaluate_release_gate(pilots_path: Path) -> dict:
    """Bloquea pilotos que superan el 85 % de acierto pero incumplen RGPD, SLA o trazabilidad."""
    raise NotImplementedError("TODO: implementar evaluate_release_gate según docs/guia_docente_roi_gobernanza_8h.md")
