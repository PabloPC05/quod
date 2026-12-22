# ADR-014: Dudas del Planner de la Oleada 4C (IVA, núcleo — LIVA 37/1992 y RIVA 1624/1992)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4C, núcleo del Impuesto sobre el Valor Añadido; `W4-IVA-01` a
  `W4-IVA-14`)
- **Ámbito:** LIVA 37/1992 arts. 78, 79, 80, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 102, 103, 104, 105,
  106, 107, 108, 109, 110 y 115; RIVA 1624/1992 art. 71
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`, commit
    `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes, `last_updated`
    `2027-01-01` y `source_effective_date` `2027-01-01`. Todas las citas de este ADR están comprobadas contra
    ese fichero, `sources/liva_37_1992/2026/BOE-A-1992-28740.md`.
  - RIVA fijada como `RIVA_1624_1992`: `BOE-A-1992-28925`, commit
    `4e90a689cede4a4fd9acced448678cc731698503`, SHA-256
    `169fb7ce1ed9a621dd5633f6496075ea297e7830618b97db16355ea5b55b443f`, 614.099 bytes, `source_updated_at`
    `2026-11-25T13:10:13Z` (el fichero no declara `last_updated`), `source_effective_date` nula en el
    `MANIFEST`.
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), cómputo de plazos (§2), `money` frente a
    `decimal` y redondeo (§3), conservación del signo y precondiciones del llamador (§4).
  - `docs/ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md`: encargo de la oleada y reparto de
    Planners (§4); `docs/ADR/011-dudas-planner-sociedades.md`: forma del fragmento y del ADR que este
    documento replica.
  - `docs/CATALA_1X_SPEC.md` y `src/core/fiscal_types.catala_en.md`: semántica de `money`, `decimal`,
    `optional` y de las fechas en Catala 1.3.2.

## Contexto y ambigüedad detectada

La Oleada 4C abre el IVA, que Quod no había tocado nunca: la Oleada 1 modeló el IRPF estatal y la Oleada 2
la capa autonómica, y en las dos el sujeto pasivo era una persona física con una base liquidable progresiva.
El IVA es un impuesto de magnitudes instantáneas —una contraprestación, un tipo, una cuota, una prorrata— y
su texto fijado arrastra tres problemas que ningún módulo puede resolver por su cuenta:

1. **La redacción aplicable a 2026 no es la del cuerpo del fichero en dos preceptos.** El texto consolidado
   está actualizado a 1 de enero de 2027 y el art. 91 de la LIVA y el art. 71 del RIVA traen redacciones con
   efectos dentro y después de 2026. Es el primer texto de `sources/` con esa característica que llega a un
   Planner.
2. **El texto fijado manda redondear hacia arriba una magnitud porcentual**, contra la regla general de
   redondeo al céntimo del ADR 003, y no dice si el redondeo alcanza a la fracción o al porcentaje.
3. **El precepto central de la prorrata (art. 104) tiene tres apartados que se contradicen en la práctica**:
   dos agregados anuales, una sustitución de la contraprestación por la base imponible y seis clases de
   operaciones que no se computan en ninguno de los dos términos.

A ellas se suman siete ambigüedades menores: el umbral en pesetas del art. 108.dos.5.º, la discordancia entre
los cuatro años del art. 107 y el divisor cinco del art. 109, la duplicidad de la resta de la liquidación
entre el art. 99.uno y el RIVA art. 71, el interés de demora que remite a una ley no fijada, el ajuste del
art. 79.doce en las bases especiales, los dos apartados del art. 104 que dependen de datos de coste y el
catálogo de exenciones del art. 20, que el encargo prohíbe enumerar.

Las diez dudas del fragmento (`D-1` a `D-10`) se cierran aquí; ninguna queda con `needs_adr` y ninguna con
severidad alta en los cierres de los catorce tickets.

## Decisiones

### 1. La redacción aplicable a 2026: el texto fijado está actualizado a 2027 y solo dos preceptos del alcance se ven afectados

El fichero de la LIVA declara `last_updated: "2027-01-01"` y el `MANIFEST` lo confirma con
`source_effective_date: "2027-01-01"`: la instantánea es el texto consolidado **en vigor el 1 de enero de
2027**, no el de 2026. El Planner ha buscado todas las menciones a 2026 y 2027 de los artículos del alcance
y solo ha encontrado dos focos:

