> Using Madrid_regional_settlement

# Tests (Oracle) — W2-M-18 Cierre de la comunidad: cuota líquida autonómica y modulación del mínimo personal y familiar (arts. 73, 77 y 56.3 LIRPF)

Casos del **Oracle ciego**. Cada valor esperado está calculado a mano desde el texto legal fijado:

- Comunidad de Madrid: `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md` (norma
  `BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), art. 1 (escala
  autonómica) y arts. 2 a 2 quater (mínimos).
- Estado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006), arts. 56.2 y 56.3, 57.1,
  66.1, 67.1.b), 73, 74.1, 76 y 77.

y desde la `catala-metadata` congelada por el Planner (huella
`719fdeddfaaa661b345147be5e9f4b5b72cd75ae58d6841f06210463c283e648`,
`docs/wave2_backlog/madrid.json`, ticket `W2-M-18`). No se ha leído ni ejecutado el módulo del Coder
ni sus tests: si algún caso falla, el hallazgo es que la implementación (o la spec congelada) no
reproduce el BOE, y se escala con el cierre JSON sin ajustar el caso.

## 0. El cálculo, a la vista

Con las seis entradas del contrato —`G` = `general_base_regional_gross_tax`, `S` =
`savings_base_regional_gross_tax`, `A` = `regional_personal_and_family_allowance`, `E` =
`state_personal_and_family_allowance`, `D` = `article_68_2_to_68_5_deductions`, `R` =
`total_regional_deductions`— las cinco salidas son:

| Salida | Fórmula | Precepto |
| :--- | :--- | :--- |
| `regional_general_gross_tax` | `G` | arts. 73 y 74.1 LIRPF |
| `regional_savings_gross_tax` | `S` | arts. 73 y 76 LIRPF |
| `regional_gross_tax` | `G + S` | art. 73 LIRPF |
| `regional_net_tax_liability` | `max($0, G + S − D × 50 % − max($0, R))`, con `D × 50 %` acotado también en `$0` | art. 77.1 y 77.2 LIRPF |
| `regional_allowance_adjustment` | `A − E` | art. 56.3 LIRPF |

Tres reglas del proyecto gobiernan los valores esperados y se aplican en todos los casos:

1. **El 50 % del art. 77.1.a) se arrastra en `decimal` y se redondea una sola vez**, al cerrar la
   cuota líquida (la spec congelada declara las dos internas en `decimal`; ADR 003 §3.d.1 y
   ADR 004 §7). Con un importe de céntimos impares la mitad tiene medio céntimo exacto (0,01 →
   0,005) y **no** se redondea antes de restarla.
2. **`money` redondea a céntimos alejándose de cero** en cada operación cuyo resultado es `money`
   (`src/core/fiscal_types.catala_en.md` §4: `$0.05 / 2 = $0.03`, `-$1 / 8 = -$0.13`). Media unidad
   va hacia arriba en valor absoluto, nunca al par. Ese es el redondeo del único paso final.
3. **Solo se acota a `$0` lo que la ley manda** (ADR 003 §4.1): el suelo de la cuota líquida lo
   impone el art. 77.2 y el suelo de cada deducción, la regla de las deducciones en cuota de la
   Oleada 2. Ni la cuota íntegra del art. 73 ni el ajuste del art. 56.3 se acotan: conservan el
   signo.

### Comprobación a mano de los dos importes de partida que se usan como cuota

Los casos §1 y §6 parten de cuotas ya calculadas por el ticket W2-M-01, y se comprueban aquí contra
la columna «Cuota íntegra» del cuadro del BOE para que la suma del art. 73 no herede un error:

- Art. 1 del Decreto Legislativo 1/2010, tramo `13.362,22 | 1.135,79 | 5.642,41 | 8,50`:
  `13.362,22 × 8,50 % = 1.135,7887` → `$1,135.79`.
- Art. 1, tramo `35.425,68 | 3.841,42 | 21.894,72 | 17,40`:
  `19.004,63 + 16.421,05 = 35.425,68` y `1.739,53 + 16.421,05 × 12,80 % (= 2.101,8944 → 2.101,89) =
  3.841,42` → `$3,841.42`.
- Art. 1, tramo `57.320,40 | 7.651,10 | en adelante | 20,50`:
  `35.425,68 + 21.894,72 = 57.320,40` y `3.841,42 + 21.894,72 × 17,40 % (= 3.809,68128 → 3.809,68) =
  7.651,10` → `$7,651.10`.
- Art. 66.1 LIRPF (escala del ahorro, no cedida, que el art. 76 aplica), tramo `6.000,00 | 570 | …`:
  `6.000 × 9,50 % = 570,00` → `$570.00`.
- Art. 66.1, tramo `50.000,00 | 5.190 | …`: `570,00 + 44.000 × 10,50 % (= 4.620,00) = 5.190,00` →
  `$5,190.00`.
- Art. 66.1 con base del ahorro de 20.000,00: `570,00 + 14.000 × 10,50 % (= 1.470,00) = 2.040,00` →
  `$2,040.00`.

La escala autonómica **no** se prueba aquí tramo a tramo: no es una entrada de este `scope` y la
contrasta límite a límite `test_madrid_regional_gross_tax_oracle.catala_en.md` (W2-M-01, §1 y §2).
Lo que sí se prueba es que este `scope` publica esas cuotas sin recalcularlas y que su suma es la del
art. 73.

## 1. Art. 73 LIRPF — la cuota íntegra autonómica es la suma de las dos cuotas

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de
aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base
liquidable general y del ahorro, respectivamente.»

Sin deducciones ni ajuste, las tres cuotas coinciden con la suma. Se prueban el cero, el céntimo, una
sola base, las dos, y los dos límites de tramo de los arts. 1 y 66.1 (3.841,42 + 5.190,00 y
1.135,79 + 570,00) para fijar que la suma es aritmética pura y no un recálculo de escala.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Zero:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Zero:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
  assertion result.regional_allowance_adjustment = $0.00
```

Un céntimo en la cuota general y otro en la del ahorro: `$0.01 + $0.01 = $0.02`, y ninguna de las
dos se pierde por el camino (la suma es `money` exacta, sin redondeo posible).

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_One_Cent_Each:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_One_Cent_Each:
  definition result.general_base_regional_gross_tax equals $0.01
  definition result.savings_base_regional_gross_tax equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $0.01
  assertion result.regional_savings_gross_tax = $0.01
  assertion result.regional_gross_tax = $0.02
  assertion result.regional_net_tax_liability = $0.02
  assertion result.regional_allowance_adjustment = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_General_Only_35425_68:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_General_Only_35425_68:
  # Cuota del art. 1 en el límite 35.425,68 (3.841,42) y base del ahorro nula.
  definition result.general_base_regional_gross_tax equals $3,841.42
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $3,841.42
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,841.42
  assertion result.regional_net_tax_liability = $3,841.42
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Savings_Only_50000:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Savings_Only_50000:
  # Cuota del art. 66.1 en el límite 50.000 (5.190,00) y base general nula.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $5,190.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $5,190.00
  assertion result.regional_net_tax_liability = $5,190.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Both_Bracket_Limits:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Both_Bracket_Limits:
  # 7.651,10 (art. 1 en 57.320,40) + 5.190,00 (art. 66.1 en 50.000) = 12.841,10.
  definition result.general_base_regional_gross_tax equals $7,651.10
  definition result.savings_base_regional_gross_tax equals $5,190.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $7,651.10
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $12,841.10
  assertion result.regional_net_tax_liability = $12,841.10
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_First_Bracket_Limits:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_First_Bracket_Limits:
  # 1.135,79 (art. 1 en 13.362,22) + 570,00 (art. 66.1 en 6.000) = 1.705,79.
  definition result.general_base_regional_gross_tax equals $1,135.79
  definition result.savings_base_regional_gross_tax equals $570.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = $1,135.79
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_gross_tax = $1,705.79
  assertion result.regional_net_tax_liability = $1,705.79
```

## 2. Art. 77.1.a) LIRPF — el 50 % de las deducciones de los arts. 68.2 a 68.5

Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3,
4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en
sus artículos 69 y 70.»

El `scope` recibe el importe **íntegro** `D` y resta su mitad. El caso `Half_Even` fija la mitad
exacta y descarta las otras dos lecturas posibles de un modo directo: con `D = $1,000.00` la cuota
baja de 2.000,00 a 1.500,00; si restara el importe entero daría 1.000,00 y si no restara nada, 2.000,00.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Even:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Even:
  # 2.000,00 − 50 % × 1.000,00 = 2.000,00 − 500,00 = 1.500,00.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $2,000.00
  assertion result.regional_net_tax_liability = $1,500.00
```

Con `D = $0` no hay minoración y la cuota líquida es la íntegra (art. 77.1: «disminuir … en la suma
de», y una suma vacía es cero).

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Zero:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Zero:
  # 100,00 − 50 % × 0,00 = 100,00.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $100.00
```

Céntimos pares: la mitad es exacta y no hay ninguna decisión de redondeo. `D = $2,000.02` sobre una
cuota de 12.841,10 da `1.000,01` y la cuota líquida `11.841,09`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Even_Large:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Even_Large:
  # 12.841,10 − 50 % × 2.000,02 (= 1.000,01) = 11.841,09.
  definition result.general_base_regional_gross_tax equals $12,841.10
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $2,000.02
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $11,841.09
```

Los céntimos impares se tratan en §7, que es donde el medio céntimo discrimina.

## 3. Art. 77.1.b) LIRPF — el importe de las deducciones autonómicas

Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio
de las competencias previstas en la Ley 22/2009». Se resta **íntegro**, sin el 50 % del apartado a) y
sin prorrateo: `R = $1,500.00` sobre una cuota de 2.000,00 deja 500,00; si se tomara la mitad de la
misma forma que el art. 77.1.a) daría 1.250,00 y si no se restara, 2.000,00. Es la única lectura que
respeta que el precepto nombra dos sumandos distintos con cuantificación distinta.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Regional_Full:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Regional_Full:
  # 2.000,00 − 0,00 − 1.500,00 = 500,00.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $1,500.00
  assertion result.regional_net_tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Regional_One_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Regional_One_Cent:
  # 100,00 − 0,01 = 99,99.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.01
  assertion result.regional_net_tax_liability = $99.99
