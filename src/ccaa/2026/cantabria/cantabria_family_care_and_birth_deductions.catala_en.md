> Module Cantabria_family_care_and_birth_deductions
> Using Fiscal_types

# W2-CB-04 — Deducción por cuidado de familiares y deducción por nacimiento o adopción de hijos (arts. 2.2 y 2.10)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-04`; artículos: Cantabria 2.2, Cantabria 2.10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `de433e601c860976dfb1f04f50f1cebe21113beef67fc2a580528a50a2d98994`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaFamilyCareDeduction:
  # Art. 2.2: «El contribuyente podrá deducir 100 euros por cada descendiente menor de tres años,
  # por cada ascendiente mayor de setenta, y por cada ascendiente, descendiente, cónyuge o
  # hermano con discapacidad física, psíquica o sensorial que tenga un grado de discapacidad igual
  # o superior al 65 por ciento».
  # El Manual 2025 concreta que un descendiente menor de tres años con ese grado genera las dos
  # cuantías: «procederá aplicar una deducción de 100 euros por descendiente y otros 100 euros por
  # discapacidad», de modo que se suma en el contador de discapacidad y en el del menor de tres.
  input descendants_under_three content integer
  input ascendants_over_seventy content integer
  input relatives_with_disability_at_least_65 content integer
  internal family_members_count content integer
  output family_care_deduction content money

declaration structure CantabriaBirthOrAdoption:
  # Art. 2.10: hijo cuyo nacimiento o adopción genera la deducción en el período (el del
  # nacimiento o adopción y los dos siguientes): «en el ejercicio en que se produzca y los dos
  # siguientes».
  data child_with_disability_at_least_33 content boolean

declaration scope CantabriaBirthOrAdoptionDeduction:
  # Art. 2.10: «El contribuyente se podrá deducir 1.400 euros por nacimiento o adopción de hijos,
  # en el ejercicio en que se produzca y los dos siguientes, prorrateándose por mitad a cada
  # progenitor o adoptante en caso de declaración individual». «La deducción se incrementará hasta
  # 1.600 euros en el caso del nacimiento o la adopción de un hijo con un grado de discapacidad
  # igual o superior al 33 %».
  input children content list of CantabriaBirthOrAdoption
  # Art. 2.10: la mitad de la cuantía en declaración individual. La fracción se acota en [0, 1]
  # (ADR 003 §4.1 y §3.e.2). El Manual 2025 precisa que la mitad se aplica aunque el otro
  # progenitor no tenga derecho a la deducción.
  input prorated_share content decimal
  internal deduction_amount content decimal
  output birth_or_adoption_deduction content money
```
