> Module Bizkaia_business_investment_deductions
> Using Fiscal_types

# W2-BI-24 — Participación de los trabajadores, inversión en pymes y Fondos Europeos (arts. 89, 90 y 90 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-24`; artículos: Bizkaia 89, Bizkaia 90, Bizkaia 90 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9e363cfe5223d26f3d8e46cabbfc2fbef4aa29207c1c66fad40e082e48753dfd`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaWorkerParticipationDeduction:
  # Art. 89.1: 10 % con 1.200 euros y 15 % con 1.800 para mujeres. Art. 89.3: 10 % con 6.000 y
  # 15 % con 9.000 cuando procede de préstamos de Fondos de las Administraciones Públicas vascas.
  input cash_paid_for_shares content money
  input taxpayer_is_woman content boolean
  input financed_by_basque_public_funds content boolean
  output worker_participation_deduction content money

declaration scope BizkaiaNewCompanyInvestmentDeduction:
  # Art. 90.1 y 90.2: 25 % (30 % si mujer) y 35 % (40 % si mujer) para innovadoras o economía
  # plateada; art. 90.3: la base excluye la participación superior al 25 % del capital.
  input acquisition_value_of_shares content money
  input shares_over_25_percent_of_capital content money
  input taxpayer_is_woman content boolean
  input innovative_or_silver_economy_company content boolean
  output new_company_investment_deduction content money

declaration scope BizkaiaEuropeanFundsDeduction:
  # Art. 90 bis: 15 % de las cantidades satisfechas, con el límite de 750 euros anuales.
  input amounts_paid_for_fund_units content money
  output european_funds_deduction content money
```
