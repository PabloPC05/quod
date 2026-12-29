> Using Isd_andalucia_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-AN-07 · Oracle · Tarifa y coeficientes

Ley 5/2021, arts. 37–38 y ADR 083 §§1 y 3. La escala se comprueba por separado
en sucesiones y donaciones. A un céntimo de cada corte, la variación máxima
es 0,0026 € y la cuota al céntimo coincide con la publicada en el corte.

Los once tramos incluyen un último tramo abierto.

```catala
#[test]
declaration scope Test_W8AN07_InheritanceTable_Oracle:
  zero scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  cent scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceTable_Oracle:
  definition zero.reduced_taxable_base equals $0.00
  definition zero.accumulated_previous_taxable_bases equals $0.00
  assertion zero.theoretical_taxable_base = $0.00
  assertion zero.regional_scale_brackets = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 0.07 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,000.00 -- bracket_width: Present content $7,000.00 -- applicable_rate: 0.08 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,000.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 0.10 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 0.12 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 0.14 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 0.16 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $100,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 0.18 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $150,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 0.20 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $200,000.00 -- applicable_rate: 0.22 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 0.24 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Absent -- applicable_rate: 0.26 }
  ]
  assertion zero.gross_tax = $0.00

  definition cent.reduced_taxable_base equals $0.01
  definition cent.accumulated_previous_taxable_bases equals $0.00
  assertion cent.theoretical_taxable_base = $0.01
  assertion cent.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut8000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut8000_Oracle:
  definition below.reduced_taxable_base equals $7,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $7,999.99
  assertion below.gross_tax = $560.00

  definition equal.reduced_taxable_base equals $8,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $8,000.00
  assertion equal.gross_tax = $560.00

  definition above.reduced_taxable_base equals $8,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $8,000.01
  assertion above.gross_tax = $560.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut15000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut15000_Oracle:
  definition below.reduced_taxable_base equals $14,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $14,999.99
  assertion below.gross_tax = $1,120.00

  definition equal.reduced_taxable_base equals $15,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $15,000.00
  assertion equal.gross_tax = $1,120.00

  definition above.reduced_taxable_base equals $15,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $15,000.01
  assertion above.gross_tax = $1,120.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut30000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut30000_Oracle:
  definition below.reduced_taxable_base equals $29,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $29,999.99
  assertion below.gross_tax = $2,620.00

  definition equal.reduced_taxable_base equals $30,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $30,000.00
  assertion equal.gross_tax = $2,620.00

  definition above.reduced_taxable_base equals $30,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $30,000.01
  assertion above.gross_tax = $2,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut50000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut50000_Oracle:
  definition below.reduced_taxable_base equals $49,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $49,999.99
  assertion below.gross_tax = $5,020.00

  definition equal.reduced_taxable_base equals $50,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $50,000.00
  assertion equal.gross_tax = $5,020.00

  definition above.reduced_taxable_base equals $50,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $50,000.01
  assertion above.gross_tax = $5,020.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut70000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut70000_Oracle:
  definition below.reduced_taxable_base equals $69,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $69,999.99
  assertion below.gross_tax = $7,820.00

  definition equal.reduced_taxable_base equals $70,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $70,000.00
  assertion equal.gross_tax = $7,820.00

  definition above.reduced_taxable_base equals $70,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $70,000.01
  assertion above.gross_tax = $7,820.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut100000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut100000_Oracle:
  definition below.reduced_taxable_base equals $99,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $99,999.99
  assertion below.gross_tax = $12,620.00

  definition equal.reduced_taxable_base equals $100,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $100,000.00
  assertion equal.gross_tax = $12,620.00

  definition above.reduced_taxable_base equals $100,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $100,000.01
  assertion above.gross_tax = $12,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut150000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut150000_Oracle:
  definition below.reduced_taxable_base equals $149,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $149,999.99
  assertion below.gross_tax = $21,620.00

  definition equal.reduced_taxable_base equals $150,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $150,000.00
  assertion equal.gross_tax = $21,620.00

  definition above.reduced_taxable_base equals $150,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $150,000.01
  assertion above.gross_tax = $21,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut200000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut200000_Oracle:
  definition below.reduced_taxable_base equals $199,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $199,999.99
  assertion below.gross_tax = $31,620.00

  definition equal.reduced_taxable_base equals $200,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $200,000.00
  assertion equal.gross_tax = $31,620.00

  definition above.reduced_taxable_base equals $200,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $200,000.01
  assertion above.gross_tax = $31,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut400000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut400000_Oracle:
  definition below.reduced_taxable_base equals $399,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $399,999.99
  assertion below.gross_tax = $75,620.00

  definition equal.reduced_taxable_base equals $400,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $400,000.00
  assertion equal.gross_tax = $75,620.00

  definition above.reduced_taxable_base equals $400,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $400,000.01
  assertion above.gross_tax = $75,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceCut800000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  above scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceCut800000_Oracle:
  definition below.reduced_taxable_base equals $799,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $799,999.99
  assertion below.gross_tax = $171,620.00

  definition equal.reduced_taxable_base equals $800,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $800,000.00
  assertion equal.gross_tax = $171,620.00

  definition above.reduced_taxable_base equals $800,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $800,000.01
  assertion above.gross_tax = $171,620.00
```

