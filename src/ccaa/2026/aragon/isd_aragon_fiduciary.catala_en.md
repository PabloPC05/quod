> Module Isd_aragon_fiduciary

# W8-AR-04 · ISD 2026 · Aragón · Ejecuciones y pagos fiduciarios

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1521-1535`

###### Artículo 133-2. Procedimiento para liquidar las herencias ordenadas mediante fiducia.

1\. El procedimiento establecido en este artículo se aplicará a toda sucesión por causa de muerte ordenada por uno o varios fiduciarios, conforme a lo dispuesto en el Libro Tercero, Título IV, del Código del Derecho Foral de Aragón, texto refundido de las Leyes civiles aragonesas, aprobado por Decreto Legislativo 1/2011, de 22 de marzo, del Gobierno de Aragón.

2\. Cuando en el plazo de presentación de la autoliquidación del Impuesto sobre Sucesiones y Donaciones no se hubiere ejecutado totalmente el encargo fiduciario, deberá presentarse una declaración informativa y copia de la escritura pública a que hace referencia el artículo 450 del Código del Derecho Foral de Aragón por quien tenga la condición de administrador del patrimonio hereditario pendiente de asignación.

La declaración informativa tendrá el contenido que se fije mediante orden del Consejero competente en materia de hacienda y deberá presentarse con periodicidad anual hasta la completa ejecución fiduciaria. Entre otros datos, deberá contener información suficiente sobre los pagos, disposiciones o ejercicio de facultades a que se refieren los artículos 451 a 455 del Código del Derecho Foral de Aragón.

3\. En cada ejecución fiduciaria deberá presentarse la correspondiente autoliquidación en los plazos previstos con carácter general.

4\. En el caso de que existieran varias ejecuciones a favor de una misma persona, se considerarán como una sola transmisión a los efectos de la liquidación del impuesto. Para determinar la cuota tributaria, se aplicará a la base liquidable de la actual adquisición el tipo medio correspondiente a la base liquidable teórica del total de las adquisiciones efectivamente adjudicadas a una misma persona.

A estos efectos, el límite previsto en el artículo 131-5 del presente texto refundido se aplicará sobre el conjunto de las ejecuciones y no individualmente.

5\. No obstante lo dispuesto en los apartados anteriores, el administrador podrá optar por presentar, en el plazo de seis meses desde el fallecimiento del causante, una autoliquidación a cargo de la herencia yacente. Cuando, habiéndose ejecutado totalmente la fiducia, se conozca el destino de los bienes, se girarán liquidaciones complementarias a las iniciales, atribuyendo a cada sujeto pasivo el valor del caudal relicto que realmente se le defirió.

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:2123-2135`

###### Disposición transitoria primera. Deducción en cuota de las cantidades pagadas como liquidación a cuenta en la sucesión ordenada mediante fiducia.

1\. Las cantidades pagadas por el contribuyente conforme a la normativa vigente en el momento del fallecimiento del causante, como liquidación provisional o liquidación a cuenta sobre la herencia fiduciaria no asignada, darán al mismo la opción a practicar una deducción de la cuota del impuesto.

2\. La deducción se practicará en la autoliquidación que proceda por cada ejecución fiduciaria, hasta un importe igual a la cuota tributaria correspondiente a la misma, siempre y en la medida en que aquélla incluya bienes que, directamente o por subrogación, hubieran conformado la base imponible de la liquidación a cuenta.

3\. El importe máximo de deducción por todas las ejecuciones fiduciarias será el efectivamente pagado por la liquidación a cuenta.

4\. No procederá la deducción en los siguientes supuestos:

a) Cuando la normativa vigente en el momento de la ejecución fiduciaria permita minorar la cuota en el importe de los pagos a cuenta realizados.

b) Cuando se hubiera solicitado u obtenido a través de cualquier procedimiento la devolución de lo pagado por las liquidaciones a cuenta.


```catala-metadata
declaration scope AragonIsdFiduciary:
  input deceased_on content date
  input estate_election_date content optional of date
  input unassigned_assets content boolean
  input execution_made content boolean
  input previous_executions content list of money
  input prior_family_relief content money
  input provisional_payment content money
  input already_credited content money
  input eligible_execution_tax content money
  input refund_requested content boolean
  input other_credit_available content boolean
  input execution_complete content boolean
  output annual_information_due content boolean
  output estate_election content boolean
  output supplementary_assessment content boolean
  output prior_fiduciary_base content money
  output family_limit_used content money
  output fiduciary_credit content money
```

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

scope AragonIsdFiduciary:
  definition estate_election equals
    match estate_election_date with pattern
    -- Absent: false
    -- Present content filed:
      filed >= deceased_on and filed <= (Date.add_round_down of deceased_on, 6 month)

  label information
  definition annual_information_due equals unassigned_assets and not execution_complete
  exception information
  definition annual_information_due
  under condition estate_election
  consequence equals false

  definition supplementary_assessment equals estate_election and execution_complete
  # El historial contiene solo las adjudicaciones de este beneficiario.
  definition prior_fiduciary_base equals
    money of (Decimal.sum of (map each amount among previous_executions to positive of amount))
  definition family_limit_used equals money of (positive of prior_family_relief)

  label payment
  definition fiduciary_credit equals
    if execution_made then
      let available equals Decimal.max of 0.0,
        ((positive of provisional_payment) - (positive of already_credited)) in
      money of (Decimal.min of available, (positive of eligible_execution_tax))
    else $0
  exception payment
  definition fiduciary_credit
  under condition refund_requested or other_credit_available
  consequence equals $0
```
