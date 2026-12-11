> Using Aragon_investment_deductions

# Tests (Coder) — W2-AR-07 Deducciones por inversión en el segmento de empresas en expansión del MAB, en entidades nuevas y en entidades de la economía social (arts. 110-8, 110-9 y 110-19)

Cubre los umbrales del ticket que el módulo aplica de verdad —los topes de **10.000,00** euros del
art. 110-8.1 y de **4.000,00** euros de los arts. 110-9.2 y 110-19.1— y la base máxima estatal de
**100.000,00** euros del art. 68.1 LIRPF a la que se remite el art. 110-9.2.

Los tres topes recaen sobre la deducción y no sobre la cantidad entregada, así que la frontera se
prueba **en el espacio de la entrada**: con el 20 por 100, la deducción vale exactamente 10.000,00
euros cuando se invierten 50.000,00 euros, y 4.000,00 euros cuando se invierten o aportan 20.000,00.
El punto `u - 0,01` de la deducción se alcanza con 49.999,95 y 19.999,95 euros de entrada, y el punto
`u + 0,01` —10.000,01 y 4.000,01 euros de deducción antes del tope— solo se ve en la entrada, porque
es el tope el que lo reduce: por eso el caso superior comprueba que la salida se queda en `u`.

La base máxima estatal de **100.000,00** euros no es una entrada del módulo: el art. 110-9.2 recibe
`investment_exceeding_state_maximum_base`, la cuantía invertida que **supera** esa base, ya depurada
por la regla de reinversión del apartado 3 (decisión 3 del módulo). La frontera se prueba por tanto
como la traduce el llamador: inversión total de 99.999,99 euros → exceso nulo (nunca negativo, y el
suelo `$0` lo recoge), 100.000,00 euros → exceso `$0.00`, y 100.000,01 euros → exceso `$0.01`, que al
20 por 100 son 0,002 y no llegan al céntimo. El primer céntimo de deducción aparece con 0,05 euros de
exceso.

Clases de entrada obligatorias del ticket, las dos que declara el backlog:

- `negative_money`: cantidades invertidas y aportadas negativas en los tres *scope*, más el exceso
  negativo de base del art. 110-9.2. Un dato fuera de dominio no puede producir una minoración
  negativa: la salida se acota en `$0.00` (decisión 6 del módulo; ADR 003 §4.1).
- `zero_divisor`: el ticket no declara `zero_divisor_fields` y el módulo no divide por nada, así que
  la clase se cubre con la entrada de base del art. 110-9.2 a `$0.00`, que es la magnitud que el
  llamador calcula como diferencia contra la base máxima estatal y que aquí no se usa como divisor.
  No hay ningún cociente que blindar.

Extremos inferiores: cada salida se prueba en `$0.00` y en `$0.01` de entrada. Con un céntimo
invertido el 20 por 100 son 0,002 euros y la deducción es `$0.00` en los tres casos; con siete
céntimos (`$0.07`) son 0,014 y el redondeo de `money` de `src/core/fiscal_types.catala_en.md` §4 los
lleva a `$0.01`. `Test_W2AR07_Art8_Single_Rounding_Of_The_Product` fija ese redondeo único.

## 1. Art. 110-8 — tope de 10.000,00 euros

```catala
#[test]
declaration scope Test_W2AR07_Art8_At_Ten_Thousand:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction

scope Test_W2AR07_Art8_At_Ten_Thousand:
  # Art. 110-8.1, umbral `u`: 50.000,00 euros al 20 por 100 dan exactamente la deducción máxima de
  # 10.000,00 euros, sin que el tope recorte nada.
  definition result.investment_in_mab_expansion_segment equals $50,000.00
  assertion result.mab_expansion_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art8_Just_Below_Ten_Thousand:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction

scope Test_W2AR07_Art8_Just_Below_Ten_Thousand:
  # Frontera `u - 0,01`: 49.999,95 euros dan 9.999,99 euros de deducción, un céntimo por debajo del
  # tope.
  definition result.investment_in_mab_expansion_segment equals $49,999.95
  assertion result.mab_expansion_investment_deduction = $9,999.99
```

