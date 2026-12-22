# ADR-020: Dudas del Planner de la Oleada 4D (Ley de Sociedades de Capital, preceptos calculables)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 4D; `W4-LSC-01` a `W4-LSC-08`)
- **Ámbito:** LSC (RDLeg 1/2010) arts. 4, 5, 140, 146, 148, 217, 218, 219, 249, 273, 274, 275, 277,
  326, 327 y 363.1.e) y f); encadenamiento con LIS 27/2014 arts. 10.3, 15.a), 15.e) y 29 y con LIRPF
  35/2006 arts. 17.2.e) y 25.1
- **Fuentes:**
  - LSC (`legalize-es`) fijada en `sources/MANIFEST.json` como `LSC_1_2010`: `BOE-A-2010-10544`,
    commit `71d07b76177e89a689b272407a8a08ec108cd77c`, SHA-256
    `69aaac37f3610071f461efe320e32fba1531b6ee68a1ec0145dbc00535e8c207`, 734.540 bytes, consolidado
    con última actualización de 2025-04-03. Todas las citas de este ADR están comprobadas contra
    `sources/lsc_1_2010/2026/BOE-A-2010-10544.md`.
  - LIS fijada como `LIS_27_2014` (`BOE-A-2014-12328`, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`) y LIRPF fijada como `LIRPF_35_2006`
    (`BOE-A-2006-20764`, commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`): son las normas con las
    que se encadena cada artículo (§1) y sus citas se han comprobado en esos ficheros.
  - `docs/ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md` §3: límite del alcance.
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), plazos (§2), `money` frente a
    `decimal` (§3) y datos del llamador (§4).
  - `docs/ADR/011-dudas-planner-sociedades.md`: forma y criterio de la spec de la Oleada 4B, cuyo
    módulo `Lis_non_deductible_expenses` (art. 15 LIS) es el consumidor principal de este fragmento.

## Contexto y ambigüedad detectada

La Oleada 4D entra en Quod con el límite que el ADR 013 §3 fijó: de la LSC solo los preceptos
calculables que determinan un importe con efecto directo en la carga fiscal. Al leer el texto fijado
aparecen seis clases de ambigüedad que ningún módulo puede resolver por su cuenta: la instrucción de
la tanda supone dos reglas que el texto vigente no contiene (el diez por ciento de la autocartera y
la reserva por fondo de comercio del art. 273.4), dos preceptos citados por su número no son los que
gobiernan el supuesto (el art. 4 bis suprimido y el art. 249, del que solo dos apartados son
cálculo), el encadenamiento con la norma fiscal no está escrito en ningún sitio, el art. 327 usa un
plazo que el texto fijado no define y la reserva del art. 148.c) no es la misma que la del art. 142.2
aunque las dos sean «equivalentes». Las cinco dudas se cierran aquí; ninguna queda con `needs_adr` y
ninguna con severidad `alta` en los cierres de los tickets.

La spec congelada está en `docs/wave4_backlog/lsc.json`: ocho módulos, veintidós scopes, huella de la
`catala-metadata` `65d9b2b41fc2f7dfc38a3b61f8b7c33acdbbf5405b5c01c9d0fe6e170966200b`, que typechea
como un solo bloque con `catala typecheck` (Catala 1.3.2).

## Decisión

### 1. Alcance: cada artículo entra con la norma fiscal con la que se encadena

El ADR 013 §3 exige que cada artículo que entre lleve su cita de la norma fiscal. Esta es la tabla
completa del fragmento; ningún artículo del alcance entra sin ella y ninguno de los que están fuera
(§ «Fuera») habría pasado el filtro.

