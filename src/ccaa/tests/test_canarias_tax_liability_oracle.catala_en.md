> Using Canarias_tax_liability

# Tests (Oracle) — W2-CA-18 Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica de los arts. 73 y 77

Oracle ciego del ticket `W2-CA-18` (arts. 56.3, 73 y 77 LIRPF, con los arts. 14 quater, 18 y 18 quater
del Texto Refundido de las disposiciones legales de la Comunidad Autónoma de Canarias en materia de
tributos cedidos por el Estado, aprobado por el Decreto Legislativo 1/2009). Los valores esperados de
este fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a cada caso, y
**no** proceden de ninguna ejecución del módulo ni de su test (`AGENTS.md` §5.2). Si un caso falla, el
hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`) para los arts. 14 quater, 18 y 18 quater, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56, 73, 74, 75, 76 y
77 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/canarias.json`, con huella
`31317c5bf536c64c3dbcb4b3fb4827379c38a70a575b26d05d8ad17e40e1d7d5`: un `scope` `CanariasTaxLiability`
con nueve entradas de tipo `money`/`boolean`/`list of money`, tres subscopes (`gross_tax_scope`,
`housing_cap_scope`, `total_limit_scope`) y cinco salidas de tipo `money`.

Los tres subscopes son contrato ya fijado por sus propios tickets: `Canarias_scale.CanariasGrossTax`
(W2-CA-01) calcula las cuotas del art. 73 con la escala del art. 18 bis, la del art. 76 y el reparto del
mínimo del art. 56.2; `Canarias_home_works_deductions.CanariasHousingDeductionsCap` (W2-CA-06 y
W2-CA-07) aplica el 15 % del art. 14 quater con la prorrata del ADR 006 §4; y
`Canarias_deduction_limits.CanariasDeductionsTotalLimit` aplica el tope del art. 18.1. Este fichero
define **solo** las nueve entradas de `CanariasTaxLiability`: que las cinco primeras lleguen al
`gross_tax_scope`, que `housing_deductions` y `regional_gross_tax` lleguen al `housing_cap_scope` y que
la lista completa llegue al `total_limit_scope` es contrato del módulo, y un caso que definiera un
subscope por su cuenta no probaría nada sobre ese enlace.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 77 LIRPF — cuota líquida autonómica

`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2704-2723`

```text
###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

> <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

> <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

> <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>
```

### Artículo 73 LIRPF — cuota íntegra autonómica

`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2633`

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### Artículos 74 y 75 LIRPF — escala autonómica y anualidades por alimentos

`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2634-2666`

```text
###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

> <small>Se modifica el apartado 1, con efectos desde 1 de enero de 2011, por el art. 62.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2010 por el art. 68.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

> <small>Se modifica por la disposición final 2.9 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2009 por el art. 67.2 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2008 por el art. 67.2 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

> <small>Se modifica, con efectos de 3 de abril de 2025, por la disposición final 14.3 de la Ley Orgánica 1/2025, de 2 de enero. [Ref. BOE-A-2025-76#df-14](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-76)</small>

> <small>Se modifica por el art. 1.50 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica por la disposición final 2.10 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>
```

### Artículo 76 LIRPF — tipo de gravamen del ahorro

`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2682`

```text
###### Artículo 76. Tipo de gravamen del ahorro.

La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, la escala prevista en el número 1.º anterior.
```

### Artículo 56 LIRPF — mínimo personal y familiar

`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2100-2115`

```text
###### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

> <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>
```

### Artículo 18 bis (Canarias) — escala autonómica

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:793-805`

```text
###### Artículo 18 bis. Escala autonómica.

La escala autonómica aplicable a la base liquidable general, a la que se refiere el artículo 74.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en redacción dada por la Ley 39/2010, de 22 de diciembre, de Presupuestos Generales del Estado para el año 2011, será la siguiente:

| Tramos | Base liquidable – Desde euros | Cuota íntegra – En euros | Resto base liquidable – Hasta euros | Tipo aplicable – % |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 13.748,00 | 9,00 |
| 2 | 13.748,00 | 1.237,32 | 5.674,00 | 11,50 |
| 3 | 19.422,00 | 1.889,83 | 16.502,00 | 14,00 |
| 4 | 35.924,00 | 4.200,11 | 21.642,00 | 18,50 |
| 5 | 57.566,00 | 8.203,88 | 35.702,00 | 23,50 |
| 6 | 93.268,00 | 16.593,85 | 30.477,00 | 25,00 |
| 7 | 123.745,00 | 24.213,1 | en adelante | 26,00 |
```

### Artículo 18 quater (Canarias) — mínimo del contribuyente y por descendientes, ascendientes y discapacidad

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:831-877`