```catala
#[test]
declaration scope Test_W2AR07_Art8_Just_Above_Ten_Thousand:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction

scope Test_W2AR07_Art8_Just_Above_Ten_Thousand:
  # Frontera `u + 0,01`: 50.000,05 euros darían $10,000.01 de deducción y el tope del art. 110-8.1
  # la deja en $10,000.00.
  definition result.investment_in_mab_expansion_segment equals $50,000.05
  assertion result.mab_expansion_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art8_Single_Rounding_Of_The_Product:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction

scope Test_W2AR07_Art8_Single_Rounding_Of_The_Product:
  # El 20 por 100 de 0,07 euros son 0,014 exactos: una sola conversión a `money` redondea a
  # $0.01 (ADR 003 §3.c.1 y §3.d.1; `fiscal_types.catala_en.md` §4, mitad hacia arriba en valor
  # absoluto). Truncar la cadena en céntimos daría $0.00.
  definition result.investment_in_mab_expansion_segment equals $0.07
  assertion result.mab_expansion_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AR07_Art8_Zero_Investment:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction

scope Test_W2AR07_Art8_Zero_Investment:
  # Extremo inferior `$0`: sin inversión no hay base sobre la que aplicar el 20 por 100.
  definition result.investment_in_mab_expansion_segment equals $0.00
  assertion result.mab_expansion_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art8_One_Cent_Investment:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction

scope Test_W2AR07_Art8_One_Cent_Investment:
  # Extremo inferior `$0.01`: el 20 por 100 de un céntimo son 0,002 euros, que no llegan al céntimo
  # de deducción.
  definition result.investment_in_mab_expansion_segment equals $0.01
  assertion result.mab_expansion_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art8_Negative_Investment_Does_Not_Reduce:
  output result scope Aragon_investment_deductions.AragonMABExpansionInvestmentDeduction

scope Test_W2AR07_Art8_Negative_Investment_Does_Not_Reduce:
  # Clase `negative_money`: una cantidad invertida negativa está fuera de dominio y no puede generar
  # una deducción negativa (ADR 003 §4.1, regla de las deducciones). −1.000,00 euros al 20 por 100
  # son −200,00 y la salida se acota en $0.00.
  definition result.investment_in_mab_expansion_segment equals -$1,000.00
  assertion result.mab_expansion_investment_deduction = $0.00
```

## 2. Art. 110-9 — tope de 4.000,00 euros y base máxima estatal de 100.000,00 euros

