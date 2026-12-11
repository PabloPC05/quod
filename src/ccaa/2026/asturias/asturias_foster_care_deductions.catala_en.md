> Module Asturias_foster_care_deductions
> Using Fiscal_types

# W2-AS-05 — Acogimiento no remunerado de mayores de 65 años y acogimiento familiar de menores (arts. 3 y 13)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-05`; artículos: Asturias 3, Asturias 13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f8321e809ca74b0ee6b38e229e271ee943700133a2f0e769e65403c282e4b426`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasNonRemuneratedFosterCareDeduction:
  # Art. 3.1: 500 euros por cada persona mayor de 65 años que conviva con el contribuyente
  # durante más de 183 días al año en régimen de acogimiento sin contraprestación.
  # Art. 3.2: no hay deducción si el acogedor o el acogido perciben ayudas del Principado
  # por causa del acogimiento ni si media parentesco de consanguinidad o afinidad de grado
  # igual o inferior al tercero; ambos hechos los acredita el llamador y llegan filtrados en
  # `fostered_elderly_cohabitation_days`.
  # Art. 3.3: base imponible no superior a 26.000 euros en individual ni a 37.000 en
  # conjunta. Art. 3.4: prorrateo por partes iguales entre los contribuyentes que convivan
  # con el acogido.
  input fostered_elderly_cohabitation_days content list of integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal entitled_persons content integer
  internal sharing_share content decimal
  output non_remunerated_foster_care_deduction content money

declaration scope AsturiasFamilyFosterCareDeduction:
  # Art. 13.1: 500 euros por cada menor en régimen de acogimiento familiar, con exclusión
  # de los que tengan finalidad preadoptiva, si convive con él 183 días durante el período
  # impositivo; 250 euros si el tiempo de convivencia es superior a 90 e inferior a 183
  # días. Art. 13.2: prorrateo por partes iguales entre los contribuyentes con derecho.
  input fostered_minors_cohabitation_days content list of integer
  input taxpayers_sharing_deduction content integer
  internal amount_per_minor content list of decimal
  internal sharing_share content decimal
  output family_foster_care_deduction content money
```
