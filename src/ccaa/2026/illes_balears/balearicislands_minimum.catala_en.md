> Module BalearicIslands_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-IB-02 — Incremento del 10 % del mínimo personal y familiar autonómico

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-02`; artículos: Illes Balears 2, LIRPF 57, LIRPF 58). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `fe20259bb7acdbe9dd2e4b1b65f3569a61983066d7731e40ad3516f17a1aab03`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsTaxpayerAllowance:
  # Arts. 57 y 61.3.ª LIRPF: la edad se determina a la fecha de devengo (ADR 001 y 002).
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 2.a) del Decreto Legislativo 1/2014: «Se incrementan en un 10 % los importes
  # correspondientes a los mínimos del contribuyente ... a) El mínimo del contribuyente mayor
  # de sesenta y cinco años y mayor de setenta y cinco años». El mínimo general del
  # contribuyente (5.550 euros) no está en la enumeración y no se incrementa.
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money

declaration scope BalearicIslandsDescendantsAllowance:
  # Arts. 58 y 61 LIRPF: la lista llega ya depurada por Minimo_personal
  # (AllowanceGeneratingDescendants, W1-11) con los requisitos del derecho al mínimo, así que
  # este módulo solo sustituye las cuantías que el art. 2.b) incrementa en un 10 %.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Art. 2.b): «El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y
  # siguientes descendientes»: 2.970, 4.400 y 4.950 euros. El mínimo por el primer
  # descendiente (2.400) y el aumento por menor de tres años (2.800) no se incrementan.
  internal regional_descendant_amounts content list of money
  # Prorrateo del art. 61.1.ª en `decimal`, con un único redondeo final (ADR 003 §3.c.1).
  internal regional_descendants_prorated_amounts content list of decimal
  output regional_descendants_allowance content money

declaration scope BalearicIslandsAscendantsAllowance:
  # Arts. 59 y 61 LIRPF: la lista llega depurada por Minimo_personal
  # (AllowanceGeneratingAscendants, W1-11); las cuantías son las del art. 2.c) incrementadas
  # en un 10 %: 1.265 euros, más 1.540 si el ascendiente es mayor de 75 años.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal regional_ascendant_amounts content list of money
  internal regional_ascendants_prorated_amounts content list of decimal
  output regional_ascendants_allowance content money

declaration scope BalearicIslandsDisabilityAllowance:
  # Art. 2.d) del Decreto Legislativo 1/2014 y art. 60 LIRPF: «El mínimo por discapacidad»,
  # incrementado en un 10 %: 3.300 euros por grado igual o superior al 33 % e inferior al
  # 65 %, 9.900 por grado igual o superior al 65 % y 3.300 más por ayuda de terceras personas
  # o movilidad reducida.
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

declaration scope BalearicIslandsPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF y art. 2 del Decreto Legislativo 1/2014: el mínimo autonómico es la suma
  # de los cuatro componentes anteriores.
  input regional_taxpayer_personal_allowance content money
  input regional_descendants_allowance content money
  input regional_ascendants_allowance content money
  input regional_disability_allowance content money
  output regional_personal_and_family_allowance content money
```
