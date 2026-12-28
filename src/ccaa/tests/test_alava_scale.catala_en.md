> Using Alava_scale

# W2-VI-08 · Tarifas general y del ahorro, tipos medios y ajuste por actividad · Coder

```catala
#[test]
declaration scope Test_VI08_general_negative:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_negative:
  definition result.general_taxable_base equals (-$0.01)
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $0.00
  assertion result.general_average_tax_rate = Absent
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_0:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_0:
  definition result.general_taxable_base equals $0.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $0.00
  assertion result.general_average_tax_rate = Absent
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_0_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_0_01:
  definition result.general_taxable_base equals $0.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $0.00
  assertion result.general_average_tax_rate = Present content 0.0000
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_18079_99:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_18079_99:
  definition result.general_taxable_base equals $18,079.99
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $4,158.40
  assertion result.general_average_tax_rate = Present content 0.2300
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_18080_00:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_18080_00:
  definition result.general_taxable_base equals $18,080.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $4,158.40
  assertion result.general_average_tax_rate = Present content 0.2300
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_18080_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_18080_01:
  definition result.general_taxable_base equals $18,080.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $4,158.40
  assertion result.general_average_tax_rate = Present content 0.2300
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_36159_99:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_36159_99:
  definition result.general_taxable_base equals $36,159.99
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $9,220.80
  assertion result.general_average_tax_rate = Present content 0.2550
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_36160_00:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_36160_00:
  definition result.general_taxable_base equals $36,160.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $9,220.80
  assertion result.general_average_tax_rate = Present content 0.2550
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_36160_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_36160_01:
  definition result.general_taxable_base equals $36,160.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $9,220.80
  assertion result.general_average_tax_rate = Present content 0.2550
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_54239_99:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_54239_99:
  definition result.general_taxable_base equals $54,239.99
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $15,548.80
  assertion result.general_average_tax_rate = Present content 0.2867
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_54240_00:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_54240_00:
  definition result.general_taxable_base equals $54,240.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $15,548.80
  assertion result.general_average_tax_rate = Present content 0.2867
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_54240_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_54240_01:
  definition result.general_taxable_base equals $54,240.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $15,548.80
  assertion result.general_average_tax_rate = Present content 0.2867
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_77449_99:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_77449_99:
  definition result.general_taxable_base equals $77,449.99
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $24,832.80
  assertion result.general_average_tax_rate = Present content 0.3206
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_77450_00:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_77450_00:
  definition result.general_taxable_base equals $77,450.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $24,832.80
  assertion result.general_average_tax_rate = Present content 0.3206
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_77450_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_77450_01:
  definition result.general_taxable_base equals $77,450.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $24,832.80
  assertion result.general_average_tax_rate = Present content 0.3206
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_107259_99:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_107259_99:
  definition result.general_taxable_base equals $107,259.99
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $38,247.30
  assertion result.general_average_tax_rate = Present content 0.3566
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_107260_00:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_107260_00:
  definition result.general_taxable_base equals $107,260.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $38,247.30
  assertion result.general_average_tax_rate = Present content 0.3566
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_107260_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_107260_01:
  definition result.general_taxable_base equals $107,260.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $38,247.30
  assertion result.general_average_tax_rate = Present content 0.3566
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_142959_99:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_142959_99:
  definition result.general_taxable_base equals $142,959.99
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $54,669.30
  assertion result.general_average_tax_rate = Present content 0.3824
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_142960_00:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_142960_00:
  definition result.general_taxable_base equals $142,960.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $54,669.30
  assertion result.general_average_tax_rate = Present content 0.3824
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_142960_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_142960_01:
  definition result.general_taxable_base equals $142,960.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $54,669.30
  assertion result.general_average_tax_rate = Present content 0.3824
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_208389_99:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_208389_99:
  definition result.general_taxable_base equals $208,389.99
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $85,421.40
  assertion result.general_average_tax_rate = Present content 0.4099
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_208390_00:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_208390_00:
  definition result.general_taxable_base equals $208,390.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $85,421.40
  assertion result.general_average_tax_rate = Present content 0.4099
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_208390_01:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_208390_01:
  definition result.general_taxable_base equals $208,390.01
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $85,421.40
  assertion result.general_average_tax_rate = Present content 0.4099
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_10000:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_10000:
  definition result.general_taxable_base equals $10,000.00
  definition result.corporate_tax_rate equals 0.2000
  definition result.business_gains_in_positive_net_income equals $1,000.00
  definition result.business_losses_already_deducted equals $200.00
  definition result.business_loss_offset equals $100.00
  assertion result.general_gross_tax = $2,300.00
  assertion result.general_average_tax_rate = Present content 0.2300
  assertion result.business_tax_reduction = $21.00
```

