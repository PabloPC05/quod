> Module Isd_la_rioja_inheritance_credit
> Using Isd_state_tariff_and_tax

# W8-LR-04 · ISD 2026 · La Rioja · Sucesiones · fundaciones y convivientes

## `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:945-953`

###### Artículo 37. Deducciones autonómicas para adquisiciones mortis causa por sujetos incluidos en los grupos I y II.

1\. Si entre los bienes o derechos incluidos en el caudal relicto y computados para la determinación de la base imponible figurase alguno que hubiera sido o fuera a ser destinado durante el año posterior a la fecha de devengo del impuesto a la constitución de una fundación o ampliación de la dotación fundacional de una existente, siempre que esté domiciliada en La Rioja e inscrita en el censo de entidades y actividades en materia de mecenazgo y persiga fines incluidos en la Estrategia Regional de Mecenazgo, el contribuyente podrá aplicar una deducción del 25 % de la aportación.

La cantidad que no pueda ser deducida por insuficiencia de cuota se podrá utilizar como crédito fiscal en los términos previstos en el capítulo II de la Ley de Mecenazgo de la Comunidad Autónoma de La Rioja.

El incumplimiento de los requisitos anteriormente mencionados originará la pérdida del derecho y la obligación de presentar declaración complementaria del impuesto con ingreso del importe de deducción indebidamente aplicada más los correspondientes intereses de demora.

2\. En las adquisiciones mortis causa por sujetos pasivos incluidos en los grupos I y II del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se aplicará una deducción del 99 % de la cuota que resulte después de aplicar las deducciones estatales y autonómicas.

## `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:961-965`

###### Artículo 37 bis. Deducciones autonómicas en adquisiciones mortis causa para convivientes.

Los efectos tributarios previstos en el artículo 37 de la presente ley serán de aplicación a las personas que, cualesquiera fuera su relación, hayan mantenido una convivencia estable en el mismo domicilio durante, al menos, los quince años inmediatamente anteriores a la fecha de devengo del impuesto, lo que podrá acreditarse por cualquier medio de prueba válido en derecho que lo demuestre de manera inequívoca, sin perjuicio de la posibilidad de comprobación administrativa.

Cuando concurran circunstancias que necesariamente exijan la ruptura o interrupción de la convivencia por el traslado a centros que proporcionan alojamiento y atención asistencial, integral y continuada a personas que, por alguna circunstancia, no pueden permanecer en su hogar, se exigirá que al menos diez de los quince años haya habido una convivencia estable en el mismo domicilio.

## Contrato de cálculo · ADR 083

Se acumulan bases ya depuradas por pareja y acto de los cuatro años anteriores. La cuota estatal sirve de comprobación al céntimo. La cuota actual se prorratea sin redondeo intermedio. La aportación realizada prevalece sobre el compromiso. Se reserva el crédito no absorbido y se aplica una sola deducción por parentesco o convivencia al saldo.

Remisiones de entrada del expediente · `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1117-1119`.

```catala-metadata
declaration scope IsdLaRiojaInheritanceAccumulation:
  input reduced_taxable_base content money
  input accumulated_previous_taxable_bases content money
  output theoretical_taxable_base content money

declaration scope IsdLaRiojaInheritanceSettlement:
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
  input foundation_contribution content money
  input eligible_registered_foundation content boolean
  input accrual_date content date
  input contribution_date content optional of date
  input contribution_committed_within_year content boolean
  input claims_foundation_deduction content boolean
  output tax_liability content money
  output foundation_deduction content money
  output unused_foundation_credit content money
  output relationship_deduction content money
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

declaration foundation_credit content decimal
  depends on contribution content money, registered content boolean, claimed content boolean,
             accrual content date, actual content optional of date, committed content boolean
  equals
    let timely equals
      match actual with pattern
      -- Absent: committed
      -- Present content paid:
        paid > accrual and paid <= (Date.add_round_down of accrual, 1 year)
    in
    if registered and claimed and timely then 25% * (decimal of contribution) else 0.0

scope IsdLaRiojaInheritanceAccumulation:
  assertion reduced_taxable_base >= $0 and accumulated_previous_taxable_bases >= $0
  definition theoretical_taxable_base equals
    money of ((decimal of reduced_taxable_base) + (decimal of accumulated_previous_taxable_bases))

scope IsdLaRiojaInheritanceSettlement:
  assertion reduced_taxable_base >= $0 and theoretical_taxable_base >= reduced_taxable_base
  assertion gross_tax >= $0 and multiplier_coefficient >= 0.0 and excess_reduction >= $0
  assertion state_deductions >= $0 and state_tax_liability >= $0
  assertion state_tax_liability =
    money of (corrected_tax of gross_tax, multiplier_coefficient, excess_reduction)
  assertion cohabitation_years >= 0
  assertion foundation_contribution >= $0

  definition tax_liability equals
    money of (current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base)

  definition foundation_deduction equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let credit equals
      foundation_credit of foundation_contribution, eligible_registered_foundation,
        claims_foundation_deduction, accrual_date, contribution_date,
        contribution_committed_within_year in
    money of (Decimal.min of balance, credit)

  definition unused_foundation_credit equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let credit equals
      foundation_credit of foundation_contribution, eligible_registered_foundation,
        claims_foundation_deduction, accrual_date, contribution_date,
        contribution_committed_within_year in
    money of (Decimal.max of 0.0, (credit - balance))

  definition relationship_deduction equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let credit equals
      foundation_credit of foundation_contribution, eligible_registered_foundation,
        claims_foundation_deduction, accrual_date, contribution_date,
        contribution_committed_within_year in
    let remaining equals Decimal.max of 0.0, (balance - credit) in
    let eligible equals relationship_group = GroupI or relationship_group = GroupII
        or cohabitation_years >= 15 or (necessary_care_transfer and cohabitation_years >= 10) in
    money of (if eligible then 99% * remaining else 0.0)

  definition net_tax equals
    let liability equals
      current_tax of gross_tax, multiplier_coefficient, excess_reduction,
                      reduced_taxable_base, theoretical_taxable_base in
    let balance equals Decimal.max of 0.0, (liability - (decimal of state_deductions)) in
    let credit equals
      foundation_credit of foundation_contribution, eligible_registered_foundation,
        claims_foundation_deduction, accrual_date, contribution_date,
        contribution_committed_within_year in
    let remaining equals Decimal.max of 0.0, (balance - credit) in
    let eligible equals relationship_group = GroupI or relationship_group = GroupII
        or cohabitation_years >= 15 or (necessary_care_transfer and cohabitation_years >= 10) in
    money of (if eligible then 1% * remaining else remaining)
```
