> Module Andalucia_minimum_2023
> Using Fiscal_types
> Using Minimo_personal

## Artículo 23 bis. Mínimo personal y familiar.

De conformidad con lo dispuesto en el artículo 46.1.a) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se incrementan los mínimos del contribuyente, por descendientes, por ascendientes y por discapacidad establecidos en los artículos 57, 58, 59 y 60 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, que quedan fijados en los siguientes importes:

1\. El mínimo del contribuyente regulado por el artículo 57 de la Ley 35/2006, de 28 de noviembre, será:

a) Con carácter general, 5.790 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.200 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.460 euros anuales.

```catala-metadata
declaration scope AndaluciaTaxpayerMinimum2023:
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money
```

```catala
scope AndaluciaTaxpayerMinimum2023:
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age
  label general_minimum_art_23_bis_1_a
  definition regional_taxpayer_personal_allowance equals $5,790.00
  label over_65_increase_art_23_bis_1_b
  exception general_minimum_art_23_bis_1_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $5,790.00 + $1,200.00
  label over_75_additional_increase_art_23_bis_1_b
  exception over_65_increase_art_23_bis_1_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $5,790.00 + $1,200.00 + $1,460.00
```
