> Using Isd_comunitat_valenciana_tariff
> Using Fiscal_math

# W8-CV-07 · Oracle · 11

```catala
#[test]
declaration scope Test_Isd_CV07_Scale_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Scale_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $7,993.46 -- applicable_rate: 7.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $7,993.46 -- bracket_width: Present content $7,668.92 -- applicable_rate: 8.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $15,662.38 -- bracket_width: Present content $7,831.18 -- applicable_rate: 9.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $23,493.56 -- bracket_width: Present content $7,831.19 -- applicable_rate: 10.20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $31,324.75 -- bracket_width: Present content $7,831.19 -- applicable_rate: 11.05% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $39,155.94 -- bracket_width: Present content $7,831.19 -- applicable_rate: 11.90% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $46,987.13 -- bracket_width: Present content $7,831.18 -- applicable_rate: 12.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $54,818.31 -- bracket_width: Present content $7,831.19 -- applicable_rate: 13.60% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $62,649.50 -- bracket_width: Present content $7,831.19 -- applicable_rate: 14.45% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,480.69 -- bracket_width: Present content $7,831.19 -- applicable_rate: 15.30% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $78,311.88 -- bracket_width: Present content $39,095.83 -- applicable_rate: 16.15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $117,407.71 -- bracket_width: Present content $39,095.84 -- applicable_rate: 18.70% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $156,503.55 -- bracket_width: Present content $78,191.68 -- applicable_rate: 21.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $234,695.23 -- bracket_width: Present content $156,263.14 -- applicable_rate: 25.50% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $390,958.37 -- bracket_width: Present content $390,958.38 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $781,916.75 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ]
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV07_Negative_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Negative_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals -$0.01
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals -$0.01
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row0Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row0Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.01
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.01
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row1Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row1Below_Oracle:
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
declaration scope Test_Isd_CV07_Row1At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row1At_Oracle:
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
declaration scope Test_Isd_CV07_Row1Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row1Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $7,993.47
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $7,993.47
  assertion result.reduced_taxable_base = $7,993.47
  assertion result.theoretical_taxable_base = $7,993.47
  assertion result.gross_tax = $611.50
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row2Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row2Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,662.37
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,662.37
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,662.37
  assertion result.theoretical_taxable_base = $15,662.37
  assertion result.gross_tax = $1,263.36
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row2At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row2At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,662.38
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,662.38
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,662.38
  assertion result.theoretical_taxable_base = $15,662.38
  assertion result.gross_tax = $1,263.36
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row2Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row2Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $15,662.39
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $15,662.39
  assertion result.reduced_taxable_base = $15,662.39
  assertion result.theoretical_taxable_base = $15,662.39
  assertion result.gross_tax = $1,263.36
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row3Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row3Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,493.55
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,493.55
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,493.55
  assertion result.theoretical_taxable_base = $23,493.55
  assertion result.gross_tax = $1,995.57
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row3At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row3At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,493.56
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,493.56
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,493.56
  assertion result.theoretical_taxable_base = $23,493.56
  assertion result.gross_tax = $1,995.58
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row3Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row3Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $23,493.57
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $23,493.57
  assertion result.reduced_taxable_base = $23,493.57
  assertion result.theoretical_taxable_base = $23,493.57
  assertion result.gross_tax = $1,995.58
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row4Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row4Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,324.74
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,324.74
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,324.74
  assertion result.theoretical_taxable_base = $31,324.74
  assertion result.gross_tax = $2,794.36
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row4At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row4At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,324.75
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,324.75
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,324.75
  assertion result.theoretical_taxable_base = $31,324.75
  assertion result.gross_tax = $2,794.36
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row4Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row4Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $31,324.76
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $31,324.76
  assertion result.reduced_taxable_base = $31,324.76
  assertion result.theoretical_taxable_base = $31,324.76
  assertion result.gross_tax = $2,794.36
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row5Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row5Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,155.93
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,155.93
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,155.93
  assertion result.theoretical_taxable_base = $39,155.93
  assertion result.gross_tax = $3,659.71
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row5At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row5At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,155.94
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,155.94
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,155.94
  assertion result.theoretical_taxable_base = $39,155.94
  assertion result.gross_tax = $3,659.70
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row5Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row5Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $39,155.95
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $39,155.95
  assertion result.reduced_taxable_base = $39,155.95
  assertion result.theoretical_taxable_base = $39,155.95
  assertion result.gross_tax = $3,659.70
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row6Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row6Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $46,987.12
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $46,987.12
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $46,987.12
  assertion result.theoretical_taxable_base = $46,987.12
  assertion result.gross_tax = $4,591.61
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row6At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row6At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $46,987.13
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $46,987.13
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $46,987.13
  assertion result.theoretical_taxable_base = $46,987.13
  assertion result.gross_tax = $4,591.61
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row6Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row6Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $46,987.14
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $46,987.14
  assertion result.reduced_taxable_base = $46,987.14
  assertion result.theoretical_taxable_base = $46,987.14
  assertion result.gross_tax = $4,591.61
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row7Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row7Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $54,818.30
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $54,818.30
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $54,818.30
  assertion result.theoretical_taxable_base = $54,818.30
  assertion result.gross_tax = $5,590.08
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row7At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row7At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $54,818.31
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $54,818.31
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $54,818.31
  assertion result.theoretical_taxable_base = $54,818.31
  assertion result.gross_tax = $5,590.09
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row7Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row7Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $54,818.32
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $54,818.32
  assertion result.reduced_taxable_base = $54,818.32
  assertion result.theoretical_taxable_base = $54,818.32
  assertion result.gross_tax = $5,590.09
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row8Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row8Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $62,649.49
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $62,649.49
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $62,649.49
  assertion result.theoretical_taxable_base = $62,649.49
  assertion result.gross_tax = $6,655.13
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row8At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row8At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $62,649.50
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $62,649.50
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $62,649.50
  assertion result.theoretical_taxable_base = $62,649.50
  assertion result.gross_tax = $6,655.13
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row8Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row8Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $62,649.51
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $62,649.51
  assertion result.reduced_taxable_base = $62,649.51
  assertion result.theoretical_taxable_base = $62,649.51
  assertion result.gross_tax = $6,655.13
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row9Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row9Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $70,480.68
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $70,480.68
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $70,480.68
  assertion result.theoretical_taxable_base = $70,480.68
  assertion result.gross_tax = $7,786.74
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row9At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row9At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $70,480.69
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $70,480.69
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $70,480.69
  assertion result.theoretical_taxable_base = $70,480.69
  assertion result.gross_tax = $7,786.74
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row9Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row9Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $70,480.70
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $70,480.70
  assertion result.reduced_taxable_base = $70,480.70
  assertion result.theoretical_taxable_base = $70,480.70
  assertion result.gross_tax = $7,786.74
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row10Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row10Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $78,311.87
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $78,311.87
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $78,311.87
  assertion result.theoretical_taxable_base = $78,311.87
  assertion result.gross_tax = $8,984.91
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row10At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row10At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $78,311.88
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $78,311.88
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $78,311.88
  assertion result.theoretical_taxable_base = $78,311.88
  assertion result.gross_tax = $8,984.91
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row10Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row10Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $78,311.89
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $78,311.89
  assertion result.reduced_taxable_base = $78,311.89
  assertion result.theoretical_taxable_base = $78,311.89
  assertion result.gross_tax = $8,984.91
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row11Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row11Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $117,407.70
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $117,407.70
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $117,407.70
  assertion result.theoretical_taxable_base = $117,407.70
  assertion result.gross_tax = $15,298.88
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row11At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row11At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $117,407.71
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $117,407.71
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $117,407.71
  assertion result.theoretical_taxable_base = $117,407.71
  assertion result.gross_tax = $15,298.89
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row11Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row11Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $117,407.72
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $117,407.72
  assertion result.reduced_taxable_base = $117,407.72
  assertion result.theoretical_taxable_base = $117,407.72
  assertion result.gross_tax = $15,298.89
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row12Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row12Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $156,503.54
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $156,503.54
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $156,503.54
  assertion result.theoretical_taxable_base = $156,503.54
  assertion result.gross_tax = $22,609.81
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row12At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row12At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $156,503.55
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $156,503.55
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $156,503.55
  assertion result.theoretical_taxable_base = $156,503.55
  assertion result.gross_tax = $22,609.81
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row12Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row12Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $156,503.56
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $156,503.56
  assertion result.reduced_taxable_base = $156,503.56
  assertion result.theoretical_taxable_base = $156,503.56
  assertion result.gross_tax = $22,609.81
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row13Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row13Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $234,695.22
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $234,695.22
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $234,695.22
  assertion result.theoretical_taxable_base = $234,695.22
  assertion result.gross_tax = $39,225.54
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row13At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row13At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $234,695.23
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $234,695.23
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $234,695.23
  assertion result.theoretical_taxable_base = $234,695.23
  assertion result.gross_tax = $39,225.54
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row13Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row13Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $234,695.24
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $234,695.24
  assertion result.reduced_taxable_base = $234,695.24
  assertion result.theoretical_taxable_base = $234,695.24
  assertion result.gross_tax = $39,225.54
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row14Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row14Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $390,958.36
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $390,958.36
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $390,958.36
  assertion result.theoretical_taxable_base = $390,958.36
  assertion result.gross_tax = $79,072.64
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row14At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row14At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $390,958.37
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $390,958.37
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $390,958.37
  assertion result.theoretical_taxable_base = $390,958.37
  assertion result.gross_tax = $79,072.64
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row14Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row14Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $390,958.38
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $390,958.38
  assertion result.reduced_taxable_base = $390,958.38
  assertion result.theoretical_taxable_base = $390,958.38
  assertion result.gross_tax = $79,072.64
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row15Below_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row15Below_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $781,916.74
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $781,916.74
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $781,916.74
  assertion result.theoretical_taxable_base = $781,916.74
  assertion result.gross_tax = $195,382.76
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row15At_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row15At_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $781,916.75
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $781,916.75
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $781,916.75
  assertion result.theoretical_taxable_base = $781,916.75
  assertion result.gross_tax = $195,382.76
```

```catala
#[test]
declaration scope Test_Isd_CV07_Row15Above_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_Row15Above_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $781,916.76
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $781,916.76
  assertion result.reduced_taxable_base = $781,916.76
  assertion result.theoretical_taxable_base = $781,916.76
  assertion result.gross_tax = $195,382.76
```

195.382,76 + 100 × 0,34 = 195.416,76.

```catala
#[test]
declaration scope Test_Isd_CV07_AccumulatedGift_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_AccumulatedGift_Oracle:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $1,000.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $782,016.75
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $782,016.75
  assertion result.gross_tax = $195,416.76
```

```catala
#[test]
declaration scope Test_Isd_CV07_AccumulatedEstate_Oracle:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope Test_Isd_CV07_AccumulatedEstate_Oracle:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $300.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,762.38
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $300.00
  assertion result.theoretical_taxable_base = $15,762.38
  assertion result.gross_tax = $1,272.71
```
