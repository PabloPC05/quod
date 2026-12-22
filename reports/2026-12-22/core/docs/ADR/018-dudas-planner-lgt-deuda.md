# ADR-018: Dudas del Planner de la Oleada 6A (Ley 58/2003, General Tributaria: deuda tributaria)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 6A; `W6-LGT-01` a `W6-LGT-07`)
- **Ámbito:** LGT 58/2003 arts. 25.1, 26, 27, 28, 62.1, 62.2, 66, 66 bis, 67 y 68; RGR 939/2005
  arts. 11.2 y 72; RGAT 1065/2007 citado y no modelado.
- **Fuentes:**
  - LGT fijada en `sources/MANIFEST.json` como `LGT_58_2003`: `BOE-A-2003-23186`, commit
    `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`, SHA-256
    `c88cd022a6c1670e65682172918f0916fa5a6c3d2292a722367ed4e21cdeebb3`, 867.565 bytes,
    `source_updated_at` 2026-11-26, `source_effective_date` 2027-01-01. Todas las citas de este ADR
    están comprobadas contra `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` y las huellas se han
    verificado con `sha256sum`.
  - RGR fijado como `RGR_939_2005`: `BOE-A-2005-14803`, commit
    `29f6c742991b269ffbfb6d301a3172d0ed9f8a10`, SHA-256
    `f3ac80ee270baf8c68f620e9340517457f55fae273bf19520d404f367b869ddc`; RGAT fijado como
    `RGAT_1065_2007`: `BOE-A-2007-15984`, commit `dc9ae1518ed64a024302134d4b19a1e3c0192156`,
    SHA-256 `71236b2cbbcf92bcf5849d8d5606d0780ad485182f94431e9e0ec5cbea6bee94`.
  - `docs/ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md`: encargo de la oleada (§2,
    prioridad 3, y §4, método).
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), cómputo de plazos y
    `boundary_dates` (§2), `money` frente a `decimal` y redondeo único (§3), conservación del signo
    y precondiciones del llamador (§4).
  - `docs/CATALA_1X_SPEC.md` (Catala 1.3.2) y la biblioteca estándar del compilador, consultada
    directamente para comprobar qué aritmética de fechas y duraciones existe.
  - `docs/ADR/011-dudas-planner-sociedades.md` y `docs/ADR/012-dudas-planner-isd-donaciones.md`
    como modelo de forma y de precedente en las decisiones de prorrateo (§7) y de entrada del
    llamador (§9).

## Contexto y ambigüedad detectada

La Oleada 6A congela la spec de siete módulos (`docs/wave6_backlog/lgt_deuda.json`) que son el
coste de equivocarse o de regularizar: el interés de demora (art. 26), el recargo por declaración
extemporánea (art. 27), los recargos del período ejecutivo (art. 28), los plazos de ingreso en
período voluntario (art. 62.1 y 62.2) y la prescripción (arts. 66, 66 bis, 67 y 68). Ninguno de
los siete es una escala de importes: son fórmulas sobre fechas, tipos y días, y ahí está el
problema. Al leer el texto fijado aparecen ocho clases de ambigüedad que ningún módulo puede
resolver por su cuenta:

1. **El tipo del interés de demora no está en la Ley.** El art. 26.6 remite al interés legal del
   dinero y a la Ley de Presupuestos Generales del Estado, y las dos únicas cifras que el texto
   fijado contiene son históricas.
2. **Nadie fija el divisor del año.** El interés se exige «durante el tiempo al que se extienda el
   retraso» y se aplica «a lo largo del período», sin decir si el año vale 365 o 366 días.
3. **La ley cuenta en días y en meses, y el lenguaje de especificación no sabe contar.** Catala
   1.3.2 no tiene ninguna primitiva que reste dos fechas y devuelva días o meses completos.
4. **El art. 26.4 se contradice consigo mismo para la misma causa:** el retraso imputable a la
   Administración no devenga intereses, salvo cuando el plazo incumplido es el de resolver un
   aplazamiento o un fraccionamiento.
5. **El recargo de apremio reducido depende del plazo del art. 62.5**, que pertenece al
   procedimiento de apremio y queda fuera de la oleada.
6. **Los plazos de ingreso se trasladan al día hábil siguiente y el calendario no está en
   `sources/`.**
7. **Los dos plazos de prescripción se cruzan:** cuatro años para liquidar y diez para comprobar
   bases y deducciones, con un apartado que limita la comprobación a los procedimientos no
   prescritos.
8. **La interrupción no dice cuándo empieza el cómputo nuevo**, y sus apartados 7 a 9 la aplazan o
   la extienden con hechos de otros procedimientos.

Las ocho se cierran aquí: el fragmento no deja ninguna duda con `needs_adr` ni de severidad alta,
y los siete cierres de ticket las referencian por su apartado.

## El reparto en tickets

