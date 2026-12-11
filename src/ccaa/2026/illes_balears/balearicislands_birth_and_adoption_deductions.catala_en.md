> Module BalearicIslands_birth_and_adoption_deductions
> Using Fiscal_types

# W2-IB-12 — Deducción por nacimiento y deducción por adopción

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-12`; artículos: Illes Balears 6 ter, Illes Balears 6 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a3eb9ebb90ef4c896c2c74ad6efb48d1b7ed9536e916b046504c4762d8651676`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsBirthDeduction:
  # Art. 6 ter.1, en la redacción de la disposición final 67.11 de la Ley 4/2026: 900 euros por
  # el primer hijo o hija, 1.200 por el segundo, 1.500 por el tercero y 1.800 por el cuarto y
  # siguientes. El número de orden se determina con los hijos que convivan con el contribuyente
  # y den derecho al mínimo por descendientes en la fecha de devengo (apartado 2).
  input newborn_child_order content integer
  # Art. 6 ter.4 y 5: «el importe de la deducción que corresponda a cada uno de los que tienen
  # derecho a la deducción será del 50% de este importe» cuando concurran dos progenitores y no
  # opten por la conjunta. Es una fracción legal fija, no un prorrateo por número de
  # declarantes.
  input both_parents_entitled_and_separate_filing content boolean
  # Art. 6 ter.3.a): residencia fiscal en las Illes Balears el ejercicio anterior al del
  # nacimiento (hecho del llamador).
  # Art. 6 ter.3.b): «la base imponible total no supere el importe de 52.800 euros en el caso de
  # tributación individual y de 84.480 euros en el de tributación conjunta», incrementados en un
  # 20 % para familias numerosas o monoparentales del art. 7.7 de la Ley 8/2018. Por encima de
  # esos límites «tendrán derecho a aplicar el 50 % de la deducción correspondiente».
  input large_family_or_single_parent_category content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 6 ter.8: la deducción es incompatible con la percepción de ayudas y prestaciones
  # públicas de la comunidad autónoma por causa de nacimiento (hecho del llamador).
  input regional_birth_public_aid_received content boolean
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal full_deduction content decimal
  internal applicable_deduction content decimal
  output birth_deduction content money

declaration scope BalearicIslandsAdoptionDeduction:
  # Art. 6 quater.1, en la redacción de la disposición final 67.12 de la Ley 4/2026: 900 euros
  # por el primer hijo o hija, 1.200 por el segundo, 1.500 por el tercero y 1.800 por el cuarto
  # y siguientes, por cada adopción del periodo impositivo que dé derecho al mínimo por
  # descendientes.
  input adopted_child_order content integer
  # Art. 6 quater.3: «cuando concurran dos contribuyentes con derecho a la deducción y no opten
  # por la tributación conjunta, el importe se prorrateará entre estos a partes iguales».
  input taxpayers_sharing_deduction content integer
  # Art. 6 quater.5: límite de renta de 33.000 / 52.800 euros, incrementado en un 20 % para
  # familias numerosas o monoparentales del art. 7.7 de la Ley 8/2018.
  input large_family_or_single_parent_category content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 6 quater.7 y 8: la deducción se aplica en el periodo en que se inscribe la adopción en
  # el Registro Civil, no alcanza al hijo del cónyuge o de la pareja de hecho y es incompatible
  # con las ayudas autonómicas por causa de nacimiento (hechos del llamador).
  input regional_birth_public_aid_received content boolean
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal full_deduction content decimal
  output adoption_deduction content money
```
