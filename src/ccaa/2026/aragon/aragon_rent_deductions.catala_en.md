> Module Aragon_rent_deductions
> Using Fiscal_types

# W2-AR-09 — Deducciones por arrendamiento de vivienda habitual tras dación en pago y por arrendamiento de vivienda social

Las dos deducciones de la cuota íntegra autonómica aragonesa que recaen sobre el arrendamiento: la
del art. 110-12, para el arrendatario de la vivienda habitual entregada en pago de la deuda
hipotecaria cuando se ha firmado un contrato de arrendamiento con opción de compra de esa misma
vivienda (art. 121-10 del propio Texto Refundido), y la del art. 110-13, para el arrendador que pone
una o más viviendas a disposición del Plan de Vivienda Social de Aragón.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma
`CCAA_ARAGON` del `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`,
SHA-256 `9b58257aa8c16997d73fd3d9b6c0e0c52389879af2233727945a702e3e80e5a0`), líneas 412 a 439 y 775
a 792, y del art. 23 de la LIRPF en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (norma
`LIRPF_35_2006`, commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
`37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`), líneas 874 a 973. Las notas
`<small>` de consolidación de los tres artículos del Texto Refundido y del art. 23 LIRPF se
excluyen como notas (`sources/README.md`): solo reproducen el historial de reformas, y la redacción
transcrita es la vigente en 2026. El fichero
fijado no contiene ninguna redacción con efectos 1 de enero de 2027 para estos preceptos —cero
coincidencias de «2027» en la norma aragonesa y en el bloque del art. 23 transcrito—, así que no hay
que excluir ninguna (`AGENTS.md` §5.10).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **El art. 110-12 se modela con sus dos únicos requisitos cuantitativos.** La vinculación al
   supuesto de dación en pago del art. 121-10 y el depósito de la fianza de la letra b) son hechos
   que acredita el llamador: la spec congelada no recibe ninguna entrada para ellos y el nombre de
   la entrada `rent_paid_after_dacion_en_pago` deja escrito el contrato (ADR 003 §4.2). El art.
   121-10 se transcribe al final del módulo porque el art. 110-12 lo invoca; sus bonificaciones son
   del Impuesto sobre Transmisiones Patrimoniales y no se modelan aquí.
2. **«No sea superior» es `<=` (ADR 003 §1.1).** Los 15.000 euros de la declaración individual y
   los 25.000 de la conjunta dan derecho en su valor exacto, y el céntimo de más lo retira.
3. **La base máxima de 4.800 euros es una cota de la base, no del importe deducible (art. 110-12.1).**
   El precepto dice «con una base máxima de deducción de 4.800 euros anuales», y la spec congelada
   llama al campo `maximum_deduction_base`: la deducción es `10 % × min(cantidades; 4.800)`, 480,00
   euros como máximo. La misma lectura que el art. 9.3 de la Ley 5/2021 en `Andalucia_housing_deductions`.
4. **El concepto de vivienda habitual del apartado 2 no entra como dato.** Remite a la normativa
   estatal vigente a 31 de diciembre de 2012, que no está en `sources/`; el llamador decide qué
   cantidades son de vivienda habitual y entrega ya la suma (ADR 003 §4.2).
5. **El reparto de la cuota del art. 110-13.2 es proporcional a la base, con la decisión del ADR 006
   §2.** El precepto no dice cómo se obtiene «la cuota íntegra autonómica que corresponda» a la parte
   de base de los arrendamientos: se aplica la proporción que esa base representa en la base
   liquidable general total sobre la cuota íntegra autonómica de la base general, el mismo reparto
   del art. 80.2 LIRPF (`Differential_deductions.InternationalDoubleTaxation`) y del techo del art.
   69.1 LIRPF (`base_scale_factor`), que no privilegia ninguna porción de la base. La fracción se
   acota en `[0, 1]` (ADR 003 §3.e.2) y no se redondea.
6. **Con base liquidable general cero o negativa la parte de base es nula, y el módulo no divide.**
   La proporción no existe (ADR 003 §3.e.4) y el art. 110-13.2 no puede atribuir cuota alguna a una
   base que no hay; una base negativa (arts. 48.a y 50.3 LIRPF) se conserva con su signo y tampoco
   crea parte de cuota.
