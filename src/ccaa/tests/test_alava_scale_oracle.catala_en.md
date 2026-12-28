> Using Alava_scale

# W2-VI-08 · Tarifas general y del ahorro, tipos medios y ajuste por actividad

ADR 081 · CCAA_ALAVA 75 · CCAA_ALAVA 76

```catala
#[test]
declaration scope Test_Alava_08_GeneralBase0Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase0Below_Oracle:
  definition result.general_taxable_base equals -$0.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $0.00)
  assertion (result.general_average_tax_rate = Absent)
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase0At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase0At_Oracle:
  definition result.general_taxable_base equals $0.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $0.00)
  assertion (result.general_average_tax_rate = Absent)
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase0Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase0Above_Oracle:
  definition result.general_taxable_base equals $0.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $0.00)
  assertion (result.general_average_tax_rate = (Present content 0.0000))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket1_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket1_Oracle:
  definition result.general_taxable_base equals $1,000.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $230.00)
  assertion (result.general_average_tax_rate = (Present content 0.2300))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase18080Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase18080Below_Oracle:
  definition result.general_taxable_base equals $18,079.99
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $4,158.40)
  assertion (result.general_average_tax_rate = (Present content 0.2300))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase18080At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase18080At_Oracle:
  definition result.general_taxable_base equals $18,080.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $4,158.40)
  assertion (result.general_average_tax_rate = (Present content 0.2300))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase18080Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase18080Above_Oracle:
  definition result.general_taxable_base equals $18,080.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $4,158.40)
  assertion (result.general_average_tax_rate = (Present content 0.2300))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket2_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket2_Oracle:
  definition result.general_taxable_base equals $19,080.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $4,438.40)
  assertion (result.general_average_tax_rate = (Present content 0.2326))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase36160Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase36160Below_Oracle:
  definition result.general_taxable_base equals $36,159.99
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $9,220.80)
  assertion (result.general_average_tax_rate = (Present content 0.2550))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase36160At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase36160At_Oracle:
  definition result.general_taxable_base equals $36,160.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $9,220.80)
  assertion (result.general_average_tax_rate = (Present content 0.2550))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase36160Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase36160Above_Oracle:
  definition result.general_taxable_base equals $36,160.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $9,220.80)
  assertion (result.general_average_tax_rate = (Present content 0.2550))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket3_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket3_Oracle:
  definition result.general_taxable_base equals $37,160.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $9,570.80)
  assertion (result.general_average_tax_rate = (Present content 0.2576))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase54240Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase54240Below_Oracle:
  definition result.general_taxable_base equals $54,239.99
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $15,548.80)
  assertion (result.general_average_tax_rate = (Present content 0.2867))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase54240At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase54240At_Oracle:
  definition result.general_taxable_base equals $54,240.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $15,548.80)
  assertion (result.general_average_tax_rate = (Present content 0.2867))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase54240Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase54240Above_Oracle:
  definition result.general_taxable_base equals $54,240.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $15,548.80)
  assertion (result.general_average_tax_rate = (Present content 0.2867))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket4_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket4_Oracle:
  definition result.general_taxable_base equals $55,240.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $15,948.80)
  assertion (result.general_average_tax_rate = (Present content 0.2887))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase77450Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase77450Below_Oracle:
  definition result.general_taxable_base equals $77,449.99
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $24,832.80)
  assertion (result.general_average_tax_rate = (Present content 0.3206))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase77450At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase77450At_Oracle:
  definition result.general_taxable_base equals $77,450.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $24,832.80)
  assertion (result.general_average_tax_rate = (Present content 0.3206))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase77450Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase77450Above_Oracle:
  definition result.general_taxable_base equals $77,450.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $24,832.80)
  assertion (result.general_average_tax_rate = (Present content 0.3206))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket5_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket5_Oracle:
  definition result.general_taxable_base equals $78,450.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $25,282.80)
  assertion (result.general_average_tax_rate = (Present content 0.3223))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase107260Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase107260Below_Oracle:
  definition result.general_taxable_base equals $107,259.99
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $38,247.30)
  assertion (result.general_average_tax_rate = (Present content 0.3566))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase107260At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase107260At_Oracle:
  definition result.general_taxable_base equals $107,260.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $38,247.30)
  assertion (result.general_average_tax_rate = (Present content 0.3566))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase107260Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase107260Above_Oracle:
  definition result.general_taxable_base equals $107,260.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $38,247.30)
  assertion (result.general_average_tax_rate = (Present content 0.3566))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket6_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket6_Oracle:
  definition result.general_taxable_base equals $108,260.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $38,707.30)
  assertion (result.general_average_tax_rate = (Present content 0.3575))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase142960Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase142960Below_Oracle:
  definition result.general_taxable_base equals $142,959.99
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $54,669.30)
  assertion (result.general_average_tax_rate = (Present content 0.3824))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase142960At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase142960At_Oracle:
  definition result.general_taxable_base equals $142,960.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $54,669.30)
  assertion (result.general_average_tax_rate = (Present content 0.3824))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase142960Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase142960Above_Oracle:
  definition result.general_taxable_base equals $142,960.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $54,669.30)
  assertion (result.general_average_tax_rate = (Present content 0.3824))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket7_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket7_Oracle:
  definition result.general_taxable_base equals $143,960.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $55,139.30)
  assertion (result.general_average_tax_rate = (Present content 0.3830))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase208390Below_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase208390Below_Oracle:
  definition result.general_taxable_base equals $208,389.99
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $85,421.40)
  assertion (result.general_average_tax_rate = (Present content 0.4099))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase208390At_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase208390At_Oracle:
  definition result.general_taxable_base equals $208,390.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $85,421.40)
  assertion (result.general_average_tax_rate = (Present content 0.4099))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBase208390Above_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBase208390Above_Oracle:
  definition result.general_taxable_base equals $208,390.01
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $85,421.40)
  assertion (result.general_average_tax_rate = (Present content 0.4099))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralBracket8_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralBracket8_Oracle:
  definition result.general_taxable_base equals $209,390.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $0.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $85,911.40)
  assertion (result.general_average_tax_rate = (Present content 0.4103))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_SavingsBase0Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase0Below_Oracle:
  definition result.savings_taxable_base equals -$0.01
  assertion (result.savings_gross_tax = $0.00)
  assertion (result.savings_average_tax_rate = Absent)

#[test]
declaration scope Test_Alava_08_SavingsBase0At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase0At_Oracle:
  definition result.savings_taxable_base equals $0.00
  assertion (result.savings_gross_tax = $0.00)
  assertion (result.savings_average_tax_rate = Absent)

#[test]
declaration scope Test_Alava_08_SavingsBase0Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase0Above_Oracle:
  definition result.savings_taxable_base equals $0.01
  assertion (result.savings_gross_tax = $0.00)
  assertion (result.savings_average_tax_rate = (Present content 0.0000))

#[test]
declaration scope Test_Alava_08_SavingsBracket1_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket1_Oracle:
  definition result.savings_taxable_base equals $1,000.00
  assertion (result.savings_gross_tax = $190.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1900))

#[test]
declaration scope Test_Alava_08_SavingsBase7500Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase7500Below_Oracle:
  definition result.savings_taxable_base equals $7,499.99
  assertion (result.savings_gross_tax = $1,425.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1900))

#[test]
declaration scope Test_Alava_08_SavingsBase7500At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase7500At_Oracle:
  definition result.savings_taxable_base equals $7,500.00
  assertion (result.savings_gross_tax = $1,425.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1900))

#[test]
declaration scope Test_Alava_08_SavingsBase7500Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase7500Above_Oracle:
  definition result.savings_taxable_base equals $7,500.01
  assertion (result.savings_gross_tax = $1,425.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1900))

#[test]
declaration scope Test_Alava_08_SavingsBracket2_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket2_Oracle:
  definition result.savings_taxable_base equals $8,500.00
  assertion (result.savings_gross_tax = $1,625.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1912))

#[test]
declaration scope Test_Alava_08_SavingsBase15000Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase15000Below_Oracle:
  definition result.savings_taxable_base equals $14,999.99
  assertion (result.savings_gross_tax = $2,925.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1950))

#[test]
declaration scope Test_Alava_08_SavingsBase15000At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase15000At_Oracle:
  definition result.savings_taxable_base equals $15,000.00
  assertion (result.savings_gross_tax = $2,925.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1950))

#[test]
declaration scope Test_Alava_08_SavingsBase15000Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase15000Above_Oracle:
  definition result.savings_taxable_base equals $15,000.01
  assertion (result.savings_gross_tax = $2,925.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1950))

#[test]
declaration scope Test_Alava_08_SavingsBracket3_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket3_Oracle:
  definition result.savings_taxable_base equals $16,000.00
  assertion (result.savings_gross_tax = $3,145.00)
  assertion (result.savings_average_tax_rate = (Present content 0.1966))

#[test]
declaration scope Test_Alava_08_SavingsBase30000Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase30000Below_Oracle:
  definition result.savings_taxable_base equals $29,999.99
  assertion (result.savings_gross_tax = $6,225.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2075))

#[test]
declaration scope Test_Alava_08_SavingsBase30000At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase30000At_Oracle:
  definition result.savings_taxable_base equals $30,000.00
  assertion (result.savings_gross_tax = $6,225.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2075))

#[test]
declaration scope Test_Alava_08_SavingsBase30000Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase30000Above_Oracle:
  definition result.savings_taxable_base equals $30,000.01
  assertion (result.savings_gross_tax = $6,225.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2075))

#[test]
declaration scope Test_Alava_08_SavingsBracket4_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket4_Oracle:
  definition result.savings_taxable_base equals $31,000.00
  assertion (result.savings_gross_tax = $6,465.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2085))

#[test]
declaration scope Test_Alava_08_SavingsBase50000Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase50000Below_Oracle:
  definition result.savings_taxable_base equals $49,999.99
  assertion (result.savings_gross_tax = $11,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2205))

#[test]
declaration scope Test_Alava_08_SavingsBase50000At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase50000At_Oracle:
  definition result.savings_taxable_base equals $50,000.00
  assertion (result.savings_gross_tax = $11,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2205))

#[test]
declaration scope Test_Alava_08_SavingsBase50000Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase50000Above_Oracle:
  definition result.savings_taxable_base equals $50,000.01
  assertion (result.savings_gross_tax = $11,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2205))

#[test]
declaration scope Test_Alava_08_SavingsBracket5_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket5_Oracle:
  definition result.savings_taxable_base equals $51,000.00
  assertion (result.savings_gross_tax = $11,280.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2212))

#[test]
declaration scope Test_Alava_08_SavingsBase90000Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase90000Below_Oracle:
  definition result.savings_taxable_base equals $89,999.99
  assertion (result.savings_gross_tax = $21,225.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2358))

#[test]
declaration scope Test_Alava_08_SavingsBase90000At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase90000At_Oracle:
  definition result.savings_taxable_base equals $90,000.00
  assertion (result.savings_gross_tax = $21,225.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2358))

#[test]
declaration scope Test_Alava_08_SavingsBase90000Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase90000Above_Oracle:
  definition result.savings_taxable_base equals $90,000.01
  assertion (result.savings_gross_tax = $21,225.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2358))

#[test]
declaration scope Test_Alava_08_SavingsBracket6_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket6_Oracle:
  definition result.savings_taxable_base equals $91,000.00
  assertion (result.savings_gross_tax = $21,485.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2361))

#[test]
declaration scope Test_Alava_08_SavingsBase120000Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase120000Below_Oracle:
  definition result.savings_taxable_base equals $119,999.99
  assertion (result.savings_gross_tax = $29,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2419))

#[test]
declaration scope Test_Alava_08_SavingsBase120000At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase120000At_Oracle:
  definition result.savings_taxable_base equals $120,000.00
  assertion (result.savings_gross_tax = $29,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2419))

#[test]
declaration scope Test_Alava_08_SavingsBase120000Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase120000Above_Oracle:
  definition result.savings_taxable_base equals $120,000.01
  assertion (result.savings_gross_tax = $29,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2419))

#[test]
declaration scope Test_Alava_08_SavingsBracket7_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket7_Oracle:
  definition result.savings_taxable_base equals $121,000.00
  assertion (result.savings_gross_tax = $29,290.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2421))

#[test]
declaration scope Test_Alava_08_SavingsBase240000Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase240000Below_Oracle:
  definition result.savings_taxable_base equals $239,999.99
  assertion (result.savings_gross_tax = $60,825.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2534))

#[test]
declaration scope Test_Alava_08_SavingsBase240000At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase240000At_Oracle:
  definition result.savings_taxable_base equals $240,000.00
  assertion (result.savings_gross_tax = $60,825.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2534))

#[test]
declaration scope Test_Alava_08_SavingsBase240000Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase240000Above_Oracle:
  definition result.savings_taxable_base equals $240,000.01
  assertion (result.savings_gross_tax = $60,825.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2534))

#[test]
declaration scope Test_Alava_08_SavingsBracket8_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket8_Oracle:
  definition result.savings_taxable_base equals $241,000.00
  assertion (result.savings_gross_tax = $61,095.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2535))

#[test]
declaration scope Test_Alava_08_SavingsBase300000Below_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase300000Below_Oracle:
  definition result.savings_taxable_base equals $299,999.99
  assertion (result.savings_gross_tax = $77,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2568))

#[test]
declaration scope Test_Alava_08_SavingsBase300000At_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase300000At_Oracle:
  definition result.savings_taxable_base equals $300,000.00
  assertion (result.savings_gross_tax = $77,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2568))

#[test]
declaration scope Test_Alava_08_SavingsBase300000Above_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBase300000Above_Oracle:
  definition result.savings_taxable_base equals $300,000.01
  assertion (result.savings_gross_tax = $77,025.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2567))

#[test]
declaration scope Test_Alava_08_SavingsBracket9_Oracle:
  result scope Alava_scale.AlavaSavingsScale

scope Test_Alava_08_SavingsBracket9_Oracle:
  definition result.savings_taxable_base equals $301,000.00
  assertion (result.savings_gross_tax = $77,305.00)
  assertion (result.savings_average_tax_rate = (Present content 0.2568))

# (0.2867 − 0.24) × (12000 − 1500 − 500) = 467.
#[test]
declaration scope Test_Alava_08_GeneralActivity_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralActivity_Oracle:
  definition result.general_taxable_base equals $54,240.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $12,000.00
  definition result.business_losses_already_deducted equals $1,500.00
  definition result.business_loss_offset equals $500.00
  assertion (result.general_gross_tax = $15,548.80)
  assertion (result.general_average_tax_rate = (Present content 0.2867))
  assertion (result.business_tax_reduction = $467.00)

#[test]
declaration scope Test_Alava_08_GeneralNoGainsLeft_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralNoGainsLeft_Oracle:
  definition result.general_taxable_base equals $54,240.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $1,200.00
  definition result.business_losses_already_deducted equals $800.00
  definition result.business_loss_offset equals $600.00
  assertion (result.general_gross_tax = $15,548.80)
  assertion (result.general_average_tax_rate = (Present content 0.2867))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralEqualRates_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralEqualRates_Oracle:
  definition result.general_taxable_base equals $36,160.00
  definition result.corporate_tax_rate equals 0.255
  definition result.business_gains_in_positive_net_income equals $10,000.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $9,220.80)
  assertion (result.general_average_tax_rate = (Present content 0.2550))
  assertion (result.business_tax_reduction = $0.00)

#[test]
declaration scope Test_Alava_08_GeneralLowerRate_Oracle:
  result scope Alava_scale.AlavaGeneralScale

scope Test_Alava_08_GeneralLowerRate_Oracle:
  definition result.general_taxable_base equals $18,080.00
  definition result.corporate_tax_rate equals 0.24
  definition result.business_gains_in_positive_net_income equals $10,000.00
  definition result.business_losses_already_deducted equals $0.00
  definition result.business_loss_offset equals $0.00
  assertion (result.general_gross_tax = $4,158.40)
  assertion (result.general_average_tax_rate = (Present content 0.2300))
  assertion (result.business_tax_reduction = $0.00)
```
