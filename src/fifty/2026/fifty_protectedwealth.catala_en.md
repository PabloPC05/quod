> Module Fifty_protectedwealth

# F50-22

`sources/ccaa/2026/asturias/BOE-A-2015-945.md:863-870`

###### Artículo 16. Bonificación de los patrimonios especialmente protegidos de contribuyentes con discapacidad.

Si entre los bienes o derechos de contenido económico computados para la determinación de la base imponible se incluyen aquéllos que forman parte del patrimonio especialmente protegido del contribuyente constituido al amparo de la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la Normativa Tributaria con esta finalidad, podrá aplicarse una bonificación del 99 por ciento en la parte de la cuota que proporcionalmente corresponda a dichos bienes o derechos.

### CAPÍTULO III. Impuesto sobre Sucesiones y Donaciones

#### Sección 1.ª Reducciones de la base imponible

```catala-metadata
declaration scope FiftyProtectedWealth:
  input gross_tax content money
  input protected_assets content boolean
  output relief_amount content money

```

```catala
scope FiftyProtectedWealth:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (protected_assets)
    then $1.00 * ((decimal of gross_tax) * 0.99000) else $0
```
