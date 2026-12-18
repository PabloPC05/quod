# PLAN.md — Hoja de ruta, orden de conversión y protocolo de agentes de Quod

> **Actualización 2026-12-14:** [refuerzo transversal de verificación](AUDIT_2026-12-14.md). No altera el orden de oleadas. Lean deja de ser requisito de validación; las referencias históricas conservan su contexto. Los seis pilotos están integrados y **no validados**: la Wave Gate 3 sigue pendiente y el estado medido, con sus límites, vive en ese documento.

## 1. Principio de alcance: qué entra en Quod (Catala) y qué NO

Catala es un motor de reglas computacionales con *default logic*, no un formalizador de principios constitucionales ni derecho orgánico.

- **Entra en Quod (Catala):** normas tributarias con base imponible, reducciones, escalas, deducciones, cuotas, límites, recargos, plazos o sanciones calculables (IRPF, Autónomos/RETA, IS, IVA, IP/ITSGF, ISD/ITPAJD, núcleo calculable de LGT).
- **Entra también, con límite (ADR 013 §3):** de la Ley de Sociedades de Capital, solo los preceptos calculables que fijan un importe con efecto directo en la carga fiscal (reserva legal, límites al reparto de dividendos, reservas indisponibles, retribución de administradores, capital mínimo, umbrales de disolución y autocartera). El resto de la LSC es `no_computacional`.
- **Se queda fuera (permanece en `lean-ley-espanola`):** Constitución Española, Ley General Presupuestaria, Tribunal de Cuentas, Patrimonio de las AAPP, subvenciones no fiscales y artículos puramente programáticos u orgánicos (que en `docs/COVERAGE.md` se marcan como `no_computacional` con motivo).

---

## 2. Orden de conversión de la legislación tributaria y de Hacienda

El orden combina **dependencias técnicas** (de abajo arriba, evitando duplicar tipos) con **valor comercial para asesorías** (originalmente, llegar a un producto vendible en la Oleada 3; desde el 2026-12-10 se prioriza formalizar todo el sistema y el motor de optimización de la carga total va al final, Oleada 7).

> **Reordenación del 2026-12-12 (ADR 010).** La Oleada 2C queda **congelada** (scheduler parado y estado guardado en `_target/wave2c_status.json`) y el trabajo pasa a lo que necesita la función objetivo de la Oleada 7, en este orden:
> - **Bloque 0:** B0-A y B0-B en `Capital_gains_rules`, art. 37.1.b LIRPF (`docs/bloque0_backlog.json`).
> - **4B:** Sociedades, con spec congelada (`docs/wave4_backlog/sociedades.json`, ADR 011).
> - **5B:** ISD, solo donaciones, con spec congelada (`docs/wave5_backlog/isd_donaciones.json`, ADR 012).
> - **Contrato de carga total** de `engine/` (`engine/total_burden.py`).
>
> **4B y 5B pasan por delante de 5A.** Las secciones de cada oleada conservan su texto histórico.

> **Reorientación del 2026-12-12 (ADR 013).** Se deja de abarcar todas las comunidades autónomas:
> - Las 15 de régimen común se mantienen como están.
> - La 2C sigue congelada.
> - **Alcance autonómico fijado en Galicia y Madrid** para todo impuesto cedido (ISD, IP, ITPAJD): la 5B lleva la capa gallega y una capa de Madrid (ADR 013 §1 bis); ninguna otra comunidad recibe capas nuevas.
>
> Orden vigente:
> 1. **4C** IVA.
> 2. **4A** cotizaciones y pagos a cuenta.
> 3. **6A** LGT computacional.
> 4. **4D** Ley de Sociedades de Capital, solo preceptos calculables.
> 5. Implementación de **4B** y **5B**, solo la parte estatal.
>
> Cada oleada empieza por sus Planners (spec congelada) y sigue con la cola continua de Coder y Oracle.

### Oleada 0 — Cimientos inmutables (BLOQUEANTE · 1 solo agente, sin paralelismo)
Nadie lanza flotas en paralelo hasta cerrar estos puntos:
- [x] Estructura del repo, `clerk.toml`, `AGENTS.md` (`CLAUDE.md`) y `docs/GLOSSARY.md`.
- [x] `scripts/check_repo.py` (cero módulos huérfanos, cero declaraciones duplicadas).
- [x] Primer módulo de referencia: Art. 57 LIRPF (`Minimo_personal`) + tests de frontera.
- [x] Instalar Catala 1.x (1.3.2 vía `nix develop`) y validar `clerk typecheck && clerk test && clerk build`.
- [x] Portar `scripts/fetch_norm.sh` (patrón `traer_norma.sh` desde `legalize-es`, sin clonar los 3,8 GB) y fijar `es/7f/BOE-A-2006-20764.md` (LIRPF) y `es/34/BOE-A-2007-6820.md` (RIRPF) con commit y SHA-256 en `sources/MANIFEST.json`.
- [x] Congelar `src/core/fiscal_types.catala_en.md` (fechas de devengo, redondeos oficiales, enumeraciones base) para no repetir las duplicaciones de v1.
  - ⚠️ La versión fijada de `legalize-es` incorpora reformas con efectos 1-1-2027 (arts. 24, 85, 101.11 y DA 61.ª LIRPF; arts. 85, 109.2, 110.5 y DT 22.ª RIRPF): antes de modelarlos, verificar la redacción vigente a 31-12-2026 (ver `sources/README.md`).

### Oleada 1 — Núcleo LIRPF Estatal + RIRPF + Modelo 100 (Plan de Flota para 20 Subagentes DeepSeek)

