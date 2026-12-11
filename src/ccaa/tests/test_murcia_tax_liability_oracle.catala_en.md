> Using Murcia_tax_liability

# Tests (Oracle) — W2-MU-18 Cuota íntegra y cuota líquida autonómicas de la Región de Murcia

Oracle ciego del ticket `W2-MU-18` (arts. 73 y 77 LIRPF, con la escala del art. 2 del Decreto
Legislativo 1/2010). Los valores esperados de este fichero están deducidos a mano del texto fijado,
con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo ni de
su test (`AGENTS.md` §5.2): si un caso falla, el hallazgo es que el módulo o la spec están mal y se
escala con el cierre JSON, nunca se ajusta el caso.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56,
73, 74, 75 y 76 LIRPF, y `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`) para el art. 2 del Decreto Legislativo 1/2010. La
interfaz que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/murcia.json`, con
huella `f1ab541bdd5a16762f8a3033dbb8e53731c051bc2dcc542ee6f83136b40b0388`: un *scope*
`MurciaTaxLiability` con siete entradas, cuatro `internal` y seis salidas `money`.

`gross_tax_scope` es un subscope `Murcia_scale.MurciaGrossTax` cuyas cinco entradas tienen el mismo
nombre que cinco de las entradas homónimas de este *scope* (`general_taxable_base`,
`savings_taxable_base`, `state_personal_and_family_allowance`, `food_annuities_to_children` y
`children_entitled_to_descendants_allowance`). Los casos definen **solo** las entradas de
`MurciaTaxLiability`: que las cinco lleguen al subscope es contrato del módulo, y un caso que las
definiera dos veces no probaría nada sobre ese enlace. El reparto del mínimo del art. 56.2 y la
aplicación de la escala son de ese subscope (`W2-MU-01`); aquí se prueba lo que publica este ticket:
el ajuste del mínimo del art. 56.3, la suma del art. 73 y la cuota líquida del art. 77.

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- general_taxable_base` y `-- savings_taxable_base`: bases liquidables general y del ahorro de los
  arts. 50 y 56.2 LIRPF, tal como las entrega `W1-14`, con su signo (arts. 48.a y 50.3).
- `-- state_personal_and_family_allowance`: mínimo personal y familiar **estatal** de los arts. 57 a
  60 LIRPF antes de la modulación del art. 56.3.
- `-- food_annuities_to_children`: anualidades por alimentos a favor de los hijos del art. 7.k) LIRPF
  (art. 75), ya calificadas.
- `-- children_entitled_to_descendants_allowance`: verdadero si los hijos tienen derecho al mínimo por
  descendientes del art. 58, que es la condición del art. 75.
- `-- article_68_2_to_68_5_deductions`: importe total de las deducciones de los apartados 2, 3, 4 y 5
  del art. 68 LIRPF ya con los límites y requisitos de situación patrimonial de los arts. 69 y 70
  resueltos por quien llama (art. 77.1.a).
- `-- regional_deductions`: una lista con el importe de cada deducción autonómica del capítulo I del
  título I del Decreto Legislativo 1/2010 y de su disposición transitoria única que el contribuyente
  aplica, cada una con sus límites y las incompatibilidades resueltas por quien llama (art. 77.1.b).

## 1. Texto fijado

Art. 73 LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas
2630–2633:

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Art. 77 LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas
2704–2723:

###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Las cuatro notas de consolidación que el BOE añade al art. 77 se transcriben aquí sin el `>` inicial,
porque en un `.catala_en.md` cualquier línea que empiece por ese carácter se lee como directiva de
módulo:

Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).

Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).

Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).

Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)

Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5

Art. 74 LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas
2634–2655:

###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

Sus notas de consolidación, también sin el `>` inicial:

Se modifica el apartado 1, con efectos desde 1 de enero de 2011, por el art. 62.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).

Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2010 por el art. 68.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)

Se modifica por la disposición final 2.9 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)

Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.

Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2009 por el art. 67.2 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)

Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2008 por el art. 67.2 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)

Art. 56.2 LIRPF, los tres párrafos que reparten el mínimo, copiados literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2104, 2106 y 2108:

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

Art. 75 LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas
2656–2658:

###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

## 2. Las dos tablas que alimentan el art. 73

