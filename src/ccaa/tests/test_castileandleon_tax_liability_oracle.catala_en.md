> Using CastileAndLeon_tax_liability

# Tests (Oracle) — W2-CL-15 Cierre de la comunidad: cuota líquida autonómica y modulación del mínimo personal y familiar

Oracle ciego del ticket `W2-CL-15` (arts. 56.3, 73 y 77 LIRPF, con el mínimo autonómico del art. 1 bis
y las deducciones del art. 2 del Decreto Legislativo 1/2013 de Castilla y León). Los valores esperados
de este fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a cada caso, y
**no** proceden de ninguna ejecución del módulo ni de sus tests (`AGENTS.md` §5.2). Si un caso falla, el
hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56,
73, 74, 75, 76 y 77 LIRPF, y `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(BOCL-h-2013-90254, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`) para los arts. 1, 1 bis y 2 del
Decreto Legislativo 1/2013. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/castilla_y_leon.json`, con huella
`ab4eec8043887f68719298057e0f50491c6ff86f9f271d26210e9b3405473a86`: un *scope*
`CastileAndLeonTaxLiability` con ocho entradas, tres `internal` y cuatro salidas de tipo `money`.

`gross_tax_scope` es un subscope `CastileAndLeon_scale.CastileAndLeonGrossTax` cuyas cinco entradas
(`general_taxable_base`, `savings_taxable_base`, `regional_personal_and_family_allowance`,
`food_annuities_to_children` y `children_entitled_to_descendants_allowance`) tienen el mismo nombre que
las cinco entradas homónimas de este *scope*. Los casos definen **solo** las entradas de
`CastileAndLeonTaxLiability`: que las cinco lleguen al subscope es contrato del módulo, y un caso que las
definiera dos veces no probaría nada sobre ese enlace. El reparto del mínimo del art. 56.2 y las escalas
de los arts. 74 y 76 los hace ese subscope (`W2-CL-01`), de modo que aquí se prueba lo que este ticket
publica: el ajuste del art. 56.3, la suma del art. 73 y la cuota líquida del art. 77.

## 1. Texto fijado

### 1.1 Art. 77 LIRPF, cuota líquida autonómica — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2704-2723`

```text
###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

<small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

<small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>
```

### 1.2 Art. 73 LIRPF, cuota íntegra autonómica — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2633`

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### 1.3 Art. 56 LIRPF, mínimo personal y familiar — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2100-2115`

```text
###### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

<small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>
```

### 1.4 Art. 2 del Decreto Legislativo 1/2013, deducciones sobre la cuota íntegra autonómica — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:176-198`

```text
###### Artículo 2. Deducciones sobre la cuota íntegra autonómica.

1\. Se establecen, sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, y en los términos previstos en los artículos 3 al 9 de este texto refundido, las siguientes deducciones:

– Por familia numerosa.

– Por nacimiento o adopción.

– Por cuidado de hijos menores.

– Por discapacidad.

– En materia de vivienda.

– Para el fomento del emprendimiento.

– Para la recuperación del patrimonio cultural y natural, por donaciones a fundaciones y para el fomento de la investigación, el desarrollo y la innovación y para el fomento de la movilidad sostenible.

2\. La aplicación de las deducciones establecidas en el apartado anterior se rige por las normas comunes previstas en el artículo 10.

<small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2019, por el art. 1.1 de la Ley 1/2019, de 14 de febrero. [Ref. BOE-A-2019-2864](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-2864)</small>
```

### 1.5 Las dos tablas que alimentan el art. 73

Art. 1 del Decreto Legislativo 1/2013, escala autonómica de la base liquidable general —
`sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:110-126`:

```text
###### Artículo 1. Escala autonómica.

La base liquidable general será gravada a los tipos de la siguiente escala autonómica:

| Base liquidable Hasta euros | Cuota íntegra Euros | Resto base liquidable Hasta euros | Tipo aplicable Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 9,0 |
| 12.450,00 | 1.120,5 | 7.750,00 | 12,0 |
| 20.200,00 | 2.050,5 | 15.000,00 | 14,0 |
| 35.200,00 | 4.150,5 | 18.207,20 | 18,5 |
| 53.407,20 | 7.518,83 | En adelante | 21,5» |
```