```text
###### Artículo 18 quater. Mínimo del contribuyente y por descendientes, ascendientes y discapacidad.

Uno. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.606 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.162 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.414 euros anuales.

Dos. Mínimo por descendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por descendientes en sustitución de los establecidos en el artículo 58 de la Ley 35/2006, de 28 de noviembre:

a) 2.424 euros anuales por el primer descendiente que genere derecho a la aplicación del mínimo por descendientes.

b) 2.727 euros anuales por el segundo.

c) 4.040 euros anuales por el tercero.

d) 4.545 euros anuales por el cuarto y siguientes.

Cuando el descendiente sea menor de 3 años, la cuantía que corresponda al mínimo por descendientes, de las indicadas en este artículo, se aumentará en 2.828 euros anuales.

Tres. Mínimo por ascendientes.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por ascendientes en sustitución de los establecidos en el artículo 59 de la Ley 35/2006, de 28 de noviembre:

a) 1.162 euros anuales por cada ascendiente que genere derecho a la aplicación del mínimo por ascendientes.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere la letra anterior se aumentará en 1.414 euros anuales.

Cuatro. Mínimo por discapacidad.

Para el cálculo del gravamen autonómico de la Comunidad Autónoma de Canarias se aplicarán los siguientes importes de mínimo por discapacidad en sustitución de los establecidos en el artículo 60 de la Ley 35/2006, de 28 de noviembre:

a) El mínimo por discapacidad del contribuyente será de 3.030 euros anuales cuando sea una persona que acredite un grado de discapacidad igual o superior al 33 % y 9.090 euros anuales cuando sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %.

b) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales cuando acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

c) El mínimo por discapacidad de ascendientes o descendientes será de 3.030 euros anuales por cada uno de los descendientes o ascendientes que generen derecho a la aplicación del mínimo al que se refieren los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, que sean personas con discapacidad, cualquiera que sea su edad. El mínimo será de 9.090 euros anuales, por cada uno de ellos que acrediten un grado de discapacidad igual o superior al 65 %.

d) Dicho mínimo se aumentará, en concepto de gastos de asistencia, en 3.030 euros anuales por cada ascendiente o descendiente que acredite necesitar ayuda de terceras personas o movilidad reducida, o un grado de discapacidad igual o superior al 65 %.

> <small>Se añade, con efectos desde el 1 de enero de 2024, por la disposición final 10.24 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

> <small>Redactado conforme al apartado tercero de la corrección de errores publicada en el BOC núm. 38, de 24 de febrero de 2025. [Ref. BOE-A-2025-5521](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5521)</small>
```

### Artículo 18 (Canarias) — límites

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:775-791`

```text
###### Artículo 18. Límites.

1\. La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota íntegra autonómica en ningún caso podrá superar el importe de la misma.

2\. Sobre un mismo bien, por parte de un mismo contribuyente, no se podrá aplicar más de una de las deducciones previstas en el presente capítulo.

3\. Las bases de las deducciones a la cuota íntegra autonómica reguladas en el presente texto refundido, se minorarán en el importe de las ayudas concedidas por las Administraciones Públicas en el periodo impositivo de que se trate, que cubran la totalidad o parte de los gastos que dan derecho a la deducción.

Lo establecido en este apartado será aplicable cuando la ayuda tenga la consideración de renta exenta a los efectos del Impuesto sobre la Renta de las Personas Físicas.

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por el art. 1.4 del Decreto-ley 1/2025, de 3 de febrero. [Ref. BOE-A-2025-7592](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7592)</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.22 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

> <small>Se modifica por el art. 45.11 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

> <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>
```

### Artículo 14 quater (Canarias) — límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter

`sources/ccaa/2026/canarias/BOC-j-2009-90008.md:573-577`

```text
###### Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter.

El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.

