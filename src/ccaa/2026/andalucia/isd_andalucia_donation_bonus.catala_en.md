> Module Isd_andalucia_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-AN-09 · ISD 2026 · Andalucía · Donaciones · espontaneidad y documento público

La base individual y el acumulado trienal tienen funciones distintas.
El historial excluye los títulos constitutivos. En metálico aplazado se recibe
la fecha de la primera entrega y la acreditación de una escritura única.
El beneficio se limita al saldo tras deducciones estatales. Beneficio y neto
se redondean por separado desde la cuota exacta.

Fuente literal de los artículos y remisiones del contrato (ADR 083 §3).
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`

###### Artículo 40. Bonificación en adquisiciones inter vivos.

1\. Los contribuyentes incluidos en los Grupos I y II de los previstos en el artículo 20.2.*a*) de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones, o en los supuestos de equiparaciones establecidos en el artículo 26, aplicarán una bonificación del 99% en la cuota tributaria derivada de adquisiciones *inter vivos*.

2\. La bonificación a que se refiere el apartado anterior será aplicable, exclusivamente, sobre la parte de la cuota que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo de forma espontánea, sin requerimiento previo de la Administración tributaria, y quedará sujeta a los siguientes requisitos:

a) En relación con aquellos elementos patrimoniales cuyas transmisiones no requieran para su eficacia el otorgamiento de documento público, el negocio jurídico a título gratuito e inter vivos deberá formalizarse en documento público, con la entrega simultánea del bien, cuando la base imponible del impuesto sea superior a 5.000 euros o su contravalor en moneda extranjera.

A estos efectos, se computarán todos los negocios jurídicos gratuitos e inter vivos efectuados por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo, quedando excluidas de este cómputo las transmisiones de aquellos elementos patrimoniales que requieran el otorgamiento de documento público para su eficacia.

b) Cuando el objeto de la donación o de cualquier otro negocio jurídico a título gratuito e *inter vivos* sea en metálico o cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio y la base imponible del impuesto sea superior a 5.000 euros o su contravalor en moneda extranjera, el documento público deberá formalizarse en el plazo máximo de un mes desde que se produjo la entrega y la bonificación solo resultará aplicable cuando el origen de los fondos esté debidamente justificado, y se manifieste el origen de dichos fondos en el propio documento público en que se formalice la transmisión.

En los supuestos de donaciones en metálico por una cuantía total determinada con entregas a plazos diferidas en el tiempo, la donación deberá formalizarse en una única escritura pública que contenga la totalidad de las entregas previstas. En estos casos, se entenderá cumplido el requisito de la entrega simultánea del bien, exigido en el párrafo a) de este apartado, cuando la primera entrega se produzca con la firma de la escritura o, en su defecto, cuando esta se otorgue en el plazo máximo de un mes desde que se efectuó dicha primera entrega.

###### Artículo 26. Mejora de las reducciones de la base imponible, coeficientes multiplicadores y bonificaciones de la cuota mediante equiparaciones.

1\. A los efectos establecidos en el apartado 2 de este artículo, se establecen las siguientes equiparaciones:

a) Las parejas o uniones de hecho inscritas en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras administraciones públicas se equipararán a los cónyuges.

b) Las personas objeto de un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptados.

c) Las personas que realicen un acogimiento familiar permanente y guarda con fines de adopción se equipararán a los adoptantes.

Se entiende por acogimiento familiar permanente y guarda con fines de adopción los constituidos con arreglo a la Ley 1/1998, de 20 de abril, de los Derechos y la Atención al Menor o norma que la sustituya y las disposiciones del Código Civil.

2\. Las equiparaciones previstas en el presente artículo se aplicarán a:

a) Las reducciones en la base imponible, coeficientes multiplicadores y bonificaciones en la cuota previstas en el Capítulo III del Título I de la presente Ley.

b) Las reducciones en la base imponible previstas en el artículo 20 de la Ley 29/1987, de 18 de diciembre, del impuesto sobre sucesiones y donaciones.

## Interfaz

```catala-metadata
declaration scope IsdAndaluciaDonationBonus:
  input current_tax_exact content decimal
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input taxable_base content money
  input spontaneous_share content decimal
  input constitutive_public_document content boolean
  input previous_non_formal_gifts content money
  input public_document_date content optional of date
  input delivery_date content date
  input simultaneous_delivery content boolean
  input cash_or_article_12_assets content boolean
  input source_of_funds_proven content boolean
  input source_of_funds_declared content boolean
  input cash_installments content boolean
  input single_deed_all_installments content boolean
  output regional_bonus_amount content money
  output net_tax content money
