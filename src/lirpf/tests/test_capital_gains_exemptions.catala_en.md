> Using Capital_gains_exemptions

# Tests de frontera — arts. 38 y 39 LIRPF, DT 9.ª LIRPF y arts. 41-42 RIRPF

Cada umbral del texto legal lleva sus cuatro puntos de frontera (`0`, `u - 0.01`, `u`, `u + 0.01`). Los umbrales modelados son $240,000.00 (art. 38.3 LIRPF y art. 42.4 RIRPF) y $400,000.00 (DT 9.ª LIRPF, regla 1.ª, letras c, d y e), más el límite inferior $0.

## Reinversión en vivienda habitual (art. 38.1 LIRPF y art. 41 RIRPF)

```catala
#[test]
declaration scope Test_PrimaryResidence_Full_Reinvestment:
  output result scope Capital_gains_exemptions.PrimaryResidenceReinvestment

scope Test_PrimaryResidence_Full_Reinvestment:
  definition result.transmission_value equals $300,000.00
  definition result.third_party_financing_used equals false
  definition result.outstanding_loan_principal equals $0
  definition result.capital_gain equals $100,000.00
  definition result.reinvested_amount equals $300,000.00
  definition result.new_home_is_primary_residence equals true
  definition result.reinvestment_within_two_years equals true
  assertion result.total_amount_obtained = $300,000.00
  assertion result.exempt_capital_gain = $100,000.00

#[test]
declaration scope Test_PrimaryResidence_Outstanding_Loan:
  output result scope Capital_gains_exemptions.PrimaryResidenceReinvestment

scope Test_PrimaryResidence_Outstanding_Loan:
  definition result.transmission_value equals $300,000.00
  definition result.third_party_financing_used equals true
  definition result.outstanding_loan_principal equals $50,000.00
  definition result.capital_gain equals $100,000.00
  definition result.reinvested_amount equals $250,000.00
  definition result.new_home_is_primary_residence equals true
  definition result.reinvestment_within_two_years equals true
  assertion result.total_amount_obtained = $250,000.00
  assertion result.exempt_capital_gain = $100,000.00

#[test]
declaration scope Test_PrimaryResidence_Partial_Reinvestment:
  output result scope Capital_gains_exemptions.PrimaryResidenceReinvestment

scope Test_PrimaryResidence_Partial_Reinvestment:
  definition result.transmission_value equals $300,000.00
  definition result.third_party_financing_used equals false
  definition result.outstanding_loan_principal equals $0
  definition result.capital_gain equals $100,000.00
  definition result.reinvested_amount equals $150,000.00
  definition result.new_home_is_primary_residence equals true
  definition result.reinvestment_within_two_years equals true
  assertion result.exempt_capital_gain = $50,000.00

#[test]
declaration scope Test_PrimaryResidence_No_Reinvestment_Zero:
  output result scope Capital_gains_exemptions.PrimaryResidenceReinvestment

scope Test_PrimaryResidence_No_Reinvestment_Zero:
  definition result.transmission_value equals $300,000.00
  definition result.third_party_financing_used equals false
  definition result.outstanding_loan_principal equals $0
  definition result.capital_gain equals $100,000.00
  definition result.reinvested_amount equals $0
  definition result.new_home_is_primary_residence equals true
  definition result.reinvestment_within_two_years equals true
  assertion result.exempt_capital_gain = $0

# Frontera inferior del umbral `$0`: la exención del art. 38.1 ya opera con un
# céntimo de ganancia y lo excluye íntegro.
#[test]
declaration scope Test_PrimaryResidence_One_Cent:
  output result scope Capital_gains_exemptions.PrimaryResidenceReinvestment

scope Test_PrimaryResidence_One_Cent:
  definition result.transmission_value equals $0.01
  definition result.third_party_financing_used equals false
  definition result.outstanding_loan_principal equals $0
  definition result.capital_gain equals $0.01
  definition result.reinvested_amount equals $0.01
  definition result.new_home_is_primary_residence equals true
  definition result.reinvestment_within_two_years equals true
  assertion result.exempt_capital_gain = $0.01

#[test]
declaration scope Test_PrimaryResidence_Not_Primary_Residence:
  output result scope Capital_gains_exemptions.PrimaryResidenceReinvestment

scope Test_PrimaryResidence_Not_Primary_Residence:
  definition result.transmission_value equals $300,000.00
  definition result.third_party_financing_used equals false
  definition result.outstanding_loan_principal equals $0
  definition result.capital_gain equals $100,000.00
  definition result.reinvested_amount equals $300,000.00
  definition result.new_home_is_primary_residence equals false
  definition result.reinvestment_within_two_years equals true
  assertion result.exempt_capital_gain = $0

#[test]
declaration scope Test_PrimaryResidence_Out_Of_Two_Years:
  output result scope Capital_gains_exemptions.PrimaryResidenceReinvestment

scope Test_PrimaryResidence_Out_Of_Two_Years:
  definition result.transmission_value equals $300,000.00
  definition result.third_party_financing_used equals false
  definition result.outstanding_loan_principal equals $0
  definition result.capital_gain equals $100,000.00
  definition result.reinvested_amount equals $300,000.00
  definition result.new_home_is_primary_residence equals true
  definition result.reinvestment_within_two_years equals false
  assertion result.exempt_capital_gain = $0
```

