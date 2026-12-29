> Using Isd_cantabria_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CB-04 · Pruebas del Coder

```catala
#[test]
declaration scope CB4_EstateNegative0_01:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_EstateNegative0_01:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals -$0.01
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals -$0.01
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate0_00:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate0_00:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate0_01:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate0_01:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.01
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.01
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate7993_45:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate7993_45:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $7,993.45
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.45
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.45
  assertion result.theoretical_taxable_base = $7,993.45
  assertion result.gross_tax = $611.50
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate7993_46:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate7993_46:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $7,993.46
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.46
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.46
  assertion result.theoretical_taxable_base = $7,993.46
  assertion result.gross_tax = $611.50
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate7993_47:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate7993_47:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $7,993.47
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $7,993.47
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $7,993.47
  assertion result.theoretical_taxable_base = $7,993.47
  assertion result.gross_tax = $611.50
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate15980_90:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate15980_90:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $15,980.90
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,980.90
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,980.90
  assertion result.theoretical_taxable_base = $15,980.90
  assertion result.gross_tax = $1,290.43
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate15980_91:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate15980_91:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $15,980.91
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,980.91
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,980.91
  assertion result.theoretical_taxable_base = $15,980.91
  assertion result.gross_tax = $1,290.43
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate15980_92:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate15980_92:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $15,980.92
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $15,980.92
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $15,980.92
  assertion result.theoretical_taxable_base = $15,980.92
  assertion result.gross_tax = $1,290.43
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate23968_35:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate23968_35:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $23,968.35
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,968.35
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,968.35
  assertion result.theoretical_taxable_base = $23,968.35
  assertion result.gross_tax = $2,037.26
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate23968_36:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate23968_36:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $23,968.36
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,968.36
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,968.36
  assertion result.theoretical_taxable_base = $23,968.36
  assertion result.gross_tax = $2,037.26
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate23968_37:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate23968_37:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $23,968.37
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $23,968.37
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $23,968.37
  assertion result.theoretical_taxable_base = $23,968.37
  assertion result.gross_tax = $2,037.26
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate31955_80:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate31955_80:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $31,955.80
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,955.80
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,955.80
  assertion result.theoretical_taxable_base = $31,955.80
  assertion result.gross_tax = $2,851.98
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate31955_81:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate31955_81:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $31,955.81
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,955.81
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,955.81
  assertion result.theoretical_taxable_base = $31,955.81
  assertion result.gross_tax = $2,851.98
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate31955_82:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate31955_82:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $31,955.82
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $31,955.82
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $31,955.82
  assertion result.theoretical_taxable_base = $31,955.82
  assertion result.gross_tax = $2,851.98
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate39943_25:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate39943_25:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $39,943.25
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,943.25
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,943.25
  assertion result.theoretical_taxable_base = $39,943.25
  assertion result.gross_tax = $3,734.59
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate39943_26:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate39943_26:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $39,943.26
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,943.26
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,943.26
  assertion result.theoretical_taxable_base = $39,943.26
  assertion result.gross_tax = $3,734.59
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate39943_27:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate39943_27:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $39,943.27
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $39,943.27
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $39,943.27
  assertion result.theoretical_taxable_base = $39,943.27
  assertion result.gross_tax = $3,734.59
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate47930_71:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate47930_71:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $47,930.71
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $47,930.71
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $47,930.71
  assertion result.theoretical_taxable_base = $47,930.71
  assertion result.gross_tax = $4,685.10
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate47930_72:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate47930_72:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $47,930.72
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $47,930.72
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $47,930.72
  assertion result.theoretical_taxable_base = $47,930.72
  assertion result.gross_tax = $4,685.10
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate47930_73:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate47930_73:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $47,930.73
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $47,930.73
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $47,930.73
  assertion result.theoretical_taxable_base = $47,930.73
  assertion result.gross_tax = $4,685.10
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate55918_16:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate55918_16:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $55,918.16
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $55,918.16
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $55,918.16
  assertion result.theoretical_taxable_base = $55,918.16
  assertion result.gross_tax = $5,703.50
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate55918_17:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate55918_17:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $55,918.17
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $55,918.17
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $55,918.17
  assertion result.theoretical_taxable_base = $55,918.17
  assertion result.gross_tax = $5,703.50
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate55918_18:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate55918_18:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $55,918.18
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $55,918.18
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $55,918.18
  assertion result.theoretical_taxable_base = $55,918.18
  assertion result.gross_tax = $5,703.50
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate63905_61:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate63905_61:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $63,905.61
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $63,905.61
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $63,905.61
  assertion result.theoretical_taxable_base = $63,905.61
  assertion result.gross_tax = $6,789.79
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate63905_62:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate63905_62:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $63,905.62
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $63,905.62
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $63,905.62
  assertion result.theoretical_taxable_base = $63,905.62
  assertion result.gross_tax = $6,789.79
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate63905_63:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate63905_63:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $63,905.63
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $63,905.63
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $63,905.63
  assertion result.theoretical_taxable_base = $63,905.63
  assertion result.gross_tax = $6,789.79
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate71893_06:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate71893_06:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $71,893.06
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $71,893.06
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $71,893.06
  assertion result.theoretical_taxable_base = $71,893.06
  assertion result.gross_tax = $7,943.98
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate71893_07:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate71893_07:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $71,893.07
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $71,893.07
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $71,893.07
  assertion result.theoretical_taxable_base = $71,893.07
  assertion result.gross_tax = $7,943.98
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate71893_08:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate71893_08:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $71,893.08
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $71,893.08
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $71,893.08
  assertion result.theoretical_taxable_base = $71,893.08
  assertion result.gross_tax = $7,943.98
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate79880_51:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate79880_51:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $79,880.51
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $79,880.51
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $79,880.51
  assertion result.theoretical_taxable_base = $79,880.51
  assertion result.gross_tax = $9,166.06
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate79880_52:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate79880_52:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $79,880.52
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $79,880.52
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $79,880.52
  assertion result.theoretical_taxable_base = $79,880.52
  assertion result.gross_tax = $9,166.06
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate79880_53:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate79880_53:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $79,880.53
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $79,880.53
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $79,880.53
  assertion result.theoretical_taxable_base = $79,880.53
  assertion result.gross_tax = $9,166.06
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate119757_66:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate119757_66:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $119,757.66
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $119,757.66
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $119,757.66
  assertion result.theoretical_taxable_base = $119,757.66
  assertion result.gross_tax = $15,606.22
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate119757_67:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate119757_67:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $119,757.67
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $119,757.67
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $119,757.67
  assertion result.theoretical_taxable_base = $119,757.67
  assertion result.gross_tax = $15,606.22
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate119757_68:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate119757_68:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $119,757.68
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $119,757.68
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $119,757.68
  assertion result.theoretical_taxable_base = $119,757.68
  assertion result.gross_tax = $15,606.22
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate159634_82:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate159634_82:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $159,634.82
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $159,634.82
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $159,634.82
  assertion result.theoretical_taxable_base = $159,634.82
  assertion result.gross_tax = $23,063.25
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate159634_83:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate159634_83:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $159,634.83
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $159,634.83
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $159,634.83
  assertion result.theoretical_taxable_base = $159,634.83
  assertion result.gross_tax = $23,063.25
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate159634_84:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate159634_84:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $159,634.84
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $159,634.84
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $159,634.84
  assertion result.theoretical_taxable_base = $159,634.84
  assertion result.gross_tax = $23,063.25
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate239389_12:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate239389_12:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $239,389.12
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $239,389.12
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $239,389.12
  assertion result.theoretical_taxable_base = $239,389.12
  assertion result.gross_tax = $40,011.04
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate239389_13:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate239389_13:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $239,389.13
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $239,389.13
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $239,389.13
  assertion result.theoretical_taxable_base = $239,389.13
  assertion result.gross_tax = $40,011.04
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate239389_14:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate239389_14:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $239,389.14
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $239,389.14
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $239,389.14
  assertion result.theoretical_taxable_base = $239,389.14
  assertion result.gross_tax = $40,011.04
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate398777_53:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate398777_53:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $398,777.53
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $398,777.53
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $398,777.53
  assertion result.theoretical_taxable_base = $398,777.53
  assertion result.gross_tax = $80,655.08
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate398777_54:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate398777_54:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $398,777.54
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $398,777.54
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $398,777.54
  assertion result.theoretical_taxable_base = $398,777.54
  assertion result.gross_tax = $80,655.08
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate398777_55:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate398777_55:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $398,777.55
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $398,777.55
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $398,777.55
  assertion result.theoretical_taxable_base = $398,777.55
  assertion result.gross_tax = $80,655.08
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate797555_07:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate797555_07:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $797,555.07
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $797,555.07
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $797,555.07
  assertion result.theoretical_taxable_base = $797,555.07
  assertion result.gross_tax = $199,291.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate797555_08:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate797555_08:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $797,555.08
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $797,555.08
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $797,555.08
  assertion result.theoretical_taxable_base = $797,555.08
  assertion result.gross_tax = $199,291.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_Estate797555_09:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Estate797555_09:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $797,555.09
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $797,555.09
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $797,555.09
  assertion result.theoretical_taxable_base = $797,555.09
  assertion result.gross_tax = $199,291.40
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_GiftNegative0_01:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_GiftNegative0_01:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals -$0.01
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals -$0.01
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift0_00:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift0_00:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift0_01:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift0_01:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.01
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.01
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift49999_99:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift49999_99:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $49,999.99
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $49,999.99
  assertion result.reduced_taxable_base = $49,999.99
  assertion result.theoretical_taxable_base = $49,999.99
  assertion result.gross_tax = $500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift50000:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift50000:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $50,000.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $50,000.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift50000_01:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift50000_01:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $50,000.01
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $50,000.01
  assertion result.reduced_taxable_base = $50,000.01
  assertion result.theoretical_taxable_base = $50,000.01
  assertion result.gross_tax = $500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift99999_99:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift99999_99:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $99,999.99
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $99,999.99
  assertion result.reduced_taxable_base = $99,999.99
  assertion result.theoretical_taxable_base = $99,999.99
  assertion result.gross_tax = $5,500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift100000:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift100000:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $100,000.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $100,000.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $5,500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift100000_01:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift100000_01:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $100,000.01
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $100,000.01
  assertion result.reduced_taxable_base = $100,000.01
  assertion result.theoretical_taxable_base = $100,000.01
  assertion result.gross_tax = $5,500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift399999_99:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift399999_99:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $399,999.99
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $399,999.99
  assertion result.reduced_taxable_base = $399,999.99
  assertion result.theoretical_taxable_base = $399,999.99
  assertion result.gross_tax = $65,500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift400000:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift400000:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $400,000.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $400,000.00
  assertion result.reduced_taxable_base = $400,000.00
  assertion result.theoretical_taxable_base = $400,000.00
  assertion result.gross_tax = $65,500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_Gift400000_01:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_Gift400000_01:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $400,000.01
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $400,000.01
  assertion result.reduced_taxable_base = $400,000.01
  assertion result.theoretical_taxable_base = $400,000.01
  assertion result.gross_tax = $65,500.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_GiftGroupIII:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_GiftGroupIII:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupIII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $100.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $900,000.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $900,000.00
  assertion result.gross_tax = $234,122.67
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_GiftGroupI:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_GiftGroupI:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupI
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $100.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $900,000.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $900,000.00
  assertion result.gross_tax = $215,500.00
  assertion (number of result.applicable_scale) = 4
  assertion result.applicable_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 1% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 10% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $100,000.00 -- bracket_width: Present content $300,000.00 -- applicable_rate: 20% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $400,000.00 -- bracket_width: Absent -- applicable_rate: 30% }
  ]
```