> <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.12 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>
```


## 2. Convenciones que fijan los valores esperados

1. **Ajuste del art. 56.3 = resta de dos importes legales.** El mínimo autonómico del art. 18 quater
   sustituye al estatal de los arts. 57 a 60 y el precepto dice «incrementados o disminuidos … en los
   importes … aprobados por la Comunidad Autónoma»: `regional_allowance_adjustment` es la diferencia
   `regional_personal_and_family_allowance - state_personal_and_family_allowance`, sin valor absoluto y
   sin recorte, porque no es una deducción en cuota (ADR 003 §4.1: «Fuera de esos casos el signo se
   conserva y se ve»). Con las cuantías de 2026 el ajuste es siempre positivo en Canarias, y el caso
   `..._Adjustment_Sign_Is_Preserved` documenta que el módulo no lo acota a `$0`.
2. **Cuadro del art. 18 quater frente a los arts. 57 a 60 LIRPF**, cuantía a cuantía, que es la
   aritmética del §3 y del §7:

   | Mínimo | Canarias (art. 18 quater) | Estatal | Diferencia |
   | :--- | ---: | ---: | ---: |
   | Contribuyente | 5.606,00 | 5.550,00 | 56,00 |
   | Contribuyente > 65 años | +1.162,00 | +1.150,00 | 12,00 |
   | Contribuyente > 75 años (adicional) | +1.414,00 | +1.400,00 | 14,00 |
   | Descendiente 1.º | 2.424,00 | 2.400,00 | 24,00 |
   | Descendiente 2.º | 2.727,00 | 2.700,00 | 27,00 |
   | Descendiente 3.º | 4.040,00 | 4.000,00 | 40,00 |
   | Descendiente 4.º y siguientes | 4.545,00 | 4.500,00 | 45,00 |
   | Descendiente < 3 años (adicional) | +2.828,00 | +2.800,00 | 28,00 |
   | Ascendiente | 1.162,00 | 1.150,00 | 12,00 |
   | Ascendiente > 75 años (adicional) | +1.414,00 | +1.400,00 | 14,00 |
   | Discapacidad del contribuyente (≥ 33 % / ≥ 65 %) | 3.030,00 / 9.090,00 | 3.000,00 / 9.000,00 | 30,00 / 90,00 |
   | Gastos de asistencia (adicional) | +3.030,00 | +3.000,00 | 30,00 |
   | Discapacidad de ascendientes y descendientes (≥ 33 % / ≥ 65 %) | 3.030,00 / 9.090,00 | 3.000,00 / 9.000,00 | 30,00 / 90,00 |

3. **Art. 73: la cuota íntegra autonómica es la suma de las dos cuotas del subscope.** Las cuotas
   general y del ahorro llegan calculadas por `gross_tax_scope` y el módulo no las recalcula: en todos
   los casos de este fichero `regional_gross_tax` es la suma exacta de `regional_general_gross_tax` y
   `regional_savings_gross_tax`, y el §5 lo comprueba con las dos escalas a la vez.
4. **El límite de un tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en `u` la cuota es
   exactamente la de la columna «Cuota íntegra» del cuadro del art. 18 bis y la comprobación aritmética
   del §4 lo demuestra fila a fila. Un céntimo por encima del límite aporta `0,01 × 11,50 % = 0,00115`
   euros, que se redondea a `$0.00`, así que la cuota no se mueve entre `u - $0.01`, `u` y `u + $0.01`
   (casos B3, B4 y B5) y la frontera se mide ahí, no en un euro.
5. **Redondeo por operación de `money`** (`src/core/fiscal_types.catala_en.md` §4 y ADR 003 §3.d): cada
   producto y cada suma redondean a céntimos alejándose de cero. La cuota de una escala es la suma de
   los importes ya redondeados de cada tramo, no el redondeo de la suma exacta; como los tipos del art.
   18 bis y del art. 76 se aplican sobre anchos enteros, los importes son exactos en céntimos y la suma
   coincide con la columna del BOE.
6. **El 50 % del art. 77.1.a) es un solo producto** (`internal
   regional_half_of_article_68_deductions`), redondeado una única vez al céntimo: con `1.234,55` la
   mitad exacta es `617,275` y el importe legal es `617,28`, alejándose de cero (ADR 004 §9). El caso
   F2 lo fija, porque `Decimal.round_to_decimal` o un truncamiento darían `617,27`.
7. **Art. 14 quater: el tope del 15 % se mide en `decimal` sobre la cuota íntegra autonómica** (ADR 003
   §3.a) y el importe acotado se convierte a `money` una sola vez (ADR 003 §3.d). El límite es la cuota
   íntegra autonómica, **no** la líquida: el art. 18.1 lo dice de «la cuota íntegra autonómica» y así lo
   confirma el caso H4, donde el tope del 15 % y el del art. 18.1 se aplican sobre el mismo `$570.00`.
8. **Art. 18.1: el tope recae sobre la suma de todas las deducciones autonómicas del capítulo** —las
   cuatro del art. 14 quater ya recortadas por su límite conjunto del 15 % y el resto—, no sobre cada una
   por separado, y su límite es la cuota íntegra autonómica. El 50 % del art. 68 **no** entra en ese
   tope: no es una deducción «prevista en este capítulo» de la norma canaria sino la minoración estatal
   del art. 77.1.a), y por eso puede llevar la cuota líquida a cero (casos I1 e I2 con el suelo del
   art. 77.2).
9. **Suelo del art. 77.2** («El resultado de las operaciones a que se refiere el apartado anterior no
   podrá ser negativo»): `regional_net_tax_liability` es `Money.max of $0, (…)` (ADR 003 §4.1). La
   frontera se prueba en `$0.00` (I1) y en `$0.01` (I2), que son los dos puntos de un umbral en `$0`.
10. **Las dos deducciones por cuotas de la Seguridad Social del empleado del hogar no se deduplican
    aquí** (ADR 006 §3: son compatibles y cada una lleva su propio tope de 500 euros). Llegan como dos
    elementos de `other_regional_deductions` y el cierre las suma sin resolver incompatibilidades, que
    es contrato de quien llama: caso J4.

## 3. Ajuste del mínimo del art. 56.3

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Adjustment_Family_Table:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Adjustment_Family_Table:
  # Caso A1. Composición del art. 18 quater frente a los arts. 57 a 60 LIRPF:
  # contribuyente 5.606,00 + descendiente 1.º 2.424,00 + descendiente 2.º menor de
  # 3 años (2.727,00 + 2.828,00 = 5.555,00) + ascendiente > 75 años (1.162,00 +
  # 1.414,00 = 2.576,00) + discapacidad del contribuyente ≥ 33 % (3.030,00) =
  # 19.191,00. Estatal: 5.550,00 + 2.400,00 + 2.700,00 + 2.800,00 + 1.150,00 +
  # 1.400,00 + 3.000,00 = 19.000,00. Ajuste = 19.191,00 − 19.000,00 = 191,00.
  definition result.regional_personal_and_family_allowance equals $19,191.00
  definition result.state_personal_and_family_allowance equals $19,000.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_allowance_adjustment = $191.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Adjustment_Taxpayer_Only:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Adjustment_Taxpayer_Only:
  # Caso A2. Solo el mínimo del contribuyente: art. 18 quater 5.606,00 frente a
  # art. 57.1 LIRPF 5.550,00; ajuste = 56,00.
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_allowance_adjustment = $56.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Adjustment_Sign_Is_Preserved:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Adjustment_Sign_Is_Preserved:
  # Caso A3. Contrato del art. 56.3 («incrementados o disminuidos»): un mínimo
  # autonómico inferior al estatal da un ajuste negativo y el módulo no lo acota a
  # $0 (ADR 003 §4.1: el signo se conserva fuera de las deducciones en cuota).
  # 5.550,00 − 5.606,00 = −56,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,606.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$56.00
```