El backlog completo de Oleada 1 está estructurado en **`docs/WAVE1_BACKLOG.json`** (20 tickets atómicos `W1-01` .. `W1-20` con rutas y módulos 100 % disjuntos) junto con **`docs/CATALA_1X_SPEC.md`** (guía sintáctica cerrada para evitar alucinaciones de Catala 0.x en DeepSeek) y **`scripts/orchestrate_wave1.py`**.

#### Por qué se divide en 3 tandas DAG (en lugar de 20 agentes a ciegas)
Si los 20 agentes escriben a la vez sin tener compiladas las estructuras de salida de las fuentes de renta, los módulos de liquidación (`W1-13`..`W1-20`) inventarán campos incompatibles. Con el DAG de `WAVE1_BACKLOG.json`:
- **Batch 0 (2 subagentes, archivos disjuntos):** la descarga de `sources/` y la congelación de `Fiscal_types` ya se cerraron en la Oleada 0. Quedan:
  - `B0-01`: instantánea en `sources/lirpf_35_2006/2026/pre2027/` de la redacción vigente en 2026 de los preceptos con reformas de efectos 1-1-2027 (arts. 24, 85, 101.11 y DA 61.ª LIRPF; arts. 85, 109.2, 110.5 y DT 22.ª RIRPF), fijada en `MANIFEST.json`. Bloquea `W1-04`, `W1-10` y `W1-18`.
  - `B0-02`: `src/core/fiscal_math.catala_en.md` (escala progresiva genérica). Único ticket que toca `src/core/` y `GLOSSARY.md`. Bloquea `W1-15` y `W1-18`.
  - Hecho por el orquestador: esqueletos de los 20 módulos registrados en `clerk.toml` (así cada agente toca solo sus archivos y `check_repo.py` pasa en cada worktree), `W1-11` amplía `Minimo_personal` en lugar de duplicarlo, `W1-01` no redeclara el devengo (ya en `Fiscal_types.TaxPeriod`) y `CATALA_1X_SPEC.md` corregido contra el compilador (`$`, no `€`).
- **Batch 1 (Paralelo · 10 subagentes DeepSeek junto a Batch 0, y `W1-04`/`W1-10` en cuanto cierre `B0-01`; máximo 12 simultáneos):**
  - `W1-01`: Hecho imponible, exenciones (art. 7.e/h/j/k/l/p/y) e imputación temporal (art. 14; el devengo de los arts. 12–13 ya está en `Fiscal_types`).
  - `W1-02`: Rendimientos íntegros del trabajo, irregulares (art. 18) y especie (arts. 42–43).
  - `W1-03`: Gastos deducibles y reducción rendimientos del trabajo (arts. 19–20).
  - `W1-04`: Capital inmobiliario y reducciones alquiler vivienda (arts. 22–24).
  - `W1-05`: Capital mobiliario ahorro y general (arts. 25–26).
  - `W1-06`: Actividades económicas — Estimación Directa Normal y Simplificada (arts. 27–30).
  - `W1-07`: Actividades económicas — Estimación Objetiva y reducciones art. 32 (arts. 31–32).
  - `W1-08`: Ganancias y pérdidas patrimoniales, exención >65 vivienda y antiaplicación (arts. 33–37).
  - `W1-09`: Exenciones por reinversión (art. 38 canónico único), art. 39 y DT 9ª.
  - `W1-10`: Imputación rentas inmobiliarias (art. 85), atribución y transparencia/imagen (arts. 86–92).
  - `W1-11`: Mínimo personal y familiar completo (arts. 56–61, ampliando `Minimo_personal`).
  - `W1-12`: Tributación familiar: unidad familiar y opción conjunta (arts. 82–84).
- **Wave Gate 1:** `python3 scripts/orchestrate_wave1.py verify-scope W1-XX` en cada worktree + auditoría ciega por un modelo distinto (Claude) sobre `sources/` + diff + merge en `main` (el Integrador incorpora `docs/glossary_proposals/` a `GLOSSARY.md` y actualiza `COVERAGE.md`) + `clerk test` en los 3 backends.
- **✅ Wave Gate 1 cerrada (2026-12-10):** B0-01, B0-02 y W1-01..W1-12 fusionados en `main`; 695/695 tests en ocaml/python/c; texto literal verificado contra `sources/` (sin redacción 2027 en W1-04/W1-10); las 7 condiciones `not` son literales del BOE, no hacks. Auditoría ciega hecha por el orquestador (Claude), modelo distinto al Coder. Decisión transversal: `docs/ADR/002-umbrales-de-edad.md` («superior a / mayor de N años» = N cumplidos o más, criterio AEAT). Glosario incorporado y trampas de sintaxis añadidas a `CATALA_1X_SPEC.md` §6.
  - Abiertos para validar con golden AEAT (Wave Gate 3): art. 24 aplicado tras la reducción del 23.2 (W1-04); art. 61.4.ª suprime el aumento por menor de 3 años (W1-11); «dos semanas» = 14 días (W1-10, art. 85.3); hueco de los 70 años del cuadro del art. 25.3.a) 2.º (W1-05, no modelado); cuantías de dietas y kilometraje del art. 9 RIRPF (Orden HFP/792/2023, no fijada en `sources/`).