Cien euros dentro de cada tramo añaden tantos euros como puntos porcentuales.

```catala
#[test]
declaration scope Test_W8AN07_InheritanceSlopes_Oracle:
  bracket_1 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_2 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_3 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_4 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_5 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_6 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_7 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_8 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_9 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_10 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  bracket_11 scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceSlopes_Oracle:
  definition bracket_1.reduced_taxable_base equals $100.00
  definition bracket_1.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_1.theoretical_taxable_base = $100.00
  assertion bracket_1.gross_tax = $7.00

  definition bracket_2.reduced_taxable_base equals $8,100.00
  definition bracket_2.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_2.theoretical_taxable_base = $8,100.00
  assertion bracket_2.gross_tax = $568.00

  definition bracket_3.reduced_taxable_base equals $15,100.00
  definition bracket_3.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_3.theoretical_taxable_base = $15,100.00
  assertion bracket_3.gross_tax = $1,130.00

  definition bracket_4.reduced_taxable_base equals $30,100.00
  definition bracket_4.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_4.theoretical_taxable_base = $30,100.00
  assertion bracket_4.gross_tax = $2,632.00

  definition bracket_5.reduced_taxable_base equals $50,100.00
  definition bracket_5.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_5.theoretical_taxable_base = $50,100.00
  assertion bracket_5.gross_tax = $5,034.00

  definition bracket_6.reduced_taxable_base equals $70,100.00
  definition bracket_6.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_6.theoretical_taxable_base = $70,100.00
  assertion bracket_6.gross_tax = $7,836.00

  definition bracket_7.reduced_taxable_base equals $100,100.00
  definition bracket_7.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_7.theoretical_taxable_base = $100,100.00
  assertion bracket_7.gross_tax = $12,638.00

  definition bracket_8.reduced_taxable_base equals $150,100.00
  definition bracket_8.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_8.theoretical_taxable_base = $150,100.00
  assertion bracket_8.gross_tax = $21,640.00

  definition bracket_9.reduced_taxable_base equals $200,100.00
  definition bracket_9.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_9.theoretical_taxable_base = $200,100.00
  assertion bracket_9.gross_tax = $31,642.00

  definition bracket_10.reduced_taxable_base equals $400,100.00
  definition bracket_10.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_10.theoretical_taxable_base = $400,100.00
  assertion bracket_10.gross_tax = $75,644.00

  definition bracket_11.reduced_taxable_base equals $800,100.00
  definition bracket_11.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_11.theoretical_taxable_base = $800,100.00
  assertion bracket_11.gross_tax = $171,646.00
```

Devengo el 31 de marzo de 2026. El expediente excluye el acto del 30 de marzo de 2022
e incluye el del 31 y el del 1 de abril. El módulo recibe solo la suma depurada.
La última base previa incorpora una rectificación de un céntimo.

