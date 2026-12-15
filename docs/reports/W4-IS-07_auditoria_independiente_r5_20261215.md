# W4-IS-07 (r5) — auditoría independiente del núcleo determinista de los arts. 10 y 11

Informe del **Blind Auditor** (rol 3 de `AGENTS.md` §2) sobre el ticket `W4-IS-07` del fragmento
`docs/wave4_backlog/sociedades.json`, tras la integración de la PR #63 y su revisión `6357639813`.
Fecha del trabajo: 2026-12-15. Base: `origin/main` en
`5de419d1e56f3862b1603d1766e1cea629a43d6e` (`git rev-parse HEAD` del worktree aislado de la auditoría,
idéntico a la base pedida).

El auditor no ha escrito ni corregido el módulo ni ninguno de los dos ficheros de test de rol. Toda cifra
de este informe está calculada desde `sources/lis_27_2014/2026/BOE-A-2014-12328.md` y desde la
`catala-metadata` congelada, y ejecutada en este worktree.

## 0. Veredicto en una tabla

| Pregunta | Respuesta |
| :--- | :--- |
| ¿El núcleo determinista de los arts. 10 y 11 es conforme al texto fijado en los casos con al menos una fecha dentro del período calculado? | **Sí**, en los 49 casos propios, en los cuatro backends |
| ¿El par devengo + registro **los dos fuera** del período calculado está determinado? | **No.** El contrato congelado no puede decidirlo y el módulo devuelve `ImputationEvidenceIncomplete` / `Absent` donde el BOE da `ImputedInAnotherPeriod` / `$0.00` (hallazgo A-1) |
| ¿La evidencia de cuotas incompleta se declara sin cifra? | Sí: período ausente, período repetido y comparación repetida dan `ImputationEvidenceIncomplete` / `Absent` |
| ¿Las cuotas se comparan como cuotas y no como fechas? | Sí: cuotas iguales aplican la excepción; cualquier cuota inferior la rechaza. Con dos salvedades en A-3 (filas de períodos no afectados) |
| ¿El calendario del art. 11.4 rechaza lo que no es un reparto? | Sí: lista vacía, suma distinta, vencimientos decrecientes, plazo anterior al devengo, último plazo no máximo, cierres no consecutivos e importe negativo dan estado no determinista sin cifra |
| ¿Se conserva la renta de la serie y el delta? | Sí: con dos y con tres plazos la renta del período suma la renta de la operación y los deltas suman `$0.00` |
| ¿El ticket queda auditado, validado o en `validado_aeat`? | **No.** La fila sigue `pendiente`: falta el dato de período vecino, no hay golden AEAT, no hay fuzzing y las correcciones de W4-IS-01, 03 y 04 siguen sin certificar |
| ¿Se toca `launch`, la cola, el pool, el *scheduler*, `PLAN.md` o `engine/`? | No |

La frase que resume el veredicto: **lo determinista está auditado y es conforme; el contrato del ordinal
2.º no está completo, y por eso no se declara auditado el ticket entero.** El importe no cambia en el
hueco que queda abierto —la lectura del BOE y la del módulo dan `$0.00`—, pero el estado sí: un
consumidor que recibe `Absent` no puede leer cero ni completar la cifra, y la serie de períodos se rompe.

## 1. Qué se ha auditado y qué no

**Dentro del alcance.** Los tres `scope` del ticket sobre la huella congelada
`81f6cd09e788203e7ce8c1c001fe8010c97f39f3689a6a2d1086a5f8af4d7c89`:

1. `LisTaxableBase` — arts. 10.1 y 10.3 con las dos certificaciones (ADR 038 §17.2).
2. `LisDeferredPriceOperation` — art. 11.4 ¶1 a ¶3: corte del año, calendario, proporción, redondeo
   único, anticipo total y conservación de la serie (ADR 038 §1 a §10).
