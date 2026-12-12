> Module Bizkaia_benefit_in_kind
> Using Fiscal_types

# W2-BI-11 — Valoración de las rentas estimadas y de las rentas en especie (arts. 58 y 60)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-11`; artículos: Bizkaia 58, Bizkaia 60). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `14cfb84366de243d3b44ba160e9dd385e965e5a7dccb0697564f93044cf3d88d`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaBenefitInKindKind:
  -- HousingProvidedByPayer
  -- VehicleDelivered
  -- VehicleForUse
  -- BelowLegalInterestLoan
  -- LivingAndTravelExpenses
  -- InsurancePremiums
  -- PensionContributions
  -- OtherBenefitInKind

declaration scope BizkaiaBenefitInKindValuation:
  # Art. 60.1: valor normal de mercado, sin poder ser inferior al coste para el pagador.
  input kind content BizkaiaBenefitInKindKind
  input normal_market_value content money
  input cost_for_the_payer content money
  # Art. 60.2.a): 8 % del valor a efectos del Impuesto sobre el Patrimonio y límite del 10 %.
  input property_tax_value content money
  input other_gross_employment_income content money
  input employee_lives_in_the_same_property content boolean
  # Art. 60.2.b): 20 % anual del coste y reducción del 30 % en vehículos eléctricos.
  input electric_or_fuel_cell_vehicle content boolean
  input months_of_use_for_particular_purposes content integer
  input particular_and_business_use content boolean
  # Art. 60.5: ingreso a cuenta no repercutido, que se adiciona al valor.
  input withholding_payment_not_passed_on content money
  internal annual_vehicle_percentage content decimal
  output benefit_in_kind_value content money

declaration scope BizkaiaEstimatedIncomeValuation:
  # Art. 58: valor normal de mercado de las rentas estimadas y tipo de interés legal del dinero.
  input normal_market_value content money
  input legal_interest_rate content decimal
  input loan_paid_interest content money
  input property_value_for_property_tax content money
  input family_transfer_to_close_relatives content boolean
  output estimated_income_value content money
```
