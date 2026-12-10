> Using Madrid_housing_lease_deductions

# Tests (Oracle) — W2-M-07 Deducción por arrendamiento de vivienda habitual y por gastos derivados del arrendamiento de viviendas (arts. 8 y 8 bis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 8, 8 bis y 18.1.
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es
que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el
cierre JSON.

## Texto de partida (cita literal)

- Art. 8: «Los contribuyentes menores de cuarenta años podrán deducir el 30 por ciento, con un
  máximo de deducción de 1.237,20 euros, de las cantidades que hayan satisfecho en el período
  impositivo por el arrendamiento de su vivienda habitual. Solo se tendrá derecho a la deducción
  cuando las cantidades abonadas por el arrendamiento de la vivienda habitual superen el 20 por
  ciento de la base imponible, entendiendo como tal la suma de la base imponible general y la del
  ahorro del contribuyente.»
- Art. 8 bis: «Los contribuyentes que tengan inmuebles arrendados como vivienda podrán deducirse el
  10 por ciento de las cantidades satisfechas en el ejercicio por gastos de conservación y
  reparación, la formalización de contratos de arrendamiento, primas de seguros por daños e impagos
  y la obtención de certificados de eficiencia energética vinculados con tales arrendamientos, con
  un límite de deducción de 154,65 euros anuales.»
- Art. 18.1, párrafo primero: «Solo tendrán derecho a la aplicación de las deducciones establecidas
  en los artículos 6, 7 y 8 aquellos contribuyentes cuya base imponible, entendiendo como tal la
  suma de la base imponible general y la del ahorro, no sea superior a 26.414,22 euros en
  tributación individual o a 37.322,20 euros en tributación conjunta.»
- Art. 18.1, párrafo tercero: «[…] no se tendrá derecho a la aplicación de las deducciones
  contenidas en los artículos 4 y 8 cuando la suma de las bases imponibles de todos los miembros de
  la unidad familiar […] sea superior a 61.860 euros.»

## Cuentas a mano

Los dos porcentajes legales son finitos y el único tope es una cuantía de céntimos, así que **la
aritmética de los dos *scopes* es un solo producto seguido de un tope**, y la única fracción de
céntimo posible nace del 30 % y del 10 %. Todo se compone en `decimal` y se convierte a `money` una
sola vez (ADR 003 §3.d.1: al céntimo más próximo, mitad al alza).

### Art. 8 — 30 % de lo satisfecho, con tope de 1.237,20

El tope se alcanza cuando el 30 % de lo satisfecho llega a 1.237,20, es decir en
1.237,20 ÷ 30 % = **4.124,00 euros** exactos (4.124,00 × 0,3 = 1.237,20).

| Cantidades satisfechas | 30 % exacto en `decimal` | `money` | Efecto del tope |
| ---: | ---: | ---: | :--- |
| 0,00 | 0 | $0.00 | nada que deducir |
| 0,01 | 0,003 | $0.00 | por debajo del céntimo |
| 1.000,00 | 300,00 | $300.00 | tope no aplica |
| 1.111,11 | 333,333 | $333.33 | tercera cifra 3, baja |
| 1.234,55 | 370,365 | $370.37 | mitad exacta, al alza |
| 4.123,98 | 1.237,194 | $1.237,19 | **tope no aplica: un céntimo por debajo** |
| 4.123,99 | 1.237,197 | $1.237,20 | el redondeo ya llega al tope |
| 4.124,00 | 1.237,200 | $1.237,20 | **tope exacto** |
| 4.124,01 | 1.237,203 | $1.237,20 | el tope recorta 0,003 |
| 5.000,00 | 1.500,00 | $1.237,20 | el tope recorta 262,80 |
| 10.000,00 | 3.000,00 | $1.237,20 | el tope recorta 1.762,80 |
| 50.000,00 | 15.000,00 | $1.237,20 | el tope recorta 13.762,80 |

