> Module Isd_castilla_la_mancha_donation_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CM-05 · ISD 2026 · Castilla-La Mancha · donaciones · beneficio en cuota

```catala-metadata
declaration scope IsdCastillaLaManchaDonationBonus:
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input reduced_taxable_base content money
  input theoretical_taxable_base content money
  input theoretical_tax_liability content money
  input cohabitation_years content integer
  input registered_partner content boolean
  input partnership_in_public_document content boolean
  input permanent_or_preadoptive_foster_care content boolean
  input protected_contribution_share content decimal
  input public_deed content boolean
  input origin_and_location_stated content boolean
  input cash_or_equivalent content boolean
  input fiscal_identification_complete content boolean
  input retention_met content boolean
  input exempt_business_meets_article_twenty content boolean
  input prior_deductions content money
  output tax_liability content money
  output bonus_rate content decimal
  output regional_bonus_amount content money
  output net_tax content money
```

## CCAA_CASTILLA_LA_MANCHA 17 bis · sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:818-830

###### Artículo 17 bis. Bonificaciones de la cuota del Impuesto sobre Sucesiones y Donaciones en adquisiciones “inter vivos”.

En las adquisiciones “inter vivos”, incluida la percepción de cantidades por beneficiarios de contratos de seguros sobre la vida, se establecen las siguientes bonificaciones en la cuota del Impuesto sobre Sucesiones y Donaciones:

1\) En función del importe de la base liquidable de sus respectivas declaraciones tributarias, los sujetos pasivos incluidos en los grupos I y II de parentesco previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, podrán aplicarse en la cuota tributaria la que corresponda de las siguientes bonificaciones:

a) Declaraciones tributarias cuya base liquidable sea inferior a 120.000 euros, una bonificación del 95 por ciento de la cuota tributaria.

b) Declaraciones tributarias cuya base liquidable sea igual o superior a 120.000 euros e inferior a 240.000 euros, una bonificación del 90 por ciento de la cuota tributaria.

c) Declaraciones tributarias cuya base liquidable sea igual o superior a 240.000 euros, una bonificación del 85 por ciento de la cuota tributaria.

2\) Los sujetos pasivos con un grado de discapacidad igual o superior al 65 por ciento podrán aplicarse una bonificación del 95 por ciento de la cuota tributaria. El mismo porcentaje de bonificación se aplicará a las aportaciones sujetas al impuesto que se realicen al patrimonio protegido de las personas con discapacidad regulado en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la normativa tributaria con esta finalidad. Estas bonificaciones son compatibles con la establecida en el apartado anterior y se aplicarán con posterioridad a la misma.

## CCAA_CASTILLA_LA_MANCHA 18 · sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:834-848

###### Artículo 18. Normas para la aplicación de las bonificaciones.

1\. A los efectos de lo dispuesto en los artículos 17 y 17 bis de esta ley se asimilan a cónyuges los miembros de parejas de hecho que hayan tenido convivencia estable de pareja durante, al menos, los dos años anteriores a la fecha de devengo del impuesto y cuya unión esté inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Castilla-La Mancha o en registros análogos de otras administraciones públicas, de Estados miembros de la Unión Europea o de un tercer país. Ambas circunstancias deberán constar en el documento público que recoja el acto o contrato sujeto al impuesto.

2\. También a los efectos de lo dispuesto en los artículos 17 y 17 bis de esta ley, las personas objeto de un acogimiento familiar permanente o por delegación de guarda para la convivencia preadoptiva, se equiparan a los adoptados, y las personas que realicen un acogimiento familiar permanente o por delegación de guarda para la convivencia preadoptiva se equiparan a los adoptantes.

3\. En el caso de transmisiones lucrativas “inter vivos”, la aplicación de las bonificaciones establecidas en el artículo 17 bis queda sujeta al cumplimiento de los siguientes requisitos:

