> Module Bizkaia_descendants_deduction
> Using Fiscal_types

# W2-BI-18 — Deducción por descendientes, anualidades por alimentos y determinación de la situación personal y familiar (arts. 79, 80 y 84)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-18`; artículos: Bizkaia 79, Bizkaia 80, Bizkaia 84). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9e10056cf7523a550756900fd22ad44835080ec6a7ba574c4a8c1228419de44e`) al implementar el bloque `catala`.

```catala-metadata
declaration structure BizkaiaDescendant:
  # Art. 79: edad, convivencia, rentas y autoliquidación deciden el derecho; la posición da la
  # cuantía del apartado 1 y el menor de seis años el complemento del apartado 2.
  data age content integer
  data coexists_with_taxpayer content boolean
  data income_above_minimum_wage content boolean
  data files_own_tax_return content boolean
  data generates_disability_deduction content boolean
  data shares_family_unit_with_high_income content boolean
  # Art. 80: anualidades por alimentos satisfechas por decisión judicial en exclusiva.
  data alimony_paid content money

declaration scope BizkaiaDescendantsDeduction:
  input descendants content list of BizkaiaDescendant
  input minimum_wage content money
  # Art. 79.4: ascendientes del mismo grado con los que convive el descendiente.
  input ascendants_sharing_the_deduction content integer
  internal deductible_descendants content list of BizkaiaDescendant
  output descendant_ordinal_amount content money
  output descendants_deduction content money

declaration scope BizkaiaDescendantsAlimonyDeduction:
  # Art. 80: 15 % de las cantidades abonadas, con el límite por descendiente del 30 % de la
  # deducción del art. 79.1 que le corresponda.
  input descendants content list of BizkaiaDescendant
  input descendant_ordinal_amount content money
  output alimony_deduction content money
```