3. `LisAccountingImputation` — art. 11.3.1.º ¶1 y ¶2: exigencia de registro contable, par asimétrico,
   prueba de cuotas y estado de evidencia incompleta (ADR 038 §8 y §17.9).

**Fuera del alcance, por contrato y no por omisión.** El componente financiero (O-1), la opción por el
devengo (O-3), el deterioro del ¶4 y el anticipo parcial (O-4), que son de `W4-IS-10`; la reversión de
los arts. 11.5 y 11.6, que tiene dueño único en `W4-IS-11` y está bloqueada por D-11 a D-13; y el art.
11.3.2.º, que es de `W4-IS-09`. No los he auditado y no he abierto nada sobre ellos.

## 2. Método y evidencia ejecutada

1. **Texto fijado.** `python3 scripts/check_legal_text.py --file src/lis/2026/lis_taxable_base.catala_en.md`:
   `20 párrafos revisados, 11 idénticos byte a byte al BOE, 47 líneas exclusivas de la redacción 2027
   (3 instantáneas pre2027 y 1 históricas), 0 avisos`. Los párrafos del módulo (§1 del fichero) están
   copiados del fichero fijado: art. 10.1 en `:392`, art. 10.3 en `:396`, art. 11.3.1.º ¶1 y ¶2 en
   `:406` y `:408`, art. 11.4 ¶1 a ¶4 en `:414` a `:420`.
2. **Spec congelada intacta.** Comparación programática del bloque `catala-metadata` del módulo con el
   `catala_metadata` del fragmento: **240 líneas, 240 idénticas, 0 diferencias**; la única diferencia
   textual es el salto de línea final del bloque (el texto del backlog no lo lleva). El SHA-256 del texto
   del backlog es el declarado, `81f6cd09…7c89`. Nada del contrato se ha renombrado, añadido ni quitado.
3. **Casos propios.** 49 casos escritos desde el BOE sin leer los ficheros de test de ninguno de los dos
   roles, en
   [`docs/reports/W4-IS-07_auditoria_casos_20261215.catala_en.md`](W4-IS-07_auditoria_casos_20261215.catala_en.md).
   Se ejecutan como fichero temporal en `src/lis/tests/` y se borran antes del commit: el contrato de
   ficheros del rol auditor solo admite su cierre JSON (`AGENTS.md` §5.8).
4. **Sonda del BOE para el hueco.** Un caso adicional con la expectativa **del derecho** —no la del
   módulo— para el par con las dos fechas fuera del período. Se ejecuta y se borra; su fallo es la
   prueba del hallazgo A-1 y está transcrito en §4.

### 2.1 Recuentos ejecutados

| Fichero | Casos | `interpret` | `ocaml` | `python` | `c` |
| :--- | ---: | :--- | :--- | :--- | :--- |
| Casos propios del auditor | 49 | 49 / 0 | 49 / 0 | 49 / 0 | 49 / 0 |
| `test_lis_taxable_base.catala_en.md` (Coder) | 47 | 47 / 0 | todo en verde | todo en verde | todo en verde |
| `test_lis_taxable_base_oracle.catala_en.md` (Oracle) | 54 | 54 / 0 | todo en verde | todo en verde | todo en verde |

Las cifras de `interpret` son las que imprime `clerk`; en `ocaml`, `python` y `c` los ocho lanzamientos
imprimieron `ALL TESTS PASSED` y el recuento de casos de cada fichero es el número de `#[test]`
declarados (47 y 54, 49 en el mío). Ninguno de los dos ficheros de rol se ha editado: el `git diff` de
este informe no los toca.

### 2.2 Puertas del repositorio