## 4. Escala del art. 18 bis: los límites de los tramos y la columna «Cuota íntegra»

Todos los casos de este apartado llevan el mínimo autonómico a `$0.00` y la base del ahorro a `$0.00`:
así el art. 74.1.2.º LIRPF no resta nada, la cuota general es la escala aplicada a la base y el valor
esperado es directamente la fila del cuadro del BOE. La comprobación aritmética de la tabla, tramo a
tramo, es la siguiente: `13.748,00 × 9,00 % = 1.237,32`; `1.237,32 + 5.674,00 × 11,50 % = 1.237,32 +
652,51 = 1.889,83`; `1.889,83 + 16.502,00 × 14,00 % = 1.889,83 + 2.310,28 = 4.200,11`; `4.200,11 +
21.642,00 × 18,50 % = 4.200,11 + 4.003,77 = 8.203,88`; `8.203,88 + 35.702,00 × 23,50 % = 8.203,88 +
8.389,97 = 16.593,85`; `16.593,85 + 30.477,00 × 25,00 % = 16.593,85 + 7.619,25 = 24.213,10`, que es el
`24.213,1` que imprime el BOE. Las seis coinciden con la columna, de modo que el cuadro cierra y las
cuotas de los casos B3 a B10 son la columna leída en su propio límite.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Base_Zero:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Base_Zero:
  # Caso B1. Frontera inferior del umbral $0: sin base liquidable general la escala
  # no devenga cuota. Base general $0,00 y base del ahorro $0,00 (clase
  # zero_divisor sobre el campo `general_taxable_base`, que es el divisor que el
  # art. 56.2 usa para repartir el mínimo).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Base_One_Cent:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Base_One_Cent:
  # Caso B2. Frontera superior del umbral $0: base general 0,01; 0,01 × 9,00 % =
  # 0,0009 → $0.00. La cuota no se mueve entre $0.00 y $0.01 de base.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_13747_99:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_13747_99:
  # Caso B3. Primer límite menos un céntimo: 13.747,99 × 9,00 % = 1.237,3191 →
  # 1.237,32, la misma cuota que en el límite.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $13,747.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,237.32
  assertion result.regional_gross_tax = $1,237.32
  assertion result.regional_net_tax_liability = $1,237.32

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_13748_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_13748_00:
  # Caso B4. Primer límite exacto: 13.748,00 × 9,00 % = 1.237,32, la columna
  # «Cuota íntegra» del tramo 2. El límite pertenece al tramo inferior (ADR 003
  # §1.2.2): todavía no se grava al 11,50 %.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $13,748.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,237.32
  assertion result.regional_gross_tax = $1,237.32

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_13748_01:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_13748_01:
  # Caso B5. Primer límite más un céntimo: 1.237,32 + 0,01 × 11,50 % = 1.237,32 +
  # 0,00115 → 1.237,32. El céntimo que abre el tramo 2 no mueve la cuota, que es
  # exactamente el motivo por el que la frontera de la escala se mide en el límite
  # y no en el céntimo siguiente.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $13,748.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,237.32
  assertion result.regional_gross_tax = $1,237.32

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_19422_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_19422_00:
  # Caso B6. Segundo límite: 1.237,32 + 5.674,00 × 11,50 % = 1.237,32 + 652,51 =
  # 1.889,83, la columna del tramo 3.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $19,422.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,889.83
  assertion result.regional_gross_tax = $1,889.83

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_35924_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_35924_00:
  # Caso B7. Tercer límite: 1.889,83 + 16.502,00 × 14,00 % = 1.889,83 + 2.310,28 =
  # 4.200,11, la columna del tramo 4.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $35,924.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,200.11
  assertion result.regional_gross_tax = $4,200.11

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_57566_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_57566_00:
  # Caso B8. Cuarto límite: 4.200,11 + 21.642,00 × 18,50 % = 4.200,11 + 4.003,77 =
  # 8.203,88, la columna del tramo 5. Es la cuota que usan los casos G4, C5 y J4.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $57,566.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,203.88
  assertion result.regional_gross_tax = $8,203.88
  assertion result.regional_net_tax_liability = $8,203.88

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_93268_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_93268_00:
  # Caso B9. Quinto límite: 8.203,88 + 35.702,00 × 23,50 % = 8.203,88 + 8.389,97 =
  # 16.593,85, la columna del tramo 6.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $93,268.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $16,593.85
  assertion result.regional_gross_tax = $16,593.85

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_General_Limit_123745_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_General_Limit_123745_00:
  # Caso B10. Sexto límite y arranque del último tramo («en adelante» al 26,00 %):
  # 16.593,85 + 30.477,00 × 25,00 % = 16.593,85 + 7.619,25 = 24.213,10, la columna
  # del tramo 7, que el BOE imprime como «24.213,1».
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $123,745.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $24,213.10
  assertion result.regional_gross_tax = $24,213.10
