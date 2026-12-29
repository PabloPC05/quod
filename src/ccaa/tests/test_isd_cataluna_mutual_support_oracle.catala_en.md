> Using Isd_cataluna_mutual_support

# W8-CT-02 · ayuda mutua

El art. 631-34 admite dos medios de prueba alternativos. La escritura se contrasta con el segundo aniversario y el acta con los años acreditados.

```catala
#[test]
declaration scope Test_W8CT02_NoProof_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_NoProof_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = false)
```

```catala
#[test]
declaration scope Test_W8CT02_OneYear_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_OneYear_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 1
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = false)
```

```catala
#[test]
declaration scope Test_W8CT02_TwoYears_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_TwoYears_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 2
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = true)
```

```catala
#[test]
declaration scope Test_W8CT02_ThreeYears_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_ThreeYears_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 3
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = true)
```

```catala
#[test]
declaration scope Test_W8CT02_SameDay_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_SameDay_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Present content |2026-03-31|
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = false)
```

```catala
#[test]
declaration scope Test_W8CT02_OneDayShort_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_OneDayShort_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Present content |2024-04-01|
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = false)
```

```catala
#[test]
declaration scope Test_W8CT02_TwoYearsByDeed_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_TwoYearsByDeed_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Present content |2024-03-31|
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = true)
```

```catala
#[test]
declaration scope Test_W8CT02_SpareDay_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_SpareDay_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Present content |2024-03-30|
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = true)
```

```catala
#[test]
declaration scope Test_W8CT02_LateDeedWithProof_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_LateDeedWithProof_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Present content |2025-03-31|
  definition result.notarized_cohabitation_years equals 2
  definition result.mutual_support equals true
  assertion (result.mutual_support_equivalence = true)
```

```catala
#[test]
declaration scope Test_W8CT02_NoMutualSupport_Oracle:
  result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_NoMutualSupport_Oracle:
  definition result.deceased_on equals |2026-03-31|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 3
  definition result.mutual_support equals false
  assertion (result.mutual_support_equivalence = false)
```
