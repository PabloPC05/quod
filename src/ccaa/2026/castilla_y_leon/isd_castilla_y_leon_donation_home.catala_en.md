> Module Isd_castilla_y_leon_donation_home
> Using Fiscal_types

# W8-CL-07 · ISD 2026 · Castilla y León · Donaciones · primera vivienda

## `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:678-696`

###### Artículo 19. Reducción por donaciones para la adquisición de vivienda habitual.

1\. En la donación de dinero destinado a la adquisición de la primera vivienda habitual efectuada por ascendientes, adoptantes o por aquellas personas que hubieran realizado un acogimiento familiar permanente o preadoptivo, se aplicará una reducción del 99 por 100 del importe de la donación, siempre que se cumplan los siguientes requisitos:

a) Que el donatario tenga menos de 36 años o la consideración legal de persona con discapacidad en grado igual o superior al 65 por 100 en la fecha de la formalización de la donación.

b) Que el importe íntegro de la donación se destine a la compra de la primera vivienda habitual.

c) Que la vivienda esté situada en el territorio de la Comunidad de Castilla y León.

d) Que la adquisición de la vivienda se efectúe dentro del período de autoliquidación del impuesto correspondiente a la donación, debiendo aportar el documento en el que se formalice la compraventa. En este documento deberá hacerse constar la donación recibida y su aplicación al pago del precio de la vivienda habitual.

2\. El importe máximo de la donación con derecho a reducción será de:

180.000 euros, con carácter general.

250.000 euros, cuando el donatario tenga la consideración legal de persona con discapacidad en grado igual o superior al 65 por 100.

Estos límites son aplicables tanto en el caso de una única como de varias donaciones, cuando los donantes sean alguna de las personas a las que se refiere el apartado 1.

## Contrato de cálculo · ADR 083

La edad y la discapacidad se fijan al formalizar. El expediente comprueba la primera vivienda según el art. 10 y acumula las bases de todos los donantes admisibles. Se descuenta el consumo previo antes de aplicar el porcentaje.

Remisiones de entrada del expediente · `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:734-758`.

```catala-metadata
declaration scope IsdCastillaYLeonHomeGift:
  input donation_amount content money
  input previous_reduction_base content money
  input from_ascendant_or_foster_parent content boolean
  input donee_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input full_destination_first_local_home content boolean
  input purchase_document_records_gift content boolean
  input donation_date content date
  input home_acquisition_date content date
  input filing_deadline content date
  output first_home_donation_reduction content money
```

```catala
scope IsdCastillaYLeonHomeGift:
  assertion donation_amount >= $0 and previous_reduction_base >= $0
  assertion donee_completed_age >= 0 and filing_deadline >= donation_date
  definition first_home_donation_reduction equals
    let severe equals taxpayer_disability_level = AtLeast65 in
    let ceiling equals if severe then 250000.0 else 180000.0 in
    let remaining equals Decimal.max of 0.0, (ceiling - (decimal of previous_reduction_base)) in
    if from_ascendant_or_foster_parent and (donee_completed_age < 36 or severe)
      and full_destination_first_local_home and purchase_document_records_gift
      and home_acquisition_date >= donation_date and home_acquisition_date <= filing_deadline
    then money of (99% * (Decimal.min of remaining, (decimal of donation_amount)))
    else $0
```