```catala
#[test]
declaration scope Test_W8AN07_InheritanceAccumulation_Oracle:
  outside scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  anniversary scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  inside scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  prior_only scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale
  adjusted scope Isd_andalucia_tariff.IsdAndaluciaInheritanceScale

scope Test_W8AN07_InheritanceAccumulation_Oracle:
  definition outside.reduced_taxable_base equals $5,000.00
  definition outside.accumulated_previous_taxable_bases equals $0.00
  assertion outside.theoretical_taxable_base = $5,000.00
  assertion outside.gross_tax = $350.00

  definition anniversary.reduced_taxable_base equals $5,000.00
  definition anniversary.accumulated_previous_taxable_bases equals $5,000.00
  assertion anniversary.theoretical_taxable_base = $10,000.00
  assertion anniversary.gross_tax = $720.00

  definition inside.reduced_taxable_base equals $5,000.00
  definition inside.accumulated_previous_taxable_bases equals $5,000.00
  assertion inside.theoretical_taxable_base = $10,000.00
  assertion inside.gross_tax = $720.00

  definition prior_only.reduced_taxable_base equals $0.00
  definition prior_only.accumulated_previous_taxable_bases equals $8,000.00
  assertion prior_only.theoretical_taxable_base = $8,000.00
  assertion prior_only.gross_tax = $560.00

  definition adjusted.reduced_taxable_base equals $5,000.00
  definition adjusted.accumulated_previous_taxable_bases equals ($3,000.00 + (-$0.01))
  assertion adjusted.theoretical_taxable_base = $7,999.99
  assertion adjusted.gross_tax = $560.00
```

```catala
#[test]
declaration scope Test_W8AN07_InheritanceGroups_Oracle:
  first scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  second scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  third scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  fourth scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_InheritanceGroups_Oracle:
  definition first.reduced_taxable_base equals $10,000.00
  definition first.theoretical_taxable_base equals $10,000.00
  definition first.gross_tax equals $720.00
  definition first.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion first.multiplier_coefficient = 1.0
  assertion first.current_tax_exact = 720.0
  assertion first.tax_liability = $720.00

  definition second.reduced_taxable_base equals $10,000.00
  definition second.theoretical_taxable_base equals $10,000.00
  definition second.gross_tax equals $720.00
  definition second.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion second.multiplier_coefficient = 1.0
  assertion second.current_tax_exact = 720.0
  assertion second.tax_liability = $720.00

  definition third.reduced_taxable_base equals $10,000.00
  definition third.theoretical_taxable_base equals $10,000.00
  definition third.gross_tax equals $720.00
  definition third.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion third.multiplier_coefficient = 1.5
  assertion third.current_tax_exact = 1080.0
  assertion third.tax_liability = $1,080.00

  definition fourth.reduced_taxable_base equals $10,000.00
  definition fourth.theoretical_taxable_base equals $10,000.00
  definition fourth.gross_tax equals $720.00
  definition fourth.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion fourth.multiplier_coefficient = 1.9
  assertion fourth.current_tax_exact = 1368.0
  assertion fourth.tax_liability = $1,368.00
```

Con T nula se omite la división. En los dos últimos casos, 1.080 × 1,23 / 10.000
y 1.368 × 1 / 10.000 conservan todos los decimales hasta la cuota presentada.

