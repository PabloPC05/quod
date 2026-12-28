> Module Ip_castilla_y_leon
> Using Fiscal_types
> Using Fiscal_math

# W7-IPC — Patrimonio autonómico 2026 · Castilla Y Leon

Fuente fijada: `sources/ccaa/2026/castilla_y_leon/` y `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

### CCAA_CASTILLA_Y_LEON 11

###### Artículo 11. Exención de los patrimonios especialmente protegidos de contribuyentes con discapacidad.

Estarán exentos de este impuesto los bienes y derechos de contenido económico computados para la determinación de la base imponible que formen parte del patrimonio especialmente protegido del contribuyente, constituido al amparo de la Ley 41/2003, de Protección Patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la normativa tributaria con esta finalidad.

```catala-metadata
declaration scope IpCastillaYLeonParameters:
  output regional_minimum_approved content boolean
  output regional_minimum_amount content money
  output regional_scale_approved content boolean
  output regional_scale_brackets content list of Fiscal_math.ScaleBracket

declaration scope IpCastillaYLeonProtectedAssets:
  input protected_assets_value content money
  output regional_exempt_assets_value content money
```

```catala
scope IpCastillaYLeonParameters:
  definition regional_minimum_approved equals false
  definition regional_minimum_amount equals $0.00
  definition regional_scale_approved equals false
  definition regional_scale_brackets equals
    []
scope IpCastillaYLeonProtectedAssets:
  definition regional_exempt_assets_value equals Money.max of $0, protected_assets_value

```