| Ticket | Módulo | Artículos | Scopes |
| :--- | :--- | :--- | :--- |
| `W6-LGT-01` | `Lgt_late_payment_interest` | art. 26 (y 25.1) | 5 |
| `W6-LGT-02` | `Lgt_late_filing_surcharge` | art. 27 (y 62.2) | 5 |
| `W6-LGT-03` | `Lgt_enforcement_surcharges` | art. 28 (y RGR 72) | 2 |
| `W6-LGT-04` | `Lgt_voluntary_period_deadlines` | arts. 62.1 y 62.2 (y RGR 11.2) | 2 |
| `W6-LGT-05` | `Lgt_prescription_periods` | arts. 66 y 66 bis | 2 |
| `W6-LGT-06` | `Lgt_prescription_computation` | art. 67 | 1 |
| `W6-LGT-07` | `Lgt_prescription_interruption` | art. 68 (y 66) | 1 |

`W6-LGT-01` a `W6-LGT-06` son la tanda `W6-A`, con archivos disjuntos y sin `> Using` entre ellos.
`W6-LGT-07` es la tanda `W6-B` y depende de `W6-LGT-05`, del que importa la enumeración de los
derechos del art. 66 con `> Using Lgt_prescription_periods`: el mismo patrón que el ADR 012 aprobó
para `W5-ISD-GA-05` y `W5-ISD-GA-06`.

## Decisiones

### 1. Alcance exacto de cada artículo

El Planner congela qué parte de cada precepto se modela, para que el Coder no elija y el Oracle no
pruebe supuestos que la spec no cubre.

- **Art. 26 (interés de demora).** Se modelan los seis apartados: la prestación accesoria y sus
  supuestos (`:502-518`), la base (`:520`), las exclusiones por dilaciones (`:522-524`), la nueva
  liquidación (`:526`) y el tipo (`:528-530`). **Fuera:** la intimación previa, que el párrafo
  segundo del apartado 1 declara innecesaria (es una regla de procedimiento sin magnitud), los
  intereses de las deudas no tributarias y los tipos históricos de las notas (`:532-534`).
- **Art. 27 (recargo por declaración extemporánea).** Se modelan el requerimiento previo
  (`:542-544`), la escala y la rama del 15 por ciento (`:546-550`), el párrafo cuarto de los
  intereses de las liquidaciones extemporáneas (`:552`), la supresión por regularización
  (`:554-564`), la compatibilidad con el período ejecutivo (`:568`) y la reducción del 25 por
  ciento (`:572-574`). **Fuera:** el art. 27.4 (identificación del período impositivo: requisito
  formal sin magnitud).
- **Art. 28 (recargos del período ejecutivo).** Se modelan los tres tipos, su incompatibilidad, la
  base y la asistencia mutua (`:584-598`). **Fuera:** el procedimiento de apremio y el plazo del
  art. 62.5, que entra como hecho (§10).
- **Art. 62 (plazos para el pago).** Se modelan el 62.1 como remisión con traslado al día hábil
  siguiente y los dos tramos del 62.2 (`:1214-1220`). **Fuera:** el 62.3 y el 62.4, calculables con
  fechas pero no pedidos por el encargo, y los apartados 5 a 9 (§11).
- **Arts. 66 y 66 bis (prescripción).** Se modela el plazo de cuatro años de los cuatro derechos
  (`:1316-1324`) y el de diez años del 66 bis.2 con su día inicial (`:1330-1334`). **Fuera:** el
  66 bis.3, los arts. 69 y 70 y lo que sigue.
- **Art. 67 (cómputo).** Se modelan las reglas del día inicial de los apartados 1 y 2
  (`:1344-1362`). **Fuera:** el párrafo de los tributos incompatibles (`:1354`), cuya fecha es la
  resolución del órgano que dirime el tributo (§13).
- **Art. 68 (interrupción).** Se modelan las cuatro listas de actos, el reinicio del cómputo y sus
  aplazamientos y extensiones (`:1370-1418`). **Fuera:** la composición de la fecha final de
  prescripción (§14).

### 2. El divisor del año es 365 días, y es una lectura, no texto

El art. 26.3 dice que el interés «resultará exigible durante el tiempo al que se extienda el retraso»
(`:520`) y el art. 26.6 que se aplica el interés legal «vigente a lo largo del período en el que
aquél resulte exigible» (`:528`). Ninguno de los dos fija un divisor, y el RGR tampoco: su art. 72.1
sólo dice que las cantidades «devengarán interés de demora desde el inicio del periodo ejecutivo
hasta la fecha de su ingreso» (`sources/lgt_58_2003/2026/BOE-A-2005-14803.md:1558-1560`). Lo único
que el reglamento impone a la forma del cálculo es el art. 191.3 RGAT: los actos de liquidación
«deberán especificar las bases de cálculo sobre las que se aplican los tipos de interés de demora,
los tipos de interés y las fechas de comienzo y finalización de los períodos de devengo»
(`sources/lgt_58_2003/2026/BOE-A-2007-15984.md:5294`).

