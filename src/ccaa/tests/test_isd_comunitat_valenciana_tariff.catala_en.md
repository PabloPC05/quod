> Using Isd_comunitat_valenciana_tariff
> Using Fiscal_math

# W8-CV-07 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV7Floor0_00Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor0_00Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals -$0.01
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals -$0.01
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor0_00Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor0_00Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor0_00Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor0_00Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $0.01
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.01
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor7993_46Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor7993_46Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $7,993.45
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.45
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.45
  assertion result.theoretical_taxable_base = $7,993.45
  assertion result.gross_tax = $611.50
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor7993_46Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor7993_46Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $7,993.46
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.46
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.46
  assertion result.theoretical_taxable_base = $7,993.46
  assertion result.gross_tax = $611.50
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor7993_46Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor7993_46Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $7,993.47
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.47
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.47
  assertion result.theoretical_taxable_base = $7,993.47
  assertion result.gross_tax = $611.50
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor15662_38Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor15662_38Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,662.37
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,662.37
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,662.37
  assertion result.theoretical_taxable_base = $15,662.37
  assertion result.gross_tax = $1,263.36
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor15662_38Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor15662_38Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,662.38
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,662.38
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,662.38
  assertion result.theoretical_taxable_base = $15,662.38
  assertion result.gross_tax = $1,263.36
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor15662_38Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor15662_38Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $15,662.39
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,662.39
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,662.39
  assertion result.theoretical_taxable_base = $15,662.39
  assertion result.gross_tax = $1,263.36
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor23493_56Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor23493_56Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,493.55
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,493.55
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,493.55
  assertion result.theoretical_taxable_base = $23,493.55
  assertion result.gross_tax = $1,995.57
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor23493_56Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor23493_56Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,493.56
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,493.56
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,493.56
  assertion result.theoretical_taxable_base = $23,493.56
  assertion result.gross_tax = $1,995.58
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor23493_56Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor23493_56Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $23,493.57
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,493.57
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,493.57
  assertion result.theoretical_taxable_base = $23,493.57
  assertion result.gross_tax = $1,995.58
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor31324_75Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor31324_75Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,324.74
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,324.74
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,324.74
  assertion result.theoretical_taxable_base = $31,324.74
  assertion result.gross_tax = $2,794.36
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor31324_75Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor31324_75Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,324.75
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,324.75
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,324.75
  assertion result.theoretical_taxable_base = $31,324.75
  assertion result.gross_tax = $2,794.36
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor31324_75Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor31324_75Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $31,324.76
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,324.76
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,324.76
  assertion result.theoretical_taxable_base = $31,324.76
  assertion result.gross_tax = $2,794.36
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor39155_94Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor39155_94Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,155.93
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,155.93
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,155.93
  assertion result.theoretical_taxable_base = $39,155.93
  assertion result.gross_tax = $3,659.71
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor39155_94Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor39155_94Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,155.94
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,155.94
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,155.94
  assertion result.theoretical_taxable_base = $39,155.94
  assertion result.gross_tax = $3,659.70
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor39155_94Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor39155_94Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $39,155.95
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,155.95
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,155.95
  assertion result.theoretical_taxable_base = $39,155.95
  assertion result.gross_tax = $3,659.70
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor46987_13Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor46987_13Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $46,987.12
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $46,987.12
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $46,987.12
  assertion result.theoretical_taxable_base = $46,987.12
  assertion result.gross_tax = $4,591.61
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor46987_13Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor46987_13Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $46,987.13
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $46,987.13
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $46,987.13
  assertion result.theoretical_taxable_base = $46,987.13
  assertion result.gross_tax = $4,591.61
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor46987_13Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor46987_13Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $46,987.14
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $46,987.14
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $46,987.14
  assertion result.theoretical_taxable_base = $46,987.14
  assertion result.gross_tax = $4,591.61
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor54818_31Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor54818_31Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $54,818.30
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $54,818.30
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $54,818.30
  assertion result.theoretical_taxable_base = $54,818.30
  assertion result.gross_tax = $5,590.08
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor54818_31Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor54818_31Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $54,818.31
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $54,818.31
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $54,818.31
  assertion result.theoretical_taxable_base = $54,818.31
  assertion result.gross_tax = $5,590.09
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor54818_31Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor54818_31Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $54,818.32
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $54,818.32
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $54,818.32
  assertion result.theoretical_taxable_base = $54,818.32
  assertion result.gross_tax = $5,590.09
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor62649_50Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor62649_50Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $62,649.49
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $62,649.49
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $62,649.49
  assertion result.theoretical_taxable_base = $62,649.49
  assertion result.gross_tax = $6,655.13
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor62649_50Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor62649_50Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $62,649.50
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $62,649.50
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $62,649.50
  assertion result.theoretical_taxable_base = $62,649.50
  assertion result.gross_tax = $6,655.13
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor62649_50Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor62649_50Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $62,649.51
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $62,649.51
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $62,649.51
  assertion result.theoretical_taxable_base = $62,649.51
  assertion result.gross_tax = $6,655.13
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor70480_69Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor70480_69Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $70,480.68
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $70,480.68
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $70,480.68
  assertion result.theoretical_taxable_base = $70,480.68
  assertion result.gross_tax = $7,786.74
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor70480_69Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor70480_69Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $70,480.69
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $70,480.69
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $70,480.69
  assertion result.theoretical_taxable_base = $70,480.69
  assertion result.gross_tax = $7,786.74
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor70480_69Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor70480_69Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $70,480.70
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $70,480.70
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $70,480.70
  assertion result.theoretical_taxable_base = $70,480.70
  assertion result.gross_tax = $7,786.74
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor78311_88Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor78311_88Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $78,311.87
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $78,311.87
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $78,311.87
  assertion result.theoretical_taxable_base = $78,311.87
  assertion result.gross_tax = $8,984.91
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor78311_88Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor78311_88Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $78,311.88
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $78,311.88
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $78,311.88
  assertion result.theoretical_taxable_base = $78,311.88
  assertion result.gross_tax = $8,984.91
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor78311_88Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor78311_88Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $78,311.89
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $78,311.89
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $78,311.89
  assertion result.theoretical_taxable_base = $78,311.89
  assertion result.gross_tax = $8,984.91
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor117407_71Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor117407_71Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $117,407.70
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $117,407.70
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $117,407.70
  assertion result.theoretical_taxable_base = $117,407.70
  assertion result.gross_tax = $15,298.88
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor117407_71Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor117407_71Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $117,407.71
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $117,407.71
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $117,407.71
  assertion result.theoretical_taxable_base = $117,407.71
  assertion result.gross_tax = $15,298.89
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor117407_71Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor117407_71Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $117,407.72
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $117,407.72
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $117,407.72
  assertion result.theoretical_taxable_base = $117,407.72
  assertion result.gross_tax = $15,298.89
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor156503_55Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor156503_55Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $156,503.54
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $156,503.54
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $156,503.54
  assertion result.theoretical_taxable_base = $156,503.54
  assertion result.gross_tax = $22,609.81
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor156503_55Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor156503_55Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $156,503.55
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $156,503.55
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $156,503.55
  assertion result.theoretical_taxable_base = $156,503.55
  assertion result.gross_tax = $22,609.81
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor156503_55Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor156503_55Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $156,503.56
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $156,503.56
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $156,503.56
  assertion result.theoretical_taxable_base = $156,503.56
  assertion result.gross_tax = $22,609.81
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor234695_23Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor234695_23Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $234,695.22
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $234,695.22
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $234,695.22
  assertion result.theoretical_taxable_base = $234,695.22
  assertion result.gross_tax = $39,225.54
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor234695_23Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor234695_23Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $234,695.23
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $234,695.23
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $234,695.23
  assertion result.theoretical_taxable_base = $234,695.23
  assertion result.gross_tax = $39,225.54
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor234695_23Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor234695_23Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $234,695.24
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $234,695.24
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $234,695.24
  assertion result.theoretical_taxable_base = $234,695.24
  assertion result.gross_tax = $39,225.54
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor390958_37Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor390958_37Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $390,958.36
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $390,958.36
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $390,958.36
  assertion result.theoretical_taxable_base = $390,958.36
  assertion result.gross_tax = $79,072.64
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor390958_37Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor390958_37Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $390,958.37
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $390,958.37
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $390,958.37
  assertion result.theoretical_taxable_base = $390,958.37
  assertion result.gross_tax = $79,072.64
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor390958_37Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor390958_37Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $390,958.38
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $390,958.38
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $390,958.38
  assertion result.theoretical_taxable_base = $390,958.38
  assertion result.gross_tax = $79,072.64
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor781916_75Below:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor781916_75Below:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $781,916.74
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $781,916.74
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $781,916.74
  assertion result.theoretical_taxable_base = $781,916.74
  assertion result.gross_tax = $195,382.76
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor781916_75Exact:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor781916_75Exact:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $781,916.75
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $781,916.75
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $781,916.75
  assertion result.theoretical_taxable_base = $781,916.75
  assertion result.gross_tax = $195,382.76
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Floor781916_75Above:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Floor781916_75Above:
  definition result.is_inheritance equals true
  definition result.inheritance_base equals $781,916.76
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $781,916.76
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $781,916.76
  assertion result.theoretical_taxable_base = $781,916.76
  assertion result.gross_tax = $195,382.76
  assertion number of result.applicable_scale = 16
```

```catala
#[test]
declaration scope CoderCV7Donation:
  output result scope Isd_comunitat_valenciana_tariff.IsdComunitatValencianaTariff

scope CoderCV7Donation:
  definition result.is_inheritance equals false
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $4,000.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $782,016.75
  assertion result.reduced_taxable_base = $4,000.00
  assertion result.theoretical_taxable_base = $782,016.75
  assertion result.gross_tax = $195,416.76
  assertion number of result.applicable_scale = 16
```