```

Los dos sumandos del art. 77.1 se acumulan (el precepto dice «la suma de»), y el orden es
indiferente: `5.000,00 − 500,00 − 1.000,00 = 3.500,00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Both_Concepts:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Both_Concepts:
  # 5.000,00 − 50 % × 1.000,00 (= 500,00) − 1.000,00 = 3.500,00.
  definition result.general_base_regional_gross_tax equals $5,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $1,000.00
  assertion result.regional_net_tax_liability = $3,500.00
```

Con medio céntimo en el sumando del apartado a) y un importe redondo en el b), la única conversión a
`money` es la del final de la cadena: `5.000,00 − 1.000,00 = 4.000,00`; `4.000,00 − 500,005 =
3.499,995` → `$3,500.00` (mitad al alza). Redondear antes la mitad daría 3.499,99.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Both_Concepts_Half_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Both_Concepts_Half_Cent:
  # 5.000,00 − 500,005 − 1.000,00 = 3.499,995 → 3.500,00.
  definition result.general_base_regional_gross_tax equals $5,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.01
  definition result.total_regional_deductions equals $1,000.00
  assertion result.regional_net_tax_liability = $3,500.00
```

## 4. Art. 77.2 LIRPF — «no podrá ser negativo»

Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no podrá ser
negativo.» Es el único suelo que el texto impone a este `scope`, y se aplica al resultado de las
operaciones, no a cada sumando. Las fronteras del umbral `$0` del backlog: `$0` exacto, `$0.01` por
encima (con deducciones que dejan la cuota líquida un céntimo por encima de cero) y un céntimo por
debajo (que se acota).

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Floor_Exact:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Floor_Exact:
  # 100,00 − 100,00 = 0,00: el resultado es cero, no negativo, y no se acota nada.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $100.00
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Floor_One_Cent_Above:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Floor_One_Cent_Above:
  # 100,00 − 99,99 = 0,01: $0 + $0.01.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $99.99
  assertion result.regional_net_tax_liability = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Floor_One_Cent_Below:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Floor_One_Cent_Below:
  # 100,00 − 100,01 = −0,01, que el art. 77.2 acota a $0.00.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $100.01
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Floor_Half_Exact:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Floor_Half_Exact:
  # 100,00 − 50 % × 200,00 (= 100,00) = 0,00.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $200.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Floor_Half_Below:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Floor_Half_Below:
  # 100,00 − 50 % × 199,98 (= 99,99) = 0,01.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $199.98
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Floor_Combined:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Floor_Combined:
  # 1.400,00 − 500,00 − 1.000,00 = −100,00, acotado a $0.00.
  definition result.general_base_regional_gross_tax equals $1,400.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $1,000.00
  assertion result.regional_net_tax_liability = $0.00
