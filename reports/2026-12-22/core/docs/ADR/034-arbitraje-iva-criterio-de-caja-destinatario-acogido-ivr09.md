# ADR-034: El ramo del destinatario acogido al criterio de caja devuelve la misma fecha y la misma cuota que el no acogido (W4-IVR-09, `recipient_is_under_the_cash_basis_regime`)

- **Fecha:** 2026-12-14
- **Estado:** Aceptado (el Planner de la Oleada 4C actúa como árbitro y cierra la escalada `needs_adr`
  de severidad `alta` del cierre del Oracle de `W4-IVR-09`, rama `wave-2c/W4-IVR-09/oracle`)
- **Ámbito:** LIVA 37/1992 art. 163 quinquiesdecies.uno, en su relación con el art. 163 terdecies.tres.a)
  y con la cabecera del art. 163 terdecies.tres. Un solo `scope`: `IvaCashBasisRecipientDeduction` del
  módulo `Iva_cash_basis_accrual` (ticket `W4-IVR-09`)
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`,
    commit `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes. Todas las citas
    están comprobadas contra `sources/liva_37_1992/2026/BOE-A-1992-28740.md` y se dan por línea (`:NNNN`).
  - `docs/ADR/027-arbitraje-iva-regimenes.md` §5.3 (la decisión de fondo, del 2026-12-13), §5.5 (el
    recálculo de los treinta escenarios), §5.6 (qué cambia y qué no en `W4-IVR-09`) y su «Riesgo asumido»
    (§5.3 es lectura, no texto literal).
  - `docs/ADR/003-convenciones-de-modelado.md`: §3.c.1 y §3.d (redondeo único), §4.1 (suelo `$0` de toda
    deducción **en cuota**) y §4.2 (lo que no está en `sources/` entra como `input`; un dato opcional va
    como `optional of …` con sus dos ramas explícitas).
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2: el signo de un sumando de base se conserva.
  - `docs/glossary_proposals/W4-IVR.md` §W4-IVR-09: el nombre del `scope`, de la entrada y de las dos
    salidas del ramo.
  - El cierre del Oracle en `wave-2c/W4-IVR-09/oracle`, `docs/ticket_reports/W4-IVR-09__oracle.json`,
    leído con `git show` sin hacer *checkout* y sin abrir el código del Coder (`AGENTS.md` §5.2). El
    fichero de tests del Oracle del mismo ramo se ha leído sólo para localizar los cuatro escenarios del
    ramo y su huella declarada.

## Contexto y ambigüedad detectada

El cierre del Oracle de `W4-IVR-09` (rama `wave-2c/W4-IVR-09/oracle`, punta `fcfb0a6d`) deposita una
tercera duda `needs_adr` de severidad `alta`, que es la que este ADR cierra:

> «Ramo del destinatario acogido. Con `recipient_is_under_the_cash_basis_regime` en verdadero, los casos
> 25 `Recipient_Under_Regime_Payment` (pago acreditado el 2026-05-31 y cuota soportada de $210.00) y 26
> `Recipient_Under_Regime_No_Payment` quedan en $0.00 en el cruce. El precepto solo rige para los no
> acogidos, pero el acogido deduce por el art. 163 terdecies.tres.a), con la misma regla de pago y la
> misma cuota: $0.00 afirmaría que no hay derecho a deducir. La `catala-metadata` no permite expresar
> «no aplica», así que el ADR tiene que decidir qué devuelve el `scope` en ese ramo (mantener la cuota,
> como sostienen los casos 25 y 26, o declarar el supuesto fuera de alcance).»

La duda tiene dos mitades y la segunda es la que este ADR resuelve de forma expresa, porque la primera ya
la decidió el ADR 027 §5.3:

1. **Qué importe corresponde al acogido** —decidido en el ADR 027 §5.3: la misma fecha y la misma cuota.
2. **Cómo se dice «no aplica» en un contrato cerrado** —el ADR 027 §5.3 lo decidió de pasada («la entrada
   identifica el precepto aplicable … no un supuesto de cuota nula»), pero no escribió por qué un tercer
   estado no es una opción, ni qué debe aseverar el Oracle ciego en los cuatro escenarios del ramo, ni qué
   se hace con el aviso de variable sin uso que la entrada produce en `clerk typecheck`.