- **Art. 91.** Tres notas del cuerpo avisan de que la redacción que traen produce efectos el 1 de diciembre de
  2026: la del número 2.º del apartado uno (`:3777` «Téngase en cuenta que esta actualización del apartado 2º
  produce efectos el 1 de diciembre de 2026, según establece el art. 7.2 del Real Decreto-ley 26/2026, de 29
  de septiembre»), la del número 10.º del apartado uno (`:3817`) y la del número 6.º del apartado dos
  (`:3907`). Cada una va seguida del bloque «Redacción anterior:» con la redacción vigente hasta el 30 de
  noviembre de 2026. Las tres modificaciones afectan a **listas de bienes y servicios**: el 2.º son los
  servicios de hostelería, acampamento, balneario y restaurante (`:3773`), el 10.º y el 6.º los apartados de
  bienes del mismo artículo. La nota de cierre del artículo (`:3933`) las atribuye al «art. 7.2 a 4 del Real
  Decreto-ley 26/2026». El bloque de referencias del fichero declara esa modificación **dejada sin efecto** por
  Resolución de 2 de octubre de 2026 y registra después otra modificación de los mismos arts. 20 y 91 por el
  **Real Decreto-ley 29/2026, de 6 de octubre**, también con efectos desde el 1 de diciembre de 2026: el cuerpo
  consolidado atribuye la redacción a la norma anulada y no cita la que la sustituye, que es una
  inconsistencia del propio texto fijado y no una elección del Planner.
- **RIVA art. 71.** Su nota de cierre (`sources/liva_37_1992/2026/BOE-A-1992-28925.md:3468`) dice: «Se
  modifica, con efectos desde el 1 de enero de 2027, por el art. 3.6 del Real Decreto-ley 43/2026, de 24 de
  noviembre». El mismo real decreto-ley **añade el capítulo XII al título IX de la LIVA** con efectos 1 de
  enero de 2027 (régimen especial de declaración anual para pequeños empresarios y profesionales), y las demás
  modificaciones del RIVA con esa fecha son su desarrollo (art. 30.3.f, `:1454`; art. 33, `:1710`; la
  disposición transitoria séptima, `:4042`). El cuerpo del art. 71 fijado menciona ese régimen en el apartado
  3 (`:3384`) y en el 10 (`:3466`).

**Decisión.** El fragmento se congela sobre el cuerpo fijado y se limita a las magnitudes que ninguno de los
dos cambios toca:

| Precepto | Qué se modela | Por qué la redacción de 2026 y la de 2027 coinciden |
| :--- | :--- | :--- |
| Art. 90.uno y 91 | Tipos del 21, 10, 4 y 0 por ciento | Ninguna de las tres modificaciones del art. 91 cambia un porcentaje: son listas de bienes y servicios de los apartados uno y dos |
| Art. 91.dos | Tipo del 4 por ciento | El número 6.º modificado es un bien de la lista, no el tipo del apartado |
| RIVA 71.3 | Trimestre natural, mes natural y umbral de 6.010.121,04 euros | El régimen anual no altera el periodo de liquidación del régimen general ni el umbral |
| RIVA 71.4 | 20 días naturales del mes siguiente y 30 días naturales de enero | El régimen anual tiene su propio calendario; el del régimen general no cambia |
| RIVA 71.7 | Obligación de declaración-resumen anual | Se publica como obligación, sin contenido, y su exoneración por Orden entra del llamador |

**No se crea instantánea histórica.** El patrón `pre2027/` de `sources/README.md` sirve para los preceptos
cuyo **cuerpo** se reforma con efectos posteriores y cuya redacción de 2026 tiene que citarse literalmente
—LIRPF arts. 24 y 85, Cataluña art. 684-2—. Aquí las diferencias son de listas de bienes y de menciones a un
régimen especial que la oleada no modela: como el fragmento no transcribe esas listas (van calificadas por el
llamador, §3), no hay ningún texto legal que citar en su redacción de 2026. **Riesgo asumido y documentado:**
si el Planner de regímenes especiales (ADR 015) modela el régimen anual, tendrá que fijar la redacción de
2027 con su propia instantánea, porque el texto consolidado ya la aplica.

El resto del alcance está limpio: la búsqueda de «2026» y «2027» en los arts. 78, 79, 80, 92 a 100 y 102 a 110
no devuelve ninguna nota de vigencia, y la única mención de una disposición transitoria es la del art. 115
(`:4651`, «Téngase en cuenta, para su aplicación, la disposición transitoria 2.3»), que regula la transición
del IVA de 1986 y no alcanza a 2026.

