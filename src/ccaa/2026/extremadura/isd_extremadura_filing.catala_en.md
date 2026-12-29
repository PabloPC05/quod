> Module Isd_extremadura_filing
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-03 — ISD 2026 · Extremadura · Plazos, tasación y certificados

```catala-metadata
declaration scope ExtremaduraIsdFiling:
  input accrual_date content date
  input filing_date content date
  input on_death content boolean
  input adjusted_deadline content date
  input challenge_timely content boolean
  input joint_notice content boolean
  input right_reserved content boolean
  input bank_accounts content integer
  input valid_certificates content integer
  output timely_filing content boolean
  output collection_suspended content boolean
  output missing_certificates content integer
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1238-1242 -->

###### Artículo 34. Tasación Pericial Contradictoria en el Impuesto sobre Sucesiones y Donaciones.

1\. En corrección del resultado obtenido en la comprobación de valores del Impuesto sobre Sucesiones y Donaciones, los interesados podrán promover la práctica de la tasación pericial contradictoria mediante solicitud presentada dentro del plazo del primer recurso o reclamación que proceda contra la liquidación efectuada de acuerdo con los valores comprobados administrativamente, en los términos previstos en el artículo 135.1 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

2\. La presentación de la solicitud de tasación pericial contradictoria o la reserva del derecho a promoverla, en caso de notificación conjunta de los valores y de las liquidaciones que los hayan tenido en cuenta, determinará la suspensión del ingreso de las liquidaciones practicadas y de los plazos de reclamación que contra las liquidaciones procedan.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1244-1246 -->

###### Artículo 35. Obligaciones formales del sujeto pasivo en el Impuesto sobre Sucesiones y Donaciones.

En el caso de transmisiones «mortis causa», los sujetos pasivos estarán obligados a presentar junto con la declaración tributaria a que se refiere el artículo 31 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, un certificado emitido por la entidad financiera correspondiente por cada cuenta bancaria de la cual fuera titular el causante, en el que deberán constar los movimientos efectuados en el período del año natural anterior a su fallecimiento.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1846-1854 -->

###### Artículo 70. Plazo de presentación de las declaraciones o autoliquidaciones en el Impuesto sobre Sucesiones y Donaciones y en el Impuesto sobre transmisiones Patrimoniales y Actos Jurídicos Documentados.

1\. El plazo de presentación de las declaraciones o autoliquidaciones derivadas de los hechos imponibles sujetos al Impuesto sobre Sucesiones y Donaciones en las adquisiciones «mortis causa», será de seis meses, y en las adquisiciones por donación o título equiparable, de un mes. En ambos casos, el plazo se contará desde la fecha de la sucesión o del contrato.

2\. El plazo de presentación de las autoliquidaciones derivadas de los hechos imponibles sujetos al Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, junto con el documento o la declaración escrita sustitutiva del documento, será de un mes contado desde la fecha en que se cause el acto o contrato.

3\. El cómputo de los plazos a que se refieren los dos apartados anteriores, se hará de acuerdo con lo dispuesto en el artículo 30 de la Ley 39/2015, de 1 de octubre, del Procedimiento Administrativo Común de las Administraciones Públicas.

4\. El Consejo de Gobierno, mediante decreto, podrá modificar los plazos de presentación establecidos en los apartados 1 y 2.

## Cálculo · ADR 084 §§1 y 3

```catala
# adjusted_deadline incorpora el calendario administrativo. Cada certificado válido
# corresponde a una cuenta distinta y cubre el año natural anterior al fallecimiento.
scope ExtremaduraIsdFiling:
  definition timely_filing equals
    let months_due equals if on_death then 6 month else 1 month in
    let ordinary_end equals Date.add_round_down of accrual_date, months_due in
    filing_date >= accrual_date and filing_date <= (Date.max of ordinary_end, adjusted_deadline)

  definition collection_suspended equals challenge_timely or (joint_notice and right_reserved)

  definition missing_certificates equals
    if on_death then Integer.max of 0, (bank_accounts - (Integer.max of 0, valid_certificates))
    else 0
```
