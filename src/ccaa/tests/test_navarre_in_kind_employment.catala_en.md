> Using Navarre_in_kind_employment

# Tests Coder — W2-NA-07

```catala
#[test]
declaration scope Test_W2NA07_Transport_149999:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Transport_149999:
  # Art. 15.3.c), frontera de 1.500 euros anuales.
  definition result.transport_card_amount equals $1,499.99
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,499.99
```

```catala
#[test]
declaration scope Test_W2NA07_Transport_150000:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Transport_150000:
  # Art. 15.3.c), frontera de 1.500 euros anuales.
  definition result.transport_card_amount equals $1,500.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA07_Transport_150001:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Transport_150001:
  # Art. 15.3.c), frontera de 1.500 euros anuales.
  definition result.transport_card_amount equals $1,500.01
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA07_Health_49999:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Health_49999:
  # Art. 15.3.d), límite ordinario de 500 euros por beneficiario.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $499.99
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $499.99
```

```catala
#[test]
declaration scope Test_W2NA07_Health_50000:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Health_50000:
  # Art. 15.3.d), límite ordinario de 500 euros por beneficiario.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $500.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $500.00
```

```catala
#[test]
declaration scope Test_W2NA07_Health_50001:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Health_50001:
  # Art. 15.3.d), límite ordinario de 500 euros por beneficiario.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $500.01
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $500.00
```

```catala
#[test]
declaration scope Test_W2NA07_Health_Disability_149999:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Health_Disability_149999:
  # Art. 15.3.d), límite de 1.500 euros con discapacidad.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $1,499.99
  definition result.health_insurance_beneficiary_has_disability equals true
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,499.99
```

```catala
#[test]
declaration scope Test_W2NA07_Health_Disability_150000:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Health_Disability_150000:
  # Art. 15.3.d), límite de 1.500 euros con discapacidad.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $1,500.00
  definition result.health_insurance_beneficiary_has_disability equals true
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA07_Health_Disability_150001:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Health_Disability_150001:
  # Art. 15.3.d), límite de 1.500 euros con discapacidad.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $1,500.01
  definition result.health_insurance_beneficiary_has_disability equals true
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA07_Shares_1199999:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Shares_1199999:
  # Art. 15.3.e), la participación exacta del 5 por 100 cumple el requisito.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $11,999.99
  definition result.group_participation_after_delivery equals 0.05
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $11,999.99
```

```catala
#[test]
declaration scope Test_W2NA07_Shares_1200000:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Shares_1200000:
  # Art. 15.3.e), la participación exacta del 5 por 100 cumple el requisito.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $12,000.00
  definition result.group_participation_after_delivery equals 0.05
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $12,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Shares_1200001:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Shares_1200001:
  # Art. 15.3.e), la participación exacta del 5 por 100 cumple el requisito.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $12,000.01
  definition result.group_participation_after_delivery equals 0.05
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $12,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Business_Plan_1999999:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Business_Plan_1999999:
  # Art. 15.3.f), límite anual de 20.000 euros.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $19,999.99
  assertion result.exempt_in_kind_income = $19,999.99
```

```catala
#[test]
declaration scope Test_W2NA07_Business_Plan_2000000:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Business_Plan_2000000:
  # Art. 15.3.f), límite anual de 20.000 euros.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $20,000.00
  assertion result.exempt_in_kind_income = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Business_Plan_2000001:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Business_Plan_2000001:
  # Art. 15.3.f), límite anual de 20.000 euros.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $20,000.01
  assertion result.exempt_in_kind_income = $20,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Discount_1000_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Discount_1000_Below:
  # Art. 16.1.g), exceso sobre el menor tope entre 15 por 100 del precio y 1.000 euros.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $999.99
  definition result.public_offer_price equals $10,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $8,000.01
```

```catala
#[test]
declaration scope Test_W2NA07_Discount_1000_At:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Discount_1000_At:
  # Art. 16.1.g), exceso sobre el menor tope entre 15 por 100 del precio y 1.000 euros.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $1,000.00
  definition result.public_offer_price equals $10,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $8,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Discount_1000_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Discount_1000_Above:
  # Art. 16.1.g), exceso sobre el menor tope entre 15 por 100 del precio y 1.000 euros.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $1,000.01
  definition result.public_offer_price equals $10,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $7,999.99
```

```catala
#[test]
declaration scope Test_W2NA07_Vehicle_Zero_Years:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Vehicle_Zero_Years:
  # Art. 16.1.b), 20 por 100 anual y máximo de cinco años; incluye la clase declarada `zero_divisor` con cero años.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $12,000.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $0.00
  definition result.retail_price equals $0.00
  assertion result.vehicle_in_kind_valuation = $0.00
```

```catala
#[test]
declaration scope Test_W2NA07_Vehicle_One_Year:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Vehicle_One_Year:
  # Art. 16.1.b), 20 por 100 anual y máximo de cinco años; incluye la clase declarada `zero_divisor` con cero años.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $12,000.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $0.00
  definition result.retail_price equals $0.00
  assertion result.vehicle_in_kind_valuation = $2,400.00
```

```catala
#[test]
declaration scope Test_W2NA07_Vehicle_Five_Years:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Vehicle_Five_Years:
  # Art. 16.1.b), 20 por 100 anual y máximo de cinco años; incluye la clase declarada `zero_divisor` con cero años.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $12,000.00
  definition result.vehicle_use_years equals 5
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $0.00
  definition result.retail_price equals $0.00
  assertion result.vehicle_in_kind_valuation = $12,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Vehicle_Over_Five_Years:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Vehicle_Over_Five_Years:
  # Art. 16.1.b), 20 por 100 anual y máximo de cinco años; incluye la clase declarada `zero_divisor` con cero años.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $12,000.00
  definition result.vehicle_use_years equals 6
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $0.00
  definition result.retail_price equals $0.00
  assertion result.vehicle_in_kind_valuation = $12,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Discount_60000_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Discount_60000_Below:
  # Art. 16.1.g), el tope adicional del 10 por 100 solo opera bajo 60.000 euros de restantes contraprestaciones.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $59,999.99
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $12,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $6,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Discount_60000_At:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Discount_60000_At:
  # Art. 16.1.g), el tope adicional del 10 por 100 solo opera bajo 60.000 euros de restantes contraprestaciones.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $12,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $11,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Discount_60000_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Discount_60000_Above:
  # Art. 16.1.g), el tope adicional del 10 por 100 solo opera bajo 60.000 euros de restantes contraprestaciones.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.01
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $12,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $11,000.00
```

```catala
#[test]
declaration scope Test_W2NA07_Negative_Money:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_W2NA07_Negative_Money:
  # Clase negative_money: el signo de una magnitud de entrada se conserva.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals -$1.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $0.00
  definition result.retail_price equals $0.00
  assertion result.vehicle_in_kind_valuation = -$0.20
```

```catala
#[test]
declaration scope Test_W2NA07_Zero_And_One_Cent:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_W2NA07_Zero_And_One_Cent:
  # Frontera inferior monetaria: cero y el primer céntimo.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.01
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $0.01
```