## Reinversión en entidades de nueva o reciente creación (art. 38.2 LIRPF)

```catala
#[test]
declaration scope Test_Startup_Full_Reinvestment:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Full_Reinvestment:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $20,000.00
  definition result.homogeneous_securities_acquired equals false
  definition result.retained_homogeneous_securities_capital_gain equals $0
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.eligible_capital_gain = $20,000.00
  assertion result.exempt_capital_gain = $20,000.00

#[test]
declaration scope Test_Startup_Partial_Reinvestment:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Partial_Reinvestment:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $10,000.00
  definition result.homogeneous_securities_acquired equals false
  definition result.retained_homogeneous_securities_capital_gain equals $0
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.exempt_capital_gain = $10,000.00

#[test]
declaration scope Test_Startup_No_Reinvestment_Zero:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_No_Reinvestment_Zero:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $0
  definition result.homogeneous_securities_acquired equals false
  definition result.retained_homogeneous_securities_capital_gain equals $0
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.exempt_capital_gain = $0

#[test]
declaration scope Test_Startup_Homogeneous_Securities:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Homogeneous_Securities:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $20,000.00
  definition result.homogeneous_securities_acquired equals true
  definition result.retained_homogeneous_securities_capital_gain equals $5,000.00
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.eligible_capital_gain = $15,000.00
  assertion result.exempt_capital_gain = $15,000.00

#[test]
declaration scope Test_Startup_Homogeneous_And_Partial:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Homogeneous_And_Partial:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $10,000.00
  definition result.homogeneous_securities_acquired equals true
  definition result.retained_homogeneous_securities_capital_gain equals $5,000.00
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.exempt_capital_gain = $7,500.00


# Art. 38.2, letra a): frontera del suelo en $0 de la ganancia elegible. El
# umbral es «valores homogéneos retenidos = ganancia» y se prueban los cuatro
# puntos (0, u - 0.01, u, u + 0.01).

#[test]
declaration scope Test_Startup_Homogeneous_Retained_Equals_Gain:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Homogeneous_Retained_Equals_Gain:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $20,000.00
  definition result.homogeneous_securities_acquired equals true
  definition result.retained_homogeneous_securities_capital_gain equals $20,000.00
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.eligible_capital_gain = $0.00
  assertion result.exempt_capital_gain = $0.00

#[test]
declaration scope Test_Startup_Homogeneous_Retained_Gain_Minus_0_01:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Homogeneous_Retained_Gain_Minus_0_01:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $20,000.00
  definition result.homogeneous_securities_acquired equals true
  definition result.retained_homogeneous_securities_capital_gain equals $19,999.99
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.eligible_capital_gain = $0.01
  assertion result.exempt_capital_gain = $0.01

#[test]
declaration scope Test_Startup_Homogeneous_Retained_Gain_Plus_0_01:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Homogeneous_Retained_Gain_Plus_0_01:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $20,000.00
  definition result.homogeneous_securities_acquired equals true
  definition result.retained_homogeneous_securities_capital_gain equals $20,000.01
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.eligible_capital_gain = $0.00
  assertion result.exempt_capital_gain = $0.00


# Contraejemplo mínimo del fuzzing de la Wave Gate 3: ganancia cero con un euro
# retenido en valores homogéneos. La exclusión no puede dar una exención
# negativa (antes devolvía -$1.00).

#[test]
declaration scope Test_Startup_Homogeneous_Zero_Gain_One_Euro_Retained:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Homogeneous_Zero_Gain_One_Euro_Retained:
  definition result.capital_gain equals $0.00
  definition result.total_amount_obtained equals $0.00
  definition result.reinvested_amount equals $0.00
  definition result.homogeneous_securities_acquired equals true
  definition result.retained_homogeneous_securities_capital_gain equals $1.00
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals true
  assertion result.eligible_capital_gain = $0.00
  assertion result.exempt_capital_gain = $0.00

#[test]
declaration scope Test_Startup_Related_Party:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Related_Party:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $20,000.00
  definition result.homogeneous_securities_acquired equals false
  definition result.retained_homogeneous_securities_capital_gain equals $0
  definition result.transmitted_to_related_party equals true
  definition result.reinvestment_within_one_year equals true
  assertion result.exempt_capital_gain = $0

#[test]
declaration scope Test_Startup_Out_Of_One_Year:
  output result scope Capital_gains_exemptions.StartupReinvestmentExemption

scope Test_Startup_Out_Of_One_Year:
  definition result.capital_gain equals $20,000.00
  definition result.total_amount_obtained equals $20,000.00
  definition result.reinvested_amount equals $20,000.00
  definition result.homogeneous_securities_acquired equals false
  definition result.retained_homogeneous_securities_capital_gain equals $0
  definition result.transmitted_to_related_party equals false
  definition result.reinvestment_within_one_year equals false
  assertion result.exempt_capital_gain = $0
```