Comprobación del tope: 4.124,00 × 0,3 = 1.237,20 y 1.237,20 ÷ 0,3 = 4.124,00; los dos sentidos dan
el mismo céntimo, así que 4.124,00 es el punto `u` del umbral en la magnitud de entrada.

### Art. 8 — 20 % de la base imponible

La condición es `cantidades satisfechas > 20 % × (base general + base del ahorro)`, evaluada en
`decimal` (ADR 003 §3.a: en `money` el producto redondearía antes de comparar y desplazaría el
umbral un céntimo). Despejando, con 1.000,00 euros satisfechos la frontera está en una base
imponible de 1.000,00 ÷ 20 % = **5.000,00 euros**:

| Base general | Base del ahorro | Suma | 20 % exacto en `decimal` | ¿1.000,00 > 20 %? | Deducción |
| ---: | ---: | ---: | ---: | :--- | ---: |
| 4.999,99 | 0,00 | 4.999,99 | 999,998 | sí | $300.00 |
| 5.000,00 | 0,00 | 5.000,00 | 1.000,000 | **no (igual, no supera)** | $0 |
| 5.000,01 | 0,00 | 5.000,01 | 1.000,002 | no | $0 |
| 3.000,00 | 1.999,98 | 4.999,98 | 999,996 | sí | $300.00 |
| 3.000,00 | 2.000,00 | 5.000,00 | 1.000,000 | no | $0 |
| 0,00 | 0,00 | 0,00 | 0,000 | sí | $300.00 |
| −20.000,00 | 0,00 | −20.000,00 | −4.000,000 | sí | $300.00 con 1.000,00 |

La fila de 4.999,99 frente a la de 5.000,00 es el céntimo que separa las dos lecturas: con la
comparación en `money`, 20 % de 4.999,99 redondea a $1,000.00 y la deducción se perdería.

### Art. 8 bis — 10 % de los gastos, con límite de 154,65

El límite se alcanza cuando el 10 % de los gastos llega a 154,65, es decir en
154,65 ÷ 10 % = **1.546,50 euros** exactos (1.546,50 × 0,1 = 154,65).

| Gastos satisfechos | 10 % exacto en `decimal` | `money` | Efecto del límite |
| ---: | ---: | ---: | :--- |
| 0,00 | 0 | $0.00 | nada que deducir |
| 0,01 | 0,001 | $0.00 | por debajo del céntimo |
| 1.000,00 | 100,00 | $100.00 | límite no aplica |
| 1.000,04 | 100,004 | $100.00 | tercera cifra 4, baja |
| 1.000,05 | 100,005 | $100.01 | mitad exacta, al alza |
| 1.234,55 | 123,455 | $123.46 | mitad exacta, al alza |
| 1.546,40 | 154,640 | $154.64 | **un céntimo por debajo del límite** |
| 1.546,49 | 154,649 | $154.65 | el redondeo ya llega al límite |
| 1.546,50 | 154,650 | $154.65 | **límite exacto** |
| 1.546,51 | 154,651 | $154.65 | el límite recorta 0,001 |
| 2.000,00 | 200,00 | $154.65 | el límite recorta 45,35 |

## Fronteras de los umbrales del backlog

| Umbral | `u−0,01` | `u` | `u+0,01` | Dónde se prueba |
| :--- | :--- | :--- | :--- | :--- |
| $1,237.20 | 4.123,98 → $1.237.19 | 4.124,00 → $1.237.20 | 4.124,01 → $1.237.20 | topes del 30 % |
| $154.65 | 1.546,40 → $154.64 | 1.546,50 → $154.65 | 1.546,51 → $154.65 | límite del 10 % |
| 30 % | 333,333 → $333.33 | 370,365 → $370.37 (mitad al alza) | 1.237,203 → $1.237.20 | producto del art. 8 |
| 20 % | base 4.999,99 → sí deducción | base 5.000,00 → **no** deducción | base 5.000,01 → no deducción | condición del art. 8 |
| 40 años | 39 → deducción | 40 → **no** deducción | 41 → no deducción | `taxpayer_age < 40` |
| 10 % | 100,004 → $100.00 | 100,005 → $100.01 (mitad al alza) | 154,651 → $154.65 | producto del art. 8 bis |