| Artículo LSC | Qué fija (calculable) | Norma fiscal con la que se encadena | Módulo |
| :--- | :--- | :--- | :--- |
| 4.1 y 4.2 | Capital mínimo (1 € y 60.000 €) y reglas de la sociedad limitada con capital inferior a 3.000 € | LIS 10.3 (capital social como denominador de los límites de los arts. 273.2 y 274.1, que fijan el beneficio distribuible) y LIRPF 25.1.a) (el dividendo resultante es rendimiento del capital mobiliario) | `Lsc_minimum_capital` |
| 5 | Prohibición de escrituras con capital inferior al mínimo legal | La misma del art. 4: sin capital mínimo no hay límite del art. 273.2 ni reserva legal del art. 274.1 que calcular | `Lsc_minimum_capital` |
| 274.1 y 274.2 | Reserva legal: 10 % del beneficio hasta el 20 % del capital y su disponibilidad | LIS 10.3 (la dotación es una asignación del resultado contable, no un gasto) y LIRPF 25.1.a) (reduce el beneficio repartible) | `Lsc_legal_reserve` |
| 326 | Reserva legal del 10 % del nuevo capital tras una reducción | LIS 10.3 y LIRPF 25.1.a): es una condición del reparto de dividendos | `Lsc_legal_reserve` |
| 273.2 y 273.3 | Límite del reparto: patrimonio neto ≥ capital, beneficios imputados al patrimonio neto no distribuibles, reservas disponibles ≥ gastos de I+D | LIS 15.a) (lo que se reparte como retribución de fondos propios no es gasto deducible) y LIRPF 25.1.a) | `Lsc_dividend_distribution` |
| 275 | Prorrata del dividendo por participación o capital desembolsado | LIRPF 25.1.a): el importe por socio es el rendimiento íntegro del capital mobiliario | `Lsc_dividend_distribution` |
| 277 | Cantidades a cuenta de dividendos: liquidez, resultados desde el cierre, reservas obligatorias y estimación del impuesto | LIS 10 y 29 (la «estimación del impuesto a pagar» es la cuota del propio período, con la base del art. 10 y el tipo del art. 29) y LIRPF 25.1.a) | `Lsc_interim_dividend` |
| 217.1, 217.2, 217.3 y 217.4 | Gratuidad del cargo salvo estatutos, conceptos retributivos y máximo anual aprobado por la junta | LIS 15.a) (retribución de fondos propios, no deducible) y LIRPF 17.2.e) (retribución del administrador como rendimiento del trabajo) | `Lsc_director_remuneration` |
| 249.3 y 249.4 | Contrato del consejero ejecutivo y prohibición de retribuciones no previstas en él | LIS 15.e), párrafo cuarto (las retribuciones por funciones de alta dirección no son liberalidad: son deducibles) y LIRPF 17.2.e) | `Lsc_director_remuneration` |
| 218.1 y 218.2 | Participación en beneficios: porcentaje estatutario y tope del 10 % de los beneficios repartibles en la sociedad limitada | LIS 15.a) (la participación del administrador es retribución de fondos propios, no deducible) y LIRPF 17.2.e) | `Lsc_profit_sharing_remuneration` |
| 218.3 | En la anónima: reserva legal, estatutaria y dividendo del 4 % del valor nominal antes de la participación | LIS 15.a) y LIRPF 17.2.e) | `Lsc_profit_sharing_remuneration` |
| 219 | Retribución en acciones u opciones: previsión estatutaria, acuerdo de la junta y número máximo de acciones | LIRPF 17.2 (retribución en especie del trabajo) y LIS 15.a) en cuanto a la entrega de acciones como retribución de fondos propios | `Lsc_profit_sharing_remuneration` |
| 140.1 y 140.2 | Supuestos de autocartera de la sociedad limitada y nulidad de los demás | LIS 10.3 (la autocartera no genera gasto ni ingreso) y LIRPF 25.1.a) en la enajenación al socio | `Lsc_own_shares` |
| 146.1.a), 146.1.b) y 146.2 | Autorización de la junta (5 años), patrimonio neto ≥ capital más reservas indisponibles y tope del 20 % del capital | LIS 10.3 y LIRPF 25.1.a) | `Lsc_own_shares` |
| 148.c) | Reserva indisponible por el importe de las participaciones o acciones de la dominante computado en el activo | LIS 10.3 (reduce el patrimonio neto disponible del art. 273.2, es decir, el dividendo) y LIRPF 25.1.a) | `Lsc_own_shares` |
| 327 | Reducción obligatoria en la anónima: pérdidas por debajo de dos tercios del capital y un ejercicio sin recuperación | LIS 10.3 (las pérdidas son el punto de partida del resultado contable) y LIRPF 33.1 y 37.1 (la reducción y la posterior liquidación determinan la ganancia o pérdida del socio) | `Lsc_losses_and_dissolution` |
| 363.1.e) | Disolución por pérdidas que dejen el patrimonio neto por debajo de la mitad del capital | LIS 10.3 y LIRPF 33.1 y 37.1 | `Lsc_losses_and_dissolution` |
| 363.1.f) | Disolución por capital por debajo del mínimo legal | La misma del art. 4 y del art. 363.1.e) | `Lsc_losses_and_dissolution` |