7. **Un solo redondeo por deducción (ADR 003 §3.d.1).** En el art. 110-12 la base acotada se
   multiplica una vez por el 10 por 100. En el art. 110-13 la proporción y el 30 por 100 se componen
   en `decimal` y la conversión a `money` es única, tal como manda el ADR 006 §2: `deduction_base` es
   la base que nombra el art. 110-13.2 y se publica por trazabilidad, pero el importe final no se
   encadena a ella para no añadir un segundo redondeo.
8. **El art. 23.2 y 23.3 LIRPF los aplica el llamador.** `rental_general_taxable_base` llega ya
   reducida en los términos de esos dos apartados, que es lo que el art. 110-13.2 pide; el módulo
   recibe la parte de base y no reconstruye las reducciones, cuyos requisitos (índices de precios de
   referencia, zonas tensionadas, edades, gran tenedor) son datos de otro módulo.

## `catala-metadata` congelada por el Planner

Spec del ticket `W2-AR-09` de `docs/wave2_backlog/aragon.json`, pegada completa y sin cambios
(huella `f73089641a6337417dcfa5ded5a582574e4a91906df20073bcad2b33d4d50e0c`).

```catala-metadata
declaration scope AragonDacionEnPagoRentDeduction:
  # Art. 110-12.1: 10 % de las cantidades satisfechas por el arrendamiento de la vivienda
  # habitual en los supuestos de dación en pago del art. 121-10, con base máxima de 4.800 euros
  # anuales.
  input rent_paid_after_dacion_en_pago content money
  # Art. 110-12.1.a): suma de las bases imponibles general y del ahorro (15.000 euros en
  # individual y 25.000 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction_base content money
  internal eligible_base content money
  output dacion_en_pago_rent_deduction content money

declaration scope AragonSocialHousingRentDeduction:
  # Art. 110-13.2: base de la deducción, «la cuota íntegra autonómica que corresponda a la base
  # liquidable general derivada de los rendimientos netos de capital inmobiliario […] de dichas
  # viviendas». La cuota y la base liquidable general vienen de W2-AR-01 y W1-14; la parte de
  # base de los arrendamientos la aporta el llamador.
  input regional_general_gross_tax content money
  input general_taxable_base content money
  input rental_general_taxable_base content money
  internal rental_share content decimal
  internal coefficient content decimal
  internal deduction_base content money
  output social_housing_rent_deduction content money
```

## `AragonDacionEnPagoRentDeduction` — artículo 110-12

```catala
scope AragonDacionEnPagoRentDeduction:
  # Art. 110-12.1.a): «Que la suma de la base imponible general y de la base imponible del ahorro no
  # sea superior a la cuantía de 15.000 euros en el supuesto de declaración individual o de 25.000
  # euros en el supuesto de declaración conjunta». «No sea superior» es `<=` (ADR 003 §1.1): los dos
  # umbrales dan derecho en su valor exacto. Una base imponible general negativa se conserva con su
  # signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma baja y el límite se cumple igual.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $15,000.00
    else (general_tax_base + savings_tax_base) <= $25,000.00

  # Art. 110-12.1: «los arrendatarios podrán deducirse el 10 por 100 de las cantidades satisfechas
  # durante el ejercicio correspondiente, por el arrendamiento de la vivienda habitual».
  definition coefficient equals 10%

  # Art. 110-12.1: «con una base máxima de deducción de 4.800 euros anuales». Es una cota de la base
  # —la deducción máxima resultante es 480,00 euros—, no un límite del importe deducible (nota 3).
  definition maximum_deduction_base equals $4,800.00

  # Art. 110-12.1: la base de la deducción son «las cantidades satisfechas durante el ejercicio»
  # acotadas por la base máxima. El suelo en `$0` cubre una cantidad satisfecha negativa, dato fuera
  # de dominio del llamador que no puede producir una deducción negativa (ADR 003 §4.1, regla de las
  # deducciones en cuota).
  definition eligible_base equals
    Money.max of $0,
      (Money.min of rent_paid_after_dacion_en_pago, maximum_deduction_base)

  # Art. 110-12.1: con la suma de las bases por encima de la cuantía de la letra a) no hay deducción.
  label no_right_to_dacion_en_pago_rent_deduction_art_110_12
  definition dacion_en_pago_rent_deduction equals $0

  # Art. 110-12.1 con el límite de renta ya cumplido: un solo producto sobre la base acotada y, por
  # tanto, un solo redondeo (ADR 003 §3.c.1 y §3.d.1).
  label dacion_en_pago_rent_deduction_art_110_12
  exception no_right_to_dacion_en_pago_rent_deduction_art_110_12
  definition dacion_en_pago_rent_deduction
  under condition income_limit_met
  consequence equals eligible_base * coefficient
```

