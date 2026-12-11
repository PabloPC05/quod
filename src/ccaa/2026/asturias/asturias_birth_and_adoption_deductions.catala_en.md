> Module Asturias_birth_and_adoption_deductions
> Using Fiscal_types

# W2-AS-08 — Adopción internacional, partos múltiples y nacimiento de segundo y sucesivos hijos en concejos (arts. 9, 10 y 14 quáter)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-08`; artículos: Asturias 9, Asturias 10, Asturias 14 quáter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6e29158a711b2c466ecf10ad924da74b7380dfa72f345a71bba761a902aaedec`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasInternationalAdoptionDeduction:
  # Art. 9.1: 1.500 euros por cada hijo adoptado en el período impositivo, en los supuestos
  # de adopción internacional de la Ley 54/2007, siempre que el menor conviva con el
  # declarante. Art. 9.2: la adopción se entiende realizada en el ejercicio de la
  # inscripción en el Registro Civil español o, si no es necesaria, de la resolución
  # judicial o administrativa; ese hecho lo resuelve el llamador.
  # Art. 9.3: prorrateo por partes iguales en la declaración de cada contribuyente con
  # derecho que tribute individualmente.
  input internationally_adopted_children content integer
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output international_adoption_deduction content money

declaration scope AsturiasMultipleBirthDeduction:
  # Art. 10.1: 1.000 euros por hijo nacido o adoptado en el período impositivo en que se
  # lleve a cabo el nacimiento o la adopción, como consecuencia de partos múltiples o de
  # dos o más adopciones constituidas en la misma fecha. Art. 10.3: el menor ha de convivir
  # con el progenitor o adoptante y, en matrimonios o uniones de hecho, la deducción se
  # prorratea por partes iguales cuando se presenta declaración individual. Las
  # circunstancias se entienden referidas a la fecha de devengo.
  input multiple_birth_children content integer
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope AsturiasDepopulationBirthDeduction:
  # Art. 14 quáter.1: 300 euros por cada segundo hijo y sucesivos nacido o adoptado en el
  # período impositivo, siempre que el menor conviva con el declarante y este tenga su
  # residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica
  # según el Decreto 83/2025. Art. 14 quáter.2: prorrateo por partes iguales en la
  # declaración de cada contribuyente con derecho que tribute individualmente.
  # Art. 14 quáter.3: base imponible no superior a 35.000 euros en individual ni a 45.000 en
  # conjunta. Art. 14 quáter.4 está suprimido.
  input second_and_later_children_born content integer
  input residence_in_depopulation_risk_council content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output depopulation_birth_deduction content money
```
