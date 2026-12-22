> Using Lirpf_estimated_income_valuation

# Pruebas de LIRPF_35_2006:2026:art-40 y su composición

```catala
#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_1:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_1:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals false
  definition result.employment_yield equals false
  definition result.capital_yield equals false
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_2:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_2:
  definition result.goods equals true
  definition result.rights equals false
  definition result.services equals false
  definition result.employment_yield equals false
  definition result.capital_yield equals false
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_3:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_3:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals false
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_4:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_4:
  definition result.goods equals true
  definition result.rights equals false
  definition result.services equals false
  definition result.employment_yield equals true
  definition result.capital_yield equals false
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Present content $1,234.56
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_5:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_5:
  definition result.goods equals false
  definition result.rights equals true
  definition result.services equals false
  definition result.employment_yield equals true
  definition result.capital_yield equals false
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Present content $1,234.56
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_6:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_6:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals true
  definition result.capital_yield equals false
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Present content $1,234.56
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_7:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_7:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Present content $1,234.56
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_8:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_8:
  definition result.goods equals false
  definition result.rights equals true
  definition result.services equals false
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals true
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Present content $321.04
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_9:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_9:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals true
  definition result.capital_yield equals false
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals true
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $0.00
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Present content $0.00
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_10:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_10:
  definition result.goods equals true
  definition result.rights equals false
  definition result.services equals false
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals true
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_11:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_11:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Present content 0.0325
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_12:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_12:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals true
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Present content 0.0325
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_13:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_13:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals false
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals true
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Present content 0.0325
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_14:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_14:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals false
  definition result.employment_yield equals false
  definition result.capital_yield equals false
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_15:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_15:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals true
  definition result.contrary_market_proof equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_16:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_16:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-01-01|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Present content 0.0325
  assertion result.missing_rate = false

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_17:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_17:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2025-12-31|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = true

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_18:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_18:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2027-01-01|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.0325
  assertion result.market_value = Absent
  assertion result.applicable_rate = Absent
  assertion result.missing_rate = true

#[test]
declaration scope Test_LirpfEstimatedIncomeValuation_19:
  output result scope Lirpf_estimated_income_valuation.LirpfEstimatedIncomeValuation

scope Test_LirpfEstimatedIncomeValuation_19:
  definition result.goods equals false
  definition result.rights equals false
  definition result.services equals true
  definition result.employment_yield equals false
  definition result.capital_yield equals true
  definition result.remuneration_rebutted equals false
  definition result.contrary_market_proof equals false
  definition result.loan equals true
  definition result.capital_raising equals false
  definition result.use_of_borrowed_capital equals false
  definition result.independent_consideration equals $1,234.56
  definition result.proven_value equals $321.04
  definition result.period_end equals |2026-06-30|
  definition result.rate_start equals |2026-01-01|
  definition result.rate_end equals |2026-12-31|
  definition result.legal_rate equals 0.041
  assertion result.market_value = Absent
  assertion result.applicable_rate = Present content 0.041
  assertion result.missing_rate = false
```
