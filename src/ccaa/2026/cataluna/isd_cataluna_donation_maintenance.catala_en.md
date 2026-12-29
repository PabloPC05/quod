> Module Isd_cataluna_donation_maintenance

# W8-CT-21 — ISD 2026 · Cataluña · Donaciones · permanencia

```catala-metadata
declaration scope CataloniaIsdDonationMaintenance:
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

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1115-1117`

###### Artículo 632-18. Ámbito de aplicación.

Las reducciones que establecen las subsecciones de primera a sexta se aplican tanto en caso de adquisición de la plena propiedad o de la nuda propiedad como en caso de adquisición de cualquier otro derecho sobre los bienes afectados.

## `sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md:1119-1125`

###### Artículo 632-19. Regla de mantenimiento de los bienes o derechos objeto de la donación.

1\. En las adquisiciones lucrativas entre vivos, el donatario no puede hacer actos de disposición ni operaciones societarias que, directamente o indirectamente, puedan dar lugar a una minoración sustancial del valor de los bienes o derechos objeto de la donación.

2\. En caso de incumplimiento de lo dispuesto en el apartado 1 o de las reglas de mantenimiento fijadas por los artículos 632-4, 632-7, 632-10, 632-13, 632-15 y 632-17, el sujeto pasivo debe pagar, dentro del plazo voluntario de presentación de la autoliquidación correspondiente a los actos de transmisión entre vivos, la parte del impuesto que haya dejado de ingresar como consecuencia de la reducción aplicada, junto con los intereses de demora que se hayan devengado.

3\. Se entiende que el incumplimiento a que se refiere el apartado 2 no se produce si los bienes y derechos han sido objeto de expropiación forzosa, se han perdido en virtud de resolución judicial o de disposición legal o se han perdido o han sido destruidos por causa de fuerza mayor.

```catala
scope CataloniaIsdDonationMaintenance:
  label ordinary_retention
  definition retention_met equals eligible_right and specific_retention_met and not substantial_loss

  exception ordinary_retention
  definition retention_met
  under condition eligible_right and (expropriation or compulsory_loss or force_majeure)
  consequence equals true

  definition amendment_required equals eligible_right and not retention_met

  definition amount_due equals
    if amendment_required then money of (
      (Decimal.max of 0.0, (decimal of unpaid_tax)) + (Decimal.max of 0.0, (decimal of late_interest)))
    else $0
```