Art. 76.1.º LIRPF, tipo de gravamen del ahorro — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2686`:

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

## 2. Contrato de las entradas, con su cita

Las entrega el llamador, ya resueltas, tal como las declara la `catala-metadata` congelada:

- `-- regional_personal_and_family_allowance`: mínimo personal y familiar **autonómico** ya sumado,
  art. 1 bis del Decreto Legislativo 1/2013 (5.550,00 del contribuyente más sus incrementos).
- `-- state_personal_and_family_allowance`: mínimo personal y familiar **estatal antes de la modulación**
  del art. 56.3, arts. 57 a 60 LIRPF (5.550,00 del contribuyente más sus incrementos).
- `-- general_taxable_base` y `-- savings_taxable_base`: bases liquidables de los arts. 50 y 56.2 LIRPF,
  tal como las entrega `W1-14`, con su signo.
- `-- food_annuities_to_children`: anualidades por alimentos a favor de los hijos del art. 7.k) LIRPF
  (art. 75).
- `-- children_entitled_to_descendants_allowance`: verdadero si los hijos tienen derecho al mínimo por
  descendientes del art. 58, que es la condición negativa del art. 75.
- `-- article_68_2_to_68_5_deductions`: importe total de las deducciones de los apartados 2, 3, 4 y 5 del
  art. 68 LIRPF ya con los límites de los arts. 69 y 70 resueltos por quien llama (art. 77.1.a).
- `-- regional_deductions`: una lista con el importe de cada deducción autonómica del capítulo I del
  título I del Decreto Legislativo 1/2013 que el contribuyente aplica, cada una con sus límites y las
  incompatibilidades resueltas por quien llama (art. 77.1.b).

## 3. Convenciones que fijan los valores esperados

1. **El ajuste del art. 56.3 es la diferencia entre el mínimo autonómico y el estatal, con su signo y sin
   recorte.** El precepto dice «incrementados o disminuidos … en los importes … aprobados por la Comunidad
   Autónoma» y la spec congelada lo cierra: «su diferencia es el ajuste del art. 56.3». No es una
   deducción, así que no se acota en `$0` (ADR 003 §4.1 reserva el recorte para las deducciones en cuota y
   para los supuestos que la ley acota expresamente: «Fuera de esos casos el signo se conserva y se ve»).
2. **El ajuste no entra en la cuota líquida.** El mínimo modula las escalas a través de `gross_tax_scope`
   (art. 74.1.2.º y art. 76.2.º LIRPF); `regional_allowance_adjustment` es una salida informativa para
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). Por eso los casos del §4 tienen las bases a
   `$0`: aíslan la resta sin fabricar una cuota.
3. **La cuota íntegra autonómica es la suma de las cuotas general y del ahorro** (art. 73). Este *scope*
   publica las dos partes por separado, no su suma: la suma se comprueba en `regional_net_tax_liability`
   con las deducciones a `$0` (§5, §6 y §10).
4. **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2): en el límite `u` la cuota es
   exactamente la de la columna «Cuota íntegra» del BOE. Las cuatro filas cierran con la aritmética de la
   tabla, en céntimos: 12.450,00 × 9,0 % = 1.120,50; 1.120,50 + 7.750,00 × 12,0 % = 1.120,50 + 930,00 =
   2.050,50; 2.050,50 + 15.000,00 × 14,0 % = 2.050,50 + 2.100,00 = 4.150,50; y 4.150,50 + 18.207,20 ×
   18,5 % = 4.150,50 + 3.368,33 (3.368,332 redondeado al céntimo) = 7.518,83. La del ahorro: 6.000,00 ×
   9,5 % = 570,00; 570,00 + 44.000,00 × 10,5 % = 570,00 + 4.620,00 = 5.190,00; 5.190,00 + 150.000,00 ×
   11,5 % = 22.440,00; 22.440,00 + 100.000,00 × 13,5 % = 35.940,00.
5. **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` y ADR 003 §3.d.2): cada
   producto de una escala redondea al céntimo alejándose de cero y la cuota de una escala es la suma de
   importes ya redondeados. Consecuencia que los casos del §5 y del §6 dejan escrita: mover la base un
   céntimo por encima de un límite **no** mueve la cuota, porque el producto de ese céntimo por el tipo
   (0,01 × 21,5 % = 0,00215; 0,01 × 10,5 % = 0,00105) redondea a 0,00.