```catala
#[test]
declaration scope Test_W8AN07_InheritanceProration_Oracle:
  zero scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  prior_only scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  half scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  quarter scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  fraction scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  odd_cent scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  exact scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff
  round_up scope Isd_andalucia_tariff.IsdAndaluciaInheritanceTariff

scope Test_W8AN07_InheritanceProration_Oracle:
  definition zero.reduced_taxable_base equals $0.00
  definition zero.theoretical_taxable_base equals $0.00
  definition zero.gross_tax equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion zero.multiplier_coefficient = 1.9
  assertion zero.current_tax_exact = 0.0
  assertion zero.tax_liability = $0.00

  definition prior_only.reduced_taxable_base equals $0.00
  definition prior_only.theoretical_taxable_base equals $8,000.00
  definition prior_only.gross_tax equals $560.00
  definition prior_only.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion prior_only.multiplier_coefficient = 1.5
  assertion prior_only.current_tax_exact = 0.0
  assertion prior_only.tax_liability = $0.00

  definition half.reduced_taxable_base equals $5,000.00
  definition half.theoretical_taxable_base equals $10,000.00
  definition half.gross_tax equals $720.00
  definition half.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion half.multiplier_coefficient = 1.0
  assertion half.current_tax_exact = 360.0
  assertion half.tax_liability = $360.00

  definition quarter.reduced_taxable_base equals $2,500.00
  definition quarter.theoretical_taxable_base equals $10,000.00
  definition quarter.gross_tax equals $720.00
  definition quarter.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion quarter.multiplier_coefficient = 1.9
  assertion quarter.current_tax_exact = 342.0
  assertion quarter.tax_liability = $342.00

  definition fraction.reduced_taxable_base equals $1,000.00
  definition fraction.theoretical_taxable_base equals $15,000.00
  definition fraction.gross_tax equals $1,120.00
  definition fraction.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion fraction.multiplier_coefficient = 1.5
  assertion fraction.current_tax_exact = 112.0
  assertion fraction.tax_liability = $112.00

  definition odd_cent.reduced_taxable_base equals $5,000.05
  definition odd_cent.theoretical_taxable_base equals $10,000.10
  definition odd_cent.gross_tax equals $720.01
  definition odd_cent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion odd_cent.multiplier_coefficient = 1.5
  assertion odd_cent.current_tax_exact = 540.0075
  assertion odd_cent.tax_liability = $540.01

  definition exact.reduced_taxable_base equals $1.23
  definition exact.theoretical_taxable_base equals $10,000.00
  definition exact.gross_tax equals $720.00
  definition exact.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion exact.multiplier_coefficient = 1.5
  assertion exact.current_tax_exact = 0.13284
  assertion exact.tax_liability = $0.13

  definition round_up.reduced_taxable_base equals $1.00
  definition round_up.theoretical_taxable_base equals $10,000.00
  definition round_up.gross_tax equals $720.00
  definition round_up.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion round_up.multiplier_coefficient = 1.9
  assertion round_up.current_tax_exact = 0.1368
  assertion round_up.tax_liability = $0.14
```

Los once tramos incluyen un último tramo abierto.

