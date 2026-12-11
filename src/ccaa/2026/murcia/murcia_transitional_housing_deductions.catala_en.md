> Module Murcia_transitional_housing_deductions
> Using Fiscal_types

# W2-MU-03 — Régimen transitorio de la deducción autonómica por inversión en vivienda habitual

Capa autonómica de Murcia (texto refundido de las disposiciones legales vigentes en la Región de
Murcia en materia de tributos cedidos, en la redacción fijada en
`sources/ccaa/2026/murcia/BOE-A-2011-10542.md`): el régimen transitorio que mantiene viva la
deducción por inversión en vivienda habitual que la Comunidad aplicó entre 1998 y 2012. El módulo
implementa la deducción del 2 / 3 por 100 del apartado 1 de la disposición transitoria —para quien ya
dedujo por vivienda en 1998, 1999 o 2000— y el tramo autonómico del apartado 4 —para quien invirtió
antes del 1 de enero de 2013—, este último por remisión a la redacción del art. 78 de la LIRPF
vigente a 31 de diciembre de 2012.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` del `sources/MANIFEST.json`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`,
líneas 1876 a 1911) y de `sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md` (instantánea
`LIRPF_35_2006_PRE2013`, art. 68.1 en las líneas 1852 a 1880 y art. 78 en las 2157 a 2172). Las seis
notas `<small>` de consolidación —el art. 55.18 de la Ley 3/2025, la anterior denominación, el art.
1.6 de la Ley 14/2013 y la disposición final 1 de la Ley 14/2012, más las dos del art. 78 de la
LIRPF— se transcriben sin el `>` inicial del BOE y no son directivas de módulo.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El 3 por 100 sustituye al 2 por 100, no se suma.** El apartado 1 fija «una deducción del 2%» y
   añade que «Esta deducción será del 3% en el caso de contribuyentes cuya base imponible general
   menos el mínimo personal y familiar sea inferior a 24.200 euros, siempre que la base imponible del
   ahorro no supere 1.800 euros»: es un tipo único que cambia de escalón, no dos deducciones
   acumulables, así que `coefficient` es un solo `decimal` y el producto con las cantidades
   satisfechas se hace una sola vez (ADR 003 §3.d).
2. **«Inferior a 24.200 euros» es `<` y «no supere 1.800 euros» es `<=`** (ADR 003 §1.1 y §1.2):
   24.199,99 euros de base tras el mínimo dan el 3 por 100 y 24.200,00 euros ya dan el 2 por 100;
   1.800,00 euros de base del ahorro todavía permiten el tipo incrementado y 1.800,01 ya no.
3. **La base imponible general menos el mínimo personal y familiar se mide en `money` y conserva su
   signo** (ADR 003 §4.1): es la resta literal del precepto y una base general negativa —arts. 48.a y
   50.3 LIRPF— sigue siendo inferior a 24.200 euros, así que no se recorta a `$0` por el camino. El
   mínimo personal y familiar entra como casilla [0519] ya calculada por el llamador (ADR 003 §4.2:
   nada que no esté en `sources/` se modela).
4. **El requisito de vivienda de nueva construcción es una condición del derecho, no una entrada
   numérica.** «Siempre que, en el primer caso, se trate de viviendas de nueva construcción» califica
   a la adquisición —el «primer caso» frente a la rehabilitación, que no lo exige—, y el llamador
   acredita el hecho. Como el contrato congelado recibe un solo booleano, el módulo lo exige para toda
   la deducción: sin vivienda de nueva construcción acreditada no hay derecho.
5. **El tramo autonómico del apartado 4 es el 7,5 por 100 del art. 78.2.a) LIRPF.** El texto fijado de
   Murcia no aprueba un porcentaje propio de ese tramo —la deducción del art. 1.Uno es propia, con
   requisitos de edad y de base imponible, y se aplica junto al tramo estatal—, así que rige el tipo
   subsidiario (ADR 006 §8). La base se acota en los 9.040 euros anuales del art. 68.1.1.º en su
   redacción de 2012.
