> Module Navarre_joint_filing

# W2-NA-44 — Elementos, compensación de partidas negativas y reglas especiales de la conjunta (arts. 73, 74 y 75)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-44`; artículos: CCAA_NAVARRA 73, CCAA_NAVARRA 74, CCAA_NAVARRA 75). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `43b7a7409b04b07803956063ade361da709f83cf512dd1c991036fc55a28dcd2`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreJointFiling:
  # Art. 73.1 y 73.3: cada miembro computa sus rentas por separado y la cuota íntegra de la
  # unidad es la suma de las cuotas individuales.
  input member_general_taxable_base content list of money
  input member_savings_taxable_base content list of money
  # Art. 73.2 y 74: compensación de bases y saldos negativos de los miembros.
  input member_negative_balances content list of money
  # Art. 73.4: la deducción por mínimo personal que corresponda a cada hijo no puede exceder de su
  # cuota íntegra individual.
  input member_gross_tax content list of money
  # Art. 75 regla 1.ª: el límite de rentas del art. 62.2 es de 60.000 euros para el conjunto.
  input family_unit_income content money
  # Art. 75 regla 4.ª: 668 euros de incremento del mínimo personal en las unidades del art. 71.1.c).
  input single_parent_family_unit content boolean
  input both_parents_cohabit content boolean
  input shared_custody content boolean
  internal member_quota_sum content decimal
  output family_unit_gross_tax content money
  output article_75_minimum_personal_increment content money
  output article_62_2_income_limit content money
```