```

El suelo actúa sobre el resultado ya redondeado, y el redondeo va alejándose de cero: con cuota cero
y medio céntimo de deducción el resultado exacto es `−0,005`, que redondeado es `−0,01` y acotado,
`$0.00`. El suelo nunca devuelve `−$0.01` ni `$0.00` con signo.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Floor_Half_Cent_Below_Zero:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Floor_Half_Cent_Below_Zero:
  # 0,00 − 50 % × 0,01 (= 0,005) = −0,005 → −0,01 → acotado a 0,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 5. Art. 56.3 LIRPF — el ajuste del mínimo personal y familiar

Art. 56.3: el mínimo personal y familiar es la suma de los arts. 57 a 60 «incrementados o disminuidos
a efectos de cálculo del gravamen autonómico en los importes que … hayan sido aprobados por la
Comunidad Autónoma». `regional_allowance_adjustment` es exactamente ese incremento o disminución:
`A − E`, el mínimo autonómico menos el estatal antes de la modulación, que es la magnitud que
`Minimo_personal.TotalPersonalAndFamilyAllowance` suma a `state_personal_and_family_allowance`
(nota de la spec congelada y `docs/wave2_backlog/madrid.json`, `output_interface`).

**No se acota**: puede ser negativo, porque el art. 56.3 dice «incrementados o disminuidos» y ADR 003
§4.1 conserva el signo de todo importe que no sea una deducción en cuota. Los importes son los del
texto: Madrid, art. 2 a) → 5.956,65; art. 2 b) mayores de 65 → 5.956,65 + 1.234,26 = 7.190,91, y
mayores de 75 → 7.190,91 + 1.502,58 = 8.693,49; Estado, art. 57.1 → 5.550,00, y mayores de 65 →
5.550 + 1.150 = 6.700,00.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Adjustment_Madrid_Above_State:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Adjustment_Madrid_Above_State:
  # 5.956,65 − 5.550,00 = 406,65. Es el mínimo del art. 2 a) menos el del art. 57.1.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_allowance_adjustment = $406.65
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Adjustment_Equal:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Adjustment_Equal:
  # 5.550,00 − 5.550,00 = 0,00: sin modulación autonómica no hay ajuste.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_allowance_adjustment = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Adjustment_Negative:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Adjustment_Negative:
  # 5.550,00 − 5.956,65 = −406,65: «disminuidos» en el art. 56.3, signo conservado.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,956.65
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_allowance_adjustment = -$406.65
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Adjustment_Over_75:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Adjustment_Over_75:
  # Madrid 8.693,49 (5.956,65 + 1.234,26 + 1.502,58) − Estado 6.700,00 (5.550 + 1.150) = 1.993,49.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $8,693.49
  definition result.state_personal_and_family_allowance equals $6,700.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_allowance_adjustment = $1,993.49
```

