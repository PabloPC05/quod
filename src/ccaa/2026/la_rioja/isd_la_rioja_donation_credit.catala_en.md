> Module Isd_la_rioja_donation_credit
> Using Isd_state_tariff_and_tax

# W8-LR-08 · ISD 2026 · La Rioja · Donaciones · parentesco y convivencia

## `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1067-1079`

###### Artículo 41. Deducción en adquisiciones inter vivos.

1\. En las adquisiciones inter vivos de los sujetos pasivos incluidos en los grupos I y II de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una deducción del 99 % de la cuota tributaria derivada de las mismas.

Será requisito necesario para la aplicación de esta deducción que la donación o cualquier otro negocio jurídico gratuito e inter vivos se formalice en documento notarial.

Este requisito no se exigirá cuando se trate de la percepción de cantidades por los beneficiarios de contratos de seguros sobre la vida, cuando el contratante sea persona distinta del beneficiario. Tampoco se exigirá cuando la donación sea en metálico, siempre que la entrega se haya realizado mediante transferencia bancaria y, en el plazo de treinta días hábiles desde que se produjo dicha entrega, se presente la correspondiente autoliquidación, acompañada de justificante de la transferencia bancaria y de documento privado en el que se formalice la transmisión y en el que conste la manifestación que se indica en el apartado siguiente del presente artículo.

2\. Cuando el objeto de la donación de cualquier otro negocio jurídico a título gratuito e inter vivos sea metálico o cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la deducción solo resultará aplicable cuando el origen de los fondos esté debidamente justificado, siempre que, además, se haya manifestado en el propio documento en que se formalice la transmisión el origen de dichos fondos.

3\. Los efectos tributarios previstos en este artículo serán de aplicación a las personas que, cualesquiera fuera su relación, hayan mantenido una convivencia estable en el mismo domicilio durante, al menos, los quince años inmediatamente anteriores a la fecha de devengo del impuesto, lo que podrá acreditarse por cualquier medio de prueba válido en derecho que lo demuestre de manera inequívoca, sin perjuicio de la posibilidad de comprobación administrativa.

Cuando concurran circunstancias que necesariamente exijan la ruptura o interrupción de la convivencia por el traslado a centros que proporcionan alojamiento y atención asistencial, integral y continuada a personas que, por alguna circunstancia, no pueden permanecer en su hogar, se exigirá que al menos diez de los quince años haya habido una convivencia estable en el mismo domicilio.

## Contrato de cálculo · ADR 083

Se acumulan bases ya depuradas por pareja y acto de los tres años anteriores. La cuota estatal sirve de comprobación al céntimo. La cuota actual se prorratea sin redondeo intermedio. La transferencia documentada y el seguro pueden dispensar de escritura. Se comprueba aparte el origen de los fondos.

Remisiones de entrada del expediente · `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1117-1119`, `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1129-1131`.

```catala-metadata
declaration scope IsdLaRiojaDonationAccumulation:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money

declaration scope IsdLaRiojaDonationSettlement:
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input gross_tax content money
  input multiplier_coefficient content decimal
  input excess_reduction content money
  input state_tax_liability content money
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input cohabitation_years content integer
  input necessary_care_transfer content boolean
  input notarial_document content boolean
  input insurance_with_distinct_beneficiary content boolean
  input cash_gift content boolean
  input article_12_assets content boolean
  input bank_transfer content boolean
  input receipt_and_private_document content boolean
  input business_days_to_filing content integer
  input source_of_funds_proven content boolean
  input source_of_funds_declared content boolean
  output tax_liability content money
  output regional_deduction_amount content money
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
             notarized content boolean, insurance content boolean, cash content boolean,
             deposits content boolean, transfer content boolean, documents content boolean,
             business_days content integer, proven content boolean, declared content boolean
  equals
    let private_transfer equals cash and transfer and documents and business_days <= 30 in
    let form_met equals notarized or insurance or private_transfer in
    let origin_met equals if cash or deposits then proven and declared else true in
    if close_relative and form_met and origin_met then 1.0 else 0.0

scope IsdLaRiojaDonationAccumulation:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals
    money of ((decimal of reduced_taxable_base) + (decimal of accumulated_previous_taxable_bases))

scope IsdLaRiojaDonationSettlement:
  assertion reduced_taxable_base >= $0 and theoretical_taxable_base >= reduced_taxable_base
  assertion gross_tax >= $0 and multiplier_coefficient >= 0.0 and excess_reduction >= $0
  assertion state_deductions >= $0 and state_tax_liability >= $0
  assertion state_tax_liability =
    money of (corrected_tax of gross_tax, multiplier_coefficient, excess_reduction)
  assertion cohabitation_years >= 0
  assertion business_days_to_filing >= 0

  definition tax_liability equals
    money of (current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base)

  definition regional_deduction_amount equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let fraction equals
      eligible_fraction of (relationship_group = GroupI or relationship_group = GroupII
        or cohabitation_years >= 15 or (necessary_care_transfer and cohabitation_years >= 10)), notarial_document,
        insurance_with_distinct_beneficiary, cash_gift, article_12_assets, bank_transfer,
        receipt_and_private_document, business_days_to_filing,
        source_of_funds_proven, source_of_funds_declared in
    let benefit equals Decimal.min of balance, (liability * fraction * 99%) in
    money of benefit

  definition net_tax equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let fraction equals
      eligible_fraction of (relationship_group = GroupI or relationship_group = GroupII
        or cohabitation_years >= 15 or (necessary_care_transfer and cohabitation_years >= 10)), notarial_document,
        insurance_with_distinct_beneficiary, cash_gift, article_12_assets, bank_transfer,
        receipt_and_private_document, business_days_to_filing,
        source_of_funds_proven, source_of_funds_declared in
    let benefit equals Decimal.min of balance, (liability * fraction * 99%) in
    money of (balance - benefit)
```