El umbral de 40 años es de números enteros: el rango «menores de cuarenta» es 0, 1, …, 39, y se
prueba en 0 (extremo inferior incluido), 39, 40 y 41 (ADR 003 §1.1, fila «menor de N años»:
`completed_age < 40`).

## Los dos `internal` de la spec se prueban por la salida, no por aserción directa

La `catala-metadata` congelada declara `internal rent_over_twenty_percent` (art. 8) y
`internal deduction_amount` en los dos `scopes`. Un `scope` de test de Catala solo puede definir las
entradas del subscope y aseverar sus **salidas declaradas**: al aseverar un `internal` el
`clerk typecheck` responde «Variable rent_over_twenty_percent is not a declared output of scope
Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction». Por eso la frontera del 20 %
se fija con la **salida** ($300.00 cuando la condición se cumple y $0 cuando no) en los tres puntos
del céntimo, y el tope del 30 % y del 10 % con la salida frente a 1.237,20 y 154,65. Que un
`internal` no sea aseverable es una limitación del lenguaje de test, no del contrato.

## Clase de entrada `negative_money`

El contrato congelado tiene cuatro entradas de importe (`rent_amounts_paid`, `general_tax_base`,
`savings_tax_base`, `lease_expenses_amount`), y las cuatro admiten un importe negativo literal. Los
escenarios `*_Negative_*` cubren las dos lecturas:

- **Base imponible negativa** (arts. 48.a y 50.3 LIRPF: la base puede ser negativa). El umbral del
  20 % se cumple porque un número positivo supera el 20 % de una base negativa, y el 30 % se aplica
  a lo satisfecho con el tope de 1.237,20. Escenarios `Twenty_Percent_Negative_Base` y
  `Negative_Rent_Over_Negative_Base`.
- **Cantidad satisfecha negativa.** Un importe negativo no es una cantidad «satisfecha» por el
  arrendamiento: no puede generar una deducción negativa, porque una «deducción sobre la cuota
  íntegra autonómica» (art. 3) que aumente la cuota no existe en el texto. El suelo es $0, con la
  convención que el repositorio ya aplica a las magnitudes que no habilitan deducción
  (`Money.max of $0, …`, `src/lirpf/2026/state_deductions.catala_en.md:269`). Escenarios
  `Negative_Rent_Below_Twenty_Percent` (el 20 % ya lo excluye), `Negative_Rent_Over_Negative_Base`
  (lo excluye el suelo) y `Lease_Expenses_Negative`.

`zero_divisor`, `empty_and_singleton_list` y `boundary_dates` **no aplican**: el contrato congelado
no tiene ningún cociente (el 20 % se compara con un producto, no divide), no tiene listas y no tiene
fechas. No se inventan casos para esas clases.

## Escala autonómica y columna «cuota íntegra»

El prompt del rol pide además los tramos de la escala autonómica en sus límites y la coherencia de
la columna «cuota íntegra» del cuadro del BOE, pero los arts. 8 y 8 bis de este ticket no contienen
escala ni cuota íntegra: la escala es el art. 1 y su ticket es W2-M-01
(`Madrid_regional_gross_tax`), ya cubierto en `test_madrid_regional_gross_tax_oracle.catala_en.md`.
Aquí no se duplica ni se inventa.

## Cadena de condiciones del art. 8