Escala autonómica del art. 2 del Decreto Legislativo 1/2010, copiada literalmente de
`sources/ccaa/2026/murcia/BOE-A-2011-10542.md` líneas 723–729 (la vigente en 2026 es la del cuerpo
del art. 2, no la de la disposición adicional quinta, que solo rige en 2019, 2020, 2021 y 2022):

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto b. liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 11,20 |
| 20.200,00 | 2.050,75 | 13.800,00 | 13,30 |
| 34.000,00 | 3.886,15 | 26.000,00 | 17,90 |
| 60.000,00 | 8.540,15 | En adelante. | 22,50 |

Escala del ahorro del art. 76.1.º LIRPF, copiada literalmente de
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` líneas 2674–2680:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de la columna «Cuota íntegra», que es la prueba aritmética de que el límite de cada tramo
pertenece al tramo inferior (ADR 003 §1.2). Art. 2: 12.450,00 × 9,50 % = 1.182,75; 7.750,00 × 11,20 %
= 868,00 y 1.182,75 + 868,00 = 2.050,75; 13.800,00 × 13,30 % = 1.835,40 y 2.050,75 + 1.835,40 =
3.886,15; 26.000,00 × 17,90 % = 4.654,00 y 3.886,15 + 4.654,00 = 8.540,15. Art. 76: 6.000,00 × 9,5 %
= 570,00; 44.000,00 × 10,5 % = 4.620,00 y 570,00 + 4.620,00 = 5.190,00; 150.000,00 × 11,5 % =
17.250,00 y 5.190,00 + 17.250,00 = 22.440,00; 100.000,00 × 13,5 % = 13.500,00 y 22.440,00 + 13.500,00
= 35.940,00.

## 3. Convenciones que fijan los valores esperados

1. **No hay mínimo autonómico murciano.** El capítulo I del título I del Decreto Legislativo 1/2010
   solo tiene el art. 1 (deducciones) y el art. 2 (escala): la Comunidad no ha aprobado «incrementos
   o disminuciones» del art. 56.3 LIRPF. Por eso `regional_personal_and_family_allowance` es el
   mínimo estatal que entra por `state_personal_and_family_allowance` y
   `regional_allowance_adjustment` es `$0.00`, que es lo que el backlog anota en su nota 2.
2. **La cuota íntegra no se recalcula** (art. 73): este *scope* recibe del subscope
   `regional_general_gross_tax` y `regional_savings_gross_tax` y publica su suma. Los casos con
   `state_personal_and_family_allowance` a `$0.00` aíslan la escala; los del §6 y el §7 prueban la
   composición con el mínimo y con el art. 75.
3. **La cuota general es la escala sobre la base menos la escala sobre la parte de base que
   corresponde al mínimo** (art. 74.1.2.º), y esa parte la fija el art. 56.2: el mínimo entero si la
   base general lo supera, solo el importe de la base general si no, y la base del ahorro por el
   resto cuando la base general no existe. La minoración nunca deja la cuota negativa porque la parte
   del mínimo imputada a cada base no puede exceder esa base.
4. **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d):
   cada producto de la escala redondea a céntimos alejándose de cero y la cuota es la suma de
   importes ya redondeados, no el redondeo de la suma exacta. Por eso un exceso de `$0.01` en un
   tramo al 11,20 % produce `$0.00` (0,00112 €) y la cuota del límite no se mueve: los casos
   `u + 0,01` de los §4 y §5 esperan la misma cifra que el límite.
5. **El 50 % del art. 77.1.a) se arrastra en `decimal`** —la spec congelada declara las dos
   `internal` de la suma de deducciones como `decimal` y la cuota antes del suelo como `money`—, de
   modo que la cadena se convierte a `money` una sola vez, en el último paso (ADR 003 §3.c.1 y la
   nota de redondeo del backlog). Todos los casos de este fichero usan importes de deducción pares en
   céntimos, para que la mitad sea exacta y el valor esperado no dependa de dónde se redondea.
6. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo importe
   total a la cuota íntegra estatal (`State_deductions`, W1-16). Aquí solo se resta la mitad: con
   `$1,000.00` de deducciones del art. 68 la cuota baja `$500.00`, no `$1,000.00` (§8, caso D1).
7. **Deducciones fuera de dominio: acotado en `$0` por sumando separado** (ADR 003 §4.1, regla de
   las deducciones de la Oleada 2: «toda deducción en cuota (estatal o autonómica) es una minoración
   y su importe nunca es negativo»). El acotado alcanza al 50 % de `article_68_2_to_68_5_deductions`
   y a **cada** elemento de `regional_deductions`, y no a `regional_allowance_adjustment`, que no es
   una deducción (§10, casos X2 y X3).
8. **Suelo del art. 77.2.** «no podrá ser negativo» es una regla con su propio supuesto de hecho, no
   una condición negativa de la regla general: se modela con `label` y `exception` (`AGENTS.md`
   §1.2). El umbral `$0` se prueba en `-$0.01` (antes del suelo), `$0.00` y `$0.01` (§9).
9. **Clases de entrada del ticket** (`edge_classes: ["negative_money"]`): un importe negativo
   literal sobre una base (§10, X1), sobre el agregado del art. 68 y sobre un sumando autonómico
   (X2, X3); la lista vacía y la de un solo elemento se prueban en el §8 (D2, D4) y la ausencia de
   lista en los casos X.

## 4. Art. 73 con la escala del art. 2 — fronteras de los cuatro límites

El mínimo va a `$0.00` en todos los casos de este apartado, de modo que la cuota general es la
columna «Cuota íntegra» del art. 2 sin minoración (art. 74.1.2.º) y el ajuste del art. 56.3 queda a
`$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Base_Zero:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Base_Zero:
  # G0. Base liquidable general $0.00: ningún tramo aporta y la cuota íntegra es $0.00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_12450_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_12450_Minus_Cent:
  # G1. u - 0,01 del primer límite: 12.449,99 x 9,50 % = 1.182,74905 -> 1.182,75.
  definition result.general_taxable_base equals $12,449.99
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,182.75
  assertion result.regional_net_tax_liability = $1,182.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_12450:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_12450:
  # G2. Primer límite: 12.450,00 x 9,50 % = 1.182,75, la columna del BOE.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,182.75
  assertion result.regional_gross_tax = $1,182.75
  assertion result.regional_net_tax_liability = $1,182.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_12450_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_12450_Plus_Cent:
  # G3. u + 0,01: 0,01 x 11,20 % = 0,00112 -> $0.00; el límite pertenece al tramo inferior
  # y la cuota sigue en 1.182,75.
  definition result.general_taxable_base equals $12,450.01
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,182.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_20200_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_20200_Minus_Cent:
  # G4. u - 0,01 del segundo límite: 1.182,75 + 7.749,99 x 11,20 % = 1.182,75 + 867,99888
  # -> 1.182,75 + 868,00 = 2.050,75.
  definition result.general_taxable_base equals $20,199.99
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,050.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_20200:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_20200:
  # G5. Segundo límite: 1.182,75 + 7.750,00 x 11,20 % = 1.182,75 + 868,00 = 2.050,75.
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,050.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_20200_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_20200_Plus_Cent:
  # G6. u + 0,01: 0,01 x 13,30 % = 0,00133 -> $0.00 y la cuota sigue en 2.050,75.
  definition result.general_taxable_base equals $20,200.01
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,050.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_34000_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_34000_Minus_Cent:
  # G7. u - 0,01 del tercer límite: 2.050,75 + 13.799,99 x 13,30 % = 2.050,75 + 1.835,39867
  # -> 2.050,75 + 1.835,40 = 3.886,15.
  definition result.general_taxable_base equals $33,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,886.15

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_34000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_34000:
  # G8. Tercer límite: 2.050,75 + 13.800,00 x 13,30 % = 2.050,75 + 1.835,40 = 3.886,15.
  definition result.general_taxable_base equals $34,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,886.15

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_34000_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_34000_Plus_Cent:
  # G9. u + 0,01: 0,01 x 17,90 % = 0,00179 -> $0.00 y la cuota sigue en 3.886,15.
  definition result.general_taxable_base equals $34,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,886.15

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_60000_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_60000_Minus_Cent:
  # G10. u - 0,01 del cuarto límite: 3.886,15 + 25.999,99 x 17,90 % = 3.886,15 +
  # 4.653,99821 -> 3.886,15 + 4.654,00 = 8.540,15.
  definition result.general_taxable_base equals $59,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,540.15

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_60000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_60000:
  # G11. Cuarto límite: 3.886,15 + 26.000,00 x 17,90 % = 3.886,15 + 4.654,00 = 8.540,15.
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,540.15
  assertion result.regional_net_tax_liability = $8,540.15

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_60000_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Limit_60000_Plus_Cent:
  # G12. u + 0,01: 0,01 x 22,50 % = 0,00225 -> $0.00 y la cuota sigue en 8.540,15.
  definition result.general_taxable_base equals $60,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,540.15

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Mid_45000_55:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Mid_45000_55:
  # G13. Punto interior del cuarto tramo con fracción de céntimo: 3.886,15 +
  # (45.000,55 - 34.000,00) x 17,90 % = 3.886,15 + 1.969,09845 -> 3.886,15 + 1.969,10 =
  # 5.855,25.
  definition result.general_taxable_base equals $45,000.55
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $5,855.25

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_General_Scale_Top_100000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_General_Scale_Top_100000:
  # G14. Último tramo: 8.540,15 + 40.000,00 x 22,50 % = 8.540,15 + 9.000,00 = 17.540,15.
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $17,540.15
```

## 5. Art. 73 con la escala del ahorro del art. 76 — fronteras de sus cuatro límites

Mínimo a `$0.00`, de modo que la escala del ahorro se aplica a la base entera (art. 76.2.º sin
minoración).

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_6000_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_6000_Minus_Cent:
  # S1. u - 0,01 del primer límite: 5.999,99 x 9,5 % = 569,99905 -> 570,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $5,999.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_net_tax_liability = $570.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_6000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_6000:
  # S2. Primer límite: 6.000,00 x 9,5 % = 570,00, la columna del BOE.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_6000_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_6000_Plus_Cent:
  # S3. u + 0,01: 0,01 x 10,5 % = 0,00105 -> $0.00 y la cuota sigue en 570,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_50000_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_50000_Minus_Cent:
  # S4. u - 0,01 del segundo límite: 570,00 + 43.999,99 x 10,5 % = 570,00 + 4.619,99895
  # -> 570,00 + 4.620,00 = 5.190,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $49,999.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_50000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_50000:
  # S5. Segundo límite: 570,00 + 44.000,00 x 10,5 % = 570,00 + 4.620,00 = 5.190,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_50000_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_50000_Plus_Cent:
  # S6. u + 0,01: 0,01 x 11,5 % = 0,00115 -> $0.00 y la cuota sigue en 5.190,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_200000_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_200000_Minus_Cent:
  # S7. u - 0,01 del tercer límite: 5.190,00 + 149.999,99 x 11,5 % = 5.190,00 + 17.249,99885
  # -> 5.190,00 + 17.250,00 = 22.440,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $199,999.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_200000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_200000:
  # S8. Tercer límite: 5.190,00 + 150.000,00 x 11,5 % = 5.190,00 + 17.250,00 = 22.440,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_200000_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_200000_Plus_Cent:
  # S9. u + 0,01: 0,01 x 13,5 % = 0,00135 -> $0.00 y la cuota sigue en 22.440,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_300000_Minus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_300000_Minus_Cent:
  # S10. u - 0,01 del cuarto límite: 22.440,00 + 99.999,99 x 13,5 % = 22.440,00 +
  # 13.499,99865 -> 22.440,00 + 13.500,00 = 35.940,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $299,999.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_300000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_300000:
  # S11. Cuarto límite: 22.440,00 + 100.000,00 x 13,5 % = 22.440,00 + 13.500,00 = 35.940,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_300000_Plus_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Limit_300000_Plus_Cent:
  # S12. u + 0,01: 0,01 x 15 % = 0,0015 -> $0.00 y la cuota sigue en 35.940,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Top_400000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Savings_Scale_Top_400000:
  # S13. Último tramo: 35.940,00 + 100.000,00 x 15 % = 35.940,00 + 15.000,00 = 50.940,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $400,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $50,940.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_73_Sum_Of_Both_Bases:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_73_Sum_Of_Both_Bases:
  # A1. Art. 73: la cuota íntegra es la suma de las dos cuantías, cada una con su escala.
  # General: 2.050,75 + 9.800,00 x 13,30 % = 2.050,75 + 1.303,40 = 3.354,15.
  # Ahorro: 570,00 + 14.000,00 x 10,5 % = 570,00 + 1.470,00 = 2.040,00.
  # Suma: 3.354,15 + 2.040,00 = 5.394,15.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,354.15
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $5,394.15
  assertion result.regional_net_tax_liability = $5,394.15
```

