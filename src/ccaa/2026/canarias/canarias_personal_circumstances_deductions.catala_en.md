> Module Canarias_personal_circumstances_deductions
> Using Fiscal_types

# W2-CA-12 — Deducciones por discapacidad y edad del contribuyente y por familias monoparentales

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-12`; artículos: Canarias 11, Canarias 11 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6182c5f77347e107bc1e4f72bd65df325661a26e525d4e7d7cfaf4c030567244`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CanariasTaxpayerCircumstance:
  # Art. 11.1.a): discapacidad igual o superior al 33 %.
  data disability_level content Fiscal_types.DisabilityLevel
  # Art. 11.1.b): mayor de 65 años a la fecha de devengo (art. 2.2).
  data completed_age content integer

declaration scope CanariasTaxpayerCircumstancesDeduction:
  # Art. 11.1: 400 euros por cada contribuyente con discapacidad igual o superior al 33 % y
  # 160 euros por cada contribuyente mayor de 65 años, cuantías compatibles entre sí.
  input taxpayers content list of CanariasTaxpayerCircumstance
  # Art. 11.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal circumstance_amounts content list of money
  output taxpayer_circumstances_deduction content money

declaration scope CanariasSingleParentFamilyDeduction:
  # Art. 11 ter.1: cantidad única de 133 euros para el contribuyente que tenga a su cargo
  # descendientes y no conviva con otra persona distinta de ellos.
  input dependent_descendants_count content integer
  input cohabits_with_other_people content boolean
  # Art. 11 ter.3: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 11 ter.4: «se entenderá que ha existido convivencia cuando tal situación se haya
  # producido durante al menos 183 días al año».
  input cohabitation_days_in_period content integer
  internal income_limit_met content boolean
  internal cohabitation_condition_met content boolean
  output single_parent_family_deduction content money
```