6. **Ni el apartado 2 ni el 3 crean deducción propia.** El apartado 2 permite a quien dedujo entre
   2001 y 2012 aplicar la deducción del art. 1.Uno con los requisitos de ese precepto —incluido el de
   la edad—, y el apartado 3 solo enumera las leyes de cada ejercicio: ambos se remiten a W2-MU-02 y no
   se modelan aquí. Tampoco se modela el 10 por 100 del art. 78.2.b) LIRPF para las obras de adecuación
   por discapacidad, que el texto fijado de Murcia no recoge.

```catala-metadata
declaration scope MurciaTransitionalHousingDeduction:
  # Disposición transitoria única.1: los contribuyentes que aplicaron las deducciones
  # autonómicas por adquisición o rehabilitación de vivienda habitual de los ejercicios
  # 1998, 1999 y 2000 «podrán aplicar una deducción del 2% de las cantidades satisfechas en
  # el ejercicio», que «será del 3% en el caso de contribuyentes cuya base imponible
  # general menos el mínimo personal y familiar sea inferior a 24.200 euros, siempre que la
  # base imponible del ahorro no supere 1.800 euros».
  input housing_investment_amounts content money
  input general_tax_base content money
  input savings_tax_base content money
  # Casilla [0519] de la declaración: mínimo personal y familiar del contribuyente.
  input state_personal_and_family_allowance content money
  # Disposición transitoria única.1: «siempre que, en el primer caso, se trate de viviendas
  # de nueva construcción» (hecho acreditado del llamador).
  input new_construction_housing content boolean
  internal general_base_after_allowance content money
  internal increased_rate_applies content boolean
  internal coefficient content decimal
  output transitional_housing_deduction content money

declaration scope MurciaPre2013HousingDeduction:
  # Disposición transitoria única.4: «La aplicación del tramo autonómico de la deducción por
  # inversión en vivienda habitual para los contribuyentes que hubiesen invertido en ésta
  # con anterioridad a 1 de enero de 2013, se realizará en los términos y condiciones que
  # establezca la normativa estatal reguladora del régimen transitorio aplicable a la citada
  # deducción». El tramo autonómico es el del art. 78 de la LIRPF en la redacción vigente a
  # 31 de diciembre de 2012 (instantánea LIRPF_35_2006_PRE2013): «Si la Comunidad Autónoma
  # no hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de
  # aplicación los siguientes: a) Con carácter general el 7,5 por ciento». El texto fijado de
  # Murcia no aprueba un porcentaje del tramo: la deducción del art. 1.Uno es propia y tiene
  # otros requisitos, así que rige el tipo subsidiario del art. 78.2.a) (ADR 006 §8).
  input housing_investment_amounts content money
  # Art. 68.1.1.º LIRPF en la redacción vigente a 31 de diciembre de 2012: «La base máxima
  # de esta deducción será de 9.040 euros anuales».
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output pre2013_housing_deduction content money
```

## Texto literal — disposición transitoria, apartados 1 a 4

###### Disposición transitoria primera. Deducciones autonómicas en el Impuesto sobre la Renta de las Personas Físicas.

1\. Los contribuyentes que aplicaron las deducciones autonómicas en el Impuesto sobre la Renta de las Personas Físicas, por adquisición o rehabilitación de vivienda habitual, establecidas para el ejercicio 1998 por la Ley 13/1997, de 23 de diciembre, de Medidas Fiscales, Presupuestarias y Administrativas, para el ejercicio 1999 por la Ley 11/1998, de 28 de diciembre, de Medidas Financieras, Administrativas y de Función Pública Regional, y para el ejercicio 2000 por la Ley 9/1999, de 27 de diciembre, de Medidas Tributarias y de Modificación de diversas leyes regionales en materia de tasas, puertos, educación, juego y apuestas y construcción y explotación de infraestructuras, podrán aplicar una deducción del 2% de las cantidades satisfechas en el ejercicio por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir vivienda habitual del contribuyente, en el territorio de la Región de Murcia, siempre que, en el primer caso, se trate de viviendas de nueva construcción. Esta deducción será del 3% en el caso de contribuyentes cuya base imponible general menos el mínimo personal y familiar sea inferior a 24.200 euros, siempre que la base imponible del ahorro no supere 1.800 euros. En ambos casos deberán concurrir el resto de requisitos regulados en el artículo 1, uno, de la citada Ley 9/1999, de 27 de diciembre.

