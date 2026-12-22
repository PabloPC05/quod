> Module Fifty_businessgift

# F50-46

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1629-1632`

###### Artículo 41. Reducciones por adquisición de bienes y derechos afectos a actividades económicas.

En los casos en los que en una adquisición lucrativa entre vivos a favor del cónyuge o de los descendientes esté incluido el valor de una empresa individual o de un negocio profesional a los que sea de aplicación la exención regulada en el apartado ocho del artículo 4 de la Ley del Impuesto sobre el Patrimonio, para obtener la base liquidable se aplicará en la imponible una reducción del 95 % del citado valor.

```catala-metadata
declaration scope FiftyBusinessGift:
  input qualifying_value content money
  input spouse_or_descendant content boolean
  input exempt_business content boolean
  output reduction_amount content money

```

```catala
scope FiftyBusinessGift:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (spouse_or_descendant and exempt_business)
    then $1.00 * ((decimal of qualifying_value) * 0.95000) else $0
```
