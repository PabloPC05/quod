> Using Isd_madrid_donation_bonification_and_liability
> Using Isd_state_tariff_and_tax

# Tests (Oracle) — W5-ISD-MD-05 Bonificación madrileña de donaciones inter vivos del art. 25.2

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_001_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_001_Oracle:
  # Base $999.99: tramo de bonificación absoluta hasta 1.000 inclusive; encima aplica la de grupo I.
  definition result.tax_liability_before_bonification equals $500.00
  definition result.taxable_base equals $999.99
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 1.0
  assertion result.bonification_amount = $500.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_002_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_002_Oracle:
  # Base $1,000.00: tramo de bonificación absoluta hasta 1.000 inclusive; encima aplica la de grupo I.
  definition result.tax_liability_before_bonification equals $500.00
  definition result.taxable_base equals $1,000.00
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 1.0
  assertion result.bonification_amount = $500.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_003_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_003_Oracle:
  # Base $1,000.01: tramo de bonificación absoluta hasta 1.000 inclusive; encima aplica la de grupo I.
  definition result.tax_liability_before_bonification equals $500.00
  definition result.taxable_base equals $1,000.01
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 0.99
  assertion result.bonification_amount = $495.00
  assertion result.tax_liability = $5.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_004_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_004_Oracle:
  # Grupo III obtiene el 50 % de la cuota declarada íntegramente.
  definition result.tax_liability_before_bonification equals $500.00
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupIII
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 0.5
  assertion result.bonification_amount = $250.00
  assertion result.tax_liability = $250.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_005_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_005_Oracle:
  # Grupo IV no recibe bonificación inter vivos.
  definition result.tax_liability_before_bonification equals $500.00
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupIV
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 0.0
  assertion result.bonification_amount = $0.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_006_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_006_Oracle:
  # Para efectivo sin origen acreditado y manifestado, no se aplica bonificación de grupo.
  definition result.tax_liability_before_bonification equals $500.00
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupII
  definition result.transaction_in_cash_or_article_12_assets equals true
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 0.0
  assertion result.bonification_amount = $0.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_007_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_007_Oracle:
  # Grupo II: 500 × (99 % × mitad declarada) = 247,50, un producto monetario redondeado una vez.
  definition result.tax_liability_before_bonification equals $500.00
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupII
  definition result.transaction_in_cash_or_article_12_assets equals true
  definition result.source_of_funds_justified_and_manifested_in_deed equals true
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 0.5
  assertion result.bonification_rate = 0.99
  assertion result.bonification_amount = $247.50
  assertion result.tax_liability = $252.50
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_008_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_008_Oracle:
  # En 10.000 exactos no se exige escritura pública.
  definition result.tax_liability_before_bonification equals $100.00
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIII
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 0.5
  assertion result.bonification_amount = $50.00
  assertion result.tax_liability = $50.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_009_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_009_Oracle:
  # Sobre 10.000, falta la escritura pública exigida.
  definition result.tax_liability_before_bonification equals $100.00
  definition result.taxable_base equals $10,000.01
  definition result.relationship_group equals GroupIII
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 0.0
  assertion result.bonification_amount = $0.00
  assertion result.tax_liability = $100.00
```

```catala
#[test]
declaration scope Test_IsdMadridDonationTaxLiability_010_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridDonationTaxLiability
scope Test_IsdMadridDonationTaxLiability_010_Oracle:
  # La escritura elevada tras el periodo voluntario excluye la bonificación.
  definition result.tax_liability_before_bonification equals $100.00
  definition result.taxable_base equals $10,000.01
  definition result.relationship_group equals GroupIII
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals true
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_rate = 0.0
  assertion result.bonification_amount = $0.00
  assertion result.tax_liability = $100.00
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBonification_011_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification
scope Test_IsdMadridInterVivosBonification_011_Oracle:
  # Exención de autoliquidación solo bajo la bonificación de base no superior a 1.000 euros (base $1,000.00).
  definition result.taxable_base equals $1,000.00
  definition result.tax_liability_before_bonification equals $10.00
  definition result.relationship_group equals GroupIV
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.self_assessment_exempt = true
```

```catala
#[test]
declaration scope Test_IsdMadridInterVivosBonification_012_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification
scope Test_IsdMadridInterVivosBonification_012_Oracle:
  # Exención de autoliquidación solo bajo la bonificación de base no superior a 1.000 euros (base $1,000.01).
  definition result.taxable_base equals $1,000.01
  definition result.tax_liability_before_bonification equals $10.00
  definition result.relationship_group equals GroupIV
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.self_assessment_exempt = false
```

```catala
#[test]
declaration scope Test_IsdMadridDonationBonification_Negative_Oracle:
  output result scope Isd_madrid_donation_bonification_and_liability.IsdMadridInterVivosBonification
scope Test_IsdMadridDonationBonification_Negative_Oracle:
  # Una cuota negativa no puede producir una bonificación negativa.
  definition result.taxable_base equals $2,000.00
  definition result.tax_liability_before_bonification equals -$0.01
  definition result.relationship_group equals GroupI
  definition result.transaction_in_cash_or_article_12_assets equals false
  definition result.source_of_funds_justified_and_manifested_in_deed equals false
  definition result.formalization_in_public_deed_required equals false
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  definition result.proportion_of_assets_declared_in_self_assessment equals 1.0
  assertion result.bonification_amount = $0.00
```
