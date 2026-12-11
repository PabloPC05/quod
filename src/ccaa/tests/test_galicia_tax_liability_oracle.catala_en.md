> Using Galicia_tax_liability

# Tests (Oracle) — W2-GA-15 Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77

Oracle ciego del ticket `W2-GA-15` (arts. 56.3, 73 y 77 LIRPF, con el art. 4 bis del Decreto Legislativo
1/2011 de Galicia como mínimo autonómico). Los valores esperados de este fichero están deducidos a mano
del texto fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del
módulo ni de su test (`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están
mal y se escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161) para el art. 4 bis del
Decreto Legislativo 1/2011 y `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los
arts. 56, 57 a 60, 73 y 77 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/galicia.json`, con huella
`0515174b57ffea27de7fca40e675d880d8067de2416a72b0fabbcdf5c0580730`: un `scope` `GaliciaTaxLiability` con
cuatro salidas de tipo `money` —`regional_allowance_adjustment`, `regional_general_gross_tax`,
`regional_savings_gross_tax` y `regional_net_tax_liability`— y las tres `internal` que el precepto nombra.

`gross_tax_scope` es un subscope `Galicia_scale.GaliciaGrossTax` cuyas cinco entradas tienen el mismo
nombre que las cinco entradas homónimas de este `scope` (`general_taxable_base`,
`savings_taxable_base`, `regional_personal_and_family_allowance`, `food_annuities_to_children` y
`children_entitled_to_descendants_allowance`). Los casos definen **solo** las entradas de
`GaliciaTaxLiability`: que las cinco lleguen al subscope es contrato del módulo, y un caso que las
definiera dos veces no probaría nada sobre ese enlace.

## 1. Texto fijado

Art. 56.3 LIRPF, el ajuste del mínimo:

El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

Art. 73 LIRPF, la cuota íntegra autonómica:

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Art. 77 LIRPF, la cuota líquida autonómica:

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Art. 4 bis del Decreto Legislativo 1/2011 (mínimo autonómico) frente a los arts. 57 a 60 LIRPF (mínimo
estatal antes de la modulación), cuantía a cuantía:

| Mínimo | Galicia (art. 4 bis) | Estatal (arts. 57 a 60) | Diferencia |
| :--- | ---: | ---: | ---: |
| Contribuyente | 5.789,00 | 5.550,00 | 239,00 |
| Contribuyente > 65 años | +1.199,00 | +1.150,00 | 49,00 |
| Contribuyente > 75 años (adicional) | +1.460,00 | +1.400,00 | 60,00 |
| Descendiente 1.º | 2.503,00 | 2.400,00 | 103,00 |
| Descendiente 2.º | 2.816,00 | 2.700,00 | 116,00 |
| Descendiente 3.º | 4.172,00 | 4.000,00 | 172,00 |
| Descendiente 4.º y siguientes | 4.694,00 | 4.500,00 | 194,00 |
| Descendiente < 3 años (adicional) | +2.920,00 | +2.800,00 | 120,00 |
| Ascendiente | 1.199,00 | 1.150,00 | 49,00 |
| Ascendiente > 75 años (adicional) | +1.460,00 | +1.400,00 | 60,00 |
| Discapacidad del contribuyente (≥ 33 % / ≥ 65 %) | 3.129,00 / 9.387,00 | 3.000,00 / 9.000,00 | 129,00 / 387,00 |
| Gastos de asistencia (adicional) | +3.129,00 | +3.000,00 | 129,00 |
| Discapacidad de ascendientes y descendientes | 3.129,00 / 9.387,00 | 3.000,00 / 9.000,00 | 129,00 / 387,00 |

La tabla del art. 4 del Decreto Legislativo 1/2011, que entra aquí solo por el art. 73 (la cuota íntegra
se recibe del subscope), es la misma que prueba `W2-GA-01`:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.985,35 | 9,00 % |
| 12.985,35 | 1.168,68 | 8.083,25 | 11,65 % |
| 21.068,60 | 2.110,38 | 14.131,40 | 14,90 % |
| 35.200,00 | 4.215,96 | 24.800,00 | 18,40 % |
| 60.000,00 | 8.779,16 | En adelante | 22,50 % |

## 2. Convenciones que fijan los valores esperados

1. **Ajuste del art. 56.3 = resta de dos importes legales.** El precepto dice «incrementados o
   disminuidos … en los importes … aprobados por la Comunidad Autónoma», de modo que la magnitud es la
   diferencia entre el mínimo autonómico y el estatal, sin valor absoluto ni recorte: un ajuste negativo
   sería una comunidad con mínimos inferiores a los estatales, supuesto que la letra contempla
   («disminuidos») aunque Galicia no lo produzca en 2026. Es la misma regla que `ADR 003` §4.1 deja para
   los importes que no son deducciones en cuota: «Fuera de esos casos el signo se conserva y se ve».
2. **El ajuste no entra en la cuota líquida.** El mínimo autonómico modula la escala a través de
   `gross_tax_scope` (art. 74.1.2.º LIRPF, ticket `W2-GA-01`); `regional_allowance_adjustment` es una
   salida informativa para `Minimo_personal.TotalPersonalAndFamilyAllowance`. Por eso los casos del §3
   tienen bases a `$0`: aíslan la resta sin fabricar una cuota.
3. **Redondeo por operación de `money`** (`src/core/fiscal_types.catala_en.md` §4 y ADR 003 §3.d): cada
   producto de una escala redondea a céntimos alejándose de cero y la cuota es la suma de importes ya
   redondeados. El 50 % del art. 77.1.a) es un `money` (`internal regional_half_of_article_68_deductions
   content money` en la spec congelada, igual que `State_deductions.StateNetTaxLiability` del art.
   67.1.b), W1-16), así que **se redondea una sola vez al convertirlo**, y el medio céntimo sube:
   `$0.01 × 50 % = 0,005 → $0.01` y `$0.03 × 50 % = 0,015 → $0.02`. La spec de Madrid
   (`W2-M-18`) lleva ese mismo 50 % en `decimal` y no es la de este ticket: los casos §4 lo discriminan.
4. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo importe total a
   la cuota íntegra estatal (`State_deductions.StateNetTaxLiability`, W1-16). Aquí solo se resta la mitad:
   el caso `C1` cae de `$1,168.68` a `$668.68` con `$1,000.00` de deducciones del art. 68, no a `$168.68`.
5. **Datos fuera de dominio: acotado en `$0` documentado.** ADR 003 §4.1, regla de las deducciones de la
   Oleada 2: «toda deducción en cuota (estatal o autonómica) es una minoración y su importe nunca es
   negativo: si una entrada fuera de dominio … diera un resultado negativo, la salida se acota en `$0`».
   El acotado se aplica **a cada sumando** de `regional_deductions`, que son deducciones una a una, y al
   50 % de `article_68_2_to_68_5_deductions`. No se aplica a `regional_allowance_adjustment`, que no es una
   deducción (§2.1).
6. **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en el límite `u` la cuota es
   exactamente la de la columna «Cuota íntegra» del BOE. Con un mínimo autonómico a `$0` la cuota general
   es esa columna sin más, que es lo que usan los casos del §3.2.
7. **Suelo del art. 77.2.** «no podrá ser negativo» es una regla con su propio supuesto de hecho, no una
   condición negativa de la regla general: se modela con `label` y `exception` (`AGENTS.md` §1.2). La
   frontera del umbral `$0` del backlog se prueba en `-$0.01`, `$0.00` y `$0.01` de cuota antes del suelo
   (§6).

## 3. Art. 56.3 — ajuste del mínimo

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Adjustment_General_Minimum:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Adjustment_General_Minimum:
  # A1. Contribuyente menor de 65 años, sin descendientes ni ascendientes.
  # Art. 4 bis.1.a): 5.789,00. Art. 57.1: 5.550,00. 5.789,00 - 5.550,00 = 239,00.
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $239.00
  # Sin bases no hay escala que aplicar: las dos cuotas son $0.00 (art. 73).
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Adjustment_Complete_Minimum:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Adjustment_Complete_Minimum:
  # A2. Contribuyente de 68 años (art. 4 bis.1.b: 5.789,00 + 1.199,00),
  # descendiente 1.º de 2 años (2.503,00 + 2.920,00), descendiente 2.º de 5 años
  # (2.816,00) y ascendiente de 78 años (1.199,00 + 1.460,00).
  #   autonómico: 5.789 + 1.199 + 5.423 + 2.816 + 2.659 = 17.886,00
  #   estatal:    5.550 + 1.150 + 5.200 + 2.700 + 2.550 = 17.150,00
  # El ajuste es la diferencia de las dos sumas, no la suma de las diferencias
  # (que daría 49 + 120 + 116 + 60 = 345,00): 17.886,00 - 17.150,00 = 736,00.
  definition result.regional_personal_and_family_allowance equals $17,886.00
  definition result.state_personal_and_family_allowance equals $17,150.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $736.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Adjustment_Zero:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Adjustment_Zero:
  # A3. Mínimos iguales: 5.550,00 - 5.550,00 = 0,00. Punto u del umbral $0.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Adjustment_Negative_Out_Of_Domain:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Adjustment_Negative_Out_Of_Domain:
  # A4. Mínimo autonómico menor que el estatal, que Galicia no produce en 2026 pero
  # que el art. 56.3 contempla («disminuidos»): 5.550,00 - 5.789,00 = -239,00. El
  # signo se conserva (ADR 003 §4.1): recortarlo a $0 ocultaría una modulación que la
  # ley manda y falsearía el dato que suma TotalPersonalAndFamilyAllowance.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,789.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$239.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Adjustment_Plus_One_Cent:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Adjustment_Plus_One_Cent:
  # A5. Punto u + 0,01 del umbral: 5.789,01 - 5.789,00 = 0,01.
  definition result.regional_personal_and_family_allowance equals $5,789.01
  definition result.state_personal_and_family_allowance equals $5,789.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.01

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Adjustment_Minus_One_Cent:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Adjustment_Minus_One_Cent:
  # A6. Punto u - 0,01 del umbral: 5.788,99 - 5.789,00 = -0,01.
  definition result.regional_personal_and_family_allowance equals $5,788.99
  definition result.state_personal_and_family_allowance equals $5,789.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$0.01
```

## 4. Art. 73 — cuota íntegra autonómica

El art. 73 no introduce ninguna operación propia: suma las cuantías de los arts. 74 y 76 que calcula
`gross_tax_scope`. Estos casos fijan que las dos cuotas llegan a las salidas y que su suma es la que resta
el art. 77.1.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Gross_Tax_General_And_Savings:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Gross_Tax_General_And_Savings:
  # B1. Base general 40.000,00 con mínimo autonómico 5.789,00, y base del ahorro
  # 10.000,00 que absorbe el mínimo entero en la general (art. 56.2, párrafo primero).
  # Art. 4, cuota de 40.000,00: 12.985,35 x 9 % = 1.168,68; 8.083,25 x 11,65 % =
  # 941,70; 14.131,40 x 14,90 % = 2.105,58; 4.800,00 x 18,40 % = 883,20; suma
  # 5.099,16. Art. 74.1.2.º, cuota de 5.789,00: 5.789,00 x 9 % = 521,01.
  #   5.099,16 - 521,01 = 4.578,15.
  # Art. 76, cuota de 10.000,00: 6.000 x 9,5 % = 570,00; 4.000 x 10,5 % = 420,00;
  # suma 990,00, sin mínimo que restar en el ahorro.
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,578.15
  assertion result.regional_savings_gross_tax = $990.00
  # Art. 77.1 sin deducciones: la cuota líquida es la íntegra del art. 73.
  assertion result.regional_net_tax_liability = $5,568.15

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_12985_35:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_12985_35:
  # B2a. Límite del primer tramo: 12.985,35 x 9 % = 1.168,6815 -> 1.168,68, que es
  # la columna «Cuota íntegra» del BOE. El límite pertenece al tramo inferior: el
  # tramo siguiente arranca en 12.985,35 con exceso cero (ADR 003 §1.2.2).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,168.68
  assertion result.regional_net_tax_liability = $1,168.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_Plus_One_Cent:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_Plus_One_Cent:
  # B2b. Punto u + 0,01 del primer límite: 12.985,36. El céntimo de exceso en el
  # tramo del 11,65 % aporta 0,01 x 11,65 % = 0,001165 -> 0,00, de modo que la cuota
  # no se mueve (fiscal_math.catala_en.md §4.2): 1.168,68 + 0,00 = 1.168,68.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.36
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,168.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_21068_60:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_21068_60:
  # B2c. Límite del segundo tramo: 1.168,68 + 8.083,25 x 11,65 % (941,698625 ->
  # 941,70) = 2.110,38, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $21,068.60
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,110.38

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_35200_00:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_35200_00:
  # B2d. Límite del tercer tramo: 2.110,38 + 14.131,40 x 14,90 % (2.105,5786 ->
  # 2.105,58) = 4.215,96, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $35,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,215.96

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_60000_00:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Bracket_Limit_60000_00:
  # B2e. Límite del cuarto tramo: 4.215,96 + 24.800,00 x 18,40 % (4.563,20) =
  # 8.779,16, la columna del BOE. El último tramo arranca aquí y grava «en adelante».
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,779.16

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Savings_Limit_6000_00:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Savings_Limit_6000_00:
  # B3a. Límite del primer tramo del ahorro (art. 76.1.º): 6.000,00 x 9,5 % =
  # 570,00, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Savings_Limit_50000_00:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Savings_Limit_50000_00:
  # B3b. Límite del segundo tramo del ahorro: 570,00 + 44.000,00 x 10,5 %
  # (4.620,00) = 5.190,00, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Minimum_Spills_To_Savings:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Minimum_Spills_To_Savings:
  # B4. Art. 56.2, párrafo segundo: base general 2.000,00 menor que el mínimo
  # 5.789,00, de modo que el mínimo forma parte de la general por 2.000,00 y del
  # ahorro por el resto, 3.789,00. La cuota general es 0,00 (la escala sobre 2.000,00
  # menos la escala sobre 2.000,00). Ahorro: 10.000,00 x escala (990,00) menos
  # 3.789,00 x 9,5 % = 359,955 -> 359,96; 990,00 - 359,96 = 630,04.
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $630.04

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Food_Annuities_Pass_Through:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Food_Annuities_Pass_Through:
  # B5. Art. 75 LIRPF: anualidades de 5.000,00 con hijos sin derecho al mínimo por
  # descendientes. La escala va por separado a las anualidades (5.000,00 x 9 % =
  # 450,00) y al resto (30.000,00 - 5.000,00 = 25.000,00: 1.168,68 + 941,70 +
  # 3.931,40 x 14,90 % = 585,7786 -> 585,78; suma 2.696,16), y el total se minora en
  # la escala sobre el mínimo incrementado en 1.980,00: 5.789,00 + 1.980,00 =
  # 7.769,00 x 9 % = 699,21. 450,00 + 2.696,16 - 699,21 = 2.446,95.
  # Ahorro: 20.000,00 -> 570,00 + 14.000,00 x 10,5 % (1.470,00) = 2.040,00, sin
  # parte del mínimo que restar (el mínimo autonómico cabe entero en la general).
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,446.95
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_net_tax_liability = $4,486.95
```

## 5. Art. 77.1.a) — el 50 % de las deducciones del art. 68.2 a 68.5

Los casos de esta sección aíslan el 50 % sobre una cuota íntegra conocida: base general 12.985,35 con
mínimo autonómico `$0`, de forma que `regional_general_gross_tax` es la columna «Cuota íntegra» del
art. 4, `$1,168.68` (§3.2, caso B2a). El mínimo a `$0` es un valor de laboratorio para aislar la resta; el
mínimo real de Galicia es 5.789,00 y ya está probado en A1, B1 y B4.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Half_Of_Article_68_Deductions:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Half_Of_Article_68_Deductions:
  # C1. «El 50 por ciento del importe total»: 1.000,00 x 50 % = 500,00.
  #   1.168,68 - 500,00 = 668,68. Restar el 100 % (duplicar el 50 % del art. 67.1.b
  # estatal) daría 168,68; no restar nada daría 1.168,68.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $668.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Half_Cent_Of_One_Cent:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Half_Cent_Of_One_Cent:
  # C2. Medio céntimo obligatorio: 0,01 x 50 % = 0,005. El 50 % se lleva en `money`
  # (spec congelada: internal regional_half_of_article_68_deductions content money),
  # y `money` redondea alejándose de cero, de modo que 0,005 -> 0,01.
  #   1.168,68 - 0,01 = 1.168,67.
  # Arrastrar el medio céntimo en `decimal` (la lectura de MadridRegionalSettlement)
  # daría 1.168,675 -> 1.168,68: el caso discrimina las dos specs.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,168.67

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Half_Cent_Of_Three_Cents:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Half_Cent_Of_Three_Cents:
  # C3. Otro medio céntimo, con el empate al alza: 0,03 x 50 % = 0,015 -> 0,02.
  #   1.168,68 - 0,02 = 1.168,66. Truncar el 50 % a 0,01 (o redondear al par) daría
  #   1.168,67.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.03
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,168.66

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Negative_Article_68_Clamped:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Negative_Article_68_Clamped:
  # C4. Importe del art. 68 fuera de dominio: -1.000,00. El 50 % sería -500,00 y la
  # deducción en cuota no puede ser negativa (ADR 003 §4.1, regla de las deducciones
  # de la Oleada 2), así que se acota a 0,00 y la cuota no sube: queda en 1.168,68.
  # Sin el acotado, la cuota líquida subiría a 1.668,68, que es lo que la auditoría
  # del cierre de la oleada prohíbe.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,168.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Half_Reaches_Zero:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Half_Reaches_Zero:
  # C5. El 50 % que anula exactamente la cuota: 2.337,36 x 50 % = 1.168,68 y
  #   1.168,68 - 1.168,68 = 0,00. La cuota antes del suelo es exactamente cero, de
  #   modo que manda la regla general del art. 77.1 y no la excepción del 77.2:
  #   el resultado es el mismo número por las dos vías, pero el caso fija el punto u
  #   del umbral del backlog sin depender del suelo.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,337.36
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00
```

## 6. Art. 77.1.b) — deducciones autonómicas como lista

El art. 77.1.b) resta «el importe de las deducciones establecidas por la Comunidad Autónoma». La lista
llega con cada deducción ya cuantificada y con las incompatibilidades del art. 5 resueltas por el
llamador, así que aquí solo se suma y se resta. El acotado en `$0` es por sumando: cada elemento es una
deducción, y una deducción negativa no puede aumentar la cuota ni anular la de otro concepto (ADR 003
§4.1).

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Empty_Deductions_List:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Empty_Deductions_List:
  # D1. Lista vacía: el contribuyente no aplica ninguna deducción autonómica. La suma
  # es 0,00 y la cuota líquida queda en la íntegra, 1.168,68. Extremo inferior del
  # recorrido de la lista (clase empty_and_singleton_list).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,168.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Singleton_Deductions_List:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Singleton_Deductions_List:
  # D2. Lista de un solo elemento: la deducción para familias con hijos e hijas del
  # art. 5.Tres.1 (250,00). 1.168,68 - 250,00 = 918,68. Extremo superior del
  # recorrido de un solo elemento (clase empty_and_singleton_list).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00]
  assertion result.regional_net_tax_liability = $918.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Several_Deductions_And_Half:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Several_Deductions_And_Half:
  # D3. Tres deducciones autonómicas y una estatal en la misma cuota:
  #   art. 5.Tres.1 (250,00) + art. 5.Dos.1.b (300,00) + art. 5.Veinticinco
  #   (material escolar, 105,00) = 655,00; y 100,00 x 50 % = 50,00 del art. 68.
  #   1.168,68 - 50,00 - 655,00 = 463,68. La suma de la lista es exacta y el orden de
  #   las dos restas no altera el resultado.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$250.00; $300.00; $105.00]
  assertion result.regional_net_tax_liability = $463.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Negative_Deduction_Clamped:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Negative_Deduction_Clamped:
  # D4. Deducción autonómica fuera de dominio: -250,00. El importe se acota a 0,00
  # (ADR 003 §4.1) y la cuota queda en 1.168,68; sin el acotado la resta de -250,00
  # la subiría a 1.418,68.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $1,168.68

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Mixed_Deductions_Clamped_Per_Item:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Mixed_Deductions_Clamped_Per_Item:
  # D5. Lista mixta, con el acotado por sumando y no por el total: -250,00 aporta
  # 0,00 y 100,00 aporta 100,00, así que se restan 100,00 y la cuota es 1.068,68.
  # Acotar la suma en lugar de cada sumando daría 100,00 - 250,00 = -150,00 -> 0,00 y
  # la cuota quedaría en 1.168,68: el caso fija la lectura por sumando, que es la que
  # corresponde a «el importe de las deducciones» una a una.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $1,068.68