## 6. Art. 56.2 y 74.1.2.º — el mínimo personal y familiar y su reparto entre bases

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Minimum_In_General_Base_30000:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Minimum_In_General_Base_30000:
  # M1. Art. 56.2, párrafo primero: la base general (30.000,00) supera el mínimo (5.550,00),
  # así que el mínimo entero forma parte de la base general y no toca la del ahorro.
  # Cuota general: 3.354,15 - (escala de 5.550,00 = 5.550,00 x 9,50 % = 527,25) = 2.826,90.
  # Sin mínimo autonómico: regional_personal_and_family_allowance = 5.550,00 y el ajuste $0.00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_personal_and_family_allowance = $5,550.00
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $2,826.90
  assertion result.regional_net_tax_liability = $2,826.90

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Minimum_Exceeds_General_Base:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Minimum_Exceeds_General_Base:
  # M2. Art. 56.2, párrafo segundo: con base general 3.000,00 y mínimo 5.550,00, el mínimo
  # forma parte de la base general por 3.000,00 y del ahorro por los 2.550,00 restantes; como
  # no hay base del ahorro, esa parte no se imputa a ninguna base (no existe la parte de una
  # base nula). Cuota general: escala(3.000,00) - escala(3.000,00) = 285,00 - 285,00 = 0,00.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_personal_and_family_allowance = $5,550.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Minimum_In_Savings_Base:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Minimum_In_Savings_Base:
  # M3. Art. 56.2, párrafo tercero: sin base general, el mínimo entero va a la base del
  # ahorro. Cuota del ahorro: escala(10.000,00) - escala(5.550,00) = (570,00 + 4.000,00 x
  # 10,5 % = 570,00 + 420,00 = 990,00) - 527,25 = 462,75.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_net_tax_liability = $462.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Minimum_Split_Between_Bases:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Minimum_Split_Between_Bases:
  # M4. Base general 6.000,00 por encima del mínimo de 5.550,00: el mínimo no toca el ahorro.
  # General: escala(6.000,00) = 570,00 menos 527,25 = 42,75.
  # Ahorro: escala(4.000,00) = 4.000,00 x 9,5 % = 380,00, sin minoración.
  # Cuota íntegra: 42,75 + 380,00 = 422,75.
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $42.75
  assertion result.regional_savings_gross_tax = $380.00
  assertion result.regional_gross_tax = $422.75
  assertion result.regional_net_tax_liability = $422.75
