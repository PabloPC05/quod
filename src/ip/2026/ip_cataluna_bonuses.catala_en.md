> Module Ip_cataluna_bonuses

# W7-IPC-17 · Ip_cataluna_bonuses · 2026

`sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md`

###### Artículo 622-1. Bonificación de los patrimonios especialmente protegidos de contribuyentes con discapacidad.

1\. Si entre los bienes o derechos de contenido económico computados para la determinación de la base imponible los hay que forman parte del patrimonio protegido de la persona contribuyente constituido al amparo de la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código civil, de la Ley de enjuiciamiento civil y de la normativa tributaria con esta finalidad, la persona contribuyente puede aplicarse una bonificación del 99 % en la parte de la cuota que proporcionalmente corresponda a dichos bienes o derechos.

2\. La misma bonificación es aplicable a los bienes o derechos de contenido económico que formen parte del patrimonio protegido constituido al amparo de la Ley 25/2010, de 29 de julio, del libro segundo del Código civil de Catalunya, relativo a la persona y la familia.

###### Artículo 622-2. Bonificación de las propiedades forestales.

1\. El contribuyente puede aplicar una bonificación del 95 % en la parte de la cuota que corresponda proporcionalmente a las propiedades forestales, siempre y cuando dispongan de un instrumento de ordenación debidamente aprobado por la Administración forestal competente de Cataluña.

2\. En la aplicación de esta bonificación se tiene en cuenta tanto el valor del terreno como, si procede, el de las construcciones ubicadas en la finca forestal y que sean para su utilidad exclusiva.

```catala-metadata
declaration scope IpCatalunaRelief:
  input net_gross_tax content money
  input foreign_tax_deduction content money
  input ceuta_melilla_bonus content money
  input net_wealth content money
  input protected_assets_value content money
  input forest_assets_value content money
  output regional_bonus_amount content money
  output deductions_and_bonuses_amount content money
```

```catala
declaration available_tax content money
  depends on gross content money, foreign_deduction content money, ceuta_bonus content money
  equals Money.positive of (gross - (Money.positive of foreign_deduction) - (Money.positive of ceuta_bonus))

declaration asset_share content decimal
  depends on asset_value content money, wealth content money
  equals
    if wealth <= $0.00 then 0.0
    else (decimal of (Money.min of wealth, (Money.positive of asset_value))) / (decimal of wealth)

scope IpCatalunaRelief:
  definition regional_bonus_amount equals
    let balance equals decimal of (available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus) in
    let protected_bonus equals balance * 99% * (asset_share of protected_assets_value, net_wealth) in
    let forest_bonus equals balance * 95% * (asset_share of forest_assets_value, net_wealth) in
    money of (Decimal.min of balance, (protected_bonus + forest_bonus))

  definition deductions_and_bonuses_amount equals
    let balance equals available_tax of net_gross_tax, foreign_tax_deduction, ceuta_melilla_bonus in
    (Money.positive of net_gross_tax) - balance + regional_bonus_amount
```