**Decisión.** El interés se prorratea con **365 días de denominador**, un solo divisor para toda la
oleada, y el art. 191.3 RGAT confirma la forma —tramos con fechas de comienzo y fin, cada uno con su
tipo— que el módulo publica. No se usa 366 en los años bisiestos: ningún precepto del texto fijado
lo autoriza, y tener dos denominadores en la misma ley es lo que el ADR 011 §7 rechazó para el
prorrateo del art. 29.1 LIS.

**Riesgo asumido y por qué es admisible.** El divisor no es texto legal, es una convención de
cálculo, y por eso el ticket queda en `pendiente` y no puede pasar a `validado_aeat` con este ADR:
necesita un caso de la AEAT con un período que cruce un 29 de febrero para fijar el denominador,
igual que el ADR 003 §3.d exigió seis contrastes con el Manual antes de dar por bueno el redondeo
único. Si el caso oficial mostrara 366 días en los años bisiestos, se enmienda este apartado y se
recongela `W6-LGT-01`.

### 3. Los días y los meses completos entran como `integer` del llamador

La spec necesita tres recuentos que el texto nombra pero no tabula: los días del retraso (art. 26.3),
los días de cada tramo de tipo (art. 26.6) y los «meses completos de retraso» (art. 27.2). Catala
1.3.2 no puede obtenerlos: consultada la biblioteca estándar del compilador instalado, el módulo
`Date` ofrece `min`, `max`, `add_round_down`, `add_round_up`, `sub_round_down`, `sub_round_up`,
`of_year_month_day`, `to_year_month_day`, `get_year`, `get_month`, `get_day`,
`first_day_of_month`, `last_day_of_month`, `first_day_of_year`, `last_day_of_year`,
`integer_to_month`, `month_to_integer`, `is_old_enough_rounding_down/up`,
`is_young_enough_rounding_down/up` y `day_of_week`, y el módulo `Duration` sólo `positive` y `sum`.
No hay ninguna función que convierta la diferencia de dos fechas en un `integer` de días ni que
cuente meses completos entre dos fechas.

**Decisión.** `delay_days`, `segment_days`, `delay_days` de cada dilación y
`complete_months_of_delay` son entradas `integer` del llamador, con el contrato de cómputo escrito
en la nota del campo: días naturales contados de fecha a fecha, y meses completos por el art. 5.1
del Código Civil (ADR 003 §2.1 y §2.2). Es el mismo reparto que el ADR 011 §7 aprobó para
`tax_period_days` y el ADR 012 para los meses de convivencia. Lo que sí se calcula en el módulo es
todo lo que depende de una fecha más un plazo fijo: los 12 meses del art. 27.2, los seis meses del
art. 27.2.a) y el día siguiente del art. 67, con `Date.add_round_down` y una suma de un día.

No es una laguna del modelo: es la frontera del lenguaje, y el dato que falta es un recuento, no una
cifra legal. Ningún módulo inventa el número.

### 4. El tipo del interés de demora es entrada del llamador; el art. 26.6 se transcribe con sus tres ramas

El art. 26.6, completo: «El interés de demora será el interés legal del dinero vigente a lo largo del
período en el que aquél resulte exigible, incrementado en un 25 por ciento, salvo que la Ley de
Presupuestos Generales del Estado establezca otro diferente» (`:528`) y «No obstante, en los
supuestos de aplazamiento, fraccionamiento o suspensión de deudas garantizadas en su totalidad
mediante aval solidario de entidad de crédito o sociedad de garantía recíproca o mediante
certificado de seguro de caución, el interés de demora exigible será el interés legal» (`:530`).

El texto fijado sólo contiene dos cifras de tipo, y las dos son históricas: el 4,0625 por ciento
«hasta el 31 de diciembre de 2023» (DA 42.2 de la Ley 31/2022, `:532`) y el 3,75 por ciento «hasta
el 31 de diciembre de 2022» (DA 46 de la Ley 22/2021, `:534`). La Ley de Presupuestos de 2026 no
está en `sources/` y no se puede derivar de ninguna norma fijada.

**Decisión.** El módulo transcribe el art. 26.6 con el 25 por ciento y sus dos salvedades, y los
tipos entran como entradas `decimal` del llamador: `legal_interest_rate`,
`budget_act_sets_default_interest_rate` y `budget_act_default_interest_rate`. No se transcribe
ninguna de las dos cifras históricas como si fuera la vigente (AGENTS.md §1.1 y ADR 003 §4.2).

**Orden de prelación de las tres ramas.** El «No obstante» del párrafo segundo prevalece sobre el
párrafo primero entero, incluida su salvedad, así que la cadena es: interés legal incrementado en el
25 por ciento (regla general) → tipo de la Ley de Presupuestos (excepción de la regla general) →
interés legal puro de las deudas garantizadas (excepción de las dos). Se modela con `label` y
`exception` encadenadas, no con condiciones negativas.

### 5. Art. 26.4: la dilación excluye intereses salvo en los aplazamientos y fraccionamientos