**Fuera del alcance, con motivo.** Gobierno corporativo, deberes de los administradores, impugnación
de acuerdos y mayorías (arts. 193 a 251); modificación de estatutos y modificaciones estructurales
(transformación, fusión y escisión); sociedades cotizadas (título XIV, arts. 495 a 542); enajenación y
amortización de participaciones propias (arts. 141 y 145) y aceptación en garantía (art. 149);
restitución de dividendos (art. 278) y depósito de cuentas (arts. 279 y siguientes). Ninguno fija un
importe: son plazos de procedimiento, prohibiciones o remisiones.

### 2. El art. 273.4 está suprimido: no hay reserva por fondo de comercio en el texto vigente

La instrucción de la tanda pedía modelar «la reserva por fondo de comercio si está en el texto
vigente». **No lo está.** El apartado 4 del art. 273 aparece como **(Suprimido)**
(`sources/…/BOE-A-2010-10544.md:3135`) por la disposición final 4.12 de la **Ley 22/2015**, «con
efectos de 17 de junio de 2016 y esta modificación será de aplicación a los estados financieros que se
correspondan con los ejercicios que comiencen a partir de 1 de enero de 2016» (`:3137` y `:3145`). El texto
anterior —una reserva indisponible equivalente al fondo de comercio del activo, dotada con al menos el
5 % del beneficio— solo sobrevive en la nota «Redacción anterior» (`:3139-3141`).

**Decisión.** No se modela la reserva por fondo de comercio y el módulo `Lsc_dividend_distribution`
cita la supresión. La consecuencia práctica es que los límites del reparto del art. 273 vigente son
tres y no cuatro: patrimonio neto ≥ capital (273.2, con las pérdidas de ejercicios anteriores y los
beneficios imputados al patrimonio neto), reservas disponibles ≥ gastos de investigación y desarrollo
(273.3) y la reserva legal del art. 274.1, que no vive en el art. 273 pero es una de «las atenciones
previstas por la ley». Un módulo que dotara la reserva del 5 % estaría aplicando una norma derogada
desde 2016.

### 3. El diez por ciento de la autocartera es el art. 509.1, de sociedades cotizadas: no entra

La instrucción citaba «límites del 10 %/20 %» para la autocartera. Verificado el texto fijado, en las
sociedades **no** cotizadas el único límite porcentual es el **20 por ciento**: art. 145.1 («no excedan
del veinte por ciento del capital social», `:1557`) y art. 146.2 («no podrá ser superior al veinte por
ciento», `:1575`). El **10 por ciento** es el art. 509.1, dentro del título de las sociedades
cotizadas: «Salvo en los supuestos de libre adquisición de las propias acciones, en las sociedades
cotizadas el valor nominal de las acciones propias … no podrá ser superior al diez por ciento del
capital suscrito» (`:5119`, art. 509 «Límite máximo de la autocartera», `:5117`). El otro diez por
ciento que aparece en el mismo capítulo es el de las participaciones recíprocas (arts. 154 y 155,
`:1637` y `:1653`), que no es autocartera.

**Decisión.** Se modela el veinte por ciento del art. 146.2 y no el diez por ciento del art. 509.1, que
queda fuera por el ADR 013 §1 (sociedades cotizadas). Los otros diez por ciento de la LSC que sí entran
en la oleada están en otro sitio y se modelan allí: el tope de la participación en beneficios de la
sociedad limitada (art. 218.2, `:2307`) y la reserva legal del nuevo capital tras una reducción
(art. 326, `:3547`).

### 4. El art. 4 bis está suprimido, pero las reglas del art. 4.1 que lo acompañaban siguen vigentes

El art. 4 bis («Sociedades en régimen de formación sucesiva», `:179`) está **(Suprimido)** por el
art. 2.2 de la **Ley 18/2022** (`:181-183`). Sin embargo, el art. 4.1 conserva su párrafo segundo y su
letra c) (`:167-171`): «Mientras el capital de las sociedades de responsabilidad limitada no alcance
la cifra de tres mil euros» hay que destinar a la reserva legal «una cifra al menos igual al 20 por
ciento del beneficio hasta que dicha reserva junto con el capital social alcance el importe de tres
mil euros», y en la liquidación los socios responden solidariamente de «la diferencia entre el importe
de tres mil euros y la cifra del capital suscrito».