- **Batch 2 (Paralelo · 6 subagentes DeepSeek simultáneos · `W1-13` .. `W1-18`):** cada ticket puede usar (`> Using`) los módulos ya fusionados de Batch 0/1, pero no los de su propia tanda: lo que venga de otro ticket de Batch 2 entra como `input` con el nombre del glosario, y el encadenado se hace en Batch 3 (`W1-20`). Por eso las dependencias internas de `depends_on` (W1-14→W1-13, W1-15→W1-14, …) son de orden lógico, no bloquean el arranque.
  - `W1-13`: Integración y compensación de rentas general y ahorro (arts. 44–49).
  - `W1-14`: Reducciones de base imponible: planes de pensiones, pensiones compensatorias y conjunta (arts. 50–55).
  - `W1-15`: Cuota íntegra estatal: escalas general/ahorro y anualidades alimentos (arts. 62–66).
  - `W1-16`: Deducciones de cuota íntegra estatal y cuota líquida estatal (arts. 67–70, DT 18ª, DA 50ª/58ª).
  - `W1-17`: Deducciones sobre cuota diferencial: maternidad, familia numerosa y doble imposición (arts. 79–81 bis).
  - `W1-18`: Retenciones, ingresos a cuenta y pagos fraccionados Mod. 130 (arts. 99–101 + RIRPF).
- **Wave Gate 2:** verificación de scope + auditoría ciega + merge en `main` + `clerk test`.
- **✅ Wave Gate 2 cerrada (2026-12-10):** W1-13..W1-18 fusionados; 1084/1084 tests en ocaml/python/c; texto literal verificado (sin redacción 2027 en `Withholdings`); los 2 `not` restantes son requisitos literales. Correcciones del Integrador: `Movable_capital_income` publica `net_general_movable_capital_income` (lo necesita W1-13) y las deducciones de las DA 50.ª y 58.ª no pueden dejar negativa la cuota líquida estatal (no son reembolsables). Art. 80.2: tipo medio diferenciado general/ahorro, conforme al texto.
  - Abiertos para Wave Gate 3: fuentes que faltan en `sources/` (Ley 49/2002 de mecenazgo; art. 68.1 en redacción a 31-12-2012 para el tope de 9.040 € de la DT 18.ª; art. 5.3 de la Ley de Planes y Fondos de Pensiones; Orden HFP/792/2023 de dietas); reparto del exceso del art. 46.a) (prorrateo por capital); tope del 43 % del art. 85.3 RIRPF no modelado; art. 79.b) remite a un «art. 91.10» sin deducción en la redacción fijada.
- **Batch 3 (Paralelo · 2 subagentes DeepSeek integradores · `W1-19` .. `W1-20`):**
  - `W1-19`: Régimen especial de impatriados — Ley Beckham (art. 93 + RIRPF arts. 113–120).
  - `W1-20`: Obligación de declarar (art. 96) + `scope Modelo100` integrando casillas oficiales AEAT.
- **✅ Batch 3 integrado (2026-12-10):** W1-19 y W1-20 fusionados tras la Fase I; 1214/1214 tests; `check_repo.py`, `check_contracts.py` (20 huecos documentados, 0 errores) y tests de los comprobadores en verde. Correcciones del Integrador: `Tax_base_reductions` publica `total_prevision_social_reduction` (las reducciones del cónyuge y de primas colectivas no llegaban a la base); `Exemptions_and_accrual` usa `Date.add_round_down` en el art. 14.2.d) (divergencia D-2 del ADR 003). Pendiente: divergencias D-1, D-3, D-4, D-5 del ADR 003 y puntos de frontera que faltan (avisos de `check_boundaries.py`).
- **Wave Gate 3 (Cierre Oleada 1):** ≥15 *golden tests* en `tests/golden_aeat/` (Manual Práctico AEAT / Renta WEB Open con casillas intermedias), fuzzing `Hypothesis` (≥10.000 perfiles sin `ConflictError`) y contraste independiente con resultados oficiales y comprobaciones de Catala (sin Lean; véase [refuerzo de verificación](AUDIT_2026-12-14.md)).

#### Cómo lanzar cada subagente sin colisiones
```bash
# 1. Prompt cerrado con contrato de archivos y scopes (el worktree lo crea el orquestador)
python3 scripts/orchestrate_wave1.py prompt W1-03

# 2. Al terminar el agente, bloquear cualquier edición fuera de su contrato (target, test, extra_files y propuesta de glosario)
python3 scripts/orchestrate_wave1.py verify-scope W1-03
```

#### Integración previa a los Coders de la Oleada 2A (paso del orquestador, obligatorio)
Tras revisar y fusionar los fragmentos del Planner (`docs/wave2_backlog/<ccaa>.json`) y **antes** de lanzar Coder + Oracle: crear en `main` los esqueletos de cada módulo con la `catala-metadata` congelada, registrar los módulos y `src/ccaa/tests/` en `clerk.toml` (target propio de la Oleada 2), regenerar `docs/SYMBOLS_INDEX.md`, fusionar los fragmentos en `docs/WAVE2_BACKLOG.json` y comprobar `check_repo.py`, `check_boundaries.py` y `check_contracts.py`. Así ningún worktree necesita tocar `clerk.toml` ni el índice (los Coders usan `check_repo.py --skip-symbol-index`).

### Oleada 2 — Capa Territorial IRPF (CCAA régimen común -> Forales)

Protocolo de ejecución fijado en `AGENTS.md` §5 y automatizado en `scripts/orchestrate_wave2.py`:
1. `python3 scripts/orchestrate_wave2.py prompt-planner <ccaa>` — el Planner lee la ley fijada en
   `sources/ccaa/2026/<ccaa>/` y escribe `docs/wave2_backlog/<ccaa>.json` con la `catala-metadata`
   congelada (y su SHA-256), los umbrales, las `edge_classes` con `edge_classes_strict: true` y la
   partición en tickets de ≤3 artículos, con el par `test_file` + `oracle_test_file`.