```

## 5. Escala del ahorro del art. 76 y suma del art. 73

Con base general `$0.00` y mínimo `$0.00`, la cuota del ahorro es la escala del art. 76.1.º leída en su
límite, y la comprobación de su columna es `6.000,00 × 9,50 % = 570,00`; `570,00 + 44.000,00 × 10,50 %
= 570,00 + 4.620,00 = 5.190,00`; `5.190,00 + 150.000,00 × 11,50 % = 5.190,00 + 17.250,00 = 22.440,00`;
`22.440,00 + 100.000,00 × 13,50 % = 22.440,00 + 13.500,00 = 35.940,00`.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Savings_Limit_6000_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Savings_Limit_6000_00:
  # Caso C1. Primer límite: 6.000,00 × 9,50 % = 570,00, la columna del art. 76.1.º.
  # Es la cuota íntegra que usan los casos del §9 al §12.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_gross_tax = $570.00
  assertion result.regional_net_tax_liability = $570.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Savings_Limit_50000_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Savings_Limit_50000_00:
  # Caso C2. Segundo límite: 570,00 + 44.000,00 × 10,50 % = 570,00 + 4.620,00 =
  # 5.190,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Savings_Limit_200000_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Savings_Limit_200000_00:
  # Caso C3. Tercer límite: 5.190,00 + 150.000,00 × 11,50 % = 5.190,00 + 17.250,00 =
  # 22.440,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00
  assertion result.regional_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Savings_Limit_300000_00:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Savings_Limit_300000_00:
  # Caso C4. Cuarto límite y arranque del último tramo («en adelante» al 15,00 %):
  # 22.440,00 + 100.000,00 × 13,50 % = 22.440,00 + 13.500,00 = 35.940,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00
  assertion result.regional_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Gross_Tax_Article_73_Sum:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Gross_Tax_Article_73_Sum:
  # Caso C5. Art. 73 LIRPF: la cuota íntegra autonómica es la suma de las dos
  # cuantías. General en el cuarto límite 8.203,88 (caso B8) y ahorro en el cuarto
  # límite 35.940,00 (caso C4): 8.203,88 + 35.940,00 = 44.143,88, y ambas cuotas se
  # publican sin recalcular.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $57,566.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,203.88
  assertion result.regional_savings_gross_tax = $35,940.00
  assertion result.regional_gross_tax = $44,143.88
  assertion result.regional_net_tax_liability = $44,143.88
```

