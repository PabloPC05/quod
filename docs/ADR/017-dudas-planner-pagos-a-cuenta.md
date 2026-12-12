# ADR-017: Dudas del Planner de la Oleada 4A (pagos fraccionados y retenciones)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4A; `W4-PF-01` a `W4-PF-06`)
- **Ámbito:** RIRPF (RD 439/2007) arts. 75.1.c), 75.2.a), 75.2.b), 75.3.f), 75.3.g), 95.1,
  95.4, 95.5, 95.6, 99, 100, 101, 102, 103, 110.1.b), 110.3.b), 110.3.c) y 111.1; LIRPF
  (Ley 35/2006) arts. 43.1, 101.4, 101.5, 101.6 a 101.8 y 101.11
- **Fuentes:**
  - RIRPF fijado en `sources/MANIFEST.json` como `RIRPF_439_2007`: `BOE-A-2007-6820`, commit
    `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`, SHA-256
    `475b41ff1678c27a334e833ac2afcb607addb961c059aa5b2d6eb177bd3b48d6`, 609.718 bytes.
  - Instantánea `RIRPF_439_2007_PRE2027_A`: `BOE-A-2007-6820`, commit
    `42269705b9fe77b1a0287b361335ad251c6f0702`, SHA-256
    `331c1a61a17efb2813807b8a288ce7a2583ca0ad7e900906ee1108742be84be4`, `snapshot_of`
    `RIRPF_439_2007`, `use_for` «RIRPF art. 85», «RIRPF art. 109.2» y «RIRPF art. 110.5».
  - LIRPF `LIRPF_35_2006` (`37c43499…07347`) y su instantánea `LIRPF_35_2006_PRE2027_A`
    (`f6d1505b…daee2`, `use_for` «LIRPF art. 101.11»).
  - `sources/README.md`, tabla «Vigencia: las versiones fijadas incluyen redacciones con efectos
    2027-01-01»: arts. 85, 109.2 y 110.5 RIRPF y art. 101.11 LIRPF.
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), redondeo único y `money`
    frente a `decimal` (§3), conservación del signo y precondiciones del llamador (§4).
  - `docs/ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md` §4: encargo y contrato del
    fragmento de esta oleada.
  - `src/lirpf/2026/withholdings.catala_en.md` (W1-18), `docs/WAVE1_BACKLOG.json` (W1-18) y
    `docs/GLOSSARY.md` §«Withholdings (W1-18)»: inventario de lo ya implementado.

## Contexto y ambigüedad detectada

El encargo de la 4A es cerrar los pagos a cuenta del IRPF de las personas físicas que la Oleada 1
no cubrió. La Oleada 1 los abordó con un solo módulo, `Withholdings` (W1-18), que se detuvo en el
tipo de retención: para el trabajo lo calculó entero (arts. 82 a 86 RIRPF), pero para las rentas
con tipo fijo se limitó a publicar el porcentaje del art. 101 LIRPF y dejó fuera la base, los
supuestos de no sujeción y el importe. Al leer el texto fijado aparecen seis clases de
ambigüedad que ningún módulo puede resolver por su cuenta: el reparto con lo ya implementado, la
vigencia de dos apartados del art. 110, la lectura de la regla del 2 por ciento sin dato-base, la
duplicación aparente de dos reglas que W1-18 ya calcula, las dos bases alternativas del art. 99.3
y las cuatro remisiones a normas que no están en `sources/`. Las seis dudas se cierran aquí;
ninguna queda con `needs_adr` y ninguna con severidad alta en los cierres de los tickets.

## Decisiones

### 1. Reparto con W1-18: W1-18 fija el tipo, esta oleada fija la base, la no sujeción y el importe

`Withholdings` (W1-18) publica tres *scopes* y un límite, y **no vuelve a modelarse**:

| Pieza | Dónde está | Qué publica |
| :--- | :--- | :--- |
| `WithholdingExclusionLimit` | W1-18 (art. 81 RIRPF) | El límite cuantitativo que excluye la retención del trabajo |
| `EmploymentWithholdingRate` | W1-18 (arts. 80, 82 a 86 RIRPF y 101.1 LIRPF) | `withholding_rate` y `withholding_amount` del trabajo por el procedimiento general |
| `FixedWithholdings` | W1-18 (art. 101 LIRPF y art. 95.1 RIRPF) | `withholding_rate` de las diecisiete clases de renta con tipo fijo |
| `QuarterlyInstallmentsMod130` | W1-18 (arts. 109 a 111 RIRPF y 101.11 LIRPF) | `installment_payment` del Modelo 130 (estimación directa) |