6. **La cuota general es la diferencia de dos importes de escala** (art. 74.1.2.º, nota de la spec
   congelada): escala de la base liquidable general menos escala de la parte de esa base que corresponde
   al mínimo autonómico del art. 56.2. Con el mínimo del contribuyente, escala(5.550,00) = 499,50; con el
   mínimo en la base del ahorro y base general nula, escala del ahorro(5.550,00) = 527,25.
7. **Mínimo de referencia `$5,550.00`.** Es el importe del art. 1 bis.1.a) del Decreto Legislativo 1/2013
   y coincide con el art. 57.1 LIRPF, así que los casos usan `$5,550.00` en las dos entradas salvo donde
   se aísla otra cifra. **Las dos tablas de mínimos son iguales importe a importe** (art. 1 bis frente a
   los arts. 57 a 60 LIRPF: 5.550; +1.150 y +1.400 por edad; 2.400/2.700/4.000/4.500 por descendientes y
   +2.800 por menor de tres años; 1.150/+1.400 por ascendientes; 3.000/9.000/+3.000 por discapacidad), de
   modo que el ajuste del art. 56.3 vale `$0.00` en todo caso legalmente alcanzable en 2026 y solo las
   entradas artificiales del §4 lo mueven. Es la comprobación que el §4 deja escrita.
8. **El 50 % del art. 77.1.a) se lleva en `money`** —la spec congelada declara `internal
   regional_half_of_article_68_deductions content money`, igual que `State_deductions.StateNetTaxLiability`
   del art. 67.1.b), W1-16—, así que redondea una sola vez al céntimo alejándose de cero y el medio céntimo
   sube: `$0.01 × 50 % = 0,005 → $0.01` y `$0.03 × 50 % = 0,015 → $0.02` (ADR 004 §9).
9. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo importe total a
   la cuota íntegra estatal (`State_deductions`, W1-16). Aquí solo se resta la mitad: con `$1,000.00` de
   deducciones del art. 68 la cuota baja `$500.00`, no `$1,000.00`.
10. **Suelo `$0` en cada sumando** (ADR 003 §4.1, y la chuleta del rol: «Suelo `$0` en toda deducción y en
    **cada sumando** por separado»). Se aplica al 50 % de `article_68_2_to_68_5_deductions` y a **cada**
    elemento de `regional_deductions`, que son deducciones una a una: un elemento negativo aporta `$0.00`
    al total, no resta. No se aplica a `regional_allowance_adjustment`, que no es una deducción (§3.1).
11. **Suelo del art. 77.2.** «no podrá ser negativo» es una regla con su propio supuesto de hecho, no una
    condición negativa de la regla general: se modela con `label` y `exception` (`AGENTS.md` §1.2). La
    frontera del umbral `$0` del backlog se prueba en `-$0.01`, `$0.00` y `$0.01` de resultado antes del
    suelo (§9), y el importe negativo literal del §8 cubre la clase de entrada `negative_money`.

## 4. Art. 56.3 — el ajuste del mínimo personal y familiar

