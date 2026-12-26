> Using Ip_foreign_tax_and_ceuta_bonus

# Tests (Oracle) — W5-IP-18

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — arts. 32 y 33

El tipo medio se expresa con dos decimales; con base liquidable cero se evita dividir por cero. La bonificación corresponde al 75 % de la cuota proporcional a los activos de Ceuta y Melilla.

```catala
#[test]
declaration scope Test_W5IP18_Divisor_Cero_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Divisor_Cero_Oracle:
  definition result.foreign_tax_paid equals $100.00
  definition result.gross_tax equals $0.00
  definition result.liquidable_base equals $0.00
  definition result.foreign_taxed_liquidable_base equals $0.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 0%
  assertion result.deduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_W5IP18_Tipo_Medio_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Tipo_Medio_Oracle:
  definition result.foreign_tax_paid equals $100.00
  definition result.gross_tax equals $1.00
  definition result.liquidable_base equals $100.00
  definition result.foreign_taxed_liquidable_base equals $50.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 1.0
  assertion result.deduction_amount = $0.50
```

```catala
#[test]
declaration scope Test_W5IP18_Ceuta_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Oracle:
  definition result.ceuta_melilla_assets_value equals $25.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 25%
  assertion result.bonus_amount = $18.75
```

```catala
#[test]
declaration scope Test_W5IP18_Ceuta_Divisor_Cero_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Divisor_Cero_Oracle:
  definition result.ceuta_melilla_assets_value equals $0.00
  definition result.total_computable_assets_value equals $0.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 0%
  assertion result.bonus_amount = $0.00
```
```catala
#[test]
declaration scope Test_W5IP18_Tratado_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Tratado_Oracle:
  definition result.foreign_tax_paid equals $50.00
  definition result.gross_tax equals $100.00
  definition result.liquidable_base equals $400.00
  definition result.foreign_taxed_liquidable_base equals $400.00
  definition result.international_treaty_provides_otherwise equals true
  definition result.treaty_deduction_amount equals $25.00
  assertion result.deduction_amount = $25.00
```

## Fronteras del divisor cero — art. 32.2

Con cuota íntegra de $5,00, una base liquidable negativa o nula produce tipo 0,00 %; con $0,01, el tipo resulta 50.000,00 %. La deducción doméstica se limita al impuesto efectivamente pagado.

```catala
#[test]
declaration scope Test_W5IP18_Divisor_Menos_Un_Centavo_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Divisor_Menos_Un_Centavo_Oracle:
  definition result.foreign_tax_paid equals $10.00
  definition result.gross_tax equals $5.00
  definition result.liquidable_base equals -$0.01
  definition result.foreign_taxed_liquidable_base equals $20.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 0%
  assertion result.deduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_W5IP18_Divisor_Un_Centavo_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_W5IP18_Divisor_Un_Centavo_Oracle:
  definition result.foreign_tax_paid equals $10.00
  definition result.gross_tax equals $5.00
  definition result.liquidable_base equals $0.01
  definition result.foreign_taxed_liquidable_base equals $20.00
  definition result.international_treaty_provides_otherwise equals false
  definition result.treaty_deduction_amount equals $0.00
  assertion result.effective_average_rate = 50000.0
  assertion result.deduction_amount = $10.00
```

## Fronteras de la proporción y bonificación del 75 % — art. 33.uno

Con cuota íntegra y total de bienes computables de $100,00, la parte bonificable pasa por 0 %, 74,99 %, 75 % y 75,01 %. La bonificación es el 75 % de la cuota proporcional: $0,00, $56,24, $56,25 y $56,26, respectivamente.

```catala
#[test]
declaration scope Test_W5IP18_Ceuta_Proporcion_Cero_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Proporcion_Cero_Oracle:
  definition result.ceuta_melilla_assets_value equals $0.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 0%
  assertion result.bonus_amount = $0.00
```

```catala
#[test]
declaration scope Test_W5IP18_Ceuta_Proporcion_7499_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Proporcion_7499_Oracle:
  definition result.ceuta_melilla_assets_value equals $74.99
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 74.99%
  assertion result.bonus_amount = $56.24
```

```catala
#[test]
declaration scope Test_W5IP18_Ceuta_Proporcion_75_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Proporcion_75_Oracle:
  definition result.ceuta_melilla_assets_value equals $75.00
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 75%
  assertion result.bonus_amount = $56.25
```

```catala
#[test]
declaration scope Test_W5IP18_Ceuta_Proporcion_7501_Oracle:
  output result scope Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_W5IP18_Ceuta_Proporcion_7501_Oracle:
  definition result.ceuta_melilla_assets_value equals $75.01
  definition result.total_computable_assets_value equals $100.00
  definition result.gross_tax equals $100.00
  definition result.taxpayer_resides_in_city equals true
  definition result.shares_or_permanent_establishment_in_city equals false
  assertion result.asset_share = 75.01%
  assertion result.bonus_amount = $56.26
```