```catala
#[test]
declaration scope Test_VI08_general_20000:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_20000:
  definition result.general_taxable_base equals $20,000.00
  definition result.corporate_tax_rate equals 0.2348
  definition result.business_gains_in_positive_net_income equals $500.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $4,696.00
  assertion result.general_average_tax_rate = Present content 0.2348
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_25000:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_25000:
  definition result.general_taxable_base equals $25,000.00
  definition result.corporate_tax_rate equals 0.2000
  definition result.business_gains_in_positive_net_income equals $10,000.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $6,096.00
  assertion result.general_average_tax_rate = Present content 0.2438
  assertion result.business_tax_reduction = $438.00
```

```catala
#[test]
declaration scope Test_VI08_general_30000:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_30000:
  definition result.general_taxable_base equals $30,000.00
  definition result.corporate_tax_rate equals 0.1500
  definition result.business_gains_in_positive_net_income equals $500.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $600.00
  assertion result.general_gross_tax = $7,496.00
  assertion result.general_average_tax_rate = Present content 0.2499
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_general_210000:
  output result scope Alava_scale.AlavaGeneralScale

scope Test_VI08_general_210000:
  definition result.general_taxable_base equals $210,000.00
  definition result.corporate_tax_rate equals 0.0000
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion result.general_gross_tax = $86,210.30
  assertion result.general_average_tax_rate = Present content 0.4105
  assertion result.business_tax_reduction = $0.00
```

```catala
#[test]
declaration scope Test_VI08_savings_negative:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_negative:
  definition result.savings_taxable_base equals (-$0.01)
  assertion result.savings_gross_tax = $0.00
  assertion result.savings_average_tax_rate = Absent
```

```catala
#[test]
declaration scope Test_VI08_savings_0:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_0:
  definition result.savings_taxable_base equals $0.00
  assertion result.savings_gross_tax = $0.00
  assertion result.savings_average_tax_rate = Absent
```

```catala
#[test]
declaration scope Test_VI08_savings_0_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_0_01:
  definition result.savings_taxable_base equals $0.01
  assertion result.savings_gross_tax = $0.00
  assertion result.savings_average_tax_rate = Present content 0.0000
```

```catala
#[test]
declaration scope Test_VI08_savings_7499_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_7499_99:
  definition result.savings_taxable_base equals $7,499.99
  assertion result.savings_gross_tax = $1,425.00
  assertion result.savings_average_tax_rate = Present content 0.1900
```

```catala
#[test]
declaration scope Test_VI08_savings_7500_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_7500_00:
  definition result.savings_taxable_base equals $7,500.00
  assertion result.savings_gross_tax = $1,425.00
  assertion result.savings_average_tax_rate = Present content 0.1900
```

```catala
#[test]
declaration scope Test_VI08_savings_7500_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_7500_01:
  definition result.savings_taxable_base equals $7,500.01
  assertion result.savings_gross_tax = $1,425.00
  assertion result.savings_average_tax_rate = Present content 0.1900
```

```catala
#[test]
declaration scope Test_VI08_savings_14999_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_14999_99:
  definition result.savings_taxable_base equals $14,999.99
  assertion result.savings_gross_tax = $2,925.00
  assertion result.savings_average_tax_rate = Present content 0.1950
```

```catala
#[test]
declaration scope Test_VI08_savings_15000_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_15000_00:
  definition result.savings_taxable_base equals $15,000.00
  assertion result.savings_gross_tax = $2,925.00
  assertion result.savings_average_tax_rate = Present content 0.1950
```

```catala
#[test]
declaration scope Test_VI08_savings_15000_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_15000_01:
  definition result.savings_taxable_base equals $15,000.01
  assertion result.savings_gross_tax = $2,925.00
  assertion result.savings_average_tax_rate = Present content 0.1950
```

```catala
#[test]
declaration scope Test_VI08_savings_29999_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_29999_99:
  definition result.savings_taxable_base equals $29,999.99
  assertion result.savings_gross_tax = $6,225.00
  assertion result.savings_average_tax_rate = Present content 0.2075
```

```catala
#[test]
declaration scope Test_VI08_savings_30000_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_30000_00:
  definition result.savings_taxable_base equals $30,000.00
  assertion result.savings_gross_tax = $6,225.00
  assertion result.savings_average_tax_rate = Present content 0.2075
```

