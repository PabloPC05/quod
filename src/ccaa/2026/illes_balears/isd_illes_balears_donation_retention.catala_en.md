> Module Isd_illes_balears_donation_retention
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-17 · ISD 2026 · Illes Balears · Donaciones · mantenimiento empresarial

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1653-1665`

###### Artículo 44. Regla de mantenimiento de la adquisición.

1\. El disfrute definitivo de las reducciones establecidas en los artículos 41 y 42 anteriores quedará condicionado al cumplimiento de los siguientes requisitos:

a) Que el donante tenga 60 o más años o se encuentre en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) Que, si el donante ejerce funciones de dirección en la empresa, negocio o entidad, deje de ejercerlas y de percibir remuneraciones por dicho ejercicio desde el momento de la transmisión. A tales efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al consejo de administración de la sociedad.

c) Que el donatario mantenga lo adquirido y tenga derecho a la exención citada en el impuesto sobre el patrimonio durante los cinco años siguientes a la fecha de la escritura pública de donación, salvo que fallezca dentro de este plazo.

2\. Asimismo, el donatario no podrá realizar actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

3\. En caso de que no se cumplan los requisitos anteriores, deberá pagarse la parte del impuesto que se haya dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora, mediante una autoliquidación complementaria que deberá presentarse en el plazo de un mes que se contará desde la fecha en que se produzca el incumplimiento.

```catala-metadata
declaration scope BalearicIslandsIsdDonationRetention:
  input donor_age content integer
  input donor_incapacitated content boolean
  input managed_business content boolean
  input management_and_pay_ceased content boolean
  input retained_and_exempt content boolean
  input acquirer_died content boolean
  input value_preserved content boolean
  output retention_met content boolean
```

```catala
scope BalearicIslandsIsdDonationRetention:
  label retention
  definition retention_met equals
    (donor_age >= 60 or donor_incapacitated)
    and (if managed_business then management_and_pay_ceased else true)
    and retained_and_exempt and value_preserved

  exception retention
  definition retention_met
  under condition acquirer_died
  consequence equals
    (donor_age >= 60 or donor_incapacitated)
    and (if managed_business then management_and_pay_ceased else true)
    and value_preserved
```
