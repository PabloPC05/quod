> Module Fifty_guaranteedeed

# F50-16

`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1372-1377`

###### Artículo 34. Tipo de gravamen aplicable a documentos notariales que formalicen derechos reales de garantía a favor de Sociedades de Garantía Recíproca.

1\. En las primeras copias de escrituras y actas notariales que documenten la constitución y modificación de derechos reales de garantía a favor de sociedades de garantía recíproca con domicilio fiscal en el territorio de la Comunidad de Madrid se aplicará el tipo 0,1 por 100.

2\. Este tipo de gravamen será también aplicable a la alteración registral mediante posposición, igualación, permuta o reserva de rango hipotecarios cuando participen estas Sociedades de Garantía Recíproca.

```catala-metadata
declaration scope FiftyGuaranteeDeed:
  input taxable_base content money
  input qualifying_guarantee content boolean
  input qualifying_priority_change content boolean
  output tax_amount content money

```

```catala
scope FiftyGuaranteeDeed:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (qualifying_guarantee or qualifying_priority_change)
    then $1.00 * ((decimal of taxable_base) * 0.00100) else $0
```
