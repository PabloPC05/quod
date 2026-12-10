> Module Minimo_personal
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Artículo 57. Mínimo del contribuyente

## Artículo 57.1
El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

## Artículo 57.2
Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.

```catala-metadata
declaration scope TaxpayerPersonalAllowance:
  input taxpayer_age content integer
  output taxpayer_personal_allowance content money
```

```catala
scope TaxpayerPersonalAllowance:
  label base_rule
  definition taxpayer_personal_allowance equals €5,550

  label over_65_rule
  exception base_rule
  definition taxpayer_personal_allowance
  under condition taxpayer_age > 65
  consequence equals €5,550 + €1,150

  exception over_65_rule
  definition taxpayer_personal_allowance
  under condition taxpayer_age > 75
  consequence equals €5,550 + €1,150 + €1,400
```
