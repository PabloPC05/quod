> Using Isd_murcia_tariff
> Using Fiscal_math

# W8-MU-05 · Oracle ciego · ISD 2026 · Región de Murcia · tarifa y selección de base

Fuentes fijadas en `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:1021-1043`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

Se contrastan las dieciséis cuotas fijas publicadas y los tipos finales del 31,75 y 36,50 % en ambas modalidades.

Un céntimo por encima añade menos de medio céntimo. Un céntimo por debajo se usa la cuota anterior más el exceso por su tipo. En estas filas el resultado redondeado coincide con la cuota fija del nuevo tramo. Por ejemplo, en 797.555,07 € se obtienen 207.266,945775 €.

## Escala general

```catala
#[test]
declaration scope Test_W8MU05_GeneralZero_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralZero_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,987.45 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,980.91 -- bracket_width: Present content $7,987.45 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,968.36 -- bracket_width: Present content $7,987.45 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,955.81 -- bracket_width: Present content $7,987.45 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,943.26 -- bracket_width: Present content $7,987.46 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $47,930.72 -- bracket_width: Present content $7,987.45 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $55,918.17 -- bracket_width: Present content $7,987.45 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $63,905.62 -- bracket_width: Present content $7,987.45 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $71,893.07 -- bracket_width: Present content $7,987.45 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $79,880.52 -- bracket_width: Present content $39,877.15 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $119,757.67 -- bracket_width: Present content $39,877.16 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $159,634.83 -- bracket_width: Present content $79,754.30 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $239,389.13 -- bracket_width: Present content $159,388.41 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 31.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 36.50% }
  ]
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralNegative_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralNegative_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals -$0.01
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals -$0.01
  definition result.donation_theoretical_base equals $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralCent_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralCent_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $0.01
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.01
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow7993_46_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow7993_46_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $7,993.45
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.45
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.45
  assertion result.theoretical_taxable_base = $7,993.45
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt7993_46_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt7993_46_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $7,993.46
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.46
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.46
  assertion result.theoretical_taxable_base = $7,993.46
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove7993_46_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove7993_46_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $7,993.47
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.47
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.47
  assertion result.theoretical_taxable_base = $7,993.47
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow15980_91_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow15980_91_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,980.90
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,980.90
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,980.90
  assertion result.theoretical_taxable_base = $15,980.90
  assertion result.gross_tax = $1,290.43
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt15980_91_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt15980_91_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,980.91
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,980.91
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,980.91
  assertion result.theoretical_taxable_base = $15,980.91
  assertion result.gross_tax = $1,290.43
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove15980_91_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove15980_91_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,980.92
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,980.92
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,980.92
  assertion result.theoretical_taxable_base = $15,980.92
  assertion result.gross_tax = $1,290.43
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow23968_36_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow23968_36_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,968.35
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,968.35
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,968.35
  assertion result.theoretical_taxable_base = $23,968.35
  assertion result.gross_tax = $2,037.26
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt23968_36_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt23968_36_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,968.36
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,968.36
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,968.36
  assertion result.theoretical_taxable_base = $23,968.36
  assertion result.gross_tax = $2,037.26
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove23968_36_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove23968_36_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,968.37
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,968.37
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,968.37
  assertion result.theoretical_taxable_base = $23,968.37
  assertion result.gross_tax = $2,037.26
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow31955_81_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow31955_81_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,955.80
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,955.80
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,955.80
  assertion result.theoretical_taxable_base = $31,955.80
  assertion result.gross_tax = $2,851.98
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt31955_81_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt31955_81_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,955.81
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,955.81
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,955.81
  assertion result.theoretical_taxable_base = $31,955.81
  assertion result.gross_tax = $2,851.98
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove31955_81_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove31955_81_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,955.82
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,955.82
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,955.82
  assertion result.theoretical_taxable_base = $31,955.82
  assertion result.gross_tax = $2,851.98
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow39943_26_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow39943_26_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,943.25
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,943.25
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,943.25
  assertion result.theoretical_taxable_base = $39,943.25
  assertion result.gross_tax = $3,734.59
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt39943_26_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt39943_26_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,943.26
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,943.26
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,943.26
  assertion result.theoretical_taxable_base = $39,943.26
  assertion result.gross_tax = $3,734.59
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove39943_26_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove39943_26_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,943.27
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,943.27
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,943.27
  assertion result.theoretical_taxable_base = $39,943.27
  assertion result.gross_tax = $3,734.59
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow47930_72_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow47930_72_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $47,930.71
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $47,930.71
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $47,930.71
  assertion result.theoretical_taxable_base = $47,930.71
  assertion result.gross_tax = $4,685.10
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt47930_72_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt47930_72_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $47,930.72
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $47,930.72
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $47,930.72
  assertion result.theoretical_taxable_base = $47,930.72
  assertion result.gross_tax = $4,685.10
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove47930_72_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove47930_72_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $47,930.73
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $47,930.73
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $47,930.73
  assertion result.theoretical_taxable_base = $47,930.73
  assertion result.gross_tax = $4,685.10
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow55918_17_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow55918_17_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $55,918.16
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $55,918.16
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $55,918.16
  assertion result.theoretical_taxable_base = $55,918.16
  assertion result.gross_tax = $5,703.50
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt55918_17_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt55918_17_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $55,918.17
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $55,918.17
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $55,918.17
  assertion result.theoretical_taxable_base = $55,918.17
  assertion result.gross_tax = $5,703.50
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove55918_17_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove55918_17_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $55,918.18
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $55,918.18
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $55,918.18
  assertion result.theoretical_taxable_base = $55,918.18
  assertion result.gross_tax = $5,703.50
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow63905_62_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow63905_62_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $63,905.61
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $63,905.61
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $63,905.61
  assertion result.theoretical_taxable_base = $63,905.61
  assertion result.gross_tax = $6,789.79
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt63905_62_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt63905_62_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $63,905.62
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $63,905.62
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $63,905.62
  assertion result.theoretical_taxable_base = $63,905.62
  assertion result.gross_tax = $6,789.79
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove63905_62_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove63905_62_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $63,905.63
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $63,905.63
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $63,905.63
  assertion result.theoretical_taxable_base = $63,905.63
  assertion result.gross_tax = $6,789.79
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow71893_07_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow71893_07_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $71,893.06
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $71,893.06
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $71,893.06
  assertion result.theoretical_taxable_base = $71,893.06
  assertion result.gross_tax = $7,943.98
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt71893_07_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt71893_07_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $71,893.07
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $71,893.07
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $71,893.07
  assertion result.theoretical_taxable_base = $71,893.07
  assertion result.gross_tax = $7,943.98
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove71893_07_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove71893_07_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $71,893.08
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $71,893.08
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $71,893.08
  assertion result.theoretical_taxable_base = $71,893.08
  assertion result.gross_tax = $7,943.98
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow79880_52_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow79880_52_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $79,880.51
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $79,880.51
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $79,880.51
  assertion result.theoretical_taxable_base = $79,880.51
  assertion result.gross_tax = $9,166.06
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt79880_52_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt79880_52_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $79,880.52
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $79,880.52
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $79,880.52
  assertion result.theoretical_taxable_base = $79,880.52
  assertion result.gross_tax = $9,166.06
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove79880_52_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove79880_52_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $79,880.53
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $79,880.53
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $79,880.53
  assertion result.theoretical_taxable_base = $79,880.53
  assertion result.gross_tax = $9,166.06
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow119757_67_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow119757_67_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $119,757.66
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $119,757.66
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $119,757.66
  assertion result.theoretical_taxable_base = $119,757.66
  assertion result.gross_tax = $15,606.22
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt119757_67_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt119757_67_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $119,757.67
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $119,757.67
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $119,757.67
  assertion result.theoretical_taxable_base = $119,757.67
  assertion result.gross_tax = $15,606.22
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove119757_67_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove119757_67_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $119,757.68
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $119,757.68
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $119,757.68
  assertion result.theoretical_taxable_base = $119,757.68
  assertion result.gross_tax = $15,606.22
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow159634_83_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow159634_83_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $159,634.82
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $159,634.82
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $159,634.82
  assertion result.theoretical_taxable_base = $159,634.82
  assertion result.gross_tax = $23,063.25
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt159634_83_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt159634_83_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $159,634.83
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $159,634.83
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $159,634.83
  assertion result.theoretical_taxable_base = $159,634.83
  assertion result.gross_tax = $23,063.25
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove159634_83_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove159634_83_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $159,634.84
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $159,634.84
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $159,634.84
  assertion result.theoretical_taxable_base = $159,634.84
  assertion result.gross_tax = $23,063.25
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow239389_13_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow239389_13_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $239,389.12
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $239,389.12
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $239,389.12
  assertion result.theoretical_taxable_base = $239,389.12
  assertion result.gross_tax = $40,011.04
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt239389_13_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt239389_13_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $239,389.13
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $239,389.13
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $239,389.13
  assertion result.theoretical_taxable_base = $239,389.13
  assertion result.gross_tax = $40,011.04
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove239389_13_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove239389_13_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $239,389.14
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $239,389.14
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $239,389.14
  assertion result.theoretical_taxable_base = $239,389.14
  assertion result.gross_tax = $40,011.04
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow398777_54_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow398777_54_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $398,777.53
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $398,777.53
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $398,777.53
  assertion result.theoretical_taxable_base = $398,777.53
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt398777_54_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt398777_54_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $398,777.54
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $398,777.54
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $398,777.54
  assertion result.theoretical_taxable_base = $398,777.54
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove398777_54_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove398777_54_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $398,777.55
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $398,777.55
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $398,777.55
  assertion result.theoretical_taxable_base = $398,777.55
  assertion result.gross_tax = $80,655.08
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralBelow797555_08_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralBelow797555_08_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $797,555.07
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $797,555.07
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $797,555.07
  assertion result.theoretical_taxable_base = $797,555.07
  assertion result.gross_tax = $207,266.95
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAt797555_08_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAt797555_08_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $797,555.08
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $797,555.08
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $797,555.08
  assertion result.theoretical_taxable_base = $797,555.08
  assertion result.gross_tax = $207,266.95
```

