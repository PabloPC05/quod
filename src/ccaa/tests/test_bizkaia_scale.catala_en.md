> Using Bizkaia_scale

# Tests del Coder — W2-BI-16

## Fronteras art. 75

```catala
#[test]
declaration scope Test_BI16_general_0:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_0:
  definition result.general_taxable_base equals $0.00
  assertion result.general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_BI16_general_0_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_0_01:
  definition result.general_taxable_base equals $0.01
  assertion result.general_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_BI16_general_18079_99:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_18079_99:
  definition result.general_taxable_base equals $18,079.99
  assertion result.general_gross_tax = $4,158.40
```

```catala
#[test]
declaration scope Test_BI16_general_18080:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_18080:
  definition result.general_taxable_base equals $18,080.00
  assertion result.general_gross_tax = $4,158.40
```

```catala
#[test]
declaration scope Test_BI16_general_18080_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_18080_01:
  definition result.general_taxable_base equals $18,080.01
  assertion result.general_gross_tax = $4,158.40
```

```catala
#[test]
declaration scope Test_BI16_general_36159_99:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_36159_99:
  definition result.general_taxable_base equals $36,159.99
  assertion result.general_gross_tax = $9,220.80
```

```catala
#[test]
declaration scope Test_BI16_general_36160:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_36160:
  definition result.general_taxable_base equals $36,160.00
  assertion result.general_gross_tax = $9,220.80
```

```catala
#[test]
declaration scope Test_BI16_general_36160_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_36160_01:
  definition result.general_taxable_base equals $36,160.01
  assertion result.general_gross_tax = $9,220.80
```

```catala
#[test]
declaration scope Test_BI16_general_54239_99:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_54239_99:
  definition result.general_taxable_base equals $54,239.99
  assertion result.general_gross_tax = $15,548.80
```

```catala
#[test]
declaration scope Test_BI16_general_54240:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_54240:
  definition result.general_taxable_base equals $54,240.00
  assertion result.general_gross_tax = $15,548.80
```

```catala
#[test]
declaration scope Test_BI16_general_54240_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_54240_01:
  definition result.general_taxable_base equals $54,240.01
  assertion result.general_gross_tax = $15,548.80
```

```catala
#[test]
declaration scope Test_BI16_general_77449_99:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_77449_99:
  definition result.general_taxable_base equals $77,449.99
  assertion result.general_gross_tax = $24,832.80
```

```catala
#[test]
declaration scope Test_BI16_general_77450:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_77450:
  definition result.general_taxable_base equals $77,450.00
  assertion result.general_gross_tax = $24,832.80
```

```catala
#[test]
declaration scope Test_BI16_general_77450_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_77450_01:
  definition result.general_taxable_base equals $77,450.01
  assertion result.general_gross_tax = $24,832.80
```

```catala
#[test]
declaration scope Test_BI16_general_107259_99:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_107259_99:
  definition result.general_taxable_base equals $107,259.99
  assertion result.general_gross_tax = $38,247.30
```

```catala
#[test]
declaration scope Test_BI16_general_107260:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_107260:
  definition result.general_taxable_base equals $107,260.00
  assertion result.general_gross_tax = $38,247.30
```

```catala
#[test]
declaration scope Test_BI16_general_107260_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_107260_01:
  definition result.general_taxable_base equals $107,260.01
  assertion result.general_gross_tax = $38,247.30
```

```catala
#[test]
declaration scope Test_BI16_general_142959_99:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_142959_99:
  definition result.general_taxable_base equals $142,959.99
  assertion result.general_gross_tax = $54,669.30
```

```catala
#[test]
declaration scope Test_BI16_general_142960:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_142960:
  definition result.general_taxable_base equals $142,960.00
  assertion result.general_gross_tax = $54,669.30
```

```catala
#[test]
declaration scope Test_BI16_general_142960_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_142960_01:
  definition result.general_taxable_base equals $142,960.01
  assertion result.general_gross_tax = $54,669.30
```

```catala
#[test]
declaration scope Test_BI16_general_208389_99:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_208389_99:
  definition result.general_taxable_base equals $208,389.99
  assertion result.general_gross_tax = $85,421.40
```

```catala
#[test]
declaration scope Test_BI16_general_208390:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_208390:
  definition result.general_taxable_base equals $208,390.00
  assertion result.general_gross_tax = $85,421.40
```

```catala
#[test]
declaration scope Test_BI16_general_208390_01:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_208390_01:
  definition result.general_taxable_base equals $208,390.01
  assertion result.general_gross_tax = $85,421.40
```

