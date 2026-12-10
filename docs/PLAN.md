# PLAN.md — Hoja de ruta, orden de conversión y protocolo de agentes de Quod

## 1. Principio de alcance: qué entra en Quod (Catala) y qué NO

Catala es un motor de reglas computacionales con *default logic*, no un formalizador de principios constitucionales ni derecho orgánico.

- **Entra en Quod (Catala):** normas tributarias con base imponible, reducciones, escalas, deducciones, cuotas, límites, recargos, plazos o sanciones calculables (IRPF, Autónomos/RETA, IS, IVA, IP/ITSGF, ISD/ITPAJD, núcleo calculable de LGT).
- **Se queda fuera (permanece en `lean-ley-espanola`):** Constitución Española, Ley General Presupuestaria, Tribunal de Cuentas, Patrimonio de las AAPP, subvenciones no fiscales y artículos puramente programáticos u orgánicos (que en `docs/COVERAGE.md` se marcan como `no_computacional` con motivo).

---

## 2. Orden de conversión de la legislación tributaria y de Hacienda

El orden combina **dependencias técnicas** (de abajo arriba, evitando duplicar tipos) con **valor comercial para asesorías** (llegar a un producto vendible en Oleada 3 antes de cubrir todo el sistema tributario).

### Oleada 0 — Cimientos inmutables (BLOQUEANTE · 1 solo agente, sin paralelismo)
Nadie lanza flotas en paralelo hasta cerrar estos puntos:
- [x] Estructura del repo, `clerk.toml`, `AGENTS.md` (`CLAUDE.md`) y `docs/GLOSSARY.md`.
- [x] `scripts/check_repo.py` (cero módulos huérfanos, cero declaraciones duplicadas).
- [x] Primer módulo de referencia: Art. 57 LIRPF (`Minimo_personal`) + tests de frontera.
- [x] Instalar Catala 1.x (1.3.2 vía `nix develop`) y validar `clerk typecheck && clerk test && clerk build`.
- [x] Portar `scripts/fetch_norm.sh` (patrón `traer_norma.sh` desde `legalize-es`, sin clonar los 3,8 GB) y fijar `es/7f/BOE-A-2006-20764.md` (LIRPF) y `es/34/BOE-A-2007-6820.md` (RIRPF) con commit y SHA-256 en `sources/MANIFEST.json`.
- [x] Congelar `src/core/fiscal_types.catala_en.md` (fechas de devengo, redondeos oficiales, enumeraciones base) para no repetir las duplicaciones de v1.
  - ⚠️ La versión fijada de `legalize-es` incorpora reformas con efectos 1-1-2027 (arts. 24, 85, 101.11 y DA 61.ª LIRPF; arts. 85, 109.2, 110.5 y DT 22.ª RIRPF): antes de modelarlos, verificar la redacción vigente a 31-12-2026 (ver `sources/README.md`).

### Oleada 1 — Núcleo LIRPF Estatal + RIRPF + Modelo 100
Se construye en 5 sub-bloques ordenados por dependencia de cálculo:

1. **1A · Corte vertical MVP (1 agente):**
   - [ ] Rendimientos del trabajo (arts. 17–20 LIRPF).
   - [ ] Base imponible/liquidable general (arts. 48, 50) + Mínimo del contribuyente (art. 57 completo, incluido devengo/fallecimiento arts. 12–13).
   - [ ] Escala general estatal (art. 63).
   - [ ] ≥5 *golden tests* completos de Renta WEB Open / Manual Práctico AEAT + testing diferencial contra `lean-ley-espanola`.
2. **1B · Resto de fuentes de renta (paralelizable: hasta 4 agentes en worktrees):**
   - [ ] Capital mobiliario e inmobiliario (arts. 21–26 LIRPF).
   - [ ] Actividades económicas: estimación directa normal/simplificada y objetiva (arts. 27–32 + RIRPF).
   - [ ] Ganancias y pérdidas patrimoniales, reinversión vivienda habitual e imputaciones (arts. 33–43; **una sola fuente canónica para art. 38.1**).
   - [ ] Integración y compensación de rentas general y ahorro (arts. 45–49).
3. **1C · Cierre de liquidación estatal (paralelizable tras 1B):**
   - [ ] Reducciones de base imponible: previsión social y tributación conjunta (arts. 51–55, 82–84).
   - [ ] Mínimos por descendientes, ascendientes y discapacidad (arts. 58–61).
   - [ ] Cuota íntegra y líquida estatal, deducciones estatales, maternidad y familia numerosa (arts. 62–70, 81, 81 bis).
   - [ ] Retenciones, pagos a cuenta y cuota diferencial (arts. 79–80, 99–101 + RIRPF).
