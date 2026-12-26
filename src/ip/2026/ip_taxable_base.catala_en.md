> Module Ip_taxable_base

# W5-IP-07 — Base imponible: patrimonio neto, cargas y gravámenes y deudas deducibles

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

###### Artículo 9. Concepto.

Uno. Constituye la base imponible de este impuesto el valor del patrimonio neto del sujeto pasivo.

Dos. El patrimonio neto se determinará por diferencia entre:

a) El valor de los bienes y derechos de que sea titular el sujeto pasivo, determinado conforme a las reglas de los artículos siguientes, y

b) Las cargas y gravámenes de naturaleza real, cuando disminuyan el valor de los respectivos bienes o derechos, y las deudas u obligaciones personales de las que deba responder el sujeto pasivo.

Tres. No obstante lo dispuesto en el apartado anterior, no se deducirán para la determinación del patrimonio neto las cargas y gravámenes que correspondan a los bienes exentos.

Cuatro. En los supuestos de obligación real de contribuir, sólo serán deducibles las cargas y gravámenes que afecten a los bienes y derechos que radiquen en territorio español o puedan ejercitarse o hubieran de cumplirse en el mismo, así como las deudas por capitales invertidos en los indicados bienes.

###### Artículo 25. Valoración de las deudas.

Uno. Las deudas se valorarán por su nominal en la fecha del devengo del impuesto y sólo serán deducibles siempre que estén debidamente justificadas.

Dos. No serán objeto de deducción:

a) Las cantidades avaladas, hasta que el avalista esté obligado a pagar la deuda, por haberse ejercitado el derecho contra el deudor principal y resultar este fallido. En el caso de obligación solidaria, las cantidades avaladas no podrán deducirse hasta que se ejercite el derecho contra el avalista.

b) La hipoteca que garantice el precio aplazado en la adquisición de un bien, sin perjuicio de que sí lo sea el precio aplazado o deuda garantizada.

Tres. En ningún caso serán objeto de deducción las deudas contraídas para la adquisición de bienes o derechos exentos. Cuando la exención sea parcial, será deducible, en su caso, la parte proporcional de las deudas.

```catala-metadata
# Arts. 9 y 25 de la Ley 19/1991: base imponible del Impuesto sobre el Patrimonio —el patrimonio
# neto como diferencia entre bienes y derechos y cargas, gravámenes y deudas— y reglas de
# deducibilidad y valoración de las deudas. El neto conserva el signo: ni el art. 9 ni el art. 25
# exigen que sea positivo.
declaration scope IpDeductibleDebts:
  # Art. 25.1 LIP: «Las deudas se valorarán por su nominal en la fecha del devengo del impuesto y
  # sólo serán deducibles siempre que estén debidamente justificadas».
  input debt_nominal_value content money
  input debt_duly_justified content boolean
  # Art. 25.2.a) LIP: «Las cantidades avaladas, hasta que el avalista esté obligado a pagar la
  # deuda, por haberse ejercitado el derecho contra el deudor principal y resultar este fallido».
  input guaranteed_amount_value content money
  input guarantor_obliged_to_pay content boolean
  # Art. 25.2.b) LIP: «La hipoteca que garantice el precio aplazado en la adquisición de un bien,
  # sin perjuicio de que sí lo sea el precio aplazado o deuda garantizada».
  input mortgage_secures_deferred_price content boolean
  # Art. 25.3 LIP: «En ningún caso serán objeto de deducción las deudas contraídas para la
  # adquisición de bienes o derechos exentos».
  input debt_funds_exempt_assets content boolean
  input exempt_asset_value content money
  # Art. 25.3 LIP: «Cuando la exención sea parcial, será deducible, en su caso, la parte
  # proporcional de las deudas». El total del patrimonio es el divisor (duda A-9).
  input total_asset_value content money
  output deductible_debts_value content money
  output exempt_asset_debt_proportion content decimal
  # Art. 25.2.b) LIP: la deuda que la hipoteca garantiza es deducible si está justificada.
  output deferred_price_or_secured_debt_is_justified content boolean

declaration scope IpNetTaxableBase:
  # Art. 9.2.a) LIP: «El valor de los bienes y derechos de que sea titular el sujeto pasivo,
  # determinado conforme a las reglas de los artículos siguientes».
  input assets_and_rights_value content money
  # Art. 9.2.b) LIP: «Las cargas y gravámenes de naturaleza real [...] y las deudas u obligaciones
  # personales de las que deba responder el sujeto pasivo», depuradas por el art. 25 y el art. 9.3.
  # Suma total de cargas, gravámenes y deudas deducibles tras aplicar los arts. 9.3 y 25.
  input real_charges_value content money
  # Art. 9.4 LIP: importe de esa suma que no afecta a bienes/derechos situados, ejercitables o
  # exigibles en España y de deudas por capitales no invertidos en esos bienes. Es subconjunto
  # de real_charges_value y se resta solo con obligación real.
  input charges_and_debts_excluded_under_real_obligation_value content money
  input taxes_under_real_obligation content boolean
  output net_wealth content money
  output charges_and_debts_value content money
```

```catala
scope IpDeductibleDebts:
  definition deferred_price_or_secured_debt_is_justified equals
    mortgage_secures_deferred_price and debt_duly_justified
  definition exempt_asset_debt_proportion equals
    if total_asset_value <= $0.00
    then 0.0
    else (decimal of (Money.min of (Money.max of exempt_asset_value, $0.00), total_asset_value))
      / (decimal of total_asset_value)

  label debt_not_justified_art_25
  definition deductible_debts_value equals $0.00
  exception debt_not_justified_art_25
  definition deductible_debts_value
  under condition debt_duly_justified
  consequence equals
    # Art. 25.3 LIP excludes debts financing exempt assets in full. At a zero total-asset
    # denominator, keep the division fallback at zero but preserve that absolute exclusion.
    money of ((decimal of (debt_nominal_value + (if guarantor_obliged_to_pay then guaranteed_amount_value else $0.00)))
      * (if debt_funds_exempt_assets and total_asset_value <= $0.00 then 0.0
         else if debt_funds_exempt_assets then (1.0 - exempt_asset_debt_proportion)
         else 1.0))

scope IpNetTaxableBase:
  definition charges_and_debts_value equals
    if taxes_under_real_obligation
    then real_charges_value - charges_and_debts_excluded_under_real_obligation_value
    else real_charges_value
  definition net_wealth equals assets_and_rights_value - charges_and_debts_value
```
