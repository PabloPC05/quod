> Module Murcia_scale
> Using Fiscal_types
> Using Fiscal_math
> Using State_gross_tax

# Decreto Legislativo 1/2010 (Murcia) y Ley 35/2006 (LIRPF) — arts. 2, 56.2, 56.3 y 73 a 76. Cuota íntegra autonómica

Cuatro *scope* determinan la cuota íntegra autonómica del IRPF en la Región de Murcia:
`MurciaMinimumAllocation` reparte el mínimo personal y familiar entre las dos bases liquidables por el
art. 56.2 LIRPF; `MurciaGeneralScale` aplica la escala autonómica del art. 2 del Decreto Legislativo
1/2010 a la base liquidable general con la minoración del art. 74.1.2.º LIRPF, la especialidad de las
anualidades por alimentos del art. 75 y el tipo medio del art. 74.2; `MurciaSavingsScale` aplica la
escala del ahorro del art. 76 LIRPF, que no es competencia autonómica y cuya tabla publica
`State_gross_tax.StateSavingsScale` (W1-15); y `MurciaGrossTax` suma las dos cuotas por el art. 73
LIRPF.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (Decreto
Legislativo 1/2010, de 17 de diciembre, por el que se aprueba el texto refundido de las disposiciones
legales vigentes en la Región de Murcia en materia de tributos cedidos y tributos propios, texto
consolidado fijado en `sources/MANIFEST.json`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`) y de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006, de 28 de noviembre). Ninguno de los
artículos 56, 73, 74, 75 y 76 LIRPF figura entre los preceptos con reforma de efectos 1 de enero de
2027 que enumera `sources/README.md`, de modo que la redacción del fichero de `2026/` es la vigente
durante el ejercicio 2026.

La Región de Murcia no ha aprobado ningún importe de mínimo personal y familiar a efectos del
gravamen autonómico: el capítulo I del título I del Decreto Legislativo 1/2010 solo contiene el art.
1 (deducciones autonómicas) y el art. 2 (escala). El art. 56.3 LIRPF modula el mínimo con los
importes que la Comunidad apruebe y, al no haber ninguno, el mínimo que modula el art. 74.1.2.º es el
estatal, sin incremento ni disminución (duda D-1 de la spec congelada).

Las escalas no se declaran aquí: se aplican con `Fiscal_math.ProgressiveScale`, que recibe la tabla
de tramos (`Fiscal_math.ScaleBracket`) y la base y devuelve la cuota de la escala. Este módulo aporta
las tablas del BOE, el reparto del mínimo del art. 56.2 y las minoraciones de los arts. 74 a 76.

## Artículo 2. Tarifa autonómica. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas.

De acuerdo con lo previsto en el artículo 46.1.b) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, y el artículo 74 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio, se aprueba la escala autonómica de tipos de gravamen aplicable a la base liquidable general, de conformidad con lo establecido en la normativa estatal reguladora del impuesto, que será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto b. liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 11,20 |
| 20.200,00 | 2.050,75 | 13.800,00 | 13,30 |
| 34.000,00 | 3.886,15 | 26.000,00 | 17,90 |
| 60.000,00 | 8.540,15 | En adelante. | 22,50 |

<small>Se modifica por el art. 56.2 de la Ley 14/2018, de 26 de diciembre. [Ref. BOE-A-2019-2039](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-2039)</small>

<small>Se modifica por el art. 56.3 de la Ley 1/2016, de 5 de febrero. [Ref. BOE-A-2016-3540](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-3540).</small>

<small>Se modifica por el art. 55 de la Ley 13/2014, de 23 de diciembre. [Ref. BOE-A-2015-946](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-946).</small>

<small>Se modifica por el art. 1.1 de la Ley 6/2013, de 8 de julio. [Ref. BOE-A-2013-8990](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-8990).</small>

<small>Se modifica por el art. 1.3 de la Ley 7/2011, de 26 de diciembre. [Ref. BOE-A-2012-2270](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-2270).</small>

<small>Esta modificación tiene efectos desde el 1 de enero de 2011, según establece la disposición final 5.</small>

La columna «Cuota íntegra» cierra la tabla al céntimo y es la prueba aritmética de que el límite de
cada tramo pertenece al tramo inferior (`docs/ADR/003-convenciones-de-modelado.md` §1.2): 12.450,00 ×
9,50 % = 1.182,75; 1.182,75 + 7.750,00 × 11,20 % = 1.182,75 + 868,00 = 2.050,75; 2.050,75 + 13.800,00
× 13,30 % = 2.050,75 + 1.835,40 = 3.886,15; 3.886,15 + 26.000,00 × 17,90 % = 3.886,15 + 4.654,00 =
8.540,15.

Esta es la tabla vigente en 2026. El mismo texto refundido fija en su disposición adicional quinta
cuatro escalas más, pero solo «aplicable en los ejercicios 2019, 2020, 2021 y 2022»; se transcriben a
continuación para dejar constancia del descarte y no se usan en ningún *scope* de este módulo.

## Disposición adicional quinta. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas aplicable en los ejercicios 2019, 2020, 2021 y 2022.

1\. En el período impositivo 2019, la escala autonómica de tipos de gravamen aplicable a la base liquidable general del Impuesto sobre la Renta de las Personas Físicas será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto b. liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.450,00 | 9,90 |
| 12.450,00 | 1.232,55 | 7.750,00 | 12,24 |
| 20.200,00 | 2.181,15 | 13.800,00 | 15,06 |
| 34.000,00 | 4.259,43 | 26.000,00 | 19,18 |
| 60.000,00 | 9.246,23 | En adelante. | 23,30 |

2\. En el período impositivo 2020, la escala autonómica de tipos de gravamen aplicable a la base liquidable general del Impuesto sobre la Renta de las Personas Físicas será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto b. liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.450,00 | 9,80 |
| 12.450,00 | 1.220,10 | 7.750,00 | 11,98 |
| 20.200,00 | 2.148,55 | 13.800,00 | 14,62 |
| 34.000,00 | 4.166,11 | 26.000,00 | 18,86 |
| 60.000,00 | 9.069,71 | En adelante. | 23,10 |

3\. En el período impositivo 2021, la escala autonómica de tipos de gravamen aplicable a la base liquidable general del Impuesto sobre la Renta de las Personas Físicas será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto b. liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.450,00 | 9,70 |
| 12.450,00 | 1.207,65 | 7.750,00 | 11,72 |
| 20.200,00 | 2.115,95 | 13.800,00 | 14,18 |
| 34.000,00 | 4.072,79 | 26.000,00 | 18,54 |
| 60.000,00 | 8.893,19 | En adelante. | 22,90 |

4\. En el período impositivo 2022, la escala autonómica de tipos de gravamen aplicable a la base liquidable general del Impuesto sobre la Renta de las Personas Físicas será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto b. liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.960,45 | 9,60 |
| 12.960,45 | 1.244,20 | 8.067,75 | 11,46 |
| 21.028,20 | 2.168,76 | 14.365,80 | 13,74 |
| 35.394,00 | 4.142,62 | 24.606,00 | 18,22 |

Cuando la base liquidable sea superior a 60.000,00 euros la cuota íntegra será de 8.716,67 euros más la cantidad resultante de aplicar el tipo del 22,70 % a la parte de base liquidable que exceda de 60.000 euros.

<small>Se modifica el apartado 4 por el art. único del Decreto-ley 4/2022, de 22 de septiembre. [Ref. BORM-s-2022-90296](https://www.boe.es/buscar/doc.php?id=BORM-s-2022-90296)</small>

<small>Se añade por el art. 56.9 de la Ley 14/2018, de 26 de diciembre. [Ref. BOE-A-2019-2039](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-2039)</small>

## Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

<small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

<small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

El art. 56.3 remite a los arts. 57 a 60 LIRPF «incrementados o disminuidos a efectos de cálculo del
gravamen autonómico en los importes que [...] hayan sido aprobados por la Comunidad Autónoma». Murcia
no ha aprobado ninguno, así que el mínimo entra sin ajuste y es el llamador quien entrega el mínimo
estatal de `Minimo_personal` (W1-11, `state_personal_and_family_allowance`). El reparto del art. 56.2
entre las dos bases liquidables se calcula una sola vez en `MurciaMinimumAllocation` y se pasa a las
dos escalas.

## Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

<small>Se modifica el apartado 1, con efectos desde 1 de enero de 2011, por el art. 62.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

<small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2010 por el art. 68.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

<small>Se modifica por la disposición final 2.9 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

<small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

<small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2009 por el art. 67.2 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)</small>

<small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2008 por el art. 67.2 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

El art. 74.1 aplica la escala en dos pasos sobre el mínimo que resulte del art. 56.3, es decir el
mínimo estatal sin ajuste autonómico: primero a toda la base liquidable general (número 1.º) y después
a la parte de esa base que corresponde al mínimo (número 2.º), de modo que la cuota es la diferencia
entre las dos aplicaciones. La base liquidable general es un dato del módulo de las reducciones
(W1-14) y este *scope* no lo recalcula; recibe también del llamador la parte de la base
correspondiente al mínimo, ya repartida por `MurciaMinimumAllocation`.

## Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

<small>Se modifica, con efectos de 3 de abril de 2025, por la disposición final 14.3 de la Ley Orgánica 1/2025, de 2 de enero. [Ref. BOE-A-2025-76#df-14](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-76)</small>

<small>Se modifica por el art. 1.50 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

<small>Se modifica por la disposición final 2.10 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

<small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

La especialidad del art. 75 sustituye la cuota del apartado 1 del art. 74 por la aplicación separada
de la escala a las anualidades por alimentos y al resto de la base liquidable general, minorada en la
cuota de la escala sobre el mínimo incrementado en 1.980 euros anuales, y con un suelo en cero. Las
tres condiciones del supuesto de hecho son literales: que se satisfagan anualidades del art. 7.k por
importe positivo, que los hijos no tengan derecho al mínimo por descendientes del art. 58 y que el
importe de las anualidades sea inferior a la base liquidable general.

## Artículo 76. Tipo de gravamen del ahorro.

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

<small>Se modifica, con efectos desde el 1 de enero de 2025, por la disposicion final 7.2 de la Ley 7/2024, de 20 de diciembre. [Ref. BOE-A-2024-26694#df-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-26694)</small>

<small>Se modifica por el art. 63.2 de la Ley 31/2022, de 23 de diciembre. [Ref. BOE-A-2022-22128#a6-5](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-22128)</small>

<small>Se modifica, con efectos desde 1 de enero de 2021, por el art. 59.2 de la Ley 11/2020, de 30 de diciembre. [Ref. BOE-A-2020-17339#a5-11](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-17339)</small>

<small>Se modifica por el art. 1.51 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

<small>Se modifica, con efectos desde 1 de enero de 2010, por el art. 63.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

<small>Se modifica, con efectos desde el 1 de enero de 2010 por el art. 69.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

<small>Redactado conforme a la corrección de errores pubicada en BOE núm. 96, de 21 de abril de 2010. [Ref. BOE-A-2010-6285](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-6285)</small>

<small>Se modifica por la disposición final 2.11 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

<small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

#### Sección 2.ª Determinación de la cuota líquida autonómica

El art. 76 no es materia cedida: las comunidades autónomas no pueden modificar la tributación del
ahorro y la tabla de su número 1.º es la misma del art. 66.1 LIRPF. Por eso este módulo no copia
tramos —una copia se desincronizaría en cuanto el legislador estatal cambiara la tabla— y consume como
sub-*scope* `State_gross_tax.StateSavingsScale`, que publica la tabla fijada y ya la contrasta límite a
límite contra la columna «Cuota íntegra» del BOE. Lo que sí es autonómico es la composición de la
cuota: los números 1.º y 2.º aplican la escala a la base del ahorro y la minoran en la que resulta de
aplicarla a la parte de esa base que corresponde al mínimo del art. 56.3.

## Interfaz pública

Es la `catala-metadata` congelada por el Planner para el ticket `W2-MU-01`
(`docs/wave2_backlog/murcia.json`, huella
`51fa1664545c7feeedaa6628f68a31c4dcfce19f0f129bad37de716b78d6fbbc`), reproducida completa y sin
cambios.

```catala-metadata
declaration scope MurciaMinimumAllocation:
  # Art. 56.2 LIRPF: cuando la base liquidable general supera el mínimo personal y
  # familiar, éste forma parte de la base liquidable general; por el resto, de la del
  # ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: el mínimo se ve «incrementados o disminuidos a efectos de cálculo del
  # gravamen autonómico en los importes que [...] hayan sido aprobados por la Comunidad
  # Autónoma». El capítulo I del título I del Decreto Legislativo 1/2010 no aprueba
  # ninguno (arts. 1 y 2: solo deducciones y escala), así que el mínimo que modula el
  # art. 74.1.2.º es el estatal, sin incremento ni disminución (duda D-1).
  input state_personal_and_family_allowance content money
  internal minimum_not_in_general_base content money
  output minimum_in_general_base content money
  output minimum_in_savings_base content money

declaration scope MurciaGeneralScale:
  # Art. 2, párrafo primero: «se aprueba la escala autonómica de tipos de gravamen
  # aplicable a la base liquidable general». La tabla vigente en 2026 es la del cuerpo del
  # art. 2 (Ley 14/2018), no la de la disposición adicional quinta, que fija escalas solo
  # para 2019, 2020, 2021 y 2022.
  input general_taxable_base content money
  # Art. 74.1.2.º LIRPF: parte de la base liquidable general correspondiente al mínimo
  # personal y familiar.
  input minimum_in_general_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k) y derecho de
  # los hijos al mínimo por descendientes del art. 58.
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal art_75_applies content boolean
  internal food_annuities_allowance_increase content money
  internal art_75_minimum_subtraction_base content money
  base_scale scope Fiscal_math.ProgressiveScale
  minimum_scale scope Fiscal_math.ProgressiveScale
  food_annuities_scale scope Fiscal_math.ProgressiveScale
  remaining_general_base_scale scope Fiscal_math.ProgressiveScale
  art_75_minimum_scale scope Fiscal_math.ProgressiveScale
  # La cuota es la resta de dos importes de escala ya redondeados al céntimo por
  # `Fiscal_math.ProgressiveScale`, sin cadena en `decimal` (ADR 003 §3.c.2).
  output regional_general_scale content list of Fiscal_math.ScaleBracket
  output regional_general_gross_tax content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, «expresado con dos
  # decimales», como fracción en [0, 1] (ADR 003 §3.e.2) y `Absent` si la base liquidable
  # general es cero (ADR 003 §3.e.4).
  output regional_general_average_tax_rate content optional of decimal