```catala
#[test]
declaration scope Test_W8MU05_GeneralAbove797555_08_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GeneralAbove797555_08_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $797,555.09
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $797,555.09
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $797,555.09
  assertion result.theoretical_taxable_base = $797,555.09
  assertion result.gross_tax = $207,266.95
```

## Selección de modalidad y acumulación

Las bases anteriores llegan filtradas por el plazo de tres años entre donaciones y de cuatro años hasta la sucesión. La íntegra grava el total teórico.

611,50 + 2.006,54 × 0,085 = 782,0559.

```catala
#[test]
declaration scope Test_W8MU05_InheritancePrior_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_InheritancePrior_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $3,000.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $10,000.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $3,000.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.gross_tax = $782.06
```

```catala
#[test]
declaration scope Test_W8MU05_GiftGroupThree_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GiftGroupThree_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $3,500.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $10,000.00
  assertion result.reduced_taxable_base = $3,500.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.gross_tax = $782.06
```

```catala
#[test]
declaration scope Test_W8MU05_GiftGroupFour_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_GiftGroupFour_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $10,000.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $10,000.00
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.gross_tax = $782.06
```

```catala
#[test]
declaration scope Test_W8MU05_InheritancePenultimate_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_InheritancePenultimate_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $398,877.54
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $398,877.54
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $398,877.54
  assertion result.theoretical_taxable_base = $398,877.54
  assertion result.gross_tax = $80,686.83
```

```catala
#[test]
declaration scope Test_W8MU05_InheritanceLast_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_InheritanceLast_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $797,655.08
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $797,655.08
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $797,655.08
  assertion result.theoretical_taxable_base = $797,655.08
  assertion result.gross_tax = $207,303.45
```

```catala
#[test]
declaration scope Test_W8MU05_DonationLast_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_DonationLast_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $797,655.08
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $797,655.08
  assertion result.reduced_taxable_base = $797,655.08
  assertion result.theoretical_taxable_base = $797,655.08
  assertion result.gross_tax = $207,303.45
```

```catala
#[test]
declaration scope Test_W8MU05_DonationPenultimate_Oracle:
  output result scope Isd_murcia_tariff.IsdMurciaTariff

scope Test_W8MU05_DonationPenultimate_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $398,877.54
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $398,877.54
  assertion result.reduced_taxable_base = $398,877.54
  assertion result.theoretical_taxable_base = $398,877.54
  assertion result.gross_tax = $80,686.83
```