El texto no rotula ninguna excepción: las tres condiciones del art. 8 (menor de cuarenta, superar el
20 % de la base imponible) y los dos límites del art. 18.1 llegan como booleanos y son
**acumulativas**, de modo que incumplir cualquiera anula la deducción con independencia de las
demás. Los escenarios `Income_Limit_*` prueban cada límite por separado y los dos a la vez, y
`Age_Forty_Not_Under_Threshold` prueba que el límite de base imponible y la edad son
independientes. El art. 8 bis no aparece en ningún párrafo del art. 18.1 (los dos párrafos de
límites nombran los arts. 6, 7, 8 y 4), así que su *scope* no tiene entradas de límite y aquí no se
le pasa ninguno.

## Artículo 8 — condición de edad: menores de cuarenta años

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Age_Zero_Thirty_Percent_Applied:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Age_Zero_Thirty_Percent_Applied:
  # Extremo inferior de la edad: 0 años cumple «menores de cuarenta años».
  # 30 % de 1.000,00 = 300,00; 20 % de 1.000,00 = 200,00 < 1.000,00.
  definition result.taxpayer_age equals 0
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Age_ThirtyNine_Below_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Age_ThirtyNine_Below_Threshold:
  # 39 < 40: la deducción se aplica. 30 % de 10.000,00 = 3.000,00, tope de 1.237,20.
  definition result.taxpayer_age equals 39
  definition result.rent_amounts_paid equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Age_Forty_Not_Under_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Age_Forty_Not_Under_Threshold:
  # 40 no es «menor de cuarenta años» (ADR 003 §1.1: `completed_age < 40`). Mismas cantidades
  # que el escenario de 39 años: la única diferencia es la edad y el resultado cae a cero.
  definition result.taxpayer_age equals 40
  definition result.rent_amounts_paid equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Age_FortyOne_Not_Under_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Age_FortyOne_Not_Under_Threshold:
  # 41 tampoco: el umbral es 40, no 41.
  definition result.taxpayer_age equals 41
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

