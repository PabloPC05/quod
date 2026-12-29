> Module Isd_cataluna_mutual_support
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-02 — ISD 2026 · Cataluña · Sucesiones · ayuda mutua

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:895-899`

###### Artículo 631-34. Relaciones de convivencia de ayuda mutua.

1\. En las adquisiciones por causa de muerte entre miembros de una relación de convivencia de ayuda mutua, los adquirentes quedan asimilados al resto de descendientes del grupo II que define el artículo 2, al efecto de la aplicación de las reducciones que establecen las subsecciones primera y sexta y al efecto de la aplicación del coeficiente multiplicador para la determinación de la cuota tributaria.

2\. Para poder disfrutar de la reducción establecida en el apartado 1, el conviviente o convivientes supervivientes deben acreditar la existencia de la relación de convivencia de ayuda mutua mediante la escritura pública de formalización de la relación, otorgada como mínimo dos años antes de la muerte del causante, o bien mediante un acta de notoriedad que demuestre un período mínimo de dos años de convivencia.

```catala-metadata
declaration scope CataloniaIsdMutualSupport:
  input deceased_on content date
  input deed_date content optional of date
  input notarized_cohabitation_years content integer
  input mutual_support content boolean
  output mutual_support_equivalence content boolean
```

```catala
scope CataloniaIsdMutualSupport:
  definition mutual_support_equivalence equals
    mutual_support and
    (notarized_cohabitation_years >= 2 or
      (match deed_date with pattern
       -- Absent: false
       -- Present content signed_on: (Date.add_round_down of signed_on, 2 year) <= deceased_on))
```