### Artículo 110-12 del Texto Refundido aragonés

###### Artículo 110-12. Deducción de la cuota íntegra autonómica por arrendamiento de vivienda habitual vinculado a determinadas operaciones de dación en pago.

1\. En los supuestos de arrendamiento vinculados a determinadas operaciones de dación en pago contemplados en el artículo 121-10 de este Texto Refundido, los arrendatarios podrán deducirse el 10 por 100 de las cantidades satisfechas durante el ejercicio correspondiente, por el arrendamiento de la vivienda habitual, con una base máxima de deducción de 4.800 euros anuales, siempre que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y de la base imponible del ahorro no sea superior a la cuantía de 15.000 euros en el supuesto de declaración individual o de 25.000 euros en el supuesto de declaración conjunta.

b) Que se haya formalizado el depósito de la fianza correspondiente al arrendamiento ante el órgano competente en materia de vivienda de la Comunidad Autónoma de Aragón, dentro del plazo establecido por la Ley 10/1992, de 4 de noviembre, de fianza en los arrendamientos urbanos y en determinados contratos de suministro, o norma vigente en cada momento.

2\. El concepto de vivienda habitual será el fijado por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

## `AragonSocialHousingRentDeduction` — artículo 110-13

```catala
scope AragonSocialHousingRentDeduction:
  # Art. 110-13.2: la parte de la cuota íntegra autonómica que «corresponde» a la base liquidable
  # general de los arrendamientos se obtiene por reparto proporcional —base liquidable general de los
  # arrendamientos ÷ base liquidable general total—, la lectura que fija el ADR 006 §2 (ADR 003
  # §3.e.5). La fracción se acota en `[0, 1]` (ADR 003 §3.e.2) y se arrastra sin redondear, porque es
  # un coeficiente de reparto interno (ADR 003 §3.d.3). Con base liquidable general cero o negativa
  # la proporción no existe y la parte de base es nula: `0.0`, sin dividir (ADR 003 §3.e.4).
  definition rental_share equals
    if general_taxable_base <= $0 then 0.0
    else
      Decimal.min of 1.0,
        (Decimal.max of 0.0,
          ((decimal of rental_general_taxable_base) / (decimal of general_taxable_base)))

  # Art. 110-13.1: «podrá aplicarse una deducción del 30 por 100 en la cuota íntegra autonómica».
  definition coefficient equals 30%

  # Art. 110-13.2: «La base de la deducción será la cuota íntegra autonómica que corresponda a la base
  # liquidable general derivada de los rendimientos netos de capital inmobiliario […] de dichas
  # viviendas». Es un importe que la ley nombra y no un paso intermedio (ADR 003 §3.c.2): se calcula
  # con un solo redondeo.
  definition deduction_base equals
    $1.00 * ((decimal of regional_general_gross_tax) * rental_share)

  # Art. 110-13.1 y 13.2: el 30 por 100 sobre esa base. La proporción y el porcentaje se componen en
  # `decimal` y la conversión a `money` es única (ADR 006 §2; ADR 003 §3.c.1 y §3.d.1): el importe no
  # se encadena a `deduction_base`, que tiene su propio redondeo al ser un importe legal nombrado por
  # el precepto. El suelo en `0.0` cubre una cuota íntegra negativa del llamador, dato fuera de
  # dominio que no puede producir una deducción negativa (ADR 003 §4.1).
  definition social_housing_rent_deduction equals
    $1.00 * (Decimal.max of (0.0,
               ((decimal of regional_general_gross_tax)
                * rental_share
                * coefficient)))
```

### Artículo 110-13 del Texto Refundido aragonés

###### Artículo 110-13. Deducción de la cuota íntegra autonómica por arrendamiento de vivienda social.

1\. Cuando el contribuyente haya puesto una o más viviendas a disposición de la Administración de la Comunidad Autónoma de Aragón, o de alguna de las entidades a las que se atribuya la gestión del Plan de Vivienda Social de Aragón, podrá aplicarse una deducción del 30 por 100 en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas.

