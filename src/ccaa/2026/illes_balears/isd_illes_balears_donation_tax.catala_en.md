> Module Isd_illes_balears_donation_tax
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-27 · ISD 2026 · Illes Balears · Donaciones · líquida, deducción e ingreso

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1927-1929`

###### Artículo 53 ter. Cuota líquida.

En las adquisiciones lucrativas entre vivos, la cuota líquida será el resultado de aplicar sobre la cuota bonificada las deducciones estatales que procedan y, posteriormente, las establecidas en esta subsección.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1933-1959`

###### Artículo 54. Deducciones autonómicas en las adquisiciones de sujetos incluidos en los grupos I, II y III.

1\. En las adquisiciones lucrativas *inter vivos* en que los sujetos pasivos forman parte de los grupos I o II del artículo 21 de este texto refundido, se podrá aplicar una deducción del 100% sobre la cuota líquida.

2\. En las adquisiciones lucrativas *inter vivos* en que los sujetos pasivos sean colaterales de segundo o tercer grado por consanguinidad del causante incluidos en el grupo III del artículo 21 de este texto refundido, se podrá aplicar una deducción del 60% sobre la cuota líquida.

Para el resto de sujetos pasivos del citado grupo III se podrá aplicar una deducción del 35% sobre la cuota líquida.

3\. Para poder aplicar cualquiera de las deducciones de los apartados anteriores de este artículo, en caso de que se adquieran bienes inmuebles, se consignará en la escritura pública correspondiente el valor de los bienes inmuebles adquiridos, que no podrá superar en cada caso el valor de referencia incrementado en un 20% o, cuando no exista este valor de referencia o no se pueda certificar por la Dirección General del Catastro, el valor de mercado.

En caso de que no se verifique lo que establece el párrafo anterior de este apartado, y únicamente en lo que se refiere a las adquisiciones lucrativas *inter vivos* en las que los sujetos pasivos forman parte de los grupos I o II de este texto refundido, se podrá aplicar una deducción cuyo importe sea el resultado de restar a la cuota líquida la cuantía derivada de multiplicar la base liquidable por un tipo porcentual T del 7%. Es decir:

Da = CL - (BL × T), donde:

Da: deducción autonómica.

CL: cuota líquida.

BL: base liquidable.

T: 0,07.

Cuando el resultado de multiplicar la base liquidable por T sea superior al importe de la cuota líquida, la cuantía de la deducción será igual a cero.

4\. Cuando la adquisición sea en metálico o en cualquiera de los fondos, cuentas o depósitos previstos en el artículo 12 de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio, las deducciones autonómicas reguladas en este artículo solo serán aplicables cuando el origen de los fondos esté debidamente justificado, siempre que, además, la adquisición se documente en escritura pública donde conste el origen de los fondos.

5\. El derecho a aplicar cualquier de las deducciones reguladas en este artículo no exime en ningún caso de la obligación de presentar la autoliquidación del impuesto correspondiente.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1963-1965`

###### Artículo 55. Cuota a ingresar.

La cuota a ingresar en las adquisiciones lucrativas entre vivos estará constituida por la cuota líquida minorada, en su caso, por el importe de los ingresos a cuenta que se hayan practicado de acuerdo con la normativa del impuesto.

```catala-metadata
declaration scope BalearicIslandsIsdDonationTax:
  input tax_after_bonuses content money
  input reduced_taxable_base content money
  input state_deductions content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input blood_collateral_second_or_third content boolean
  input property_compliant content boolean
  input financial_gift content boolean
  input origin_proven content boolean
  input origin_in_deed content boolean
  input deduction_claimed content boolean
  input payments_on_account content money
  input all_other_properties_compliant content boolean
  output regional_deduction content money
  output net_tax content money
  output tax_payable content money
```

```catala
declaration deduction content decimal
  depends on tax content money, state_amount content money, base content money,
    kinship content Isd_state_tariff_and_tax.IsdRelationshipGroup, collateral content boolean,
    compliant content boolean, financial content boolean, proven content boolean,
    documented content boolean, claimed content boolean
  equals
    let available equals Decimal.max of 0.0, ((decimal of tax) - (decimal of state_amount)) in
    if claimed and (if financial then proven and documented else true) then
      (if compliant then
        (match kinship with pattern
        -- GroupI: available
        -- GroupII: available
        -- GroupIII: available * (if collateral then 60% else 35%)
        -- GroupIV: 0.0)
       else if kinship = GroupI or kinship = GroupII then
         Decimal.max of 0.0, (available - (Decimal.max of 0.0, (decimal of base)) * 7%)
       else 0.0)
    else 0.0

scope BalearicIslandsIsdDonationTax:
  definition regional_deduction equals
    money of (deduction of tax_after_bonuses, state_deductions, reduced_taxable_base,
      relationship_group, blood_collateral_second_or_third,
      (property_compliant and all_other_properties_compliant),
      financial_gift, origin_proven, origin_in_deed, deduction_claimed)

  definition net_tax equals
    let available equals Decimal.max of 0.0,
      ((decimal of tax_after_bonuses) - (decimal of state_deductions)) in
    money of (available - (deduction of tax_after_bonuses, state_deductions, reduced_taxable_base,
      relationship_group, blood_collateral_second_or_third,
      (property_compliant and all_other_properties_compliant),
      financial_gift, origin_proven, origin_in_deed, deduction_claimed))

  definition tax_payable equals money of ((decimal of net_tax) - (decimal of payments_on_account))
```