El art. 26.4, párrafo primero: «No se exigirán intereses de demora desde el momento en que la
Administración tributaria incumpla por causa imputable a la misma alguno de los plazos fijados en
esta ley para resolver hasta que se dicte dicha resolución o se interponga recurso contra la
resolución presunta», con los ejemplos de los plazos de compensación, del acto de liquidación y de
los recursos administrativos (`:522`). Párrafo segundo: «Lo dispuesto en este apartado no se aplicará
al incumplimiento del plazo para resolver las solicitudes de aplazamiento o fraccionamiento del pago»
(`:524`).

**Decisión.** La exclusión se modela como una lista de tramos de dilación, cada uno con su fecha de
inicio, su fecha de fin, sus días y su clase. La clase `DeferralOrInstalmentResolutionDeadline` es la
contra-excepción del párrafo segundo: ese tramo **no** descuenta días. Es una excepción de excepción
y se encadena en el orden del texto (ADR 003 §4.3), no con un `not` en la regla general.

### 6. Art. 26.5: la nueva liquidación no recompone la fecha de inicio

El art. 26.5 ordena conservar los actos no afectados por la anulación, exigir el interés «sobre el
importe de la nueva liquidación» y fijar el inicio del cómputo en «la misma» fecha que habría
correspondido a la liquidación anulada, con devengo «hasta el momento en que se haya dictado la
nueva liquidación, sin que el final del cómputo pueda ser posterior al plazo máximo para ejecutar la
resolución» (`:526`).

**Decisión.** El scope recibe la fecha de inicio que correspondió a la liquidación anulada y la fecha
de la nueva liquidación, y publica la fecha de fin acotada por el plazo máximo de ejecución, que es
una fecha del procedimiento y entra del llamador. El módulo no recalcula el inicio desde el art. 26.2:
el propio precepto manda conservarlo, y reconstruirlo introduciría una segunda interpretación de la
misma fecha.

### 7. Art. 27.2: el «mes completo» es dato, y el umbral de los 12 meses sí se calcula

El art. 27.2, párrafo primero: «El recargo será un porcentaje igual al 1 por ciento más otro 1 por
ciento adicional por cada mes completo de retraso con que se presente la autoliquidación o
declaración respecto al término del plazo establecido para la presentación e ingreso» (`:546`).
Párrafo tercero: «Si la presentación de la autoliquidación o declaración se efectúa una vez
transcurridos 12 meses desde el término del plazo establecido para la presentación, el recargo será
del 15 por ciento» (`:550`).

**Decisiones.**

1. **El número de meses completos es entrada del llamador** (§3). El porcentaje se compone en
   `decimal`: `1% + 1% × meses`.
2. **El umbral de los 12 meses se calcula en el módulo sobre las fechas**, con la ventana del ADR 003
   §2.1 y `Date.add_round_down`: la rama del 15 por ciento se aplica cuando
   `presentation_date > Date.add_round_down of filing_deadline_date, 12 month`. La frontera queda
   fijada y es de las que el Oracle debe probar en los dos lados: el mismo día del duodécimo
   aniversario todavía rige la escala (1 % + 12 % = 13 %), y un día después ya rige el 15 por ciento.
   El 29 de febrero y el 31 de enero se cubren por el `add_round_down` (art. 5.1 CC).
3. **No se añade un tope del 13 por ciento a la escala.** El texto no lo pone: por encima de los 12
   meses conmuta a la otra rama, y ese es el único techo.

### 8. Art. 27.2: las dos ramas excluyen cosas distintas y el párrafo cuarto es una ventana más

La escala «excluirá las sanciones que hubieran podido exigirse y los intereses de demora devengados
hasta la presentación de la autoliquidación o declaración» (`:548`); el 15 por ciento «excluirá las
sanciones que hubieran podido exigirse» y, «En estos casos, se exigirán los intereses de demora por el
período transcurrido desde el día siguiente al término de los 12 meses posteriores a la finalización
del plazo establecido para la presentación hasta el momento en que la autoliquidación o declaración
se haya presentado» (`:550`). El párrafo cuarto añade: «En las liquidaciones derivadas de
declaraciones presentadas fuera de plazo sin requerimiento previo no se exigirán intereses de demora
por el tiempo transcurrido desde la presentación de la declaración hasta la finalización del plazo de
pago en período voluntario correspondiente a la liquidación que se practique» (`:552`).

**Decisión.** Las dos ramas se publican con lo que cada una excluye, no con un booleano común:
`surcharge_percentage`, `late_filing_surcharge` e `interest_excluded_by_surcharge` en el recargo, y
`late_filing_interest_start_date` (el día siguiente al término de los 12 meses) más
`interest_waived_from_presentation_to_voluntary_period_end` en el scope de intereses. Un solo booleano
ocultaría la diferencia entre «excluye sanciones e intereses» y «excluye solo sanciones», que es
justo la que decide cuánto se paga en cada rama.

### 9. Art. 27: la supresión por regularización entra; el art. 27.4 no