**Un dato de hecho que acota la duda:** el cierre del Oracle se escribió sobre la huella **anterior** de la
`catala-metadata` de este ticket, `8eb549bab6010a3425062999282a309b2d95257425f8d041f72579e69651866c`, que
es la que declara la cabecera del fichero de tests del Oracle. La recongelación del ADR 027 (§5.6, cambio
de comentario) dejó la huella vigente en
`c96acfa829f37b5f20a3eb4f82e2b5137eb6883df59817100f45acbcb2bf487d`, que es la que hoy declara
`docs/wave4_backlog/iva_regimenes.json` y la única que el Planner reconoce. Los puertos del `scope` no
cambiaron entre las dos huellas: los dos tienen las mismas cinco entradas y las mismas dos salidas. Lo que
cambió es que la vigente **dice** lo que la anterior callaba, y el `$0.00` del cruce es una divergencia del
módulo frente a la especificación vigente, no un hueco del contrato.

## Decisión adoptada

### 1. El ramo del acogido devuelve la misma fecha y la misma cuota que el del no acogido

`IvaCashBasisRecipientDeduction` devuelve, con `recipient_is_under_the_cash_basis_regime` verdadero y con
falso, **el mismo `deduction_right_date` y el mismo `deductible_vat_in_the_period`**, calculados con la
regla del art. 163 terdecies.tres.a) que este ADR transcribe: la fecha del pago total o parcial del precio
o, si este no se ha producido, el 31 de diciembre del año inmediato posterior a aquel en que se realizó la
operación; y el importe efectivamente satisfecho, con un solo producto y un solo redondeo, o la cuota
soportada entera en la rama sin pago (ADR 027 §5.2).

> «Tres. Los sujetos pasivos a los que sea de aplicación este régimen especial podrán practicar sus
> deducciones en los términos establecidos en el Título VIII de esta Ley, con las siguientes
> particularidades:
> a) El derecho a la deducción de las cuotas soportadas por los sujetos pasivos acogidos a este régimen
> especial nace en el momento del pago total o parcial del precio por los importes efectivamente
> satisfechos, o si este no se ha producido, el 31 de diciembre del año inmediato posterior a aquel en que
> se haya realizado la operación.» (`:5865`, `:5867`)

> «Uno. El nacimiento del derecho a la deducción de los sujetos pasivos **no acogidos** al régimen especial
> del criterio de caja, pero que sean destinatarios de las operaciones incluidas en el mismo, en relación
> con las cuotas soportadas por esas operaciones, se producirá en el momento del pago total o parcial del
> precio de las mismas, por los importes efectivamente satisfechos, o, si este no se ha producido, el 31 de
> diciembre del año inmediato posterior a aquel en que se haya realizado la operación.» (`:5889`)

**Fundamento.** (i) La delimitación del art. 163 quinquiesdecies.uno —«no acogidos»— dice a quién se
aplica **ese** precepto, no que el acogido pierda el derecho: el acogido no queda sin regla, le alcanza la
letra a) del art. 163 terdecies.tres, que es su precepto propio. (ii) La cabecera del art. 163 terdecies.tres
ordena que el acogido «practique sus deducciones en los términos establecidos en el Título VIII» **con** las
particularidades de las letras a) a c) (`:5865`): el acogido no está fuera del Título VIII, está dentro con
una regla de fecha. (iii) Las dos letras dicen lo mismo palabra por palabra en la fecha y en el importe
—«en el momento del pago total o parcial del precio … por los importes efectivamente satisfechos, o si este
no se ha producido, el 31 de diciembre del año inmediato posterior a aquel en que se haya realizado la
operación»—, de modo que la identidad no es una analogía sino la lectura conjunta de dos textos idénticos.
(iv) `$0.00` no es una cifra neutra: afirmaría que un destinatario acogido que ha pagado el precio no puede
deducir la cuota que soportó, y ningún precepto de la LIVA extingue el derecho a la deducción por la sola
circunstancia de estar acogido al criterio de caja; el art. 163 quaterdecies, que regula los efectos de la
renuncia o exclusión, mantiene las normas del régimen para las operaciones realizadas durante su vigencia
(`:5883`), que es lo contrario de anular la deducción del destinatario.

