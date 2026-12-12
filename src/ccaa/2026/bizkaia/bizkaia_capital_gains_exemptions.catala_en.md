> Module Bizkaia_capital_gains_exemptions
> Using Fiscal_types

# W2-BI-10 — Ganancias patrimoniales exentas y reinversión (arts. 42, 48 y 49)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-10`; artículos: Bizkaia 42, Bizkaia 48, Bizkaia 49). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `87042b4ba96741b3a81d4e1f641722670f36529ac4616f5d51ebefa44019d4c7`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaCapitalGainsExemptionGround:
  -- NoExemption
  -- PrimaryResidenceOver65
  -- PrimaryResidenceDependent
  -- LifeAnnuityOver65
  -- BusinessSharesReinvestment
  -- CollectiveInvestmentReinvestment
  -- PrimaryResidenceReinvestment
  -- MortgageDebtCancellation

declaration scope BizkaiaCapitalGainsExemption:
  input exemption_ground content BizkaiaCapitalGainsExemptionGround
  input capital_gain_or_loss content money
  input taxpayer_age content integer
  input legally_dependent_severe_or_great_dependency content boolean
  # Arts. 9.37 y 42.f): importe destinado a la renta vitalicia asegurada y total percibido.
  input amount_destined_to_life_annuity content money
  input total_proceeds content money
  # Arts. 42.g), 48 y 49: importe reinvertido en el plazo legal.
  input reinvested_amount content money
  internal reinvestment_share content decimal
  output exempt_capital_gain content money
  output taxable_capital_gain content money
```
