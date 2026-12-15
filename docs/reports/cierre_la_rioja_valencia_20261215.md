# La Rioja y Comunitat Valenciana: dos cierres de La Rioja y el cruce ciego de `W2-CV-24`

- **Fecha:** 2026-12-15
- **Base:** `origin/main` = `657b40b2` (merge de la PR #38). Sin commits locales previos.
- **Rama:** `coverage/next-rioja-valencia-next-20261215`, worktree propio.
- **Alcance:** Oleada 2, La Rioja (`docs/wave2_backlog/la_rioja.json`: `W2-LR-04`, `06`, `09`, `11`,
  `12`, `13`, `14`) y Comunitat Valenciana (`W2-CV-24`). **No se toca ninguna otra comunidad
  autónoma** ni ningún fichero compartido fuera de las dos filas de `docs/COVERAGE.md`, los dos
  cierres de auditor de La Rioja y este informe.

## 1. Punto de partida: qué no se ha repetido

`docs/reports/coverage_la_rioja_20261215.md` cerró cuatro tickets (`W2-LR-02`, `03`, `07`, `10`) y
dejó escritas las razones por las que otros siete seguían `pendiente`. Este informe **no repite** esa
pasada: no se reauditan los cuatro cerrados, no se vuelven a ejecutar los backends de los módulos
cuyo código no cambia y no se reabre el diagnóstico de `W2-LR-01`. Se trabaja solo sobre las cinco
filas que quedaban con una acción pendiente.

Tampoco se repite el trabajo que ya existía en las dos ramas de `W2-CV-24`: se han recuperado tal
cual, sin escribir una línea nueva ni en el módulo ni en los tests.

## 2. La Rioja: `W2-LR-09` y `W2-LR-12` pasan a `auditado`

### 2.1 `W2-LR-09` — `LaRioja_emancipated_young_deductions`: el contrato decía lo contrario que el código

El cierre de auditor anterior (`W2-LR-09__auditor.json`, base `91b1410c`) dejaba una duda de
severidad `media`: el contrato de `annual_expenses` decía «ya atribuidos al declarante»
(`larioja_emancipated_young_deductions.catala_en.md:209`) mientras el *scope* prorratea entre los
convivientes con derecho (`:270-274` y `:320-324`), y `LaRioja_tax_liability` avisa de que cada
*scope* de deducción recibe los importes «sin prorratear»
(`larioja_tax_liability.catala_en.md:185`). Un llamador que leyera el contrato al pie de la letra
dividía dos veces: 1.000,00 al 30 % con dos convivientes daban 75,00 en vez de 150,00.

**Cambio (solo prosa, cero líneas dentro de los bloques ```` ```catala ````):** la frase pasa a
«**sin prorratear** entre los convivientes con derecho» y explica que el reparto «por partes
iguales» lo hace el propio *scope* con `taxpayers_sharing_deduction`, con el ejemplo discriminante
(150,00 en dos frente a los 75,00 de la doble división). Es el cambio que el propio Auditor proponía
y no entra en el contrato congelado, así que no toca la `catala-metadata`.

Se corrige además la decisión 7, que afirmaba un suelo «otra vez en el resultado» que el código no
tiene: el suelo está en los operandos (`Decimal.max of 0.0` antes del prorrateo) y el producto no
puede cambiar de signo porque la fracción de reparto está en `(0, 1]`.

**Casos discriminantes:** ya existían y no se han tocado. `Test_W2LR09_Coder_Internet_Prorrateo_Dos`
fija 1.000,00 al 30 % entre dos en **150,00** (la doble división daría 75,00) y
`…LuzGas_Prorrateo_Dos` fija 1.200,00 al 25 % entre dos en **150,00**. Los dos valen lo mismo antes y
después del cambio: lo que se arregla es el contrato, no la aritmética.

### 2.2 `W2-LR-12` — `LaRioja_sport_and_ela_deductions`: el tope se prorrateaba en `money`

El cierre anterior dejaba la duda de que la decisión 4 afirma que el prorrateo del tope «se hace en
`decimal`» mientras el código lo hacía sobre `money` (`$300.00 * (1.0 / n)` y `$2,000.00 * (1.0 / n)`),
donde el producto ya redondea a céntimos antes del `Money.min`. El módulo vecino **`W2-LR-10`**
—`auditado`— compone sus topes en `decimal` (`larioja_young_home_deductions.catala_en.md:253` y
`:379-381`), así que la lectura conforme a ADR 003 §3.d.1 y coherente con La Rioja es la de la
decisión 4, no la del código.

**Cambio:** las dos magnitudes que compara el `Money.min` —el tope prorrateado y el importe
prorrateado— se componen ahora en `decimal` sobre la misma fracción `share` y se convierten a `money`
una sola vez cada una:

```
  consequence equals
    let share equals
      1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))) in
    Money.max of $0,
      (Money.min of
        ($1.00 * (300.00 * share)),
        ($1.00 * ((Decimal.sum of expense_amounts) * share)))