```

## 7. Art. 75 — anualidades por alimentos a favor de los hijos

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Food_Annuities_Art_75_Applies:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Food_Annuities_Art_75_Applies:
  # A1. Anualidades de 6.000,00 inferiores a la base general de 30.000,00 y sin derecho de los
  # hijos al mínimo por descendientes: la escala se aplica por separado.
  # Anualidades: escala(6.000,00) = 570,00.
  # Resto: escala(30.000,00 - 6.000,00 = 24.000,00) = 2.050,75 + 3.800,00 x 13,30 % =
  # 2.050,75 + 505,40 = 2.556,15. Suma: 570,00 + 2.556,15 = 3.126,15.
  # Minoración: escala(5.550,00 + 1.980,00 = 7.530,00) = 7.530,00 x 9,50 % = 715,35.
  # Cuota: 3.126,15 - 715,35 = 2.410,80 (positiva, así que el «sin que pueda resultar
  # negativa» del art. 75 no actúa).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,410.80
  assertion result.regional_net_tax_liability = $2,410.80

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Food_Annuities_Not_Applicable_Children_Entitled:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Food_Annuities_Not_Applicable_Children_Entitled:
  # A2. La misma base con derecho de los hijos al mínimo por descendientes: el art. 75 no se
  # aplica y la cuota es la del art. 74.1, 3.354,15 - 527,25 = 2.826,90.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,826.90
```