declaration scope MurciaSavingsScale:
  # Art. 76 LIRPF: la escala del ahorro no es competencia autonómica; su tabla es la del
  # art. 66.1 y la publica `State_gross_tax.StateSavingsScale` (W1-15).
  input savings_taxable_base content money
  # Art. 56.2 y 76.2.º LIRPF: parte de la base liquidable del ahorro correspondiente al
  # mínimo personal y familiar.
  input minimum_in_savings_base content money
  savings_scale_source scope State_gross_tax.StateSavingsScale
  internal regional_savings_minimum_tax content money
  output regional_savings_gross_tax content money

declaration scope MurciaGrossTax:
  # Art. 73 LIRPF: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías
  # resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y
  # 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente».
  input general_taxable_base content money
  input savings_taxable_base content money
  input state_personal_and_family_allowance content money
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  internal minimum_in_general_base content money
  internal minimum_in_savings_base content money
  general_scale scope MurciaGeneralScale
  savings_scale scope MurciaSavingsScale
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
```

## 1. Reparto del mínimo personal y familiar (art. 56.2 LIRPF)

Los tres párrafos del art. 56.2 son un solo reparto continuo: el mínimo forma parte de la base
general cuando esta es superior a su importe; cuando es inferior, forma parte de la base general por el
importe de esta última y de la base del ahorro por el resto; y sin base liquidable general (párrafo
tercero) pasa íntegro al ahorro, que es el caso extremo del segundo. Es el mismo reparto que aplica
`State_gross_tax.StateGrossTax` al mínimo estatal.

```catala
scope MurciaMinimumAllocation:
  # Art. 56.2, párrafo primero: cuando la base liquidable general es superior al
  # importe del mínimo personal y familiar, el mínimo forma parte de ella.
  label minimum_in_general_base_rule_art_56_2
  definition minimum_in_general_base equals state_personal_and_family_allowance

  # Art. 56.2, párrafo segundo: cuando la base liquidable general es inferior al
  # mínimo, este forma parte de la base general solo por el importe de la base. El
  # párrafo tercero (sin base liquidable general) es el caso de base cero y queda
  # cubierto por esta misma regla: el mínimo íntegro pasa al ahorro.
  label minimum_in_general_base_limited_by_general_base_art_56_2
  exception minimum_in_general_base_rule_art_56_2
  definition minimum_in_general_base
  under condition state_personal_and_family_allowance > general_taxable_base
  # Una base liquidable general negativa (arts. 48.a y 50.3 LIRPF) es el supuesto
  # del párrafo tercero, «cuando no exista base liquidable general»: el mínimo no
  # puede formar parte de ella por un importe negativo y pasa íntegro al ahorro.
  consequence equals Money.max of $0, general_taxable_base

  # Art. 56.2, párrafo segundo: «y de la base liquidable del ahorro por el resto».
  definition minimum_not_in_general_base equals
    state_personal_and_family_allowance - minimum_in_general_base

  # El resto no puede exceder de la base a la que se aplica: si el mínimo supera
  # también la base del ahorro, la parte correspondiente al mínimo es toda la base.
  # Es el mismo recorte que aplica `StateGrossTax` al mínimo estatal. El suelo de $0
  # cierra los dos flancos: la parte del mínimo nunca es negativa —ni cuando el resto
  # lo es, por un mínimo fuera de dominio, ni cuando la base del ahorro llega
  # negativa— y nunca supera la base positiva a la que se aplica (ADR 003 §4.1).
  definition minimum_in_savings_base equals
    Money.max of ($0,
                  (Money.min of minimum_not_in_general_base, savings_taxable_base))