```catala
#[test]
declaration scope Test_W8AN07_DonationTable_Oracle:
  zero scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  cent scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationTable_Oracle:
  definition zero.reduced_taxable_base equals $0.00
  definition zero.accumulated_previous_taxable_bases equals $0.00
  assertion zero.theoretical_taxable_base = $0.00
  assertion zero.regional_scale_brackets = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 0.07 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $8,000.00 -- bracket_width: Present content $7,000.00 -- applicable_rate: 0.08 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,000.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 0.10 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 0.12 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 0.14 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 0.16 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $100,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 0.18 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $150,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 0.20 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $200,000.00 -- applicable_rate: 0.22 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Present content $400,000.00 -- applicable_rate: 0.24 };
    Fiscal_math.ScaleBracket { -- bracket_floor: $800,000.00 -- bracket_width: Absent -- applicable_rate: 0.26 }
  ]
  assertion zero.gross_tax = $0.00

  definition cent.reduced_taxable_base equals $0.01
  definition cent.accumulated_previous_taxable_bases equals $0.00
  assertion cent.theoretical_taxable_base = $0.01
  assertion cent.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut8000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut8000_Oracle:
  definition below.reduced_taxable_base equals $7,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $7,999.99
  assertion below.gross_tax = $560.00

  definition equal.reduced_taxable_base equals $8,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $8,000.00
  assertion equal.gross_tax = $560.00

  definition above.reduced_taxable_base equals $8,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $8,000.01
  assertion above.gross_tax = $560.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut15000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut15000_Oracle:
  definition below.reduced_taxable_base equals $14,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $14,999.99
  assertion below.gross_tax = $1,120.00

  definition equal.reduced_taxable_base equals $15,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $15,000.00
  assertion equal.gross_tax = $1,120.00

  definition above.reduced_taxable_base equals $15,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $15,000.01
  assertion above.gross_tax = $1,120.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut30000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut30000_Oracle:
  definition below.reduced_taxable_base equals $29,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $29,999.99
  assertion below.gross_tax = $2,620.00

  definition equal.reduced_taxable_base equals $30,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $30,000.00
  assertion equal.gross_tax = $2,620.00

  definition above.reduced_taxable_base equals $30,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $30,000.01
  assertion above.gross_tax = $2,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut50000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut50000_Oracle:
  definition below.reduced_taxable_base equals $49,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $49,999.99
  assertion below.gross_tax = $5,020.00

  definition equal.reduced_taxable_base equals $50,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $50,000.00
  assertion equal.gross_tax = $5,020.00

  definition above.reduced_taxable_base equals $50,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $50,000.01
  assertion above.gross_tax = $5,020.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut70000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut70000_Oracle:
  definition below.reduced_taxable_base equals $69,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $69,999.99
  assertion below.gross_tax = $7,820.00

  definition equal.reduced_taxable_base equals $70,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $70,000.00
  assertion equal.gross_tax = $7,820.00

  definition above.reduced_taxable_base equals $70,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $70,000.01
  assertion above.gross_tax = $7,820.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut100000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut100000_Oracle:
  definition below.reduced_taxable_base equals $99,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $99,999.99
  assertion below.gross_tax = $12,620.00

  definition equal.reduced_taxable_base equals $100,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $100,000.00
  assertion equal.gross_tax = $12,620.00

  definition above.reduced_taxable_base equals $100,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $100,000.01
  assertion above.gross_tax = $12,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut150000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut150000_Oracle:
  definition below.reduced_taxable_base equals $149,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $149,999.99
  assertion below.gross_tax = $21,620.00

  definition equal.reduced_taxable_base equals $150,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $150,000.00
  assertion equal.gross_tax = $21,620.00

  definition above.reduced_taxable_base equals $150,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $150,000.01
  assertion above.gross_tax = $21,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut200000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut200000_Oracle:
  definition below.reduced_taxable_base equals $199,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $199,999.99
  assertion below.gross_tax = $31,620.00

  definition equal.reduced_taxable_base equals $200,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $200,000.00
  assertion equal.gross_tax = $31,620.00

  definition above.reduced_taxable_base equals $200,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $200,000.01
  assertion above.gross_tax = $31,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut400000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut400000_Oracle:
  definition below.reduced_taxable_base equals $399,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $399,999.99
  assertion below.gross_tax = $75,620.00

  definition equal.reduced_taxable_base equals $400,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $400,000.00
  assertion equal.gross_tax = $75,620.00

  definition above.reduced_taxable_base equals $400,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $400,000.01
  assertion above.gross_tax = $75,620.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationCut800000_Oracle:
  below scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  equal scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  above scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationCut800000_Oracle:
  definition below.reduced_taxable_base equals $799,999.99
  definition below.accumulated_previous_taxable_bases equals $0.00
  assertion below.theoretical_taxable_base = $799,999.99
  assertion below.gross_tax = $171,620.00

  definition equal.reduced_taxable_base equals $800,000.00
  definition equal.accumulated_previous_taxable_bases equals $0.00
  assertion equal.theoretical_taxable_base = $800,000.00
  assertion equal.gross_tax = $171,620.00

  definition above.reduced_taxable_base equals $800,000.01
  definition above.accumulated_previous_taxable_bases equals $0.00
  assertion above.theoretical_taxable_base = $800,000.01
  assertion above.gross_tax = $171,620.00
```

Cien euros dentro de cada tramo añaden tantos euros como puntos porcentuales.

