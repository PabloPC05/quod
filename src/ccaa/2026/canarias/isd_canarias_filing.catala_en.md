> Module Isd_canarias_filing

# W8-CA-16 · ISD 2026 · Canarias · Plazos, complementaria y tasación

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1353-1365`

###### Artículo 27. Plazo de presentación de las declaraciones y autoliquidaciones del impuesto sobre sucesiones y donaciones correspondiente a determinados hechos imponibles.

1\. Los documentos o declaraciones relativos a los hechos imponibles a los que se refiere la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se presentarán en los siguientes plazos:

a) Cuando se trate de adquisiciones por causa de muerte, incluidas las de los beneficiarios de contratos de seguro de vida, en el de seis meses, contados desde el día del fallecimiento del causante o desde aquel en que adquiera firmeza la declaración de fallecimiento.

El mismo plazo será aplicable a las adquisiciones del usufructo pendientes del fallecimiento del usufructuario, aunque la desmembración del dominio se hubiese realizado por acto *inter vivos*.

b) En los demás supuestos, en el de un mes, a contar desde el momento en que se cause el acto o contrato.

2\. En caso de incumplimiento de los requisitos exigidos para la aplicación de los beneficios fiscales establecidos por la Comunidad Autónoma de Canarias, el sujeto pasivo ha de regularizar su situación tributaria mediante la presentación de una autoliquidación complementaria, dentro del plazo de un mes desde el día siguiente a aquel en que se produzca el hecho determinante del incumplimiento, ingresando la parte dejada de ingresar junto con los intereses de demora.

A estos efectos, se considerará beneficio fiscal aquel que establezca exenciones, reducciones a la base imponible, deducciones en cuota y cualquier otro incentivo fiscal.

## `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:1371-1379`

###### Artículo 27 bis. Tasación pericial contradictoria y suspensión de las liquidaciones en supuestos especiales.

1\. En corrección del resultado obtenido en la comprobación de valores del Impuesto sobre Sucesiones y Donaciones, los interesados podrán promover la práctica de la tasación pericial contradictoria, mediante solicitud presentada dentro del plazo de la primera reclamación que proceda contra la liquidación efectuada sobre la base de los valores comprobados administrativamente.

Si el interesado estimase que la notificación no contiene expresión suficiente de los datos y motivos tenidos en cuenta para elevar los valores declarados y pusiere de manifiesto la omisión a través de un recurso de reposición o de una reclamación económico-administrativa, reservándose el derecho a promover tasación pericial contradictoria, el plazo a que se refiere el párrafo anterior se contará desde la fecha de firmeza en vía administrativa de la resolución del recurso o de la reclamación interpuesta.

2\. En el supuesto de que la tasación pericial fuese promovida por los transmitentes, el escrito de solicitud deberá presentarse en el plazo de un mes, contado a partir del día siguiente a la notificación separada de los valores resultantes de la comprobación.

3\. La presentación de la solicitud de tasación pericial contradictoria, o la reserva del derecho a promoverla a que se refiere el apartado 1 anterior, en caso de notificación conjunta de los valores y de las liquidaciones que los hayan tenido en cuenta, determinará la suspensión del ingreso de las liquidaciones practicadas y de los plazos de reclamación contra las mismas.

```catala-metadata
declaration scope IsdCanariasFiling:
  input death_or_pending_usufruct content boolean
  input accrual_date content date
  input breach_date content optional of date
  output filing_deadline content date
  output supplementary_deadline content optional of date

declaration scope IsdCanariasAppraisal:
  input transferor_request content boolean
  input separate_notice_date content optional of date
  input first_claim_deadline content date
  input reasoned_reservation content boolean
  input final_resolution_date content optional of date
  input deadline_after_finality content optional of date
  input joint_notice content boolean
  input request_date content optional of date
  output request_deadline content date
  output timely_request content boolean
  output payment_and_claims_suspended content boolean
```

```catala
scope IsdCanariasFiling:
  label ordinary_deadline
  definition filing_deadline equals Date.add_round_down of accrual_date, 1 month

  exception ordinary_deadline
  definition filing_deadline
  under condition death_or_pending_usufruct
  consequence equals Date.add_round_down of accrual_date, 6 month

  definition supplementary_deadline equals
    match breach_date with pattern
    -- Absent: Absent
    -- Present content breach: Present content (Date.add_round_down of (breach + 1 day), 1 month)

scope IsdCanariasAppraisal:
  assertion (match separate_notice_date with pattern
    -- Absent: not transferor_request
    -- Present content notice: true)
  assertion (match final_resolution_date with pattern
    -- Absent: deadline_after_finality = Absent
    -- Present content finality:
      (match deadline_after_finality with pattern
       -- Absent: not reasoned_reservation
       -- Present content deadline: deadline >= finality))

  label first_claim
  definition request_deadline equals
    if reasoned_reservation then
      (match deadline_after_finality with pattern
       -- Absent: first_claim_deadline
       -- Present content deadline: deadline)
    else first_claim_deadline

  exception first_claim
  definition request_deadline
  under condition transferor_request
  consequence equals
    match separate_notice_date with pattern
    -- Absent: first_claim_deadline
    -- Present content notice: Date.add_round_down of (notice + 1 day), 1 month

  definition timely_request equals
    match request_date with pattern
    -- Absent: false
    -- Present content request:
      let within_period equals
        if transferor_request then
          (match separate_notice_date with pattern
           -- Absent: false
           -- Present content notice: request > notice)
        else if reasoned_reservation then
          (match final_resolution_date with pattern
           -- Absent: false
           -- Present content finality: request >= finality)
        else true
      in within_period and request <= request_deadline

  definition payment_and_claims_suspended equals
    timely_request or (reasoned_reservation and joint_notice)
```
