> Module Valencia_minimum_2023
> Using Fiscal_types
> Using Minimo_personal

## Artículo 2 bis. Mínimo personal y familiar.

1\. Se establecen los siguientes importes para el mínimo del contribuyente regulado en el artículo 57 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

a) El mínimo del contribuyente será, con carácter general, de 6.105 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.265 euros anuales; si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.540 euros anuales.

```catala-metadata
declaration scope ValenciaTaxpayerMinimum2023:
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_personal_allowance content money
```

```catala
scope ValenciaTaxpayerMinimum2023:
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age
  label general_minimum_art_2_bis_1_a
  definition regional_taxpayer_personal_allowance equals $6,105.00
  label over_65_increase_art_2_bis_1_b
  exception general_minimum_art_2_bis_1_a
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 65
  consequence equals $6,105.00 + $1,265.00
  label over_75_additional_increase_art_2_bis_1_b
  exception over_65_increase_art_2_bis_1_b
  definition regional_taxpayer_personal_allowance
  under condition taxpayer_age >= 75
  consequence equals $6,105.00 + $1,265.00 + $1,540.00
```
