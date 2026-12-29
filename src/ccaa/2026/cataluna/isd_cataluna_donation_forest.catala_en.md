> Module Isd_cataluna_donation_forest

# W8-CT-27 — ISD 2026 · Cataluña · Donaciones · finca forestal

```catala-metadata
declaration scope CataloniaIsdDonationForest:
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

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1095-1105`

###### Artículo 632-16. Supuesto de aplicación.

1\. En las donaciones o cualquier otro negocio jurídico gratuito equiparable entre vivos a favor del cónyuge, los descendientes, los ascendientes o los colaterales hasta el tercer grado del donante, puede aplicarse a la base imponible una reducción del 95 % del valor de las fincas rústicas de dedicación forestal, si cumplen alguno de los siguientes requisitos:

a) Disponer de un instrumento de ordenación forestal que haya sido aprobado por el departamento competente o que se apruebe en el plazo voluntario de presentación de la autoliquidación.

b) Ser gestionadas en el marco de un convenio, acuerdo o contrato de gestión forestal formalizado con la Administración forestal.

c) Estar ubicadas en terrenos que han sufrido incendios forestales en los veinticinco años anteriores a la fecha de la donación o que, de conformidad con la normativa forestal, han sido declarados zona de actuación urgente debido a los incendios que han sufrido.

2\. La base sobre la que se aplica esta bonificación comprende tanto el valor del terreno como, en su caso, el de las construcciones situadas en la finca forestal y que sean para utilidad exclusiva de la misma. Cuando la superficie forestal ordenada supera el cincuenta por ciento de la finca se aplica, en su caso, al valor de las construcciones con usos residenciales, con exclusión de los usos turísticos.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1109-1111`

###### Artículo 632-17. Regla de mantenimiento.

El disfrute definitivo de la reducción que establece esta subsección queda condicionado al mantenimiento de la finca rústica de dedicación forestal en el patrimonio del adquirente durante los diez años siguientes a la fecha de la donación o cualquier otro negocio jurídico gratuito equiparable entre vivos, salvo que el adquirente fallezca dentro de este plazo.

```catala
scope CataloniaIsdDonationForest:
  definition version_applicable equals accrual_date >= |2026-07-14|

  definition forest_reduction_exact equals
    let recent_fire equals years_since_fire >= 0 and years_since_fire <= 25 in
    let residential equals
      if managed_fraction > 50% then Decimal.max of 0.0, (decimal of residential_non_tourist_value)
      else 0.0
    in
    if version_applicable and eligible_relative and retention_met
       and (plan_approved_in_time or forest_agreement or urgent_zone or recent_fire)
    then ((Decimal.max of 0.0, (decimal of land_and_exclusive_buildings)) + residential) * 95%
    else 0.0

  definition forest_reduction equals money of forest_reduction_exact
```
