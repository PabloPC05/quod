> Using Lirpf_estimated_income_criterion

# Pruebas de LIRPF_35_2006:2026:art-40

```catala
#[test]
declaration scope Test_LirpfEstimatedIncomeCriterion_1:
  output result scope Lirpf_estimated_income_criterion.LirpfEstimatedIncomeCriterion

scope Test_LirpfEstimatedIncomeCriterion_1:
  definition result.within_article_6_5 equals true
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  assertion result.use_period_end_legal_rate = true

#[test]
declaration scope Test_LirpfEstimatedIncomeCriterion_2:
  output result scope Lirpf_estimated_income_criterion.LirpfEstimatedIncomeCriterion

scope Test_LirpfEstimatedIncomeCriterion_2:
  definition result.within_article_6_5 equals true
  definition result.loan equals false
  definition result.capital_raising equals true
  definition result.use_of_borrowed_capital equals false
  assertion result.use_period_end_legal_rate = true

#[test]
declaration scope Test_LirpfEstimatedIncomeCriterion_3:
  output result scope Lirpf_estimated_income_criterion.LirpfEstimatedIncomeCriterion

scope Test_LirpfEstimatedIncomeCriterion_3:
  definition result.within_article_6_5 equals true
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals true
  assertion result.use_period_end_legal_rate = true

#[test]
declaration scope Test_LirpfEstimatedIncomeCriterion_4:
  output result scope Lirpf_estimated_income_criterion.LirpfEstimatedIncomeCriterion

scope Test_LirpfEstimatedIncomeCriterion_4:
  definition result.within_article_6_5 equals true
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  assertion result.use_period_end_legal_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeCriterion_5:
  output result scope Lirpf_estimated_income_criterion.LirpfEstimatedIncomeCriterion

scope Test_LirpfEstimatedIncomeCriterion_5:
  definition result.within_article_6_5 equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  assertion result.use_period_end_legal_rate = false
```
