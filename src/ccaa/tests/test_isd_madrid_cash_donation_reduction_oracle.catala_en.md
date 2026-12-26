> Using Isd_madrid_cash_donation_reduction
> Using Isd_state_tariff_and_tax

# Tests (Oracle) — W5-ISD-MD-02 Reducción madrileña por donaciones en metálico del art. 22 bis

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_001_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_001_Oracle:
  # Cero donado: no supera el límite; la reducción integral es cero.
  definition result.donation_amount equals $0.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = true
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_002_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_002_Oracle:
  # Un céntimo bajo el umbral documental de 10.000 euros.
  definition result.donation_amount equals $9,999.99
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = true
  assertion result.cash_donation_reduction = $9,999.99
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_003_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_003_Oracle:
  # En 10.000 euros no se exige documento público por el umbral estrictamente superior.
  definition result.donation_amount equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = true
  assertion result.cash_donation_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_004_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_004_Oracle:
  # Sobre 10.000 euros se cumple la exigencia de documento público.
  definition result.donation_amount equals $10,000.01
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = true
  assertion result.cash_donation_reduction = $10,000.01
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_005_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_005_Oracle:
  # Grupo II elegible, pero falta escritura pública sobre 10.000 euros.
  definition result.donation_amount equals $10,000.01
  definition result.relationship_group equals GroupII
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = false
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_006_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_006_Oracle:
  # El grupo III solo entra por colateral segundo grado consanguíneo, no por el grupo solo.
  definition result.donation_amount equals $20,000.00
  definition result.relationship_group equals GroupIII
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = false
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_007_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_007_Oracle:
  # Colateral segundo grado por consanguinidad: elegible por la alternativa expresa.
  definition result.donation_amount equals $20,000.00
  definition result.relationship_group equals GroupIII
  definition result.donee_is_second_degree_collateral_by_consanguinity equals true
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = true
  assertion result.cash_donation_reduction = $20,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_008_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_008_Oracle:
  # El límite conjunto de 250.000 deja 10.000 euros de capacidad.
  definition result.donation_amount equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $240,000.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = true
  assertion result.cash_donation_reduction = $10,000.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_009_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_009_Oracle:
  # Las reducciones previas agotaron el límite conjunto.
  definition result.donation_amount equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $250,000.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = true
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_010_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_010_Oracle:
  # El destino no se cumple en un año, así que falla el requisito material.
  definition result.donation_amount equals $20,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals false
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = false
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_011_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_011_Oracle:
  # La escritura no manifiesta el destino exigido.
  definition result.donation_amount equals $20,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals false
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction_applies = false
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_012_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_012_Oracle:
  # La elevación a público posterior al periodo voluntario impide la reducción.
  definition result.donation_amount equals $20,000.00
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals true
  definition result.public_deed_formalized_after_voluntary_period equals true
  assertion result.cash_donation_reduction_applies = false
  assertion result.cash_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_IsdMadridCashDonationReduction_Negative_Oracle:
  output result scope Isd_madrid_cash_donation_reduction.IsdMadridCashDonationReduction
scope Test_IsdMadridCashDonationReduction_Negative_Oracle:
  # La operación legal toma el menor entre el importe recibido y el límite disponible; con la entrada literal -0,01, el resultado aritmético es -0,01.
  definition result.donation_amount equals -$0.01
  definition result.relationship_group equals GroupI
  definition result.donee_is_second_degree_collateral_by_consanguinity equals false
  definition result.previous_reductions_to_same_donee_amount equals $0.00
  definition result.donation_destined_to_eligible_purpose_within_one_year equals true
  definition result.destination_manifested_in_donation_deed equals true
  definition result.donation_formalized_in_public_deed equals false
  definition result.public_deed_formalized_after_voluntary_period equals false
  assertion result.cash_donation_reduction = -$0.01
```
