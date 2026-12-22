> Module Fifty_sharesgift

# F50-47

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1633-1636`

###### Artículo 42. Reducciones por adquisición de participaciones sociales en entidades.

En los casos en los que en una adquisición lucrativa entre vivos a favor del cónyuge o de los descendientes esté incluido el valor de participaciones en entidades a las que sea de aplicación la exención regulada en el apartado ocho del artículo 4 de la Ley del Impuesto sobre el Patrimonio, para obtener la base liquidable se aplicará en la imponible una reducción del 95 % del citado valor.

```catala-metadata
declaration scope FiftySharesGift:
  input qualifying_value content money
  input spouse_or_descendant content boolean
  input exempt_shares content boolean
  output reduction_amount content money

```

```catala
scope FiftySharesGift:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (spouse_or_descendant and exempt_shares)
    then $1.00 * ((decimal of qualifying_value) * 0.95000) else $0
```