4. **1D · Regímenes especiales de alto valor comercial (paralelizable tras 1C):**
   - [ ] Régimen especial de impatriados — **Ley Beckham** (art. 93 LIRPF + arts. 113–120 RIRPF).
   - [ ] Transparencia fiscal internacional y derechos de imagen (arts. 91–92).
5. **1E · Mapeo oficial Modelo 100 (1 agente integrador):**
   - [ ] `scope Modelo100` mapeando salidas de Catala a números de casilla oficiales de la AEAT.
   - [ ] Suite completa `tests/golden_aeat/` (casillas intermedias y cuota final) + fuzzing `Hypothesis` (≥10.000 perfiles sin `ConflictError`).

### Oleada 2 — Capa Territorial IRPF (CCAA régimen común -> Forales)
1. **2A · Piloto manual (2 agentes, SIN automatización masiva todavía):**
   - [ ] Implementar y auditar a mano **Galicia** y **Madrid** (escala autonómica, mínimos autonómicos y deducciones) para fijar el patrón oficial de `exception` y herencia de *scopes*.
   - [ ] Validar vigencia exacta de cada norma por ejercicio (comprobar si `HEAD` de `legalize-es` ya incorpora reformas del año siguiente).
2. **2B · Flota paralela de las 13 CCAA restantes de régimen común:**
   - [ ] 1 comunidad = 1 worktree = 1 agente. Si se usa pipeline semiautomático de extracción, solo se aprueba si reproduce el 100 % de los casos ciegos de Galicia y Madrid sin discrepancias.
3. **2C · Regímenes forales (bloque independiente, 4 agentes en paralelo):**
   - [ ] Navarra, Bizkaia, Gipuzkoa y Álava (leyes propias, no extensiones de la LIRPF estatal).

### Oleada 3 — Motor de Optimización Fiscal (`engine/`) — Hito comercial MVP
Se construye aquí porque con Oleadas 1 + 2 ya existe un producto completo y vendible a asesorías. Catala actúa como evaluador determinista puro ($f(x_{\text{fijo}}, u) \to \text{cuota}$); toda la búsqueda corre en `engine/` sobre el **backend C compilado por `clerk build`**:

- `engine/bridge.py`: wrapper `ctypes`/`cffi` sobre la librería C de Catala.
- `engine/levers.py`: catálogo tipado de palancas fiscales (dominio, topes legales, coste de caja, incompatibilidades).
- `engine/solver.py`: motor de búsqueda en 3 niveles + restricción de liquidez.
- `engine/marginal.py`: detector de tipos marginales efectivos anómalos (> 60 %) y precipicios de umbral.
- `engine/report.py`: informe *diff* auditable (`Baseline` vs. `Óptimo`) casilla por casilla con cita literal de artículos.

Entregables:
- [ ] Puente C (`bridge.py`) con evaluación en microsegundos.
- [ ] **Nivel 1 (discreto exacto):** enumeración exhaustiva con poda (individual vs. conjunta art. 82, reparto de mínimos, compensación vs. diferimiento de pérdidas art. 49, reinversión art. 38).
- [ ] **Nivel 2 (continuo por tramos):** rejilla inyectando puntos de ruptura legales + Brent/bisección (planes de pensiones art. 52, retribución flexible art. 42.3, amortización hipoteca pre-2013, *tax-loss harvesting*).
- [ ] **Presupuesto de caja (ROI fiscal):** maximizar ahorro sujeto a `CosteCaja(u) <= liquidez_disponible`.
- [ ] **Detector de precipicios fiscales (`marginal.py`):** derivada discreta $\Delta \text{Cuota}/\Delta \text{Renta}$ en $\pm 2.000\text{ €}$.
- [ ] **Nivel 3 (multi-ejercicio $t \dots t+4$):** programación dinámica / ventana móvil para rescates de planes de pensiones y arrastres.
- [ ] **Informe de trazabilidad (`report.py`):** acción, fecha límite (31/12), impacto en caja, ahorro por casilla y artículos activados.

### Oleada 4 — Autónomos, Pyme y Retenciones (Sinergia directa con gestorías)
1. **4A · Autónomos y retenciones:** RETA (cotización por ingresos reales), pagos fraccionados (Modelos 130/131) y retenciones de trabajo/profesionales/alquileres (Modelos 111, 115, 180, 190).
2. **4B · Impuesto sobre Sociedades (LIS 27/2014) + IRNR:** Base imponible, tipos (general, micropymes, nueva creación), reservas de capitalización y nivelación. **Desbloquea el optimizador cruzado Nómina vs. Dividendos en SL (`engine/`).**
3. **4C · IVA e imposición indirecta (LIVA 37/1992):** Tipos, prorrata general/especial, recargo de equivalencia, regímenes especiales, Modelos 303/390 (posteriormente IGIC/IPSI si hay demanda).