### 2. «Se redondeará en la unidad superior»: se redondea el porcentaje, no la fracción

El art. 104.dos, párrafo final, dice: «La prorrata de deducción resultante de la aplicación de los criterios
anteriores se redondeará en la unidad superior» (`:4381`). El precepto empieza «El porcentaje de deducción a
que se refiere el apartado anterior se determinará **multiplicando por 100** el resultante de una fracción»
(`:4369`), de modo que hay dos magnitudes: la fracción y el porcentaje.

**Decisión.** Se redondea hacia arriba **el porcentaje entero**, que es lo que el precepto llama «la prorrata
de deducción» y la magnitud que después se aplica a las cuotas. Consecuencias concretas:

1. **El porcentaje es un `integer`, no un `decimal`.** Es la única excepción a la convención del ADR 003
   §3.e.2 («un tipo es una fracción en `[0, 1]`»), y se debe a que el texto fija la magnitud en unidades: un
   63,01 por ciento se publica como 64 y se aplica como 64. Los campos se llaman `deduction_percentage` y su
   tipo es `integer` (`optional of integer` cuando el denominador puede ser cero, §6). El módulo que lo aplica
   lo convierte a `decimal` una sola vez (`decimal of porcentaje / 100`) y multiplica.
2. **Redondear la fracción en lugar del porcentaje no es una lectura posible del texto**: «en la unidad
   superior» sobre una fracción en [0, 1] daría siempre 1, y el precepto no puede mandar que la prorrata sea
   siempre el 100 por cien.
3. **No hay truncamiento en ningún punto del cálculo de la prorrata.** El ADR 003 §3.e.1 reserva el
   truncamiento para el art. 80.2 LIRPF, con evidencia oficial propia; aquí la evidencia es el texto, y manda
   redondear hacia arriba.
4. **Cómo se implementa sin primitiva de techo:** `integer of` trunca hacia cero, así que el techo se obtiene
   truncando y sumando uno cuando la fracción no es exacta (`Decimal.round_to_decimal` no sirve). El Coder
   debe fijarlo con un test de frontera en el entero exacto —una prorrata del 63,00 por ciento se queda en 63—
   y en el céntimo siguiente —63,0001 se convierte en 64—.

### 3. Los tipos del art. 91 y la calificación de la sujeción y la exención entran del llamador

El art. 90.uno fija el tipo general —«El Impuesto se exigirá al tipo del 21 por ciento, salvo lo dispuesto en
el artículo siguiente» (`:3705`)— y el art. 91 contiene tres apartados con tipo propio: el 10 por ciento
(`:3725`), el 4 por ciento (`:3855`) y el 0 por ciento para los donativos (`:3931`). Los tres enumeran bienes,
servicios y ejecuciones de obra con criterios que no son calculables: «susceptibles de ser habitual e
idóneamente utilizados para la nutrición humana o animal, de acuerdo con lo establecido en el Código
Alimentario» (`:3729`), «los libros, periódicos y revistas» que no contengan «fundamentalmente publicidad»
—«cuando más del 90 por ciento de los ingresos que proporcionen a su editor se obtengan por este concepto»
(`:3887`)—, «personas con un grado de discapacidad igual o superior al 33 por ciento» (`:3899`), o la
definición de «valor normal de mercado» del art. 79.cinco.

**Decisión.** El tipo entra como la enumeración `IvaTaxRateClass` de cuatro valores (`GeneralRate`,
`ReducedRate`, `SuperReducedRate`, `ZeroRate`) y el módulo `Iva_tax_rate` solo aplica el porcentaje:

1. **No se enumeran las listas del art. 91.** Serían más de cien constructores con criterios cualitativos y
   remisiones a la Nomenclatura Combinada, al Código Alimentario y al anexo de la Ley, ninguna de las cuales
   está fijada en `sources/`. El llamador califica y el módulo aplica.
2. **El umbral del 90 por ciento del art. 91.uno.2.2.º no se modela**: es un criterio de calificación de la
   clase del bien, y el campo que lo recibe es la clase, no el porcentaje de publicidad.
