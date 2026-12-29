> Using Isd_murcia_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-MU-07 · Oracle ciego · ISD 2026 · Región de Murcia · donaciones · beneficio en cuota

Fuentes fijadas en `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:963-975`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

La bonificación del 99 % alcanza al grupo III en donaciones con los requisitos documentales. Para metálico o depósito se comprueban por separado justificación y mención del origen.

En el caso ordinario, 1.200 × 2.000 / 6.000 = 400. Tras deducir 100 quedan 300, de los que 297 corresponden a la bonificación y 3 al saldo.

```catala
#[test]
declaration scope Test_W8MU07_GroupI_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_GroupI_Oracle:
  definition result.relationship_group equals GroupI
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $297.00
  assertion result.net_tax = $3.00
```

```catala
#[test]
declaration scope Test_W8MU07_GroupII_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_GroupII_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $297.00
  assertion result.net_tax = $3.00
```

```catala
#[test]
declaration scope Test_W8MU07_GroupIII_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_GroupIII_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $297.00
  assertion result.net_tax = $3.00
```

```catala
#[test]
declaration scope Test_W8MU07_GroupIV_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_GroupIV_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $300.00
```

```catala
#[test]
declaration scope Test_W8MU07_LateDocument_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_LateDocument_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals false
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $300.00
```

La mención de origen se añade fuera de plazo, aunque se otorgó la escritura inicial en plazo.

```catala
#[test]
declaration scope Test_W8MU07_LateCorrection_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_LateCorrection_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals false
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $300.00
```

```catala
#[test]
declaration scope Test_W8MU07_UnprovenOrigin_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_UnprovenOrigin_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals false
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $300.00
```

```catala
#[test]
declaration scope Test_W8MU07_OtherProperty_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_OtherProperty_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals false
  definition result.origin_proven equals false
  definition result.origin_in_document equals false
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $297.00
  assertion result.net_tax = $3.00
```

```catala
#[test]
declaration scope Test_W8MU07_OtherPropertyLate_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_OtherPropertyLate_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals false
  definition result.cash_or_deposit equals false
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $300.00
```

```catala
#[test]
declaration scope Test_W8MU07_ZeroDivisor_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_ZeroDivisor_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $0.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU07_NoCurrentBase_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_NoCurrentBase_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU07_Exhausted_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_Exhausted_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $400.00
  assertion result.tax_liability = $400.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU07_Excess_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_Excess_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $400.01
  assertion result.tax_liability = $400.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU07_PriorNegative_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_PriorNegative_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals -$0.01
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $396.00
  assertion result.net_tax = $4.00
```

```catala
#[test]
declaration scope Test_W8MU07_PriorZero_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_PriorZero_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $396.00
  assertion result.net_tax = $4.00
```

```catala
#[test]
declaration scope Test_W8MU07_PriorCent_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_PriorCent_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.01
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $395.99
  assertion result.net_tax = $4.00
```

La cuota sin redondear es 1,49 / 3. El 99 % son 0,4917 y el saldo es inferior a medio céntimo.

```catala
#[test]
declaration scope Test_W8MU07_FractionalCent_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_FractionalCent_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $5.00
  definition result.theoretical_taxable_base equals $15.00
  definition result.theoretical_tax_liability equals $1.49
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.50
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.49
  assertion result.net_tax = $0.00
```

101 / 3 × 0,99 = 33,33. El saldo exacto es 101 / 300.

```catala
#[test]
declaration scope Test_W8MU07_SingleRounding_Oracle:
  output result scope Isd_murcia_donation_bonus.IsdMurciaDonationBonus

scope Test_W8MU07_SingleRounding_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $300.00
  definition result.theoretical_tax_liability equals $101.00
  definition result.public_document_in_time equals true
  definition result.cash_or_deposit equals true
  definition result.origin_proven equals true
  definition result.origin_in_document equals true
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $33.67
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $33.33
  assertion result.net_tax = $0.34
```