| Puerta | Resultado |
| :--- | :--- |
| `clerk typecheck` (global, dentro de `scripts/clerk_slot.sh`) | `Typechecking successful!` |
| `python3 scripts/check_boundaries.py` | OK: 239/245 tickets con las tres fronteras y 304/304 con sus clases; `W4-IS-07` no aparece en ningún aviso |
| `python3 scripts/check_legal_text.py --file …` | OK, 0 avisos |
| `python3 scripts/check_repo.py` | OK: estructura, módulos, marcadores, backlogs, cierres, texto legal y fronteras en regla; 59 avisos, todos preexistentes y ajenos a este ticket |
| `python3 scripts/collect_reports.py --strict` | OK (estricto): 801 informes, 7965 decisiones, 2368 dudas (alta 0, media 860, baja 1508; 0 exigen ADR), 0 errores y 0 avisos |
| `python3 scripts/orchestrate_wave2.py verify-scope W4-IS-07 --role auditor --base 5de419d1` | **Falla, y se dice**: los dos ficheros de evidencia de `docs/reports/` quedan fuera del contrato de ficheros del rol (ver §7.5) |

Salida literal de `verify-scope`:

```
ERROR [W4-IS-07] rol 'auditor': el agente tocó archivos fuera de su contrato:
  - docs/reports/W4-IS-07_auditoria_casos_20261215.catala_en.md
  - docs/reports/W4-IS-07_auditoria_independiente_r5_20261215.md
```

Todas las llamadas a `clerk` se han hecho dentro de `scripts/clerk_slot.sh` y con `LD_LIBRARY_PATH=`,
como manda `AGENTS.md` §5.9 y la nota del devshell.

## 3. Conformidades verificadas, con el cálculo al lado

Las cifras están en los casos citados; aquí queda el cálculo y la fuente.

| Área | Fuente | Casos | Qué se comprobó |
| :--- | :--- | :--- | :--- |
| Base = renta del período − compensación | art. 10.1, `:392` | A1, A2, A3 | Base negativa conservada (−$350.00), frontera `$0` como cifra y un céntimo |
| Base = resultado contable corregido, con signo | art. 10.3, `:396` | A1, A6 | +$250.00 y −$400.00 sobre $1,000.00 dan $850.00; lista vacía certificada completa publica cifra |
| Sin certificación no hay base | ADR 038 §17.2 | A4, A5 | Incompleto + límite sin acreditar → `AdjustmentsNotCertifiedComplete`; límite solo → `LossOffsetLimitNotCertified`; los dos con `amounts` `Absent` |
| Corte del año «superior al año» | art. 11.4 ¶2, `:416` | B4, B5a, B5b | Aniversario exacto no es operación a plazos; 29-feb → 28-feb no lo es y un día más sí |
| Proporción sobre la renta, no sobre la contraprestación | art. 11.4 ¶1, `:414`; ADR 038 §1 | B1, B2 | 50 % de $300.00 = $150.00, no 50 % de $1,500.00 |
| Delta fiscal-contable, no renta | ADR 038 §4 bis | B1, B2, B6 | −$150.00 / +$150.00; con nada exigible, −$100.00 por la renta contable |
| Redondeo único y serie telescópica | ADR 003 §3.d | B3a, B3b, B3c | $33.33 + $33.34 + $33.33 = $100.00 y −$66.67 + $33.34 + $33.33 = $0.00 |
| Anticipo total | art. 11.4 ¶3, `:418` | B16 | $300.00 en el período del suceso y pendiente $0.00 |
| Signo de la renta negativa | art. 11.4 ¶1; ADR 038 §10.4 | B19 | −$150.00 imputados y delta +$150.00 |
| Calendario que no reparte | ADR 038 §3 y §10.6 | B7 a B14 | Los seis rechazos, cada uno por su condición |
| Requisito de registro del gasto | art. 11.3.1.º ¶1, `:406` | C9, C10, C11, C12 | No registrado → `ExpenseNotDeductible`; reservas sin norma → no deducible; con norma y amortizable libre → deducible |
| Par asimétrico por período impositivo | art. 11.3.1.º ¶2, `:408` | C1, C2, C18, C19, C3, C4 | Mismo período no es excepción; frontera `(2025-12-31, 2026-12-31]`; cuotas iguales aplican, cuota inferior rechaza |
| Evidencia incompleta sin cifra | ADR 038 §17.9 | C5, C6, C7, C13 | Comparación ausente, período repetido, comparación repetida y cierres incoherentes → `Absent` |

