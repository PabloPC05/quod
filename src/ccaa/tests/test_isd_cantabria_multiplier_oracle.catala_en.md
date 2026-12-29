> Using Isd_cantabria_multiplier
> Using Isd_state_tariff_and_tax

# W8-CB-05 · Oracle ciego · ISD 2026 · Cantabria · patrimonio preexistente y cuota corregida

Fuentes fijadas en `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:759-787`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

Los tres techos son inclusivos. Al rebasarlos en un céntimo, la cuota corregida excede en un céntimo a la del coeficiente anterior. Los herederos desconocidos tributan provisionalmente al 2,4.

La íntegra de 10.000 permite leer directamente las cuatro cifras de cada coeficiente. Se comprueba el importe previo, la reducción por exceso y el prorrateo. El art. 8 queda fuera de este cálculo.

## Grupo I

```catala
#[test]
declaration scope Test_W8CB05_GroupIBelow0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIBelow0_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAt0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAt0_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAbove0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAbove0_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIBelow403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIBelow403000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAt403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAt403000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAbove403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAbove403000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $499.99
  assertion result.theoretical_tax_liability = $10,000.01
  assertion result.tax_liability = $10,000.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIBelow2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIBelow2007000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,500.00
  assertion result.tax_liability = $10,500.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAt2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAt2007000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,500.00
  assertion result.tax_liability = $10,500.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAbove2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAbove2007000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $11,000.00
  assertion result.excess_reduction = $499.99
  assertion result.theoretical_tax_liability = $10,500.01
  assertion result.tax_liability = $10,500.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIBelow4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIBelow4020000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $11,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $11,000.00
  assertion result.tax_liability = $11,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAt4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAt4020000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $11,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $11,000.00
  assertion result.tax_liability = $11,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIAbove4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIAbove4020000_Oracle:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $12,000.00
  assertion result.excess_reduction = $999.99
  assertion result.theoretical_tax_liability = $11,000.01
  assertion result.tax_liability = $11,000.01
```

## Grupo II

```catala
#[test]
declaration scope Test_W8CB05_GroupIIBelow0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIBelow0_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAt0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAt0_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAbove0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAbove0_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIBelow403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIBelow403000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAt403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAt403000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $10,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAbove403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAbove403000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $499.99
  assertion result.theoretical_tax_liability = $10,000.01
  assertion result.tax_liability = $10,000.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIBelow2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIBelow2007000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,500.00
  assertion result.tax_liability = $10,500.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAt2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAt2007000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,500.00
  assertion result.tax_liability = $10,500.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAbove2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAbove2007000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $11,000.00
  assertion result.excess_reduction = $499.99
  assertion result.theoretical_tax_liability = $10,500.01
  assertion result.tax_liability = $10,500.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIBelow4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIBelow4020000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $11,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $11,000.00
  assertion result.tax_liability = $11,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAt4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAt4020000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $11,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $11,000.00
  assertion result.tax_liability = $11,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIAbove4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIAbove4020000_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $12,000.00
  assertion result.excess_reduction = $999.99
  assertion result.theoretical_tax_liability = $11,000.01
  assertion result.tax_liability = $11,000.01
```

## Grupo III

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIBelow0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIBelow0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $15,882.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $15,882.00
  assertion result.tax_liability = $15,882.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAt0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAt0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $15,882.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $15,882.00
  assertion result.tax_liability = $15,882.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAbove0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAbove0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $15,882.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $15,882.00
  assertion result.tax_liability = $15,882.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIBelow403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIBelow403000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $15,882.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $15,882.00
  assertion result.tax_liability = $15,882.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAt403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAt403000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $15,882.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $15,882.00
  assertion result.tax_liability = $15,882.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAbove403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAbove403000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $16,676.00
  assertion result.excess_reduction = $793.99
  assertion result.theoretical_tax_liability = $15,882.01
  assertion result.tax_liability = $15,882.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIBelow2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIBelow2007000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $16,676.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $16,676.00
  assertion result.tax_liability = $16,676.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAt2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAt2007000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $16,676.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $16,676.00
  assertion result.tax_liability = $16,676.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAbove2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAbove2007000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $17,471.00
  assertion result.excess_reduction = $794.99
  assertion result.theoretical_tax_liability = $16,676.01
  assertion result.tax_liability = $16,676.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIBelow4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIBelow4020000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $17,471.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $17,471.00
  assertion result.tax_liability = $17,471.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAt4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAt4020000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $17,471.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $17,471.00
  assertion result.tax_liability = $17,471.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIIIAbove4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIIIAbove4020000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $19,059.00
  assertion result.excess_reduction = $1,587.99
  assertion result.theoretical_tax_liability = $17,471.01
  assertion result.tax_liability = $17,471.01
