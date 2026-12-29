> Module Isd_castilla_y_leon_donation_protection

# W8-CL-06 · ISD 2026 · Castilla y León · Donaciones · patrimonio protegido y terrorismo

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:668-670`

###### Artículo 18. Reducción por las donaciones realizadas al patrimonio especialmente protegido de contribuyentes con discapacidad.

En la donación realizada al patrimonio protegido de las personas con discapacidad, constituido al amparo de la Ley 41/2003, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la normativa tributaria con esta finalidad, respecto de la parte de aquellos bienes y derechos sujetos a este impuesto, se aplicará una reducción del 100 por 100 del valor de los mismos, con el límite de 60.000 euros.

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:672-674`

###### Artículo 18 bis. Reducción por las donaciones realizadas a víctimas del terrorismo.

Se aplicará una reducción del 99 por 100 en las donaciones realizadas a víctimas del terrorismo.

## Contrato de cálculo · ADR 083

El expediente separa la parte sujeta del patrimonio protegido y el título de víctima. El tope de 60.000 euros afecta únicamente al primero.

Remisiones de entrada del expediente · `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:734-758`.

```catala-metadata
declaration scope IsdCastillaYLeonProtectedGift:
  input protected_taxable_value content money
  input valid_protected_estate content boolean
  output protected_reduction content money

declaration scope IsdCastillaYLeonVictimGift:
  input taxable_base content money
  input terrorism_victim content boolean
  output victim_reduction content money
```

```catala
scope IsdCastillaYLeonProtectedGift:
  assertion protected_taxable_value >= $0
  definition protected_reduction equals
    if valid_protected_estate then Money.min of $60,000, protected_taxable_value else $0

scope IsdCastillaYLeonVictimGift:
  definition victim_reduction equals
    if terrorism_victim then money of ((Decimal.max of 0.0, (decimal of taxable_base)) * 99%)
    else $0
```