2. `prompt-coder <ticket>` y `prompt-oracle <ticket>` en paralelo sobre el mismo ticket, ambos
   sobre la spec congelada; el Oracle no ve el código ni los tests del Coder.
3. `verify-scope <ticket> --role planner|coder|oracle` cierra el contrato de archivos de cada rol y
   `python3 scripts/collect_reports.py --strict` es la puerta de la tanda.

1. **2A · Piloto manual (2 agentes, SIN automatización masiva todavía):** **completada.**
   - [x] Implementar y auditar a mano **Galicia** y **Madrid** (escala autonómica, mínimos autonómicos y deducciones) para fijar el patrón oficial de `exception` y herencia de *scopes*.
   - [x] Validar vigencia exacta de cada norma por ejercicio (comprobar si `HEAD` de `legalize-es` ya incorpora reformas del año siguiente).
   - Estado: **33 tickets auditados** (`W2-GA-01..15` y `W2-M-01..18`, cierre `coder` + `oracle` en `docs/ticket_reports/`) y **Wave Gate 2A en verde** sobre `f4711ef` (golden tests de Galicia y Madrid, 3 backends, fuzzing y `check_repo.py`). El patrón queda fijado para la 2B: `label`/`exception`, redondeo único y suelo en `$0` de las deducciones en cuota.
2. **2B · Flota paralela de las 13 CCAA restantes de régimen común:**
   - [ ] 1 comunidad = 1 worktree = 1 agente. Si se usa pipeline semiautomático de extracción, solo se aprueba si reproduce el 100 % de los casos ciegos de Galicia y Madrid sin discrepancias.
3. **2C · Regímenes forales (bloque independiente, 4 agentes en paralelo):** **congelada el 2026-12-12 (ADR 010)**; Navarra y Bizkaia quedan en sus ramas `wave-2c/*` sin integrar.
   - [ ] Navarra, Bizkaia, Gipuzkoa y Álava (leyes propias, no extensiones de la LIRPF estatal).

#### Mejoras del flujo para la Oleada 2B (decididas por Pablo, 2026-12-10)

Orden de ejecución:
1. **Ahora (mientras termina la 2A):**
   - [ ] **Script de cruce Coder/Oracle** (`scripts/cross_check_wave2.py`): crea un worktree temporal con las dos ramas del ticket, ejecuta los tests del Oracle contra el código del Coder, `clerk typecheck` y los tres backends completos (el *gate* que caza roturas de interfaz), `check_repo`, `check_contracts` y comprobaciones automáticas de propiedades (renta 0, umbrales ±0,01 €, individual frente a conjunta). Si falla, devuelve el *trace* al agente que corresponda **sin filtrar el código del Coder al Oracle**, con reintento automático; el orquestador solo revisa las discrepancias que persisten.
   - [ ] **Cola continua** en lugar de tandas: `Planner → revisión jurídica → cola Ready → Coder + Oracle → cruce automático → integración`, con N agentes siempre ocupados. Cada ticket toca solo su módulo y sus tests; el cableado común (`clerk.toml`, `SYMBOLS_INDEX.md`, `WAVE2_BACKLOG.json`, esqueletos) lo genera un script determinista al integrar. Concurrencia con semáforo y *backoff* exponencial ante 429 o latencia de Mistral Vibe (subir de 12 a 16–20 solo si no se degrada).
2. **Cuando una CCAA de la 2A esté cerrada y auditada entera:**
   - [ ] **Congelar un JSON Schema estricto del fragmento del Planner** (`docs/wave2_backlog/schema.json`), con dos secciones nuevas obligatorias por CCAA: `incompatibilities` (pares o grupos de deducciones incompatibles y quién elige) y `global_caps` (topes agregados sobre la cuota íntegra autonómica o la base). `check_repo.py` valida cada fragmento contra el esquema.
   - [ ] **Vigencia de la fuente por CCAA antes de su Planner:** comprobar que la consolidación de `legalize-es` incluye las leyes de medidas fiscales con efectos en 2026. Alerta ya detectada: Aragón (`last_updated` 2025-07) y Castilla y León (2024-07). Si falta una ley de medidas, se fija esa norma adicional en `sources/` y se cita en el fragmento; si no está en `legalize-es`, se documenta como deuda, como la Ley 9/2008 de Castilla-La Mancha.
   - [ ] **Canario:** lanzar 2 o 3 Planners con el esquema nuevo y revisarlos; solo entonces, el resto en paralelo.
3. **Mientras se revisan los fragmentos:**
   - [ ] **Generadores deterministas** de escala autonómica, mínimos y cierre (`scripts/generate_ccaa_modules.py`) a partir de las tablas del fragmento. Reglas:
     - **Falla en seco** si el fragmento marca una particularidad (requisito adicional, importe condicionado, art. 75 propio…) y deriva ese ticket a un agente.
     - **Los tests del generador no bastan**, porque salen del mismo JSON que el código: cada escala y cada mínimo generados se validan además con el **Oracle desde el BOE** (tramos recalculados y la columna «cuota íntegra» cuadrando al céntimo) y, cuando exista, con un caso del Manual Práctico de la AEAT.
