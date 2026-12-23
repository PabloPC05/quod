# Recuperación de W4-IS-01 (2026-12-15)

Nota de la recuperación del ticket `W4-IS-01` (`Lis_value_corrections`, LIS arts. 12 y 13). No sustituye a
los cierres de rol de `docs/ticket_reports/`: los completa y deja a la vista qué se recuperó, qué se
corrigió y con qué evidencia. **Nada de esto es validación AEAT**: el ticket sigue como estaba en la cola.

## 1. Origen y entregas recuperadas

| Entrega | Rama local | Commits | Ficheros que toca |
| :--- | :--- | :--- | :--- |
| Coder | `wave-2c/W4-IS-01/coder` | `4b8b67ac`, `9acb1ab6` | el módulo, `test_lis_value_corrections.catala_en.md`, `W4-IS-01__coder.json` |
| Oracle | `wave-2c/W4-IS-01/oracle` | `1ccb078d`, `7e878677`, `ad84ace9`, `507caef5` | `test_lis_value_corrections_oracle.catala_en.md`, `W4-IS-01__oracle.json` |

Las dos ramas comparten el commit de origen `a045ab91` (ancestro de `origin/main`) y se han traído a esta
rama, basada en `origin/main` (`bf66ee8e`), con `git cherry-pick -x`, sin conflictos. No se reimplementa
nada: los ficheros son los que entregaron los dos roles, salvo la corrección del §3.

Cada entrega respeta su contrato de archivos por separado (`git diff --name-only origin/main...<ref>`
frente a lo que `orchestrate_wave2.allowed_files` declara para su rol: el Coder toca sus 3 y el Oracle
sus 2, coincidencia exacta). El diff de la rama cruzada contiene los cinco ficheros, así que
`verify-scope --role coder|oracle` sobre ella señala los del otro rol: es el comportamiento previsto del
cruce, para el que `AGENTS.md` §5.13 define `cross_check_wave2.py`.

## 2. La divergencia era una y era del Coder

Las dos entregas solo discrepan en el operador del plazo de seis meses del art. 13.1.a):

- El Coder contaba como transcurrido el propio día del aniversario (`accrual_date >= Date.add_round_down
  of due_date, 6 month`).
- El Oracle ciego espera el día siguiente, en cuatro casos: `Credit_Six_Months_Exact_Day`,
  `Credit_Leap_Day_Exact_Month`, `Credit_Month_End_Expiry_Day` y `Credit_Month_End_Clipped_Expiry_Day`.

Reproducido en esta rama antes de tocar nada: **115 de 119** en `interpret`, con esos cuatro en rojo y
ninguno más. En los backends compilados el programa de pruebas se detiene en la primera aserción fallida
(el día del aniversario), de modo que ejecuta 88 casos y deja 31 sin ejecutar: el «29 de 117» del informe
del Oracle es ese mismo artefacto sobre los 117 casos que había entonces.

## 3. Por qué se corrige el módulo y no el test

El criterio ya estaba fijado; lo que fallaba era el módulo.

