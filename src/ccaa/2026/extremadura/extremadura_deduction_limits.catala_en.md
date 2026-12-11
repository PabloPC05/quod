> Module Extremadura_deduction_limits
> Using Fiscal_types

# W2-EX-15 — Límites de renta de las deducciones autonómicas y aplicación de las deducciones

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-15`; artículos: Extremadura 12, Extremadura 12 bis, Extremadura 13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c8978d45c78c83acc0a4572239179f0a96743f1e3efe4744b0b155219af1516a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraDeductionsIncomeLimit:
  # Arts. 3.1, 3 bis.2, 5.1.b), 6.1.f), 7.1, 8.1.d), 9.1.f), 10, 11 ter.2, 11 quater.1.d) y
  # 11 nonies.3: suma de las bases imponibles general y del ahorro del contribuyente.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 bis: no existirá ningún límite en las bases imponibles para los contribuyentes con
  # residencia habitual en municipios y entidades locales menores con población inferior a 3.000
  # habitantes que formen parte de una familia numerosa o sean ascendientes separados legalmente,
  # o sin vínculo matrimonial, con dos hijos.
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  # 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.
  output applicable_income_limit content money
  output article_12_bis_applies content boolean
  output income_limit_met content boolean
```