```catala
#[test]
declaration scope Test_W2AR07_Art9_At_Four_Thousand:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_At_Four_Thousand:
  # Art. 110-9.2, umbral `u`: 20.000,00 euros de exceso sobre la base máxima estatal dan exactamente
  # los 4.000,00 euros del tope autonómico.
  definition result.investment_exceeding_state_maximum_base equals $20,000.00
  assertion result.new_company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art9_Just_Below_Four_Thousand:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_Just_Below_Four_Thousand:
  # Frontera `u - 0,01`: 19.999,95 euros de exceso dan 3.999,99 euros de deducción.
  definition result.investment_exceeding_state_maximum_base equals $19,999.95
  assertion result.new_company_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2AR07_Art9_Just_Above_Four_Thousand:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_Just_Above_Four_Thousand:
  # Frontera `u + 0,01`: 20.000,05 euros de exceso darían $4,000.01 y el tope del art. 110-9.2 la
  # deja en $4,000.00.
  definition result.investment_exceeding_state_maximum_base equals $20,000.05
  assertion result.new_company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art9_Investment_At_State_Maximum_Base:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_Investment_At_State_Maximum_Base:
  # Art. 110-9.2 con el art. 68.1.1.º LIRPF, umbral `u` en la magnitud del llamador: una inversión
  # total de $100,000.00 euros no supera la base máxima estatal de 100.000 euros anuales, el exceso
  # es $0.00 y no hay deducción aragonesa.
  definition result.investment_exceeding_state_maximum_base equals $0.00
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art9_Investment_Below_State_Maximum_Base:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_Investment_Below_State_Maximum_Base:
  # Frontera `u - 0,01`: con una inversión total de $99,999.99 euros no hay exceso que supere la
  # base máxima estatal. El llamador no puede entregar una diferencia negativa como base de la
  # deducción, y el suelo de la decisión 6 la deja en $0.00 aunque la reciba en −$0.01 (clase
  # `negative_money`).
  definition result.investment_exceeding_state_maximum_base equals -$0.01
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art9_Investment_Just_Above_State_Maximum_Base:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_Investment_Just_Above_State_Maximum_Base:
  # Frontera `u + 0,01`: con una inversión total de $100,000.01 euros el exceso es de un céntimo, el
  # 20 por 100 son 0,002 euros y la deducción se queda en $0.00.
  definition result.investment_exceeding_state_maximum_base equals $0.01
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art9_First_Cent_Of_Excess:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_First_Cent_Of_Excess:
  # El primer céntimo de deducción sobre el exceso aparece con 0,05 euros: el 20 por 100 son 0,01
  # exactos, sin redondeo de por medio.
  definition result.investment_exceeding_state_maximum_base equals $0.05
  assertion result.new_company_investment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AR07_Art9_Negative_Excess_Does_Not_Reduce:
  output result scope Aragon_investment_deductions.AragonNewCompanyInvestmentDeduction

scope Test_W2AR07_Art9_Negative_Excess_Does_Not_Reduce:
  # Clase `negative_money`: un exceso negativo de −20.000,00 euros daría −4.000,00 euros de
  # deducción y la salida se acota en $0.00 (ADR 003 §4.1).
  definition result.investment_exceeding_state_maximum_base equals -$20,000.00
  assertion result.new_company_investment_deduction = $0.00
```

## 3. Art. 110-19 — tope de 4.000,00 euros

```catala
#[test]
declaration scope Test_W2AR07_Art19_At_Four_Thousand:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction

scope Test_W2AR07_Art19_At_Four_Thousand:
  # Art. 110-19.1, umbral `u`: 20.000,00 euros de aportaciones dan exactamente los 4.000,00 euros del
  # tope.
  definition result.social_economy_contributions equals $20,000.00
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art19_Just_Below_Four_Thousand:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction

scope Test_W2AR07_Art19_Just_Below_Four_Thousand:
  # Frontera `u - 0,01`: 19.999,95 euros de aportaciones dan 3.999,99 euros de deducción.
  definition result.social_economy_contributions equals $19,999.95
  assertion result.social_economy_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W2AR07_Art19_Just_Above_Four_Thousand:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction

scope Test_W2AR07_Art19_Just_Above_Four_Thousand:
  # Frontera `u + 0,01`: 20.000,05 euros de aportaciones darían $4,000.01 y el tope del art. 110-19.1
  # la deja en $4,000.00.
  definition result.social_economy_contributions equals $20,000.05
  assertion result.social_economy_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art19_Zero_Contribution:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction

scope Test_W2AR07_Art19_Zero_Contribution:
  # Extremo inferior `$0`: sin aportaciones no hay base de la deducción.
  definition result.social_economy_contributions equals $0.00
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art19_One_Cent_Contribution:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction

scope Test_W2AR07_Art19_One_Cent_Contribution:
  # Extremo inferior `$0.01`: 0,002 euros de deducción no llegan al céntimo.
  definition result.social_economy_contributions equals $0.01
  assertion result.social_economy_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AR07_Art19_Negative_Contribution_Does_Not_Reduce:
  output result scope Aragon_investment_deductions.AragonSocialEconomyInvestmentDeduction

scope Test_W2AR07_Art19_Negative_Contribution_Does_Not_Reduce:
  # Clase `negative_money`: una aportación negativa de −500,00 euros daría −100,00 euros de deducción
  # y la salida se acota en $0.00 (ADR 003 §4.1).
  definition result.social_economy_contributions equals -$500.00
  assertion result.social_economy_investment_deduction = $0.00
```