a) La transmisión deberá formalizarse en escritura pública, en la que expresamente deberá constar el origen y situación de los bienes y derechos transmitidos, así como su correcta y completa identificación fiscal cuando se trate de bienes o derechos no consistentes en dinero o signo que lo represente.

b) En transmisiones de bienes o derechos no consistentes en dinero o signo que lo represente, los bienes y derechos donados no podrán ser objeto de transmisión y deberán mantenerse en el patrimonio del adquirente durante los cinco años siguientes a la fecha de devengo del impuesto.

En el caso de adquisiciones de derechos sobre una empresa individual, un negocio profesional o participaciones en entidades, a los que fuese de aplicación la exención establecida en el apartado octavo del artículo 4 de la Ley 19/1991, de 6 de junio, se entenderá cumplido este requisito cuando durante el mencionado plazo de cinco años se cumplan las condiciones señaladas en el artículo 20.6.c) de la Ley 29/1987, de 18 de diciembre.

c) Cuando se incumpla el requisito de permanencia establecido en el apartado b) anterior, los sujetos pasivos quedarán obligados a pagar el impuesto dejado de ingresar junto a los correspondientes intereses de demora y a presentar las autoliquidaciones complementarias procedentes, en el plazo de un mes desde la fecha en la que se produzca el incumplimiento.

## W8-CM-05 · ADR 082

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration documents_met content boolean
  depends on deed content boolean, stated content boolean, cash content boolean,
    identified content boolean, retained content boolean, exempt_business content boolean
  equals deed and stated and (cash or (identified and (retained or exempt_business)))

declaration current_tax content decimal
  depends on liability content money, actual content money, theoretical content money
  equals if theoretical <= $0.00 then 0.0
    else (positive of liability) * (positive of actual) / (decimal of theoretical)

# El segundo porcentaje se aplica una sola vez al saldo del primero.
declaration combined_rate content decimal
  depends on first_rate content decimal, disability content Fiscal_types.DisabilityLevel,
    protected_share content decimal, eligible content boolean
  equals
    let second_share equals if disability = AtLeast65 then 1.0 else protected_share in
    if eligible then first_rate + (1.0 - first_rate) * 95% * second_share else 0.0

scope IsdCastillaLaManchaDonationBonus:
  assertion protected_contribution_share >= 0.0 and protected_contribution_share <= 1.0
  assertion cohabitation_years >= 0
  assertion reduced_taxable_base <= theoretical_taxable_base

  definition tax_liability equals
    $1 * (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base)

  definition bonus_rate equals
    let qualified equals relationship_group = GroupI or relationship_group = GroupII
      or permanent_or_preadoptive_foster_care
      or (cohabitation_years >= 2 and registered_partner and partnership_in_public_document) in
    if qualified and (documents_met of public_deed, origin_and_location_stated, cash_or_equivalent,
      fiscal_identification_complete, retention_met, exempt_business_meets_article_twenty)
    then (if reduced_taxable_base < $120,000.00 then 95%
      else if reduced_taxable_base < $240,000.00 then 90% else 85%)
    else 0%

  definition regional_bonus_amount equals
    let liability equals (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base) in
    let balance equals Decimal.max of 0.0, (liability - (positive of prior_deductions)) in
    let rate equals (combined_rate of bonus_rate, taxpayer_disability_level, protected_contribution_share,
      (documents_met of public_deed, origin_and_location_stated, cash_or_equivalent,
      fiscal_identification_complete, retention_met, exempt_business_meets_article_twenty)) in
    $1 * (balance * rate)

  definition net_tax equals
    let liability equals (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base) in
    let balance equals Decimal.max of 0.0, (liability - (positive of prior_deductions)) in
    let rate equals (combined_rate of bonus_rate, taxpayer_disability_level, protected_contribution_share,
      (documents_met of public_deed, origin_and_location_stated, cash_or_equivalent,
      fiscal_identification_complete, retention_met, exempt_business_meets_article_twenty)) in
    $1 * (balance * (1.0 - rate))
```
