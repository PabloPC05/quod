> Module Isd_castilla_y_leon_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-CL-05 · ISD 2026 · Castilla y León · Sucesiones · bonificación y seguros acumulados

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:660-662`

###### Artículo 17 bis. Bonificación en adquisiciones «mortis causa».

En la cuota del impuesto sobre sucesiones y donaciones derivada de adquisiciones lucrativas «mortis causa» y de cantidades percibidas por los beneficiarios de seguros sobre la vida que se acumulen al resto de los bienes y derechos que integran la porción hereditaria, se aplicará una bonificación del 99 por 100 siempre que el adquirente sea cónyuge, descendiente o adoptado, o ascendiente o adoptante del causante.

## Contrato de cálculo · ADR 083

Se acumulan bases ya depuradas por pareja y acto de los cuatro años anteriores. La cuota estatal sirve de comprobación al céntimo. La cuota actual se prorratea sin redondeo intermedio. La fracción elegible separa los seguros acumulados. El certificado del art. 45 se recaba en el expediente.

Remisiones de entrada del expediente · `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:734-758`, `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:1209-1211`.

```catala-metadata
declaration scope IsdCastillaYLeonInheritanceAccumulation:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money

declaration scope IsdCastillaYLeonInheritanceSettlement:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input multiplier_coefficient content decimal
  input excess_reduction content money
  input state_tax_liability content money
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input eligible_inheritance_share content decimal
  output tax_liability content money
  output regional_bonus_amount content money
  output net_tax content money
```

```catala
declaration corrected_tax content decimal
  depends on gross content money, coefficient content decimal, excess content money
  equals Decimal.max of 0.0, ((decimal of gross) * coefficient - (decimal of excess))

declaration current_tax content decimal
  depends on gross content money, coefficient content decimal, excess content money,
             current_base content money, total_base content money
  equals
    if total_base = $0 then 0.0
    else (corrected_tax of gross, coefficient, excess)
         * (decimal of current_base) / (decimal of total_base)

declaration eligible_fraction content decimal
  depends on close_relative content boolean,
             inherited_share content decimal
  equals if close_relative then inherited_share else 0.0

scope IsdCastillaYLeonInheritanceAccumulation:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals
    money of ((decimal of reduced_taxable_base) + (decimal of accumulated_previous_taxable_bases))

scope IsdCastillaYLeonInheritanceSettlement:
  assertion reduced_taxable_base >= $0 and theoretical_taxable_base >= reduced_taxable_base
  assertion gross_tax >= $0 and multiplier_coefficient >= 0.0 and excess_reduction >= $0
  assertion state_deductions >= $0 and state_tax_liability >= $0
  assertion state_tax_liability =
    money of (corrected_tax of gross_tax, multiplier_coefficient, excess_reduction)
  assertion eligible_inheritance_share >= 0.0 and eligible_inheritance_share <= 1.0

  definition tax_liability equals
    money of (current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base)

  definition regional_bonus_amount equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let fraction equals
      eligible_fraction of (relationship_group = GroupI or relationship_group = GroupII), eligible_inheritance_share in
    let benefit equals Decimal.min of balance, (liability * fraction * 99%) in
    money of benefit

  definition net_tax equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let fraction equals
      eligible_fraction of (relationship_group = GroupI or relationship_group = GroupII), eligible_inheritance_share in
    let benefit equals Decimal.min of balance, (liability * fraction * 99%) in
    money of (balance - benefit)
```
