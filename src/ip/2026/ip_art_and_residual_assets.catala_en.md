> Module Ip_art_and_residual_assets

# W5-IP-12 — Valoración y reglas de los artículos IP 19, IP 24

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

###### Artículo 19. Objetos de arte y antigüedades.

Uno. Los objetos de arte o antigüedades se computarán por el valor de mercado en la fecha de devengo del Impuesto.

Dos. Sin perjuicio de la exención que se contempla en el artículo 4 apartados Uno, Dos y Tres de la presente Ley, se entenderá por:

a) Objetos de arte: Las pinturas, esculturas, dibujos, grabados, litografías u otros análogos, siempre que en todos los casos, se trate de obras originales.

b) Antigüedades: Los bienes muebles, útiles u ornamentales, excluidos los objetos de arte, que tengan más de cien años de antigüedad y cuyas características originales fundamentales no hubieran sido alteradas por modificaciones o reparaciones efectuadas durante los cien últimos años.

###### Artículo 24. Demás bienes y derechos de contenido económico.

Los demás bienes y derechos de contenido económico, atribuibles al sujeto pasivo, se valorarán por su precio de mercado en la fecha del devengo del Impuesto.

```catala-metadata
# Arts. 19 y 24 de la Ley 19/1991: valoración de los objetos de arte y de las antigüedades por su
# valor de mercado, con las definiciones del art. 19.dos (obra original; más de cien años y
# características originales no alteradas), y cláusula residual de los demás bienes y derechos de
# contenido económico.
declaration scope IpArtAndAntiquesValue:
  # Art. 19.uno LIP: «Los objetos de arte o antigüedades se computarán por el valor de mercado en la
  # fecha de devengo del Impuesto».
  input market_value content money
  # Art. 19.dos.a) LIP: «Las pinturas, esculturas, dibujos, grabados, litografías u otros análogos,
  # siempre que en todos los casos, se trate de obras originales».
  input is_original_work content boolean
  # Art. 19.dos.b) LIP: «Los bienes muebles, útiles u ornamentales, excluidos los objetos de arte,
  # que tengan más de cien años de antigüedad».
  input age_years content integer
  input original_characteristics_unmodified content boolean
  output art_and_antiques_value content money
  output qualifies_as_art_or_antique content boolean

declaration scope IpResidualAssetsValue:
  # Art. 24 LIP: «Los demás bienes y derechos de contenido económico, atribuibles al sujeto pasivo,
  # se valorarán por su precio de mercado en la fecha del devengo del Impuesto».
  input market_price content money
  output residual_assets_value content money
```

```catala
scope IpArtAndAntiquesValue:
  definition qualifies_as_art_or_antique equals
    is_original_work or (age_years > 100 and original_characteristics_unmodified)
  definition art_and_antiques_value equals
    if qualifies_as_art_or_antique then market_value else $0.00

scope IpResidualAssetsValue:
  definition residual_assets_value equals market_price
```
