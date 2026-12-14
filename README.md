# Laboratorio de Gobernanza EU AI Act y Auditoría de ROI Real (`8 horas`)

[![tests](https://github.com/alexmontejodeluna/business-ai-roi-governance-lab/actions/workflows/tests.yml/badge.svg)](https://github.com/alexmontejodeluna/business-ai-roi-governance-lab/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Kit práctico de **8 horas (4 sesiones × 2 h)** para enseñar a responsables de proyectos de IA aplicada y alumnado de negocio cómo clasificar casos de IA bajo el **Reglamento (UE) 2024/1689 (*EU AI Act*)** actualizado con el **Ómnibus Digital sobre IA — Reglamento (UE) 2026/1744** (en vigor desde el 27 de julio de 2026), auditar **ROI real (TCO + HITL + retrabajo)** y exigir una puerta objetiva de paso a producción tras un piloto de 90 días.

![Resumen reproducible de gobernanza EU AI Act y ROI real](assets/roi_governance_overview.png)

> **Transparencia de datos:** el **100 %** de los casos (`24` propuestas EU AI Act, `18` proyectos de ROI y `20` informes de piloto) es sintético y determinista (`seed=20261215` vía `scripts/build_gov_fixtures.py`). Cero datos reales de organizaciones o alumnado.

---

## Marco normativo UE vigente aplicado (diciembre de 2026)

| Categoría | Referencia | Estado / Plazo verificado |
| --- | --- | --- |
| **Prácticas prohibidas** *(inferencia emocional laboral, scoring social, categorización biométrica sensible, explotación de vulnerabilidades)* | Art. 5 Reg. (UE) 2024/1689 | **Prohibido desde febrero de 2025** |
| **Transparencia** *(chatbots y contenido sintético)* | Art. 50 Reg. (UE) 2024/1689 | **En vigor desde agosto de 2026** |
| **Alto riesgo autónomo** *(empleo/RRHH, evaluación educativa, solvencia, biometría crítica)* | Anexo III + Reg. (UE) 2026/1744 | **Aplazado al 2 de diciembre de 2027** por el Ómnibus Digital |

---

## Resultados verificados (`results/metrics.json`)

| Laboratorio | Baseline ingenuo | Control de gobernanza | Métrica reproducible |
| --- | --- | --- | --- |
| **Lab 1 · Triaje EU AI Act (`24` casos, `14` críticos Art. 5/Anexo III)** | Filtrado por palabras clave | Triaje estructurado por ámbito y derechos | Exactitud: **62.5 % -> 100.0 %**; cobertura crítica: **35.71 %** (`9` críticos omitidos) **-> 100.0 %** (`0` omitidos) |
| **Lab 2 · Auditoría ROI (`18` casos, `6` trampas ROI neto `< 0`)** | Cálculo bruto `horas × tarifa` | Descuento de HITL, retrabajo, opex API y cambio | Aprueba **6/6 trampas (`100 %`) -> 0/6 (`0.0 %`)**; evita **134,881.79 €** de sobrestimación en proyectos con valor neto negativo (`736,392.00 €` bruto -> `405,685.61 €` neto auditado) |
| **Lab 3 · Puerta post-piloto (`20` pilotos, `10` bloqueables)** | Solo `accuracy >= 85 %` | Puerta conjunta (`accuracy`, `p95 <= 2.000 ms`, RGPD, registro HITL, presupuesto) | Bloqueo de fallos: **20.0 %** (`2/10`, `0.3333` F1) **-> 100.0 %** (`10/10`, `0.0 %` FPR, **1.000 F1**) |

---

## Limitaciones honestas

1. **Reglas didácticas, no dictamen jurídico:** el triaje del Lab 1 implementa un árbol determinista docente para enseñar criterios legales y plazos vigentes del Reglamento (UE) 2026/1744; no sustituye evaluación jurídica ni auditoría formal de conformidad.
2. **Supuestos sintéticos de costes:** los importes HITL, retrabajo y operación representan escenarios ilustrativos calibrados sobre procesos administrativos estándar para demostrar sensibilidad económica.

---

## Ejecución rápida y validación

```bash
python -m pip install -e ".[dev]"
python -m roi_gov_lab.cli verify-saved
python -m roi_gov_lab.cli check --target soluciones
python -m pytest -q
```

Documentación docente en [docs/guia_docente_roi_gobernanza_8h.md](docs/guia_docente_roi_gobernanza_8h.md) y criterios en [docs/rubrica_evaluacion.md](docs/rubrica_evaluacion.md).

## Licencia

MIT © 2026 Alejandro Montejo de Luna ([`LICENSE`](LICENSE)).