### 2. La entrada no es un conmutador ni admite un tercer estado

`recipient_is_under_the_cash_basis_regime` es un `boolean` que **identifica el precepto** del que nace el
derecho —art. 163 quinquiesdecies.uno si es falso, art. 163 terdecies.tres.a) si es verdadero— y no una
condición que anule, reduzca o desplace ninguna salida. No se modela como `optional`, ni como enumeración de
tres variantes, ni como par de entradas, y no se introduce ninguna condición negativa en la regla general
(`AGENTS.md` §1.2).

**Fundamento.** Un tercer estado —«no aplica»— es un valor que la ley no tiene: los dos supuestos que la
entrada distingue son dos supuestos **con** derecho a deducir, cada uno con su precepto, y esta entrada no
representa los restantes requisitos de deducibilidad del Título VIII: el llamador debe verificarlos. La
identidad de estas dos reglas temporales no concede derecho a deducción por cualquier operación. Añadirlo
sería inventar un hecho (ADR 003 §4.2 prohíbe inventar y manda que un dato opcional lleve sus dos ramas
explícitas, no una tercera), y el precio sería alto: `deduction_right_date` tendría que devolver una fecha
que no existe para un supuesto que no existe.

**Consecuencia instrumental asumida.** El aviso «Unused variable» de `clerk typecheck` sobre esta entrada no
es un error y no se silencia con un uso artificial: es la firma de una entrada declarativa, y el ADR 027 ya
fijó el criterio para ese mismo aviso en `W4-IVR-03` (`activity_started_in_the_prior_year`). Si el
compilador llegara a rechazarla como error, la salida sería documentar el uso declarativo en el módulo, nunca
cambiar la interfaz.

### 3. Por qué no se declara el supuesto «fuera de alcance»

La alternativa que la duda plantea —declarar el ramo fuera del alcance del `scope`— se rechaza por tres
razones, y ninguna es de comodidad:

1. **El contrato es total.** Un `scope` de Catala devuelve siempre sus salidas; «fuera de alcance» sólo se
   puede escribir de dos maneras, y las dos son peores que la decisión: retirar la entrada (y entonces el
   llamador no tiene dónde declarar el hecho ni cómo saber qué precepto aplicó) o devolver un valor
   convencional (`$0.00` o una fecha centinela) que miente sobre el derecho. La segunda es exactamente lo que
   el apartado 1 prohíbe.
2. **La regla existe y es la misma.** Declarar fuera de alcance un supuesto que tiene precepto propio y
   idéntico es dejar sin modelar texto vigente, que es lo que el `AGENTS.md` §1.2 persigue cuando prohíbe
   ocultar conflictos en lugar de modelarlos.
3. **El acogido ya tiene su `scope` y la duplicación no aporta.** El acogido destinatario es un sujeto
   pasivo acogido: su deducción la modela `IvaCashBasisDeduction` con las letras a), b) y c) completas. Que
   `IvaCashBasisRecipientDeduction` devuelva lo mismo en los dos ramos no duplica una regla: publica el hecho
   de que la regla es la misma, y deja al llamador la elección del `scope` cuando necesite además la
   caducidad del plazo de cuatro años. Retirar la entrada obligaría a mover cuatro escenarios ciegos de un
   `scope` a otro sin cambiar ni una cifra, que es churn de contrato sin ganancia legal.

### 4. Lo que este `scope` no modela del acogido, y por qué no es un hueco