2\. La base de la deducción será la cuota íntegra autonómica que corresponda a la base liquidable general derivada de los rendimientos netos de capital inmobiliario, reducidos en los términos previstos en los apartados 2 y 3 del artículo 23 de la ley reguladora del impuesto, correspondientes a dichas viviendas.

## Artículo 121-10 del Texto Refundido aragonés (supuesto al que remite el art. 110-12.1)

El precepto no se modela —sus bonificaciones recaen sobre la cuota tributaria del Impuesto sobre
Transmisiones Patrimoniales y Actos Jurídicos Documentados—, pero se transcribe porque es el supuesto
de hecho al que el art. 110-12.1 remite y el llamador acredita sus tres elementos: la adjudicación de
la vivienda habitual en pago de la totalidad de la deuda pendiente, la hipoteca previa sobre la
citada vivienda y el contrato de arrendamiento con opción de compra formalizado entre las partes
(nota 1).

###### Artículo 121-10. Bonificaciones de la cuota tributaria en la dación en pago de la vivienda habitual.

En el caso de la adjudicación de la vivienda habitual en pago de la totalidad de la deuda pendiente del préstamo o crédito garantizados mediante hipoteca de la citada vivienda y siempre que, además, se formalice entre las partes un contrato de arrendamiento con opción de compra de la misma vivienda, los beneficios fiscales serán:

a) La dación en pago de la vivienda habitual tendrá una bonificación del 100 por 100 de la cuota tributaria por el concepto de «transmisiones patrimoniales onerosas».

b) La constitución de la opción de compra documentada en los contratos de arrendamiento a que se refiere el apartado anterior tendrá, asimismo, una bonificación del 100 por 100 de la cuota tributaria por el concepto de «transmisiones patrimoniales onerosas».

c) La ejecución de la opción de compra a que se refieren los apartados anteriores tendrá, asimismo, una bonificación del 100 por 100 de la cuota tributaria por el concepto de «transmisiones patrimoniales onerosas.

## Artículo 23 de la LIRPF (remisión del art. 110-13.2)

Los apartados 2 y 3 son los que el art. 110-13.2 invoca al pedir los «rendimientos netos de capital
inmobiliario, reducidos en los términos previstos en los apartados 2 y 3 del artículo 23 de la ley
reguladora del impuesto». El módulo no los reconstruye: `rental_general_taxable_base` llega ya
reducida y el llamador acredita las reducciones (nota 8).

###### Artículo 23. Gastos deducibles y reducciones.

1\. Para la determinación del rendimiento neto, se deducirán de los rendimientos íntegros los gastos siguientes:

a) Todos los gastos necesarios para la obtención de los rendimientos. Se considerarán gastos necesarios para la obtención de los rendimientos, entre otros, los siguientes:

1.º Los intereses de los capitales ajenos invertidos en la adquisición o mejora del bien, derecho o facultad de uso y disfrute del que procedan los rendimientos, y demás gastos de financiación, así como los gastos de reparación y conservación del inmueble. El importe total a deducir por estos gastos no podrá exceder, para cada bien o derecho, de la cuantía de los rendimientos íntegros obtenidos. El exceso se podrá deducir en los cuatro años siguientes de acuerdo con lo señalado en este número 1.º

2.º Los tributos y recargos no estatales, así como las tasas y recargos estatales, cualquiera que sea su denominación, siempre que incidan sobre los rendimientos computados o sobre el bien o derecho productor de aquéllos y no tengan carácter sancionador.

3.º Los saldos de dudoso cobro en las condiciones que se establezcan reglamentariamente.

4.º Las cantidades devengadas por terceros como consecuencia de servicios personales.

b) Las cantidades destinadas a la amortización del inmueble y de los demás bienes cedidos con éste, siempre que respondan a su depreciación efectiva, en las condiciones que reglamentariamente se determinen. Tratándose de inmuebles, se entiende que la amortización cumple el requisito de efectividad si no excede del resultado de aplicar el 3 por ciento sobre el mayor de los siguientes valores: el coste de adquisición satisfecho o el valor catastral, sin incluir el valor del suelo.