El ajuste es un dato de salida del art. 56.3 y **no** mueve la cuota líquida: el mínimo ya moduló la
cuota íntegra en `Madrid_regional_gross_tax` (art. 74.1.2.º y art. 76.2.º), y volver a restarlo aquí
lo haría dos veces. Los dos casos siguientes tienen las mismas cuotas y deducciones y distinto
mínimo, y la cuota líquida es idéntica (1.000,00) en los dos.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Adjustment_Does_Not_Move_Liability:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Adjustment_Does_Not_Move_Liability:
  # 2.000,00 − 500,00 − 500,00 = 1.000,00 con ajuste de 406,65.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $500.00
  assertion result.regional_allowance_adjustment = $406.65
  assertion result.regional_net_tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Adjustment_Zero_Does_Not_Move_Liability:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Adjustment_Zero_Does_Not_Move_Liability:
  # Mismas cuotas y deducciones, mínimo autonómico igual al estatal: 1.000,00 otra vez.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.total_regional_deductions equals $500.00
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_net_tax_liability = $1,000.00
```

Caso de extremo a extremo con los cuatro importes del contrato en juego a la vez:

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_End_To_End:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_End_To_End:
  # Cuota íntegra 7.651,10 (art. 1 en 57.320,40) + 2.040,00 (art. 66.1 con base 20.000) = 9.691,10.
  # 50 % × 1.234,56 = 617,28 (céntimos pares). 9.691,10 − 617,28 − 890,00 = 8.183,82.
  # Ajuste: 5.956,65 − 5.550,00 = 406,65.
  definition result.general_base_regional_gross_tax equals $7,651.10
  definition result.savings_base_regional_gross_tax equals $2,040.00
  definition result.regional_personal_and_family_allowance equals $5,956.65
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.article_68_2_to_68_5_deductions equals $1,234.56
  definition result.total_regional_deductions equals $890.00
  assertion result.regional_general_gross_tax = $7,651.10
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $9,691.10
  assertion result.regional_net_tax_liability = $8,183.82
  assertion result.regional_allowance_adjustment = $406.65
```

