> Module Galicia_minimum_2025

# Galicia 2025 — mínimo personal y familiar autonómico

## Artículo 4 bis. Mínimo personal y familiar.

Las cuantías correspondientes a los mínimos del contribuyente, por descendientes, por ascendientes y por discapacidad establecidos en los artículos 57, 58, 59 y 60 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas, y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, quedan fijadas en los siguientes importes:

1\. El mínimo del contribuyente regulado por el artículo 57 de la Ley 35/2006, de 28 de noviembre, será:

a) Con carácter general, 5.789 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.199 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.460 euros anuales.

```catala-metadata
declaration scope GaliciaTaxpayerMinimum2025:
  input taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money
```

```catala
scope GaliciaTaxpayerMinimum2025:
  label general_allowance_art_4_bis_uno_a
  definition regional_taxpayer_personal_allowance equals $5,789.00
  label over_65_increase_art_4_bis_uno_b
  exception general_allowance_art_4_bis_uno_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $6,988.00
  label over_75_additional_increase_art_4_bis_uno_b
  exception over_65_increase_art_4_bis_uno_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $8,448.00
```
