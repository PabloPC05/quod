> Using Navarre_in_kind_employment
> Using Fiscal_types

# Tests Oracle ciegos — W2-NA-07 Navarra: retribuciones en especie

Resultados calculados desde los arts. 15 y 16 del texto oficial fijado en `sources/ccaa/2026/navarra/BON-n-2008-90013.md`. Los umbrales de entrada se prueban en 0, u−0,01, u y u+0,01.

## Artículo 15.3.c — transporte colectivo, límite anual de 1.500 €

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Transport_Zero:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Transport_Zero:
  # Art. 15.3.c: min($0.00, 1.500,00) = $0.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Transport_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Transport_Below:
  # Art. 15.3.c: min($1,499.99, 1.500,00) = $1,499.99.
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
declaration scope Test_Oracle_Navarre_W2NA07_Transport_Exact:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Transport_Exact:
  # Art. 15.3.c: min($1,500.00, 1.500,00) = $1,500.00.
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
declaration scope Test_Oracle_Navarre_W2NA07_Transport_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Transport_Above:
  # Art. 15.3.c: min($1,500.01, 1.500,00) = $1,500.00.
  definition result.transport_card_amount equals $1,500.01
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,500.00
```

## Artículo 15.3.d — seguro de enfermedad: 500 € por persona

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Health500_Zero:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health500_Zero:
  # Art. 15.3.d: persona sin discapacidad, min($0.00, 500,00) = $0.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Health500_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health500_Below:
  # Art. 15.3.d: persona sin discapacidad, min($499.99, 500,00) = $499.99.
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
declaration scope Test_Oracle_Navarre_W2NA07_Health500_Exact:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health500_Exact:
  # Art. 15.3.d: persona sin discapacidad, min($500.00, 500,00) = $500.00.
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
declaration scope Test_Oracle_Navarre_W2NA07_Health500_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health500_Above:
  # Art. 15.3.d: persona sin discapacidad, min($500.01, 500,00) = $500.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $500.01
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $500.00
```

## Artículo 15.3.d — seguro de enfermedad: 1.500 € por persona con discapacidad

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Health1500_Zero:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health1500_Zero:
  # Art. 15.3.d: persona con discapacidad, min($0.00, 1.500,00) = $0.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals true
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Health1500_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health1500_Below:
  # Art. 15.3.d: persona con discapacidad, min($1,499.99, 1.500,00) = $1,499.99.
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
declaration scope Test_Oracle_Navarre_W2NA07_Health1500_Exact:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health1500_Exact:
  # Art. 15.3.d: persona con discapacidad, min($1,500.00, 1.500,00) = $1,500.00.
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
declaration scope Test_Oracle_Navarre_W2NA07_Health1500_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Health1500_Above:
  # Art. 15.3.d: persona con discapacidad, min($1,500.01, 1.500,00) = $1,500.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $1,500.01
  definition result.health_insurance_beneficiary_has_disability equals true
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $1,500.00
```

## Artículo 15.3.e — entrega de acciones: 12.000 €

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Shares12000_Zero:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares12000_Zero:
  # Art. 15.3.e: participación del 5 % permitida; min($0.00, 12.000,00) = $0.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.05
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Shares12000_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares12000_Below:
  # Art. 15.3.e: participación del 5 % permitida; min($11,999.99, 12.000,00) = $11,999.99.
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
declaration scope Test_Oracle_Navarre_W2NA07_Shares12000_Exact:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares12000_Exact:
  # Art. 15.3.e: participación del 5 % permitida; min($12,000.00, 12.000,00) = $12,000.00.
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
declaration scope Test_Oracle_Navarre_W2NA07_Shares12000_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares12000_Above:
  # Art. 15.3.e: participación del 5 % permitida; min($12,000.01, 12.000,00) = $12,000.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $12,000.01
  definition result.group_participation_after_delivery equals 0.05
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $12,000.00
```