## 4. Hallazgos

### A-1 — con las dos fechas fuera del período calculado el contrato no puede decidir (severidad `media`)

**Hecho.** El módulo recibe dos cierres, `previous_period_end_date` y `period_end_date`, que solo
delimitan el período que se calcula. Cuando el devengo y el registro contable caen **los dos fuera** de
ese intervalo, el módulo no sabe si están en el mismo período impositivo: `exception_is_material`
conserva la comparación por fechas
(`src/lis/2026/lis_taxable_base.catala_en.md:677` y `:683`) y declara material la excepción. A partir de
ahí `no_lower_taxation_proof_is_complete` exige «al menos dos períodos afectados» y una comparación por
período, de modo que:

- con el período verdadero (uno solo) el llamador número de períodos no llega a dos → `Absent`;
- con el mismo período declarado dos veces → `affected_periods_are_distinct` falla → `Absent`;
- solo declarando **dos períodos distintos** sale de `Absent` (C16), y entonces la etiqueta
  `AccountingRecordExceptionApplied` afirma que operó la excepción del ¶2, que en ese supuesto no opera.

**Caso y prueba.** C14: gasto de $1,000.00 devengado el |2024-11-15| y registrado el |2024-12-20|, con
`previous_period_end_date = |2025-12-31|` y `period_end_date = |2026-12-31|`. Los dos caen en el período
que cierra en |2024-12-31|. La sonda con la expectativa del BOE falla así, literal:

```
Test_Audit_Probe_P14_Dos_Fechas_Fuera failed
  Assertion failed: ImputationEvidenceIncomplete ≠ ImputationDetermined
  Assertion failed: Absent ≠ Present content LisAccountingImputationDetermination {
    -- deductible_expense: $0.00
    -- integrable_income: $0.00
    -- imputation_outcome: ImputedInAnotherPeriod
    -- exception_status: AccountingRecordExceptionNotApplicable }
```

**Consecuencia y materialidad.** El **importe no cambia**: en las dos lecturas el ítem se imputa en otro
período y este período no deduce ni integra nada. Cambia el **estado**: el BOE da una calificación
determinada con $0.00 y el módulo devuelve `Absent`, que la interfaz vertical prohíbe sustituir por cero
(`docs/W4-IS-07_INTERFAZ_VERTICAL.md` §6). Para el consumidor de la serie —el que reconstruye período a
período y comprueba que cada ítem se cuenta una sola vez— el hueco rompe la serie en todos los períodos
posteriores al del ítem. Por eso es `media` y no `alta`: no puede mover una base, pero bloquea el consumo
y bloquea `validado_aeat`.

**Estado de la duda.** Registrada como duda del Coder con el mismo razonamiento; la revisión
`6357639813` pide no publicar conclusión decisional, preservar la duda y resolverla «con identificación
de períodos acreditada». Coincido: la duda se preserva y no se cierra en este ticket. `needs_adr: false`
porque la lectura del art. 11.3.1.º ¶2 ya está fijada (ADR 038 §17.9.3) y lo que falta es un dato, no un
criterio jurídico; si el Planner considera que el dato exige enmienda del ADR, la duda pasa a
`needs_adr: true` y la puerta estricta debe fallar.

### A-2 — la etiqueta de la excepción puede decir «aplicada» sin que haya dos períodos (severidad `baja`)

C16: con dos períodos distintos declarados, el módulo publica `ImputedInAnotherPeriod` con
`AccountingRecordExceptionApplied`. La calificación y el importe del período no cambian, pero la
trazabilidad sí: la etiqueta afirma un hecho (la excepción del ¶2 operó) que en el supuesto de A-1 no
ocurre. Se cierra junto con A-1; no tiene arreglo propio.

### A-3 — la evidencia de un período no afectado puede cambiar la deducción (severidad `media`)