```

## 7. Art. 77.2 — el resultado no puede ser negativo

La frontera del umbral `$0` del backlog se prueba en los tres puntos: `u - 0,01` (cuota antes del suelo
`-0,01`), `u` (`0,00`) y `u + 0,01` (`0,01`). La cuota antes del suelo es `$1,168.68` menos las
deducciones, así que los tres puntos se alcanzan con una lista de un solo elemento de
`$1,168.69`, `$1,168.68` y `$1,168.67`.

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Floor_Minus_One_Cent:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Floor_Minus_One_Cent:
  # E1. Punto u - 0,01: 1.168,68 - 1.168,69 = -0,01, que el art. 77.2 recorta a 0,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,168.69]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Floor_Exactly_Zero:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Floor_Exactly_Zero:
  # E2. Punto u: 1.168,68 - 1.168,68 = 0,00. «no podrá ser negativo» no se activa
  # porque no hay resultado negativo que corregir; el valor es el mismo por las dos
  # ramas, que es lo que comprueba el caso.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,168.68]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Floor_Plus_One_Cent:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Floor_Plus_One_Cent:
  # E3. Punto u + 0,01: 1.168,68 - 1.168,67 = 0,01, que el suelo no toca. Es la
  # prueba de que el art. 77.2 no recorta a cero una cuota positiva.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,168.67]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Floor_Far_Below_Zero:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Floor_Far_Below_Zero:
  # E4. Las dos deducciones juntas exceden la cuota con holgura:
  #   1.168,68 - 500,00 (50 % de 1.000,00) - 5.000,00 = -4.331,32 -> 0,00. El suelo
  #   se aplica al resultado de las dos restas del apartado 1, no a cada una.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,985.35
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$5,000.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 8. Caso integrado

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA15_Integrated_Settlement:
  output result scope Galicia_tax_liability.GaliciaTaxLiability

scope Test_Oracle_Galicia_W2GA15_Integrated_Settlement:
  # F1. Liquidación completa con las cuatro salidas: base general 40.000,00, base del
  # ahorro 10.000,00, mínimo autonómico 5.789,00 y estatal 5.550,00, 1.000,00 de
  # deducciones de los apartados 2 a 5 del art. 68 y dos deducciones autonómicas
  # (250,00 del art. 5.Tres.1 y 300,00 del art. 5.Dos.1.b).
  #   ajuste 56.3: 5.789,00 - 5.550,00 = 239,00
  #   cuota íntegra general: 5.099,16 - 521,01 = 4.578,15 (B1)
  #   cuota íntegra del ahorro: 990,00 (B1)
  #   art. 73: 4.578,15 + 990,00 = 5.568,15
  #   art. 77.1.a): 1.000,00 x 50 % = 500,00
  #   art. 77.1.b): 250,00 + 300,00 = 550,00
  #   art. 77.1: 5.568,15 - 500,00 - 550,00 = 4.518,15, que no es negativo (77.2).
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$250.00; $300.00]
  assertion result.regional_allowance_adjustment = $239.00
  assertion result.regional_general_gross_tax = $4,578.15
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $4,518.15
```