2\. Los contribuyentes que en ejercicios anteriores, de acuerdo con la normativa vigente en la fecha de devengo que se relaciona en el punto 3, se aplicaron las deducciones autonómicas en el Impuesto sobre la Renta de las Personas Físicas, por inversión en vivienda habitual para jóvenes con residencia en la Comunidad Autónoma de la Región de Murcia, podrán aplicar la deducción establecida en el artículo 1.uno del texto refundido de las Disposiciones Legales vigentes en la Región de Murcia en materia de Tributos Cedidos aprobado mediante Decreto Legislativo 1/2010, de 5 de noviembre, siempre que se cumplan los requisitos establecidos en dicho precepto en el ejercicio en que se pretenda aplicar.

3\. La normativa a que se refiere el punto 2 anterior es la siguiente:

a) Para el año 2001, la Ley 7/2000, de 29 de diciembre, de Medidas Tributarias y en materia de Juego, Apuestas y Función Publica.

b) Para el año 2002, la Ley 7/2001, de 20 diciembre, de Medidas Fiscales en Materia de Tributos Cedidos y Tasas.

c) Para el año 2003, la Ley 15/2002, de 23 de diciembre, de Medidas Tributarias en materia de Tributos Cedidos y Tasas Regionales.

d) Para el año 2005, la Ley 8/2004, de 28 de diciembre, de medidas administrativas, tributarias, de tasas y de Función Pública.

e) Para el año 2006, la Ley 9/2005, de 29 de diciembre, de Medidas Tributarias en materia de Tributos Cedidos y Tributos Propios año 2006.

f) Para el año 2007, la Ley 12/2006, de 27 de diciembre, de Medidas Fiscales, Administrativas y de Orden Social para el año 2007.

g) Para los años 2008 y 2009, la Ley 11/2007, de 27 de diciembre, de Medidas Tributarias en materia de Tributos Cedidos y Tributos Propios, año 2008.

h) Para el año 2010, la Ley 13/2009, de 23 de diciembre, de medidas en materia de tributos cedidos, tributos propios y medidas administrativas.

i) Para el año 2011, la Ley 4/2010, de 27 de diciembre, de Presupuestos Generales de la Comunidad Autónoma de la Región de Murcia para el ejercicio 2011.

4\. La aplicación del tramo autonómico de la deducción por inversión en vivienda habitual para los contribuyentes que hubiesen invertido en ésta con anterioridad a 1 de enero de 2013, se realizará en los términos y condiciones que establezca la normativa estatal reguladora del régimen transitorio aplicable a la citada deducción.

<small>Se numera por el art. 55.18 de la Ley 3/2025, de 23 de julio. [Ref. BOE-A-2025-16147](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-16147)</small>

<small>Su anterior denominación era Disposición transitoria única.</small>

<small>Se modifica el apartado 2 por el art. 1.6 de la Ley 14/2013, de 26 de diciembre. [Ref. BOE-A-2014-752](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-752).</small>

<small>Se modifica por la disposición final 1 de la Ley 14/2012, de 27 de diciembre. [Ref. BOE-A-2013-1927](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-1927).</small>

## Implementación — deducción del 2 / 3 por 100 de los ejercicios 1998 a 2000

