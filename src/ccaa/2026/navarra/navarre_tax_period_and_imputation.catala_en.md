> Module Navarre_tax_period_and_imputation
> Using Fiscal_types

# W2-NA-45 — Período impositivo, devengo, período inferior al año e imputación temporal (arts. 76, 77 y 78)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-45`; artículos: CCAA_NAVARRA 76, CCAA_NAVARRA 77, CCAA_NAVARRA 78). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7f6a2620bf26a7de58833c4739f114b387044ab122f50c1b76d6d838a85c6c87`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreTaxPeriodAndImputation:
  # Art. 76: el período impositivo es el año natural y el devengo, el 31 de diciembre. El devengo
  # no se recalcula: lo publica `Fiscal_types.TaxPeriod`.
  input tax_year content integer
  # Art. 77.1: período inferior cuando el fallecimiento ocurre en día distinto del 31 de diciembre.
  input death_date content optional of date
  # Art. 77.6: los mínimos familiares del art. 62.9.b) se minoran en proporción a los días del
  # período, y en tributación conjunta se computan en su totalidad.
  input joint_filing content boolean
  input days_in_tax_period content integer
  # Art. 78.4: las operaciones a plazos se imputan proporcionalmente a medida que se hacen
  # exigibles los cobros cuando el período entre la entrega y el último vencimiento supera el año.
  input delivery_date content optional of date
  input last_installment_due_date content optional of date
  input operation_installment_income content money
  input installments_collected_in_period content money
  # Art. 78.2: las ayudas públicas se imputan al período de su cobro, salvo la opción de
  # imputarlas al de la operación que financian.
  input public_aid_amount content money
  input public_aid_imputed_to_operation_period content boolean
  internal prorating_fraction content decimal
  output prorating_share content decimal
  output income_imputed_to_period content money
  output pending_income_to_next_period content money
```