```catala
#[test]
declaration scope Test_VI08_savings_30000_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_30000_01:
  definition result.savings_taxable_base equals $30,000.01
  assertion result.savings_gross_tax = $6,225.00
  assertion result.savings_average_tax_rate = Present content 0.2075
```

```catala
#[test]
declaration scope Test_VI08_savings_49999_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_49999_99:
  definition result.savings_taxable_base equals $49,999.99
  assertion result.savings_gross_tax = $11,025.00
  assertion result.savings_average_tax_rate = Present content 0.2205
```

```catala
#[test]
declaration scope Test_VI08_savings_50000_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  assertion result.savings_gross_tax = $11,025.00
  assertion result.savings_average_tax_rate = Present content 0.2205
```

```catala
#[test]
declaration scope Test_VI08_savings_50000_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_50000_01:
  definition result.savings_taxable_base equals $50,000.01
  assertion result.savings_gross_tax = $11,025.00
  assertion result.savings_average_tax_rate = Present content 0.2205
```

```catala
#[test]
declaration scope Test_VI08_savings_89999_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_89999_99:
  definition result.savings_taxable_base equals $89,999.99
  assertion result.savings_gross_tax = $21,225.00
  assertion result.savings_average_tax_rate = Present content 0.2358
```

```catala
#[test]
declaration scope Test_VI08_savings_90000_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_90000_00:
  definition result.savings_taxable_base equals $90,000.00
  assertion result.savings_gross_tax = $21,225.00
  assertion result.savings_average_tax_rate = Present content 0.2358
```

```catala
#[test]
declaration scope Test_VI08_savings_90000_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_90000_01:
  definition result.savings_taxable_base equals $90,000.01
  assertion result.savings_gross_tax = $21,225.00
  assertion result.savings_average_tax_rate = Present content 0.2358
```

```catala
#[test]
declaration scope Test_VI08_savings_119999_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_119999_99:
  definition result.savings_taxable_base equals $119,999.99
  assertion result.savings_gross_tax = $29,025.00
  assertion result.savings_average_tax_rate = Present content 0.2419
```

```catala
#[test]
declaration scope Test_VI08_savings_120000_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_120000_00:
  definition result.savings_taxable_base equals $120,000.00
  assertion result.savings_gross_tax = $29,025.00
  assertion result.savings_average_tax_rate = Present content 0.2419
```

```catala
#[test]
declaration scope Test_VI08_savings_120000_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_120000_01:
  definition result.savings_taxable_base equals $120,000.01
  assertion result.savings_gross_tax = $29,025.00
  assertion result.savings_average_tax_rate = Present content 0.2419
```

```catala
#[test]
declaration scope Test_VI08_savings_239999_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_239999_99:
  definition result.savings_taxable_base equals $239,999.99
  assertion result.savings_gross_tax = $60,825.00
  assertion result.savings_average_tax_rate = Present content 0.2534
```

```catala
#[test]
declaration scope Test_VI08_savings_240000_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_240000_00:
  definition result.savings_taxable_base equals $240,000.00
  assertion result.savings_gross_tax = $60,825.00
  assertion result.savings_average_tax_rate = Present content 0.2534
```

```catala
#[test]
declaration scope Test_VI08_savings_240000_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_240000_01:
  definition result.savings_taxable_base equals $240,000.01
  assertion result.savings_gross_tax = $60,825.00
  assertion result.savings_average_tax_rate = Present content 0.2534
```

```catala
#[test]
declaration scope Test_VI08_savings_299999_99:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_299999_99:
  definition result.savings_taxable_base equals $299,999.99
  assertion result.savings_gross_tax = $77,025.00
  assertion result.savings_average_tax_rate = Present content 0.2568
```

```catala
#[test]
declaration scope Test_VI08_savings_300000_00:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  assertion result.savings_gross_tax = $77,025.00
  assertion result.savings_average_tax_rate = Present content 0.2568
```

```catala
#[test]
declaration scope Test_VI08_savings_300000_01:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_300000_01:
  definition result.savings_taxable_base equals $300,000.01
  assertion result.savings_gross_tax = $77,025.00
  assertion result.savings_average_tax_rate = Present content 0.2567
```

```catala
#[test]
declaration scope Test_VI08_savings_310000:
  output result scope Alava_scale.AlavaSavingsScale

scope Test_VI08_savings_310000:
  definition result.savings_taxable_base equals $310,000.00
  assertion result.savings_gross_tax = $79,825.00
  assertion result.savings_average_tax_rate = Present content 0.2575
```
