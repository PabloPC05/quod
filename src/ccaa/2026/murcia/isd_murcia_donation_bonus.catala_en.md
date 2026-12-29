> Module Isd_murcia_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-MU-07 · ISD 2026 · Región de Murcia · donaciones · beneficio en cuota

## `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:963-975`

Seis. Bonificaciones en la cuota.

De acuerdo con lo dispuesto en el artículo 48.1.d) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, en las adquisiciones inter vivos por sujetos pasivos incluidos en los grupos I, II y III del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una deducción autonómica del 99 % de la cuota que resulte después de aplicar las deducciones estatales y autonómicas que, en su caso, procedan.

Será requisito necesario para la aplicación de esta deducción que la donación se formalice en documento público.

Cuando la donación sea en metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la deducción solo resultará aplicable cuando el origen de los fondos donados esté debidamente justificado, siempre que, además, en el propio documento público en que se formalice la transmisión se haya manifestado el origen de dichos fondos.

Siete. Requisitos del documento público para la aplicación de determinados beneficios fiscales en la modalidad de donaciones.

En aquellos beneficios fiscales en que se exija que la adquisición se formalice en documento público, dicha formalización deberá realizarse durante el plazo de presentación del impuesto, de no haberse formalizado la operación originariamente en este tipo de documento.

No serán aplicables los beneficios fiscales que requieran de alguna mención expresa necesaria para la aplicación de las mismas, si no consta dicha mención en el documento público. Tampoco se aplicarán cuando se produzcan rectificaciones del documento que subsanen su omisión, salvo que las mismas se realicen dentro del plazo de presentación de la declaración del impuesto.

```catala-metadata
declaration scope IsdMurciaDonationBonus:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input theoretical_tax_liability content money
  input public_document_in_time content boolean
  input cash_or_deposit content boolean
  input origin_proven content boolean
  input origin_in_document content boolean
  input prior_deductions content money
  output tax_liability content money
  output bonus_rate content decimal
  output regional_bonus_amount content money
  output net_tax content money
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration current_tax content decimal
  depends on liability content money, current_base content money, total_base content money
  equals
    if total_base <= $0 then 0.0
    else (positive of liability) * (positive of current_base) / (decimal of total_base)

declaration remaining_tax content decimal
  depends on liability content money, current_base content money, total_base content money,
    deductions content money
  equals Decimal.max of 0.0,
    ((current_tax of liability, current_base, total_base) - (positive of deductions))

scope IsdMurciaDonationBonus:
  definition tax_liability equals
    money of (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base)

  definition bonus_rate equals
    if relationship_group != GroupIV and public_document_in_time and
       ((not cash_or_deposit) or (origin_proven and origin_in_document))
    then 99% else 0%

  definition regional_bonus_amount equals
    money of ((remaining_tax of theoretical_tax_liability, reduced_taxable_base,
      theoretical_taxable_base, prior_deductions) * bonus_rate)

  definition net_tax equals
    money of ((remaining_tax of theoretical_tax_liability, reduced_taxable_base,
      theoretical_taxable_base, prior_deductions) * (100% - bonus_rate))
```