```catala
#[test]
declaration scope Test_BI16_general_negative:
  output result scope Bizkaia_scale.BizkaiaGeneralScale

scope Test_BI16_general_negative:
  definition result.general_taxable_base equals -$1.00
  assertion result.general_gross_tax = $0.00
  assertion result.general_average_tax_rate = Absent
```

## Fronteras art. 76

```catala
#[test]
declaration scope Test_BI16_savings_0:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_0:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_BI16_savings_0_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_0_01:
  definition result.savings_taxable_base equals $0.01
  assertion result.savings_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_BI16_savings_7499_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_7499_99:
  definition result.savings_taxable_base equals $7,499.99
  assertion result.savings_gross_tax = $1,425.00
```

```catala
#[test]
declaration scope Test_BI16_savings_7500:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_7500:
  definition result.savings_taxable_base equals $7,500.00
  assertion result.savings_gross_tax = $1,425.00
```

```catala
#[test]
declaration scope Test_BI16_savings_7500_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_7500_01:
  definition result.savings_taxable_base equals $7,500.01
  assertion result.savings_gross_tax = $1,425.00
```

```catala
#[test]
declaration scope Test_BI16_savings_14999_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_14999_99:
  definition result.savings_taxable_base equals $14,999.99
  assertion result.savings_gross_tax = $2,925.00
```

```catala
#[test]
declaration scope Test_BI16_savings_15000:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_15000:
  definition result.savings_taxable_base equals $15,000.00
  assertion result.savings_gross_tax = $2,925.00
```

```catala
#[test]
declaration scope Test_BI16_savings_15000_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_15000_01:
  definition result.savings_taxable_base equals $15,000.01
  assertion result.savings_gross_tax = $2,925.00
```

```catala
#[test]
declaration scope Test_BI16_savings_29999_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_29999_99:
  definition result.savings_taxable_base equals $29,999.99
  assertion result.savings_gross_tax = $6,225.00
```

```catala
#[test]
declaration scope Test_BI16_savings_30000:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_30000:
  definition result.savings_taxable_base equals $30,000.00
  assertion result.savings_gross_tax = $6,225.00
```

```catala
#[test]
declaration scope Test_BI16_savings_30000_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_30000_01:
  definition result.savings_taxable_base equals $30,000.01
  assertion result.savings_gross_tax = $6,225.00
```

```catala
#[test]
declaration scope Test_BI16_savings_49999_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  assertion result.savings_gross_tax = $11,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_50000:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_50000:
  definition result.savings_taxable_base equals $50,000.00
  assertion result.savings_gross_tax = $11,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_50000_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  assertion result.savings_gross_tax = $11,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_89999_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_89999_99:
  definition result.savings_taxable_base equals $89,999.99
  assertion result.savings_gross_tax = $21,225.00
```

```catala
#[test]
declaration scope Test_BI16_savings_90000:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_90000:
  definition result.savings_taxable_base equals $90,000.00
  assertion result.savings_gross_tax = $21,225.00
```

```catala
#[test]
declaration scope Test_BI16_savings_90000_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_90000_01:
  definition result.savings_taxable_base equals $90,000.01
  assertion result.savings_gross_tax = $21,225.00
```

```catala
#[test]
declaration scope Test_BI16_savings_119999_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_119999_99:
  definition result.savings_taxable_base equals $119,999.99
  assertion result.savings_gross_tax = $29,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_120000:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_120000:
  definition result.savings_taxable_base equals $120,000.00
  assertion result.savings_gross_tax = $29,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_120000_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_120000_01:
  definition result.savings_taxable_base equals $120,000.01
  assertion result.savings_gross_tax = $29,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_239999_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_239999_99:
  definition result.savings_taxable_base equals $239,999.99
  assertion result.savings_gross_tax = $60,825.00
```

```catala
#[test]
declaration scope Test_BI16_savings_240000:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_240000:
  definition result.savings_taxable_base equals $240,000.00
  assertion result.savings_gross_tax = $60,825.00
```

```catala
#[test]
declaration scope Test_BI16_savings_240000_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_240000_01:
  definition result.savings_taxable_base equals $240,000.01
  assertion result.savings_gross_tax = $60,825.00
```

```catala
#[test]
declaration scope Test_BI16_savings_299999_99:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  assertion result.savings_gross_tax = $77,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_300000:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_300000:
  definition result.savings_taxable_base equals $300,000.00
  assertion result.savings_gross_tax = $77,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_300000_01:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  assertion result.savings_gross_tax = $77,025.00
```

```catala
#[test]
declaration scope Test_BI16_savings_negative:
  output result scope Bizkaia_scale.BizkaiaSavingsScale

scope Test_BI16_savings_negative:
  definition result.savings_taxable_base equals -$1.00
  assertion result.savings_gross_tax = $0.00
  assertion result.savings_average_tax_rate = Absent
```