```

## 2. Escala autonómica sobre la base liquidable general (art. 2 y arts. 74 y 75 LIRPF)

La cuota es la diferencia entre la escala aplicada a toda la base liquidable general (art. 74.1.1.º) y
la escala aplicada a la parte de esa base que corresponde al mínimo (art. 74.1.2.º). La tabla se
declara tramo a tramo con el límite de cada tramo en el tramo inferior y la amplitud `Absent` en el
último, que el BOE escribe «En adelante.».

```catala
scope MurciaGeneralScale:
  # Art. 2: la tabla, tramo a tramo, tal como figura en el texto refundido.
  definition regional_general_scale equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 11.2% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $13,800.00 -- applicable_rate: 13.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $34,000.00 -- bracket_width: Present content $26,000.00 -- applicable_rate: 17.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]

  # Art. 75: satisfacen anualidades por alimentos a sus hijos, los hijos no tienen
  # derecho al mínimo por descendientes y el importe de las anualidades es inferior
  # a la base liquidable general. Las tres condiciones son literales del precepto;
  # la segunda se escribe como negación porque el art. 75 exige «sin derecho a la
  # aplicación por estos últimos del mínimo por descendientes», no porque exista un
  # supuesto anterior que se silencie.
  definition art_75_applies equals
    food_annuities_to_children > $0
    and not (children_entitled_to_descendants_allowance)
    and food_annuities_to_children < general_taxable_base

  # Art. 75: el mínimo personal y familiar se incrementa en 1.980 euros anuales.
  definition food_annuities_allowance_increase equals $1,980.00

  # Art. 75: parte de la base liquidable general correspondiente al mínimo
  # incrementado. No puede exceder de la propia base, por el mismo motivo por el que
  # el art. 74.1.2.º solo alcanza a «la parte de la base liquidable general
  # correspondiente al mínimo».
  definition art_75_minimum_subtraction_base equals
    Money.min of
      (minimum_in_general_base + food_annuities_allowance_increase),
      (Money.max of $0, general_taxable_base)

  # Art. 74.1.1.º: la escala sobre toda la base liquidable general.
  definition base_scale.scale_brackets equals regional_general_scale
  definition base_scale.base_amount equals general_taxable_base

  # Art. 74.1.2.º: la escala sobre la parte de la base correspondiente al mínimo.
  definition minimum_scale.scale_brackets equals regional_general_scale
  definition minimum_scale.base_amount equals minimum_in_general_base

  # Art. 75: la escala sobre el importe de las anualidades.
  definition food_annuities_scale.scale_brackets equals regional_general_scale
  definition food_annuities_scale.base_amount equals food_annuities_to_children

  # Art. 75: la escala sobre el resto de la base liquidable general.
  definition remaining_general_base_scale.scale_brackets equals regional_general_scale
  definition remaining_general_base_scale.base_amount equals
    general_taxable_base - food_annuities_to_children

  # Art. 75: la escala sobre la parte de la base correspondiente al mínimo
  # incrementado en 1.980 euros.
  definition art_75_minimum_scale.scale_brackets equals regional_general_scale
  definition art_75_minimum_scale.base_amount equals art_75_minimum_subtraction_base

  # Art. 74.1.1.º y 2.º: cuota de la escala sobre la base, minorada en la cuota de la
  # escala sobre la parte de la base que corresponde al mínimo personal y familiar.
  # La cuota es la resta de dos importes de escala, ambos ya redondeados al céntimo
  # por `Fiscal_math.ProgressiveScale`: no hay cadena en `decimal` que arrastrar
  # (ADR 003 §3.c.2).
  label regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax equals
    base_scale.scale_gross_tax - minimum_scale.scale_gross_tax

  # Art. 75: escala aplicada separadamente a las anualidades y al resto de la base
  # liquidable general, con minoración del mínimo incrementado en 1.980 euros y «sin
  # que pueda resultar negativa como consecuencia de tal minoración».
  label food_annuities_specialty_art_75
  exception regional_general_gross_tax_rule_art_74_1
  definition regional_general_gross_tax
  under condition art_75_applies
  consequence equals
    Money.max of $0,
      (food_annuities_scale.scale_gross_tax
        + remaining_general_base_scale.scale_gross_tax
        - art_75_minimum_scale.scale_gross_tax)

  # Art. 74.2: tipo medio de gravamen general autonómico, «expresado con dos
  # decimales». Se devuelve como fracción en [0, 1] —dos decimales del porcentaje son
  # cuatro de la fracción—, que es la única representación del tipo en el proyecto
  # (ADR 003 §3.e.2, divergencia D-4). El cociente no existe cuando no hay base
  # liquidable general, y el precepto no define entonces ningún tipo medio: se
  # devuelve `Absent` en lugar de inventar un valor (ADR 003 §3.e.4, divergencia D-5).
  definition regional_general_average_tax_rate equals
    if general_taxable_base <= $0 then Absent
    else
      Present content
        (Decimal.round_to_decimal of
          ((decimal of regional_general_gross_tax) / (decimal of general_taxable_base)), 4)