Los párrafos quinto y siguientes del art. 27.2 suprimen el recargo si el obligado «regulariza,
mediante la presentación de una declaración o autoliquidación correspondiente a otros períodos del
mismo concepto impositivo, unos hechos o circunstancias idénticos a los regularizados por la
Administración» y concurren las cuatro circunstancias de las letras a) a d) (`:554-562`): el plazo de
seis meses desde el día siguiente a la notificación, el completo reconocimiento y pago, la ausencia de
rectificación o recurso y la ausencia de sanción derivada de la regularización.

**Decisión.** Se modela como un scope propio con las cuatro circunstancias y el plazo de seis meses
computado con `Date.add_round_down of administration_notice_date, 6 month`, con el mismo criterio que
el ADR 011 §11 fijó para el plazo del art. 13.1.a) LIS: es de meses, se cuenta de fecha a fecha y la
condición exige que el día de vencimiento haya quedado atrás. Un plazo de seis meses con una
condición de hecho no es una cifra inventada y suprime un importe real, así que no se puede dejar
fuera.

En cambio el art. 27.4 («las autoliquidaciones extemporáneas deberán identificar expresamente el
período impositivo ... y deberán contener únicamente los datos relativos a dicho período», `:570`) es
un requisito formal sin magnitud: se cita y no se modela.

### 10. Art. 28: incompatibilidad, prelación y compatibilidad con los intereses

El art. 28.1: los recargos «se devengan con el inicio de dicho período», «son de tres tipos», «son
incompatibles entre sí» y «se calculan sobre la totalidad de la deuda no ingresada en período
voluntario» (`:584-588`). Los tipos son el 5 por ciento si se satisface la deuda antes de la
notificación de la providencia de apremio (`:590`), el 10 por ciento si se satisface antes de la
finalización del plazo del art. 62.5 (`:592`) y el 20 por ciento «cuando no concurran las
circunstancias a las que se refieren los apartados 2 y 3» (`:594`). El art. 28.5: «El recargo de
apremio ordinario es compatible con los intereses de demora. Cuando resulte exigible el recargo
ejecutivo o el recargo de apremio reducido no se exigirán los intereses de demora devengados desde el
inicio del período ejecutivo» (`:596`).

**Decisiones.**

1. **Un solo recargo.** El módulo publica el tipo exigible y su importe; no suma recargos ni ofrece
   una lista de los tres. La incompatibilidad del art. 28.1 se resuelve en la clasificación, que se
   publica como salida (`enforcement_surcharge_type`) para que el resto de la oleada no la repita.
2. **El 20 por ciento es residual**, y la prelación es la del texto: pago antes de la notificación de
   la providencia, pago antes del plazo del art. 62.5, y en otro caso el ordinario.
3. **La base es la deuda no ingresada y no incluye el propio recargo.** Lo confirma el RGR 72.2: «La
   base sobre la que se aplicará el tipo de interés no incluirá el recargo de apremio»
   (`BOE-A-2005-14803.md:1562`).
4. **El plazo del art. 62.5 no se modela** (es procedimiento de apremio): su cumplimiento entra como
   hecho ya calificado del llamador, igual que el «antes de la notificación de la providencia».
5. **Los intereses del período ejecutivo se publican como compatibilidad y como base**, no como
   importe: corren «desde el inicio del periodo ejecutivo hasta la fecha de su ingreso» (RGR 72.1) y
   el importe lo compone el llamador con `LgtDefaultInterestAmount` de `W6-LGT-01`, para que el
   interés se calcule en un solo sitio. El RGR 72.1, párrafo segundo —deuda satisfecha antes de que
   concluya el plazo del art. 62.5— es la misma frontera que el art. 28.3 y no se duplica.
6. **La asistencia mutua (art. 28.6) es un supuesto de no devengo**, no un cuarto tipo.

### 11. Artículo 62.1 y 62.2: los dos tramos, el último del mes y el día inhábil

El art. 62.1: «Las deudas tributarias resultantes de una autoliquidación deberán pagarse en los plazos
que establezca la normativa de cada tributo» (`:1214`). El art. 62.2: «Si la notificación de la
liquidación se realiza entre los días uno y 15 de cada mes, desde la fecha de recepción de la
notificación hasta el día 20 del mes posterior o, si éste no fuera hábil, hasta el inmediato hábil
siguiente» (letra a) y «Si la notificación de la liquidación se realiza entre los días 16 y último de
cada mes, desde la fecha de recepción de la notificación hasta el día cinco del segundo mes posterior
o, si éste no fuera hábil, hasta el inmediato hábil siguiente» (letra b) (`:1216-1220`).

**Decisiones.**

1. **El art. 62.1 no fija plazo y el módulo no lo inventa.** Recibe `tax_deadline_date` y publica la
   fecha final del período voluntario una vez trasladada al día hábil siguiente, que es lo único que
   la Ley y su reglamento permiten calcular.