```catala
scope MurciaTransitionalHousingDeduction:
  # Disposición transitoria única.1: «cuya base imponible general menos el mínimo personal y
  # familiar sea inferior a 24.200 euros». Es la resta literal del precepto y se mide en `money`; el
  # signo se conserva porque una base imponible general negativa (arts. 48.a y 50.3 LIRPF) sigue
  # cumpliendo el umbral (ADR 003 §4.1 y §4.2).
  definition general_base_after_allowance equals
    general_tax_base - state_personal_and_family_allowance

  # Disposición transitoria única.1: «sea inferior a 24.200 euros» es `<` y «la base imponible del
  # ahorro no supere 1.800 euros» es `<=` (ADR 003 §1.1 y §1.2). Las dos condiciones son
  # acumulativas: el tipo incrementado exige las dos a la vez.
  definition increased_rate_applies equals
    general_base_after_allowance < $24,200.00 and savings_tax_base <= $1,800.00

  # Disposición transitoria única.1: «una deducción del 2%», que «será del 3%» en el supuesto del
  # párrafo anterior. Un solo tipo vigente cada vez; no se acumulan.
  definition coefficient equals
    if increased_rate_applies then 3% else 2%

  # Disposición transitoria única.1: sin vivienda de nueva construcción acreditada —«siempre que, en
  # el primer caso, se trate de viviendas de nueva construcción»— no hay deducción. El resto de los
  # requisitos del art. 1.Uno de la Ley 9/1999 es precondición del llamador y no se modela.
  label no_right_to_transitional_housing_deduction
  definition transitional_housing_deduction equals $0

  # Disposición transitoria única.1: con el hecho acreditado, la deducción es el tipo por las
  # cantidades satisfechas en el ejercicio. El producto se hace en `decimal` y la conversión a
  # `money` es única (ADR 003 §3.d); el importe se acota después en `$0` porque toda deducción en
  # cuota es una minoración y no puede ser negativa si la cantidad satisfecha entra fuera de dominio
  # (ADR 003 §4.1).
  label transitional_housing_deduction
  exception no_right_to_transitional_housing_deduction
  definition transitional_housing_deduction
  under condition new_construction_housing
  consequence equals
    Money.max of $0,
      ($1.00 * (coefficient * decimal of housing_investment_amounts))
```

## Texto literal — art. 68.1 de la LIRPF, redacción vigente a 31 de diciembre de 2012

###### Artículo 68. Deducciones.

1\. Deducción por inversión en vivienda habitual.

1.º Los contribuyentes podrán deducirse el 7,5 por ciento de las cantidades satisfechas en el período de que se trate por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir la residencia habitual del contribuyente. A estos efectos, la rehabilitación deberá cumplir las condiciones que se establezcan reglamentariamente.

La base máxima de esta deducción será de 9.040 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

También podrán aplicar esta deducción por las cantidades que se depositen en entidades de crédito, en cuentas que cumplan los requisitos de formalización y disposición que se establezcan reglamentariamente, y siempre que se destinen a la primera adquisición o rehabilitación de la vivienda habitual, con el límite, conjuntamente con el previsto en el párrafo anterior, de 9.040 euros anuales. En los supuestos de nulidad matrimonial, divorcio o separación judicial, el contribuyente podrá seguir practicando esta deducción, en los términos que reglamentariamente se establezcan, por las cantidades satisfechas en el período impositivo para la adquisición de la que fue durante la vigencia del matrimonio su vivienda habitual, siempre que continúe teniendo esta condición para los hijos comunes y el progenitor en cuya compañía queden.

2.º Cuando se adquiera una vivienda habitual habiendo disfrutado de la deducción por adquisición de otras viviendas habituales anteriores, no se podrá practicar deducción por la adquisición o rehabilitación de la nueva en tanto las cantidades invertidas en la misma no superen las invertidas en las anteriores, en la medida en que hubiesen sido objeto de deducción.

Cuando la enajenación de una vivienda habitual hubiera generado una ganancia patrimonial exenta por reinversión, la base de deducción por la adquisición o rehabilitación de la nueva se minorará en el importe de la ganancia patrimonial a la que se aplique la exención por reinversión. En este caso, no se podrá practicar deducción por la adquisición de la nueva mientras las cantidades invertidas en la misma no superen tanto el precio de la anterior, en la medida en que haya sido objeto de deducción, como la ganancia patrimonial exenta por reinversión.

