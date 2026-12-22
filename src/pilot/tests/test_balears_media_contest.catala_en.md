> Using Balears_media_contest

# Pruebas de CCAA_ILLES_BALEARS:2026:art-70

```catala
#[test]
declaration scope Test_BalearsMediaContest_1:
  output result scope Balears_media_contest.BalearsMediaContest

scope Test_BalearsMediaContest_1:
  definition result.media_contest equals true
  definition result.premium_service equals false
  definition result.additional_tariff equals false
  assertion result.applicable = true
  assertion result.applicable_rate = 0.2

#[test]
declaration scope Test_BalearsMediaContest_2:
  output result scope Balears_media_contest.BalearsMediaContest

scope Test_BalearsMediaContest_2:
  definition result.media_contest equals false
  definition result.premium_service equals false
  definition result.additional_tariff equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsMediaContest_3:
  output result scope Balears_media_contest.BalearsMediaContest

scope Test_BalearsMediaContest_3:
  definition result.media_contest equals true
  definition result.premium_service equals true
  definition result.additional_tariff equals false
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsMediaContest_4:
  output result scope Balears_media_contest.BalearsMediaContest

scope Test_BalearsMediaContest_4:
  definition result.media_contest equals true
  definition result.premium_service equals false
  definition result.additional_tariff equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsMediaContest_5:
  output result scope Balears_media_contest.BalearsMediaContest

scope Test_BalearsMediaContest_5:
  definition result.media_contest equals true
  definition result.premium_service equals true
  definition result.additional_tariff equals true
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