## Reinversión en renta vitalicia (art. 38.3 LIRPF y art. 42 RIRPF)

Fronteras del límite de 240.000 euros con una ganancia y un importe total obtenido iguales al límite, de modo que la exclusión coincide con el importe elegible reinvertido.

```catala
#[test]
declaration scope Test_Over65_Annuity_Zero:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Zero:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $0
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.exempt_capital_gain = $0

#[test]
declaration scope Test_Over65_Annuity_239999_99:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_239999_99:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $239,999.99
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.available_reinvestment_amount = $240,000.00
  assertion result.exempt_capital_gain = $239,999.99

#[test]
declaration scope Test_Over65_Annuity_240000_00:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_240000_00:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.00
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.exempt_capital_gain = $240,000.00

#[test]
declaration scope Test_Over65_Annuity_240000_01:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_240000_01:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.01
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.eligible_reinvested_amount = $240,000.00
  assertion result.exempt_capital_gain = $240,000.00

#[test]
declaration scope Test_Over65_Annuity_Previous_Reinvestments:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Previous_Reinvestments:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.01
  definition result.previous_reinvested_amount equals $200,000.00
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.available_reinvestment_amount = $40,000.00
  assertion result.exempt_capital_gain = $40,000.00

#[test]
declaration scope Test_Over65_Annuity_Previous_Reinvestments_Exhaust:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Previous_Reinvestments_Exhaust:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $100,000.00
  definition result.previous_reinvested_amount equals $300,000.00
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.available_reinvestment_amount = $0
  assertion result.exempt_capital_gain = $0

#[test]
declaration scope Test_Over65_Annuity_Partial:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Partial:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $100,000.00
  definition result.total_amount_obtained equals $300,000.00
  definition result.reinvested_amount equals $150,000.00
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.exempt_capital_gain = $50,000.00

# Frontera inferior de la edad del art. 38.3 y del art. 42.1 RIRPF, «contribuyentes
# mayores de 65 años»: con 64 años cumplidos a la fecha de la transmisión no hay
# exención (ADR 003 §1.1 y §1.3). El test fija además el contrato de `taxpayer_age`
# de la divergencia D-1: la edad se mide a la fecha de la transmisión.
#[test]
declaration scope Test_Over65_Annuity_Age_64:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

#[test]
declaration scope Test_Over65_Annuity_Age_65:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Age_64:
  definition result.taxpayer_age equals 64
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.00
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.exempt_capital_gain = $0

scope Test_Over65_Annuity_Age_65:
  definition result.taxpayer_age equals 65
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.00
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.exempt_capital_gain = $240,000.00

#[test]
declaration scope Test_Over65_Annuity_Age_66:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Age_66:
  definition result.taxpayer_age equals 66
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.00
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals false
  assertion result.exempt_capital_gain = $240,000.00

#[test]
declaration scope Test_Over65_Annuity_Unmet_Conditions:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Unmet_Conditions:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.00
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals false
  definition result.annuity_rights_advanced equals false
  assertion result.exempt_capital_gain = $0

#[test]
declaration scope Test_Over65_Annuity_Rights_Advanced:
  output result scope Capital_gains_exemptions.Over65AnnuityReinvestment

scope Test_Over65_Annuity_Rights_Advanced:
  definition result.taxpayer_age equals 70
  definition result.capital_gain equals $240,000.00
  definition result.total_amount_obtained equals $240,000.00
  definition result.reinvested_amount equals $240,000.00
  definition result.previous_reinvested_amount equals $0
  definition result.annuity_conditions_met equals true
  definition result.annuity_rights_advanced equals true
  assertion result.exempt_capital_gain = $0
```

