> Module Isd_cataluna_inheritance_maintenance
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-04 — ISD 2026 · Cataluña · Sucesiones · permanencia

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:885-891`

###### Artículo 631-33. Regla de mantenimiento de los bienes o derechos adquiridos.

1\. En las adquisiciones por causa de muerte, el causahabiente no puede hacer actos de disposición ni operaciones societarias que, directamente o indirectamente, puedan dar lugar a una minoración sustancial del valor de los bienes o derechos adquiridos o, en caso de subrogación, de los bienes o derechos subrogados.

2\. En caso de incumplimiento de lo dispuesto en el apartado 1 o de las reglas de mantenimiento fijadas por los artículos 631-9, 631-14, 631-19, 631-21, 631-24, 631-26 y 631-28, el sujeto pasivo debe pagar, dentro del plazo voluntario de presentación de la autoliquidación correspondiente a los actos de transmisión entre vivos, la parte del impuesto que había dejado de ingresar como consecuencia de la reducción aplicada, junto a los intereses de demora que se hayan devengado.

3\. Se entiende que el incumplimiento a que se refiere el apartado 2 no se produce si el bien ha sido objeto de expropiación forzosa, se ha perdido en virtud de resolución judicial o de disposición legal o se ha perdido o ha sido destruido por causa de fuerza mayor.

```catala-metadata
declaration scope CataloniaIsdInheritanceMaintenance:
  input eligible_right content boolean
  input substantial_loss content boolean
  input specific_retention_met content boolean
  input expropriation content boolean
  input compulsory_loss content boolean
  input force_majeure content boolean
  input unpaid_tax content money
  input late_interest content money
  output retention_met content boolean
  output amendment_required content boolean
  output amount_due content money
```

```catala
scope CataloniaIsdInheritanceMaintenance:
  label ordinary_retention
  definition retention_met equals eligible_right and specific_retention_met and not substantial_loss

  exception ordinary_retention
  definition retention_met
  under condition expropriation or compulsory_loss or force_majeure
  consequence equals eligible_right

  definition amendment_required equals eligible_right and not retention_met
  definition amount_due equals
    if amendment_required then
      $1.00 * ((decimal of (Money.max of $0, unpaid_tax)) + (decimal of (Money.max of $0, late_interest)))
    else $0
```