```

## 3. Escala del ahorro (art. 76 LIRPF)

Los números 1.º y 2.º del art. 76 siguen el esquema del art. 74.1: la escala se aplica a la base
liquidable del ahorro y la cuantía se minora en la que resulta de aplicarla a la parte de esa base que
corresponde al mínimo, que el art. 56.2 deja en el ahorro solo por el resto que no cabe en la base
general. La tabla no se duplica: se toma la que publica `State_gross_tax.StateSavingsScale`. El art.
76 no lleva cláusula de no negatividad porque esa parte nunca supera la base a la que se aplica
(`minimum_in_savings_base` es una entrada ya recortada por el art. 56.2).

```catala
scope MurciaSavingsScale:
  # Art. 76.1.º: la escala sobre toda la base liquidable del ahorro. Se pide al
  # sub-scope con el mínimo en $0 para obtener la cuota de la escala sobre la base,
  # sin la minoración del número 2.º.
  definition savings_scale_source.savings_taxable_base equals savings_taxable_base
  definition savings_scale_source.minimum_in_savings_base equals $0

  # Art. 76.2.º: cuota de la escala sobre la parte de la base correspondiente al
  # mínimo, que es la minoración que el precepto resta. Se obtiene aplicando la
  # misma tabla a esa parte con el mínimo en $0, sin volver a escribir los tramos.
  definition regional_savings_minimum_tax equals
    (output of State_gross_tax.StateSavingsScale with {
      -- savings_taxable_base: minimum_in_savings_base
      -- minimum_in_savings_base: $0
    }).savings_base_gross_tax

  # Art. 76.1.º y 2.º: cuota de la base del ahorro, minorada en la cuota de la escala
  # sobre la parte correspondiente al mínimo. La resta es exacta sobre dos importes de
  # escala ya redondeados al céntimo (ADR 003 §3.c.2).
  label regional_savings_gross_tax_rule_art_76
  definition regional_savings_gross_tax equals
    savings_scale_source.savings_base_gross_tax - regional_savings_minimum_tax