```catala
#[test]
declaration scope Test_W8AN07_DonationSlopes_Oracle:
  bracket_1 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_2 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_3 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_4 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_5 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_6 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_7 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_8 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_9 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_10 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  bracket_11 scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationSlopes_Oracle:
  definition bracket_1.reduced_taxable_base equals $100.00
  definition bracket_1.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_1.theoretical_taxable_base = $100.00
  assertion bracket_1.gross_tax = $7.00

  definition bracket_2.reduced_taxable_base equals $8,100.00
  definition bracket_2.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_2.theoretical_taxable_base = $8,100.00
  assertion bracket_2.gross_tax = $568.00

  definition bracket_3.reduced_taxable_base equals $15,100.00
  definition bracket_3.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_3.theoretical_taxable_base = $15,100.00
  assertion bracket_3.gross_tax = $1,130.00

  definition bracket_4.reduced_taxable_base equals $30,100.00
  definition bracket_4.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_4.theoretical_taxable_base = $30,100.00
  assertion bracket_4.gross_tax = $2,632.00

  definition bracket_5.reduced_taxable_base equals $50,100.00
  definition bracket_5.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_5.theoretical_taxable_base = $50,100.00
  assertion bracket_5.gross_tax = $5,034.00

  definition bracket_6.reduced_taxable_base equals $70,100.00
  definition bracket_6.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_6.theoretical_taxable_base = $70,100.00
  assertion bracket_6.gross_tax = $7,836.00

  definition bracket_7.reduced_taxable_base equals $100,100.00
  definition bracket_7.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_7.theoretical_taxable_base = $100,100.00
  assertion bracket_7.gross_tax = $12,638.00

  definition bracket_8.reduced_taxable_base equals $150,100.00
  definition bracket_8.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_8.theoretical_taxable_base = $150,100.00
  assertion bracket_8.gross_tax = $21,640.00

  definition bracket_9.reduced_taxable_base equals $200,100.00
  definition bracket_9.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_9.theoretical_taxable_base = $200,100.00
  assertion bracket_9.gross_tax = $31,642.00

  definition bracket_10.reduced_taxable_base equals $400,100.00
  definition bracket_10.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_10.theoretical_taxable_base = $400,100.00
  assertion bracket_10.gross_tax = $75,644.00

  definition bracket_11.reduced_taxable_base equals $800,100.00
  definition bracket_11.accumulated_previous_taxable_bases equals $0.00
  assertion bracket_11.theoretical_taxable_base = $800,100.00
  assertion bracket_11.gross_tax = $171,646.00
```

Devengo el 31 de marzo de 2026. El expediente excluye el acto del 30 de marzo de 2023
e incluye el del 31 y el del 1 de abril. El módulo recibe solo la suma depurada.
La última base previa incorpora una rectificación de un céntimo.

```catala
#[test]
declaration scope Test_W8AN07_DonationAccumulation_Oracle:
  outside scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  anniversary scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  inside scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  prior_only scope Isd_andalucia_tariff.IsdAndaluciaDonationScale
  adjusted scope Isd_andalucia_tariff.IsdAndaluciaDonationScale

scope Test_W8AN07_DonationAccumulation_Oracle:
  definition outside.reduced_taxable_base equals $5,000.00
  definition outside.accumulated_previous_taxable_bases equals $0.00
  assertion outside.theoretical_taxable_base = $5,000.00
  assertion outside.gross_tax = $350.00

  definition anniversary.reduced_taxable_base equals $5,000.00
  definition anniversary.accumulated_previous_taxable_bases equals $5,000.00
  assertion anniversary.theoretical_taxable_base = $10,000.00
  assertion anniversary.gross_tax = $720.00

  definition inside.reduced_taxable_base equals $5,000.00
  definition inside.accumulated_previous_taxable_bases equals $5,000.00
  assertion inside.theoretical_taxable_base = $10,000.00
  assertion inside.gross_tax = $720.00

  definition prior_only.reduced_taxable_base equals $0.00
  definition prior_only.accumulated_previous_taxable_bases equals $8,000.00
  assertion prior_only.theoretical_taxable_base = $8,000.00
  assertion prior_only.gross_tax = $560.00

  definition adjusted.reduced_taxable_base equals $5,000.00
  definition adjusted.accumulated_previous_taxable_bases equals ($3,000.00 + (-$0.01))
  assertion adjusted.theoretical_taxable_base = $7,999.99
  assertion adjusted.gross_tax = $560.00
```