## Coeficientes de abatimiento de la DT 9.ª (art. 38.3 y DT 9.ª LIRPF)

```catala
#[test]
declaration scope Test_DT9_Zero_Gain:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Zero_Gain:
  definition result.transmission_value equals $400,000.00
  definition result.pre_2006_gain equals $0
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.applied_abatement_percentage = 33.33%
  assertion result.abatement_amount = $0
  assertion result.taxable_pre_2006_gain = $0

#[test]
declaration scope Test_DT9_Accumulated_Below_Limit:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Accumulated_Below_Limit:
  definition result.transmission_value equals $99,999.99
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $300,000.00
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.protected_transmission_value = $99,999.99
  assertion result.abatement_amount = $9,999.00
  assertion result.taxable_pre_2006_gain = $20,001.00

#[test]
declaration scope Test_DT9_Accumulated_At_Limit:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Accumulated_At_Limit:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $300,000.00
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.protected_transmission_value = $100,000.00
  assertion result.abatement_amount = $9,999.00
  assertion result.taxable_pre_2006_gain = $20,001.00

#[test]
declaration scope Test_DT9_Accumulated_Over_Limit:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Accumulated_Over_Limit:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $300,000.01
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.protected_transmission_value = $99,999.99
  assertion result.abatement_amount = $9,999.00

#[test]
declaration scope Test_DT9_Accumulated_Over_Limit_By_Cent:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

# Letra d) de la regla 1.ª de la DT 9.ª: la suma de 399.999,99 euros de la letra b)
# y 1,00 euro de valor de transmisión da 400.000,99, superior a 400.000, de modo que
# solo queda protegido lo que resta hasta el límite: 0,01 euros. La ganancia previa
# a 2006 se protege en la misma proporción (1,00 * 0,01 / 1,00 = 0,01).
scope Test_DT9_Accumulated_Over_Limit_By_Cent:
  definition result.transmission_value equals $1.00
  definition result.pre_2006_gain equals $1.00
  definition result.previous_transmissions_value_from_2015 equals $399,999.99
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.protected_transmission_value = $0.01
  assertion result.abatement_amount = $0.00
  assertion result.taxable_pre_2006_gain = $1.00

#[test]
declaration scope Test_DT9_Prior_Transmissions_Over_Limit_By_Cent:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

# Letra e) de la regla 1.ª de la DT 9.ª: con transmisiones anteriores desde 2015 por
# 400.000,01 euros el límite ya está agotado y no hay reducción alguna.
scope Test_DT9_Prior_Transmissions_Over_Limit_By_Cent:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $400,000.01
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.protected_transmission_value = $0
  assertion result.abatement_amount = $0
  assertion result.taxable_pre_2006_gain = $30,000.00

#[test]
declaration scope Test_DT9_Prior_Transmissions_At_Limit:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Prior_Transmissions_At_Limit:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $400,000.00
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.protected_transmission_value = $0
  assertion result.abatement_amount = $0
  assertion result.taxable_pre_2006_gain = $30,000.00

#[test]
declaration scope Test_DT9_Prior_Transmissions_Over_Limit:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Prior_Transmissions_Over_Limit:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $500,000.00
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals RealEstate
  assertion result.protected_transmission_value = $0
  assertion result.abatement_amount = $0
  assertion result.taxable_pre_2006_gain = $30,000.00

#[test]
declaration scope Test_DT9_RealEstate_Eleven_Years:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_RealEstate_Eleven_Years:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $100,000.00
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 11
  definition result.asset_type equals RealEstate
  assertion result.applied_abatement_percentage = 100%
  assertion result.abatement_amount = $100,000.00
  assertion result.taxable_pre_2006_gain = $0

#[test]
declaration scope Test_DT9_RealEstate_Ten_Years:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_RealEstate_Ten_Years:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $100,000.00
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 10
  definition result.asset_type equals RealEstate
  assertion result.applied_abatement_percentage = 88.88%
  assertion result.abatement_amount = $88,880.00
  assertion result.taxable_pre_2006_gain = $11,120.00

#[test]
declaration scope Test_DT9_Two_Years:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Two_Years:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 2
  definition result.asset_type equals OtherAssets
  assertion result.applied_abatement_percentage = 0%
  assertion result.abatement_amount = $0
  assertion result.taxable_pre_2006_gain = $30,000.00

#[test]
declaration scope Test_DT9_Listed_Shares_Six_Years:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Listed_Shares_Six_Years:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 6
  definition result.asset_type equals ListedShares
  assertion result.applied_abatement_percentage = 100%
  assertion result.abatement_amount = $30,000.00

#[test]
declaration scope Test_DT9_Listed_Shares_Five_Years:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Listed_Shares_Five_Years:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 5
  definition result.asset_type equals ListedShares
  assertion result.applied_abatement_percentage = 75%
  assertion result.abatement_amount = $22,500.00
  assertion result.taxable_pre_2006_gain = $7,500.00

#[test]
declaration scope Test_DT9_Other_Assets_Eight_Years:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Other_Assets_Eight_Years:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 8
  definition result.asset_type equals OtherAssets
  assertion result.applied_abatement_percentage = 85.68%
  assertion result.abatement_amount = $25,704.00
  assertion result.taxable_pre_2006_gain = $4,296.00

#[test]
declaration scope Test_DT9_Other_Assets_Nine_Years:
  output result scope Capital_gains_exemptions.AbatementCoefficientsDT9

scope Test_DT9_Other_Assets_Nine_Years:
  definition result.transmission_value equals $100,000.00
  definition result.pre_2006_gain equals $30,000.00
  definition result.previous_transmissions_value_from_2015 equals $0
  definition result.years_of_prior_holding equals 9
  definition result.asset_type equals OtherAssets
  assertion result.applied_abatement_percentage = 100%
  assertion result.abatement_amount = $30,000.00
```