## 6. Reparto del mínimo del art. 56.2 y bases negativas

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Minimum_Wholly_In_General_Base:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Minimum_Wholly_In_General_Base:
  # Caso D1. Art. 56.2, párrafo primero: base general 30.000,00 > mínimo 5.606,00,
  # de modo que el mínimo entero es parte de la base general y nada va al ahorro.
  # Cuota general: escala(30.000,00) = 1.889,83 + 10.578,00 × 14,00 % = 1.889,83 +
  # 1.480,92 = 3.370,75, menos escala(5.606,00) = 5.606,00 × 9,00 % = 504,54, o sea
  # 2.866,21. Cuota del ahorro: escala(10.000,00) = 570,00 + 4.000,00 × 10,50 % =
  # 990,00, sin parte del mínimo que restar. Cuota íntegra: 2.866,21 + 990,00 =
  # 3.856,21. Ajuste del art. 56.3: 5.606,00 − 5.550,00 = 56,00.
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_allowance_adjustment = $56.00
  assertion result.regional_general_gross_tax = $2,866.21
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,856.21
  assertion result.regional_net_tax_liability = $3,856.21

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Negative_General_Base:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Negative_General_Base:
  # Caso D2. Clase negative_money sobre la base general: −5.000,00. Art. 56.2,
  # párrafo tercero, con la equivalencia de ADR 003 §4.1 (una base general negativa
  # es «no existe base liquidable general»): el mínimo entero 5.606,00 pasa al
  # ahorro. Cuota general 0,00; cuota del ahorro: escala(10.000,00) = 990,00 menos
  # escala(5.606,00) = 5.606,00 × 9,50 % = 532,57, o sea 457,43. Cuota íntegra
  # 457,43.
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_allowance_adjustment = $56.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $457.43
  assertion result.regional_gross_tax = $457.43

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Negative_Savings_Base:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Negative_Savings_Base:
  # Caso D3. Clase negative_money sobre la base del ahorro: −1.000,00 con base
  # general 30.000,00 > mínimo 5.606,00, así que el mínimo es íntegramente de la
  # general. Cuota general 3.370,75 − 504,54 = 2.866,21; cuota del ahorro 0,00 (una
  # base del ahorro negativa no devenga cuota). Cuota íntegra 2.866,21.
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,866.21
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,866.21
```

## 7. Anualidades por alimentos del art. 75 LIRPF

El módulo no recalcula el art. 75: pasa `food_annuities_to_children` y
`children_entitled_to_descendants_allowance` al `gross_tax_scope`, que es donde vive la regla. Lo que
prueban estos casos es que las dos entradas llegan y que el mínimo autonómico que se incrementa sí es el
del art. 18 quater.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Article_75_Food_Annuities:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Article_75_Food_Annuities:
  # Caso E1. Art. 75 LIRPF: anualidades 12.000,00 inferiores a la base general
  # 30.000,00 y sin derecho de los hijos al mínimo por descendientes. La escala se
  # aplica por separado: escala(12.000,00) = 12.000,00 × 9,00 % = 1.080,00 y
  # escala(18.000,00) = 1.237,32 + 4.252,00 × 11,50 % = 1.237,32 + 488,98 =
  # 1.726,30, suma 2.806,30. Se minora en escala(5.606,00 + 1.980,00 = 7.586,00) =
  # 7.586,00 × 9,00 % = 682,74. Cuota general 2.123,56 y cuota íntegra 2.123,56.
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,123.56
  assertion result.regional_gross_tax = $2,123.56

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Article_75_Children_Entitled:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Article_75_Children_Entitled:
  # Caso E2. Mismas entradas que E1 con los hijos con derecho al mínimo por
  # descendientes: el art. 75 no aplica (su supuesto exige «sin derecho a la
  # aplicación por estos últimos del mínimo por descendientes»), así que la cuota
  # general es la del caso D1: 3.370,75 − 504,54 = 2.866,21. La única diferencia de
  # entradas con E1 es el booleano y la cuota sube 742,65.
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,866.21
  assertion result.regional_gross_tax = $2,866.21

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Article_75_Annuities_Equal_To_Base:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Article_75_Annuities_Equal_To_Base:
  # Caso E3. Frontera del art. 75: «cuando el importe de aquellas sea inferior a la
  # base liquidable general». Con anualidades 10.000,00 iguales a la base general
  # 10.000,00 la condición es falsa (desigualdad estricta, ADR 003 §1.1), la escala
  # no se aplica por separado y la cuota es escala(10.000,00) = 900,00 menos
  # escala(5.606,00) = 504,54, o sea 395,46.
  definition result.regional_personal_and_family_allowance equals $5,606.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_general_gross_tax = $395.46
  assertion result.regional_gross_tax = $395.46
```

