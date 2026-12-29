> Using Isd_cataluna_mutual_support

# W8-CT-02 · Pruebas de CataloniaIsdMutualSupport

```catala
#[test]
declaration scope Test_W8CT02_Coder_ActZero:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_ActZero:
  definition result.deceased_on equals |2026-02-28|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion result.mutual_support_equivalence = false

#[test]
declaration scope Test_W8CT02_Coder_ActBelow:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_ActBelow:
  definition result.deceased_on equals |2026-02-28|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 1
  definition result.mutual_support equals true
  assertion result.mutual_support_equivalence = false

#[test]
declaration scope Test_W8CT02_Coder_ActAt:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_ActAt:
  definition result.deceased_on equals |2026-02-28|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 2
  definition result.mutual_support equals true
  assertion result.mutual_support_equivalence = true

#[test]
declaration scope Test_W8CT02_Coder_ActAbove:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_ActAbove:
  definition result.deceased_on equals |2026-02-28|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 3
  definition result.mutual_support equals true
  assertion result.mutual_support_equivalence = true

#[test]
declaration scope Test_W8CT02_Coder_LeapDeedBefore:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_LeapDeedBefore:
  definition result.deceased_on equals |2026-02-27|
  definition result.deed_date equals Present content |2024-02-29|
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion result.mutual_support_equivalence = false

#[test]
declaration scope Test_W8CT02_Coder_LeapDeedAnniversary:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_LeapDeedAnniversary:
  definition result.deceased_on equals |2026-02-28|
  definition result.deed_date equals Present content |2024-02-29|
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion result.mutual_support_equivalence = true

#[test]
declaration scope Test_W8CT02_Coder_LeapDeedAfter:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_LeapDeedAfter:
  definition result.deceased_on equals |2026-03-01|
  definition result.deed_date equals Present content |2024-02-29|
  definition result.notarized_cohabitation_years equals 0
  definition result.mutual_support equals true
  assertion result.mutual_support_equivalence = true

#[test]
declaration scope Test_W8CT02_Coder_MissingSupport:
  output result scope Isd_cataluna_mutual_support.CataloniaIsdMutualSupport

scope Test_W8CT02_Coder_MissingSupport:
  definition result.deceased_on equals |2026-02-28|
  definition result.deed_date equals Absent
  definition result.notarized_cohabitation_years equals 3
  definition result.mutual_support equals false
  assertion result.mutual_support_equivalence = false
```