## Ganancias patrimoniales no justificadas (art. 39 LIRPF)

```catala
#[test]
declaration scope Test_Unjustified_Gain_Zero:
  output result scope Capital_gains_exemptions.UnjustifiedCapitalGain

scope Test_Unjustified_Gain_Zero:
  definition result.assets_or_rights_value equals $0
  definition result.nonexistent_liabilities_amount equals $0
  definition result.title_proven_before_prescription_period equals false
  assertion result.unjustified_capital_gain = $0

#[test]
declaration scope Test_Unjustified_Gain_Assets:
  output result scope Capital_gains_exemptions.UnjustifiedCapitalGain

scope Test_Unjustified_Gain_Assets:
  definition result.assets_or_rights_value equals $50,000.00
  definition result.nonexistent_liabilities_amount equals $0
  definition result.title_proven_before_prescription_period equals false
  assertion result.unjustified_capital_gain = $50,000.00

#[test]
declaration scope Test_Unjustified_Gain_Liabilities:
  output result scope Capital_gains_exemptions.UnjustifiedCapitalGain

scope Test_Unjustified_Gain_Liabilities:
  definition result.assets_or_rights_value equals $0
  definition result.nonexistent_liabilities_amount equals $12,000.00
  definition result.title_proven_before_prescription_period equals false
  assertion result.unjustified_capital_gain = $12,000.00

#[test]
declaration scope Test_Unjustified_Gain_Proven_Title:
  output result scope Capital_gains_exemptions.UnjustifiedCapitalGain

scope Test_Unjustified_Gain_Proven_Title:
  definition result.assets_or_rights_value equals $50,000.00
  definition result.nonexistent_liabilities_amount equals $0
  definition result.title_proven_before_prescription_period equals true
  assertion result.unjustified_capital_gain = $0
```
