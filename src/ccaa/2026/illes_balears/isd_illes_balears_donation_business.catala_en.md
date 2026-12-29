> Module Isd_illes_balears_donation_business
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-IB-18 · ISD 2026 · Illes Balears · Donaciones · empresa y empleo

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1629-1631`

###### Artículo 41. Reducciones por adquisición de bienes y derechos afectos a actividades económicas.

En los casos en los que en una adquisición lucrativa entre vivos a favor del cónyuge o de los descendientes esté incluido el valor de una empresa individual o de un negocio profesional a los que sea de aplicación la exención regulada en el apartado ocho del artículo 4 de la Ley del Impuesto sobre el Patrimonio, para obtener la base liquidable se aplicará en la imponible una reducción del 95 % del citado valor.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1633-1635`

###### Artículo 42. Reducciones por adquisición de participaciones sociales en entidades.

En los casos en los que en una adquisición lucrativa entre vivos a favor del cónyuge o de los descendientes esté incluido el valor de participaciones en entidades a las que sea de aplicación la exención regulada en el apartado ocho del artículo 4 de la Ley del Impuesto sobre el Patrimonio, para obtener la base liquidable se aplicará en la imponible una reducción del 95 % del citado valor.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1637-1649`

###### Artículo 43. Reducciones por adquisición de bienes y derechos afectos a actividades económicas o por adquisición de participaciones sociales en entidades, cuando se mantengan los puestos de trabajo.

1\. En los casos en que en una adquisición lucrativa entre vivos a favor del cónyuge o de los descendientes esté incluido el valor de una empresa individual o de un negocio profesional a los que sea aplicable la exención regulada en el apartado ocho del artículo 4 de la Ley del Impuesto sobre el Patrimonio, para obtener la base liquidable se aplicará en la imponible una reducción del 99 % del citado valor, siempre y cuando el donatario mantenga los puestos de trabajo de la empresa o el negocio recibido durante el plazo establecido en el artículo 44 de este texto refundido, y se cumplan todos los requisitos contenidos en este último precepto legal.

2\. Asimismo, en los casos en que en una adquisición lucrativa entre vivos a favor del cónyuge o de los descendientes estuviera incluido el valor de participaciones en entidades a las que sea aplicable la exención regulada en el apartado ocho del artículo 4 de la Ley del Impuesto sobre el Patrimonio, para obtener la base liquidable se aplicará en la imponible una reducción del 99 % del citado valor, siempre y cuando el donatario mantenga los puestos de trabajo de la entidad durante el plazo a que se refiere el apartado anterior y se cumplan todos los requisitos contenidos en el citado artículo 44 del presente texto refundido.

3\. A tales efectos, se considerará que se mantienen los puestos de trabajo cuando se mantenga la plantilla media total de la empresa, el negocio o la entidad, calculada en la forma prevista en el artículo 102 de la Ley del impuesto sobre sociedades.

4\. En el supuesto de que no se cumpla el requisito de mantenimiento de los puestos de trabajo antes mencionado, deberá pagarse la parte del impuesto que se haya dejado de ingresar como consecuencia de la reducción practicada.

A tales efectos, el obligado tributario deberá presentar una autoliquidación complementaria en el plazo de un mes que se contará desde la fecha en que se produzca el incumplimiento y deberá ingresar, junto con la cuota resultante, los intereses de demora correspondientes.

5\. Las reducciones reguladas en este artículo son incompatibles con las reducciones previstas en los artículos 41 y 42 de este texto refundido.

## `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1653-1665`

###### Artículo 44. Regla de mantenimiento de la adquisición.

1\. El disfrute definitivo de las reducciones establecidas en los artículos 41 y 42 anteriores quedará condicionado al cumplimiento de los siguientes requisitos:

a) Que el donante tenga 60 o más años o se encuentre en situación de incapacidad permanente, en grado de absoluta o gran invalidez.

b) Que, si el donante ejerce funciones de dirección en la empresa, negocio o entidad, deje de ejercerlas y de percibir remuneraciones por dicho ejercicio desde el momento de la transmisión. A tales efectos, no se entenderá comprendida entre las funciones de dirección la mera pertenencia al consejo de administración de la sociedad.

c) Que el donatario mantenga lo adquirido y tenga derecho a la exención citada en el impuesto sobre el patrimonio durante los cinco años siguientes a la fecha de la escritura pública de donación, salvo que fallezca dentro de este plazo.

2\. Asimismo, el donatario no podrá realizar actos de disposición ni operaciones societarias que, directa o indirectamente, puedan dar lugar a una minoración sustancial del valor de la adquisición.

3\. En caso de que no se cumplan los requisitos anteriores, deberá pagarse la parte del impuesto que se haya dejado de ingresar como consecuencia de la reducción practicada y los intereses de demora, mediante una autoliquidación complementaria que deberá presentarse en el plazo de un mes que se contará desde la fecha en que se produzca el incumplimiento.

```catala-metadata
declaration scope BalearicIslandsIsdDonationBusiness:
  input exempt_business_value content money
  input spouse_or_descendant content boolean
  input retention_met content boolean
  input employment_option content boolean
  input initial_workforce content decimal
  input retained_workforce content decimal
  output family_business_reduction content money
  output family_business_reduction_exact content decimal
```

```catala
scope BalearicIslandsIsdDonationBusiness:
  label ordinary_reduction
  definition family_business_reduction_exact equals
    if spouse_or_descendant and retention_met and exempt_business_value > $0
    then (decimal of exempt_business_value) * 95% else 0.0

  exception ordinary_reduction
  definition family_business_reduction_exact
  under condition employment_option
  consequence equals
    if spouse_or_descendant and retention_met and exempt_business_value > $0
      and retained_workforce >= initial_workforce
    then (decimal of exempt_business_value) * 99% else 0.0

  definition family_business_reduction equals money of family_business_reduction_exact
```
