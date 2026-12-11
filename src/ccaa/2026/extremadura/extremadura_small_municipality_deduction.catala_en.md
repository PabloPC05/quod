> Module Extremadura_small_municipality_deduction
> Using Fiscal_types

# W2-EX-10 — Deducción por residir habitualmente en municipios de menos de 3.000 habitantes

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-10`; artículos: Extremadura 11 ter). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `93445f641bd28e98bb4a86b5c7833734629bdc38782ffb5eb3e0763a427b44c6`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraSmallMunicipalityResidenceDeduction:
  # Art. 11 ter.1: 15 % de la cuota íntegra autonómica para los contribuyentes con residencia
  # habitual en municipios y entidades locales menores con población inferior a 3.000 habitantes.
  input regional_gross_tax content money
  # Art. 11 ter, «Particularidades en caso de tributación conjunta» (Manual práctico de Renta
  # 2025): el porcentaje se aplica sobre la parte de la cuota íntegra autonómica que corresponda
  # al contribuyente, proporcional a su base liquidable total.
  input filing_mode content Fiscal_types.FilingMode
  input contributor_total_taxable_base content money
  input family_unit_total_taxable_bases content money
  # Art. 11 ter.2 y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal attribution_share content decimal
  internal income_limit_met content boolean
  internal coefficient content decimal
  output small_municipality_residence_deduction content money
```
