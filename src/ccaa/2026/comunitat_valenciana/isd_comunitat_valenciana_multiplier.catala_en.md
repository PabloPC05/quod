> Module Isd_comunitat_valenciana_multiplier
> Using Isd_state_tariff_and_tax

# W8-CV-08 · ISD 2026 · Comunitat Valenciana · patrimonio preexistente y cuota corregida

```catala-metadata
declaration scope IsdComunitatValencianaMultiplier:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input preexisting_wealth content money
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  output multiplier_coefficient content decimal
  output tax_with_multiplier content money
  output excess_reduction content money
  output theoretical_tax_liability content money
  output tax_liability content money
```

## CCAA_COMUNITAT_VALENCIANA 12 · sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:1304-1314

###### Artículo 12. Cuota tributaria.

La cuota tributaria se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador que corresponda de entre los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco, señalado en el artículo 20, de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones:

| Patrimonio preexistente – Euros | I y II | III | IV |
| --- | --- | --- | --- |
| Patrimonio preexistente – Euros | Grupos del artículo 20 | Grupos del artículo 20 | Grupos del artículo 20 |
| De 0 a 390.657,87. | 1,0000 | 1,5882 | 2,0000 |
| De 390.657,87 a 1.965.309,58. | 1,0500 | 1,6676 | 2,1000 |
| De 1.965.309,58 a 3.936.629,28. | 1,1000 | 1,7471 | 2,2000 |
| De más de 3.936.629,28. | 1,2000 | 1,9059 | 2,4000 |

## W8-CV-08 · ADR 082

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope IsdComunitatValencianaMultiplier:
  assertion reduced_taxable_base <= theoretical_taxable_base

  definition multiplier_coefficient equals
    let low equals preexisting_wealth <= $390,657.87 in
    let middle equals preexisting_wealth <= $1,965,309.58 in
    let high equals preexisting_wealth <= $3,936,629.28 in
    if relationship_group = GroupIII then
      (if low then 1.5882 else if middle then 1.6676 else if high then 1.7471 else 1.9059)
    else if relationship_group = GroupIV then
      (if low then 2.0000 else if middle then 2.1000 else if high then 2.2000 else 2.4000)
    else (if low then 1.0000 else if middle then 1.0500 else if high then 1.1000 else 1.2000)

  definition tax_with_multiplier equals $1 * ((positive of gross_tax) * multiplier_coefficient)
  definition excess_reduction equals $0.00
  definition theoretical_tax_liability equals tax_with_multiplier
  definition tax_liability equals
    if theoretical_taxable_base <= $0.00 then $0.00
    else $1 * ((positive of gross_tax) * multiplier_coefficient
      * (positive of reduced_taxable_base) / (decimal of theoretical_taxable_base))
```