## 6. El 50 % estatal del art. 67.1.b): ni duplicado ni adelantado

El art. 67.1.b) resta el **otro** 50 % de las mismas deducciones del art. 68.2 a 68.5 a la cuota
íntegra **estatal** (`State_deductions.StateNetTaxLiability`, W1-16); el art. 77.1.a) resta su 50 % a
la cuota íntegra **autonómica**. Cada mitad se resta una sola vez y de una sola cuota.

El contrato congelado recibe el importe **íntegro** `D`, no la mitad ya calculada: si el llamador
pasara la mitad estatal, este `scope` restaría un 25 % del total y el caso `Half_Even` (§2) lo
delataría (daría 1.750,00 en vez de 1.500,00). Y si este `scope` restara el importe completo, el
contribuyente deduciría el doble; el mismo caso lo delata (1.000,00 en vez de 1.500,00).

Con céntimos impares las dos mitades se calculan con aritmética distinta —`money` en el módulo
estatal, `decimal` con un solo redondeo aquí— y **siguen sumando exactamente `D`**: el módulo estatal
redondea la mitad al alza y el autonómico arrastra el medio céntimo hasta el cierre, donde redondea
hacia abajo la minoración efectiva. La tabla es el cálculo a mano de los cuatro casos de §7:

| `D` | 50 % exacto | Deducción efectiva aquí | Mitad estatal (art. 67.1.b) | Suma |
| ---: | ---: | ---: | ---: | ---: |
| $0.01 | 0,005 | `$0.00` (100,00 → 100,00) | `$0.01` | `$0.01` |
| $0.03 | 0,015 | `$0.01` (100,00 → 99,99) | `$0.02` | `$0.03` |
| $0.05 | 0,025 | `$0.02` (100,00 → 99,98) | `$0.03` | `$0.05` |
| $10.01 | 5,005 | `$5.00` (100,00 → 95,00) | `$5.01` | `$10.01` |
| $1,000.01 | 500,005 | `$500.00` (2.000,00 → 1.500,00) | `$500.01` | `$1,000.01` |

