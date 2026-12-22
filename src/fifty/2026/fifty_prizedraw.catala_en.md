> Module Fifty_prizedraw

# F50-05

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:2031-2036`

###### Artículo 652-4. Base imponible y tipos de gravamen de las combinaciones aleatorias.

1\. La base imponible de las combinaciones aleatorias con finalidades publicitarias y promocionales está constituida por el valor de los premios ofertados.

2\. El tipo tributario aplicable a las combinaciones aleatorias es del 10 %.

```catala-metadata
declaration scope FiftyPrizeDraw:
  input prize_value content money
  input promotional_draw content boolean
  output tax_amount content money

```

```catala
scope FiftyPrizeDraw:
  label article_amount
  definition tax_amount equals
    if (prize_value > $0) and (promotional_draw)
    then $1.00 * ((decimal of prize_value) * 0.10000) else $0
```