4. **Con todos los fragmentos revisados:**
   - [ ] **Plantillas de deducciones en `src/core/`** solo para patrones que se repitan **de forma exacta** (orientativo: ≥15 apariciones sin excepciones). Lo que necesite *flags* raros (despoblación, remanentes a ejercicios siguientes, límites distintos para familia numerosa…) lo hace un agente.

Reglas que no se recortan:
- Texto literal del BOE y revisión jurídica de cada fragmento.
- El Oracle no ve el código del Coder **y calcula sus valores esperados desde el texto literal fijado**, no desde la interpretación del Planner: una discrepancia entre spec y BOE se abre como duda `alta` con `needs_adr`. Así un error del Planner no se convierte en un acuerdo silencioso entre Coder y Oracle.
- La compilación completa de los tres backends va en el *gate* de integración, aunque el bucle interno de cada agente compile solo su módulo.

### Oleada 3 — Puente de evaluación y cierre de interfaces (sin optimizador)
*Reordenado por decisión de Pablo (2026-12-10): el motor de optimización pasa a la **Oleada 7**, al final, porque optimizar solo el IRPF puede recomendar decisiones que encarecen la carga total (cotizaciones RETA, IVA, Sociedades, Patrimonio, Sucesiones…). Aquí solo queda lo barato que valida que el modelo se puede usar de extremo a extremo.*

- [x] Cerrar los tres huecos reales de contratos (reducción del art. 18 W1-02 → W1-03, `DirectEstimationModality` frente a `boolean` W1-06 → W1-07 y scope agregador de ganancias depuradas W1-08/W1-09 → W1-13). **Cerrado (2026-12-18)**, con estas tres decisiones de modelado:
  - **Art. 18 → W1-03.** La reducción del art. 18.2 entra como `irregular_work_reduction` en los tres *scopes* de `Employment_net` y cada uno calcula la cuantía computable del art. 18.1 (`income_computed_after_art_18_2`), en vez de obligar a quien llama a restar el art. 18 y a pasar dos «rendimientos íntegros» distintos a *scopes* de la misma cadena. El caso práctico del Manual 2025 se reproduce al céntimo (20.300 − 3.060 − 9.100 − 7.302 = 838) en `src/lirpf/tests/test_employment_net.catala_en.md` y en `tests/golden_aeat/aeat_caso_practico_trabajo.json`.
  - **Método de estimación → W1-07.** `Business_direct_estimation` publica `estimation_method` (`EstimationMethod`: `DirectNormal`, `DirectSimplified`, `Objective`, art. 27.1 LIRPF) y `BusinessIncomeReductions` lo consume como tipo; el booleano del art. 32.2 pasa a `internal` derivado del método. No se amplía `DirectEstimationModality` —el art. 30.1 solo enumera las dos modalidades de la directa— y las variantes nuevas se llaman `Direct*` para no hacer ambiguos los constructores del mismo módulo.
  - **Saldo depurado → W1-13.** Nuevo *scope* `Capital_gains_exemptions.NetCapitalGainsAndLosses` (W1-09): resta las exenciones de los arts. 33.4.b) y 38 y el abatimiento de la DT 9.ª y publica `savings_capital_gain_or_loss` y `general_capital_gain_or_loss` con el nombre que consume `Tax_bases_integration`, de modo que el llamador ya no compone el saldo a mano.
  - `check_contracts.py` pasa de 105 a 101 entradas `mismatch`: se cierran las tres y no se toca ninguna de las demás (nombres y agregados que siguen documentados como huecos, `docs/PLAN.md` §2 Oleada 1).
- [x] `engine/bridge.py` mínimo: evaluar `Modelo100StateReturn` + cierre autonómico desde Python sobre el backend C de `clerk build` para un perfil completo, sin búsqueda ni palancas. **Hecho (2026-12-18):** puente `ctypes` sobre `_target/c` que lee la firma de cada *scope* del `.h` generado (nada se teclea por *scope*), construye los valores con los constructores del runtime (`mpz` en céntimos, `mpq` en fracción, `dc_date`, enumeraciones por etiqueta leída del `.catala_en.md`) y devuelve las salidas con su puntero, de modo que una salida puede entrar en el *scope* siguiente. `evaluate(caso)` ejecuta la cadena completa —rentas → `Modelo100StateReturn` → cierre gallego— **sin reescribirla**: se enchufa como backend de `vertical_irpf`, así que el resultado se mide contra el backend de Python en lugar de contra una copia (paridad al céntimo en `tests/engine/test_bridge.py`, con evidencia `backend="c"`). Dos límites, documentados en el módulo: los `.so` del `Makefile` generado se relincan con `-Wl,-rpath,_target/c` porque el cargador no encuentra `libcatala.so` desde otro directorio, y el código C de Catala 1.3.2 **aborta** ante un conflicto o una condición sin valor (solo hace `longjmp` dentro de un `catala_do`), así que la puerta de conflictos sigue siendo `clerk test`.

### Oleada 4 — Autónomos, Pyme y Retenciones (Sinergia directa con gestorías)
1. **4A · Autónomos y retenciones:** *(prioridad 2 desde el ADR 013; specs en `docs/wave4_backlog/cotizaciones.json` y `pagos_a_cuenta.json`)* RETA (cotización por ingresos reales), pagos fraccionados (Modelos 130/131) y retenciones de trabajo/profesionales/alquileres (Modelos 111, 115, 180, 190).
2. **4B · Impuesto sobre Sociedades (LIS 27/2014) + IRNR:** *(adelantada por el ADR 010: spec congelada en `docs/wave4_backlog/sociedades.json`, ADR 011; IRNR fuera)* Base imponible, tipos (general, micropymes, nueva creación), reservas de capitalización y nivelación. **Prerrequisito del optimizador cruzado Nómina vs. Dividendos en SL (`engine/`, Oleada 7).**
3. **4C · IVA e imposición indirecta (LIVA 37/1992):** *(prioridad 1 desde el ADR 013; specs en `docs/wave4_backlog/iva_nucleo.json` e `iva_regimenes.json`)* Tipos, prorrata general/especial, recargo de equivalencia, regímenes especiales, Modelos 303/390 (posteriormente IGIC/IPSI si hay demanda).