Las letras b) y c) del art. 163 terdecies.tres —ejercicio dentro de los cuatro años y caducidad
(`:5873`)— alcanzan al acogido, y `IvaCashBasisRecipientDeduction` no publica `deduction_right_lapsed`
porque **no lo declara su contrato congelado** y porque el `scope` del acogido que las modela es
`IvaCashBasisDeduction`. Esta es una delimitación de alcance, no una laguna: el llamador que necesite la
caducidad de un destinatario acogido invoca `IvaCashBasisDeduction`, cuyo contrato tiene las fechas de
nacimiento y de ejercicio y la salida de caducidad. Añadir esa salida aquí sería cambiar la interfaz de un
ticket ya congelado para repetir una regla que ya está modelada al lado.

## Guía ciega para el Oracle

Los cuatro escenarios del ramo se recalculan a mano desde el texto fijado y la `catala-metadata` vigente
(`c96acfa8…`), sin ejecutar el módulo y sin leerlo. La regla aseverable es una sola: **las dos ramas del
booleano dan el mismo par (fecha, cuota)**; el booleano sólo cambia qué precepto se cita en el comentario.

| Caso (nombre en el fichero del Oracle) | `recipient_is_under_the_cash_basis_regime` | `operation_date` | `payment_date` | `paid_amount` | `input_vat_amount` | `deduction_right_date` | `deductible_vat_in_the_period` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 25 `Recipient_Under_Regime_Payment` | `true` | 2026-02-28 | `Present 2026-05-31` | $1,000.00 | $210.00 | **2026-05-31** | **$210.00** |
| 26 `Recipient_Under_Regime_No_Payment` | `true` | 2025-07-31 | `Absent` | $0.00 | $210.00 | **2026-12-31** | **$210.00** |
| 11 `Recipient_Not_Under_Regime_Payment` | `false` | 2026-02-28 | `Present 2026-05-31` | $1,000.00 | $210.00 | **2026-05-31** | **$210.00** |
| 24 `Recipient_Not_Under_Regime_No_Payment` | `false` | 2025-07-31 | `Absent` | $0.00 | $210.00 | **2026-12-31** | **$210.00** |

Reglas de lectura de la tabla, todas del texto y de los ADR ya fijados:

1. **La rama la decide el constructor del `optional`**, no el importe: `payment_date` en `Absent` es «no se
   ha producido el pago» y lleva al 31 de diciembre del año inmediato posterior al de la operación; en
   `Present content d` lleva a `d`, aunque el importe sea nulo o negativo (ADR 027 §5.4).
2. **La fecha diferida se construye como fecha**, `Date.of_year_month_day of (año de la operación + 1, 12,
   31)`, y nunca con `+ 1 year` (ADR 003 §2.2): 2025-07-31 → 2026-12-31.
3. **La cuota de la rama sin pago es la soportada entera**, `$210.00` y no `$0.00`: si fuera nula, la letra
   b) no tendría objeto (ADR 027 §5.2). En la rama con pago, el importe deducible es la cuota soportada de
   la operación, con el suelo `$0` de toda deducción en cuota (ADR 003 §4.1): `$210.00`.
4. **En los cuatro escenarios de la tabla, con cuota deducible positiva, no corresponde `$0.00`**; esto no
   impide esperar cero con cuota nula, negativa o no deducible según las precondiciones del contrato, ni una fecha diferida en el caso con pago, ni una
   fecha de pago en el caso sin pago. Un `$0.00` en el ramo del acogido no es una lectura defendible del
   texto: es la ausencia de la regla.
5. **La cabecera del fichero de tests cita la huella anterior** (`8eb549ba…`). Se actualiza a
   `c96acfa8…`; las treinta cifras no se mueven, y en particular no se mueven las de los casos 25 y 26
   (ADR 027 §5.8, punto 1).

## Qué cambia en `W4-IVR-09` y qué no

| Elemento | Cambio | Recongelación |
| :--- | :--- | :--- |
| `planner_freeze.catala_metadata` del fragmento | Ninguno | **No** |
| `tickets[].catala_metadata` de `W4-IVR-09` | Ninguno: ya dice que la entrada identifica el precepto y no anula la salida (ADR 027 §5.6) | **No** |
| `tickets[].catala_metadata_sha256` | Ninguno: sigue `c96acfa829f37b5f20a3eb4f82e2b5137eb6883df59817100f45acbcb2bf487d` | **No** |
| Puertos de `IvaCashBasisRecipientDeduction` (5 entradas, 2 salidas) | Ninguno | **No** |
| `produces`, `consumes`, `boundary_thresholds`, `edge_classes` del ticket | Ninguno | **No** |
| Fichero de tests del Oracle | La huella de su cabecera y nada más | No aplica (lo escribe el Oracle) |