La frontera queda congelada así, precepto por precepto:

| Precepto | W1-18 | Esta oleada | Ticket |
| :--- | :--- | :--- | :--- |
| Art. 75.1.c) y 75.2.a) y b) (sujeción) | No lo modela: clasifica la renta con `WithholdingIncomeClass` | Fija qué renta entra en cada *scope* y qué supuestos quedan excluidos | PF-02, PF-03, PF-05 |
| Art. 75.3.f) (premios hasta 300 euros) | No | Umbral de 300 euros sobre la base | PF-05 |
| Art. 75.3.g) (arrendamientos excluidos) | No | Los tres supuestos, con el umbral de 900 euros | PF-02 |
| Art. 95.1, párrafo primero (15 %) | Sí (`ProfessionalActivity`) | Solo el importe sobre los ingresos íntegros | PF-03 |
| Art. 95.1, párrafo segundo (7 % de inicio) | **No** | El período de inicio y los dos siguientes, con sus dos condiciones | PF-03 |
| Art. 95.1, párrafo cuarto (7 % de las letras a) a d)) | Sí, como hecho `professional_seven_percent_rate_applies` | No se recalcula el umbral de 15.000 euros y el 75 % | — |
| Art. 95.1, párrafo final (60 % de Ceuta y Melilla) | Sí, dentro del tipo | No se vuelve a aplicar | — |
| Arts. 95.4, 95.5 y 95.6 | El tipo de las tres clases (`AgriculturalOrLivestockActivity`, `ForestryActivity` y `BusinessActivityUnderObjectiveEstimation`) | La base, la exclusión de subvenciones e indemnizaciones y la no retención del art. 95.6.3.º | PF-04 |
| Arts. 99, 100 y 101 (importe) | Solo el porcentaje | La base, los umbrales de no sujeción y el importe | PF-02, PF-05 |
| Arts. 102 y 103 (ingresos a cuenta en especie) | **No**: están declarados fuera de alcance en su nota de cabecera | La base (valor del art. 43.1 y su incremento del 20 %), la exclusión del art. 102.2 y el importe | PF-06 |
| Art. 110.1.b), 110.3.b) y 110.3.c) | **No**: solo modela la letra a) del 110.1 | El pago fraccionado de la estimación objetiva (Modelo 131) | PF-01 |

**Decisión.** Ningún *scope* de la 4A devuelve un porcentaje que `Withholdings` ya publique: lo
recibe como `input` y el enlace se declara en `consumes` con el nombre real del `output`
(`FixedWithholdings.withholding_rate`, `EmploymentWithholdingRate.withholding_rate`). La 4A
publica la base, la procedencia de la retención y el importe. La única tasa nueva es el 7 por
ciento del período de inicio del art. 95.1, párrafo segundo, que W1-18 no modela.

**Deuda de contrato detectada.** El `produces` de W1-18 en `docs/WAVE1_BACKLOG.json` declara solo
`EmploymentWithholdingRate.withholding_amount` y `QuarterlyInstallmentsMod130.installment_payment`,
pero los dos `withholding_rate` que esta oleada consume son `output` reales del módulo
(`src/lirpf/2026/withholdings.catala_en.md`). Los ocho `consumes` afectados —siete de W1-18 y uno
de W1-02— quedan con `status: "pending"` y su nota lo dice: el Integrador debe ampliar el
`produces` de la Oleada 1 o cablear el `output` del scope. Lo mismo ocurre con
`Employment_gross.InKindValuation.taxable_in_kind_income` (W1-02, art. 43.1 LIRPF), que existe en
el módulo y no en su contrato.

### 2. El art. 110 RIRPF se transcribe de la instantánea `pre2027/`

