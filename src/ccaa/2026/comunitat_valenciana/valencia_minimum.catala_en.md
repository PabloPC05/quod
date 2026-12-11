> Module Valencia_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-CV-02 — Mínimo personal y familiar autonómico (art. 2 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-02`; artículos: Valencia 2 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `040428047ee090d26570c821af0efa8f174667d436359b1197450fbda9e23b09`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaTaxpayerAllowance:
  # Art. 2 bis.1.a): «El mínimo del contribuyente será, con carácter general, de 6.105 euros
  # anuales». Art. 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  # Art. 2 bis.1.b): «Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se
  # aumentará en 1.265 euros anuales; si la edad es superior a 75 años, el mínimo se aumentará
  # adicionalmente en 1.540 euros anuales».
  output regional_taxpayer_personal_allowance content money

declaration scope ValenciaDescendantsAllowance:
  # Arts. 58 y 61 LIRPF: la lista llega ya depurada por Minimo_personal (AllowanceGenerating
  # Descendants, W1-11) con los requisitos de derecho al mínimo; este módulo solo sustituye las
  # cuantías del art. 2 bis.2: «2.640 euros anuales por el primer descendiente», «2.970 euros
  # anuales por el segundo», «4.400 euros anuales por el tercero», «4.950 euros anuales por el
  # cuarto y siguientes», y el aumento de 3.080 euros del art. 58.2.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope ValenciaAscendantsAllowance:
  # Art. 2 bis.3: 1.265 euros anuales y aumento de 1.540 euros del art. 59.2 LIRPF. La lista
  # llega depurada por Minimo_personal (AllowanceGeneratingAscendants, W1-11).
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope ValenciaDisabilityAllowance:
  # Art. 2 bis.4: «3.300 euros anuales cuando el contribuyente sea una persona con discapacidad»,
  # «9.900 euros anuales cuando ... acredite un grado de discapacidad igual o superior al 65 %»,
  # el aumento de 3.300 euros del párrafo segundo del art. 60.1 LIRPF y las mismas cuantías para
  # ascendientes y descendientes del art. 60.2.
  input contributor_disability_level content Fiscal_types.DisabilityLevel
  input contributor_requires_assistance_or_reduced_mobility content boolean
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal contributor_disability_minimum content money
  internal contributor_assistance_expenses content money
  internal disability_descendants content list of Minimo_personal.Descendant
  internal disability_ascendants content list of Minimo_personal.Ascendant
  internal descendants_prorated_disability_amounts content list of decimal
  internal ascendants_prorated_disability_amounts content list of decimal
  output regional_contributor_disability_allowance content money
  output regional_descendants_disability_allowance content money
  output regional_ascendants_disability_allowance content money
  output regional_disability_allowance content money

declaration scope ValenciaPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico = contribuyente + descendientes +
  # ascendientes + discapacidad, con los importes del art. 2 bis.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```
