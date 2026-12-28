> Using Iivtnu_real_increase

# W7-PLV-01 · Prueba del incremento real

Oracle ciego. ADR 079 y ADR 003 §3.d. Contrato congelado
`7c8f2b246a45e0745efd819ada46040116493c01d0257fb90f1b6cccb11a674a`.

- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2038-2056`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2058-2068`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2120-2134`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2232-2232`

## Sujeción y prueba

Los tres casos sin hecho imponible tienen una diferencia positiva de 20. La pérdida se contrasta con y sin los dos requisitos de acreditación.

```catala
#[test]
declaration scope Test_W7PLV01_Rural_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Rural_Oracle:
  definition result.urban_or_special_land equals false
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = false
```

```catala
#[test]
declaration scope Test_W7PLV01_NoTransfer_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_NoTransfer_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals false
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = false
```

```catala
#[test]
declaration scope Test_W7PLV01_StatutoryExclusion_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_StatutoryExclusion_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals true
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = false
```

```catala
#[test]
declaration scope Test_W7PLV01_VacantLand_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_VacantLand_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_Loss_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Loss_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $99.99
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content -0.01
  assertion result.real_increase = Present content -$0.01
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false
```

```catala
#[test]
declaration scope Test_W7PLV01_Equal_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Equal_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 0.0
  assertion result.real_increase = Present content $0.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false
```

```catala
#[test]
declaration scope Test_W7PLV01_Gain_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Gain_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.01
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 0.01
  assertion result.real_increase = Present content $0.01
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_MissingTitles_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_MissingTitles_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $90.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals false
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content -10.0
  assertion result.real_increase = Present content -$10.00
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_MissingDeclaration_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_MissingDeclaration_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $90.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals false
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content -10.0
  assertion result.real_increase = Present content -$10.00
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_EqualWithoutEvidence_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_EqualWithoutEvidence_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals false
  definition result.titles_provided equals false
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 0.0
  assertion result.real_increase = Present content $0.00
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

## Títulos gratuitos y valores comprobados

Se varía cada extremo de forma independiente. En la doble adquisición gratuita se toman 90 y 110 pese a que ambos títulos reflejan importes mayores.

```catala
#[test]
declaration scope Test_W7PLV01_HigherAcquisition_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_HigherAcquisition_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Present content $105.00
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 15.0
  assertion result.real_increase = Present content $15.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_HigherTransfer_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_HigherTransfer_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Present content $130.00
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 30.0
  assertion result.real_increase = Present content $30.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_LowerAssessments_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_LowerAssessments_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Present content $90.00
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Present content $115.00
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_BothAssessed_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_BothAssessed_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Present content $105.00
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Present content $140.00
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 35.0
  assertion result.real_increase = Present content $35.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_Inherited_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Inherited_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Present content $90.00
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 30.0
  assertion result.real_increase = Present content $30.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_Gift_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Gift_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Present content $110.00
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 10.0
  assertion result.real_increase = Present content $10.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_TwoGifts_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_TwoGifts_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Present content $90.00
  definition result.assessed_acquisition_value equals Present content $80.00
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Present content $110.00
  definition result.assessed_transfer_value equals Present content $105.00
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_AssessedGifts_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_AssessedGifts_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Present content $90.00
  definition result.assessed_acquisition_value equals Present content $108.00
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Present content $110.00
  definition result.assessed_transfer_value equals Present content $113.00
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 5.0
  assertion result.real_increase = Present content $5.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_ZeroGift_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_ZeroGift_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Present content $0.00
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 120.0
  assertion result.real_increase = Present content $120.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

## Proporción al devengo

En la finca edificada se prueba el intervalo de 0 a 1 y el denominador cero. La diferencia de un céntimo al 40 % equivale a cuatro milésimas de euro.

```catala
#[test]
declaration scope Test_W7PLV01_Building_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Building_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $40.00
  definition result.total_cadastral_value equals $100.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 0.4
  assertion result.real_increase_exact = Present content 8.0
  assertion result.real_increase = Present content $8.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_TinyGain_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_TinyGain_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.01
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $40.00
  definition result.total_cadastral_value equals $100.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 0.4
  assertion result.real_increase_exact = Present content 0.004
  assertion result.real_increase = Present content $0.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_TinyLoss_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_TinyLoss_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $99.99
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $40.00
  definition result.total_cadastral_value equals $100.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 0.4
  assertion result.real_increase_exact = Present content -0.004
  assertion result.real_increase = Present content $0.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false
```

```catala
#[test]
declaration scope Test_W7PLV01_ZeroShare_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_ZeroShare_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $0.00
  definition result.total_cadastral_value equals $100.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 0.0
  assertion result.real_increase_exact = Present content 0.0
  assertion result.real_increase = Present content $0.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false
```

```catala
#[test]
declaration scope Test_W7PLV01_AlmostFull_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_AlmostFull_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $99.99
  definition result.total_cadastral_value equals $100.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 0.9999
  assertion result.real_increase_exact = Present content 19.998
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_FullShare_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_FullShare_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $50.00
  definition result.total_cadastral_value equals $50.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_Indeterminate_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_Indeterminate_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $0.00
  definition result.total_cadastral_value equals $0.00
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Absent
  assertion result.real_increase_exact = Absent
  assertion result.real_increase = Absent
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

```catala
#[test]
declaration scope Test_W7PLV01_SmallestTotal_Oracle:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_W7PLV01_SmallestTotal_Oracle:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100.00
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $120.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $0.01
  definition result.total_cadastral_value equals $0.01
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content 1.0
  assertion result.real_increase_exact = Present content 20.0
  assertion result.real_increase = Present content $20.00
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```