```

## Cálculo

```catala
declaration available_tax content decimal
  depends on current_tax content decimal, deductions content money
  equals Decimal.max of 0.0, (current_tax - (decimal of deductions))

declaration timely_deed content boolean
  depends on document content optional of date, delivery content date
  equals
    match document with pattern
    -- Absent: false
    -- Present content signed: signed >= delivery and signed <= (Date.add_round_down of delivery, 1 month)

declaration ordinary_delivery content boolean
  depends on base content money, prior content money, constitutive content boolean,
    document content optional of date, delivery content date, simultaneous content boolean
  equals
    constitutive or (decimal of base) + (decimal of prior) <= (decimal of $5,000)
      or (simultaneous and document = Present content delivery)

# La letra b) se contrasta con la base del acto, incluso si se cumple la letra a).
declaration gift_bonus content decimal
  depends on kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup,
    quota content decimal, share content decimal, delivery_valid content boolean,
    base content money, financial content boolean, proven content boolean,
    declared content boolean, document content optional of date, delivery content date
  equals
    let origin_valid equals
      if financial and base > $5,000 then proven and declared and (timely_deed of document, delivery)
      else true
    in
    if (kinship = GroupI or kinship = GroupII) and delivery_valid and origin_valid
    then 99% * quota * share else 0.0

scope IsdAndaluciaDonationBonus:
  assertion current_tax_exact >= 0.0 and state_deductions >= $0
  assertion previous_non_formal_gifts >= $0
  assertion spontaneous_share >= 0% and spontaneous_share <= 100%

  label ordinary_regional_bonus_amount
  definition regional_bonus_amount equals
    let delivery_valid equals ordinary_delivery of taxable_base, previous_non_formal_gifts,
      constitutive_public_document, public_document_date, delivery_date, simultaneous_delivery in
    let balance equals available_tax of current_tax_exact, state_deductions in
    let benefit equals gift_bonus of relationship_group, current_tax_exact, spontaneous_share,
      delivery_valid, taxable_base, cash_or_article_12_assets, source_of_funds_proven,
      source_of_funds_declared, public_document_date, delivery_date in
    $1 * (Decimal.min of balance, benefit)

  exception ordinary_regional_bonus_amount
  definition regional_bonus_amount under condition cash_installments
  consequence equals
    let delivery_valid equals cash_or_article_12_assets and single_deed_all_installments
      and (timely_deed of public_document_date, delivery_date) in
    let balance equals available_tax of current_tax_exact, state_deductions in
    let benefit equals gift_bonus of relationship_group, current_tax_exact, spontaneous_share,
      delivery_valid, taxable_base, cash_or_article_12_assets, source_of_funds_proven,
      source_of_funds_declared, public_document_date, delivery_date in
    $1 * (Decimal.min of balance, benefit)

  label ordinary_net_tax
  definition net_tax equals
    let delivery_valid equals ordinary_delivery of taxable_base, previous_non_formal_gifts,
      constitutive_public_document, public_document_date, delivery_date, simultaneous_delivery in
    let balance equals available_tax of current_tax_exact, state_deductions in
    let benefit equals gift_bonus of relationship_group, current_tax_exact, spontaneous_share,
      delivery_valid, taxable_base, cash_or_article_12_assets, source_of_funds_proven,
      source_of_funds_declared, public_document_date, delivery_date in
    $1 * (Decimal.max of 0.0, (balance - benefit))

  exception ordinary_net_tax
  definition net_tax under condition cash_installments
  consequence equals
    let delivery_valid equals cash_or_article_12_assets and single_deed_all_installments
      and (timely_deed of public_document_date, delivery_date) in
    let balance equals available_tax of current_tax_exact, state_deductions in
    let benefit equals gift_bonus of relationship_group, current_tax_exact, spontaneous_share,
      delivery_valid, taxable_base, cash_or_article_12_assets, source_of_funds_proven,
      source_of_funds_declared, public_document_date, delivery_date in
    $1 * (Decimal.max of 0.0, (balance - benefit))
```
