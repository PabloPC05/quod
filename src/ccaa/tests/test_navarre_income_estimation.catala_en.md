> Using Navarre_income_estimation

# Tests de frontera — W2-NA-03 (arts. 8 y 9)

El módulo compara magnitudes en `decimal` y redondea una vez al publicar `money`. Se cubre `negative_money` y la comparación entre el importe declarado y el valor de mercado, junto con el interés legal y el ajuste de plena competencia.

```catala
#[test]
declaration scope Test_W2NA03_Declared_Equals_Market:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope Test_W2NA03_Declared_Equals_Market:
  definition result.declared_consideration equals $100.00
  definition result.market_value equals $100.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.05
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $100.00
  definition result.arm_length_value equals $100.00
  assertion result.deemed_income = $100.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope Test_W2NA03_Market_Value_One_Cent_Above:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope Test_W2NA03_Market_Value_One_Cent_Above:
  definition result.declared_consideration equals $100.00
  definition result.market_value equals $100.01
  definition result.loan_principal equals $100.00
  definition result.legal_interest_rate equals 0.05
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $100.00
  definition result.arm_length_value equals $100.01
  assertion result.deemed_income = $100.01
  assertion result.estimated_loan_interest = $5.00
  assertion result.related_party_adjustment = $0.01
```

```catala
#[test]
declaration scope Test_W2NA03_Negative_Differences:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope Test_W2NA03_Negative_Differences:
  definition result.declared_consideration equals $10.00
  definition result.market_value equals $9.00
  definition result.loan_principal equals $100.00
  definition result.legal_interest_rate equals 0.05
  definition result.loan_accrued_interest equals $6.00
  definition result.related_party_transaction_amount equals $10.00
  definition result.arm_length_value equals $9.00
  assertion result.deemed_income = $10.00
  assertion result.estimated_loan_interest = $6.00
  assertion result.related_party_adjustment = -$1.00
```

```catala
#[test]
declaration scope Test_W2NA03_Negative_Money:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope Test_W2NA03_Negative_Money:
  definition result.declared_consideration equals -$100.00
  definition result.market_value equals $200.00
  definition result.loan_principal equals $10,000.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals -$100.00
  definition result.related_party_transaction_amount equals -$100.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $200.00
  assertion result.estimated_loan_interest = $325.00
  assertion result.related_party_adjustment = $100.00
```
