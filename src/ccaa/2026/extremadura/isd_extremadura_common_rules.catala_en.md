> Module Isd_extremadura_common_rules
> Using Fiscal_types
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-EX-01 — ISD 2026 · Extremadura · Equiparación, pago y opción

```catala-metadata
declaration scope ExtremaduraIsdCommonRules:
  input spouse content boolean
  input separated content boolean
  input certified_registration content boolean
  input public_partnership_document content boolean
  input traceable_payment content boolean
  input private_cash_deposit content money
  input future_requirement content boolean
  input explicit_option content boolean
  input granted_extension content boolean
  input applied_in_return content boolean
  input breach_date content optional of date
  input election_in_ordinary_period content boolean
  input no_payment_required content boolean
  output equivalent_spouse content boolean
  output payment_valid content boolean
  output option_valid content boolean
  output amendment_deadline content optional of date
```

## Texto legal

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1214-1216 -->

###### Artículo 31. Equiparaciones.

Se equiparán a los cónyuges las parejas de hecho que, en el momento del devengo del impuesto, acrediten esta situación mediante certificación de la inscripción en alguno de los registros específicos existentes en cualquier estado miembro de la Unión Europea, del Espacio Económico Europeo, de las Comunidades Autónomas o de los Ayuntamientos del lugar de residencia o mediante documento público en el que conste la constitución de dicha pareja.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1546-1574 -->

###### Artículo 52. Determinación de los conceptos en la aplicación de los Impuestos sobre Sucesiones y Donaciones y Transmisiones Patrimoniales y Actos Jurídicos Documentados.

1\. Para la aplicación de lo dispuesto en los preceptos anteriores, relativos al Impuesto sobre Sucesiones y Donaciones y al Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, se tendrán en cuenta las siguientes reglas:

1.ª Se considera vivienda habitual aquella que se ajusta a la definición y a los requisitos establecidos por la normativa del Impuesto sobre la Renta de las Personas Físicas.

2.ª El grado de discapacidad o la incapacidad permanente se acreditará mediante certificación expedida por el órgano competente en la materia.

3.ª Las limitaciones cuantitativas de la base imponible de la renta se referirán a la que conste en la declaración del Impuesto sobre la Renta de las Personas Físicas relativa al último período impositivo cuyo plazo reglamentario de presentación estuviera concluido a la fecha de devengo.

4.ª La referencia al cónyuge o cónyuges, comprende sólo aquellos que no estén separados legalmente o de hecho.

5.ª Se equiparan a los cónyuges las parejas de hecho que, en el momento del devengo del impuesto, estén inscritas en el registro que regule la normativa autonómica sobre parejas de hecho.

6.ª Salvo que demuestren un grado de discapacidad mayor, quienes en el momento de la adquisición tengan reconocido el derecho a percibir una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad, tendrán derecho a la reducción que, según la normativa autonómica, corresponda al tramo inferior establecido para las personas discapacitadas, es decir, cuando el grado de discapacidad fuera igual o superior al 33 % e inferior al 50 %.

7.ª Quienes con anterioridad al momento de la adquisición estuvieran sujetos a curatela representativa declarada judicialmente, de acuerdo con lo dispuesto en el artículo 269 y siguientes del Código Civil, tendrán derecho a la reducción que, según la normativa autonómica, corresponda al tramo superior establecido para las personas discapacitadas, es decir, cuando el grado de discapacidad fuera igual o superior al 65 %.

8.ª El concepto de vivienda protegida será el establecido en la Ley 11/2019, de 11 de abril, de promoción y acceso a la vivienda de Extremadura.

2\. En el supuesto de no cumplirse los requisitos relativos al mantenimiento de la vivienda habitual en los términos regulados en la Ley 35/2006, de 28 de diciembre, del Impuesto sobre la Renta de las Personas Físicas o del inmueble destinado a desarrollar una actividad económica se aplicará lo dispuesto en el artículo 69.2, de esta Ley.