## 9. Índice de casos

| Caso | Precepto | Qué fija |
| :--- | :--- | :--- |
| A1 | 56.3 | Ajuste del mínimo general: 5.789,00 − 5.550,00 = 239,00 |
| A2 | 56.3 | Ajuste del mínimo completo (17.886,00 − 17.150,00 = 736,00) |
| A3 | 56.3 | Ajuste cero |
| A4 | 56.3 | Ajuste negativo (fuera de dominio): el signo se conserva |
| A5 | 56.3 | Frontera `u + 0,01` del ajuste |
| A6 | 56.3 | Frontera `u − 0,01` del ajuste |
| B1 | 73 | Suma de las cuotas general y del ahorro: 4.578,15 + 990,00 |
| B2a | 73 / art. 4 | Límite 12.985,35 = 1.168,68 (columna del BOE) |
| B2b | 73 / art. 4 | Límite + 0,01: la cuota no se mueve |
| B2c | 73 / art. 4 | Límite 21.068,60 = 2.110,38 |
| B2d | 73 / art. 4 | Límite 35.200,00 = 4.215,96 |
| B2e | 73 / art. 4 | Límite 60.000,00 = 8.779,16 |
| B3a | 73 / 76 | Límite del ahorro 6.000,00 = 570,00 |
| B3b | 73 / 76 | Límite del ahorro 50.000,00 = 5.190,00 |
| B4 | 56.2 / 73 | Mínimo que desborda al ahorro: 630,04 |
| B5 | 75 / 73 | Anualidades por alimentos: 2.446,95 + 2.040,00 |
| C1 | 77.1.a) | El 50 % no es el 100 %: 1.000,00 → 500,00 |
| C2 | 77.1.a) | Medio céntimo: 0,01 → 0,005 → 0,01 |
| C3 | 77.1.a) | Medio céntimo al alza: 0,03 → 0,015 → 0,02 |
| C4 | 77.1.a) | Importe negativo acotado: la cuota no sube |
| C5 | 77.1.a) | El 50 % anula la cuota exactamente |
| D1 | 77.1.b) | Lista vacía |
| D2 | 77.1.b) | Lista de un elemento (250,00) |
| D3 | 77.1.b) | Tres deducciones (655,00) con el 50 % del art. 68 |
| D4 | 77.1.b) | Deducción negativa acotada |
| D5 | 77.1.b) | Acotado por sumando en una lista mixta |
| E1 | 77.2 | Cuota antes del suelo −0,01 → 0,00 |
| E2 | 77.2 | Cuota antes del suelo 0,00 → 0,00 |
| E3 | 77.2 | Cuota antes del suelo 0,01 → 0,01 |
| E4 | 77.2 | Deducciones que exceden la cuota con holgura |
| F1 | 56.3, 73, 77 | Liquidación integrada con las cuatro salidas |
