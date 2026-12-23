> Module Madrid_minimum_2025

# Madrid 2025 — mínimo personal y familiar autonómico

## Artículo 2. Mínimo del contribuyente.

Para el cálculo del gravamen autonómico de la Comunidad de Madrid se aplicarán los siguientes importes de mínimo del contribuyente en sustitución de los establecidos en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 5.956,65 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.234,26 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.502,58 euros anuales.

```catala-metadata
declaration scope MadridTaxpayerMinimum2025:
  input taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money
```

```catala
scope MadridTaxpayerMinimum2025:
  label general_allowance_art_2_a
  definition regional_taxpayer_personal_allowance equals $5,956.65
  label over_65_increase_art_2_b
  exception general_allowance_art_2_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $7,190.91
  label over_75_additional_increase_art_2_b
  exception over_65_increase_art_2_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $8,693.49
```