**Decisión.** Se modelan esas reglas del art. 4.1 (scope `LscSubMinimumCapitalRules`) y se cita el
art. 4 bis como suprimido. No se modela el régimen de formación sucesiva derogado —ni su límite
porcentual de capital, ni la obligación de destinar el 20 % del beneficio a la reserva legal con el
tope del 10 % del beneficio— porque ya no existe. La duda D-3 de `sociedades.json` (§3 del ADR 011)
tuvo la misma forma: el texto consolidado no ha sustituido el cuerpo del artículo, solo ha añadido o
suprimido apartados, y la lectura correcta es la del artículo vigente, no la de la instrucción.

### 5. Las fracciones de la mitad y de las dos terceras partes se comparan sin dividir

Los arts. 327 y 363.1.e) fijan umbrales como fracción del capital («las dos terceras partes de la
cifra del capital», `:3551`; «una cantidad inferior a la mitad del capital social», `:3899`). El
ADR 003 §3.c.3 prohíbe encadenar dos operaciones sobre `money` cuando el texto describe una sola
magnitud, y §3.a exige comparar en `decimal` cuando hay una proporción.

**Decisión.** La comparación se hace en `decimal` multiplicando, nunca dividiendo:
`decimal of net_assets * 3.0 < decimal of share_capital * 2.0` para las dos terceras partes y
`decimal of net_assets * 2.0 < decimal of share_capital` para la mitad. Así el límite es exacto y no
depende de que 1/3 de una cifra con céntimos redondee a un lado o a otro. El umbral se publica además
en `money` con un **solo** redondeo (`share_capital * 2 / 3` calculado en `decimal` y convertido al
final), para que el llamador vea la cifra legal sin recalcularla. Los tests de frontera de la spec son
los cuatro puntos de siempre sobre ese umbral (`$0`, `u − 0,01`, `u`, `u + 0,01`) más los dos casos
exactos en que el patrimonio neto es justo la mitad o justo los dos tercios.

### 6. «Un ejercicio social» del art. 327 es un hecho del llamador; los cinco años del art. 146.1.a) sí se calculan

El art. 327 exige que «hubiere transcurrido un ejercicio social sin haberse recuperado el patrimonio
neto» (`:3551`). El texto fijado no define el ejercicio social, no dice desde qué fecha se cuenta y
`sources/` no tiene norma contable; el ADR 003 §4.2 ordena que lo que no está en `sources/` entre como
dato del llamador. El art. 146.1.a), en cambio, sí fija un plazo que se computa desde una fecha cierta
—«la duración de la autorización, que no podrá exceder de cinco años» (`:1565`)— y por tanto se
calcula.

**Decisión.** `LscMandatoryCapitalReduction` recibe `financial_year_elapsed_without_recovery` como
booleano documentado, no lo deriva de fechas. `LscOwnSharesAuthorisationDuration` calcula el fin de la
autorización con `Date.add_round_down of authorisation_date, 5 year` y compara con la fecha de la
adquisición —nunca con `+ 5 year`, que lanza `ambiguous date computation` si la fecha es un 29 de
febrero (ADR 003 §2.2)— y declara `boundary_dates` como clase de entrada obligatoria.

### 7. La retribución de administradores se publica como importe y como hecho; la calificación fiscal es de la Oleada 4B

El régimen de la LSC (arts. 217 a 219 y 249.4) decide **cuánto** puede percibir el administrador y
**con qué condición**, pero no si ese importe es gasto deducible. Esa segunda mitad está en la LIS:
art. 15.a) («Los que representen una retribución de los fondos propios», `sources/…/BOE-A-2014-12328.md:672`)
y art. 15.e), párrafo cuarto («Tampoco se entenderán comprendidos en esta letra e) las retribuciones a
los administradores por el desempeño de funciones de alta dirección, u otras funciones derivadas de un
contrato de carácter laboral con la entidad», `:690`). En el socio, el art. 17.2.e) LIRPF
(`sources/…/BOE-A-2006-20764.md:744`) califica la retribución de su condición de administrador como
rendimiento del trabajo, y el art. 25.1.a) LIRPF (`:996`) el dividendo como rendimiento del capital
mobiliario.