2. **Los dos tramos se distinguen por el día de la notificación**, no por el de la liquidación, y el
   «último del mes» es el que tenga el mes de la notificación (28, 29, 30 o 31). El módulo resuelve
   el último día con `Date.last_day_of_month` y publica `first_half_of_month_notification` para que
   el Oracle pruebe las dos ramas con el mismo caso.
3. **El traslado al día hábil siguiente se modela con dos datos.** El art. 62.2 dice «si éste no
   fuera hábil» y el RGR 11.2 «Si el vencimiento de cualquier plazo coincide con un sábado o un día
   inhábil, quedará trasladado al primer día hábil siguiente» (`BOE-A-2005-14803.md:334`). El sábado
   lo detecta el módulo (`Date.day_of_week of fecha = Saturday`); el resto de días inhábiles y el
   primer día hábil siguiente los aporta el llamador, porque el calendario de fiestas no está en
   `sources/`. Es la regla 3 del ADR 003 §2.5: un cálculo que depende de un calendario de días
   inhábiles no se modela, el dato entra como `input`.
4. **El RGR 11.2 se aplica también al art. 62.1**, que no dice nada: el reglamento rige los ingresos
   de la gestión recaudatoria «tanto en periodo voluntario como en periodo ejecutivo» (art. 11.1).
5. **Fuera del alcance: el art. 62.3 y el 62.4.** El art. 62.3 (deudas de notificación colectiva y
   periódica: del 1 de septiembre al 20 de noviembre, con la posibilidad de que la Administración
   modifique el plazo sin bajarlo de dos meses, `:1222-1224`) es igual de calculable con fechas que
   el 62.2, pero el encargo acota este ticket a los apartados 1 y 2; queda citado en `source_lines`
   para que un ticket posterior lo tome sin volver a leer la ley. El art. 62.5 a 62.9 queda fuera por
   razón de la materia (§1 y §10).

### 12. Arts. 66 y 66 bis: cuatro años para liquidar, diez para comprobar bases y deducciones

El art. 66: «Prescribirán a los cuatro años los siguientes derechos», con las letras a) a d)
(`:1316-1324`). El art. 66 bis.1: la prescripción del art. 66 «no afectará al derecho de la
Administración para realizar comprobaciones e investigaciones conforme al artículo 115 de esta Ley,
salvo lo dispuesto en el apartado siguiente» (`:1328`). El art. 66 bis.2: el derecho a iniciar el
procedimiento de comprobación de bases o cuotas compensadas o pendientes de compensación y de
deducciones aplicadas o pendientes de aplicación «prescribirá a los diez años a contar desde el día
siguiente a aquel en que finalice el plazo reglamentario establecido para presentar la declaración o
autoliquidación correspondiente al ejercicio o periodo impositivo en que se generó el derecho»
(`:1330`), y la comprobación «sólo podrá realizarse en el curso de procedimientos de comprobación
relativos a obligaciones tributarias y periodos cuyo derecho a liquidar no se encuentre prescrito»
(`:1334`).

**Decisiones.**

1. **El plazo del art. 66 se publica como `integer`** (4) para que ningún consumidor escriba la cifra
   dos veces y para que la enumeración de los cuatro derechos documente el objeto de cada cómputo.
2. **El art. 66 bis.2 es el único plazo de diez años** y se modela con su día inicial, que es el
   siguiente al del plazo reglamentario de presentación; el resto de la comprobación sigue en cuatro
   años (66 bis.1).
3. **No se compone una prescripción única.** El texto no dice qué ocurre con la comprobación de bases
   de ejercicios cuyo derecho a liquidar ya prescribió, y el párrafo tercero del 66 bis.2 lo limita a
   los procedimientos no prescritos. El módulo publica los dos plazos y transcribe el requisito; no
   convierte una condición de procedimiento en un cálculo que la ley no hace.
4. **El 66 bis.3 no se modela:** es una obligación de aportación documental, no un plazo.

### 13. Art. 67: el día inicial de cada derecho

El art. 67.1 fija el día inicial «conforme a las siguientes reglas»: en el caso a) «desde el día
siguiente a aquel en que finalice el plazo reglamentario para presentar la correspondiente
declaración o autoliquidación»; en los tributos de cobro periódico por recibo, «el plazo de
prescripción comenzará el día de devengo del tributo»; en el caso b) «desde el día siguiente a aquel
en que finalice el plazo de pago en período voluntario»; en los casos c) y d) desde el día siguiente
al plazo de solicitud o de devolución o desde la notificación del acuerdo (`:1344-1356`). El art. 67.2
da las reglas de los responsables: el día siguiente a la finalización del plazo de pago en período
voluntario del deudor principal, el momento de los hechos cuando son posteriores y, para los
subsidiarios, la notificación de la última actuación recaudatoria (`:1358-1362`).