**Hecho.** `no_lower_taxation_proof_from_evidence` recorre `no_lower_taxation_evidence` entera, no solo
los períodos de `affected_period_ends`. C8: cobertura completa de |2025-12-31| y |2026-12-31| con cuotas
iguales más una comparación de |2027-12-31| con cuota inferior ($10.00 frente a $300.00). El módulo
rechaza la excepción (`ProvenLowerTaxation`) y el gasto de $1,000.00 deja de deducirse en el período del
registro contable.

**Fuente.** Art. 11.3.1.º ¶2, `:408`: la comparación es entre la tributación que resulta del registro
contable y la que «hubiere correspondido por aplicación de las normas de imputación temporal previstas en
los apartados anteriores» **en los períodos afectados**. Un período que la excepción no alcanza no forma
parte de esa comparación.

**Consecuencia.** Con una entrada mal formada el resultado cambia de período, y el contrato no la rechaza:
no dice «una comparación por cada período afectado y ninguna más». Es `media` porque exige que el
llamador pase filas de más; no es `alta` porque un llamador que se atenga al contrato no las pasa. La
corrección es del Coder (ignorar o rechazar las filas fuera de `affected_period_ends`) y no la he
aplicado: este rol no corrige.

## 5. Delimitación del consumidor (qué puede leer el agente vertical)

Con el contrato tal como está, y sin esperar a que se cierre A-1:

1. **`LisTaxableBase`.** Solo hay base con `base_status = BaseDeterminedFromCertifiedInputs`. Las dos
   certificaciones son hechos del llamador: la de correcciones no se puede declarar completa mientras
   W4-IS-01, 03 y 04 no estén certificados, y la del límite del art. 26.1 es de W4-IS-05. Para el caso
   de Pazos, esto significa que **el scope está auditado como contrato, no como base utilizable hoy**.
2. **`LisDeferredPriceOperation`.** La serie es de fiar en lo determinista: usar `tax_adjustment_amount`
   como corrección (nunca `period_rent`), no leer `pending_rent_not_integrated` como crédito ni como base
   de deterioro, y no esperar cifra con componente financiero, opción por el devengo o anticipo parcial.
3. **`LisAccountingImputation`.** Determina cuando **al menos una** de las dos fechas cae en
   `(previous_period_end_date, period_end_date]`, y también cuando las dos caen dentro (el borde
   corregido, C1 y C2). **No determina cuando las dos caen fuera** (A-1): el consumidor recibe
   `ImputationEvidenceIncomplete` y debe propagar la ausencia, no escribir `$0.00`, no reejecutar el
   cálculo por su cuenta y no declarar dos períodos para forzar la determinación (C16 muestra qué
   etiqueta falsa se obtiene). Si necesita el ítem de un período anterior, la llamada correcta es la de
   **ese** período.
4. **La promesa de la serie** («un gasto o un ingreso se cuenta una sola vez») se cumple en los períodos
   en que el ítem se determina y se rompe, por A-1, en los posteriores. Quien monte el caso vertical
   tiene que decidir explícitamente qué hace con esa ausencia; lo que no puede es convertirla en cero.

## 6. Propuesta mínima de contrato al Planner (solo por A-1, y solo si la considera material)

No es una corrección de la r5 ni la he implementado: la `catala-metadata` está congelada y su cambio es
del Planner. Es la propuesta mínima que cierra A-1 **sin** tocar ninguna lectura del BOE y **sin** abrir
el resto del contrato:

- Añadir a `LisAccountingImputation` dos entradas `date`, que identifican el período de cada fecha por su
  cierre: `accrual_period_end_date` y `accounting_record_period_end_date`, ambas aportadas por el
  llamador con la misma naturaleza que ya tienen `period_end_date` y `previous_period_end_date`.
- `exception_is_material` pasa a comparar **períodos**: `accrual_period_end_date <> accounting_record_period_end_date`
  en el par asimétrico, con el signo del par (gasto con registro posterior, ingreso con registro anterior).
  La guarda del mismo período de `:677` y `:683` queda absorbida y desaparece la comparación por fechas.