Bases a `$0.00` para aislar la resta: sin bases no hay escala que aplicar y las tres cuotas son `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Zero_Threshold:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Zero_Threshold:
  # A1. u del umbral $0: los dos mínimos coinciden, que es el caso legal de 2026 (§3.7).
  # 5.550,00 - 5.550,00 = 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Plus_One_Cent:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Plus_One_Cent:
  # A2. u + 0,01: el mínimo autonómico excede el estatal en un céntimo.
  # 5.550,01 - 5.550,00 = 0,01.
  definition result.regional_personal_and_family_allowance equals $5,550.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.01

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Minus_One_Cent:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Minus_One_Cent:
  # A3. u - 0,01: el mínimo autonómico queda un céntimo por debajo del estatal y el ajuste
  # conserva el signo (art. 56.3, «disminuidos»; §3.1). 5.549,99 - 5.550,00 = -0,01.
  definition result.regional_personal_and_family_allowance equals $5,549.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$0.01

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Complete_Minimum_Equal:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Complete_Minimum_Equal:
  # A4. Mínimo completo, importe a importe con las dos tablas de §3.7: contribuyente de 68 años,
  # tres descendientes (el primero de 2 años) y un ascendiente de 78 años.
  # Art. 1 bis del Decreto Legislativo 1/2013:
  #   5.550,00 + 1.150,00 (> 65) + 1.400,00 (> 75) = 8.100,00
  #   + 2.400,00 (1.er descendiente) + 2.800,00 (< 3 años) = 13.300,00
  #   + 2.700,00 (2.º) = 16.000,00 + 4.000,00 (3.º) = 20.000,00
  #   + 1.150,00 (ascendiente) + 1.400,00 (> 75) = 22.550,00
  # Arts. 57 a 60 LIRPF: las mismas cuantías, una a una, dan otros 22.550,00.
  # 22.550,00 - 22.550,00 = 0,00.
  definition result.regional_personal_and_family_allowance equals $22,550.00
  definition result.state_personal_and_family_allowance equals $22,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Negative_Not_Clamped:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Adjustment_Negative_Not_Clamped:
  # A5. El ajuste negativo se conserva (§3.1): un mínimo autonómico de 5.550,00 frente a un
  # mínimo estatal de 22.550,00 da 5.550,00 - 22.550,00 = -17.000,00. Acotarlo en $0 falsearía
  # la modulación del mínimo estatal. La cuota líquida, que sí tiene suelo, es $0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $22,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$17,000.00
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Art. 73 — la cuota íntegra general en los límites de la escala del art. 1

Mínimo autonómico de referencia `$5,550.00` (§3.7), base del ahorro a `$0.00` y sin deducciones. La cuota
general es escala(base) − escala(5.550,00) = escala(base) − 499,50 (art. 74.1.2.º y art. 56.2), y la
cuota líquida coincide con ella porque no hay deducciones.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_12450:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_12450:
  # B1. Límite del primer tramo: 12.450,00 × 9,0 % = 1.120,50 (columna del BOE).
  # 1.120,50 - 499,50 = 621,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $621.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $621.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Above_Limit_12450:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Above_Limit_12450:
  # B2. Límite + 0,01: 1.120,50 + 0,01 × 12,0 % = 1.120,50 + 0,0012, que redondea a 0,00 (§3.5):
  # 1.120,50 - 499,50 = 621,00, igual que en el límite.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $12,450.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $621.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_20200:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_20200:
  # B3. Límite del segundo tramo: 1.120,50 + 7.750,00 × 12,0 % = 2.050,50 (columna del BOE).
  # 2.050,50 - 499,50 = 1.551,00. Es la base con la que se prueban las deducciones (§7 a §9).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,551.00
  assertion result.regional_net_tax_liability = $1,551.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_35200:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_35200:
  # B4. Límite del tercer tramo: 2.050,50 + 15.000,00 × 14,0 % = 4.150,50 (columna del BOE).
  # 4.150,50 - 499,50 = 3.651,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $35,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,651.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Below_Limit_53407_20:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Below_Limit_53407_20:
  # B5. Límite - 0,01 del último tramo: 4.150,50 + 18.207,19 × 18,5 % = 4.150,50 + 3.368,33015,
  # que redondea a 3.368,33, de modo que la cuota es 7.518,83, la misma del límite (§3.4).
  # 7.518,83 - 499,50 = 7.019,33.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $53,407.19
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $7,019.33

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_53407_20:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Limit_53407_20:
  # B6. Límite del cuarto tramo, que cierra la escala: 4.150,50 + 18.207,20 × 18,5 % =
  # 4.150,50 + 3.368,33 = 7.518,83, exactamente la columna «Cuota íntegra» del BOE (§3.4).
  # 7.518,83 - 499,50 = 7.019,33.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $53,407.20
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $7,019.33

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Above_Limit_53407_20:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Above_Limit_53407_20:
  # B7. Límite + 0,01: 7.518,83 + 0,01 × 21,5 % = 7.518,83 + 0,00215, que redondea a 0,00 (§3.5).
  # 7.518,83 - 499,50 = 7.019,33.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $53,407.21
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $7,019.33

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Base_Below_Regional_Minimum:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_General_Scale_Base_Below_Regional_Minimum:
  # B8. Art. 56.2, segundo párrafo: con base liquidable general (5.000,00) inferior al mínimo
  # (5.550,00), el mínimo forma parte de la base general solo por el importe de esta última, de
  # modo que escala(5.000,00) - escala(5.000,00) = 450,00 - 450,00 = 0,00: la base general queda
  # íntegramente cubierta por el mínimo y no tributa. La base del ahorro es nula, así que el
  # resto del mínimo tampoco produce cuota.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 6. Art. 73 — la cuota íntegra del ahorro en los límites del art. 76 LIRPF

Base general `$20,200.00` (cuota general 1.551,00, §5 B3) para que el mínimo del art. 56.2 se consuma
entero en la base general y la del ahorro no soporte modulación: la cuota del ahorro es escala(base del
ahorro) sin más (art. 76.2.º).

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Below_Limit_6000:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Below_Limit_6000:
  # C1. Límite - 0,01 del primer tramo: 5.999,99 × 9,5 % = 569,99905, que redondea a 570,00,
  # la columna del BOE. Cuota líquida: 1.551,00 + 570,00 = 2.121,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $5,999.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_6000:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_6000:
  # C2. Límite del primer tramo: 6.000,00 × 9,5 % = 570,00 (columna del BOE).
  # Cuota líquida: 1.551,00 + 570,00 = 2.121,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,551.00
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_net_tax_liability = $2,121.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Above_Limit_6000:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Above_Limit_6000:
  # C3. Límite + 0,01: 570,00 + 0,01 × 10,5 % = 570,00 + 0,00105, que redondea a 0,00 (§3.5).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $6,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_50000:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_50000:
  # C4. Límite del segundo tramo: 570,00 + 44.000,00 × 10,5 % = 570,00 + 4.620,00 = 5.190,00
  # (columna del BOE).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Above_Limit_50000:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Above_Limit_50000:
  # C5. Límite + 0,01: 5.190,00 + 0,01 × 11,5 % = 5.190,00 + 0,00115, que redondea a 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $50,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_200000:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_200000:
  # C6. Límite del tercer tramo: 5.190,00 + 150.000,00 × 11,5 % = 22.440,00 (columna del BOE).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $200,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_300000:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Savings_Scale_Limit_300000:
  # C7. Límite del cuarto tramo, que cierra la escala: 22.440,00 + 100.000,00 × 13,5 % =
  # 35.940,00 (columna del BOE).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00
```