**Este ADR no recongela el ticket.** La regla de la oleada es la del ADR 025: se recongela lo que cambia de
contrato, y aquí no cambia nada —la decisión ya estaba escrita en la `catala-metadata` vigente—. Una
recongelación con la misma huella sería un cambio de fecha sin cambio de contrato, y volver a declarar como
nueva una spec idéntica es la manera de perder la trazabilidad de cuándo cambió de verdad.

## Indicaciones a los roles

**Al Coder.** (1) `deduction_right_date` y `deductible_vat_in_the_period` de
`IvaCashBasisRecipientDeduction` no dependen de `recipient_is_under_the_cash_basis_regime`: la misma
expresión en los dos ramos, con la fecha del `optional` y el suelo `$0` de la deducción en cuota. (2) La
entrada se documenta en el comentario como identificadora del precepto (art. 163 quinquiesdecies.uno frente
al art. 163 terdecies.tres.a)) y no se usa para anular nada. (3) No se añade ninguna condición negativa ni
ningún tercer estado; el aviso «Unused variable» no se silencia. (4) Los escenarios 25 y 26 del Oracle
—`2026-05-31`/`$210.00` y `2026-12-31`/`$210.00`— son correctos y no se adaptan.

**Al Oracle.** (1) Las treinta cifras quedan como están; los casos 25 y 26 conservan sus esperados de la
tabla de la guía ciega. (2) Se actualiza la huella de la cabecera a `c96acfa8…`. (3) La duda del ramo del
acogido se cierra como resuelta por este ADR: no queda `needs_adr` por esta materia, y el `$0.00` del cruce
es divergencia del módulo, no cifra a corregir. (4) No se abren casos de pago parcial: la spec sigue sin la
magnitud con la que prorratear la cuota (ADR 027 §5.8, punto 5).

**Al Auditor.** (1) Comprueba que el booleano no interviene en ninguna de las dos salidas de
`IvaCashBasisRecipientDeduction` y que las dos ramas devuelven la misma fecha y el mismo importe. (2)
Comprueba que no hay un `$0.00` ni una fecha centinela introducidos para representar «no aplica». (3)
Comprueba que `deductible_vat_in_the_period` lleva su suelo `$0` y que el devengo repercutido negativo
conserva su signo (ADR 023 §2). (4) Comprueba que el fragmento del ticket sigue declarando la huella
`c96acfa8…` y que este ADR no ha movido ningún puerto.

## Consecuencias y pruebas asociadas

- **La duda queda cerrada sin mover el contrato:** el cierre del Oracle de `W4-IVR-09` puede pasar a
  `needs_adr: false` en esta materia, y `python3 scripts/collect_reports.py --strict` deja de tropezar con
  ella.
- **Lo que se prueba:** los cuatro escenarios del ramo con las dos ramas del booleano y los dos constructores
  del `optional`, que son los que fijan la identidad; la frontera `$0` en `input_vat_amount` y el importe
  negativo ya están cubiertos por los casos 29, 30 y 28 del mismo fichero.
- **Riesgo asumido.** El §1 es una lectura conjunta de dos preceptos y no una cita única, igual que el ADR
  027 §5.3. Si una consulta vinculante de la DGT sostuviera que el destinatario acogido no deduce por el
  art. 163 terdecies.tres.a) —lo que exigiría explicar por qué la cabecera del apartado tres ordena lo
  contrario—, se enmienda este ADR y se recongela el ticket con la huella nueva.
- **Deuda que este ADR no abre:** la modificación de la base imponible del art. 163 quinquiesdecies.dos y el
  prorrateo de la cuota en el pago parcial siguen fuera del contrato congelado, como ya dejó escrito el
  ADR 027. No se reabren aquí.