```

## 4. Cuota íntegra autonómica (art. 73 LIRPF)

El art. 73 suma las dos cuotas. `MurciaGrossTax` compone el reparto del mínimo del art. 56.2 una sola
vez —invocando `MurciaMinimumAllocation` en línea, sin duplicar sus reglas— y lo pasa a las dos
escalas, igual que `State_gross_tax.StateGrossTax` hace con el del mínimo estatal.

```catala
scope MurciaGrossTax:
  # Art. 56.2: reparto del mínimo entre las dos bases liquidables. La spec congelada
  # no declara el sub-scope, así que se invoca en línea: el reparto se calcula una
  # sola vez y con las mismas reglas que publica `MurciaMinimumAllocation`.
  definition minimum_in_general_base equals
    (output of MurciaMinimumAllocation with {
      -- general_taxable_base: general_taxable_base
      -- savings_taxable_base: savings_taxable_base
      -- state_personal_and_family_allowance: state_personal_and_family_allowance
    }).minimum_in_general_base

  definition minimum_in_savings_base equals
    (output of MurciaMinimumAllocation with {
      -- general_taxable_base: general_taxable_base
      -- savings_taxable_base: savings_taxable_base
      -- state_personal_and_family_allowance: state_personal_and_family_allowance
    }).minimum_in_savings_base

  # Art. 74.1 y art. 75 sobre la base liquidable general.
  definition general_scale.general_taxable_base equals general_taxable_base
  definition general_scale.minimum_in_general_base equals minimum_in_general_base
  definition general_scale.food_annuities_to_children equals
    food_annuities_to_children
  definition general_scale.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 76 sobre la base liquidable del ahorro.
  definition savings_scale.savings_taxable_base equals savings_taxable_base
  definition savings_scale.minimum_in_savings_base equals minimum_in_savings_base

  # Art. 73: la cuota íntegra autonómica es la suma de las cuantías resultantes de
  # aplicar los tipos de los arts. 74 y 76 a las bases liquidables general y del
  # ahorro, respectivamente.
  label regional_gross_tax_rule_art_73
  definition regional_general_gross_tax equals
    general_scale.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    savings_scale.regional_savings_gross_tax

  definition regional_gross_tax equals
    regional_general_gross_tax + regional_savings_gross_tax