## 7. Art. 77.1.a) — el 50 % de las deducciones de los apartados 2 a 5 del art. 68

Base general `$20,200.00` (cuota íntegra 1.551,00, §5 B3) y base del ahorro a `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Half_Article_68_Deductions:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Half_Article_68_Deductions:
  # D1. «El 50 por ciento del importe total»: 1.000,00 × 50 % = 500,00.
  # 1.551,00 - 500,00 = 1.051,00. La otra mitad la resta el art. 67.1.b) al Estado (§3.9).
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,051.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Half_Rounds_Half_Cent_Up:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Half_Rounds_Half_Cent_Up:
  # D2. El medio céntimo sube en `money` (§3.8): 0,01 × 50 % = 0,005 → 0,01.
  # 1.551,00 - 0,01 = 1.550,99.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,550.99

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Half_Rounds_One_and_Half_Cents_Up:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Half_Rounds_One_and_Half_Cents_Up:
  # D3. 0,03 × 50 % = 0,015 → 0,02 (el medio céntimo sube, §3.8).
  # 1.551,00 - 0,02 = 1.550,98.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,550.98

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Half_Negative_Floored:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Half_Negative_Floored:
  # D4. Clase de entrada `negative_money`: un importe de deducciones negativo es un dato fuera
  # de dominio, y el suelo de ADR 003 §4.1 lo lleva a 0,00 antes de partir por la mitad (§3.10).
  # 1.551,00 - 0,00 = 1.551,00; sin el suelo la cuota subiría a 2.051,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,551.00
```

