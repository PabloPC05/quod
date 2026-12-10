# PLAN.md — Hoja de ruta de Quod

## Objetivo
Construir un motor fiscal determinista del IRPF español en Catala 1.x, auditable artículo por artículo contra `legalize-es`, validado al céntimo frente a la AEAT y equipado con una capa de optimización fiscal sobre código compilado (C/Python).

## Fase 0 — Infraestructura y guardarraíles (actual)
- [x] Estructura del repo, `clerk.toml`, `AGENTS.md` (`CLAUDE.md`) y `docs/GLOSSARY.md`.
- [x] `scripts/check_repo.py` (cero huérfanos, cero declaraciones duplicadas).
- [x] Primer corte vertical: Art. 57 LIRPF (`Minimo_personal`) + tests de frontera.
- [ ] Instalar Catala 1.x en la `dev-machine` y validar `clerk typecheck && clerk test && clerk build`.
- [ ] Portar script ligero de descarga desde `legalize-es` (`scripts/fetch_norm.sh`, sin clonar el repo completo) y fijar `es/BOE-A-2006-20764.md` (LIRPF) y `es/BOE-A-2007-6820.md` (RIRPF) a commit + SHA-256 en `sources/MANIFEST.json`.

## Fase 1 — Corte vertical IRPF estatal (individual, rendimientos del trabajo)
- [ ] Arts. 17–20: Rendimientos del trabajo (íntegros, gastos deducibles, reducción art. 20).
- [ ] Art. 57: Mínimo del contribuyente (validar contra AEAT + devengo/fallecimiento).
- [ ] Arts. 48, 50, 63: Base imponible/liquidable general y escala general estatal.
- [ ] ≥5 *golden tests* completos de Renta WEB Open / Manual Práctico AEAT (validando casillas intermedias).
- [ ] Fuzzing `Hypothesis` (≥5.000 perfiles sin `ConflictError`) + testing diferencial vs. `lean-ley-espanola`.

## Fase 2 — Capa autonómica y excepciones cruzadas
- [ ] Arquitectura extensible estatal + autonómica sin duplicación.
- [ ] Comunidad piloto (Madrid o Galicia): escala, mínimos y deducciones clave (revisando vigencia por ejercicio frente al commit de `legalize-es`).

## Fase 3 — Motor de optimización fiscal (`engine/`)
Catala actúa exclusivamente como evaluador determinista puro ($f(x_{\text{fijo}}, u) \to \text{cuota}$). Toda la búsqueda se construye en `engine/` sobre el **backend C compilado por `clerk build`** para evaluar miles de escenarios en milisegundos.

### Arquitectura de módulos (`engine/`)
- `engine/bridge.py`: wrapper `ctypes`/`cffi` sobre la librería C generada por Catala.
- `engine/levers.py`: catálogo tipado de palancas fiscales (dominio, topes legales, coste de caja, incompatibilidades).
- `engine/solver.py`: motor de búsqueda en 3 niveles + restricción de liquidez.
- `engine/marginal.py`: detector de tipos marginales efectivos anómalos y precipicios de umbral.
- `engine/report.py`: informe *diff* auditable (`Baseline` vs. `Óptimo`) casilla por casilla con cita literal de artículos.

### Entregables de Fase 3
- [ ] **Puente de alto rendimiento (`bridge.py`):** invocar el backend C de Catala desde Python con coste de microsegundos por evaluación.
- [ ] **Nivel 1 — Optimización discreta exacta:** enumeración exhaustiva con poda para decisiones combinatorias (tributación individual vs. conjunta art. 82, reparto de mínimos por descendientes, compensación vs. diferimiento de pérdidas art. 49, exención por reinversión art. 38).
- [ ] **Nivel 2 — Optimización continua por tramos:** búsqueda en rejilla inyectando puntos de ruptura legales (tramos de escalas y umbrales de reducción/deducción) + refinamiento local (Brent/bisección) para planes de pensiones (art. 52), retribución flexible (art. 42.3), amortización hipoteca pre-2013, *tax-loss harvesting* y reparto nómina/dividendos en SL.
- [ ] **Optimización con presupuesto de caja (ROI fiscal):** maximizar el ahorro fiscal sujeto a `CosteCaja(u) <= liquidez_disponible`, devolviendo ranking de acciones por euro inmovilizado.
- [ ] **Detector de precipicios fiscales (`marginal.py`):** derivada numérica discreta $\Delta \text{Cuota} / \Delta \text{Renta}$ en $\pm 2.000\text{ €}$ para detectar tipos marginales efectivos > 60% y calcular la reducción exacta que evita la pérdida de deducciones/reducciones.
- [ ] **Nivel 3 — Optimización multi-ejercicio ($t \dots t+4$):** programación dinámica / ventana móvil para rescates de planes de pensiones y arrastre de bases negativas o deducciones pendientes.
- [ ] **Informe de trazabilidad (`report.py`):** comparativa `Baseline` vs. `Óptimo` con acción, fecha límite (31/12), impacto en caja, ahorro por casilla y artículos activados.
