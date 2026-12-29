> Module Isd_cataluna_business_assets
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-07 — ISD 2026 · Cataluña · Actividad y afectación

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:613-619`

###### Artículo 631-7. Concepto de actividad empresarial o profesional.

1\. A efectos de la aplicación de la reducción que establece esta subsección, tiene la consideración de actividad empresarial o profesional la actividad que, a través del trabajo personal o de la participación en el capital, o de ambos factores conjuntamente, supone la ordenación, por cuenta propia, de medios de producción o de recursos humanos, o de unos y otros a la vez, con la finalidad de intervenir en la producción o la distribución de bienes y de servicios. En particular, tienen tal consideración las actividades extractivas, de fabricación, de comercio o de prestación de servicios, incluidas las de artesanía, agrícolas, forestales, ganaderas, pesqueras, de construcción o mineras, y el ejercicio de profesiones liberales, artísticas y deportivas.

2\. Se determinan por reglamento las condiciones y los requisitos de acreditación de una actividad empresarial o profesional a efectos de lo establecido en el apartado 1.

3\. Sin perjuicio de lo dispuesto en el apartado anterior, se entiende que el arrendamiento de inmuebles se realiza como actividad empresarial cuando para la ordenación de la actividad se tiene empleada como mínimo una persona con contrato laboral y a jornada completa.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:621-633`

###### Artículo 631-8. Bienes afectos.

1\. A efectos de la aplicación de la reducción que establece esta subsección, tienen la consideración de elementos patrimoniales afectos a una actividad económica:

a) Los bienes inmuebles en los que se realiza la actividad.

b) Los bienes destinados a la oferta de servicios económicos y socioculturales para el personal al servicio de la actividad, salvo aquellos bienes destinados al ocio o el tiempo libre o, en general, los bienes de uso particular del titular de la actividad económica.

c) Los demás elementos patrimoniales que sean necesarios para obtener los rendimientos de la actividad; en ningún caso tienen esta consideración los activos representativos de la participación en fondos propios de una entidad ni los activos representativos de la cesión de capital a terceros.

2\. Si los elementos patrimoniales a que se refiere el apartado 1 sirven tan solo parcialmente al objeto de la actividad económica, se entiende que la afectación se limita a la parte de estos elementos que realmente se utilice en la actividad de que se trate; en ningún caso son susceptibles de afectación parcial los elementos patrimoniales indivisibles.

3\. Se determinan por reglamento, con carácter exhaustivo, las condiciones y los requisitos que deben cumplir los elementos patrimoniales para ser considerados afectos a la actividad económica a efectos de la reducción establecida en esta subsección.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:685-687`

###### Artículo 631-13. Actividad económica y bienes afectos.

Para determinar, al efecto de la reducción establecida en esta subsección, si se desarrolla una actividad económica, o si esta actividad tiene elementos patrimoniales afectos, es preciso atenerse, respectivamente, a las reglas que determinan los artículos 631-7 y 631-8, excepto con relación a los activos a que se refiere el último inciso de la letra *c* del artículo 631-8.1, los que pueden estar afectos a la actividad económica.

```catala-metadata
declaration scope CataloniaIsdBusinessAssets:
  input asset_value content money
  input business_use_fraction content decimal
  input organized_activity content boolean
  input rental_activity content boolean
  input full_time_employees content integer
  input necessary_asset content boolean
  input private_or_excluded_asset content boolean
  output economic_activity content boolean
  output affected_value content decimal
```

```catala
scope CataloniaIsdBusinessAssets:
  label ordinary_activity
  definition economic_activity equals organized_activity

  exception ordinary_activity
  definition economic_activity
  under condition rental_activity
  consequence equals full_time_employees >= 1

  # El expediente clasifica los activos financieros según la remisión del 631-13
  # y acredita la divisibilidad cuando el uso es parcial.
  definition affected_value equals
    if economic_activity and necessary_asset and not private_or_excluded_asset
    then (decimal of (Money.max of $0, asset_value))
         * (Decimal.max of 0.0, (Decimal.min of 1.0, business_use_fraction))
    else 0.0
```