## 8. Art. 77.1.b) — la lista de deducciones autonómicas del art. 2

Base general `$20,200.00` (cuota íntegra 1.551,00, §5 B3), base del ahorro a `$0.00` y sin deducciones
del art. 68 LIRPF.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Empty_List:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Empty_List:
  # E1. Clase de entrada `empty_and_singleton_list`, extremo inferior: el contribuyente no aplica
  # ninguna deducción autonómica y el art. 77.1.b) no resta nada. 1.551,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,551.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Singleton_List:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Singleton_List:
  # E2. Clase de entrada `empty_and_singleton_list`, extremo superior: una sola deducción, la
  # general por familia numerosa del art. 3.1.a) del Decreto Legislativo 1/2013 (600 euros). El
  # caso usa 500,00 para que la resta sea distinguible de la del art. 68.
  # 1.551,00 - 500,00 = 1.051,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $1,051.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Multi_Item_List:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Multi_Item_List:
  # E3. Tres deducciones del art. 2 ya con sus límites: 1.200,00 + 300,50 + 0,00 = 1.500,50.
  # 1.551,00 - 1.500,50 = 50,50.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,200.00; $300.50; $0.00]
  assertion result.regional_net_tax_liability = $50.50

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Negative_Item_Floored:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Regional_Negative_Item_Floored:
  # E4. Clase de entrada `negative_money`: una deducción autonómica negativa es un dato fuera de
  # dominio y el suelo se aplica a cada sumando por separado (§3.10), no al total: el elemento de
  # -250,00 aporta 0,00 y el de 100,00 aporta 100,00. 1.551,00 - 100,00 = 1.451,00.
  # Si el suelo se aplicara al total (-150,00) la cuota saldría 1.701,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $1,451.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Both_Letters_Combined:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Both_Letters_Combined:
  # E5. Las dos letras del art. 77.1 a la vez: 500,00 de la letra a) (1.000,00 × 50 %) y 500,00 de
  # la b) (400,00 + 100,00). 1.551,00 - 500,00 - 500,00 = 551,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$400.00; $100.00]
  assertion result.regional_net_tax_liability = $551.00