3\. La aplicación de los beneficios fiscales establecidos por la Comunidad Autónoma de Extremadura en el marco de su competencia normativa, relativos a tributos cedidos, queda condicionada a que el abono de las cantidades satisfechas por el negocio jurídico que origine el derecho a su aplicación se realice mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito.

No obstante, las cantidades que en su caso se satisfagan entre particulares en concepto de arras o señal, podrán abonarse en efectivo con el límite de 3.000 euros. El incumplimiento de este límite conlleva la pérdida de los beneficios fiscales.

4\. Mediante Orden de la Consejería competente en materia de Hacienda, se podrá establecer de manera obligatoria para los colaboradores sociales en la gestión tributaria el pago y presentación por medios telemáticos de los modelos propios de los Impuestos sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados y de Sucesiones y Donaciones, en los términos regulados por la Ley 58/2003, de 17 de diciembre, General Tributaria, el Real Decreto 1065/2007, de 27 de julio, por el que se aprueba el Reglamento General de las actuaciones y los procedimientos de gestión e inspección tributaria y legislación concordante en la materia.

Asimismo, será obligatorio para los sujetos pasivos de los documentos negociados por entidades colaboradoras la presentación telemática de las autoliquidaciones correspondientes.

<!-- sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1834-1844 -->

###### Artículo 69. Normas procedimentales relativas a la aplicación de beneficios fiscales en los impuestos cedidos.

1\. Cuando la definitiva efectividad de un beneficio fiscal dependa del cumplimiento por el contribuyente de cualquier requisito en un momento posterior al de devengo del impuesto, la opción por la aplicación de tal beneficio deberá hacerse expresamente en el periodo reglamentario de presentación de la autoliquidación o declaración. La omisión de esa opción solo podrá subsanarse si el documento que la recoge se presenta antes de que finalice el citado periodo.

La falta de la opción se entenderá como una renuncia a la aplicación del beneficio por no cumplir el obligado tributario la totalidad de requisitos establecidos o no asumir los compromisos a su cargo. También se considerará renuncia la no aplicación del beneficio en la autoliquidación cuando se ha solicitado en el documento que la acompaña.

Se podrá gozar de los beneficios fiscales a que se refiere al párrafo primero de este apartado, cuando se soliciten en período de prórroga del plazo de presentación, si aquella se solicitó y fue concedida expresa o tácitamente.

2\. Si tras aplicarse o serle aplicado el correspondiente beneficio fiscal sobreviene el incumplimiento del requisito a que se refiere el apartado anterior, el interesado deberá pagar la parte del impuesto que, en su caso, se hubiera dejado de ingresar y los intereses de demora a los que se refiere el artículo 26.6 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

A estos efectos, por lo que se refiere a los Impuestos sobre Sucesiones y Donaciones y sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, el obligado tributario deberá presentar autoliquidación o declaración, tal y como procedió inicialmente, y ante la misma oficina gestora, dentro del plazo de un mes desde la fecha en que se produzca el incumplimiento.

## Cálculo · ADR 084 §§1 y 3

```catala
# El expediente separa las arras entre particulares del resto de pagos.
# La regularización se presenta en la oficina gestora inicial.
scope ExtremaduraIsdCommonRules:
  definition equivalent_spouse equals
    (spouse or certified_registration or public_partnership_document) and not separated

  label ordinary_payment
  definition payment_valid equals no_payment_required or traceable_payment

  exception ordinary_payment
  definition payment_valid
  under condition private_cash_deposit != $0.00
  consequence equals private_cash_deposit > $0.00 and private_cash_deposit <= $3,000.00

  label immediate
  definition option_valid equals true

  exception immediate
  definition option_valid
  under condition future_requirement
  consequence equals
    explicit_option and applied_in_return and (election_in_ordinary_period or granted_extension)

  definition amendment_deadline equals
    match breach_date with pattern
    -- Absent: Absent
    -- Present content breach: Present content (Date.add_round_down of breach, 1 month)
```
