> Using Batch_dcertificateissuewindow

```catala
#[test]
declaration scope Oracle_BatchDCertificateIssueWindow_1:
  output result scope Batch_dcertificateissuewindow.BatchDCertificateIssueWindow

scope Oracle_BatchDCertificateIssueWindow_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCertificateIssueWindow_2:
  output result scope Batch_dcertificateissuewindow.BatchDCertificateIssueWindow

scope Oracle_BatchDCertificateIssueWindow_2:
  definition result.measure equals 19
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCertificateIssueWindow_3:
  output result scope Batch_dcertificateissuewindow.BatchDCertificateIssueWindow

scope Oracle_BatchDCertificateIssueWindow_3:
  definition result.measure equals 20
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDCertificateIssueWindow_4:
  output result scope Batch_dcertificateissuewindow.BatchDCertificateIssueWindow

scope Oracle_BatchDCertificateIssueWindow_4:
  definition result.measure equals 21
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDCertificateIssueWindow_5:
  output result scope Batch_dcertificateissuewindow.BatchDCertificateIssueWindow

scope Oracle_BatchDCertificateIssueWindow_5:
  definition result.measure equals 0
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