## Artículo 15.3.f — acciones del plan empresarial: 20.000 €

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Shares20000_Zero:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares20000_Zero:
  # Art. 15.3.f: min($0.00, 20.000,00) = $0.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Shares20000_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares20000_Below:
  # Art. 15.3.f: min($19,999.99, 20.000,00) = $19,999.99.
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
declaration scope Test_Oracle_Navarre_W2NA07_Shares20000_Exact:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares20000_Exact:
  # Art. 15.3.f: min($20,000.00, 20.000,00) = $20,000.00.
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
declaration scope Test_Oracle_Navarre_W2NA07_Shares20000_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_Shares20000_Above:
  # Art. 15.3.f: min($20,000.01, 20.000,00) = $20,000.00.
  definition result.transport_card_amount equals $0.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $20,000.01
  assertion result.exempt_in_kind_income = $20,000.00
```

## Artículo 16.1.g — descuento común de hasta 1.000 €

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Discount1000_Zero:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_Discount1000_Zero:
  # Art. 16.1.g: 10.000,00 − min(descuento adicional, 15 % de 10.000,00, 1.000,00) = $9,000.00.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $10,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Discount1000_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_Discount1000_Below:
  # Art. 16.1.g: 10.000,00 − 999,99 de descuento general − min(15 % de 9.000,01, 1.000,00) = $8,000.01.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $999.99
  definition result.public_offer_price equals $10,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $8,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Discount1000_Exact:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_Discount1000_Exact:
  # Art. 16.1.g: 10.000,00 − 1.000,00 de descuento general − min(15 % de 9.000,00, 1.000,00) = $8,000.00.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $1,000.00
  definition result.public_offer_price equals $10,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $8,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_Discount1000_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_Discount1000_Above:
  # Art. 16.1.g: 10.000,00 − 1.000,01 de descuento general − min(15 % de 8.999,99, 1.000,00) = $7,999.99.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $1,000.01
  definition result.public_offer_price equals $10,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $7,999.99
```

## Artículo 16.1.g — límite del 10 % con contraprestaciones inferiores a 60.000 €

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Zero:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Zero:
  # Art. 16.1.g: con $0.00 de restantes contraprestaciones, valoración esperada $0.00.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $0.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $100,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Below:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Below:
  # Art. 16.1.g: con $59,999.99 de restantes contraprestaciones, valoración esperada $6,000.00.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $59,999.99
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $100,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $6,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Exact:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Exact:
  # Art. 16.1.g: con $60,000.00 de restantes contraprestaciones, valoración esperada $99,000.00.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.00
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $100,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Above:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_OtherPay60000_Above:
  # Art. 16.1.g: con $60,000.01 de restantes contraprestaciones, valoración esperada $99,000.00.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $60,000.01
  definition result.vehicle_cost equals $0.00
  definition result.vehicle_use_years equals 1
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $100,000.00
  definition result.retail_price equals $0.00
  assertion result.discount_in_kind_valuation = $99,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_NegativeTransport:
  output result scope Navarre_in_kind_employment.NavarreInKindExemptions
scope Test_Oracle_Navarre_W2NA07_NegativeTransport:
  # El texto no define contraprestaciones negativas; el cálculo literal min(-1, 1500) conserva el signo.
  definition result.transport_card_amount equals -$1.00
  definition result.health_insurance_premium equals $0.00
  definition result.health_insurance_beneficiary_has_disability equals false
  definition result.shares_delivered_value equals $0.00
  definition result.group_participation_after_delivery equals 0.0
  definition result.shares_for_business_plan_amount equals $0.00
  assertion result.exempt_in_kind_income = -$1.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA07_ZeroVehicleUseYears:
  output result scope Navarre_in_kind_employment.NavarreInKindValuation
scope Test_Oracle_Navarre_W2NA07_ZeroVehicleUseYears:
  # Art. 16.1.b: sin años de utilización no se genera valoración anual.
  definition result.cadastral_value_dwelling equals $0.00
  definition result.acquisition_value_dwelling equals $0.00
  definition result.other_labour_consideration equals $0.00
  definition result.vehicle_cost equals $10,000.00
  definition result.vehicle_use_years equals 0
  definition result.ordinary_discount_amount equals $0.00
  definition result.public_offer_price equals $0.00
  definition result.retail_price equals $0.00
  assertion result.vehicle_in_kind_valuation = $0.00
```