## 8. El 50 % de las deducciones de los arts. 68.2 a 68.5 (art. 77.1.a)

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Half_Of_Article_68_Even:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Half_Of_Article_68_Even:
  # Caso F1. Art. 77.1.a): 50 % de 800,00 = 400,00. Cuota íntegra 8.203,88 (caso
  # B8) sin deducciones autonómicas: cuota líquida 8.203,88 − 400,00 = 7.803,88.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $57,566.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $800.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_gross_tax = $8,203.88
  assertion result.regional_net_tax_liability = $7,803.88

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Half_Of_Article_68_Odd:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Half_Of_Article_68_Odd:
  # Caso F2. Agregado impar: 50 % de 1.234,55 = 617,275 → 617,28, alejándose de cero
  # (ADR 004 §9). Cuota líquida 8.203,88 − 617,28 = 7.586,60. Un truncamiento o un
  # `round_to_decimal` que no alejara de cero darían 617,27 y 7.586,61.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $57,566.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,234.55
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $7,586.60
```

## 9. Límite conjunto del 15 % de los arts. 6, 14, 14 bis y 14 ter (art. 14 quater)

El límite se mide sobre la cuota íntegra autonómica. En los casos G1 a G3 esa cuota es `$570.00` (caso
C1), de modo que el 15 % es `570,00 × 15 % = 85,50` exacto en céntimos y la frontera no arrastra
redondeos del límite: los tres puntos son `85,49`, `85,50` y `85,51`.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Housing_Cap_Below_Limit:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Housing_Cap_Below_Limit:
  # Caso G1 (u − 0,01). Límite del 15 % sobre 570,00 = 85,50; una sola deducción del
  # art. 14 quater de 85,49 no lo toca. Cuota líquida 570,00 − 0,00 − 85,49 =
  # 484,51.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$85.49]
  definition result.other_regional_deductions equals []
  assertion result.regional_gross_tax = $570.00
  assertion result.regional_net_tax_liability = $484.51

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Housing_Cap_At_Limit:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Housing_Cap_At_Limit:
  # Caso G2 (u). Una deducción de 85,50 igual al 15 % de 570,00 se aplica íntegra:
  # el precepto prohíbe «superar» el 15 %, no alcanzarlo. Cuota líquida 570,00 −
  # 85,50 = 484,50.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$85.50]
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $484.50

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Housing_Cap_Above_Limit:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Housing_Cap_Above_Limit:
  # Caso G3 (u + 0,01). Una deducción de 85,51 supera el límite 85,50: el factor de
  # prorrata del ADR 006 §4 es 85,50 ÷ 85,51 = 0,999883054… y el importe aplicado
  # 0,999883054… × 85,51 = 85,4999… → 85,50. Cuota líquida 570,00 − 85,50 = 484,50.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$85.51]
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $484.50

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Housing_Cap_Apportionment:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Housing_Cap_Apportionment:
  # Caso G4. Las cuatro deducciones del art. 14 quater en el orden que fija la spec,
  # con la cuota íntegra del caso B8 (57.566,00 → 8.203,88). Límite: 8.203,88 × 15 %
  # = 1.230,582 → 1.230,58. Suma 600,00 + 100,00 + 400,00 + 200,00 = 1.300,00, que
  # lo supera: factor 1.230,582 ÷ 1.300,00 = 0,94660153… y reparto a prorrata con un
  # redondeo por sumando (ADR 006 §4): 600,00 × … = 567,96; 100,00 × … = 94,66;
  # 400,00 × … = 378,64; 200,00 × … = 189,32. Los cuatro redondeos suman 1.230,58,
  # el límite exacto, así que no hay céntimo residual que reasignar. Cuota líquida
  # 8.203,88 − 0,00 − 1.230,58 = 6.973,30 (el art. 18.1 no recorta, porque 1.230,58
  # queda muy por debajo de la cuota íntegra).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $57,566.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$600.00; $100.00; $400.00; $200.00]
  definition result.other_regional_deductions equals []
  assertion result.regional_gross_tax = $8,203.88
  assertion result.regional_net_tax_liability = $6,973.30
```

## 10. Límite del art. 18.1: la suma de las deducciones no puede superar la cuota íntegra

La frontera se mide en la cuota íntegra autonómica del caso C1, `$570.00`: los tres puntos son
`569,99`, `570,00` y `570,01` de deducciones autonómicas.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Total_Limit_Below_Gross_Tax:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Total_Limit_Below_Gross_Tax:
  # Caso H1 (u − 0,01). Dos deducciones del art. 77.1.b) que suman 300,00 + 269,99 =
  # 569,99, un céntimo por debajo de la cuota íntegra 570,00: no hay recorte y la
  # cuota líquida es 570,00 − 569,99 = 0,01.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00; $269.99]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Total_Limit_At_Gross_Tax:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Total_Limit_At_Gross_Tax:
  # Caso H2 (u). La suma 300,00 + 270,00 = 570,00 es exactamente la cuota íntegra:
  # el apartado 1 prohíbe «superar» y no recorta; la cuota líquida se queda en 0,00
  # sin necesidad del suelo del art. 77.2.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00; $270.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Total_Limit_Above_Gross_Tax:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Total_Limit_Above_Gross_Tax:
  # Caso H3 (u + 0,01). La suma 300,00 + 270,01 = 570,01 supera la cuota íntegra en
  # un céntimo: el importe aplicado se acota a 570,00 y la cuota líquida es 0,00.
  # Sin el tope del art. 18.1 el resultado antes del suelo sería −0,01.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$300.00; $270.01]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Total_Limit_Covers_Both_Blocks:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Total_Limit_Covers_Both_Blocks:
  # Caso H4. El art. 18.1 recae sobre el conjunto del capítulo: la deducción del
  # art. 14 quater ya recortada por el 15 % (100,00 → 85,50) y una del art. 77.1.b)
  # de 500,00 suman 585,50 contra una cuota íntegra de 570,00, de modo que se
  # aplican 570,00 y la cuota líquida es 0,00. Comprueba además que los dos topes se
  # miden sobre la misma cuota íntegra y no sobre la líquida en curso.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$100.00]
  definition result.other_regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 11. Suelo del art. 77.2: el resultado no puede ser negativo

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Net_Liability_Floored_At_Zero:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Net_Liability_Floored_At_Zero:
  # Caso I1. Frontera inferior del umbral $0. Cuota íntegra 570,00, 50 % del art.
  # 68 = 500,00 y deducción autonómica 70,01: 570,00 − 500,00 − 70,01 = −0,01, que
  # el art. 77.2 acota a 0,00. El tope del art. 18.1 no interviene (70,01 < 570,00).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$70.01]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Net_Liability_One_Cent_Above_Floor:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Net_Liability_One_Cent_Above_Floor:
  # Caso I2. Frontera superior del umbral $0: la misma cuota y el mismo 50 % con una
  # deducción autonómica de 69,99 dan 570,00 − 500,00 − 69,99 = 0,01, que el suelo
  # del art. 77.2 no toca.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$69.99]
  assertion result.regional_net_tax_liability = $0.01