```catala
#[test]
declaration scope Test_W8AN07_DonationGroups_Oracle:
  first scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  second scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  third scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  fourth scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_DonationGroups_Oracle:
  definition first.reduced_taxable_base equals $10,000.00
  definition first.theoretical_taxable_base equals $10,000.00
  definition first.gross_tax equals $720.00
  definition first.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion first.multiplier_coefficient = 1.0
  assertion first.current_tax_exact = 720.0
  assertion first.tax_liability = $720.00

  definition second.reduced_taxable_base equals $10,000.00
  definition second.theoretical_taxable_base equals $10,000.00
  definition second.gross_tax equals $720.00
  definition second.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion second.multiplier_coefficient = 1.0
  assertion second.current_tax_exact = 720.0
  assertion second.tax_liability = $720.00

  definition third.reduced_taxable_base equals $10,000.00
  definition third.theoretical_taxable_base equals $10,000.00
  definition third.gross_tax equals $720.00
  definition third.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion third.multiplier_coefficient = 1.5
  assertion third.current_tax_exact = 1080.0
  assertion third.tax_liability = $1,080.00

  definition fourth.reduced_taxable_base equals $10,000.00
  definition fourth.theoretical_taxable_base equals $10,000.00
  definition fourth.gross_tax equals $720.00
  definition fourth.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion fourth.multiplier_coefficient = 1.9
  assertion fourth.current_tax_exact = 1368.0
  assertion fourth.tax_liability = $1,368.00
```

Con T nula se omite la división. En los dos últimos casos, 1.080 × 1,23 / 10.000
y 1.368 × 1 / 10.000 conservan todos los decimales hasta la cuota presentada.

```catala
#[test]
declaration scope Test_W8AN07_DonationProration_Oracle:
  zero scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  prior_only scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  half scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  quarter scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  fraction scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  odd_cent scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  exact scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff
  round_up scope Isd_andalucia_tariff.IsdAndaluciaDonationTariff

scope Test_W8AN07_DonationProration_Oracle:
  definition zero.reduced_taxable_base equals $0.00
  definition zero.theoretical_taxable_base equals $0.00
  definition zero.gross_tax equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion zero.multiplier_coefficient = 1.9
  assertion zero.current_tax_exact = 0.0
  assertion zero.tax_liability = $0.00

  definition prior_only.reduced_taxable_base equals $0.00
  definition prior_only.theoretical_taxable_base equals $8,000.00
  definition prior_only.gross_tax equals $560.00
  definition prior_only.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion prior_only.multiplier_coefficient = 1.5
  assertion prior_only.current_tax_exact = 0.0
  assertion prior_only.tax_liability = $0.00

  definition half.reduced_taxable_base equals $5,000.00
  definition half.theoretical_taxable_base equals $10,000.00
  definition half.gross_tax equals $720.00
  definition half.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion half.multiplier_coefficient = 1.0
  assertion half.current_tax_exact = 360.0
  assertion half.tax_liability = $360.00

  definition quarter.reduced_taxable_base equals $2,500.00
  definition quarter.theoretical_taxable_base equals $10,000.00
  definition quarter.gross_tax equals $720.00
  definition quarter.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion quarter.multiplier_coefficient = 1.9
  assertion quarter.current_tax_exact = 342.0
  assertion quarter.tax_liability = $342.00

  definition fraction.reduced_taxable_base equals $1,000.00
  definition fraction.theoretical_taxable_base equals $15,000.00
  definition fraction.gross_tax equals $1,120.00
  definition fraction.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion fraction.multiplier_coefficient = 1.5
  assertion fraction.current_tax_exact = 112.0
  assertion fraction.tax_liability = $112.00

  definition odd_cent.reduced_taxable_base equals $5,000.05
  definition odd_cent.theoretical_taxable_base equals $10,000.10
  definition odd_cent.gross_tax equals $720.01
  definition odd_cent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion odd_cent.multiplier_coefficient = 1.5
  assertion odd_cent.current_tax_exact = 540.0075
  assertion odd_cent.tax_liability = $540.01

  definition exact.reduced_taxable_base equals $1.23
  definition exact.theoretical_taxable_base equals $10,000.00
  definition exact.gross_tax equals $720.00
  definition exact.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion exact.multiplier_coefficient = 1.5
  assertion exact.current_tax_exact = 0.13284
  assertion exact.tax_liability = $0.13

  definition round_up.reduced_taxable_base equals $1.00
  definition round_up.theoretical_taxable_base equals $10,000.00
  definition round_up.gross_tax equals $720.00
  definition round_up.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion round_up.multiplier_coefficient = 1.9
  assertion round_up.current_tax_exact = 0.1368
  assertion round_up.tax_liability = $0.14
```