Ninguna fila duplica ni adelanta la mitad estatal, y el total deducido es el importe legal. El caso
`Half_Even` de §2 y los casos de §7 son la prueba; aquí se añade el de céntimos pares grandes, que es
el que fija que la mitad se resta de la cuota autonómica y no de la suma de las dos cuotas:

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_State_Half_Not_Duplicated:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_State_Half_Not_Duplicated:
  # 12.841,10 − 50 % × 4.000,00 (= 2.000,00) = 10.841,10. La mitad estatal (2.000,00) la resta
  # State_deductions a la cuota íntegra estatal, no este scope a la autonómica.
  definition result.general_base_regional_gross_tax equals $12,841.10
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $4,000.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $12,841.10
  assertion result.regional_net_tax_liability = $10,841.10
```

## 7. Los casos de medio céntimo (obligatorios)

`D = $0.01` da una mitad exacta de `0,005`, que es el único punto donde las dos aritméticas posibles
no coinciden. La spec congelada declara `half_of_article_68_2_to_68_5_deductions` y
`total_deductions_against_regional_gross_tax` en `decimal`, de modo que el medio céntimo **se
arrastra** y se redondea una sola vez al cerrar la cuota líquida (ADR 003 §3.d.1; mismo criterio que
ADR 004 §7 para la «deducción total» de Galicia). Los seis casos siguientes fijan los dos sentidos
del redondeo y la frontera del `$0`:

- `D = $0.01`, cuota 100,00: `100,00 − 0,005 = 99,995` → `$100.00`. Redondear la mitad antes daría
  99,99 y el contribuyente perdería un céntimo que la ley no le quita.
- `D = $0.03`, cuota 100,00: `100,00 − 0,015 = 99,985` → `$99.99` (la minoración efectiva es 0,01).
- `D = $0.05`, cuota 100,00: `100,00 − 0,025 = 99,975` → `$99.98` (la minoración efectiva es 0,02).
- `D = $10.01`, cuota 100,00: `100,00 − 5,005 = 94,995` → `$95.00`.
- `D = $1,000.01`, cuota 2.000,00: `2.000,00 − 500,005 = 1.499,995` → `$1,500.00`.
- `D = $0.01`, cuota 0,01: `0,01 − 0,005 = 0,005` → `$0.01`; la cuota líquida iguala la íntegra en
  lugar de quedar en cero, que es lo que daría redondear la mitad antes (0,01).

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Cent_One_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Cent_One_Cent:
  # 100,00 − 0,005 = 99,995 → 100,00.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Cent_Three_Cents:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Cent_Three_Cents:
  # 100,00 − 0,015 = 99,985 → 99,99.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $99.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Cent_Five_Cents:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Cent_Five_Cents:
  # 100,00 − 0,025 = 99,975 → 99,98.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.05
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $99.98
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Cent_Ten_And_One_Cents:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Cent_Ten_And_One_Cents:
  # 100,00 − 5,005 = 94,995 → 95,00. Con la mitad redondeada antes: 100,00 − 5,01 = 94,99.
  definition result.general_base_regional_gross_tax equals $100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $10.01
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $95.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Cent_Thousand_And_One_Cent:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Cent_Thousand_And_One_Cent:
  # 2.000,00 − 500,005 = 1.499,995 → 1.500,00. Con la mitad redondeada antes: 1.499,99.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.01
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Half_Cent_At_Zero_Threshold:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Half_Cent_At_Zero_Threshold:
  # 0,01 − 0,005 = 0,005 → 0,01: la frontera $0 no llega a activarse.
  definition result.general_base_regional_gross_tax equals $0.01
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_net_tax_liability = $0.01
```

