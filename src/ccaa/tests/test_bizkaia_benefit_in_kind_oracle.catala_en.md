> Using Bizkaia_benefit_in_kind
> Using Fiscal_types

# Tests (Oracle) — W2-BI-11 Valoración de rentas en especie

Casos calculados desde los arts. 58 y 60 de la Norma Foral 13/2013 fijada en `sources/ccaa/2026/bizkaia/NF-13-2013.md`.

```catala
#[test]
declaration scope Test_Bizkaia_W2BInd_General_Cost_Floor:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_General_Cost_Floor:
  # Art. 60.1: el valor normal de mercado no puede ser inferior al coste para el pagador.
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $900.00
  definition result.cost_for_the_payer equals $1,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $1,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_General_Market_Floor:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_General_Market_Floor:
  # Art. 60.1: el valor normal de mercado no puede ser inferior al coste para el pagador.
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $1,000.00
  definition result.cost_for_the_payer equals $900.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $1,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Housing_8_Percent_Uminus:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Housing_8_Percent_Uminus:
  # Art. 60.2.a): vivienda propiedad del pagador, 8 % del valor patrimonial.
  definition result.kind equals HousingProvidedByPayer
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $9,999.99
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $800.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Housing_8_Percent_U:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Housing_8_Percent_U:
  # Art. 60.2.a): vivienda propiedad del pagador, 8 % del valor patrimonial.
  definition result.kind equals HousingProvidedByPayer
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $10,000.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $800.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Housing_8_Percent_Uplus:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Housing_8_Percent_Uplus:
  # Art. 60.2.a): vivienda propiedad del pagador, 8 % del valor patrimonial.
  definition result.kind equals HousingProvidedByPayer
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $10,000.01
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $800.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Housing_10_Percent_Cap:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Housing_10_Percent_Cap:
  # Art. 60.2.a): límite del 10 % de los restantes rendimientos íntegros.
  definition result.kind equals HousingProvidedByPayer
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $20,000.00
  definition result.other_gross_employment_income equals $5,000.00
  definition result.employee_lives_in_the_same_property equals true
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $500.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Housing_NotOwned_Cost_And_Floor:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Housing_NotOwned_Cost_And_Floor:
  # Art. 60.2.a): coste de vivienda no propia, con suelo del cálculo de vivienda propia; consumos se suman.
  definition result.kind equals HousingNotOwnedByPayer
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $10,000.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $900.00
  definition result.housing_consumption_costs equals $100.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $1,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Vehicle_20_Percent:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Vehicle_20_Percent:
  # Art. 60.2.b): 20 % anual; reducción del 30 % si eléctrico y estimación del 50 % para uso particular y laboral.
  definition result.kind equals VehicleForUse
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $2,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Vehicle_Electric_30_Percent_Reduction:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Vehicle_Electric_30_Percent_Reduction:
  # Art. 60.2.b): 20 % anual; reducción del 30 % si eléctrico y estimación del 50 % para uso particular y laboral.
  definition result.kind equals VehicleForUse
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals true
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $1,400.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Vehicle_Mixed_Use_50_Percent:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Vehicle_Mixed_Use_50_Percent:
  # Art. 60.2.b): 20 % anual; reducción del 30 % si eléctrico y estimación del 50 % para uso particular y laboral.
  definition result.kind equals VehicleForUse
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals true
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $1,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Vehicle_Electric_Mixed:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Vehicle_Electric_Mixed:
  # Art. 60.2.b): 20 % anual; reducción del 30 % si eléctrico y estimación del 50 % para uso particular y laboral.
  definition result.kind equals VehicleForUse
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals true
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals true
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $700.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Vehicle_Delivery_At_Cost:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Vehicle_Delivery_At_Cost:
  # Art. 60.2.b): entrega valorada al coste de adquisición.
  definition result.kind equals VehicleDelivered
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $10,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Loan_5_Percent:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Loan_5_Percent:
  # Art. 60.2.c): diferencia entre interés legal calculado sobre el principal e interés pagado, con suelo cero.
  definition result.kind equals BelowLegalInterestLoan
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $10,000.00
  definition result.loan_paid_interest equals $300.00
  definition result.legal_interest_rate equals 0.05
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $200.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Loan_Floor_Zero:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Loan_Floor_Zero:
  # Art. 60.2.c): diferencia entre interés legal calculado sobre el principal e interés pagado, con suelo cero.
  definition result.kind equals BelowLegalInterestLoan
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $10,000.00
  definition result.loan_paid_interest equals $500.00
  definition result.legal_interest_rate equals 0.05
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $0.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Discount_1000_Allowed:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Discount_1000_Allowed:
  # Art. 60.2, párrafos 8.º y 9.º: descuentos ordinarios computables con límites del 15 % y 1.000 euros anuales.
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $10,000.00
  definition result.ordinary_discounts equals $1,000.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $9,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Discount_1000_01_Above_Limit:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Discount_1000_01_Above_Limit:
  # Art. 60.2, párrafos 8.º y 9.º: descuentos ordinarios computables con límites del 15 % y 1.000 euros anuales.
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $10,000.00
  definition result.ordinary_discounts equals $1,000.01
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $9,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Discount_15_Percent_Limit:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Discount_15_Percent_Limit:
  # Art. 60.2, párrafos 8.º y 9.º: descuentos ordinarios computables con límites del 15 % y 1.000 euros anuales.
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $10,000.00
  definition result.ordinary_discounts equals $1,500.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $9,000.00

#[test]
declaration scope Test_Bizkaia_W2BInd_Unpassed_Withholding_Adds:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Unpassed_Withholding_Adds:
  # Art. 60.5: se adiciona el ingreso a cuenta no repercutido.
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $100.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $20.00
  assertion result.benefit_in_kind_value = $120.00

#[test]
declaration scope Test_Bizkaia_W2BI11_Discount_Zero:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BI11_Discount_Zero:
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $10,000.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $10,000.00

#[test]
declaration scope Test_Bizkaia_W2BI11_Discount_999_99:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BI11_Discount_999_99:
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $10,000.00
  definition result.ordinary_discounts equals $999.99
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $9,000.01

#[test]
declaration scope Test_Bizkaia_W2BI11_Discount_1000_00:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BI11_Discount_1000_00:
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $10,000.00
  definition result.ordinary_discounts equals $1,000.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $9,000.00

#[test]
declaration scope Test_Bizkaia_W2BI11_Discount_1000_01:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BI11_Discount_1000_01:
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $0.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $10,000.00
  definition result.ordinary_discounts equals $1,000.01
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $9,000.00

#[test]
declaration scope Test_Bizkaia_W2BI11_Estimated_Income_5_Percent:
  output result scope Bizkaia_benefit_in_kind.BizkaiaEstimatedIncomeValuation

scope Test_Bizkaia_W2BI11_Estimated_Income_5_Percent:
  definition result.normal_market_value equals $0.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.property_value_for_property_tax equals $20,000.00
  definition result.family_transfer_to_close_relatives equals false
  assertion result.estimated_income_value = $1,000.00

#[test]
declaration scope Test_Bizkaia_W2BI11_Estimated_Income_Family_Exception:
  output result scope Bizkaia_benefit_in_kind.BizkaiaEstimatedIncomeValuation

scope Test_Bizkaia_W2BI11_Estimated_Income_Family_Exception:
  definition result.normal_market_value equals $0.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.property_value_for_property_tax equals $20,000.00
  definition result.family_transfer_to_close_relatives equals true
  assertion result.estimated_income_value = $0.00
#[test]
declaration scope Test_Bizkaia_W2BI11_Negative_Withholding_Input:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BI11_Negative_Withholding_Input:
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $100.00
  definition result.cost_for_the_payer equals $100.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals -$1.00
  assertion result.benefit_in_kind_value = $99.00
```