1. **Texto fijado.** «Que haya transcurrido el plazo de 6 meses desde el vencimiento de la obligación»
   (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:580`, norma `LIS_27_2014`, sha256 `6c1ea52f…17ba`).
2. **Art. 5.1 del Código Civil** (`sources/aux/2026/BOE-A-1889-4763.md:128`, norma `CODIGO_CIVIL`, sha256
   `f205e308…a660`): los plazos de meses «se computarán de fecha a fecha» y, cuando en el mes del
   vencimiento no hay día equivalente, «el plazo expira el último del mes». El aniversario es el último
   día del plazo y se cuenta entero, así que «haya transcurrido» solo se cumple al día siguiente.
3. **ADR 011 §11** lo escribe con el operador estricto y con el nombre exacto de la definición:
   `accrual_date > Date.add_round_down of due_date, 6 month`. **ADR 003 §2.1** da ese mismo operador a la
   fórmula análoga («el período transcurrido entre F y G sea superior al año» → `G > add_round_down(F, 1
   year)`) y **§2.2** solo decide el recorte de fin de mes, que aquí se aplica tal cual.
4. **ADR 018 §9** reutiliza el criterio para el art. 27.2.a) LGT, y ese módulo ya está fusionado con `>`
   (`src/lgt/2026/lgt_late_filing_surcharge.catala_en.md:269`). No hay en el repositorio ningún módulo que
   compare un plazo de meses con `>=`.

No hace falta ADR nuevo ni enmendar ADR 011 o ADR 003: la duda del Oracle se resuelve en el sentido del
texto fijado, que es el sentido en que su propio informe la planteaba. Por eso los **119 casos del Oracle
no cambian**: pasan enteros con el módulo corregido.

## 4. Cambios de esta rama

- **Módulo** (`src/lis/2026/lis_value_corrections.catala_en.md`): `>` en lugar de `>=`, con la nota 2 del
  art. 13.1 y el comentario del `scope` reescritos, y las citas al texto fijado del BOE y al art. 5.1 CC.
  La `catala-metadata` congelada no se toca (sha256 `a153e481…62c0d`, recalculado sobre el bloque).
- **Tests del Coder** (`src/lis/tests/test_lis_value_corrections.catala_en.md`): `SixMonthsExact` y
  `MonthEndClamp` esperan no deducible el día del vencimiento del plazo, y `PublicLawEntity`,
  `PublicLawEntityInProceedings`, `GlobalEstimate` y `OneCentLoss` se devengan el día siguiente
  (`|2026-08-01|`) para seguir probando la exclusión del ordinal 1.º, la del ordinal 3.º y el céntimo con
  el plazo ya cumplido. 64 de 64.
- **Cierres** (`docs/ticket_reports/`): la decisión del art. 13.1.a) del Coder corregida y la corrección
  documentada con sus comprobaciones; el cierre del Oracle re-depositado sin la duda de severidad alta, con
  el relato del cruce y las cuatro ejecuciones en verde; cierre del **Auditor** nuevo con la verificación
  del texto, del operador, del redondeo y de los contratos.

## 5. Puertas ejecutadas (local, Catala 1.3.2 por Nix con `scripts/clerk_slot.sh`)

| Puerta | Resultado |
| :--- | :--- |
| `clerk typecheck` | OK |
| Oracle, `interpret` | 119 de 119 |
| Coder, `interpret` | 64 de 64 |
| Oracle y Coder, `ocaml` / `python` / `c` | 119 de 119 y 183 de 183 en cada backend |
| `check_legal_text.py --file <módulo>` | OK (89 párrafos, 83 idénticos, 2 avisos de condiciones `not` literales) |
| `check_legal_text.py` completo | OK (9230 párrafos, 6296 idénticos, 28 avisos) |
| `check_boundaries.py` | OK (238/244 tickets con las tres fronteras, 301/301 con sus clases) |
| `check_contracts.py` | OK (105 mismatch, 709 pending, 28 avisos registrados) |
| `collect_reports.py --strict` | OK (785 informes, 0 errores, 0 avisos, 0 dudas altas, 0 que exijan ADR) |
| `check_repo.py` (completo) | OK (49 avisos) |

**Limitaciones explícitas.** GitHub Actions está bloqueado por facturación: todo lo anterior es local, con
Nix y las dos plazas de `clerk_slot.sh`. No se ha ejecutado fuzzing (`edge_classes_strict` se satisface con
los tests, y la puerta de fronteras lo comprueba) ni `tests/golden_aeat/` frente a la AEAT. El módulo
arrastra un aviso de Catala por el `internal maximum_amortisation_years` sin uso, documentado por el Coder
en `9acb1ab6`: es del contrato congelado, no de esta corrección.

## 6. Lo que esta recuperación no hace

- No cambia `docs/PLAN.md`, el scheduler, el billing ni ninguna protección.
- No mueve el estado de la cola: `docs/COVERAGE.md:378` sigue en `pendiente` y el ticket no se marca
  validado por la AEAT. Eso lo decide el Integrador al fusionar.
- No altera una sola expectativa del Oracle ni de su recuento de 119 casos.
- No enmienda ADR aceptados.

## 7. Para el Integrador

1. **ADR 003 (cierre).** Su párrafo de deuda documental dice que el Código Civil no está fijado en
   `sources/MANIFEST.json`; ya lo está (`CODIGO_CIVIL`), y este módulo lo cita con su línea. Corregir la
   frase es una enmienda documental que decide el Planner.
2. **Art. 12.1.b) con 0 años.** El caso del Oracle `Constant_Years_0_Divisor_Safe` asevera un porcentaje de
   1,5, fuera del rango `[0, 1]`, después de que el mismo informe retirase el caso de 1 año por ese motivo.
   Es un dato fuera de dominio y ninguna expectativa se ha tocado; conviene que la tensión la cierre el
   Planner o el Integrador.
3. **Art. 13.2.b) 2.ª.** La duda del Coder figura abierta en su cierre y cerrada en el del Oracle; el código
   sigue la letra del BOE y no hay divergencia de resultado. Es un estado dispar entre cierres.
4. **W4-IS-07** (`Lis_taxable_base`) **sí depende formalmente de este ticket**: su `depends_on` en
   `docs/wave4_backlog/sociedades.json` es
   `["W4-IS-01", "W4-IS-02", "W4-IS-03", "W4-IS-04", "W4-IS-05"]` (en el momento de esta recuperación
   eran cuatro; la revisión r3 del ADR 038 añadió `W4-IS-04` y dejó su efecto declarado en
   `dependency_effects`), y `W4-IS-08` depende a su vez de `W4-IS-07`. La entrega de `W4-IS-07` no puede
   cerrarse como independiente de esta: el módulo consume las correcciones de los arts. 12 y 13 como
   entradas agregadas del llamador (`tax_adjustments`), y el backlog ya había fijado esa dependencia
   antes de esta recuperación. `W4-IS-01` no depende de ningún otro ticket (`depends_on: []`), pero eso
   no convierte a `W4-IS-07` en independiente de él: la dirección de la dependencia es la contraria.

## 8. Independencia de la auditoría

El cierre `docs/ticket_reports/W4-IS-01__auditor.json` se ha redactado en la **misma rama y por el
mismo agente** que ejecutó la recuperación y la corrección del operador del art. 13.1.a). Verifica
texto, operador, redondeo y contratos, y sus tres dudas de severidad baja son hallazgos reales, pero
**no es una auditoría ciega independiente**: el Auditor del flujo de cuatro roles no ha visto esta
entrega por separado y el cierre no puede presentarse como tal. Para que `W4-IS-01` pase a
`auditado` hace falta una pasada nueva de un auditor que no haya escrito ni corregido el módulo, con
los criterios del repositorio. Mientras tanto el ticket sigue en `pendiente` en `docs/COVERAGE.md`.