3. **La sujeción y la exención tampoco se enumeran.** El encargo lo prohíbe expresamente y el art. 20 tiene 28
   números; entra la enumeración `IvaOperationQualification` de tres valores (`SubjectAndNotExempt`, `Exempt`,
   `NotSubject`) y el módulo publica las tres consecuencias: `is_subject_to_tax`, `is_exempt_from_tax` e
   `is_taxable_operation`. El catálogo del art. 20 queda como deuda documental (§11).
4. **El 33 por ciento del art. 91.dos no es un umbral del módulo.** Es el corte con el que se califica a la
   persona con discapacidad, y entra ya calificado; no se modela como comparación de grado.
5. **El art. 90.dos obliga a recibir la fecha de devengo** («El tipo impositivo aplicable a cada operación
   será el vigente en el momento del devengo», `:3709`), aunque en 2026 no haya cambio de tipos: el campo
   `accrual_date` existe para que un período que cruce el 1 de diciembre tenga la fecha a mano y para que el
   test de frontera de fecha sea posible.

### 4. El umbral en pesetas del art. 108.dos.5.º entra como hecho del llamador

El art. 108.dos excluye de la consideración de bienes de inversión cinco clases de bienes, y la quinta dice,
literalmente: «Cualquier otro bien cuyo valor de adquisición sea inferior a quinientas mil pesetas»
(`:4505`). La peseta no es de curso legal desde el 1 de enero de 2002 y el texto consolidado no se ha
actualizado; la equivalencia (1 euro = 166,386 pesetas) está en la **Ley 46/1998, de 4 de agosto**, que no
está fijada en `sources/`, y el propio precepto no la menciona.

**Decisión.** El módulo `Iva_investment_good_concept` no convierte pesetas: recibe
`other_good_value_below_the_applicable_threshold` como **hecho del llamador** y documenta el contrato al lado
del campo. No se usa la cifra de 3.005,06 euros que la práctica administrativa maneja, porque **no está en la
fuente fijada** y `AGENTS.md` §1.1 prohíbe inventar cifras. Las otras cuatro exclusiones del apartado dos
accesorios y piezas de recambio, ejecuciones de obra de reparación, envases y embalajes y ropas de trabajo— sí
son clases y se modelan como enumeración `IvaNonInvestmentGoodClass`.

### 5. El período de regularización de bienes de inversión: cuatro años y divisor cinco

El art. 107.uno manda regularizar «durante los cuatro años naturales siguientes a aquel en que los sujetos
pasivos realicen las citadas operaciones» (`:4467`) y el art. 107.tres, para terrenos y edificaciones,
«durante los nueve años naturales siguientes» (`:4475`). El art. 109, al fijar la cuantía, dice que «La
diferencia positiva o negativa se dividirá por cinco o, tratándose de terrenos o edificaciones, por diez»
(`:4515`). Cuatro más el año de la repercusión son cinco; nueve más uno son diez.

**Decisión.** Los años del art. 107 se cuentan **incluyendo el año de la repercusión como primero**, de modo
que el número de años regularizables coincide con el divisor del art. 109:

| Bien | Años del art. 107 | Años que se regularizan | Divisor del art. 109 |
| :--- | :--- | :--- | :--- |
| Resto de bienes de inversión | «los cuatro años naturales siguientes» | 5 (el de la repercusión y los 4 siguientes) | 5 |
| Terrenos y edificaciones | «los nueve años naturales siguientes» | 10 (el de la repercusión y los 9 siguientes) | 10 |

El scope publica los tres enteros (`regularisation_years`, `regularisation_first_year`,
`regularisation_last_year`) para que el Oracle pruebe el primer y el último año del período y el año de la
utilización efectiva posterior. **No es una lectura gratuita:** si el divisor fuera 4 o 9, el cociente no
repartiría la diferencia entre los años que el precepto manda regularizar, y la suma de las cuotas de todos
los años no recompondría la deducción. Es la misma lógica con la que el ADR 003 §1.2 resuelve los límites de
las tablas: la aritmética interna del precepto decide.

La condición de procedencia es **estricta**: «sólo se practicarán cuando ... exista una diferencia superior a
diez puntos» (`:4471`), de modo que una diferencia de exactamente diez puntos no obliga a regularizar. El
`integer` de los dos porcentajes hace la comparación exacta, sin `decimal` y sin producto sobre `money`.

### 6. La fracción de la prorrata general: dos agregados, dos ajustes y un importe no computable