En el supuesto de rendimientos derivados de la titularidad de un derecho o facultad de uso o disfrute, será igualmente deducible en concepto de depreciación, con el límite de los rendimientos íntegros, la parte proporcional del valor de adquisición satisfecho, en las condiciones que reglamentariamente se determinen.

2\. En los supuestos de arrendamiento de bienes inmuebles destinados a vivienda a que se refiere el apartado 1 del artículo 2 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, el rendimiento neto positivo calculado con arreglo a lo dispuesto en el apartado anterior se reducirá:

a) Cuando se hubiera formalizado por el mismo arrendador un nuevo contrato de arrendamiento y no tenga éste, en el momento de la celebración del contrato, la consideración de gran tenedor a que se refiere la letra k) del artículo 3 de la Ley 12/2023, de 24 de mayo, por el derecho a la vivienda:

1.º En el que la renta inicial se hubiera rebajado en más de un 5 por ciento en relación con la última renta del anterior contrato de arrendamiento de la misma vivienda, una vez aplicada, en su caso, la cláusula de actualización anual del contrato anterior:

a´) En un 100 por ciento cuando una vez finalizado el plazo mínimo de cinco años o la última de las prórrogas a que se refieren, respectivamente, los artículos 9 y 10 de la Ley 29/1994, de 24 de noviembre, se hubiera formalizado por el mismo arrendador un nuevo contrato de arrendamiento con el mismo arrendatario.

La misma reducción resultará de aplicación cuando el nuevo contrato de arrendamiento se hubiera celebrado con otro arrendatario, siempre que la citada renta inicial fuera inferior al límite máximo del precio aplicable conforme al sistema de índices de precios de referencia atendiendo a las condiciones y características de la vivienda arrendada y del edificio en que se ubique previsto en la disposición adicional segunda del Real Decreto-ley 7/2019, de 1 de marzo, de medidas urgentes en materia de vivienda y alquiler o valor aplicable, todo ello de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana.

b´) En un 95 por ciento, cuando no dándose el requisito previsto en el párrafo anterior, la vivienda esté situada en una zona de mercado residencial tensionado y el arrendatario tenga una edad comprendida entre 18 y 35 años.

c´) En un 90 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, la vivienda esté situada en una zona de mercado residencial tensionado.

d´) En un 85 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, el arrendatario tenga una edad comprendida entre 18 y 35 años.

e’) En un 70 por ciento, en los restantes casos no previstos en los párrafos anteriores.

A efectos de aplicar la reducción prevista en las letras b´) y d´) anteriores, cuando existan varios arrendatarios de una misma vivienda, esta reducción se aplicará sobre la parte del rendimiento neto que proporcionalmente corresponda a los arrendatarios que cumplan el requisito de edad referido.

2.º En el que la renta inicial no sea superior a la última renta del anterior contrato de arrendamiento de la misma vivienda, una vez aplicada, en su caso, la cláusula de actualización anual del contrato anterior, en un 50 por ciento.

3.º En el que la renta inicial se hubiera incrementado en relación con la última renta del anterior contrato de arrendamiento de la misma vivienda, una vez aplicada, en su caso, la cláusula de actualización anual del contrato anterior, se reducirá:

a´) En un 40 por ciento, cuando el citado incremento de la renta inicial sea igual o inferior al 5 por ciento.

b´) En un 30 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 5 por ciento pero igual o inferior al 10 por ciento.

c´) En un 25 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 10 por ciento pero igual o inferior al 15 por ciento.

d´) En un 20 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 15 por ciento pero igual o inferior al 20 por ciento.

e´) En un 15 por ciento, cuando el citado incremento de la citada renta inicial fuera superior al 20 por ciento.

b) Cuando el contribuyente hubiera alquilado por primera vez la vivienda y no tenga, en el momento de la celebración del contrato, la consideración de gran tenedor a que se refiere la letra k) del artículo 3 de la Ley 12/2023, de 24 de mayo, por el derecho a la vivienda:

1.º En un 100 por ciento, cuando la citada renta inicial fuera inferior al límite máximo del precio aplicable conforme al sistema de índices de precios de referencia señalado anteriormente, o valor aplicable de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana.

2.º En un 95 por ciento, cuando no dándose el requisito previsto en el párrafo anterior, la vivienda esté situada en una zona de mercado residencial tensionado y el arrendatario tenga una edad comprendida entre 18 y 35 años.