3.º Se entenderá por vivienda habitual aquella en la que el contribuyente resida durante un plazo continuado de tres años. No obstante, se entenderá que la vivienda tuvo aquel carácter cuando, a pesar de no haber transcurrido dicho plazo, se produzca el fallecimiento del contribuyente o concurran circunstancias que necesariamente exijan el cambio de vivienda, tales como separación matrimonial, traslado laboral, obtención de primer empleo o de empleo más ventajoso u otras análogas.

4.º También podrán aplicar la deducción por inversión en vivienda habitual los contribuyentes que efectúen obras e instalaciones de adecuación en la misma, incluidos los elementos comunes del edificio y los que sirvan de paso necesario entre la finca y la vía pública, con las siguientes especialidades:

a) Las obras e instalaciones de adecuación deberán ser certificadas por la Administración competente como necesarias para la accesibilidad y comunicación sensorial que facilite el desenvolvimiento digno y adecuado de las personas con discapacidad, en los términos que se establezcan reglamentariamente.

b) Darán derecho a deducción las obras e instalaciones de adecuación que deban efectuarse en la vivienda habitual del contribuyente, por razón de la discapacidad del propio contribuyente o de su cónyuge o un pariente, en línea directa o colateral, consanguínea o por afinidad, hasta el tercer grado inclusive, que conviva con él.

c) La vivienda debe estar ocupada por cualquiera de las personas a que se refiere el párrafo anterior a título de propietario, arrendatario, subarrendatario o usufructuario.

d) La base máxima de esta deducción, independientemente de la fijada en el número 1.º anterior, será de 12.080 euros anuales.

e) El porcentaje de deducción será el 10 por ciento.

f) Se entenderá como circunstancia que necesariamente exige el cambio de vivienda cuando la anterior resulte inadecuada en razón a la discapacidad.

## Texto literal — art. 78 de la LIRPF, redacción vigente a 31 de diciembre de 2012

###### Artículo 78. Tramo autonómico de la deducción por inversión en vivienda habitual.

1\. El tramo autonómico de la deducción por inversión en vivienda habitual regulada en el artículo 68.1 de esta Ley será el resultado de aplicar a la base de la deducción, de acuerdo con los requisitos y circunstancias previstas en el mismo, los porcentajes que, conforme a lo dispuesto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

2\. Si la Comunidad Autónoma no hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de aplicación los siguientes:

a) Con carácter general el 7,5 por ciento.

b) Cuando se trate de obras de adecuación de la vivienda habitual por personas con discapacidad a que se refiere el número 4.º del artículo 68.1 de esta Ley, el porcentaje será el 10 por ciento.

<small>Se modifica por la disposición final 2.13 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

<small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## Implementación — tramo autonómico de las inversiones anteriores a 1 de enero de 2013

```catala
scope MurciaPre2013HousingDeduction:
  # Art. 68.1.1.º LIRPF a 31-12-2012: «La base máxima de esta deducción será de 9.040 euros
  # anuales». Es una cota de la BASE —como en el art. 68.1 estatal—, no del importe deducible, y por
  # eso el campo se llama `maximum_deduction_base` (ADR 003 §3.b).
  definition maximum_deduction_base equals $9,040.00

  # Art. 78.2.a) LIRPF a 31-12-2012: «Con carácter general el 7,5 por ciento», que es el tipo
  # subsidiario porque el texto fijado de Murcia no aprueba un porcentaje propio del tramo (ADR 006
  # §8), y disposición transitoria única.4, que remite el tramo a la normativa estatal.
  definition coefficient equals 7.5%

  # Disposición transitoria única.4 y arts. 78.2.a) y 68.1.1.º LIRPF a 31-12-2012: el tipo se aplica
  # a las cantidades satisfechas, ya acotadas por la base máxima. La cadena va en `decimal` con una
  # sola conversión a `money` (ADR 003 §3.d) y el importe se acota en `$0` (ADR 003 §4.1).
  definition pre2013_housing_deduction equals
    Money.max of $0,
      ($1.00
       * (coefficient
          * decimal of (Money.min of housing_investment_amounts, maximum_deduction_base)))
```