4. **4D · Ley de Sociedades de Capital (RDLeg 1/2010), preceptos calculables** *(nueva, ADR 013 §3; prioridad 4; spec en `docs/wave4_backlog/lsc.json`)*: reserva legal, límites al reparto de dividendos y reservas indisponibles, retribución de administradores (enlace con el art. 15.e LIS), capital mínimo, umbrales de disolución por pérdidas y autocartera.

### Oleada 5 — Patrimonio y Transmisiones (Alto valor patrimonial)
1. **5A · IP + ITSGF (Modelos 714/718):** Escudo fiscal (límite conjunto IRPF + IP del 60 %, cruzando *scopes* con Oleada 1), mínimos y bonificaciones autonómicas.
2. **5B · ISD e ITPAJD (Modelos 600, 620, 650, 651):** *(adelantada por delante de 5A por el ADR 010, solo donaciones: spec congelada en `docs/wave5_backlog/isd_donaciones.json`, ADR 012; mortis causa, ITPAJD y seguros, fuera)* Estatal + normativa autonómica/foral en flota paralela (1 CCAA = 1 worktree).

### Oleada 6 — LGT computacional y otros tributos (bajo demanda)
1. **6A · Núcleo calculable de la LGT (Ley 58/2003):** *(prioridad 3 desde el ADR 013, con calificación, conflicto y simulación de los arts. 13, 15 y 16 como scopes de clasificación; specs en `docs/wave6_backlog/`)* Prescripción, recargos art. 27 (extemporánea), recargos art. 28 (período ejecutivo), intereses de demora art. 26 y cuantificación/reducciones de sanciones arts. 187–188.
2. **6B · IIEE y Haciendas Locales:** Solo fórmulas de cuota (IBI, IAE, IIVTNU / plusvalía municipal) si un cliente lo solicita.


### Oleada 7 — Motor de optimización de la carga total (`engine/`)
Va al final (decisión de Pablo, 2026-12-10): una decisión que baja el IRPF puede subir otra parte de la carga (cuota de autónomos por ingresos reales, régimen de IVA ligado a módulos, Impuesto sobre Sociedades frente a IRPF en una SL, límite conjunto IRPF + Patrimonio del 60 %, donar en vida frente a heredar, plusvalía municipal e ITP). **El objetivo del motor es minimizar la carga total —todos los impuestos afectados más las cotizaciones a la Seguridad Social—, no el IRPF aislado.** Requiere las Oleadas 1, 2, 4 y 5 formalizadas. Catala actúa como evaluador determinista puro ($f(x_{\text{fijo}}, u) \to \text{cuota}$); toda la búsqueda corre en `engine/` sobre el **backend C compilado por `clerk build`**:

- `engine/bridge.py`: wrapper `ctypes`/`cffi` sobre la librería C de Catala.
- `engine/levers.py`: catálogo tipado de palancas fiscales (dominio, topes legales, coste de caja, incompatibilidades).
- `engine/solver.py`: motor de búsqueda en 3 niveles + restricción de liquidez.
- `engine/marginal.py`: detector de tipos marginales efectivos anómalos (> 60 %) y precipicios de umbral.
- `engine/report.py`: informe *diff* auditable (`Baseline` vs. `Óptimo`) casilla por casilla con cita literal de artículos.

Entregables:
- [ ] Puente C (`bridge.py`) con evaluación en microsegundos, ampliando el puente mínimo de la Oleada 3 a todos los impuestos y cotizaciones formalizados.
- [ ] **Función objetivo de carga total** (contrato y esquema del informe fijados en `engine/total_burden.py` y `engine/schema/total_burden_report.schema.json`, ADR 010 §6; cada término `catala`, `parametrico` o `fuera_de_alcance`): IRPF estatal + autonómico, cuotas RETA, IVA, Impuesto sobre Sociedades, IP/ITSGF, ISD/ITPAJD e impuestos locales afectados por cada palanca; ninguna recomendación se emite si mejora un impuesto a costa de empeorar la carga total.
- [ ] **Nivel 1 (discreto exacto):** enumeración exhaustiva con poda (individual vs. conjunta art. 82, reparto de mínimos, compensación vs. diferimiento de pérdidas art. 49, reinversión art. 38).
- [ ] **Nivel 2 (continuo por tramos):** rejilla inyectando puntos de ruptura legales + Brent/bisección (planes de pensiones art. 52, retribución flexible art. 42.3, amortización hipoteca pre-2013, *tax-loss harvesting*).
- [ ] **Presupuesto de caja (ROI fiscal):** maximizar ahorro sujeto a `CosteCaja(u) <= liquidez_disponible`.
- [ ] **Detector de precipicios fiscales (`marginal.py`):** derivada discreta $\Delta \text{Cuota}/\Delta \text{Renta}$ en $\pm 2.000\text{ €}$.
- [ ] **Nivel 3 (multi-ejercicio $t \dots t+4$):** programación dinámica / ventana móvil para rescates de planes de pensiones y arrastres.
- [ ] **Informe de trazabilidad (`report.py`):** acción, fecha límite (31/12), impacto en caja, ahorro por casilla y artículos activados.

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
4. **Test & Oracle + Integrador:** Añade ≥2 casos en `tests/golden_aeat/` con **casillas intermedias** (Manual Práctico AEAT / Renta WEB Open), ejecuta `Hypothesis` (≥5.000 perfiles sin `ConflictError`), contrasta con evidencia oficial y los backends Catala cuando corresponda, registra el módulo en `clerk.toml` y `docs/COVERAGE.md` bajo candado `flock`, y fusiona a `main`.

