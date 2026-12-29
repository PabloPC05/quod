> Module Isd_castilla_y_leon_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-CL-09 · ISD 2026 · Castilla y León · Donaciones · bonificación y procedencia

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:718-724`

###### Artículo 20 bis. Bonificación en adquisiciones «inter vivos».

1\. En la cuota del impuesto sobre sucesiones y donaciones derivada de adquisiciones lucrativas «inter vivos», se aplicará una bonificación del 99 por 100 siempre que el adquirente sea cónyuge, descendiente o adoptado, o ascendiente o adoptante del donante.

2\. Será requisito necesario para la aplicación de esta bonificación que la donación se formalice en documento público.

3\. Cuando la donación sea en metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la bonificación sólo será aplicable cuando el origen de los fondos donados esté debidamente justificado y se manifieste, en el propio documento público en que se formalice la transmisión, el origen de dichos fondos.

## Contrato de cálculo · ADR 083

Se acumulan bases ya depuradas por pareja y acto de los tres años anteriores. La cuota estatal sirve de comprobación al céntimo. La cuota actual se prorratea sin redondeo intermedio. La prueba y la mención del origen se verifican por separado cuando corresponden.

Remisiones de entrada del expediente · `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:734-758`.

```catala-metadata
declaration scope IsdCastillaYLeonDonationAccumulation:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money

declaration scope IsdCastillaYLeonDonationSettlement:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input multiplier_coefficient content decimal
  input excess_reduction content money
  input state_tax_liability content money
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input public_document content boolean
  input cash_or_article_12_assets content boolean
  input source_of_funds_proven content boolean
  input source_of_funds_declared content boolean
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
             documented content boolean, monetary content boolean, proven content boolean,
             declared content boolean
  equals
    if close_relative and documented and (if monetary then proven and declared else true)
    then 1.0 else 0.0

scope IsdCastillaYLeonDonationAccumulation:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals
    money of ((decimal of reduced_taxable_base) + (decimal of accumulated_previous_taxable_bases))

scope IsdCastillaYLeonDonationSettlement:
  assertion reduced_taxable_base >= $0 and theoretical_taxable_base >= reduced_taxable_base
  assertion gross_tax >= $0 and multiplier_coefficient >= 0.0 and excess_reduction >= $0
  assertion state_deductions >= $0 and state_tax_liability >= $0
  assertion state_tax_liability =
    money of (corrected_tax of gross_tax, multiplier_coefficient, excess_reduction)

  definition tax_liability equals
    money of (current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base)

  definition regional_bonus_amount equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let fraction equals
      eligible_fraction of (relationship_group = GroupI or relationship_group = GroupII), public_document,
        cash_or_article_12_assets, source_of_funds_proven, source_of_funds_declared in
    let benefit equals Decimal.min of balance, (liability * fraction * 99%) in
    money of benefit

  definition net_tax equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let fraction equals
      eligible_fraction of (relationship_group = GroupI or relationship_group = GroupII), public_document,
        cash_or_article_12_assets, source_of_funds_proven, source_of_funds_declared in
    let benefit equals Decimal.min of balance, (liability * fraction * 99%) in
    money of (balance - benefit)
```
