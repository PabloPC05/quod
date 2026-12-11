> Module Canarias_deduction_limits
> Using Fiscal_types

# W2-CA-03 — Normas comunes de las deducciones: concepto de renta, minoración por ayudas públicas y límite conjunto

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-03`; artículos: Canarias 2, Canarias 17, Canarias 18). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b80d81a572636954fa3407609cf34ee956adb00ef3984fdeb3c39fc9d00a4b54`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasDeductionIncomeLimit:
  # Art. 17: «las referencias contenidas a la expresión "renta" en las normas reguladoras de
  # las mismas deberán entenderse hechas a la base imponible general y del ahorro». Arts. 48
  # y 49 LIRPF.
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 2.3: en tributación conjunta las deducciones son las de cada contribuyente, pero los
  # límites se refieren a la cuota íntegra autonómica conjunta; el umbral de renta de las
  # deducciones que lo fijan es 46.455 euros en individual y 61.770 en conjunta.
  input filing_mode content Fiscal_types.FilingMode
  internal contributor_tax_base content money
  internal income_threshold content money
  output income_limit_met content boolean

declaration scope CanariasAidReducedDeductionBase:
  # Art. 18.3: «Las bases de las deducciones a la cuota íntegra autonómica reguladas en el
  # presente texto refundido, se minorarán en el importe de las ayudas concedidas por las
  # Administraciones Públicas en el periodo impositivo de que se trate, que cubran la
  # totalidad o parte de los gastos que dan derecho a la deducción».
  input gross_deductible_expenses content money
  input exempt_public_aid_covering_expenses content money
  output deductible_base content money

declaration scope CanariasDeductionsTotalLimit:
  # Art. 18.1: «La suma de las deducciones previstas en este capítulo aplicadas sobre la
  # cuota íntegra autonómica en ningún caso podrá superar el importe de la misma».
  input regional_deductions content list of money
  input regional_gross_tax content money
  internal regional_deductions_sum content decimal
  internal deductions_limit content money
  output applied_regional_deductions_total content money
```
