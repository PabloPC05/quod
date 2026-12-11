> Module Catalonia_birth_and_foster_deductions
> Using Fiscal_types

# W2-CT-03 — Deducción por nacimiento o adopción de un hijo o de una hija o por acogimiento (art. 612-1)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-03`; artículos: Cataluña 612-1). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b5f7859a18fd05b94af43fb702cf181d27d0e72533c5fba2430cac5e0fbf7345`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaBirthOrAdoptionDeduction:
  # Art. 612-1.1 del Decreto Legislativo 1/2024: 300 euros en la declaración conjunta de
  # los progenitores (letra a), 150 euros para cada progenitor en la declaración individual
  # (letra b) y 300 euros en la declaración del progenitor de una familia monoparental
  # (letra c).
  input filing_mode content Fiscal_types.FilingMode
  input single_parent_family content boolean
  # Art. 612-1.1 y 2: hijos e hijas nacidos, adoptados o acogidos en el período impositivo.
  input children_born_or_adopted_in_period content integer
  # Art. 612-1.2 y 3: menores en acogimiento familiar, excluidos los adoptados en el
  # período, porque «la deducción por adopción es incompatible con la deducción por
  # acogimiento».
  input fostered_minors_not_adopted_in_period content integer
  # Cuantías del apartado 1, en `money` y sin prorrateo posterior: la letra b) ya reparte
  # los 300 euros de la conjunta entre los dos progenitores.
  internal joint_declaration_amount content money
  internal individual_declaration_amount content money
  internal single_parent_family_amount content money
  internal amount_per_child content money
  internal children_generating_deduction content integer
  output birth_or_adoption_deduction content money
  output foster_care_deduction content money
```