El art. 104.dos define el porcentaje como «una fracción en la que figuren: 1.º En el numerador, el importe
total ... de las entregas de bienes y prestaciones de servicios que originen el derecho a la deducción ... 2.º
En el denominador, el importe total ... incluidas aquellas que no originen el derecho a deducir» (`:4369`).
Encima de esa definición hay dos mandatos más:

- el art. 104.cuatro: «en aquellas operaciones en las que la contraprestación fuese inferior a la base
  imponible del Impuesto sobre el Valor Añadido deberá computarse el importe de esta última en lugar de
  aquélla» (`:4403`);
- el art. 104.tres: seis clases de operaciones que «no se computarán en ninguno de los términos de la
  relación» (`:4383`), desde los establecimientos permanentes fuera del territorio hasta los autoconsumos del
  art. 9.1.º d).

**Decisión.** El scope `Iva_general_prorrata_percentage` recibe **cinco agregados ya clasificados por el
llamador** y compone la fracción; no reclasifica operaciones:

1. `operations_granting_deduction_amount` y `operations_not_granting_deduction_amount`: los dos términos del
   art. 104.dos.
2. `consideration_to_taxable_base_adjustment_granting` y `..._not_granting`: el ajuste del art. 104.cuatro,
   **separado por término** porque el precepto no dice a cuál de los dos va el importe sustituido y asignarlo
   a uno solo desplazaría la fracción. La suma de los dos es el ajuste neto.
3. `operations_not_computable_amount`: el agregado del art. 104.tres, que se resta del denominador y no del
   numerador, porque son operaciones que tampoco originan derecho.

El porcentaje se publica como `optional of integer` con `Absent` cuando el denominador es cero, siguiendo el
ADR 003 §3.e.4: un tipo del cero por cien es una afirmación sobre el gravamen que la ley no hace cuando no hay
operaciones. El campo `deduction_percentage_defined` permite que el llamador distinga «no hay prorrata» de
«prorrata del cero por ciento» sin abrir el opcional.

### 7. La resta de la liquidación se implementa una sola vez, en el ticket del RIVA art. 71

El art. 99.uno dice que los sujetos pasivos «podrán deducir globalmente el montante total de las cuotas
deducibles soportadas en dicho período del importe total de las cuotas del Impuesto sobre el Valor Añadido
devengadas durante el mismo período de liquidación» (`:4261`), y el RIVA art. 71.1 ordena «realizar por sí
mismos la determinación de la deuda tributaria mediante declaraciones-liquidaciones» con el periodo del
apartado 3 y el plazo del apartado 4 (`sources/…/BOE-A-1992-28925.md:3372`). La resta y el modelo 303 son la
misma magnitud: si el ticket del art. 99 la calculara y el del RIVA art. 71 la volviera a calcular, el fragmento
tendría dos implementaciones del resultado que el Oracle del Modelo 303 tiene que validar.

**Decisión.** El reparto es:

| Ticket | Precepto | Qué implementa |
| :--- | :--- | :--- |
| `W4-IVA-08` | LIVA 99 y 100 | El plazo de cuatro años desde el nacimiento del derecho, la caducidad, el momento en que las cuotas se entienden soportadas, la rectificación por cambio de destino y la **compensación del exceso** del art. 99.cinco. **No** la resta del 99.uno. |
| `W4-IVA-14` | RIVA 71 con la LIVA 99.uno como artículo adicional | El periodo de liquidación (trimestral o mensual), el plazo de presentación, las obligaciones formales y la **resta** de la cuota devengada menos la deducible con su destino: a ingresar, a compensar o a devolver. |

El art. 99 figura así en `articles` del ticket 08 y como `additional_articles` del 14, y la duplicidad se
rompe por la vía de las entradas: el 08 recibe `excess_amount` de W4-IVA-14 y el 14 recibe las dos cuotas de
W4-IVA-04 y W4-IVA-10. Las cuatro magnitudes del Modelo 303 —cuota devengada, cuota deducible, resultado y
saldo— se publican por separado, de modo que el Modelo 390 puede leer las mismas cuatro sin recalcular nada.

### 8. El interés de demora del art. 115.tres: se publica la fecha, no el importe

El art. 115.tres, párrafo quinto, dice: «Transcurrido el plazo establecido en el primer párrafo de este
apartado sin que se haya ordenado el pago de la devolución por causa imputable a la Administración tributaria,
se aplicará a la cantidad pendiente de devolución el interés de demora a que se refiere el artículo 26.6 de la
Ley General Tributaria, desde el día siguiente al de la finalización de dicho plazo y hasta la fecha del
ordenamiento de su pago» (`:4639`). La Ley 58/2003 no está fijada en `sources/` y el tipo del interés se fija
cada año en la Ley de Presupuestos Generales del Estado.