```catala
#[test]
declaration scope CB4_EstateGroupI:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_EstateGroupI:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupI
  definition result.inheritance_base equals $100.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $900,000.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $900,000.00
  assertion result.gross_tax = $234,122.67
  assertion (number of result.applicable_scale) = 16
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
    Fiscal_math.ScaleBracket { -- bracket_floor: $398,777.54 -- bracket_width: Present content $398,777.54 -- applicable_rate: 29.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $797,555.08 -- bracket_width: Absent -- applicable_rate: 34.00% }
  ]
```

```catala
#[test]
declaration scope CB4_PriorOutsideWindow:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_PriorOutsideWindow:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupIV
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $100.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $100.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $7.65
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_GiftThreeYears:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_GiftThreeYears:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $100.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $10,000.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.gross_tax = $100.00
  assertion (number of result.applicable_scale) = 4
```

```catala
#[test]
declaration scope CB4_EstateFourYears:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_EstateFourYears:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $100.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $10,000.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.gross_tax = $782.06
  assertion (number of result.applicable_scale) = 16
```

```catala
#[test]
declaration scope CB4_EstateOutsideWindow:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope CB4_EstateOutsideWindow:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupII
  definition result.inheritance_base equals $100.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $100.00
  definition result.donation_theoretical_base equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $7.65
  assertion (number of result.applicable_scale) = 16
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_CB4_InactiveBase:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope Reject_CB4_InactiveBase:
  definition result.is_inheritance equals true
  definition result.relationship_group equals GroupIV
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $1.00
  definition result.inheritance_theoretical_base equals $0.00
  definition result.donation_theoretical_base equals $0.00
```

```catala
# Contrato inválido. Comprobar el fallo de la aserción con catala interpret.
declaration scope Reject_CB4_InactiveTheoretical:
  output result scope Isd_cantabria_tariff.IsdCantabriaTariff

scope Reject_CB4_InactiveTheoretical:
  definition result.is_inheritance equals false
  definition result.relationship_group equals GroupIV
  definition result.inheritance_base equals $0.00
  definition result.donation_base equals $0.00
  definition result.inheritance_theoretical_base equals $1.00
  definition result.donation_theoretical_base equals $0.00
```
