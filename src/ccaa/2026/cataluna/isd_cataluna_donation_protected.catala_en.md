> Module Isd_cataluna_donation_protected

# W8-CT-29 — ISD 2026 · Cataluña · Donaciones · patrimonio protegido

```catala-metadata
declaration scope CataloniaIsdDonationProtected:
  input contribution content money
  input employment_income_part content money
  input protected_assets_formalities content boolean
  output protected_assets_reduction content money
  output protected_assets_reduction_exact content decimal
```

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1179-1183`

###### Artículo 632-22. Supuesto de aplicación.

1\. En la parte de las aportaciones a patrimonios protegidos de personas con discapacidad que, en tanto que exceda el importe máximo fijado por ley para tener la consideración de rendimientos del trabajo de la persona con discapacidad, quede gravada por el impuesto sobre sucesiones y donaciones como transmisión lucrativa entre vivos, puede aplicarse en la base imponible una reducción del 90 % del importe excedente, siempre que las aportaciones cumplan los requisitos y las formalidades que determina la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código civil, de la Ley de enjuiciamiento civil y de la normativa tributaria con esta finalidad.

2\. La misma reducción es aplicable, en los términos establecidos en el apartado 1, en el caso de que las aportaciones se realicen a favor de patrimonios protegidos constituidos al amparo de la Ley 25/2010, de 29 de julio, del libro segundo del Código civil de Cataluña, relativo a la persona y la familia.

```catala
scope CataloniaIsdDonationProtected:
  definition protected_assets_reduction_exact equals
    let excess equals (decimal of contribution) - (Decimal.max of 0.0, (decimal of employment_income_part)) in
    if protected_assets_formalities then (Decimal.max of 0.0, excess) * 90% else 0.0

  definition protected_assets_reduction equals money of protected_assets_reduction_exact
```