## 8. Art. 77.1 — las dos deducciones y la lista de deducciones autonómicas

Cuota íntegra de partida en todos los casos: base general 30.000,00 con mínimo 5.550,00, es decir
`$2,826.90` (M1).

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_Half_Of_Article_68:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_Half_Of_Article_68:
  # D1. Art. 77.1.a): la mitad del importe total del art. 68. 1.000,00 x 50 % = 500,00.
  # 2.826,90 - 500,00 = 2.326,90. Con la lista autonómica vacía, la única minoración es esa.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_gross_tax = $2,826.90
  assertion result.regional_net_tax_liability = $2,326.90

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_Regional_Singleton_List:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_Regional_Singleton_List:
  # D2. Lista de un solo elemento: una deducción autonómica de 300,00 (art. 77.1.b).
  # 2.826,90 - 300,00 = 2.526,90.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$300.00]
  assertion result.regional_net_tax_liability = $2,526.90

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_Half_Plus_Two_Regional_Deductions:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_Half_Plus_Two_Regional_Deductions:
  # D3. Las dos letras del art. 77.1 a la vez: mitad del art. 68 = 1.000,00 x 50 % = 500,00;
  # deducciones autonómicas 300,00 + 825,50 = 1.125,50.
  # 2.826,90 - 500,00 - 1.125,50 = 1.201,40.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$300.00; $825.50]
  assertion result.regional_net_tax_liability = $1,201.40

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_No_Deductions:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_No_Deductions:
  # D4. Lista vacía y agregado del art. 68 a cero: la cuota líquida es la íntegra. Es también
  # el extremo inferior del recorrido de la lista.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_gross_tax = $2,826.90
  assertion result.regional_net_tax_liability = $2,826.90