```

## Grupo IV

```catala
#[test]
declaration scope Test_W8CB05_GroupIVBelow0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVBelow0_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals -$0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $20,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $20,000.00
  assertion result.tax_liability = $20,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAt0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAt0_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $20,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $20,000.00
  assertion result.tax_liability = $20,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAbove0_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAbove0_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $20,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $20,000.00
  assertion result.tax_liability = $20,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVBelow403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVBelow403000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $20,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $20,000.00
  assertion result.tax_liability = $20,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAt403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAt403000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $20,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $20,000.00
  assertion result.tax_liability = $20,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAbove403000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAbove403000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $21,000.00
  assertion result.excess_reduction = $999.99
  assertion result.theoretical_tax_liability = $20,000.01
  assertion result.tax_liability = $20,000.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVBelow2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVBelow2007000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,006,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $21,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $21,000.00
  assertion result.tax_liability = $21,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAt2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAt2007000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $21,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $21,000.00
  assertion result.tax_liability = $21,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAbove2007000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAbove2007000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $22,000.00
  assertion result.excess_reduction = $999.99
  assertion result.theoretical_tax_liability = $21,000.01
  assertion result.tax_liability = $21,000.01
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVBelow4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVBelow4020000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,019,999.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $22,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $22,000.00
  assertion result.tax_liability = $22,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAt4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAt4020000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,000.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $22,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $22,000.00
  assertion result.tax_liability = $22,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_GroupIVAbove4020000_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_GroupIVAbove4020000_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,000.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $24,000.00
  assertion result.excess_reduction = $1,999.99
  assertion result.theoretical_tax_liability = $22,000.01
  assertion result.tax_liability = $22,000.01
```

## Agotamiento del salto, prorrateo y liquidación provisional

```catala
#[test]
declaration scope Test_W8CB05_JumpBefore_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_JumpBefore_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,499.99
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $0.01
  assertion result.theoretical_tax_liability = $10,499.99
  assertion result.tax_liability = $10,499.99
```

```catala
#[test]
declaration scope Test_W8CB05_JumpExact_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_JumpExact_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,500.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,500.00
  assertion result.tax_liability = $10,500.00
```

```catala
#[test]
declaration scope Test_W8CB05_JumpAfter_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_JumpAfter_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,500.01
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $10,500.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,500.00
  assertion result.tax_liability = $10,500.00
```

La diferencia entre cuotas es 794 y la distancia al techo es 100. Tras restar 694 se imputa la cuarta parte de 15.982.

```catala
#[test]
declaration scope Test_W8CB05_ProratedJump_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_ProratedJump_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $403,100.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $20,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $16,676.00
  assertion result.excess_reduction = $694.00
  assertion result.theoretical_tax_liability = $15,982.00
  assertion result.tax_liability = $3,995.50
```

```catala
#[test]
declaration scope Test_W8CB05_Unknown_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_Unknown_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $403,000.01
  definition result.unknown_heirs equals true
  definition result.reduced_taxable_base equals $40,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $24,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $24,000.00
  assertion result.tax_liability = $12,000.00
```

```catala
#[test]
declaration scope Test_W8CB05_ZeroDivisor_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_ZeroDivisor_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $0.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $0.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W8CB05_NoCurrentBase_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_NoCurrentBase_Oracle:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.gross_tax equals $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $10,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $10,000.00
  assertion result.tax_liability = $0.00
```

1 × 1,5882 × 1/2 = 0,7941. Prorratear 1,59 introduciría un céntimo adicional.

```catala
#[test]
declaration scope Test_W8CB05_ExactFraction_Oracle:
  output result scope Isd_cantabria_multiplier.IsdCantabriaMultiplier

scope Test_W8CB05_ExactFraction_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.unknown_heirs equals false
  definition result.reduced_taxable_base equals $5.00
  definition result.theoretical_taxable_base equals $10.00
  definition result.gross_tax equals $1.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1.59
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1.59
  assertion result.tax_liability = $0.79
```