## 8. Clase de entrada obligatoria: `negative_money`

`edge_classes: ["negative_money"]`, `edge_classes_strict: true`. La clase se ejerce con importes
negativos literales en las tres magnitudes donde pueden llegar, y el valor esperado se deduce de la
regla de las deducciones en cuota de la Oleada 2 (ADR 003 §4.1): «toda deducción en cuota … es una
minoración y su importe nunca es negativo: si una entrada fuera de dominio … diera un resultado
negativo, la salida se acota en `$0`». Ninguna deducción fuera de dominio puede **subir** la cuota
líquida.

Con `D = -$10.00` la mitad exacta es `−5,00`: restarla aumentaría la cuota de 1.000,00 a 1.005,00, que
es justo lo que la regla prohíbe. El importe se acota en `$0` y la cuota líquida queda en 1.000,00.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Negative_State_Deductions:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Negative_State_Deductions:
  # 1.000,00 − max($0, 50 % × (−10,00)) = 1.000,00 − 0,00. No 1.005,00.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals -$10.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $1,000.00
  assertion result.regional_net_tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Negative_Regional_Deductions:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Negative_Regional_Deductions:
  # 1.000,00 − max($0, −10,00) = 1.000,00. No 1.010,00.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals -$10.00
  assertion result.regional_gross_tax = $1,000.00
  assertion result.regional_net_tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Negative_Both_Concepts:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Negative_Both_Concepts:
  # 1.000,00 − 0,00 − 0,00 = 1.000,00.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals -$10.00
  definition result.total_regional_deductions equals -$10.00
  assertion result.regional_net_tax_liability = $1,000.00
```

El acotado es por concepto, no por la suma: una deducción estatal negativa no anula una deducción
autonómica positiva. Con `D = -$10.00` y `R = $500.00` la cuota líquida es 500,00 (si se acotara la
suma −5,00 + 500,00 = 495,00 → 0, la autonómica dejaría de restar y daría 1.000,00).

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Negative_One_Concept_Does_Not_Annul_Other:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Negative_One_Concept_Does_Not_Annul_Other:
  # 1.000,00 − 0,00 − 500,00 = 500,00.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals -$10.00
  definition result.total_regional_deductions equals $500.00
  assertion result.regional_net_tax_liability = $500.00
```

Cuota íntegra negativa: el art. 73 LIRPF la define como una suma y no la acota, así que las salidas
la publican con su signo (ADR 003 §4.1: solo se acota donde la ley lo dice, y donde lo dice es en el
art. 77.2, que habla del resultado de las operaciones del apartado 1). La cuota líquida sí se acota.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Negative_General_Gross_Tax:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Negative_General_Gross_Tax:
  # −100,00 + 0,00 = −100,00; el art. 77.2 acota el resultado a 0,00.
  definition result.general_base_regional_gross_tax equals -$100.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_general_gross_tax = -$100.00
  assertion result.regional_gross_tax = -$100.00
  assertion result.regional_net_tax_liability = $0.00
```

Una cuota general negativa con una del ahorro positiva da una suma positiva y no hay suelo que
aplicar: `−100,00 + 300,00 = 200,00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Negative_General_With_Savings:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Negative_General_With_Savings:
  # −100,00 + 300,00 = 200,00.
  definition result.general_base_regional_gross_tax equals -$100.00
  definition result.savings_base_regional_gross_tax equals $300.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.total_regional_deductions equals $0.00
  assertion result.regional_gross_tax = $200.00
  assertion result.regional_net_tax_liability = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_Settlement_Negative_Deductions_Zero_Gross:
  output result scope Madrid_regional_settlement.MadridRegionalSettlement