3.º En un 90 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, la vivienda esté situada en una zona de mercado residencial tensionado.

4.º En un 85 por ciento, cuando no dándose los requisitos previstos en los párrafos anteriores, el arrendatario tenga una edad comprendida entre 18 y 35 años.

A efectos de aplicar la reducción prevista en los números 2.º y 4.º anteriores, cuando existan varios arrendatarios de una misma vivienda, esta reducción se aplicará sobre la parte del rendimiento neto que proporcionalmente corresponda a los arrendatarios que cumplan el requisito de edad referido.

5.º En un 50 por ciento, cuando la renta sea superior o igual al límite máximo del precio aplicable conforme al sistema de índices de precios de referencia señalado anteriormente o valor aplicable de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana.

c) En un 70 por ciento cuando el arrendatario sea una Administración Pública o entidad sin fines lucrativos a las que sea de aplicación el régimen especial regulado en el título II de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, que destine la vivienda al alquiler social con una renta mensual inferior a la establecida en el programa de ayudas al alquiler del plan estatal de vivienda, o al alojamiento de personas en situación de vulnerabilidad económica a que se refiere la Ley 19/2021, de 20 de diciembre, por la que se establece el ingreso mínimo vital, o cuando la vivienda esté acogida a algún programa público de vivienda o calificación en virtud del cual la Administración competente establezca una limitación en la renta del alquiler.

d) En un 60 por ciento cuando la vivienda hubiera sido objeto de una actuación de rehabilitación en los términos previstos en el apartado 1 del artículo 41 del Reglamento del Impuesto que hubiera finalizado en los dos años anteriores a la fecha de la celebración del contrato de arrendamiento.

Los requisitos señalados en los párrafos anteriores deberán cumplirse en el momento de celebrar el contrato de arrendamiento, siendo la reducción aplicable durante la vigencia del contrato mientras se sigan cumpliendo los mismos. No obstante, la reducción será del 80 por ciento durante el periodo en que, de acuerdo con lo dispuesto en el apartado 1 del artículo 10 de la Ley de Arrendamientos Urbanos, se prorrogue tácitamente el contrato de arrendamiento de vivienda en los supuestos en que la renta inicial no exceda del límite máximo del precio aplicable conforme al sistema de índices de precios de referencia señalado anteriormente o valor aplicable de acuerdo con la metodología y los criterios establecidos por resolución del Ministerio de Vivienda y Agenda Urbana, en el momento de dicha prórroga, siempre que el arrendador no tenga la consideración de gran tenedor a que se refiere la letra k) del artículo 3 de la Ley 12/2023, de 24 de mayo, por el derecho a la vivienda.

En caso de cumplirse los requisitos para aplicar varias de las reducciones señaladas a un mismo rendimiento neto, le resultará de aplicación la reducción de mayor cuantía.

Estas reducciones sólo resultarán aplicables sobre los rendimientos netos positivos que hayan sido calculados por el contribuyente en una autoliquidación presentada antes de que se haya iniciado un procedimiento de verificación de datos, de comprobación limitada o de inspección que incluya en su objeto la comprobación de tales rendimientos.

En ningún caso resultarán de aplicación las reducciones respecto de la parte de los rendimientos netos positivos derivada de ingresos no incluidos o de gastos indebidamente deducidos en la autoliquidación del contribuyente y que se regularicen en alguno de los procedimientos citados en el párrafo anterior, incluso cuando esas circunstancias hayan sido declaradas o aceptadas por el contribuyente durante la tramitación del procedimiento. Tampoco resultarán de aplicación las reducciones en relación con aquellos contratos de arrendamiento que incumplan lo dispuesto en el apartado 6 del artículo 17 de la Ley de Arrendamientos Urbanos.

Las zonas de mercado residencial tensionado a las que podrá resultar de aplicación lo previsto en este apartado serán las recogidas en la resolución que, de acuerdo con lo dispuesto en la legislación estatal en materia de vivienda, apruebe el Ministerio de Vivienda y Agenda Urbana.

3\. Los rendimientos netos con un período de generación superior a dos años, así como los que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo, se reducirán en un 30 por ciento, cuando, en ambos casos, se imputen en un único período impositivo.

La cuantía del rendimiento neto a que se refiere este apartado sobre la que se aplicará la citada reducción no podrá superar el importe de 300.000 euros anuales.