```

## 9. Art. 77.2 — el suelo `$0` y su frontera de un céntimo

Cuota íntegra de partida: base general 12.450,00 sin mínimo, es decir `$1,182.75` (G2).

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_Floor_Zero_Exact:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_Floor_Zero_Exact:
  # F1. Umbral $0 en el punto exacto: la mitad del art. 68 es 2.365,50 x 50 % = 1.182,75, que
  # agota la cuota íntegra. 1.182,75 - 1.182,75 = 0,00, que ya no es negativo.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,365.50
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_Floor_Plus_One_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_Floor_Plus_One_Cent:
  # F2. u + 0,01: la mitad es 2.365,48 x 50 % = 1.182,74 y la cuota queda en 0,01, que el
  # suelo del art. 77.2 no toca.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,365.48
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_Floor_Minus_One_Cent:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_Floor_Minus_One_Cent:
  # F3. u - 0,01: la mitad es 2.365,52 x 50 % = 1.182,76 y la cuota antes del suelo sería
  # -0,01. El apartado 2 la deja en 0,00: el suelo es una regla con su propio supuesto
  # (label/exception), no un recorte de la regla general.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,365.52
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Art_77_Regional_Deductions_Exceed_Gross_Tax:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Art_77_Regional_Deductions_Exceed_Gross_Tax:
  # F4. Las deducciones autonómicas superan la cuota íntegra: 6.000,00 x 50 % = 3.000,00 más
  # 0,00 de la lista. 2.826,90 - 3.000,00 = -173,10, que el art. 77.2 deja en 0,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $6,000.00
  definition result.regional_deductions equals [$0.00]
  assertion result.regional_gross_tax = $2,826.90
  assertion result.regional_net_tax_liability = $0.00
```

## 10. Clases de entrada — `negative_money`

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Negative_General_Base:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Negative_General_Base:
  # X1. Base liquidable general negativa (arts. 48.a y 50.3 LIRPF): no se grava, la cuota
  # íntegra es 0,00 y la líquida también. Con mínimo 0,00 no hay parte del mínimo que imputar.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Negative_Deductions_Do_Not_Raise_Liability:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Negative_Deductions_Do_Not_Raise_Liability:
  # X2. Un agregado del art. 68 negativo (-1.000,00) daría una mitad de -500,00 y una
  # deducción autonómica negativa de -500,00 restaría de la cuota al revés. ADR 003 §4.1:
  # toda deducción en cuota es una minoración y nunca es negativa, así que las dos se acotan
  # en 0,00 y la cuota líquida es la íntegra, 1.182,75.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals [-$500.00]
  assertion result.regional_gross_tax = $1,182.75
  assertion result.regional_net_tax_liability = $1,182.75

#[test]
declaration scope Test_Oracle_Murcia_W2MU18_Negative_Regional_Summand_Not_Subtracted:
  output result scope Murcia_tax_liability.MurciaTaxLiability

scope Test_Oracle_Murcia_W2MU18_Negative_Regional_Summand_Not_Subtracted:
  # X3. El acotado en $0 es por sumando: 100,00 - 200,00 no son -100,00 que sumen a la cuota,
  # sino 100,00 + 0,00 = 100,00. 1.182,75 - 100,00 = 1.082,75.
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$100.00; -$200.00]
  assertion result.regional_net_tax_liability = $1,082.75
```