```

**No mueve un céntimo, y se demuestra:** `Money.min` y el redondeo son monótonos, de modo que
`min(redondeo(T ÷ n); redondeo(D ÷ n))` es `redondeo(min(T; D) ÷ n)`. La auditoría lo comprobó con un
barrido de **192 combinaciones** (topes de 300,00 y 2.000,00 × 8 importes × n = 1…12) con **0
discrepancias**. Aun así el cambio importa: deja el redondeo en el último paso de cada magnitud legal
y no en un importe intermedio de reparto, que es la regla que la AEAT sostiene (ADR 003 §3.d).

**Casos discriminantes nuevos** (4): `Art32_17_Proration_Seven_Cap_Rounds` (**42,86**),
`…_Seven_Below_Cap` (**30,04**), `Art32_18_Proration_Seven_Cap_Rounds` (**285,71**) y
`…_Seven_Below_Cap` (**71,43**). Con siete contribuyentes el tope prorrateado lleva fracción de
céntimo (300,00 ÷ 7 = 42,857…; 2.000,00 ÷ 7 = 285,714…), que es el único sitio donde el reparto del
tope se puede ver; en un caso decide el tope y en el otro el importe. Aserciones del fichero: 49 → 53,
con **0 eliminadas**. El test del Oracle no se toca.

**Cierre:** los dos cierres de auditor se rehacen contra el commit del Coder (`172089e7`) y sustituyen
a los de la base `91b1410c`. Registran `check_legal_text.py` con 0 avisos (29 párrafos y 25 idénticos
en `W2-LR-09`; 30 y 14 en `W2-LR-12`), el SHA-256 del bloque `catala-metadata` frente al congelado
(**idéntico** en los dos: `4c4a2957…daf4a4` y `ad7d4758…3139be`), las fronteras y clases de borde, la
aritmética exacta de los cuatro casos nuevos y el barrido de equivalencia. **No queda ninguna duda de
severidad `alta` ni ninguna que exija ADR**; siguen abiertas dos dudas **de interfaz, no de código**:
los 6 meses de antelación del contrato (`W2-LR-09`, `baja`) y los 65 años (`W2-LR-12`, `media`),
porque la `catala-metadata` congelada recibe booleanos ya resueltos por el llamador.

Las dos filas pasan a `auditado` en `docs/COVERAGE.md`. **Ninguna pasa a `validado_aeat`:** falta el
contraste al céntimo contra ≥ 2 casos del Manual Práctico o de Renta WEB Open y falta el fuzzing de la
Wave Gate.

## 3. La Rioja: `W2-LR-06`, la frontera «de 0 a 3 años» no es ejercitable (documentado, sigue `pendiente`)

El Auditor pedía «frontera efectiva» para el umbral de edad del art. 32.5. Comprobado el alcance real:
**no se puede hacer sin cambiar la espec.** La `catala-metadata` congelada de `W2-LR-06` no declara
ninguna fecha —solo `qualifying_months` (0 a 12) y `deductible_childcare_expenses`—, porque el
precepto exige que el último día de cada mes concurran la residencia y la edad, y la edad la acredita
el llamador. Los casos `Test_W2LR06_325_Tres_Anos_*` fijan la **consecuencia** sobre el número de
meses (12, 11 y 5) y las fechas de nacimiento que los acompañan son documentales.

Peor: `scripts/check_boundaries.py` da la clase `boundary_dates` por cubierta con cualquier fecha
literal del fichero, así que su verde **no acredita** que la frontera esté probada. Se ha escrito en
la decisión 7 del módulo y en un aviso del preámbulo del test, y el ticket sigue `pendiente`: hacerla
efectiva exige una entrada de fecha en la interfaz (Planner), no un cambio del Coder.

## 4. La Rioja: `W2-LR-04`, la contradicción es aparente y no se retoca ningún esperado

El cierre anterior decía que el fichero del Oracle se contradecía: los casos 2.2 a 2.15 afirman la
mitad (300,00 / 375,00) sobre entradas con `other_parent_child_order: Absent` y divisor 2, mientras el
caso 2.12 con `Absent` y divisor 1 da el importe íntegro.

**Verificado contra el BOE fijado, la contradicción no es de importes ni de Derecho:**

- Art. 32.1, párrafo segundo (`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:457`): «**Cuando** los
  hijos […] **convivan con ambos progenitores o adoptantes**, el importe de la deducción **se
  practicará por mitad** […], **salvo** que estos tributen presentando una única declaración conjunta,
  en cuyo caso se aplicará […] **la totalidad** del importe». La mitad está condicionada; el íntegro
  es el caso general.
- El divisor es la interfaz congelada de esa condición:
  `larioja_birth_and_adoption_deduction.catala_en.md:45-47` define «2 en las declaraciones
  individuales de los dos progenitores y 1 en la conjunta».
- `:459` resuelve la conjunta con órdenes distintos: «la deducción será **la suma de lo que a cada uno
  correspondería si la declaración fuera individual**».

Los 30 bloques del Oracle están **aritméticamente bien** (recalculados uno a uno). Lo que está mal
—en 14 de ellos: `2.1` a `2.11`, `2.15`, `5.2` y `5.3`— es la **codificación de la entrada**: declaran
`Absent`, que la propia spec define como «no convive con un segundo progenitor», y a la vez
`taxpayers_sharing_deduction = 2`, que solo tiene sentido con dos. Se corrige poniendo
`Present content <mismo orden>` y **ningún valor esperado cambia**, porque en la declaración
individual el módulo divide por el mismo divisor en las dos ramas
(`larioja_birth_and_adoption_deduction.catala_en.md:163` y `:186`).

**No se toca nada aquí:** el fichero afectado es el del Oracle y `verify-scope --role coder` no lo
admite. Queda documentado para que el Oracle lo corrija; el ticket sigue `pendiente`. **No se retoca
ningún esperado**, como pedía el encargo, porque ninguna fuente lo autoriza a cambiar de valor.

## 5. La Rioja: `W2-LR-11`, `W2-LR-13` y `W2-LR-14` están desviados de la spec congelada (bloqueados)

Los tres módulos se escribieron contra la `catala-metadata` **anterior al recongelado del ADR 009**
(commits `a6c590db`, `feace69a` y `985008e2`, anteriores a `c4295a8a` del 2026-12-12) y citan su
propia huella vieja como si fuera la congelada. El bloque del módulo **no** es byte a byte el del
fragmento, y la diferencia es de interfaz, no de comentario. El fragmento del Planner ya es fiel al
BOE: la corrección es de **Coder + Oracle**, sin recongelado y sin ADR nuevo. Ninguno de los tres
tiene cierre de auditor y los tres siguen `pendiente`.

| Ticket | Interfaz congelada | Interfaz implementada | Fuente que decide | Efecto al céntimo |
| :--- | :--- | :--- | :--- | :--- |
| `W2-LR-11` | `section_14_deductions` (lista) + `section_15_deduction` (importe), con `section_14_total` y `section_14_deductions_total` | una sola `patronage_and_heritage_deductions` (lista), sin las dos internas/salidas del apartado 14 | art. 32.14.g) `:711` (el 30 % acota «la suma de las deducciones **de este apartado 14**»); art. 32.15 `:731-735`; art. 32.16 `:739` | **sí**: cuota íntegra 1.000,00, apartado 14 de 400,00 y apartado 15 de 250,00 → módulo **300,00** frente a los **550,00** legales |
| `W2-LR-13` | `fees_paid_by_contributor` (lista) con `deduction_amounts`, suma de `min(cuota; 100)` por contribuyente | `fees_paid` (total) + `contributors_meeting_requirements` (entero) | art. 32.19 `:781` y `:783` («la cuantía de 100 euros […] podrá aplicarse **por cada uno de los contribuyentes**») | **sí**: cuotas de 150,00 y 40,00 → módulo **190,00** frente a **140,00** |
| `W2-LR-14` | sin `state_home_investment_deduction_base` en la letra a) | recibe esa base y la resta de los 9.040,00 | DT 2.ª 2 `:1877` (la minoración alcanza a «las letras **b) y c)**») y DT 2.ª 3 `:1879` (letra a): 9.040,00 íntegros) | **sí**: 20.000,00 satisfechos y base estatal 193,00 → módulo **442,35** al 5 % frente a **452,00** |

El test del Coder de `W2-LR-14` incluso consagra la desviación
(`test_larioja_transitional_home_deductions.catala_en.md:207` y `:212`: `$193.00` → `$442.35`). Los
tres tickets quedan **bloqueados** y documentados aquí: no se marcan `auditado` porque su interfaz no
está realineada.

## 6. Comunitat Valenciana: `W2-CV-24` cruce ciego con cuatro backends, en rojo

Recuperadas las dos ramas locales sin escribir una línea: Coder
`wave-2c/W2-CV-24/coder` = `884497477fac8743ac6549889595647e08cdc948`, Oracle
`wave-2c/W2-CV-24/oracle` = `58831dba286d454a809b1e1918350046c2df847e`. Merge de las dos sobre `main`
sin conflictos: **`0245cbacb4c6604105b5d25d71ccf37ce63a3221`**.

| Fichero | `ocaml` | `python` | `c` | `interpret` |
| :--- | ---: | ---: | ---: | ---: |
| `test_valencia_tax_liability.catala_en.md` (Coder, 15 casos) | 15/15 | 15/15 | 15/15 | 15/15 |
| `test_valencia_tax_liability_oracle.catala_en.md` (Oracle, 34 casos) | 22/34 · 12 fallidos | 22/34 · 12 fallidos | 22/34 · 12 fallidos | 30/34 · 4 fallidos |

`clerk typecheck` global rc=0 en el worktree fusionado, `contract_problems: []` y
`boundaries.problems: []`. Ningún backend deja `total == 0`. El recuento compilado (12) y el de
`interpret` (4) difieren porque el compilador cuenta también los tests que no llegan a ejecutarse tras
el primer fallo; los cuatro casos que fallan de verdad son los mismos.

**Los cuatro casos ciegos que fallan, y por qué:**

| Caso del Oracle | Aserción | Módulo |
| :--- | ---: | ---: |
| `Deduction_Half_Cent_Rounds_Up` (`:775`) | 900,04 | **900,05** |
| `Base_Subtracts_All_Minorations` (`:915`) | 7.430,00 | **7.380,00** |
| `Additional_Provision_48_Only_In_Base` (`:993`) | 500,00 | **0,00** |
| `Full_Liquidation` (`:1032`) | 7.962,40 | **7.862,40** |

Hallazgo propio de la auditoría independiente, con la misma raíz en los cuatro: en
`valencia_tax_liability.catala_en.md:233-236` la cuota líquida resta el 10 % **exacto** en `decimal`
mientras `:224-227` publica el 10 % **redondeado** como deducción, de modo que las dos salidas del
mismo *scope* no cuadran con la identidad del art. 77.1 LIRPF («disminuir la cuota íntegra en la suma
de […] el importe de las deducciones»). Las diferencias de 50,00 y 100,00 son exactamente el 10 % de
500,00 y de 1.000,00, lo que apunta a la composición de la base de la letra t) y no a un redondeo.

El propio Oracle ya había dejado abierta la lectura alternativa del medio céntimo en su cierre
(«arrastrar el 10 % exacto: 900,045 → 900,05»), así que **no es un fallo de un caso aislado sino un
desacuerdo de modelado entre las dos ramas**.

**Decisión:** el ticket queda `pendiente`. No se ajusta ningún caso (AGENTS.md §5.2: se escala, no se
retoca) y no se toca el código del Coder. La auditoría independiente —texto literal con 0 avisos,
`catala-metadata` byte a byte (`a8dddb63…fbec89`), cero condiciones negativas, `label`/`exception` en
orden de precepto, dos únicas conversiones a `money` y ninguna división— se conserva íntegra en
`docs/reports/W2-CV-24__auditor_bloqueado.json`, **fuera de `docs/ticket_reports/`**: sus dos dudas
son de severidad `alta` con `needs_adr: true` y seis de sus comprobaciones están en `fail`, y esa
combinación —correcta para un ticket bloqueado— deja `collect_reports.py --strict` en rojo para toda
la tanda, que es justo lo que la puerta debe impedir. Registrarlo como cierre haría imposible cerrar
cualquier otro ticket del repositorio hasta que se arbitre.

**Límite conocido del cruce:** `cross_check_wave2.py` usa la rama local `main` (`41010366`) como base
por defecto, no `origin/main` (`657b40b2`). `git diff --stat main..origin/main -- src/core
src/ccaa/2026/comunitat_valenciana clerk.toml` está vacío, así que la base no altera nada de este
ticket, pero la medida se tomó sobre `main`.

## 7. Pruebas ejecutadas (todas en local, con `scripts/clerk_slot.sh` y `LD_LIBRARY_PATH=`)

| Comando | Resultado |
| :--- | :--- |
| `clerk typecheck` (proyecto entero) | **rc=0**, con los avisos heredados de otras oleadas |
| `clerk test --backend ocaml` de `W2-LR-06`, `09` y `12` (Coder y Oracle, 5 ficheros) | **248/248**, 0 fallidos |
| `clerk test --backend python` (los mismos 5 ficheros) | **248/248**, 0 fallidos |
| `clerk test --backend c` (los mismos 5 ficheros) | **248/248**, 0 fallidos |
| `clerk test --backend interpret` de `W2-LR-09` y `W2-LR-12` (4 ficheros) | **205/205**, exit 0 |
| `python3 scripts/check_legal_text.py --file` de los dos módulos tocados | 0 avisos |
| `python3 scripts/check_boundaries.py` | rc=0, 238/244 tickets con las tres fronteras y 301/301 con las clases de entrada |
| `python3 scripts/collect_reports.py --strict` | **rc=0**, 789 informes, 0 errores, 0 avisos |
| `python3 scripts/check_repo.py` | **rc=0**, 49 avisos heredados |
| `python3 scripts/orchestrate_wave2.py verify-scope W2-LR-09 --role auditor --base 172089e7` | **rc=0** con su cierre solo en el árbol |
| `python3 scripts/orchestrate_wave2.py verify-scope W2-LR-12 --role auditor --base 172089e7` | **rc=0** con su cierre solo en el árbol |
| `python3 scripts/orchestrate_wave2.py verify-scope W2-CV-24 --role auditor` | rc=0 en un checkout limpio con solo su cierre (no se registra: ver §6) |

La puerta `verify-scope --role auditor` admite **un solo fichero** por ticket
(`scripts/orchestrate_wave2.py:480-483`), así que dos cierres escritos en el mismo árbol se ven
mutuamente como «archivos fuera de su contrato». Se ejecutó en un worktree temporal con solo el
cierre del ticket, que es la medida que la puerta quiere hacer; los dos cierres lo dejan escrito.

## 8. Estado en `docs/COVERAGE.md`

| Ticket | Antes | Ahora |
| :--- | :--- | :--- |
| `W2-LR-09` | `pendiente` | **`auditado`** |
| `W2-LR-12` | `pendiente` | **`auditado`** |
| `W2-LR-04`, `W2-LR-06`, `W2-LR-11`, `W2-LR-13`, `W2-LR-14` | `pendiente` | `pendiente` (documentados aquí) |
| `W2-CV-24` | `pendiente` | `pendiente` (cruce en rojo) |

## 9. Lo que este informe no declara

- **No se declara `validado_aeat` de ningún ticket.** Falta el contraste al céntimo contra ≥ 2 casos
  del Manual Práctico o de Renta WEB Open y falta el fuzzing de la Wave Gate 3.
- **No se declara CI verde.** GitHub Actions sigue bloqueado por facturación; todas las puertas de §7
  se han ejecutado en local y con dos plazas de compilación compartidas.
- **No se ha abierto ni fusionado ninguna PR desde este worktree**, no se ha hecho `force push` y no se
  ha tocado ningún fichero de la cola, el scheduler vivo, la Pista G, el billing ni las protecciones.
- **No se ha tocado ninguna otra comunidad autónoma.**
- Las diferencias de `W2-LR-11`, `13` y `14` y el desacuerdo de `W2-CV-24` **no se han corregido**: son
  dudas materiales bloqueadas a la espera de arbitraje (Planner para la interfaz de los tres primeros,
  Oracle/Planner para el art. 77.1 del último).