```catala
#[test]
declaration scope Test_BI11_Discount_And_Withholding_Round_Once:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation
scope Test_BI11_Discount_And_Withholding_Round_Once:
  definition result.kind equals OtherBenefitInKind
  definition result.normal_market_value equals $0.05
  definition result.cost_for_the_payer equals $0.05
  definition result.property_tax_value equals $0
  definition result.other_gross_employment_income equals $0
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0
  definition result.housing_consumption_costs equals $0
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0
  definition result.loan_paid_interest equals $0
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals true
  definition result.price_offered_to_the_public equals $0.05
  definition result.ordinary_discounts equals $0
  definition result.withholding_payment_not_passed_on equals $0.01
  assertion result.benefit_in_kind_value = $0.06
```

```catala
#[test]
declaration scope Test_BI11_Vehicle_Compound_Fractional_Cents_Oracle:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_BI11_Vehicle_Compound_Fractional_Cents_Oracle:
  # Art. 60.2.b): coste × porcentaje anual × meses / 12 × 50 % para uso particular y laboral;
  # conservar la precisión decimal y redondear el resultado final una sola vez.
  definition result.kind equals VehicleForUse
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.prior_vehicle_use_valuation equals $0.00
  definition result.months_of_use_for_particular_purposes equals 7
  definition result.particular_and_business_use equals true
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $583.33

#[test]
declaration scope Test_Bizkaia_W2BInd_Vehicle_Use_Then_Delivery_Accounts_For_Prior_Use_Oracle:
  output result scope Bizkaia_benefit_in_kind.BizkaiaBenefitInKindValuation

scope Test_Bizkaia_W2BInd_Vehicle_Use_Then_Delivery_Accounts_For_Prior_Use_Oracle:
  # Art. 60.2.b), párrafo cuarto: la entrega tiene en cuenta la valoración acumulada del uso previo.
  definition result.kind equals VehicleDelivered
  definition result.normal_market_value equals $0.00
  definition result.cost_for_the_payer equals $10,000.00
  definition result.property_tax_value equals $0.00
  definition result.other_gross_employment_income equals $0.00
  definition result.employee_lives_in_the_same_property equals false
  definition result.housing_cost_for_the_payer equals $0.00
  definition result.housing_consumption_costs equals $0.00
  definition result.electric_or_fuel_cell_vehicle equals false
  definition result.months_of_use_for_particular_purposes equals 12
  definition result.prior_vehicle_use_valuation equals $2,000.00
  definition result.particular_and_business_use equals false
  definition result.loan_principal equals $0.00
  definition result.loan_paid_interest equals $0.00
  definition result.legal_interest_rate equals 0.0
  definition result.payer_sells_the_benefit_as_its_usual_activity equals false
  definition result.price_offered_to_the_public equals $0.00
  definition result.ordinary_discounts equals $0.00
  definition result.withholding_payment_not_passed_on equals $0.00
  assertion result.benefit_in_kind_value = $8,000.00

```
