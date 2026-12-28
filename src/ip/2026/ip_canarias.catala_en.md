> Module Ip_canarias
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Canarias

Fuente fijada: `sources/ccaa/2026/canarias/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### CCAA_CANARIAS 28

###### Artículo 28. Aplicación de la normativa autonómica.

Los sujetos pasivos que tengan su residencia habitual en el territorio de la Comunidad Autónoma de Canarias, aplicarán la normativa autonómica dictada al efecto respecto del Impuesto sobre el Patrimonio.

### CCAA_CANARIAS 29

###### Artículo 29. Base liquidable en el Impuesto sobre el Patrimonio.

En el supuesto de obligación personal, la base liquidable del Impuesto sobre Patrimonio se reducirá, en concepto de mínimo exento, en 700.000 euros.

### CCAA_CANARIAS 29 bis

###### Artículo 29 bis. Exención de los patrimonios especialmente protegidos de los contribuyentes con discapacidad.

Estarán exentos de este impuesto los bienes y derechos de contenido económico computados para la determinación de la base imponible que formen parte del patrimonio especialmente protegido del contribuyente, constituido al amparo de la Ley 41/2003, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la normativa tributaria con esta finalidad.

```catala-metadata
declaration scope IpCanariasParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpCanariasProtectedAssets:
  input protected_assets_value content money
  output regional_exempt_assets_value content money
```

```catala
scope IpCanariasParameters:
  definition regional_minimum_approved equals true
  definition regional_minimum_amount equals $700,000.00
  definition regional_scale_approved equals false
  definition regional_scale_brackets equals
    []
scope IpCanariasProtectedAssets:
  definition regional_exempt_assets_value equals Money.max of $0, protected_assets_value

```