## Artículo 8 — condición del 20 % de la base imponible: frontera del céntimo

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Base_4999_99:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Base_4999_99:
  # u−0,01 de la base imponible: 20 % de 4.999,99 = 999,998 en decimal y 1.000,00 > 999,998.
  # Con la comparación en `money` el producto redondearía a $1.000.00 y la condición fallaría:
  # este es el céntimo que separa ADR 003 §3.a de la lectura ingenua.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $4,999.99
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Base_5000_00:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Base_5000_00:
  # u exacto: 20 % de 5.000,00 = 1.000,00 y el texto dice «superen», de modo que la igualdad
  # no da derecho a la deducción (ADR 003 §1.1, fila «superior a U»: `>`).
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Base_5000_01:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Base_5000_01:
  # u+0,01: 20 % de 5.000,01 = 1.000,002 > 1.000,00, no se supera el umbral.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $5,000.01
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Bases_Split_At_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Bases_Split_At_Threshold:
  # «la suma de la base imponible general y la del ahorro»: 3.000,00 + 2.000,00 = 5.000,00 y el
  # 20 % de la suma es 1.000,00, que no se supera. Ninguna de las dos bases por separado da el
  # umbral: solo la suma.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $3,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Bases_Split_Below_Threshold:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Bases_Split_Below_Threshold:
  # 3.000,00 + 1.999,98 = 4.999,98; 20 % = 999,996 < 1.000,00, deducción de $300.00.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $3,000.00
  definition result.savings_tax_base equals $1,999.98
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Zero_Base:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Zero_Base:
  # Base imponible cero: el 20 % es 0,000 y cualquier cantidad satisfecha positiva lo supera.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,000.00
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Negative_Base:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Twenty_Percent_Negative_Base:
  # Base imponible negativa (arts. 48.a y 50.3 LIRPF): 20 % de −20.000,00 = −4.000,00 y
  # 5.000,00 > −4.000,00. El 30 % de 5.000,00 es 1.500,00 y el tope lo deja en 1.237,20.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $5,000.00
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20
```

## Artículo 8 — el 30 % y el tope de 1.237,20

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Thirty_Percent_Fraction_Below_Half:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Thirty_Percent_Fraction_Below_Half:
  # 1.111,11 × 30 % = 333,333 → $333.33 (tercera cifra 3). La base es 3.000,00 para que el 20 %
  # (600,00) quede por debajo de lo satisfecho y la condición del art. 8 se cumpla.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,111.11
  definition result.general_tax_base equals $3,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $333.33
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Thirty_Percent_Fraction_Half_Up:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Thirty_Percent_Fraction_Half_Up:
  # 1.234,55 × 30 % = 370,365: mitad exacta de céntimo, al alza → $370.37 (ADR 003 §3.d.1). Base
  # 3.000,00: 20 % = 600,00, por debajo de 1.234,55.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $1,234.55
  definition result.general_tax_base equals $3,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $370.37
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Cap_Below_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Cap_Below_One_Cent:
  # u−0,01 del tope: 4.123,98 × 30 % = 1.237,194 → $1.237.19, un céntimo por debajo del máximo.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $4,123.98
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.19
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Cap_Exact:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Cap_Exact:
  # u exacto del tope: 4.124,00 × 30 % = 1.237,20; el producto coincide con el máximo.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $4,124.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Cap_Above_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Cap_Above_One_Cent:
  # u+0,01 del tope: 4.124,01 × 30 % = 1.237,203 y el máximo recorta 0,003 → $1.237.20.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $4,124.01
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Cap_Far_Above:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Cap_Far_Above:
  # 50.000,00 × 30 % = 15.000,00: el tope recorta 13.762,80 y la deducción es el máximo.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $50,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $1,237.20
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Amount_Zero:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Amount_Zero:
  # Punto 0 de las cantidades satisfechas con la condición del 20 % cumplida (base negativa):
  # 30 % de 0,00 = 0,00 → $0.00, no un importe nulo por condición incumplida.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $0
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Amount_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Amount_One_Cent:
  # El céntimo más pequeño: 0,01 × 30 % = 0,003 → $0.00 (por debajo de medio céntimo).
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $0.01
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

## Artículo 18.1 — la cadena de límites prevalece sobre el cálculo

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Income_Limit_Articles_6_7_8_Failed:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Income_Limit_Articles_6_7_8_Failed:
  # Art. 18.1, párrafo primero (26.414,22 individual / 37.322,20 conjunta) incumplido: pese a
  # tener 30 años y superar el 20 %, no hay derecho a la deducción. La condición del 20 % es
  # independiente del límite y sigue siendo cierta.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals false
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Income_Limit_Family_Unit_Failed:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Income_Limit_Family_Unit_Failed:
  # Art. 18.1, párrafo tercero (61.860 de la unidad familiar) incumplido: anula la deducción del
  # art. 8 aunque el límite individual se cumpla.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals false
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Income_Limits_Both_Failed:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Income_Limits_Both_Failed:
  # Los dos límites del art. 18.1 incumplidos a la vez: deducción nula.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals $10,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals false
  definition result.family_unit_income_limit_met equals false
  assertion result.primary_residence_lease_deduction = $0
```

## Artículo 8 — clase `negative_money` sobre las cantidades satisfechas

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Negative_Rent_Below_Twenty_Percent:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Negative_Rent_Below_Twenty_Percent:
  # Importe negativo literal en `rent_amounts_paid`: −1.000,00 no supera el 20 % de 10.000,00
  # (2.000,00), así que no hay deducción por la propia condición del art. 8.
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals -$1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Negative_Rent_Over_Negative_Base:
  output result scope Madrid_housing_lease_deductions.MadridPrimaryResidenceLeaseDeduction
