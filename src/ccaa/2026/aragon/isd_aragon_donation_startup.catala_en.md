> Module Isd_aragon_donation_startup

# W8-AR-15 · ISD 2026 · Aragón · Donaciones · creación de empleo

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1411-1427`

###### Artículo 132-5. Reducción por la creación de empresas y empleo.

1\. Las adquisiciones lucrativas *inter vivos* que se destinen a la creación de una empresa, sea individual, negocio profesional o entidad societaria, tendrán una reducción de la base imponible del 99 por 100 cuando cumplan los siguientes requisitos:

a) La empresa creada deberá desarrollar una actividad económica, sin que pueda tener como actividad principal la gestión de un patrimonio mobiliario o inmobiliario a que se refiere el artículo 4.8.Dos.a) de la Ley del Impuesto sobre el Patrimonio.

b) La empresa creada deberá emplear a un trabajador con contrato laboral y a jornada completa distinto del contribuyente que se aplique la reducción.

c) En el plazo de 18 meses desde el devengo del impuesto, se deberá destinar lo donado a la adquisición de activos afectos a su actividad económica. A estos efectos, se considerarán activos afectos los gastos de constitución y establecimiento de la empresa.

d) Durante cinco años desde su creación, deberán mantenerse la actividad económica y los puestos de trabajo.

e) La base de la reducción será el valor del bien que, adquirido lucrativamente, sea efectivamente invertido en la creación de la empresa.

f) La reducción deberá aplicarse en el período voluntario de declaración. En el supuesto de que, con posterioridad, no se cumplieran los requisitos de mantenimiento anteriores, deberá presentarse una autoliquidación complementaria por el importe de las cantidades dejadas de ingresar, junto con los correspondientes intereses de demora, en el plazo de un mes a contar desde el día en que se produzca el incumplimiento.

2\. Esta reducción tiene el carácter de propia a los efectos del artículo 48 de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y ciudades con Estatuto de Autonomía.


```catala-metadata
declaration scope AragonIsdDonationStartup:
  input invested_amount content money
  input accrual_date content date
  input investment_date content date
  input active_business content boolean
  input other_full_time_workers content integer
  input jobs_and_activity_retained content boolean
  input elected_in_time content boolean
  output startup_reduction content money
  output startup_reduction_exact content decimal
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AragonIsdDonationStartup:
  definition startup_reduction_exact equals
    if elected_in_time and active_business and other_full_time_workers >= 1
      and jobs_and_activity_retained and investment_date >= accrual_date
      and investment_date <= (Date.add_round_down of accrual_date, 18 month)
    then 99% * (positive of invested_amount) else 0.0
  definition startup_reduction equals money of startup_reduction_exact
```
