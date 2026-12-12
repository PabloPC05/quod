> Module Bizkaia_care_deductions
> Using Fiscal_types

# W2-BI-21 — Deducciones por cuidado de menores, reincorporación tras el cuidado y paralización por cuidado de descendientes (arts. 83 bis, 83 ter y 83 quater)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-21`; artículos: Bizkaia 83 bis, Bizkaia 83 ter, Bizkaia 83 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d12aca81520b90f58379a7ad958cfd708dd9536190aa1517a7f11067c394fddc`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaCareDeduction:
  # Art. 83 bis: 250 euros, o 500 si la persona cuidadora es profesional del cuidado, con
  # prorrateo por partes iguales entre los contribuyentes con derecho.
  input indefinite_home_employee_contract content boolean
  input professional_caregiver content boolean
  input contract_or_termination_days content integer
  input taxpayers_sharing_the_deduction content integer
  output care_deduction content money

declaration scope BizkaiaReincorporationDeduction:
  # Art. 83 ter: 1.500 euros por año de paralización, 50 % más en partos múltiples, prorrateo
  # por reducción de jornada (67 % / 85 %), por días y por mitades entre progenitoras.
  input years_of_pause content integer
  input multiple_birth_or_adoption content boolean
  input worked_jornada_percentage content decimal
  input pause_days_in_the_period content integer
  input days_in_the_year content integer
  input parents_coexisting_with_the_minor content integer
  output reincorporation_deduction content money

declaration scope BizkaiaCarePauseDeduction:
  # Art. 83 quater: hasta 200 euros por año, con el mismo incremento y los mismos prorrateos.
  input years_of_pause content integer
  input multiple_birth_or_adoption content boolean
  input worked_jornada_percentage content decimal
  input pause_days_in_the_period content integer
  input days_in_the_year content integer
  input taxpayers_sharing_the_deduction content integer
  output care_pause_deduction content money
```
