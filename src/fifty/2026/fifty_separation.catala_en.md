> Module Fifty_separation

# F50-31

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:1872-1877`

###### Artículo 642-3. Bonificación por la escritura pública de separación y divorcio y de extinción de pareja estable.

1\. Puede disfrutar de una bonificación del 100 % de la cuota gradual de la modalidad de actos jurídicos documentados la escritura pública otorgada por los cónyuges en la que acuerdan, en los términos que regula la ley, su separación o divorcio de mutuo acuerdo.

2\. La misma bonificación se aplica a las escrituras públicas que documentan la extinción de común acuerdo de la pareja estable formalizada por los convivientes, de acuerdo con el artículo 234-4 del libro segundo del Código civil de Cataluña, relativo a la persona y la familia, aprobado por la Ley 25/2010, de 29 de julio.

```catala-metadata
declaration scope FiftySeparation:
  input gross_tax content money
  input mutual_separation_or_divorce content boolean
  input mutual_partnership_termination content boolean
  output relief_amount content money

```

```catala
scope FiftySeparation:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (mutual_separation_or_divorce or mutual_partnership_termination)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
