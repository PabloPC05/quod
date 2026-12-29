> Using Isd_murcia_donation_cash
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W8-MU-03 · Oracle ciego · ISD 2026 · Región de Murcia · donaciones dinerarias finalistas

Fuentes fijadas en `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:899-945`, `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:971-975`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

Los topes de empresa y adaptación se consumen por separado incluyendo entregas de otros donantes. El 99 % de adaptación sigue el criterio del ADR 082 §2.

La discapacidad se recibe clasificada. None representa el grado inferior al 33 % y Between33And65 incluye el 33 %. Los hechos de seis meses y tres años llegan acreditados.

## Límites por destino

```catala
#[test]
declaration scope Test_W8MU03_GiftsNegative_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_GiftsNegative_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals -$0.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals -$0.01
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_GiftsZero_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_GiftsZero_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $0.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $0.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_GiftsCent_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_GiftsCent_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $0.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $0.01
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.01
  assertion result.adaptation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8MU03_OrdinaryBelow_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_OrdinaryBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $299,999.99
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $296,999.99
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_OrdinaryExact_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_OrdinaryExact_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $300,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $297,000.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_OrdinaryAbove_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_OrdinaryAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $300,000.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $297,000.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_DisabilityBelow_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_DisabilityBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $449,999.99
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $445,499.99
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_DisabilityExact_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_DisabilityExact_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $450,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $445,500.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_DisabilityAbove_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_DisabilityAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $450,000.01
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $445,500.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_HigherDisability_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_HigherDisability_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $500,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $445,500.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_AdaptationBelow_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_AdaptationBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $9,999.99
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $9,899.99
```

```catala
#[test]
declaration scope Test_W8MU03_AdaptationExact_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_AdaptationExact_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $10,000.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8MU03_AdaptationAbove_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_AdaptationAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $10,000.01
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $9,900.00
```

Quedan 500 para la empresa y 50 para adaptación. Cada saldo se multiplica por 0,99.

```catala
#[test]
declaration scope Test_W8MU03_PriorBoth_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PriorBoth_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $299,500.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $9,950.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $495.00
  assertion result.adaptation_reduction = $49.50
```

```catala
#[test]
declaration scope Test_W8MU03_PriorAdaptation_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PriorAdaptation_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $10,000.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_PriorBusiness_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PriorBusiness_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $300,000.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_PriorExcess_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PriorExcess_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $300,001.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $10,001.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_PriorHigherCap_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PriorHigherCap_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals Between33And65
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $449,000.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

## Patrimonio y cifra de negocios

```catala
#[test]
declaration scope Test_W8MU03_WealthBelow_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_WealthBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $499,999.99
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_WealthExact_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_WealthExact_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $500,000.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_WealthAbove_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_WealthAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $500,000.01
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_EnterpriseZero_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_EnterpriseZero_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_PracticeZero_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PracticeZero_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_EnterpriseBelow_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_EnterpriseBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $2,999,999.99
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_PracticeBelow_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PracticeBelow_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $999,999.99
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_EnterpriseExact_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_EnterpriseExact_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_PracticeExact_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PracticeExact_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $1,000,000.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_EnterpriseAbove_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_EnterpriseAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals true
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $3,000,000.01
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_PracticeAbove_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_PracticeAbove_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals true
  definition result.turnover equals $1,000,000.01
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_SocialEconomy_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_SocialEconomy_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $4,000,000.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

## Requisitos independientes

```catala
#[test]
declaration scope Test_W8MU03_GroupI_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_GroupI_Oracle:
  definition result.relationship_group equals GroupI
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_GroupII_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_GroupII_Oracle:
  definition result.relationship_group equals GroupII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_GroupIV_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_GroupIV_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingBusinessPurposeDocumented_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingBusinessPurposeDocumented_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals false
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingRegionalBusiness_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingRegionalBusiness_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals false
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingOperatingBusiness_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingOperatingBusiness_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals false
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingInvestmentWithinSixMonths_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingInvestmentWithinSixMonths_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals false
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingInvestmentRetentionMet_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingInvestmentRetentionMet_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals false
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $0.00
  assertion result.adaptation_reduction = $99.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingAdaptationDeedMet_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingAdaptationDeedMet_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals false
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingRegionalAdaptation_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingRegionalAdaptation_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals false
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingAdaptationWithinSixMonths_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingAdaptationWithinSixMonths_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals false
  definition result.required_expenses_invoiced equals true
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8MU03_MissingRequiredExpensesInvoiced_Oracle:
  output result scope Isd_murcia_donation_cash.IsdMurciaDonationCash

scope Test_W8MU03_MissingRequiredExpensesInvoiced_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.taxpayer_disability_level equals None
  definition result.net_wealth equals $0.00
  definition result.business_gift equals $1,000.00
  definition result.previous_business_gifts equals $0.00
  definition result.adaptation_gift equals $100.00
  definition result.previous_adaptation_gifts equals $0.00
  definition result.business_purpose_documented equals true
  definition result.adaptation_deed_met equals true
  definition result.regional_business equals true
  definition result.regional_adaptation equals true
  definition result.operating_business equals true
  definition result.acquires_enterprise equals false
  definition result.acquires_professional_practice equals false
  definition result.turnover equals $0.00
  definition result.investment_within_six_months equals true
  definition result.investment_retention_met equals true
  definition result.adaptation_within_six_months equals true
  definition result.required_expenses_invoiced equals false
  assertion result.business_cash_reduction = $990.00
  assertion result.adaptation_reduction = $0.00
```
