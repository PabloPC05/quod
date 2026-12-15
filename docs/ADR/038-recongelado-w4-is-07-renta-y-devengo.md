# ADR-038: Recongelado de `W4-IS-07` — renta fiscal frente a contraprestación, devengo de la operación frente a devengo del impuesto y ordinal 2.º del art. 11.3.1.º

- **Fecha:** 2026-12-15
- **Estado:** Aceptado para las decisiones de modelado de §1 a §11 (lectura literal del texto fijado).
  **No aprueba** las cuestiones interpretativas de §12: quedan abiertas, con su lectura alternativa y
  su efecto declarados, y bloquean `validado_aeat`, no el modelado. Ninguna de ellas se cierra por
  silencio ni por conveniencia de una suite en verde.
- **Ámbito:** LIS (Ley 27/2014) arts. 10.1, 10.3, 11.1, 11.3.1.º, 11.3.2.º, 11.4, 11.5, 11.6 y 28.
  **Enmienda** la congelación de `W4-IS-07` (`Lis_taxable_base`) en `docs/wave4_backlog/sociedades.json`
  y **crea** el ticket sucesor `W4-IS-09` (`Lis_accounting_policy_change`, art. 11.3.2.º). **No toca**
  la congelación de `W4-IS-01`, `W4-IS-02`, `W4-IS-03`, `W4-IS-04`, `W4-IS-05`, `W4-IS-06` ni `W4-IS-08`.