```

## 5. Notas de modelado

1. **Precondiciones del llamador.** `general_taxable_base` y `savings_taxable_base` son bases
   liquidables de los arts. 50.1 y 50.2 LIRPF. La general puede ser negativa (arts. 48.a y 50.3) y su
   tratamiento está en el módulo: `MurciaMinimumAllocation` la acota a `$0` al repartir el mínimo
   (párrafo tercero del art. 56.2) y `Fiscal_math.ProgressiveScale` no grava importe alguno por debajo
   de `$0`, de modo que una base negativa da cuota cero y tipo medio `Absent`. Un mínimo negativo o una
   lista de tramos incoherente son errores de quien llama (ADR 003 §4.4).
2. **Art. 74.1.2.º — cuota de la base menos cuota del mínimo.** La cuota de la base liquidable general
   es `escala(base) − escala(parte de la base correspondiente al mínimo)`, literalmente el número 1.º
   seguido del número 2.º. No se simplifica a `escala(base − mínimo)` aunque el resultado coincida para
   una escala progresiva: el texto manda aplicar la escala dos veces y la diferencia es lo que
   `Fiscal_math.ProgressiveScale` devuelve en cada aplicación, con su redondeo por tramo.
3. **Art. 75 — anualidades por alimentos.** La especialidad exige tres hechos: que se satisfagan
   anualidades del art. 7.k por importe positivo, que los hijos no tengan derecho al mínimo por
   descendientes del art. 58 y que el importe de las anualidades sea **inferior** a la base liquidable
   general. El mínimo de la minoración se incrementa en 1.980 euros y se recorta a la base. La cláusula
   «sin que pueda resultar negativa» se aplica con `Money.max` sobre el resultado de la excepción, no
   con una condición negativa sobre otra regla (`AGENTS.md` §1.2).
4. **Art. 74.2 — tipo medio de gravamen.** Se divide la cuota del apartado 1 por la base liquidable
   general y se expresa el cociente como fracción en `[0, 1]` con cuatro decimales
   (`Decimal.round_to_decimal`): los dos decimales del porcentaje que pide el precepto son cuatro de la
   fracción (`9,42 %` = `0.0942`), de modo que el resultado es el mismo y la unidad es la única que usa
   el proyecto (ADR 003 §3.e.2, divergencia D-4). El cociente no existe con base cero y la ley no fija
   entonces ningún tipo medio, así que la salida es `optional of decimal` con `Absent` en ese único
   caso y en el de base negativa (ADR 003 §3.e.4, divergencia D-5).
5. **Art. 76 — la escala del ahorro no se modula por Comunidad.** Se consume la tabla que publica
   `State_gross_tax.StateSavingsScale`; la única intervención autonómica en la base del ahorro es la
   parte del mínimo del art. 56.3 que el art. 56.2 le atribuye, y esa parte entra como `input` ya
   repartida. La cuota de la escala sobre esa parte se obtiene de la misma tabla en línea, de modo que
   el número 2.º del art. 76 y el número 2.º del art. 66.1 no pueden divergir.
6. **Redondeo.** Todas las cuotas se obtienen de `Fiscal_math.ProgressiveScale` y su redondeo es el
   nativo de `money` en Catala 1.3.2, documentado en `src/core/fiscal_types.catala_en.md` §4: cada
   producto redondea al céntimo. La cuota autonómica es la resta de dos importes de escala y la suma
   del art. 73 de dos cuotas; las tres operaciones son exactas sobre importes ya redondeados, así que
   no hay cadena en `decimal` que arrastrar (ADR 003 §3.c.2 y §3.d.1). El único redondeo propio del
   módulo es el del tipo medio (nota 4), que es un tipo y no un importe.
7. **Art. 73 — la cuota de cada tipo de renta.** Además de la suma, `MurciaGrossTax` publica la cuota
   de la base liquidable general y la de la del ahorro, que son las que el art. 80.2 necesita para
   diferenciar el tipo de gravamen de cada tipo de renta (ADR 003 §3.e.5).