**Decisión.** El cómputo se modela como una tabla de reglas (una enumeración) que devuelve la fecha
de inicio: el día siguiente al hecho que la letra señala, salvo en los tributos de cobro periódico por
recibo, que es el único caso en que el día inicial es el de devengo. El «día siguiente» se obtiene
sumando un día a la fecha (`+ 1 day`), que no es ambiguo y no necesita el redondeo de meses y años del
art. 5.1 CC. Las tres fechas que sólo existen en algunos supuestos (devengo, plazo de devolución y
última actuación recaudatoria) son `optional of date` con sus dos ramas explícitas (ADR 003 §4.2).

**Fuera:** el párrafo de los tributos incompatibles (`:1354`), que cuenta desde la resolución del
órgano que dirime cuál es el tributo procedente. Es una fecha de otro procedimiento y el módulo no la
aproxima a la del ingreso indebido.

### 14. Art. 68: la interrupción como lista de fechas, y el día del reinicio

El art. 68 da una lista de actos interruptivos por cada derecho del art. 66: para el a) «cualquier
acción de la Administración tributaria, realizada con conocimiento formal del obligado tributario,
conducente al reconocimiento, regularización, comprobación, inspección, aseguramiento y liquidación»
(`:1372`), las reclamaciones y recursos (`:1374`) y las actuaciones fehacientes del obligado (`:1376`);
para el b), las acciones «dirigida[s] de forma efectiva a la recaudación» (`:1380`), las
reclamaciones, la declaración de concurso y las acciones civiles o penales (`:1382`) y las actuaciones
del obligado dirigidas al pago (`:1384`); para el c) y el d), las actuaciones del obligado y las
reclamaciones (`:1388-1390` y `:1394-1398`). El art. 68.6: «Producida la interrupción, se iniciará de
nuevo el cómputo del plazo de prescripción, salvo lo establecido en el apartado siguiente» (`:1402`).
El art. 68.7 aplaza el reinicio a la notificación de la resolución firme o a la firmeza de la
conclusión del concurso (`:1404-1408`). El art. 68.8 lo extiende a todos los obligados salvo la
obligación mancomunada reclamada a uno solo (`:1410-1414`) y el art. 68.9 a las obligaciones conexas
(`:1416-1418`).

**Decisiones.**

1. **La interrupción es una lista de actos con fecha y clase**, tal como pide el encargo. El scope
   filtra los que interrumpen el derecho que se esté computando y publica cuántos hay, si hubo
   interrupción y la fecha de reinicio. El listado vacío no interrumpe nada y no se inventa una
   interrupción que no consta.
2. **El cómputo se reinicia el día siguiente al acto.** El art. 68.6 no lo dice y el art. 5.1 del
   Código Civil resuelve la duda: el plazo «a contar de uno determinado» excluye ese día y empieza al
   siguiente (ADR 003 §2.1). En los supuestos del art. 68.7 el reinicio espera a la resolución firme o
   a la firmeza de la conclusión del concurso, y el scope publica ese cambio con
   `restart_waits_for_firm_resolution` y dos fechas `optional`.
3. **El apartado 5 (asistencia mutua) es una clase más de acto**, no una regla aparte: el acto
   realizado en otro Estado interrumpe aunque allí no interrumpa.
4. **Los apartados 8 y 9 se publican como booleanos** con los hechos que el texto exige: la
   obligación mancomunada y la reclamación a un solo obligado para el 68.8, y la tributación distinta
   en las obligaciones conexas para el 68.9, con la definición del párrafo segundo transcrita en el
   módulo.
5. **La fecha final de prescripción no se compone aquí.** El fragmento publica el reinicio (art. 68) y
   el plazo (art. 66) por separado, y la composición —con la ventana del ADR 003 §2.1: el último día
   del plazo es el del mismo número del año de vencimiento, incluido— se hace en el cierre de la
   oleada. Componerla ahora obligaría a fijar en un módulo de tres artículos una convención de fin de
   plazo que ningún precepto del texto fijado escribe.

### 15. Vigencia: no hay redacción de 2027 en el alcance y las notas «Téngase en cuenta» se citan

La instantánea fijada de la LGT declara `last_updated` 2027-01-01 y `source_effective_date`
2027-01-01. Se ha revisado todo el fichero (`grep -n "2027"`) y la **única** modificación con efectos
de 1 de enero de 2027 es la del art. 65.2.f), «Se modifica la letra f) del apartado 2, con efectos
desde el 1 de enero de 2027, por el art. 4 del Real Decreto-ley 43/2026, de 24 de noviembre» (`:1302`,
repetida en `references_subsequent`, `:48`). El art. 65 regula qué deudas no pueden aplazarse ni
fraccionarse y queda fuera del alcance, así que **no hace falta una instantánea `pre2027/`**: ninguno
de los artículos de la oleada tiene redacción futura en el cuerpo. La nota se excluye citándola en
`excluded_2027_notes` del fragmento.