scope Test_Oracle_Madrid_Settlement_Negative_Deductions_Zero_Gross:
  # Sin cuota íntegra, dos deducciones negativas de un euro no generan cuota: $0.00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.article_68_2_to_68_5_deductions equals -$1.00
  definition result.total_regional_deductions equals -$1.00
  assertion result.regional_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00
```

## 9. Clases de entrada no aplicables

- **`zero_divisor`**: el `scope` no divide por ninguna entrada ni calcula ningún tipo medio; el 50
  del art. 77.1.a) es un factor constante del texto y el único cociente del módulo (art. 74.2) vive
  en `Madrid_regional_gross_tax`. No se inventa un divisor.
- **`empty_and_singleton_list`**: la spec congelada no recibe ninguna lista —las dos deducciones del
  art. 77 llegan ya sumadas en `money`, y la composición de `total_regional_deductions` la hace el
  Integrador (nota de la spec, `consumes` con `status: pending`)— y no publica ninguna.
- **`boundary_dates`**: no hay ninguna fecha en el contrato. El devengo que ancla el art. 61.3.ª ya
  lo fijó la Oleada 0 en `Fiscal_types.TaxPeriod`.

## 10. La cadena de excepciones del texto

La `catala-metadata` congelada de `MadridRegionalSettlement` no declara ningún `label` ni ninguna
`exception`: sus cinco salidas son cinco definiciones independientes y no hay prelación interna que
discriminar. Las prelaciones que el texto sí impone se prueban por el valor de las salidas:

1. **Art. 77.2 sobre el art. 77.1** — el suelo en cero prevalece sobre la minoración completa, y no
   hay hueco entre ellos: `$100.00` de deducción sobre `$100.00` de cuota da exactamente `$0.00` (§4,
   `Floor_Exact`) y un céntimo más, también `$0.00`.
2. **Art. 77.1.a) y b) acumulativos, no alternativos** — el precepto dice «la suma de» y los dos
   sumandos se restan juntos (§3, `Both_Concepts`); ninguno sustituye al otro.
3. **Art. 77.1.a) y el art. 67.1.b) complementarios** — cada mitad se resta una sola vez y de una
   sola cuota (§6). Es la única prelación que cruza dos módulos y por eso se comprueba también con
   los casos de medio céntimo, que son donde las dos aritméticas difieren.
4. **Art. 56.3 fuera de la cuota** — el ajuste del mínimo modifica la cuota íntegra a través de
   `Madrid_regional_gross_tax` (art. 74.1.2.º) y `Minimo_personal`; aquí solo se publica su importe
   y no vuelve a minorar la cuota líquida (§5, los dos casos `*_Does_Not_Move_Liability`).

## 11. Qué no se prueba aquí

- **Los tramos de la escala autonómica y la columna «Cuota íntegra» del cuadro del art. 1**: se
  contrastan límite a límite en `test_madrid_regional_gross_tax_oracle.catala_en.md` (W2-M-01, §1 y
  §2). Este `scope` recibe las cuotas ya calculadas y lo único que se verifica es que las publica sin
  recalcular y que su suma es la del art. 73 (§1, §5 `End_To_End`).
- **La composición de `total_regional_deductions`**: la hace el Integrador al fusionar los módulos de
  deducciones de la tanda (art. 77.1.b). Aquí entra como un único importe y se prueba que se resta
  íntegro.
- **El importe agregado `article_68_2_to_68_5_deductions`**: es el hueco ya registrado de la Oleada 1
  (`docs/WAVE1_BACKLOG.json`, W1-20) y entra del llamador. Los casos del §2 y del §7 fijan que el
  `scope` recibe el importe **total** y no la mitad, y que acota en `$0` lo que llega fuera de
  dominio.
- **Los requisitos de situación patrimonial de los arts. 69 y 70** que el art. 77.1.a) invoca: son
  límites de la deducción que aplica el módulo de la deducción correspondiente, no de este cierre; el
  importe llega ya con ellos aplicados (ADR 003 §4.4, precondición del llamador).