- **Fuentes:**
  - LIS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIS_27_2014`: `BOE-A-2014-12328`,
    commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, SHA-256
    `6c1ea52f09b6b3806f44d1b93253add103d9fa161d2a67f77d51b696bb9e17ba`, ejercicio 2026. Todas las
    citas de este ADR se han comprobado contra `sources/lis_27_2014/2026/BOE-A-2014-12328.md` y se dan
    por línea (`:NNNN`).
  - `docs/ADR/003-convenciones-de-modelado.md` §2 (cómputo de plazos con `Date.add_round_down` y
    comparación estricta), §3 (`money` frente a `decimal`, redondeo único) y §4 (conservación del signo
    y precondiciones del llamador).
  - `docs/ADR/011-dudas-planner-sociedades.md` §3 (no existe un art. 28.2 y la justificación del gasto
    no se modela) y §8 (el art. 11.3.1.º se modela con el único requisito de registro que el texto
    impone).
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md` y `docs/ADR/031-arbitraje-isd-donaciones.md`: el
    precedente de forma —pregunta, decisión con cita literal, quién tenía razón, indicaciones separadas
    por rol— y el de recongelar solo los tickets afectados.
  - La revisión de las dos entregas de `W4-IS-07` (PR #14, Coder, y PR #15, Oracle), ambas **abiertas y
    en borrador**, y el contrato congelado que las originó: `docs/wave4_backlog/sociedades.json`,
    ticket `W4-IS-07`, `catala_metadata_sha256`
    `470699b87edb8971dbe8c7c90c0e683d5ea1113d9f11b43b9affd15c3423ff97`.
  - **No** se ha usado como fuente jurídica ningún valor esperado del Oracle de #15, y este ADR no
    propone adaptar ningún caso para obtener una suite en verde: si un caso choca con el texto, se
    escala.

## Contexto y ambigüedad detectada

La congelación de `W4-IS-07` publicaba, para la operación a plazos del art. 11.4:

```
internal collected_share content decimal
output imputable_income content money
```

con la lectura, en la práctica, `imputable_income = total_consideration × collected_share` y
`collected_share = Σ collected_instalments ÷ total_consideration`. La revisión de #14/#15 detectó el
defecto y es algebraico, no de estilo: los dos factores se cancelan y el resultado es

`imputable_income ≡ Σ collected_instalments`

es decir, **la suma de los cobros**, que solo coincide con la renta cuando el valor contable del
elemento transmitido es cero. Con coste distinto de cero el contrato no publica renta fiscal, y como
el importe era acumulado (no del período), sumarlo ejercicio a ejercicio lo duplica. Un contrato
general que devuelve cobros con el nombre de renta es peor que un hueco: la cifra entra en la base del
art. 10.1 sin que nadie la distinga de una renta.

Al leer el texto fijado completo aparecen seis defectos, y el recongelado los trata por separado:

| # | Defecto del contrato anterior | Precepto |
| :-: | :--- | :--- |
| D1 | Confunde renta con contraprestación: el producto se cancela y devuelve cobros | art. 11.4, párrafo primero |
| D2 | Publica un importe acumulado sin decir de qué período, así que sumar períodos duplica | art. 10.1 (la base es del período) |
| D3 | La entrada se llama «cobros» (`collected_instalments`) donde el precepto dice «exigibles», y una lista de importes sin fechas no permite repartir por períodos | art. 11.4, párrafo primero |
| D4 | No distingue el devengo de la operación del devengo del impuesto (art. 28): el corte del año se hace entre «el devengo» y el último plazo, y el art. 28 no interviene | arts. 11.4, párrafo segundo, y 28 |
| D5 | El ordinal 2.º del art. 11.3.1.º no cabe: gasto devengado antes y contabilizado después, ingreso contabilizado antes, cuentas de reservas, prueba de no tributación inferior y período correcto | art. 11.3.1.º, párrafos primero y segundo |
| D6 | No fija redondeo ni conservación del importe total, y el deterioro del párrafo cuarto resta magnitudes de distinta naturaleza | art. 11.4, párrafos primero y cuarto |

## Decisiones

### 1. La renta de la operación es una magnitud distinta de la contraprestación

El art. 11.4, párrafo primero (`:414`) dice: «En el caso de operaciones a plazos o con precio
aplazado, **las rentas** se entenderán obtenidas **proporcionalmente a medida que sean exigibles los
correspondientes cobros**, excepto que la entidad decida aplicar el criterio del devengo».

Hay dos magnitudes y dos papeles, y el precepto no los mezcla:

- la **contraprestación** (`total_consideration`) es el total de los cobros y, por tanto, el
  **denominador** de la proporción;
- la **renta de la operación** (`operation_rent`) es lo que se imputa, es decir, el numerador
  conceptual: la renta que la operación genera en la base del art. 10.1, con su signo.

**Decisión.** `LisDeferredPriceOperation` recibe las dos por separado y la proporción se aplica a la
renta:

`renta imputable acumulada hasta la fecha = operation_rent × (cobros exigibles hasta la fecha ÷ total_consideration)`

Nunca `× ` sobre la contraprestación. La renta de la operación la aporta el llamador porque la LIS no
la calcula en el art. 11: la produce la regla de valoración que corresponda (arts. 10.3, 15 y 17, o el
valor de mercado de los arts. 16 a 18). Cuando el valor contable del elemento transmitido sea cero, las
dos magnitudes coinciden y el resultado anterior «acertaba»; por eso el defecto era invisible en toda
prueba con coste cero. **Un caso con coste distinto de cero es obligatorio en las dos suites** (§13).

### 2. Devengo de la operación y devengo del impuesto son fechas distintas

El art. 28 (`:1538`) tiene una sola frase: «El impuesto se devengará el último día del período
impositivo». No dice cuándo se entiende obtenida una renta, y no puede usarse para eso. El art. 11.4,
párrafo segundo (`:416`) usa «el devengo» en otro sentido: el de **la operación** (la transmisión o el
hecho que genera la renta), porque compara esa fecha con el vencimiento del último o único plazo.

**Decisión.** La entrada se llama `operation_accrual_date` y es la fecha de devengo **de la
operación**, no la del art. 28. El período que se calcula entra por `period_end_date` y
`previous_period_end_date`, que son días de cierre de período impositivo (arts. 27 y 28) y no fechas de
la operación. Mezclar las dos clases de fecha es exactamente el error que el contrato anterior no podía
detectar, porque solo tenía una.

### 3. Lo que gobierna la imputación es la exigibilidad, no el cobro

El párrafo primero dice «a medida que sean **exigibles** los correspondientes cobros», y el párrafo
segundo define la operación por la exigibilidad de la contraprestación, no por su cobro efectivo. Un
cobro efectivo anterior o posterior a su vencimiento no mueve la imputación; lo que la mueve es el
vencimiento.

**Decisión.** La lista de entradas deja de ser `collected_instalments content list of money` y pasa a
ser `instalments content list of LisDeferredInstalment`, con `instalment_amount` e
`instalment_due_date`. Con importes sueltos y sin fechas, el reparto por períodos era imposible: el
contrato anterior no podía expresar «cuánto es exigible a 31 de diciembre», que es justo lo que el
precepto pide. Los intermedios `due_instalments_through_period_end` y
`due_instalments_through_previous_period_end` son la suma de los vencimientos hasta cada cierre, con
tope en `total_consideration` (§10).

### 4. Importe del período, no acumulado: la resta de dos acumulados

El art. 10.1 grava «el importe de la **renta obtenida en el período impositivo**». Un acumulado
publicado como renta del período es un importe equivocado en cuanto haya más de un período, y sumarlo
duplica (D2). Pero el precepto del art. 11.4 está escrito en forma acumulativa —«a medida que sean
exigibles»—, así que una lectura por diferencia es la lectura literal, no un artificio:

```
rent_imputable_through_period_end            = operation_rent × payable_share_through_period_end
rent_imputable_through_previous_period_end   = operation_rent × payable_share_through_previous_period_end
imputable_income                             = rent_imputable_through_period_end
                                             − rent_imputable_through_previous_period_end
pending_rent_not_integrated                  = operation_rent − rent_imputable_through_period_end
```

**Decisión.** El contrato publica el importe **del período** como diferencia de dos acumulados. Con
esa forma, y solo con ella, se cumplen las tres propiedades que el caso necesita:

1. **Nada se imputa dos veces:** los períodos son incrementos disjuntos de una misma magnitud.
2. **Conservación exacta:** la suma de los importes de todos los períodos telescopa al último
   acumulado, sin arrastrar céntimos perdidos (ADR 003 §3.c.4 y §10, abajo).
3. **`pending_rent_not_integrated`** es el importe que el párrafo cuarto del art. 11.4 necesita y que
   el contrato anterior no publicaba.

### 5. La elección del criterio del devengo es una opción del sujeto, expresa y con procedencia

El párrafo primero termina «excepto que la entidad decida aplicar el criterio del devengo». Es una
opción del contribuyente, no un hecho que el motor pueda deducir: no hay en el texto fijado ni
condición objetiva ni umbral que la active.

**Decisión.** Entra como hecho explícito (`entity_applies_accrual_criterion`) y su consecuencia es que
la renta se imputa en el período en que se devenga la operación y no en los de los vencimientos. El
resultado no queda implícito: la salida `imputation_criterion` dice cuál de los tres criterios ha
operado —`DueInstalmentsOfDeferredPrice`, `AccrualByEntityElection` o `AccrualNotADeferredOperation`—,
y `deferral_applies` es el interruptor booleano equivalente al primero. Un llamador que solo necesite
la palanca no tiene que interpretar una enumeración; uno que publique procedencia (que es el caso de
`docs/CASE_JOINT_TAX_OPTIMIZATION.md` §5.6) sí tiene el dato.

**Lo que este ADR no decide** (y no puede inventar): la forma de la opción, su plazo, su
irrevocabilidad y su reflejo contable no están en el texto fijado. Ver §12, O-3.

### 6. Cobro anticipado, endoso y descuento: se imputa toda la renta pendiente

El párrafo tercero (`:418`) dice: «En caso de producirse el endoso, descuento o cobro anticipado de los
importes aplazados, se entenderá obtenida, en dicho momento, **la renta pendiente de imputación**».

No se imputa la parte proporcional al importe endosado o anticipado: se imputa **toda** la renta que
quedaba pendiente, en ese momento. El importe del endoso es irrelevante para la regla, y por eso no es
una entrada del contrato: sería un dato que el precepto no usa.

**Decisión.** Entra la fecha del suceso —`early_realisation_date content optional of date`—, `Present`
si hubo endoso, descuento o cobro anticipado y `Absent` si no lo hubo. Mientras el criterio sea el de
los vencimientos, un suceso ocurrido en el período o antes de su cierre lleva el acumulado al 100 % de
`operation_rent`; los períodos posteriores publican cero renta y `pending_rent_not_integrated` a cero.
Si la entidad aplicó el criterio del devengo no hay renta pendiente y el suceso no altera nada, que es
lo que el precepto dice al hablar de «la renta pendiente de imputación».

### 7. El componente financiero del aplazamiento no se imputa con esta regla, y se declara por qué

Un precio aplazado con coste financiero explícito o implícito tiene dos componentes: el precio de la
transmisión y la remuneración del tiempo. El art. 11.4 no los separa y el texto fijado no contiene
ninguna regla de reparto del componente financiero; el Código de Comercio y el PGC, que sí la
contendrían, **no están fijados en `sources/`** (el propio art. 10.3 remite a ellos y ADR 011 ya lo
deja como dato del llamador).

**Decisión.** `operation_rent` y `total_consideration` son magnitudes **sin** componente financiero, y
el componente financiero sigue su propio devengo por el art. 11.1 (`:402`). El contrato no lo calcula:
no hay entrada para él ni salida que lo publique, precisamente para que nadie lo cuele en la renta de
la operación ni lo use para inflar el denominador de la proporción, que es lo que ocurriría si una
lista de vencimientos mezclara principal e intereses. El caso lo declara `fuera_de_alcance` mientras no
exista la pieza contable, y §12 O-1 deja constancia de que la calificación de ese componente es una
cuestión interpretativa **no aprobada**.

### 8. El ordinal 2.º del art. 11.3.1.º: dos registros, dos direcciones y una prueba

El ordinal 2.º del art. 11.3.1.º (`:408`) tiene tres piezas que el contrato anterior no podía expresar:

> «Los ingresos y los gastos imputados contablemente en la cuenta de pérdidas y ganancias o en una
> cuenta de reservas en un período impositivo distinto de aquel en el que proceda su imputación
> temporal, según lo previsto en los apartados anteriores, **se imputarán en el período impositivo que
> corresponda** de acuerdo con lo establecido en dichos apartados. No obstante, tratándose de **gastos
> imputados contablemente en dichas cuentas en un período impositivo posterior** a aquel en el que
> proceda su imputación temporal o de **ingresos imputados en las mismas en un período impositivo
> anterior**, la imputación temporal de unos y otros se efectuará **en el período impositivo en el que
> se haya realizado la imputación contable, siempre que de ello no se derive una tributación inferior**
> a la que hubiere correspondido por aplicación de las normas de imputación temporal prevista en los
> apartados anteriores.»

**(a) Registro.** El párrafo primero (`:406`) solo admite dos registros —cuenta de pérdidas y ganancias,
o cuenta de reservas «si así lo establece una norma legal o reglamentaria»— y añade una excepción
—elementos que puedan amortizarse libremente o de forma acelerada—. Eso no es un booleano: son tres
estados y una condición de respaldo legal. **Decisión:** enumeración `LisAccountingRecord`
(`ProfitAndLossAccount`, `ReserveAccount`, `NotRecordedInAccounts`) más
`reserve_account_backed_by_legal_or_regulatory_norm` y `freely_or_accelerated_depreciable_asset`. Un
gasto no registrado, o registrado en reservas sin norma que lo ampare, **no es deducible** y su
resultado es `ExpenseNotDeductible`; para los ingresos el párrafo primero no impone requisito de
registro —habla solo de gastos—, así que un ingreso no registrado se imputa por su devengo.

**(b) Las dos direcciones, que son asimétricas.** La excepción del párrafo segundo alcanza solo a
**gastos contabilizados después** de su devengo y a **ingresos contabilizados antes**. En la dirección
contraria —gasto contabilizado antes, ingreso contabilizado después— la regla general manda: se imputa
en el período que corresponde por los apartados anteriores. La asimetría no es un descuido del texto:
solo permite seguir el registro contable cuando ese registro **retrasa el gasto** o **adelanta el
ingreso**, es decir, cuando la lectura conservadora es la que sube la carga. **Decisión:** internos
`accounting_record_later_than_accrual` y `accounting_record_earlier_than_accrual`, y la excepción solo
se aplica en el par asimétrico y con la prueba de (c) superada.

**(c) La prueba de no tributación inferior.** La excepción no opera si de seguir el registro contable
resulta una tributación inferior. Es un juicio sobre **cuotas de al menos dos períodos**, y por eso no
puede calcularse dentro de un scope que mira un período y no conoce el tipo del art. 29 ni la base del
otro período:

- no cabe deducirlo de la fecha ni del importe (no es una condición objetiva);
- no cabe aproximarlo con el tipo de gravamen de un solo período: el art. 29 y la DT 44.ª cambian por
  ejercicio, y el juicio compara el conjunto de los períodos afectados;
- el repo ya trata este tipo de exigencia como **hecho del llamador con evidencia** cuando la prueba no
  es un cálculo del propio precepto (precedente de método: la «prueba de precio entre partes
  independientes» del art. 37.1.b LIRPF en `W1-08`).

**Decisión.** Entra como hecho explícito y con nombre completo:
`no_lower_taxation_than_under_preceding_apartados`, «la imputación en el período del registro contable
no produce una tributación inferior a la que habría resultado de los apartados anteriores». El módulo
no la presume: sin ella, la excepción no se aplica y manda la regla general. Su cálculo completo, si
alguna vez se automatiza, no es un scope de este ticket (§11 y §12 O-4).

**(d) El ejercicio correcto.** «Se imputarán en el período impositivo que corresponda» y «en el período
impositivo en el que se haya realizado la imputación contable» son dos períodos determinables con las
fechas que ya entran (`accrual_date`, `accounting_record_date`) y los dos cierres de período. Cada
evaluación responde **para un período**: `imputation_outcome` dice si el importe se integra en este
(`ImputedInPeriodByAccrual`, `ImputedInPeriodByAccountingRecord`), si pertenece a otro
(`ImputedInAnotherPeriod`) o si no es deducible nunca (`ExpenseNotDeductible`). Recorriendo los
períodos con la misma entrada, el importe aparece en **exactamente uno**: esa es la prueba de que no
hay doble imputación, y es lo que las suite del Coder y del Oracle tienen que enseñar (§13).

**Lo que no se modela aquí.** Que la imputación correcta caiga en un período ya declarado exige una
rectificación (LGT), y eso no es una regla del art. 11.3.1.º: se documenta y se deja al llamador. El
contrato no publica ninguna bandera de «rectificar», porque la LIS no la crea.

### 9. El deterioro del párrafo cuarto se reparte, no se resta

El párrafo cuarto (`:420`) dice: «No resultará fiscalmente deducible el deterioro de valor de los
créditos **respecto de aquel importe que no haya sido objeto de integración** en la base imponible por
aplicación del criterio establecido en este apartado, hasta que esta se realice».

El contrato anterior restaba un importe de crédito a un importe de deterioro
(`impairment_loss_amount − income_not_yet_integrated`), dos magnitudes de distinta naturaleza: con un
crédito de 100 del que 40 ya está integrado y un deterioro de 30, la resta da −70 y la deducción se
anula, cuando la lectura del precepto es que el deterioro atribuible a los 60 no integrados (18) no es
deducible y los 12 restantes sí.

**Decisión.** Se reparte proporcionalmente al importe no integrado, con el total del crédito como
denominador:

```
non_deductible_share        = receivable_not_yet_integrated_amount ÷ total_receivable_amount
non_deductible_impairment   = impairment_loss_amount × non_deductible_share
deductible_impairment_loss  = impairment_loss_amount − non_deductible_impairment   (nunca < $0.00)
```

`total_receivable_amount` es la entrada nueva que faltaba; sin ella el reparto no era expresable. La
lectura alternativa y su efecto están en §12 O-2.

### 10. Redondeo y conservación

Reglas que la implementación y las dos suites tienen que respetar (ADR 003 §3):

1. **La proporción se compone en `decimal`.** `payable_share_through_period_end` y su hermana son
   cocientes de importes; ninguna razón se calcula en `money`.
2. **Un solo producto y un solo redondeo por acumulado:** `operation_rent × payable_share…` es un
   producto `money × decimal`, que redondea una vez. El importe del período es una **resta** de dos
   `money` ya redondeados, y una resta no redondea.
3. **Conservación por telescopaje.** La suma de `imputable_income` de todos los períodos es igual a
   `rent_imputable_through_period_end` del último período, sin céntimos sueltos por construcción. No
   hay un «período de cierre» que absorba un residuo, porque no hay residuo que absorber.
4. **El signo se conserva.** Una renta negativa (pérdida) se imputa con su signo: el art. 11.4 habla
   de «las rentas» y el art. 10.1 de «el importe de la renta obtenida», sin acotar en cero (ADR 003
   §4.1). La base imponible del art. 10.1 se conserva negativa y el suelo no se aplica aquí.
5. **Divisores blindados.** `total_consideration` y `total_receivable_amount` son los dos únicos
   divisores (`zero_divisor_fields`). Con `total_consideration = $0.00` no hay cobros que repartir y
   el criterio es `AccrualNotADeferredOperation`; con `total_receivable_amount = $0.00` no hay crédito
   y la deducción es `$0.00`. Ninguna de las dos ramas puede abortar por división por cero, y eso se
   prueba con la clase `zero_divisor`.
6. **Tope de la proporción en el 100 %.** Una lista de vencimientos cuyo total exceda la
   contraprestación es un error del llamador; la proporción se acota en el 100 % para no imputar más
   renta que la que la operación tiene. Es un tope aritmético, no un umbral legal, y no entra en
   `boundary_thresholds`.

### 11. Lo que queda fuera, y por qué el sucesor es uno solo

Fuera del alcance de `W4-IS-07`, citado y no modelado: art. 11.2 (`:404`, criterios de imputación
excepcionales sujetos a aprobación administrativa), art. 11.3.2.º (`:410`, cargos y abonos a reservas
por cambios de criterio contable), art. 11.8 (seguros de vida con riesgo de inversión), arts. 11.9 y
11.10 (rentas negativas intragrupo), art. 11.12 (límite del 70 % de las dotaciones con activo por
impuesto diferido), art. 11.13 (quitas y esperas concursales) y la disposición transitoria del art.
11.4 para operaciones realizadas en períodos iniciados antes de 2015 (`:4236`).

**Decisión sobre el sucesor.** Se crea **un** ticket sucesor, `W4-IS-09`
(`Lis_accounting_policy_change`, art. 11.3.2.º), porque ese ordinal es un régimen completo y autónomo
—con su propio supuesto de hecho y su propia exclusión de doble cómputo— y no cabe como apéndice de
`W4-IS-07` sin volver a mezclar dos regímenes en una sola spec. Se añade **congelado y con
`needs_adr: true`**, de modo que queda escrito y **no se lanza**: el alta efectiva en la cola y su
revisión son del Integrador, y este ADR no arranca implementación alguna (§13).

**No se crea** un ticket para la prueba de no tributación inferior de §8(c). Un scope que recibiera dos
cuotas ya calculadas y devolviera un booleano no calcularía nada: el juicio exige las dos
liquidaciones completas, que es lo que el llamador tiene y el módulo no. Se queda como hecho explícito
con evidencia, que es el patrón del repo para las pruebas que no son cálculo del propio precepto. El
componente financiero de §7 tampoco genera ticket: sin el Código de Comercio ni el PGC fijados en
`sources/`, un módulo suyo tendría que inventar la regla de reparto.

## 12. Cuestiones interpretativas abiertas (no aprobadas por este ADR)

Ninguna de las tres se autoaprueba. Las tres **bloquean `validado_aeat`** y ninguna bloquea el
modelado, porque el ADR fija la lectura que se implementa y deja escrito su alternativa.

**O-1 · Alcance de «las rentas» del art. 11.4 sobre el componente financiero.** Si el precio aplazado
lleva un componente financiero explícito o implícito, ¿la regla de proporcionalidad del párrafo primero
alcanza también a esa remuneración del tiempo, o solo al precio de la transmisión? Lectura que se
implementa: solo al precio (§7), porque el art. 11.1 ya imputa por devengo lo que la operación devenga
con el paso del tiempo y el art. 11.4 habla de «los correspondientes cobros» de la contraprestación.
Efecto de la lectura alternativa: la renta imputable de cada período sería mayor en la parte financiera
y el denominador tendría que incluirla; cambiaría un resultado, no un caso límite. Falta la firma de un
revisor jurídico con el PGC a la vista.

**O-2 · Magnitud sobre la que se mide el «importe que no haya sido objeto de integración» (art. 11.4,
párrafo cuarto).** ¿Es el importe del crédito pendiente —lectura que se implementa (§9), que exige el
reparto proporcional— o la renta pendiente de integrar, que es lo que literalmente publica
`pending_rent_not_integrated`? La segunda lectura no necesita `total_receivable_amount` y da una
deducción distinta en cuanto el deterioro y el crédito no coincidan. Falta la firma de un revisor
jurídico.

**O-3 · Forma, plazo e irrevocabilidad de la opción por el criterio del devengo (art. 11.4, párrafo
primero).** El texto dice «excepto que la entidad decida aplicar el criterio del devengo» y no fija ni
la forma de la decisión, ni el plazo, ni si se puede revertir, ni su reflejo contable. El contrato la
recibe como hecho; no la presume, no la condiciona por ejercicio y no la revoca. Cerrar la duda exige
la fuente que no está en `sources/` (la norma contable o el modelo de declaración).

## 13. Consecuencias

1. **Spec recongelada.** `docs/wave4_backlog/sociedades.json` publica la nueva `catala_metadata` de
   `W4-IS-07` con su `catala_metadata_sha256` recalculado, y el extracto de la nueva huella viaja al
   esqueleto `src/lis/2026/lis_taxable_base.catala_en.md` para que la spec del módulo no siga
   mintiendo. Los otros siete tickets del fragmento no cambian.
2. **Contratos conservados.** `LisTaxableBase` (arts. 10.1 y 10.3) y el bloque de reversión
   (`reversal_amount`, `reversal_of_non_deductible_expense`, `imputable_reversal_income`, arts. 11.5 y
   11.6) se mantienen con los mismos nombres y tipos: su lectura no tenía defecto. Cambia lo que el
   ADR enmienda y nada más.
3. **Entregas anteriores.** #14 y #15 **quedan abiertas y en borrador** como evidencia del defecto.
   No se rebasan sobre el recongelado: sus casos se calcularon sobre el contrato viejo y ni el Coder ni
   el Oracle antiguos pueden migrarse sin recalcular. El plan de migración —qué caso de cada suite se
   reescribe, cuáles se conservan como regresión del defecto, y cómo se cruzan— está en
   `docs/reports/W4-IS-07_recongelado_migracion.md`, junto con las instrucciones separadas del Coder
   nuevo y del Oracle ciego nuevo.
4. **Consumidores.** Ningún módulo de `src/` consume hoy las salidas de `W4-IS-07`: el llamador compone
   `tax_adjustments` para `LisTaxableBase` y nadie engancha `imputable_income`. Los consumidores
   afectados son de documentación y de contrato —`docs/SYMBOLS_INDEX.md` (autogenerado),
   `docs/GLOSSARY.md` vía `docs/glossary_proposals/W4-IS.md`, `docs/COVERAGE.md`,
   `docs/CASE_JOINT_TAX_OPTIMIZATION.md` y el cierre del Planner— y quedan actualizados en el mismo
   cambio. `W4-IS-08` depende de `W4-IS-07` por `depends_on`, no por interfaz: su spec no cambia.
5. **Pruebas exigibles a las dos suites nuevas** (§13 del plan de migración lo detalla):
   - **coste distinto de cero** en al menos dos casos, con `operation_rent ≠ total_consideration`, que es
     el caso que el contrato viejo no podía acertar;
   - **varios períodos** de la misma operación, con la suma telescópica exacta y el importe en un único
     período por ítem;
   - **fronteras**: `$0` con `zero_divisor` en los dos divisores, el corte del año del art. 11.4 con
     `|fecha + 1 año|` exacto y un día a cada lado (`boundary_dates`), lista vacía y de un solo
     vencimiento (`empty_and_singleton_list`) y renta negativa (`negative_money`);
   - **art. 11.3.1.º, párrafo segundo**: gasto devengado antes y contabilizado después con y sin la
     prueba de no tributación inferior; ingreso contabilizado antes; la dirección contraria en los dos
     sentidos; registro en reservas con y sin norma que lo ampare; gasto no registrado y la excepción
     del elemento amortizable libremente; y el mismo ítem evaluado en los dos períodos afectados.
6. **Procedencia.** `W4-IS-07` sigue en `pendiente` en `docs/COVERAGE.md`. Este ADR no valida nada: fija
   la spec, y la cifra fiscal solo será publicable cuando haya Coder, Oracle ciego nuevo, auditoría
   independiente y Wave Gate 3. Ningún estado pasa a `validado_aeat` ni a `auditado` por este cambio.

## 14. Indicaciones por rol

- **Coder (nuevo, sobre la spec recongelada).** Copia la `catala-metadata` **completa y sin cambios**
  desde `docs/wave4_backlog/sociedades.json`, con la huella que declare el fichero. Prohibido renombrar
  campos, añadir salidas o deducir la renta de los cobros. Divisores guardados como manda §10.5, signo
  conservado como manda §10.4 y un solo redondeo por acumulado como manda §10.2. Los tests cubren §13.5
  con los cuatro puntos de frontera por umbral.
- **Oracle (nuevo, ciego).** Recibe solo la spec congelada, el texto fijado de los arts. 10, 11 y 28 y
  la ruta de su fichero. No lee el módulo ni los tests del Coder, ni los valores esperados de #15. Sus
  casos se calculan a mano desde el BOE, con coste distinto de cero, varios períodos y las fronteras de
  §13.5. Si un caso discrepa, se escala con su cierre; no se ajusta.
- **Auditor.** Revisa en el diff que la renta no se ha vuelto a derivar de los cobros, que ningún
  acumulado se publica como importe del período, que el art. 28 no se usa como fecha de imputación y
  que las tres dudas de §12 no se han cerrado por la puerta de atrás (por ejemplo, colando el
  componente financiero en `operation_rent`).
