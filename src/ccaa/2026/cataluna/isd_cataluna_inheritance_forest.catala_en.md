> Module Isd_cataluna_inheritance_forest
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-13 — ISD 2026 · Cataluña · Sucesiones · finca forestal

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:735-745`

###### Artículo 631-20. Supuesto de aplicación.

1\. En las adquisiciones por causa de muerte que correspondan al cónyuge, a los descendientes, a los ascendientes o a los colaterales hasta el tercer grado del causante, puede aplicarse a la base imponible una reducción del 95 % del valor de las fincas rústicas de dedicación forestal, si cumplen alguno de los siguientes requisitos:

a) Disponer de un instrumento de ordenación forestal que haya sido aprobado por el departamento competente o que se apruebe en el plazo voluntario de presentación de la autoliquidación.

b) Ser gestionadas en el marco de un convenio, acuerdo o contrato de gestión forestal formalizado con la Administración forestal.

c) Estar ubicadas en terrenos que han sufrido incendios forestales en los veinticinco años anteriores a la fecha de la muerte del causante o que, de conformidad con la normativa forestal, han sido declarados zona de actuación urgente por razón de los incendios que han sufrido.

2\. La base sobre la que se aplica esta reducción comprende tanto el valor del terreno como, en su caso, el de las construcciones situadas en la finca forestal y que sean para utilidad exclusiva de la misma. Cuando la superficie forestal ordenada supera el cincuenta por ciento de la finca se aplica, en su caso, al valor de las construcciones con usos residenciales, con exclusión de los usos turísticos.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:749-751`

###### Artículo 631-21. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento de la finca rústica de dedicación forestal en el patrimonio del adquirente durante los diez años siguientes a la fecha de la muerte del causante, salvo que el adquirente fallezca en este plazo.

```catala-metadata
declaration scope CataloniaIsdInheritanceForest:
  input land_and_exclusive_buildings content money
  input residential_non_tourist_value content money
  input managed_fraction content decimal
  input eligible_relative content boolean
  input plan_approved_in_time content boolean
  input forest_agreement content boolean
  input urgent_zone content boolean
  input retention_met content boolean
  input accrual_date content date
  input years_since_fire content integer
  output forest_reduction content money
  output forest_reduction_exact content decimal
  output version_applicable content boolean
```

```catala
scope CataloniaIsdInheritanceForest:
  definition version_applicable equals accrual_date >= |2026-07-14|
  definition forest_reduction_exact equals
    let recent_fire equals years_since_fire >= 0 and years_since_fire <= 25 in
    let housing equals
      if managed_fraction > 50% then decimal of (Money.max of $0, residential_non_tourist_value)
      else 0.0 in
    if version_applicable and eligible_relative and retention_met and
       (plan_approved_in_time or forest_agreement or urgent_zone or recent_fire)
    then ((decimal of (Money.max of $0, land_and_exclusive_buildings)) + housing) * 95%
    else 0.0
  definition forest_reduction equals $1.00 * forest_reduction_exact
```
