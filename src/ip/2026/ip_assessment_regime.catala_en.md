> Module Ip_assessment_regime

# W5-IP-15 — Valoración y reglas de los artículos IP 26, IP 27

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

###### Artículo 26. Determinación de la base imponible.

Con carácter general, la base imponible se determinará en régimen de estimación directa.

Cuando concurran las circunstancias previstas en el artículo 50 de la Ley General Tributaria, será aplicable el régimen de estimación indirecta de bases tributarias.

###### Artículo 27. Tasación pericial.

La tasación pericial contradictoria a que se refiere la Ley General Tributaria sólo será de aplicación a los bienes y derechos mencionados en los artículos 18, 19 y 24 de esta Ley, excepto cuando se haga uso de lo previsto en el párrafo segundo del artículo 18.

```catala-metadata
# Arts. 26 y 27 de la Ley 19/1991: régimen de determinación de la base imponible (estimación directa
# como regla general y estimación indirecta en los supuestos del art. 50 de la Ley General
# Tributaria) y bienes que admiten tasación pericial contradictoria.
declaration enumeration IpAssetClass:
  # Art. 27 LIP: bienes del art. 18 (joyas, vehículos, embarcaciones y aeronaves).
  -- MovableMarketValued
  # Art. 27 LIP: bienes de los arts. 19 y 24 (arte, antigüedades y cláusula residual).
  -- ArtAntiqueOrResidual
  # Art. 27 LIP: el resto de bienes del capítulo IV, que no admiten tasación pericial.
  -- OtherAssets

declaration enumeration IpAssessmentRegime:
  -- Direct
  # Art. 26, párr. 2 LIP: régimen de estimación indirecta cuando concurren las circunstancias del
  # art. 50 de la Ley General Tributaria.
  -- Indirect

declaration scope IpBaseAssessmentRegime:
  # Art. 26, párr. 2 LIP: «Cuando concurran las circunstancias previstas en el artículo 50 de la Ley
  # General Tributaria, será aplicable el régimen de estimación indirecta de bases tributarias».
  input article_50_lgt_circumstances_present content boolean
  # Art. 27 LIP: la tasación pericial contradictoria «sólo será de aplicación a los bienes y
  # derechos mencionados en los artículos 18, 19 y 24 de esta Ley».
  input asset_class content IpAssetClass
  # Art. 27 LIP: «excepto cuando se haga uso de lo previsto en el párrafo segundo del artículo 18»,
  # esto es, las tablas oficiales de valoración de vehículos usados.
  input uses_official_tables_article_18 content boolean
  output assessment_regime content IpAssessmentRegime
  output pericial_valuation_available content boolean
```

```catala
scope IpBaseAssessmentRegime:
  definition assessment_regime equals
    if article_50_lgt_circumstances_present
    then Indirect
    else Direct

  definition pericial_valuation_available equals
    not (uses_official_tables_article_18) and
      (match asset_class with pattern
       -- MovableMarketValued: true
       -- ArtAntiqueOrResidual: true
       -- OtherAssets: false)
```
