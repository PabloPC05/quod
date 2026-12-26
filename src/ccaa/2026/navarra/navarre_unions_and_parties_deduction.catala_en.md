> Module Navarre_unions_and_parties_deduction

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, norma fijada `CCAA_NAVARRA` en `sources/MANIFEST.json`.


## Metadata congelada

```catala-metadata
declaration scope NavarreUnionAndPartyDeduction:
  # Art. 62.6: 15 por 100 de las cuotas sindicales, con una base máxima de 600 euros anuales.
  input earns_employment_income content boolean
  input union_dues content money
  input dues_declared_by_the_organization content boolean
  # Art. 62.8: 15 por 100 de las cuotas y aportaciones a partidos, con la misma base máxima.
  input political_party_contributions content money
  input contributions_declared_by_the_party content boolean
  internal union_base content decimal
  internal party_base content decimal
  output union_dues_deduction content money
  output political_party_deduction content money
```

```catala
scope NavarreUnionAndPartyDeduction:
  definition union_base equals Decimal.min of 600.0, (Decimal.max of 0.0, (decimal of union_dues))
  definition party_base equals Decimal.min of 600.0, (Decimal.max of 0.0, (decimal of political_party_contributions))
  label no_employment_income
  definition union_dues_deduction equals $0.00
  exception no_employment_income
  definition union_dues_deduction
  under condition earns_employment_income and dues_declared_by_the_organization
  consequence equals $1.00 * (union_base * 15%)
  definition political_party_deduction equals
    if contributions_declared_by_the_party then $1.00 * (party_base * 15%) else $0
```

## Texto legal literal

6\. Deducción por cuotas sindicales.

Los sujetos pasivos que obtengan rendimientos del trabajo podrán deducir el 15 por 100 de las cuotas satisfechas a los sindicatos. La base de esta deducción tendrá un límite máximo de 600 euros anuales.

La deducción estará condicionada a que las cuotas satisfechas por los sujetos pasivos figuren en las declaraciones presentadas por los sindicatos ante la administración tributaria en los modelos establecidos en la normativa tributaria.

8\. Deducción por cuotas y aportaciones a partidos políticos.

Será deducible el 15 por 100 de las cuotas de afiliación y las aportaciones satisfechas a partidos políticos, federaciones, coaliciones o agrupaciones de electores, siempre que dichas cuotas y aportaciones resulten acreditadas según el artículo 8.º 1 de la Ley Orgánica 8/2007, de 4 de julio, sobre financiación de los partidos políticos. La base de esta deducción tendrá un límite máximo de 600 euros anuales.

La deducción estará condicionada a que las cuotas satisfechas por los sujetos pasivos figuren en las declaraciones presentadas por los partidos políticos, federaciones, coaliciones o agrupaciones de electores ante la Administración en los modelos establecidos en la normativa tributaria.