```

## 9. Art. 77.2 — el suelo del resultado

Base general `$20,200.00`: cuota íntegra 1.551,00 sin deducciones. La frontera del umbral `$0` del
backlog se prueba en el resultado antes del suelo, en `-$0.01`, `$0.00` y `$0.01`.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Leaves_One_Cent:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Leaves_One_Cent:
  # F1. u + 0,01 del umbral $0: las deducciones dejan 1.551,00 - 1.550,99 = 0,01, que el suelo
  # no toca porque ya es positivo.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,550.99]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Exactly_Zero:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Exactly_Zero:
  # F2. u del umbral $0: las deducciones agotan la cuota exactamente (1.551,00) y el art. 77.2 no
  # tiene nada que recortar.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,551.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Excess_By_One_Cent:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Excess_By_One_Cent:
  # F3. u - 0,01 del umbral $0: 1.551,00 - 1.551,01 = -0,01 antes del suelo, y el art. 77.2
  # («no podrá ser negativo») lo lleva a 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,551.01]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Excess_Far:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Excess_Far:
  # F4. Deducciones muy por encima de la cuota: 1.551,00 - 5.000,00 = -3.449,00 antes del suelo,
  # que el art. 77.2 deja en 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$5,000.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Both_Letters:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Floor_Both_Letters:
  # F5. El suelo se aplica al resultado de las dos letras: 4.000,00 × 50 % = 2.000,00 de la a) y
  # 100,00 de la b) suman 2.100,00 frente a 1.551,00 de cuota íntegra: -549,00 antes del suelo,
  # que el art. 77.2 deja en 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $4,000.00
  definition result.regional_deductions equals [$100.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 10. Arts. 73 y 75 — las anualidades por alimentos llegan al subscope

El art. 75 LIRPF es una entrada de este *scope* (la spec congelada la declara), así que su contrato se
prueba aquí: con anualidades a favor de los hijos y sin derecho de estos al mínimo por descendientes, la
escala se aplica «separadamente al importe de las anualidades por alimentos y al resto de la base
liquidable general» y el mínimo que se resta del resultado se incrementa en 1.980,00 euros anuales.
Mínimo autonómico `$5,550.00` y base general `$20,200.00`, de modo que el mínimo entra entero en la base
general (art. 56.2) y escala(5.550,00) = 499,50.

```catala
#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Food_Annuities_Art_75_Applies:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Food_Annuities_Art_75_Applies:
  # G1. Anualidades de 2.000,00 (art. 7.k) y descendientes sin derecho al mínimo del art. 58:
  #   escala(2.000,00) = 180,00
  #   escala(18.200,00) = 1.120,50 + 5.750,00 × 12,0 % = 1.120,50 + 690,00 = 1.810,50
  #   suma = 1.990,50
  #   mínimo incrementado: 5.550,00 + 1.980,00 = 7.530,00; escala(7.530,00) = 677,70
  #   1.990,50 - 677,70 = 1.312,80, sin deducciones.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,312.80
  assertion result.regional_net_tax_liability = $1,312.80

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Food_Annuities_Children_Entitled:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Food_Annuities_Children_Entitled:
  # G2. La misma base y las mismas anualidades, pero con derecho de los hijos al mínimo por
  # descendientes: el art. 75 no aplica y rige el art. 74.1, 2.050,50 - 499,50 = 1.551,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $2,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,551.00

#[test]
declaration scope Test_Oracle_CastileAndLeon_W2CL15_Food_Annuities_Zero:
  output result scope CastileAndLeon_tax_liability.CastileAndLeonTaxLiability

scope Test_Oracle_CastileAndLeon_W2CL15_Food_Annuities_Zero:
  # G3. Sin anualidades, con la condición del art. 75 a falso: la cuota es la del art. 74.1 sin
  # incremento del mínimo. 2.050,50 - 499,50 = 1.551,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,551.00
  assertion result.regional_net_tax_liability = $1,551.00
```

## 11. Lo que este fichero no prueba, y por qué

- **El reparto del mínimo entre las dos bases** (art. 56.2) y **las escalas** de los arts. 74 y 76 los
  implementa `CastileAndLeon_scale` (W2-CL-01), que tiene su propio Oracle. Aquí solo se comprueba que las
  cinco entradas llegan al subscope y que la cuota que este publica es la que el art. 73 suma.
- **El prorrateo del art. 61 y las cuantías del art. 1 bis** llegan ya resueltos en las dos entradas de
  mínimo (`CastileAndLeon_minimum`, W2-CL-02, y `Minimo_personal`, W1-11).
- **Los límites e incompatibilidades de cada deducción autonómica** los resuelve su módulo (W2-CL-03 a
  W2-CL-14) y el Integrador compone la lista; aquí la lista entra ya depurada.
