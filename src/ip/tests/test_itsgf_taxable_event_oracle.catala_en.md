> Using Itsgf_taxable_event
> Using Ip_taxpayer

```catala
#[test]
declaration scope TestItsgfThresholdZero_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfThresholdZero_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $0
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $0
    -- transmission_or_loss_proven: false
  }
  assertion (computation.meets_wealth_threshold = false)
  assertion (computation.subject_to_itsgf = false)
  assertion (computation.taxable_net_wealth = $0)

#[test]
declaration scope TestItsgfThresholdNegativeCent_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfThresholdNegativeCent_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: -$0.01
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $0
    -- transmission_or_loss_proven: false
  }
  assertion (computation.meets_wealth_threshold = false)
  assertion (computation.subject_to_itsgf = false)
  assertion (computation.taxable_net_wealth = -$0.01)

#[test]
declaration scope TestItsgfThresholdThreeMillionMinusCent_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfThresholdThreeMillionMinusCent_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $2,999,999.99
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $0
    -- transmission_or_loss_proven: false
  }
  assertion (computation.meets_wealth_threshold = false)
  assertion (computation.subject_to_itsgf = false)
  assertion (computation.taxable_net_wealth = $2,999,999.99)

#[test]
declaration scope TestItsgfZeroThresholdPlusCent_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfZeroThresholdPlusCent_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $0.01
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $0
    -- transmission_or_loss_proven: false
  }
  assertion (computation.meets_wealth_threshold = false)
  assertion (computation.subject_to_itsgf = false)
  assertion (computation.taxable_net_wealth = $0.01)

#[test]
declaration scope TestItsgfThresholdThreeMillion_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfThresholdThreeMillion_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $3,000,000
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $0
    -- transmission_or_loss_proven: false
  }
  assertion (computation.meets_wealth_threshold = false)
  assertion (computation.subject_to_itsgf = false)
  assertion (computation.taxable_net_wealth = $3,000,000)

#[test]
declaration scope TestItsgfThresholdThreeMillionAndCent_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfThresholdThreeMillionAndCent_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $3,000,000.01
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $0
    -- transmission_or_loss_proven: false
  }
  assertion (computation.meets_wealth_threshold = true)
  assertion (computation.subject_to_itsgf = true)
  assertion (computation.taxable_net_wealth = $3,000,000.01)

#[test]
declaration scope TestItsgfNoObligation_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfNoObligation_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $3,500,000
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.NoObligation
    -- prior_accrual_assets_value: $0
    -- transmission_or_loss_proven: false
  }
  assertion (computation.meets_wealth_threshold = true)
  assertion (computation.subject_to_itsgf = false)

#[test]
declaration scope TestItsgfPriorAssetsPresumed_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfPriorAssetsPresumed_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $2,750,000
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $500,000
    -- transmission_or_loss_proven: false
  }
  assertion (computation.presumed_assets_value = $500,000)
  assertion (computation.taxable_net_wealth = $2,750,000)
  assertion (computation.subject_to_itsgf = false)

#[test]
declaration scope TestItsgfPriorAssetsTransmissionProven_Oracle:
  output computation content Itsgf_taxable_event.ItsgfTaxableEvent
scope TestItsgfPriorAssetsTransmissionProven_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfTaxableEvent with {
    -- subject_is_natural_person: true
    -- net_wealth: $2,750,000
    -- ip_obligation_type: Ip_taxpayer.IpObligationType.Personal
    -- prior_accrual_assets_value: $500,000
    -- transmission_or_loss_proven: true
  }
  assertion (computation.presumed_assets_value = $0)
  assertion (computation.taxable_net_wealth = $2,750,000)
  assertion (computation.subject_to_itsgf = false)

#[test]
declaration scope TestItsgfExemptAssetsPassthrough_Oracle:
  output computation content Itsgf_taxable_event.ItsgfExemptAssets
scope TestItsgfExemptAssetsPassthrough_Oracle:
  definition computation equals output of Itsgf_taxable_event.ItsgfExemptAssets with {
    -- ip_exempt_assets_value: $123,456.78
  }
  assertion (computation.exempt_assets_value = $123,456.78)
```