scope Test_Oracle_Madrid_W2M07_Negative_Rent_Over_Negative_Base:
  # La condición del 20 % sí se cumple (−1.000,00 > −4.000,00), pero una cantidad negativa no
  # es una cantidad «satisfecha» por el arrendamiento y una deducción sobre la cuota íntegra
  # autonómica (art. 3) no puede aumentar la cuota: el suelo es $0. Convención del repositorio:
  # `Money.max of $0, …` (src/lirpf/2026/state_deductions.catala_en.md:269).
  definition result.taxpayer_age equals 30
  definition result.rent_amounts_paid equals -$1,000.00
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals $0
  definition result.articles_6_7_8_income_limit_met equals true
  definition result.family_unit_income_limit_met equals true
  assertion result.primary_residence_lease_deduction = $0
```

## Artículo 8 bis — el 10 % de los gastos con límite de 154,65

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Ten_Percent:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Ten_Percent:
  # 1.000,00 × 10 % = 100,00, por debajo del límite de 154,65.
  definition result.lease_expenses_amount equals $1,000.00
  assertion result.lease_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Zero:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Zero:
  # Punto 0 de los gastos: 10 % de 0,00 = 0,00.
  definition result.lease_expenses_amount equals $0
  assertion result.lease_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_One_Cent:
  # 0,01 × 10 % = 0,001 → $0.00 (por debajo de medio céntimo).
  definition result.lease_expenses_amount equals $0.01
  assertion result.lease_expenses_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Fraction_Below_Half:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Fraction_Below_Half:
  # 1.000,04 × 10 % = 100,004 → $100.00 (tercera cifra 4).
  definition result.lease_expenses_amount equals $1,000.04
  assertion result.lease_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Fraction_Half_Up:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Fraction_Half_Up:
  # 1.000,05 × 10 % = 100,005: mitad exacta de céntimo, al alza → $100.01.
  definition result.lease_expenses_amount equals $1,000.05
  assertion result.lease_expenses_deduction = $100.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Half_Up_Other_Cents:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Half_Up_Other_Cents:
  # 1.234,55 × 10 % = 123,455: mitad exacta, al alza → $123.46.
  definition result.lease_expenses_amount equals $1,234.55
  assertion result.lease_expenses_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Below_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Below_One_Cent:
  # u−0,01 del límite: 1.546,40 × 10 % = 154,640 → $154.64, un céntimo por debajo del máximo.
  definition result.lease_expenses_amount equals $1,546.40
  assertion result.lease_expenses_deduction = $154.64
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Rounds_To_Limit:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Rounds_To_Limit:
  # 1.546,49 × 10 % = 154,649 → $154.65: el redondeo ya llega al límite sin que el límite recorte.
  definition result.lease_expenses_amount equals $1,546.49
  assertion result.lease_expenses_deduction = $154.65
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Exact:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Exact:
  # u exacto: 1.546,50 × 10 % = 154,65, idéntico al límite anual del art. 8 bis.
  definition result.lease_expenses_amount equals $1,546.50
  assertion result.lease_expenses_deduction = $154.65
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Above_One_Cent:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Cap_Above_One_Cent:
  # u+0,01: 1.546,51 × 10 % = 154,651 y el límite recorta 0,001 → $154.65.
  definition result.lease_expenses_amount equals $1,546.51
  assertion result.lease_expenses_deduction = $154.65
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Far_Above_Cap:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Far_Above_Cap:
  # 2.000,00 × 10 % = 200,00: el límite recorta 45,35 y la deducción es el máximo anual.
  definition result.lease_expenses_amount equals $2,000.00
  assertion result.lease_expenses_deduction = $154.65
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Negative:
  output result scope Madrid_housing_lease_deductions.MadridLeaseExpensesDeduction
scope Test_Oracle_Madrid_W2M07_Lease_Expenses_Negative:
  # Importe negativo literal: −100,00 × 10 % = −10,00. Unos gastos negativos no existen y una
  # deducción no puede aumentar la cuota (art. 3), así que el suelo es $0.
  definition result.lease_expenses_amount equals -$100.00
  assertion result.lease_expenses_deduction = $0
```