Las tres notas «Téngase en cuenta» que caen en el alcance remiten a disposiciones transitorias que
sólo gobiernan el tránsito a la redacción vigente y no añaden ninguna cifra ni plazo: el art. 27.2
(«la disposición transitoria primera.1» de la Ley 11/2021, `:578`), el art. 66 bis («la disposición
transitoria única.2» de la Ley 34/2015, `:1340`) y el art. 68 («la disposición transitoria única.3» de
la misma Ley, `:1422`). Para las declaraciones de 2026 rige el cuerpo del texto fijado; se citan y no
se modelan.

### 16. Remisiones que no se pueden formalizar: entran como entradas del llamador

| Remisión del texto | Estado en `sources/` | Cómo entra |
| :--- | :--- | :--- |
| Interés legal del dinero e «otro diferente» de la Ley de Presupuestos (art. 26.6) | **No disponible**; sólo las cifras de 2022 y 2023 en notas | Entradas del llamador: `legal_interest_rate`, `budget_act_sets_default_interest_rate`, `budget_act_default_interest_rate` (§4) |
| Plazo de presentación e ingreso de cada tributo (arts. 27.2, 62.1, 66 bis.2, 67.1.a) | **No disponible** | Entrada del llamador: `filing_deadline_date`, `tax_deadline_date` |
| Calendario de días inhábiles (arts. 62.2 y RGR 11.2) | **No disponible** | Entradas del llamador: `deadline_is_statutory_holiday`, `next_business_day_date`; el sábado lo detecta el módulo (§11) |
| Plazo del art. 62.5 y providencia de apremio (art. 28.2 y 28.3) | En la LGT, fuera del alcance | Hechos del llamador: `paid_before_enforcement_notice`, `paid_before_reduced_enforcement_deadline` (§10) |
| Plazo máximo para ejecutar la resolución (art. 26.5) | **No disponible** | Entrada del llamador: `resolution_execution_deadline` (§6) |
| Resolución firme y firmeza de la conclusión del concurso (art. 68.7) | **No disponible** | Entradas `optional` del llamador (§14) |
| Importe mínimo de liquidación de intereses (RGR 72.5) | **No disponible** (orden ministerial) | Fuera: no se modela (§1) |
| Código Civil, art. 5.1 | **Disponible** en `sources/aux/2026/` | Se cita como norma de cierre del cómputo (ADR 003 §2.1 y §2.2) |
| Ley 34/2015 y Ley 11/2021 (disposiciones transitorias) | **No disponible** | Se citan y no se modelan (§15) |

Ningún módulo inventa una cifra que no esté en `sources/`: cuando el dato falta, es una entrada y el
contrato se escribe al lado del `scope` (ADR 003 §4.2 y §4.4).

## Consecuencias

1. **Los siete módulos de la oleada quedan congelados** en `docs/wave6_backlog/lgt_deuda.json`, con la
   `catala-metadata` de cada ticket, la unión de las siete en `planner_freeze.catala_metadata` y su
   SHA-256 `e9885a5c24b43a33d702e2fa6a1ec048b9b892c97bf1b9becb1424e62d9f8fb8`. Las dos formas —la de
   cada ticket, con su `> Using` cuando lo necesita, y la unión sin prefijos entre módulos— se han
   pasado por `catala typecheck` (Catala 1.3.2) y tipan.
2. **Ningún ticket arrastra una duda con `needs_adr` ni de severidad alta**: las ocho dudas del
   fragmento (`D-1` a `D-8`) se resuelven en los apartados §4, §2, §7, §5, §10, §11, §12 y §14 de este
   ADR, y cada una lo dice en `open_doubts[].resolution` y en el cierre JSON de su ticket.
3. **No hace falta ninguna instantánea histórica nueva.** `sources/MANIFEST.json` no cambia: la
   redacción fijada sirve para 2026 porque la única modificación con efectos de 2027 es el art.
   65.2.f), fuera del alcance (§15). Las tres huellas de las normas se han verificado con `sha256sum`
   contra el `MANIFEST`.
4. **El resultado de la oleada es `parametrico` hasta la Wave Gate.** Los tres importes que publica
   (`default_interest_amount`, `late_filing_surcharge` y `enforcement_surcharge_amount`) dependen del
   divisor de 365 días (§2) y del recuento de meses completos (§7), que son convenciones de cálculo y
   no texto legal: ningún módulo de la oleada puede pasar a `validado_aeat` sin un caso de la AEAT que
   los fije, y `engine/total_burden.py` no los consume todavía.
5. **Deuda documental abierta.** La Ley de Presupuestos Generales del Estado de 2026 y el calendario
   oficial de días inhábiles no están en `sources/`; mientras no lo estén, el tipo del interés de
   demora y los traslados por día inhábil son entradas del llamador (§4 y §11). El Código Civil sí
   está fijado y sostiene el cómputo de plazos, pero su cita debe apoyarse en el ADR 003 §2.1.
6. **Riesgo asumido.** El divisor de 365 días (§2) y la frontera de los 12 meses (§7) son lecturas,
   no texto literal. Si la AEAT publica un criterio distinto, se enmienda este ADR y se recongelan
   `W6-LGT-01` y `W6-LGT-02`.