**Decisión.** `Iva_refund_administration_deadline` publica la **fecha de inicio del devengo**
(`late_payment_interest_accrual_start_date`, el día siguiente a la finalización del plazo de seis meses) y el
booleano `automatic_refund_applies`; **no calcula ningún importe de interés**. El tipo y los días entran del
llamador, igual que en el ADR 011 §9 para las remisiones no fijadas. Se modela, en cambio, todo lo que el
precepto sí fija: el plazo de seis meses desde el término del plazo de presentación o desde la presentación
extemporánea, y la devolución de oficio del importe total cuando no se practica la liquidación provisional.

### 9. El ajuste del art. 79.doce se aplica antes de las reglas especiales, no dentro de cada una

El art. 79.doce dice: «En la base imponible de las operaciones a que se refieren los apartados anteriores, en
cuanto proceda, deberán incluirse o excluirse los gastos o componentes comprendidos, respectivamente, en los
apartados dos y tres del artículo anterior» (`:3227`). Las siete reglas especiales del art. 79 son
heterogéneas —una contraprestación no dineraria, un reparto por valor de mercado, tres reglas de autoconsumo,
una regla de vinculación, cuatro de comisión, el oro y la divisa— y el precepto no dice en qué momento de cada
una entra el ajuste.

**Decisión.** Cada scope especial recibe la **contraprestación ya ajustada** en los términos de los apartados
dos y tres del art. 78, y el ajuste se hace una sola vez, en el llamador, con el scope del ticket W4-IVA-01
(`IvaTaxableBase`). Repetir las siete partidas del art. 78 en los ocho scopes del art. 79 multiplicaría por
ocho el contrato de entrada y abriría ocho sitios donde equivocarse con el mismo cálculo.

### 10. Los apartados del art. 104 que dependen de datos de coste no se modelan

El art. 104.cinco prorratea el importe de las ejecuciones de obra y prestaciones de servicios realizadas fuera
del territorio «multiplicando la total contraprestación por el coeficiente obtenido de dividir la parte de
coste soportada en territorio de aplicación del impuesto por el coste total de la operación», con la exclusión
de «los gastos de personal dependiente de la empresa» (`:4407`); el art. 104.seis fija la imputación temporal
por devengo, con una regla especial para las exportaciones —«se entenderán realizadas, a estos efectos, en el
momento en que sea admitida por la Aduana la correspondiente solicitud de salida» (`:4411`).

**Decisión.** Ninguno de los dos se modela en esta oleada:

- **El 104.cinco** exige un reparto de costes que la Ley no define (qué es «la parte de coste soportada en
  territorio de aplicación») y que depende de la contabilidad analítica del sujeto pasivo: el importe entra ya
  determinado en `operations_granting_deduction_amount`. No es una remisión a una norma no fijada, es un dato
  que la Ley deja al contribuyente.
- **El 104.seis** remite a la Aduana y al documento único administrativo, que no están fijados en `sources/`;
  la fecha de imputación entra del llamador en los agregados del mismo scope.

Ambos apartados se citan en las `notes` del ticket W4-IVA-09 para que el Coder no los invente y el Auditor no
los eche en falta.

### 11. Las remisiones que no se pueden formalizar entran como entradas del llamador

Ninguna remisión del alcance se resuelve dentro del módulo. El reparto, con el motivo:

