> Module Canarias_foster_care_and_childcare_deductions
> Using Fiscal_types

# W2-CA-13 — Deducciones por acogimiento de menores y por gastos de custodia en guarderías

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-13`; artículos: Canarias 11 bis, Canarias 12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3c54c47d18a0bf80b18c1cfff7e1fbf56002061f57917d05a980e2eea16c327d`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CanariasFosteredMinor:
  # Art. 11 bis.1: «Si la convivencia es inferior al periodo impositivo, la cuantía de la
  # deducción se prorrateará por los días reales de convivencia en el periodo impositivo».
  data foster_care_days_in_period content integer
  # Art. 11 bis.2: «No dará lugar a esta deducción cuando la adopción del menor se produzca
  # durante el periodo impositivo».
  data adopted_within_period content boolean
  # Art. 11 bis.3: prorrateo por partes iguales entre los contribuyentes con derecho.
  data taxpayers_sharing_deduction content integer

declaration structure CanariasChildcareExpense:
  # Art. 12.1: cantidades satisfechas por la custodia en guarderías autorizadas de
  # descendientes menores de tres años.
  data deductible_expenses content money
  # Art. 12.3: «la deducción y el límite a la misma en el periodo impositivo en el que el
  # niño cumpla los 3 años se calcularán de forma proporcional al número de meses en que se
  # cumplan los requisitos».
  data months_meeting_requirements content integer
  data taxpayers_sharing_deduction content integer

declaration scope CanariasFosterCareDeduction:
  # Art. 11 bis.1: 330 euros por cada menor en régimen de acogimiento familiar de urgencia,
  # temporal o permanente.
  input fostered_minors content list of CanariasFosteredMinor
  internal foster_care_amounts content list of decimal
  output foster_care_deduction content money

declaration scope CanariasChildcareDeduction:
  # Art. 12.1: el 18 % de las cantidades satisfechas por gastos de custodia en guarderías
  # autorizadas, con un máximo de 530 euros anuales por cada descendiente.
  input childcare_expenses content list of CanariasChildcareExpense
  # Art. 12.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal period_share content decimal
  internal childcare_amounts content list of decimal
  output childcare_deduction content money
```