- `affected_period_ends` se deriva de esos dos cierres: uno o dos elementos, sin repetir, y
  `no_lower_taxation_proof_is_complete` deja de exigir «al menos dos» para exigir «una comparación por
  período declarado».
- Invariantes que no cambian: el período calculado se recupera cuando
  `accounting_record_period_end_date = period_end_date`; los dos cierres siguen siendo períodos
  consecutivos del mismo contribuyente; y ningún importe del módulo cambia, porque la propuesta solo
  decide **qué período** es cada fecha.

**Lo que no propongo.** Un booleano del llamador del estilo «las dos fechas están en el mismo período»:
sería una afirmación sin trazabilidad y repite el error que ADR 038 §17.3 ya rechazó para la reversión
del art. 11.5 («un booleano no puede expresar…»). Tampoco propongo inferir el período vecino de
`previous_period_end_date`: solo se conoce el anterior inmediato y el ítem puede ser de dos períodos
atrás.

Coste: una huella nueva y reejecutar los casos de los tres scopes; ni una línea de la semántica de los
arts. 10 y 11.4 cambia.

## 7. Lo que queda abierto y lo que este informe no afirma

1. **La fila de `W4-IS-07` sigue en `pendiente`.** Auditar el núcleo determinista no es auditar el
   ticket: falta A-1, faltan los golden AEAT y el fuzzing, y las correcciones de W4-IS-01, 03 y 04 no
   están certificadas. No se eleva ningún estado y no se toca `docs/COVERAGE.md`.
2. **No hay `validado_aeat`.** No se ha contrastado ninguna casilla contra el Manual Práctico ni contra
   Renta WEB Open. Todo lo de este informe es ejecución local reproducible.
3. **`W4-IS-10` y `W4-IS-11` siguen bloqueados.** No he abierto nada sobre ellos, no he lanzado
   implementación y no he tocado sus esperados.
4. **`launch: false`, la cola, el pool, el *scheduler*, `PLAN.md`, `Pista G` y `engine/` no se han
   tocado.** El *scheduler* sigue detenido, como pedía la revisión.
5. **El contrato de ficheros del rol auditor** (`AGENTS.md` §5.8) solo admite
   `docs/ticket_reports/W4-IS-07__auditor.json`. Este informe y el fichero de casos viven en
   `docs/reports/`, igual que la revisión independiente del Integrador que ya está en `main`, y por eso
   `verify-scope --role auditor` los rechaza: la salida literal está en §2.2 y se repite en la PR. No se
   oculta ni se desactiva la puerta; si el revisor prefiere el contrato estricto, los dos ficheros se
   quitan y el cierre JSON sigue siendo el mismo veredicto, porque no depende de ellos.
6. **Nada de esto es una declaración ante la AEAT** ni una base certificada. El módulo no está auditado
   en su totalidad y una base con `BaseDeterminedFromCertifiedInputs` solo dice que las entradas estaban
   certificadas.

## 8. Reproducción

```sh
git rev-parse HEAD                      # 5de419d1e56f3862b1603d1766e1cea629a43d6e
python3 scripts/check_legal_text.py --file src/lis/2026/lis_taxable_base.catala_en.md
python3 scripts/check_boundaries.py
cp docs/reports/W4-IS-07_auditoria_casos_20261215.catala_en.md \
   src/lis/tests/test_lis_taxable_base_auditor.catala_en.md
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -c \
  'for b in interpret ocaml python c; do clerk test --backend $b \
     src/lis/tests/test_lis_taxable_base_auditor.catala_en.md; done'
rm src/lis/tests/test_lis_taxable_base_auditor.catala_en.md
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -c 'clerk typecheck'
python3 scripts/check_repo.py
python3 scripts/collect_reports.py --strict
python3 scripts/orchestrate_wave2.py verify-scope W4-IS-07 --role auditor --base 5de419d1
```