| Remisión del texto | Estado en `sources/` | Cómo entra |
| :--- | :--- | :--- |
| Art. 20 entero (exenciones) y arts. 4, 5, 7 y 21 a 25 | **No modelados** en esta oleada | `IvaOperationQualification` de tres clases; el catálogo de exenciones es deuda documental |
| Art. 79.cinco, párrafos finales («valor normal de mercado»), y el art. 16 del texto refundido que cita | **No disponible** (RDLeg 4/2004, derogado) | Entrada del llamador: `normal_market_value` |
| Ley 22/2003, Concursal (arts. 21.1.5.º, 86.3 y 176.1) | **No disponible** | Entradas: el fin del plazo del art. 21.1.5.º y la causa de conclusión del concurso |
| Ley 58/2003, General Tributaria (arts. 26.6 y 124 a 127) | **No disponible** | Entrada: el tipo del interés de demora; el procedimiento se cita y no se modela |
| Ley 49/2002, de mecenazgo (art. 2) | **Disponible** (`LEY_49_2002_MECENAZGO`) | Se cita; la condición de entidad sin fines lucrativos es un hecho del llamador |
| Ley 46/1998, de introducción del euro (tipo de conversión) | **No disponible** | Entrada: `other_good_value_below_the_applicable_threshold` (§4) |
| Reglamento de facturación (RD 1619/2012) y requisitos de la Directiva 2006/112/CE | **No disponibles** | Entrada: `document_meets_legal_and_regulatory_requirements` (art. 97.uno y 97.dos) |
| Órdenes ministeriales de los Modelos 303 y 390 (RIVA art. 71.4, 71.7 y 71.8) | **No disponibles** | Entrada: la exoneración del resumen anual por información suficiente; el contenido de los modelos no se calcula |
| Ley 39/2006 de dependencia y anexo de la Ley (art. 91) | **No disponible** el anexo | Entrada: la clase de tipo, que ya califica el bien |
| Aduana (art. 104.seis) | **No disponible** | Entrada: el importe y la fecha ya imputados (§10) |

Ningún módulo inventa una cifra que no esté en `sources/`: cuando el dato falta, es una entrada y el contrato
se escribe al lado del `scope` (ADR 003 §4.2 y §4.4).

## Consecuencias

1. **Los catorce módulos de la oleada quedan congelados** en `docs/wave4_backlog/iva_nucleo.json`, con la
   `catala-metadata` de cada ticket, la unión de los catorce en `planner_freeze.catala_metadata` y su SHA-256
   `9e6fe92d0babd8939acd0e6ff4960791f42552710b77779bcfbd7cbc78b72624`. La metadata de la unión y la de cada
   ticket se han pasado por `catala typecheck -I src/core` (Catala 1.3.2) y tipan: 54 scopes, 8 enumeraciones
   y ninguna declaración duplicada de `src/core/fiscal_types.catala_en.md` ni de
   `src/core/fiscal_math.catala_en.md`.
2. **Ningún ticket arrastra una duda con `needs_adr` ni de severidad alta**: las diez dudas del fragmento
   (`D-1` a `D-10`) se resuelven en los apartados §1, §2, §3, §4, §5, §6, §7, §8, §9 y §10 de este ADR, y cada
   una lo dice en `open_doubts[].resolution` y en el cierre JSON del ticket.
3. **No hace falta ninguna instantánea histórica nueva.** `sources/MANIFEST.json` no se toca: `LIVA_37_1992` y
   `RIVA_1624_1992` ya estaban fijadas, y su redacción consolidada sirve para 2026 porque los cambios
   posteriores no alcanzan a las magnitudes que el fragmento calcula (§1).
4. **Una sola magnitud se sale de la convención del ADR 003:** el porcentaje de prorrata es un `integer` y no
   una fracción, porque el art. 104.dos manda redondearlo en la unidad superior (§2). El ADR 003 §3.e.2 queda
   enmendado en ese punto para el IVA, y el cambio se propone también al glosario
   (`docs/glossary_proposals/W4-IVA.md`).
5. **Colisión de nombres detectada y no resuelta aquí:** `taxable_base` es hoy la base liquidable del art. 80.2
   LIRPF (ADR 003 §3.e.5, `Beckham_regime` y `Differential_deductions`) y pasa a ser también la base imponible
   del art. 78 LIVA y la del art. 10 LIS. Los tres usos están en módulos distintos y no se encadenan, pero el
   glosario §5 tendrá que decirlo cuando el Integrador lo incorpore. Se documenta en la propuesta de glosario.
6. **Deuda documental abierta:** el catálogo del art. 20, la Ley Concursal, la LGT, la Ley 46/1998, el
   Reglamento de facturación y las Órdenes de los modelos no están en `sources/`. Mientras no se fijen, las
   magnitudes que dependen de ellas son entradas del llamador y ningún módulo de la oleada puede pasar a
   `validado_aeat` por sí solo (§11).
7. **Riesgo asumido:** la lectura del redondeo de la prorrata (§2) y la del período de regularización (§5) son
   interpretaciones, no texto literal. Si la AEAT publica un criterio distinto en el Manual práctico de IVA, se
   enmienda este ADR y se recongelan los tickets afectados (`W4-IVA-09`, `W4-IVA-10` y `W4-IVA-11`).