```

## 12. Las dos listas de deducciones: vacía, de un solo elemento y sin deduplicar

La lista vacía es también la clase `zero_divisor` del módulo: con `housing_deductions = []` la suma que
el `housing_cap_scope` usa como denominador de la prorrata vale `$0.00`, y con las dos listas vacías la
suma del `total_limit_scope` vale `$0.00`. Ninguno de los dos puede dividir por cero ni inventar un
factor.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Empty_Deduction_Lists:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Empty_Deduction_Lists:
  # Caso J1. Las dos listas vacías: no hay sumando, las dos sumas divisoras valen
  # 0,00 y la cuota líquida es la íntegra, 570,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $570.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Singleton_Housing_Deduction:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Singleton_Housing_Deduction:
  # Caso J2. Lista del art. 14 quater de un solo elemento, 50,00, muy por debajo del
  # límite 85,50: se aplica íntegra y la cuota líquida es 570,00 − 50,00 = 520,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals [$50.00]
  definition result.other_regional_deductions equals []
  assertion result.regional_net_tax_liability = $520.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Singleton_Other_Deduction:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Singleton_Other_Deduction:
  # Caso J3. Lista del art. 77.1.b) de un solo elemento, 100,00, sin deducciones del
  # art. 14 quater: cuota líquida 570,00 − 100,00 = 470,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$100.00]
  assertion result.regional_net_tax_liability = $470.00

#[test]
declaration scope Test_Oracle_Canarias_W2CA18_Both_Art_16_Quater_And_Quinquies_Apply:
  output result scope Canarias_tax_liability.CanariasTaxLiability

scope Test_Oracle_Canarias_W2CA18_Both_Art_16_Quater_And_Quinquies_Apply:
  # Caso J4. ADR 006 §3: las dos deducciones del 20 % sobre las mismas cuotas a la
  # Seguridad Social del empleado del hogar son compatibles y cada una lleva su propio
  # tope de 500,00, de modo que llegan como dos elementos de la lista y el cierre no
  # las deduplica (500,00 + 500,00 = 1.000,00). Con la cuota íntegra del caso B8,
  # 8.203,88 − 1.000,00 = 7.203,88; el art. 18.1 no recorta.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $57,566.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.housing_deductions equals []
  definition result.other_regional_deductions equals [$500.00; $500.00]
  assertion result.regional_gross_tax = $8,203.88
  assertion result.regional_net_tax_liability = $7,203.88
```

## 13. Dudas abiertas

1. **Art. 18.1 y la base del cómputo del 50 % del art. 68.** El texto canario acota «la suma de las
   deducciones previstas en este capítulo» a la cuota íntegra autonómica y el art. 77.1.a) resta además
   el 50 % del art. 68. El cierre aplica los dos topes de forma independiente, cada uno contra la cuota
   íntegra, y por eso la cuota líquida puede llegar a cero por el 50 % estatal sin que el art. 18.1
   intervenga (casos I1 e I2). Es la lectura de la spec congelada y de ADR 003 §4.1, pero ningún
   documento de la AEAT publica el caso; queda como duda de contraste con Renta WEB.
2. **Redondeo del límite del 15 %.** Los casos G1 a G3 usan una cuota íntegra de 570,00 para que el 15 %
   sea exacto en céntimos. Con cuotas cuya quinceava parte no sea exacta (`8.203,88 × 15 % = 1.230,582`)
   el límite se redondea a `1.230,58` y la frontera de un céntimo deja de estar en el límite exacto; el
   fichero no la prueba ahí a propósito, porque el texto legal no dice cómo se redondea el límite.
3. **Prorrata del art. 14 quater cuando el céntimo residual no existe.** El caso G4 da una suma de
   redondeos igual al límite, así que el cierre no ejercita la regla de reasignación del ADR 006 §4
   (céntimo residual a la deducción de mayor importe aplicado). El caso de control del ADR necesita una
   cuota íntegra de 800,00 que la escala del art. 18 bis no produce con bases en céntimos, así que la
   regla solo se puede probar en el módulo de W2-CA-06/W2-CA-07.
