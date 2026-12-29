> Module Isd_castilla_la_mancha_inheritance_bonus
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CM-04 · ISD 2026 · Castilla-La Mancha · sucesiones · beneficio en cuota

```catala-metadata
declaration scope IsdCastillaLaManchaInheritanceBonus:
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
  input prior_deductions content money
  output tax_liability content money
  output bonus_rate content decimal
  output regional_bonus_amount content money
  output net_tax content money
```

## CCAA_CASTILLA_LA_MANCHA 17 · sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:798-814

###### Artículo 17. Bonificaciones de la cuota del Impuesto sobre Sucesiones y Donaciones, en adquisiciones “mortis causa”.

En las adquisiciones “mortis causa”, incluida la percepción de cantidades por beneficiarios de contratos de seguros sobre la vida, se establecen las siguientes bonificaciones en la cuota del Impuesto sobre Sucesiones y Donaciones:

1\) En función del importe de la base liquidable de sus respectivas declaraciones tributarias, los sujetos pasivos incluidos en los grupos I y II de parentesco previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, podrán aplicarse en la cuota tributaria la que corresponda de las siguientes bonificaciones:

a) Declaraciones tributarias cuya base liquidable sea inferior a 175.000 euros, una bonificación del 100 por ciento de la cuota tributaria.

b) Declaraciones tributarias cuya base liquidable sea igual o superior a 175.000 euros e inferior a 225.000 euros, una bonificación del 95 por ciento de la cuota tributaria.

c) Declaraciones tributarias cuya base liquidable sea igual o superior a 225.000 euros e inferior a 275.000 euros, una bonificación del 90 por ciento de la cuota tributaria.

d) Declaraciones tributarias cuya base liquidable sea igual o superior a 275.000 euros e inferior a 300.000 euros, una bonificación del 85 por ciento de la cuota tributaria.

e) Declaraciones tributarias cuya base liquidable sea igual o superior a 300.000 euros, una bonificación del 80 por ciento de la cuota tributaria.

2\) Los sujetos pasivos con un grado de discapacidad igual o superior al 65 por ciento podrán aplicarse una bonificación del 95 por ciento de la cuota tributaria. El mismo porcentaje de bonificación se aplicará a las aportaciones sujetas al impuesto que se realicen al patrimonio protegido de las personas con discapacidad regulado en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad. Estas bonificaciones son compatibles con la establecida en el apartado anterior y se aplicarán con posterioridad a la misma.

## CCAA_CASTILLA_LA_MANCHA 18.1–2 · sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:834-838

###### Artículo 18. Normas para la aplicación de las bonificaciones.

1\. A los efectos de lo dispuesto en los artículos 17 y 17 bis de esta ley se asimilan a cónyuges los miembros de parejas de hecho que hayan tenido convivencia estable de pareja durante, al menos, los dos años anteriores a la fecha de devengo del impuesto y cuya unión esté inscrita en el Registro de Parejas de Hecho de la Comunidad Autónoma de Castilla-La Mancha o en registros análogos de otras administraciones públicas, de Estados miembros de la Unión Europea o de un tercer país. Ambas circunstancias deberán constar en el documento público que recoja el acto o contrato sujeto al impuesto.

2\. También a los efectos de lo dispuesto en los artículos 17 y 17 bis de esta ley, las personas objeto de un acogimiento familiar permanente o por delegación de guarda para la convivencia preadoptiva, se equiparan a los adoptados, y las personas que realicen un acogimiento familiar permanente o por delegación de guarda para la convivencia preadoptiva se equiparan a los adoptantes.

## W8-CM-04 · ADR 082

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

declaration current_tax content decimal
  depends on liability content money, actual content money, theoretical content money
  equals if theoretical <= $0.00 then 0.0
    else (positive of liability) * (positive of actual) / (decimal of theoretical)

# El segundo porcentaje se aplica una sola vez al saldo del primero.
declaration combined_rate content decimal
  depends on first_rate content decimal, disability content Fiscal_types.DisabilityLevel,
    protected_share content decimal
  equals
    let second_share equals if disability = AtLeast65 then 1.0 else protected_share in
    first_rate + (1.0 - first_rate) * 95% * second_share

scope IsdCastillaLaManchaInheritanceBonus:
  assertion protected_contribution_share >= 0.0 and protected_contribution_share <= 1.0
  assertion cohabitation_years >= 0
  assertion reduced_taxable_base <= theoretical_taxable_base

  definition tax_liability equals
    $1 * (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base)

  definition bonus_rate equals
    let qualified equals relationship_group = GroupI or relationship_group = GroupII
      or permanent_or_preadoptive_foster_care
      or (cohabitation_years >= 2 and registered_partner and partnership_in_public_document) in
    if qualified
    then (if reduced_taxable_base < $175,000.00 then 100%
      else if reduced_taxable_base < $225,000.00 then 95%
      else if reduced_taxable_base < $275,000.00 then 90%
      else if reduced_taxable_base < $300,000.00 then 85% else 80%)
    else 0%

  definition regional_bonus_amount equals
    let liability equals (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base) in
    let balance equals Decimal.max of 0.0, (liability - (positive of prior_deductions)) in
    let rate equals (combined_rate of bonus_rate, taxpayer_disability_level, protected_contribution_share) in
    $1 * (balance * rate)

  definition net_tax equals
    let liability equals (current_tax of theoretical_tax_liability, reduced_taxable_base, theoretical_taxable_base) in
    let balance equals Decimal.max of 0.0, (liability - (positive of prior_deductions)) in
    let rate equals (combined_rate of bonus_rate, taxpayer_disability_level, protected_contribution_share) in
    $1 * (balance * (1.0 - rate))
```