**Decisión.** Este fragmento publica los importes y los hechos —`office_is_gratuitous`,
`total_annual_remuneration`, `profit_sharing_amount`, `payable_executive_remuneration`— y **no** la
calificación fiscal. El consumidor es `W4-IS-03` (`LisNonDeductibleExpenses`), que ya tiene el campo
`is_high_management_director_remuneration` y la clase `OwnFundsRemuneration` en su enumeración de
gastos no deducibles: el Planner de la 4B dejó exactamente el hueco que este fragmento rellena. Lo que
el módulo aporta, sin ambigüedad, es (i) si el cargo es retribuido y qué máximo anual aprobó la junta,
(ii) qué parte de lo percibido corresponde a participación en beneficios —que es, por definición del
art. 218.2, una detracción de los beneficios repartibles— y (iii) qué parte se pagó por funciones
ejecutivas al margen del contrato del art. 249.4. **La calificación de esas cifras como retribución de
fondos propios (art. 15.a) LIS) o como gasto de alta dirección deducible (art. 15.e), párrafo cuarto) es
de `W4-IS-03`**, no de este Planner: la DGT la resuelve caso a caso y no hay consulta vinculante fijada
en `sources/`, de modo que congelarla aquí sería modelar una fuente que el repo no tiene (AGENTS.md
§4).

### 8. «Beneficios repartibles entre los socios» del art. 218.2 es el máximo distribuible del art. 273.2

El art. 218.2 limita la participación del administrador de la sociedad limitada al «diez por ciento de
los beneficios repartibles entre los socios» (`:2307`) y el art. 218.3 ordena en la anónima cubrir «las
atenciones de la reserva legal y de la estatutaria» y reconocer «un dividendo del cuatro por ciento del
valor nominal de las acciones o el tipo más alto que los estatutos hayan establecido» (`:2309`). El
texto no define «beneficios repartibles».

**Decisión.** «Beneficios repartibles» es el máximo distribuible que resulta de aplicar el art. 273.2
—patrimonio neto no inferior al capital, pérdidas de ejercicios anteriores compensadas y beneficios
imputados al patrimonio neto excluidos—, que publica `LscDividendDistributionLimit.distributable_profit`
y que este módulo recibe como entrada `distributable_profit` (W4-LSC-03). No es el resultado contable:
llamarlo así permitiría repartir por la vía del art. 218 lo que el art. 273 prohíbe. El orden del
art. 218.3 se modela como cadena —reserva legal (art. 274.1, W4-LSC-02), reserva estatutaria, dividendo
preferente del 4 % o del tipo estatutario más alto— y la participación se detrae de lo que quede.

### 9. Del art. 249 solo entran los apartados 3 y 4

El art. 249 regula la delegación de facultades del consejo. Los apartados 1 (designación de consejeros
delegados) y 2 (mayoría de dos tercios y eficacia registral) son procedimiento y no fijan importe; el
apartado 3 exige contrato aprobado por el consejo para el consejero con funciones ejecutivas y el
apartado 4 contiene la regla calculable: «El consejero no podrá percibir retribución alguna por el
desempeño de funciones ejecutivas cuyas cantidades o conceptos no estén previstos en ese contrato»
(`:2621`).

**Decisión.** Se modelan los apartados 3 y 4 en `LscExecutiveDirectorContract` y se excluyen los
apartados 1 y 2. La regla del apartado 4 se cifra en dos salidas: la retribución percibible
(`payable_executive_remuneration`, acotada por lo previsto en el contrato) y la no contractual
(`non_contractual_remuneration`).

### 10. No hay redacción con efectos posteriores a 2026 en los artículos del alcance

Se ha revisado todo el texto fijado: la LSC de `sources/` **no contiene ninguna mención a 2027 ni a
2028** (`grep -n "2027\|2028"` sobre los 6.589 renglones: cero resultados), de modo que no hace falta
la instantánea `pre2027/` que `sources/README.md` prevé para las reformas con efectos diferidos. Las
notas «Téngase en cuenta» del alcance o están ya incorporadas al cuerpo (art. 273.4, suprimido con
efectos de 2016, §2) o remiten a la disposición transitoria de la Ley 18/2022 para las sociedades que
hubieran estado en formación sucesiva (art. 4 bis, §4), que no crea ninguna regla de cálculo nueva.

### 11. La reserva indisponible del art. 148.c) no es la del art. 142.2

Los dos preceptos mandan dotar una reserva «equivalente» al importe computado en el activo, pero solo
el art. 148.c) la califica de **indisponible**: «Se establecerá en el patrimonio neto una reserva
indisponible equivalente al importe de las participaciones o acciones de la sociedad dominante
computado en el activo. Esta reserva deberá mantenerse en tanto las participaciones o acciones no sean
enajenadas» (`:1595`). El art. 142.2, que es el que se aplica a las participaciones propias de la
sociedad limitada, dice solo «una reserva equivalente al importe de las participaciones o acciones
adquiridas, computado en el activo» (`:1531`), sin el adjetivo y sin plazo.