### E. Mejoras del pipeline (retrospectiva de la Oleada 1, decididas por Pablo el 2026-12-10)

**Fase I — antes de cerrar Batch 3 / integrar `W1-20`** (Batch 3 ya estaba lanzado cuando se decidió: se aplican antes de fusionar `W1-20` y de la Wave Gate 3):
- [x] **(2) ADR de convenciones transversales** (`docs/ADR/003-convenciones-de-modelado.md`): desigualdades («superior a», «inferior a», «no supere», «entre X e Y», «igual o superior»), cómputo de plazos y fechas (día inicial, fin de mes, art. 5.1 CC, `Date.add_round_down`), y regla `money` vs. `decimal` (cuándo comparar en `decimal`, dónde redondear y si el redondeo por operación de `money` es admisible frente al cálculo de la AEAT). Integra el ADR 002 de edades.
- [x] **(3) Contratos `produces` / `consumes` en `docs/WAVE1_BACKLOG.json`**: por ticket, salidas que publica e inputs que espera de otros tickets (nombre del glosario + tipo Catala + scope). Comprobador en `scripts/` que verifique que cada `consumes` tiene un `produces` compatible y que los nombres existen en el código.
- [x] **(6) Comprobaciones mecánicas en `scripts/check_repo.py` (y CI):** texto literal byte a byte contra la fuente correcta (incluida `pre2027/` según `use_for`); ausencia de redacción con efectos 2027; cuatro puntos de frontera por umbral declarado en el backlog. Las condiciones `not` en `under condition` se informan como **WARNING** (no bloquean), para que el auditor decida si son literales del BOE.

**Fase II — al cerrar Batch 2 / integrar `W1-20` (dentro de la Oleada 1, no en la 2):**
- [x] **(5) 2–3 golden tests completos de extremo a extremo** (trabajo → base imponible → base liquidable → cuota íntegra/líquida → cuota diferencial) en `tests/golden_aeat/`, con casillas intermedias tomadas del Manual Práctico AEAT o de Renta WEB Open y su URL/apartado. Prohibido fabricar cifras esperadas. Sirven para validar ADR 002/003 y las dudas abiertas (art. 24 tras 23.2, art. 61.4.ª, redondeo).

  - Resultado (2026-12-10): 4 casos del Manual Práctico AEAT 2025 en `tests/golden_aeat/` (cap. 3 caso práctico de trabajo; cap. 15 cuotas íntegras; cap. 14 ej. 3 mínimo personal y familiar; cap. 18 doble imposición internacional), todos al céntimo. Validan ADR 002 (65 años cumplidos), art. 63 sobre base y mínimo, art. 56.2, art. 20 y el método de la AEAT del art. 80.2 (truncamiento del tipo, ADR 003 §3.e). El redondeo por operación de `money` (ADR 003 §3.d) sigue sin caso que lo discrimine.

**Pendientes del cierre de la Oleada 1, por prioridad (decidido el 2026-12-10):**
- [x] **Antes de la Oleada 2 (bloqueante):** golden test oficial con productos que dejen fracción de céntimo para validar o refutar el redondeo por operación de `money` (ADR 003 §3.d). Si Renta WEB redondea distinto y se descubre con 15 CCAA hechas, el coste se multiplica por 15. **Resuelto:** 6 contrastes oficiales del Manual 2025; la AEAT redondea una sola vez al final (ADR 003 §3.d), regla obligatoria para la Oleada 2.
- [x] **Oleada 3 (puente de evaluación):** los tres huecos reales de contratos: reducción del art. 18 (W1-02 → W1-03), tipo `DirectEstimationModality` frente a `boolean` (W1-06 → W1-07) y scope agregador de ganancias depuradas (W1-08/W1-09 → W1-13). **Cerrado (2026-12-18)**; el detalle está en la sección de la Oleada 3.
- [ ] **Pueden esperar:** runner que lea `tests/golden_aeat/*.json` (QuodBench, en desarrollo; sin Lean).

**Fase III — antes de lanzar la Oleada 2 (plan ejecutable en `docs/PHASE3_BACKLOG.json` + `scripts/orchestrate_phase3.py`):**

Decisiones cerradas de Pablo (2026-12-10):
- **Caché de Nix en CI:** usar `nix-community/cache-nix-action` sobre la caché nativa de GitHub Actions (sin cuenta ni token externo de Cachix).
- **Alcance de fuentes (`F3-04`, Alcance A):** 5 normas auxiliares + las 15 leyes autonómicas de régimen común desde `legalize-es`; los 4 regímenes forales (Navarra, Bizkaia, Gipuzkoa, Álava) se descargan en un ticket dedicado justo antes de la Oleada 2C.