El art. 110 fijado en `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` tiene un **apartado 5
nuevo**, «La opción establecida en la letra a) del apartado 11 del artículo 101 de la Ley…», que
calcula cada pago como «el 25 por ciento del resultado de aplicar … el porcentaje resultante de
sumar el tipo medio de gravamen general estatal y autonómico», con efectos 1 de enero de 2027
(RDL 43/2026). El mismo real decreto-ley reescribe el art. 109.2 y añade la disposición
transitoria 22.ª (plazo extraordinario para ejercitar la opción en 2027). El `MANIFEST` lo tiene
previsto: la instantánea `RIRPF_439_2007_PRE2027_A` declara `use_for` «RIRPF art. 85», «RIRPF art.
109.2» y «RIRPF art. 110.5», y el diff entre las dos copias solo toca esos tres apartados y la
transitoria.

**Decisión.** `W4-PF-01` transcribe el art. 110 **y el art. 111.1** de
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md:3288-3388`, que es la
redacción vigente durante 2026. El art. 110.5 y la DT 22.ª se excluyen citándolos en la nota del
módulo. El art. 109.2 no se modela: la exclusión de la obligación de pago fraccionado de las
actividades profesionales con al menos el 70 por ciento de ingresos retenidos ya está en
`QuarterlyInstallmentsMod130.withholding_obligation_excluded` (W1-18) y su redacción de 2027
—que sustituye el supuesto por dos circunstancias sobre la cifra de negocios y la cuota
diferencial— no rige en 2026. Los arts. 95, 99, 100, 101, 102 y 103 son idénticos en las dos
copias y se citan del fichero principal.

### 3. Art. 110.1.b): los tres porcentajes y el 2 por ciento sin dato-base

El art. 110.1.b) dice: «Por las actividades que estuvieran en el método de estimación objetiva, el
4 por ciento de los rendimientos netos resultantes de la aplicación de dicho método en función de
los datos-base del primer día del año a que se refiere el pago fraccionado o, en caso de inicio de
actividades, del día en que éstas hubiesen comenzado. No obstante, en el supuesto de actividades
que tengan sólo una persona asalariada el porcentaje anterior será el 3 por ciento, y en el
supuesto de que no disponga de personal asalariado dicho porcentaje será el 2 por ciento. Cuando
alguno de los datos-base no pudiera determinarse el primer día del año, se tomará, a efectos del
pago fraccionado, el correspondiente al año inmediato anterior. En el supuesto de que no pudiera
determinarse ningún dato-base, el pago fraccionado consistirá en el 2 por ciento del volumen de
ventas o ingresos del trimestre»
(`sources/…/pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md:3296-3300`).

**Decisiones.**

1. **Los tres porcentajes se eligen por el número de personas asalariadas**, con cortes exactos:
   `salaried_workers_count = 0` → 2 por ciento, `= 1` → 3 por ciento, `>= 2` → 4 por ciento. El
   texto usa «sólo una persona asalariada» y «no disponga de personal asalariado», que son
   cardinales, no umbrales con céntimos: no hay horquilla que resolver (ADR 003 §1.2, regla 4).
   La entrada es un `integer` y no un booleano, para que el Oracle pruebe 0, 1, 2 y el primer
   valor fuera de rango.
2. **Sin dato-base, la regla especial sustituye a la general.** «El pago fraccionado consistirá
   en el 2 por ciento del volumen de ventas o ingresos del trimestre» no es un mínimo ni un
   complemento del porcentaje por personal asalariado: es el cálculo entero del pago cuando no
   hay ningún dato-base, con el volumen de ventas como base. Se modela como excepción etiquetada
   de la regla general y no con una condición negativa.
3. **«Cuando alguno de los datos-base no pudiera determinarse … se tomará el correspondiente al
   año inmediato anterior»** no es un cálculo del módulo: la entrada
   `objective_estimation_net_income` es ya el rendimiento neto resultante de aplicar el método
   con los datos-base que correspondan. El Planner no reconstruye el método objetivo del art. 31
   LIRPF ni los arts. 32 a 39 RIRPF, que la Oleada 1 no modela.

### 4. El cuadro del art. 110.3.c) se calcula también en esta oleada, y no es una duplicación

El cuadro de minoración por rendimientos netos del ejercicio anterior —«Igual o inferior a 9.000:
100» / «Entre 9.000,01 y 10.000: 75» / «Entre 10.000,01 y 11.000: 50» / «Entre 11.000,01 y
12.000: 25»— ya está implementado en `QuarterlyInstallmentsMod130.prior_year_minoracion`
(W1-18), y el art. 110.3.c) lo hace aplicable a todos los pagos fraccionados, no solo al 130.

**Decisión.** `W4-PF-01` lo calcula otra vez. El motivo no es una preferencia: en W1-18 el importe
es una variable `internal` y el contrato `produces` del esquema solo admite `output`, de modo que
no hay forma de consumirlo sin reabrir el ticket de la Oleada 1. No se crea ningún tipo
compartido —la tabla es una cadena de comparaciones sobre `money` y cuatro literales del texto, no
una escala de `Fiscal_math`— y la lectura es única porque los tramos están cerrados por las dos
columnas del cuadro: al tener `money` dos decimales, «entre 9.000,01 y 10.000» es «superior a
9.000 y no superior a 10.000» (ADR 003 §1.1 y §1.2, precisión segunda). Si en el futuro W1-18
publica la minoración como `output`, este ticket debe pasar a consumirla y borrar su copia.

### 5. El 7 por ciento del párrafo cuarto del art. 95.1 queda en W1-18; el del párrafo segundo es nuevo

El art. 95.1 contiene dos reglas del 7 por ciento con hechos distintos:

- **Párrafo segundo:** contribuyentes que **inician** el ejercicio de actividades profesionales,
  «en el período impositivo de inicio de actividades y en los dos siguientes, siempre y cuando no
  hubieran ejercido actividad profesional alguna en el año anterior a la fecha de inicio», con
  comunicación al pagador.
- **Párrafo cuarto:** rendimientos satisfechos a recaudadores municipales, mediadores de seguros
  con auxiliares externos, delegados comerciales de Loterías y Apuestas del Estado y actividades
  de los grupos 851, 852, 853, 861, 862, 864 y 869 de la sección segunda y agrupaciones 01, 02, 03
  y 05 de la sección tercera de las Tarifas del IAE, con el doble requisito cuantitativo de
  15.000 euros y más del 75 por ciento de la suma de rendimientos.

**Decisión.** El párrafo cuarto sigue donde W1-18 lo puso: es un hecho del pagador
(`professional_seven_percent_rate_applies`) y su umbral **no se recalcula aquí**, porque el
agregado que compara —el conjunto de «tales actividades»— es propio de esa letra y repetir su
cálculo en un segundo módulo abriría dos lecturas del mismo 15.000/75 por ciento. El párrafo
segundo es el que la 4A añade: se cuenta en **períodos impositivos**
(`tax_periods_since_activity_start`: 0 en el de inicio, 1 y 2 en los dos siguientes, 3 o más fuera
del supuesto), no en fechas, porque el texto habla de períodos, y exige además los dos hechos
—no haber ejercido actividad profesional el año anterior y haber comunicado la circunstancia—.
Cuando el párrafo segundo aplica, el tipo es el 7 por ciento con independencia del que llegue de
W1-18: los dos supuestos dan el mismo porcentaje, de modo que no hay prelación que resolver y no
se declaran excepciones hermanas.

### 6. La reducción del 60 por ciento de Ceuta y Melilla se aplica una sola vez

Cinco preceptos del alcance reducen el tipo en un 60 por ciento para los rendimientos con derecho
a la deducción del art. 68.4 LIRPF: art. 95.1, párrafo final; art. 100, párrafo segundo; art.
101.2 LIRPF (por remisión de los apartados 2 a 5 y 8 del art. 101); art. 110.2; y las
reducciones ya incorporadas al tipo de W1-18.

**Decisión.** La reducción se aplica **en el módulo que calcula el porcentaje, nunca en el que
calcula la base**. Como los porcentajes de los arts. 95.1 (párrafo cuarto), 95.4 a 95.6, 100 y 101
llegan ya reducidos de `FixedWithholdings`, los *scopes* `PfUrbanLeaseWithholding`,
`PfFarmingForestryAndObjectiveWithholding`, `PfImageRightsAndOtherIncomeWithholding`,
`PfPrizesWithholding` y `PfSubscriptionRightsWithholding` **no reciben** el hecho de Ceuta y
Melilla: aplicarlo otra vez daría el 14,44 o el 2,8 por ciento por duplicado. Los dos módulos que
sí calculan su propio porcentaje —`PfProfessionalActivityWithholding` (el 7 por ciento de inicio) y
`PfObjectiveEstimationInstallment` (el 4, 3 o 2 por ciento del art. 110.1.b)— sí lo reciben, y la
reducción se compone en `decimal` antes del único producto sobre la base.

### 7. Las exclusiones del art. 75.3 se modelan con una sola condición positiva

El art. 75.3.g) enumera tres supuestos en los que «no existirá obligación de practicar retención»
sobre los arrendamientos urbanos, y el art. 75.3.f) dos para los premios. Las tres letras g)
pueden concurrir a la vez en el mismo arrendamiento y la ley no las jerarquiza.

**Decisión.** Cada bloque de exclusiones se declara **una sola vez** como condición positiva
(`retention_excluded`) y se engancha a la regla general con `label`/`exception`; no se escriben
tres excepciones hermanas, que en Catala 1.3.2 lanzan `Conflict` aunque den el mismo valor
(`docs/CATALA_1X_SPEC.md` §6), ni una condición negativa en la regla general, que es lo que
prohíbe `AGENTS.md` §1.2. La condición positiva es la del texto: «cuando se trate de arrendamiento
de vivienda por empresas para sus empleados», «cuando las rentas … no superen los 900 euros
anuales» y «cuando la actividad del arrendador esté clasificada en … el grupo 861 … no hubiese
resultado cuota cero». «No superen» y «no sea superior a» se traducen como `<=` (ADR 003 §1.1) y
se comparan `money` con `money` (ADR 003 §3.b).

### 8. La base del art. 100: los conceptos satisfechos al arrendador, sin el IVA

El art. 100 fija la retención como «el resultado de aplicar el porcentaje del 19 por ciento sobre
todos los conceptos que se satisfagan al arrendador, excluido el Impuesto sobre el Valor
Añadido». El precepto no enumera los conceptos ni dice si la exclusión del IVA se hace sumando
importes sin IVA o restando un IVA ya incluido.

**Decisión.** La base entra como una sola entrada, `lease_consideration_excluding_vat`, y el
nombre del campo declara el contrato: el llamador suma los conceptos **sin IVA**. No se modela un
`gross_lease_consideration` con un `vat_amount` que restar, porque el IVA no es un concepto de la
renta y una resta admitiría un IVA mal tipado; y no se enumeran los conceptos porque cuáles son
—renta, servicios, gastos repercutidos— es un hecho del contrato, no un cálculo del Reglamento.

### 9. La tabla de epígrafes del art. 95.6.2.º no genera enumeración

El art. 95.6.2.º transcribe diecinueve filas de la sección primera de las Tarifas del IAE (314 y
315; 316.2, 3, 4 y 9; 453 dos veces; 463; 468; 474.1; 501.3; 504.1; 504.2 y 3; 504.4, 5, 6, 7 y 8;
505.1, 2, 3 y 4; 505.5; 505.6; 505.7; 722 y 757), con el código y la descripción de la actividad y
**ninguna cifra**.

**Decisión.** La tabla se transcribe literalmente en el cuerpo del módulo y **no** se congela como
enumeración de diecinueve constructores. La diferencia con la tabla del art. 12.1.a) LIS —que sí se
congeló como `LisDepreciationAssetClass` (ADR 011 §10)— es que aquella fija un coeficiente y un
período con los que se calcula, y esta no fija ninguna magnitud: congelarla solo añadiría
diecinueve nombres que el modelo no usa, y decidir si la actividad del contribuyente está en un
epígrafe exige las Tarifas del IAE, que no están en `sources/`. El llamador elige el constructor
`BusinessActivityUnderObjectiveEstimation` de `PfEconomicActivityClass` cuando la actividad está
en la tabla; el módulo no comprueba la clasificación.

### 10. Art. 99.3: dos bases alternativas, no dos bases acumulables

El art. 99.3 fija la retención sobre derechos de suscripción en el 19 por ciento «sobre el importe
obtenido en la operación o, en el caso de que el obligado a practicarla sea la entidad depositaria,
sobre el importe recibido por ésta para su entrega al contribuyente».

**Decisión.** Las dos bases son **alternativas** y las selecciona el llamador con un booleano
(`withholding_obligor_is_depositary_entity`), como el propio texto hace con «o, en el caso de
que». No se toma `Money.max` ni `Money.min` de las dos —la ley no las hace concurrentes y la
elección depende de quién retiene, no de qué importe es mayor— ni se deja una sola entrada, que
perdería el caso de la entidad depositaria, que es el habitual en las transmisiones con depósito
colectivo.

### 11. Las remisiones que no se pueden formalizar entran como entradas del llamador

Ninguna remisión del alcance se resuelve dentro del módulo. El reparto, con el motivo:

| Remisión del texto | Estado en `sources/` | Cómo entra |
| :--- | :--- | :--- |
| Rendimiento neto de la estimación objetiva (art. 31 LIRPF y arts. 32 a 39 RIRPF, para el art. 110.1.b) | **No modelado** en la Oleada 1: W1-07 solo fija los límites del art. 32.2 y las reducciones del art. 32.1 | Entrada `objective_estimation_net_income` |
| Valor de la retribución en especie del art. 43.1 LIRPF (art. 102.1) | **Disponible**: `Employment_gross.InKindValuation.taxable_in_kind_income` (W1-02) | Entrada `payment_in_kind_value`, enlace declarado en `consumes` |
| Tarifas del IAE (RD Legislativo 1175/1990), para el art. 95.6.3.º, el art. 95.4 y el art. 95.6.2.º | **No disponible** | Hechos del pagador: el grupo 861 sin cuota cero y la clase de actividad |
| Ajuste secundario del art. 18.11 LIS (art. 103.2) | **Disponible** la LIS (`LIS_27_2014`), pero fuera del alcance de esta oleada | Entradas `agreed_value` y `market_value` |
| Acuerdos previos de valoración (DA 2.ª RIRPF, para el art. 102.1) | **Disponible** en el propio RIRPF | El valor entra ya determinado por el acuerdo: es un acto administrativo, no un cálculo |
| Órdenes que aprueban los Modelos 111, 115, 131, 180 y 190 | **No disponibles** | Fuera de alcance: no se modela ninguna casilla, plazo ni obligación formal |

Ningún módulo inventa una cifra que no esté en `sources/`: cuando el dato falta, es una entrada y
el contrato se escribe al lado del `scope` (ADR 003 §4).

### 12. Redondeo, unidades y fronteras

1. **Un solo redondeo por resultado legal (ADR 003 §3.c.1 y §3.d).** Todos los tipos de la oleada
   son fracciones `decimal` en [0, 1]; la composición de dos reducciones (`4 % × 40 %`, `7 % × 40
   %`, `valor × 1,2`) se hace en `decimal` y el importe es **un único producto `money * decimal`**.
   Ningún *scope* encadena dos productos sobre `money`.
2. **El tipo nunca se convierte a `money`** y se publica como fracción (`7 %` = `0.07`), que es la
   unidad única del proyecto (ADR 003 §3.e.2).
3. **Los importes legales del cuadro del art. 110.3.c) y las diferencias de importes**
   (`installment_before_deductions - deductions`, `valor convenido - valor de mercado`,
   `ingresos - subvenciones - indemnizaciones`) son `money` (ADR 003 §3.b), y su signo se conserva
   donde la ley lo admite (ADR 003 §4).
4. **Fronteras.** Cada umbral de `boundary_thresholds` se prueba en `0`, `u − 0,01`, `u` y
   `u + 0,01`: los cinco del cuadro del art. 110.3.c), los 900 euros del art. 75.3.g).2.º y los 300
   euros del art. 75.3.f). Los cortes de enumeración (personal asalariado 0/1/2 o más, y las
   cuatro clases del art. 95) se prueban en cada constructor y en el primer valor fuera de rango:
   `tax_periods_since_activity_start` en 0, 1, 2 y 3, y `salaried_workers_count` en 0, 1 y 2.

### 13. Alcance exacto de cada artículo que se modela parcialmente

- **Art. 75.** Se modelan la sujeción de las letras 1.c) y 2.a) y 2.b) y las exclusiones de las
  letras 3.f) y 3.g). **Fuera:** las letras 3.a) a 3.e) y 3.h) a 3.k) —activos financieros, IIC y
  Cuenta de Ahorro e Inversión Financia Europa—, que son exclusiones de producto que el pagador
  acredita con la comunicación de la entidad, y el apartado 4.
- **Art. 95.** Se modelan el apartado 1, párrafo segundo (7 por ciento de inicio), el importe del
  párrafo primero, y los apartados 4, 5 y 6. **Fuera:** el párrafo cuarto del apartado 1 (W1-18),
  los apartados 2 y 3 (calificación de la renta: hecho) y las letras a) a c) del apartado 4,
  párrafo quinto (qué es actividad agrícola o ganadera: calificación).
- **Arts. 99 y 101.** Se modelan el art. 99.1 y 99.3 y el art. 101.1 y 101.2. **Fuera:** el art.
  99.2 (aprovechamientos forestales de los vecinos: misma base y mismo tipo que el art. 99.1 y un
  hecho comunal que no calcula nada nuevo) y el art. 101.3 LIRPF (W1-18).
- **Arts. 102 y 103.** Se modelan los dos apartados de cada artículo. **Fuera:** los arts. 104,
  105 y 106, que aplican el mismo esquema a otras rentas y quedan fuera del alcance fijado.
- **Art. 110.** Se modelan la letra b) del apartado 1, el apartado 2, la letra b) y la letra c) del
  apartado 3 y el apartado 4. **Fuera:** la letra a) y su párrafo segundo, la letra c) del
  apartado 1, la letra a) y la letra d) del apartado 3 (todas de W1-18 o de actividades agrarias,
  ganaderas, forestales y pesqueras) y el apartado 5 (redacción 2027).
- **Art. 111.** Se modela solo el apartado 1, párrafo segundo (declaración negativa: el importe a
  ingresar no puede ser negativo). **Fuera:** los plazos de los párrafos primero y segundo y los
  apartados 2 y 3 (habilitaciones al Ministro y forma de presentación).

## Consecuencias

1. **Los seis módulos de la oleada quedan congelados** en `docs/wave4_backlog/pagos_a_cuenta.json`,
   con la `catala-metadata` de cada ticket, la unión de las seis en `planner_freeze.catala_metadata`
   y su SHA-256 `bbdc4c8b4ed8f7952e0b2c1be33fa4db7951f28180206c19ea5baa7de31aa6e7`. La metadata de
   la unión y la de cada ticket se han pasado por `catala typecheck` (Catala 1.3.2) en un módulo
   `Pf_scratch` fuera del repositorio y tipan con código 0.
2. **Ningún ticket arrastra una duda con `needs_adr` ni de severidad alta**: las seis dudas del
   fragmento (`D-1` a `D-6`) se resuelven en los apartados §3, §2, §4 y §5, §9, §10 y §11 de este
   ADR, y cada una lo dice en `open_doubts[].resolution` y en el cierre JSON del ticket.
3. **No hace falta ninguna instantánea histórica nueva ni tocar `sources/MANIFEST.json`**: las dos
   que existen (`RIRPF_439_2007_PRE2027_A` y `LIRPF_35_2006_PRE2027_A`) bastan, y el art. 110 se
   cita de la primera.
4. **Deuda de contrato con la Oleada 1 (§1):** `FixedWithholdings.withholding_rate`,
   `EmploymentWithholdingRate.withholding_rate` y `InKindValuation.taxable_in_kind_income` existen
   como `output` en sus módulos pero no en el `produces` de `docs/WAVE1_BACKLOG.json`; los ocho
   `consumes` afectados —siete de W1-18 y uno de W1-02— quedan en `pending` hasta que el Integrador amplíe esos contratos.
5. **Deuda documental abierta:** las Tarifas del IAE (RD Legislativo 1175/1990) y las Órdenes que
   aprueban los Modelos 111, 115, 131, 180 y 190 no están en `sources/`. Mientras no se fijen, las
   magnitudes que dependen de ellas son hechos del llamador y ningún módulo de la oleada puede
   pasar a `validado_aeat` por sí solo (§9 y §11).
6. **Riesgo asumido:** la lectura del 2 por ciento sin dato-base como regla que sustituye a la
   general (§3.2) y la de las dos bases alternativas del art. 99.3 (§10) son lecturas, no texto
   literal. Si la AEAT publica un criterio distinto en el Manual práctico de Renta o en una
   consulta vinculante, se enmienda este ADR y se recongelan los tickets `W4-PF-01` y `W4-PF-05`.