**Decisión.** Se modela la reserva del art. 148.c) en `LscOwnSharesIndisposableReserve`, incluida la
condición de mantenimiento mientras no se enajenen. La del art. 142.2 se cita y **no** se califica de
indisponible: no es el mismo instituto y su efecto sobre el reparto del art. 273.2 no es automático.
Si el Integrador quiere una sola cifra de reservas indisponibles para el llamador, la suma de las dos
es una decisión suya y debe documentarse antes de usarla como tal.

### 12. Las magnitudes contables son datos del llamador

El resultado del ejercicio, el patrimonio neto, las reservas y los gastos de investigación y
desarrollo del activo no se calculan aquí: el **Código de Comercio** y el **Plan General de
Contabilidad** no están fijados en `sources/`, y el ADR 003 §4.2 prohíbe modelar lo que no está en la
fuente. Lo que sí se calcula —y por eso está en la spec— son las **definiciones** que el propio texto
de la LSC da de esas magnitudes cuando difieren de la contable: el patrimonio neto del art. 146.1.b),
párrafo segundo, con sus dos minoraciones (beneficios imputados directamente) y sus dos incrementos
(capital suscrito no exigido y nominal y primas registrados como pasivo), que el módulo compone en
`net_assets_for_acquisition` en vez de recibirlo ya calculado.

## Dudas y su resolución

| Id | Artículo | Duda | Severidad | Resolución |
| :--- | :--- | :--- | :--- | :--- |
| D-1 | 145 y 146 frente a 509.1 | La instrucción pedía «límites del 10 %/20 %» de autocartera; el 10 % es el art. 509.1, de sociedades cotizadas | media | §3: se modela el 20 % del art. 146.2; el 10 % queda fuera por el ADR 013 §1 |
| D-2 | 273.4 | La instrucción pedía la reserva por fondo de comercio «si está en el texto vigente»; está suprimida desde 2016 | media | §2: no se modela y el módulo cita la supresión |
| D-3 | 4.1 y 4 bis | El art. 4 bis está suprimido, pero el art. 4.1 conserva el régimen del capital inferior a 3.000 € | media | §4: se modelan las reglas vigentes del art. 4.1 |
| D-4 | 327 | «Un ejercicio social sin haberse recuperado» no dice desde cuándo se cuenta ni con qué calendario | baja | §6: hecho booleano del llamador (ADR 003 §4.2), con el contrato documentado |
| D-5 | 148.c) y 142.2 | Las dos reservas son «equivalentes», pero solo la del art. 148.c) es indisponible | baja | §11: se modela la del 148.c); la del 142.2 se cita sin calificarla |

Ninguna duda queda con `needs_adr: true` y ninguna con severidad `alta`, ni en el fragmento ni en los
cierres de los ocho tickets.

## Consecuencias

- **Ocho módulos, archivos disjuntos, una sola tanda paralela.** `W4-LSC-01` a `W4-LSC-08` no comparten
  ningún fichero. Los encadenamientos entre tickets (arts. 274 → 273.2 → 218.2) se resuelven como
  `input` con el nombre del glosario y los cierra el llamador, no con `> Using` de otro módulo de la
  misma tanda (CATALA_1X_SPEC §7).
- **La `catala-metadata` está congelada** con huella
  `65d9b2b41fc2f7dfc38a3b61f8b7c33acdbbf5405b5c01c9d0fe6e170966200b` y typechea con Catala 1.3.2. No
  declara ningún tipo de `src/core/fiscal_types.catala_en.md` ni de `Fiscal_math`: usa `money`,
  `decimal`, `integer`, `boolean` y `date` nativos y no necesita `> Using` más allá de `Fiscal_types`
  por coherencia con el resto de los módulos.
- **Sin colisiones con `docs/SYMBOLS_INDEX.md`:** ningún `Lsc*` ni ninguno de los identificadores
  propuestos (`legal_reserve_endowment`, `distributable_profit`, `indisposable_reserve_amount`) aparece hoy en el índice; el
  término `share_capital` es nuevo en el vocabulario de Quod y se propone en
  `docs/glossary_proposals/W4-LSC.md`.
- **`engine/total_burden.py` no cambia:** la 4D es `parametrico` hasta que la oleada cierre la Wave
  Gate (ADR 013, consecuencias).
- **Deuda documental abierta, fuera de este ADR:** las magnitudes contables del §12 seguirán siendo
  datos del llamador mientras el Código de Comercio y el PGC no estén fijados en `sources/`. Si se
  fijan, el primer módulo a revisar es `Lsc_minimum_capital`, que es el que más depende del capital
  social del balance.
