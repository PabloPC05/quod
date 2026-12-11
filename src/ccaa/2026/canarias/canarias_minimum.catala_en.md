> Module Canarias_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-CA-02 — Mínimo personal y familiar autonómico: contribuyente, descendientes, ascendientes y discapacidad

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-02`; artículos: Canarias 18 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `350d53deca3df833843a44def78ed97678f8391a51a25aba6216057280e858e1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CanariasTaxpayerAllowance:
  # Arts. 57 y 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 18 quater.Uno: 5.606 euros; 1.162 euros más si la edad es superior a 65 años y
  # 1.414 euros adicionales si es superior a 75 años.
  internal taxpayer_age content integer
  internal over_65_increase content money
  internal over_75_increase content money
  output regional_taxpayer_personal_allowance content money

declaration scope CanariasDescendantsAllowance:
  # Arts. 58 y 61 LIRPF: la lista llega depurada por Minimo_personal
  # (AllowanceGeneratingDescendants, W1-11) con los requisitos del derecho al mínimo, así
  # que este módulo solo sustituye las cuantías del art. 18 quater.Dos.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Art. 18 quater.Dos, párrafo último: 2.828 euros de aumento cuando el descendiente es
  # menor de tres años o está en la ventana de adopción o acogimiento del art. 58.2,
  # párrafo segundo, de la LIRPF (el art. 18 quater sustituye cuantías, no supuestos).
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope CanariasAscendantsAllowance:
  # Art. 18 quater.Tres: 1.162 euros por ascendiente y 1.414 euros más si es mayor de 75
  # años; arts. 59 y 61 LIRPF para el resto de requisitos.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  output regional_ascendants_allowance content money

declaration scope CanariasDisabilityAllowance:
  # Art. 18 quater.Cuatro: 3.030 euros con discapacidad igual o superior al 33 %, 9.090 con
  # discapacidad igual o superior al 65 %, y 3.030 más en concepto de gastos de asistencia.
  input accrual_date content date
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_requires_assistance_or_reduced_mobility content boolean
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal taxpayer_disability_allowance content money
  internal descendants_disability_allowance content money
  internal ascendants_disability_allowance content money
  output regional_disability_allowance content money

declaration scope CanariasPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar autonómico es la suma de los cuatro.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```