Ejecución en 2 tandas (`python3 scripts/orchestrate_phase3.py list` / `prompt F3-XX` / `verify-scope F3-XX`):
- **Tanda `F3-A` (4 subagentes en paralelo, archivos 100 % disjuntos):**
  - [x] **`F3-01` — (9) Infraestructura:** `pytest-xdist` en `flake.nix`, `nix-community/cache-nix-action` y fuzzing paralelo (`-n auto`) en `.github/workflows/ci.yml` (perfiles ya fijados: `fast` 20 s en worktrees, `ci` en GitHub Actions, `default` 10.000 ejemplos nocturno).
  - [x] **`F3-02` — (10) Glosario e informes (tooling):** `scripts/generate_symbol_index.py` (con `--check`) + `docs/SYMBOLS_INDEX.md`, esquema `docs/ticket_reports/schema.json` y `scripts/collect_reports.py` (con `--strict`).
  - [x] **`F3-03` — (12) Clases de entrada obligatorias:** generalizar `scripts/check_boundaries.py` a `docs/WAVE*_BACKLOG.json`, soporte `test_files` y verificación mecánica de `edge_classes` (`negative_money`, `zero_divisor`, `empty_and_singleton_list`, `boundary_dates`).
  - [x] **`F3-04` — (8) Fuentes normativas (Alcance A):** fijar en `sources/MANIFEST.json` y descargar con `scripts/fetch_norm.sh` las 5 normas auxiliares (Código Civil art. 5, Ley 49/2002, RDL 1/2002, Orden HFP/792/2023, LPGE/IPREM + revisión de redacción 2012 art. 68.1) y las 15 leyes autonómicas de régimen común (piloto Galicia y Madrid + 13 restantes), aislando `pre2027` donde proceda.
- **Tanda `F3-B` (1 agente integrador serial, tras fusionar `F3-A` en `main`):**
  - [x] **`F3-05` — (1, 4, 7, 10, 11) Integración y protocolo Oleada 2:** enganchar `F3-02`/`F3-03`/`F3-04` en `check_repo.py`, `check_contracts.py` y `check_legal_text.py`; crear `scripts/orchestrate_wave2.py` con prompts separados `planner` (congela `catala-metadata`, umbrales, `edge_classes` y tickets ≤3 artículos) → `coder` + `oracle` en paralelo (el Oracle escribe `test_<mod>_oracle.catala_en.md` sin ver el código del Coder) + auditoría *streaming* por rama; curar `docs/GLOSSARY.md` a términos compartidos; actualizar `AGENTS.md`.

**✅ Fase III cerrada (2026-12-11).** Lo que dejó hecho cada punto, para no volver a deducirlo:

- **(1) Protocolo de la Oleada 2:** `scripts/orchestrate_wave2.py` con `prompt-planner <ccaa>` (el Planner lee la norma fijada y escribe `docs/wave2_backlog/<ccaa>.json` con la `catala-metadata` congelada y su SHA-256), `prompt-coder`/`prompt-oracle` (paralelos sobre el mismo ticket y congelación obligatoria) y `verify-scope --role planner|coder|oracle`. El Oracle no recibe el código ni las rutas del Coder. Reglas operativas en `AGENTS.md` §5.
- **(4) Auditoría *streaming* por rama:** el auditor lee el diff con el contexto del agente vivo y devuelve el hallazgo a la misma rama; el cierre de cada rol queda en `docs/ticket_reports/<ticket>__<role>.json`.
- **(7) Redondeo único (ADR 003 §3.d):** ya resuelto con seis contrastes oficiales del Manual 2025; la Oleada 2 lo hereda como regla obligatoria y `AGENTS.md` §5.4 lo exige módulo a módulo.
- **(8) Fuentes (Alcance A):** 5 normas auxiliares y 15 leyes autonómicas fijadas; la instantánea de 2012 del art. 68.1 entra como `historical_of` (no como `pre2027`).
- **(9) Infraestructura:** `cache-nix-action` sobre la caché nativa de GitHub Actions y `pytest-xdist` en `flake.nix`; el fuzzing corre con `-n auto` (medido: 23 s en serie y 9 s con `-n auto` en el perfil `fast`, 6 núcleos).
- **(10) Glosario e informes:** `docs/SYMBOLS_INDEX.md` autogenerado con `generate_symbol_index.py --check`, esquema de cierres y `collect_reports.py --strict`, ambos enganchados en `check_repo.py` (la CI solo ejecuta `check_repo.py`). `docs/GLOSSARY.md` queda curado a mano: tipos transversales, términos compartidos (§5) y notas de interpretación por módulo (§6).
- **(11) Multi-backlog:** `check_contracts.py`, `check_boundaries.py` y `check_repo.py` recorren todos los `docs/WAVE*_BACKLOG.json`; un ticket de la Oleada 2 puede consumir una salida de la Oleada 1 y `check_repo.py` verifica el par `test_file` + `oracle_test_file` de cada ticket.
- **(12) Clases de entrada:** las cuatro clases cerradas de `check_boundaries.py`, exigidas con `edge_classes_strict` en la Oleada 2 y cerradas como `enum` en `docs/ticket_reports/schema.json`.

### D. Compuerta de cierre de tanda (*Wave Gate*)
Al terminar cada tanda de 5–10 PRs (o antes de saltar de oleada):
1. Congelar nuevos worktrees.
2. Ejecutar suite completa en `main`: `python3 scripts/check_repo.py` + `clerk test --backend all` + `pytest tests/fuzzing` y ejecución de los golden tests Catala; añadir QuodBench tras su integración.
3. Limpiar worktrees, ramas fusionadas y stashes pendientes (cero deuda acumulada).
4. Solo con todo en verde se abre la siguiente tanda u oleada.