### Oleada 5 — Patrimonio y Transmisiones (Alto valor patrimonial)
1. **5A · IP + ITSGF (Modelos 714/718):** Escudo fiscal (límite conjunto IRPF + IP del 60 %, cruzando *scopes* con Oleada 1), mínimos y bonificaciones autonómicas.
2. **5B · ISD e ITPAJD (Modelos 600, 620, 650, 651):** Estatal + normativa autonómica/foral en flota paralela (1 CCAA = 1 worktree).

### Oleada 6 — LGT computacional y otros tributos (bajo demanda)
1. **6A · Núcleo calculable de la LGT (Ley 58/2003):** Prescripción, recargos art. 27 (extemporánea), recargos art. 28 (período ejecutivo), intereses de demora art. 26 y cuantificación/reducciones de sanciones arts. 187–188.
2. **6B · IIEE y Haciendas Locales:** Solo fórmulas de cuota (IBI, IAE, IIVTNU / plusvalía municipal) si un cliente lo solicita.

---

## 3. Cómo proceder a nivel de agentes (Protocolo de Orquestación)

### A. Regla Serial vs. Paralelo (evitar colisiones)
- **SIEMPRE serial (1 agente, nunca flota):**
  - Cambios en `src/core/`, `docs/GLOSSARY.md` y `scripts/check_repo.py`.
  - Primera implementación piloto de un patrón nuevo (ej. 1A, Galicia/Madrid en 2A).
  - Actualización de `clerk.toml` y `docs/COVERAGE.md` (solo los toca el **Agente Integrador** al hacer merge, protegido con `flock`).
- **Paralelizable en flota (4–8 agentes simultáneos):**
  - Tareas con archivos 100 % disjuntos: sub-bloques de 1B, las 13 CCAA de 2B, las 4 forales de 2C, bloques de 5B.
  - **Regla física obligatoria:** 1 tarea atómica = 1 rama (`feat/<oleada>-<modulo>`) = 1 `git worktree` dedicado. Jamás dos agentes escribiendo en el mismo directorio.

### B. Tamaño de tarea atómica
Cada ticket de agente cubre **1 a 3 artículos relacionados** (o 1 CCAA en un bloque acotado), generando entre 150 y 400 líneas de `.catala_en.md`. Prohibido lanzar agentes a "implementar todo el IRPF de golpe".

### C. Flujo de 4 agentes por cada tarea
1. **Legal Planner:** Lee el archivo de `sources/` + `docs/GLOSSARY.md`. Emite una spec cerrada: nombres de `scopes`, `inputs/outputs`, cadena de `label`/`exception`, umbrales de frontera y si falta alguna entrada en `GLOSSARY.md`. Si detecta ambigüedad legal, bloquea la tarea y abre un borrador en `docs/ADR/`.
2. **Catala Coder (modelo rápido en worktree aislado):** Copia el texto literal de `sources/`, escribe el `.catala_en.md` respetando `GLOSSARY.md` y añade tests nativos de frontera (`0`, `u-0.01`, `u`, `u+0.01`). No puede entregar si falla `clerk typecheck`, `clerk test` o `python3 scripts/check_repo.py`.
3. **Blind Auditor (modelo distinto al Coder, SIN ver su historial):** Recibe únicamente `sources/` + el `git diff` del `.catala_en.md`. Revisa 4 puntos: (1) texto BOE 100 % literal, (2) cero hacks anti-conflicto (`not cond_B` en vez de `exception`), (3) devengo y redondeos exactos, (4) coherencia con `GLOSSARY.md`. Si rechaza, devuelve al Coder (máximo 2 intentos antes de escalar a Pablo/ADR).
4. **Test & Oracle + Integrador:** Añade ≥2 casos en `tests/golden_aeat/` con **casillas intermedias** (Manual Práctico AEAT / Renta WEB Open), ejecuta `Hypothesis` (≥5.000 perfiles sin `ConflictError`), corre testing diferencial contra `lean-ley-espanola` si el artículo existía en v1, registra el módulo en `clerk.toml` y `docs/COVERAGE.md` bajo candado `flock`, y fusiona a `main`.

### D. Compuerta de cierre de tanda (*Wave Gate*)
Al terminar cada tanda de 5–10 PRs (o antes de saltar de oleada):
1. Congelar nuevos worktrees.
2. Ejecutar suite completa en `main`: `python3 scripts/check_repo.py` + `clerk test --backend all` + `pytest tests/golden_aeat tests/fuzzing tests/differential`.
3. Limpiar worktrees, ramas fusionadas y stashes pendientes (cero deuda acumulada).
4. Solo con todo en verde se abre la siguiente tanda u oleada.
