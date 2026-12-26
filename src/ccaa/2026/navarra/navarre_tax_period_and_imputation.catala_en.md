> Module Navarre_tax_period_and_imputation
> Using Fiscal_types

# W2-NA-45 — Período impositivo, devengo, período inferior al año e imputación temporal (arts. 76, 77 y 78)

Texto legal literal copiado de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, norma fijada en `sources/MANIFEST.json`.

## `catala-metadata` congelada por el Planner

Huella `8ad7d8a8a1348ce91604e35f332dfed0b67f6a329aee14b6b9fdbd8ee32cd87e`.

```catala-metadata
declaration scope NavarreTaxPeriodAndImputation:
  # Art. 76: el período impositivo es el año natural y el devengo, el 31 de diciembre. El devengo
  # no se recalcula: lo publica `Fiscal_types.TaxPeriod`.
  input tax_year content integer
  # Art. 77.1: período inferior cuando el fallecimiento ocurre en día distinto del 31 de diciembre.
  input death_date content optional of date
  # Art. 77.6: los mínimos familiares del art. 62.9.b) se minoran en proporción a los días del
  # período, y en tributación conjunta se computan en su totalidad.
  input joint_filing content boolean
  input days_in_tax_period content integer
  # Número de días del año natural, 365 o 366, calculado para tax_year.
  input days_in_tax_year content integer
  # Art. 78.4: las operaciones a plazos se imputan proporcionalmente a medida que se hacen
  # exigibles los cobros cuando el período entre la entrega y el último vencimiento supera el año.
  input delivery_date content optional of date
  input last_installment_due_date content optional of date
  input operation_installment_income content money
  input installments_collected_in_period content money
  # Art. 78.2: las ayudas públicas se imputan al período de su cobro, salvo la opción de
  # imputarlas al de la operación que financian.
  input public_aid_amount content money
  input public_aid_imputed_to_operation_period content boolean
  internal prorating_fraction content decimal
  output prorating_share content decimal
  output income_imputed_to_period content money
  output pending_income_to_next_period content money
```

## Texto literal

###### Artículo 76. Período impositivo y devengo del impuesto.

El período impositivo será el año natural y el impuesto se devengará el día 31 de diciembre de cada año, salvo en el supuesto establecido en el artículo siguiente.

###### Artículo 77. Período impositivo inferior al año natural.

1\. El período impositivo será inferior al año natural en caso de fallecimiento del sujeto pasivo en un día distinto del 31 de diciembre.

2\. En el supuesto previsto en el apartado anterior finalizará para el sujeto pasivo, integrante o no de una unidad familiar, el período impositivo, devengándose en consecuencia el impuesto para el citado sujeto pasivo, sin perjuicio de la opción por la tributación conjunta prevista en el artículo 71 de esta Ley Foral.

3\. Todas las rentas pendientes de imputación del sujeto pasivo fallecido deberán integrarse en la base imponible de su último período impositivo.

Los sucesores del causante podrán solicitar el fraccionamiento, sin devengo de intereses de demora, de la parte de la deuda tributaria correspondiente a las rentas a las que se refiere el párrafo anterior, calculada aplicando el tipo previsto en el apartado 2 del artículo 59 a la renta integrada en la base imponible general y el tipo previsto en el artículo 60 a la integrada en la base especial del ahorro. La solicitud se formulará dentro del plazo reglamentario de declaración relativo al período impositivo del fallecimiento y se concederá en función de los períodos impositivos a los que correspondería imputar dichas rentas, en las condiciones que se determinen reglamentariamente.

4\. Los sucesores del causante quedarán obligados a cumplir las obligaciones tributarias pendientes por este impuesto, con exclusión de las sanciones, sin perjuicio de lo que establece la legislación civil para la adquisición de la herencia.

5\. En el caso de tributación conjunta, los herederos y legatarios estarán solidariamente obligados frente a la Hacienda Pública de Navarra con los sujetos pasivos supérstites de la unidad familiar y ocuparán, respecto a éstos, el lugar del causante a efectos del prorrateo regulado en el apartado 5 del artículo 73 de esta Ley Foral.

6\. Las deducciones por mínimos familiares a que se refiere el artículo 62.9.b) que correspondan al sujeto pasivo se minorarán proporcionalmente al número de días del año natural que integren el periodo impositivo, salvo en el caso de tributación conjunta que se computarán en su totalidad.

El importe de las deducciones practicadas conforme a lo establecido en el párrafo anterior minorará, en su caso, la cuantía de las deducciones que para los mismos conceptos tengan derecho a efectuar otros sujetos pasivos.


###### Artículo 78. Imputación temporal de ingresos y gastos.

1\. Por regla general los ingresos y gastos que determinan la base del impuesto se imputarán al período en que se hubiesen devengado los unos y producido los otros, con independencia del momento en que se realicen los correspondientes cobros y pagos.

A estos efectos se entenderá que se han devengado los ingresos en el momento en que sean exigibles por el acreedor y producidos los gastos en el momento en que su importe sea exigible por quien haya de percibirlos.

2\. Los rendimientos de actividades empresariales y profesionales se imputarán conforme a lo dispuesto en la normativa reguladora del Impuesto sobre Sociedades, sin perjuicio de las especialidades que reglamentariamente puedan establecerse.

3\. Los incrementos y disminuciones de patrimonio se imputarán al período impositivo en que tenga lugar la alteración patrimonial.

Los incrementos de patrimonio que deriven de ayudas públicas se imputarán al periodo impositivo en que tenga lugar el cobro.

4\. En el caso de operaciones a plazos o con precio aplazado, las rentas se entenderán obtenidas proporcionalmente a medida que se hagan exigibles los cobros correspondientes, salvo cuando el sujeto pasivo decida imputarlas al periodo impositivo en el que se realizó la operación o en el que tuvo lugar la alteración patrimonial.

Se considerarán operaciones a plazos o con precio aplazado aquellas cuyo precio se perciba, total o parcialmente, mediante pagos sucesivos, siempre que el período transcurrido entre la entrega o la puesta a disposición y el vencimiento del último plazo sea superior al año.

Cuando el pago de una operación a plazos o con precio aplazado se hubiese instrumentado, en todo o en parte, mediante la emisión de efectos cambiarios y éstos fuesen transmitidos en firme antes de su vencimiento, la renta se imputará al período impositivo de su transmisión.

En ningún caso tendrán este tratamiento, para el transmitente, las operaciones derivadas de contratos de rentas vitalicias o temporales. Cuando se transmitan bienes y derechos a cambio de una renta vitalicia o temporal, el incremento o disminución de patrimonio para el rentista se imputará al período impositivo en que se constituya la renta.

5\. Cuando por circunstancias justificadas no imputables al sujeto pasivo los rendimientos del trabajo no pudieran percibirse en los periodos impositivos correspondientes, se imputarán al periodo impositivo en que se efectúe el cobro con aplicación, en su caso, de lo dispuesto en el apartado 2 del artículo 17, salvo que el sujeto pasivo opte por imputarlos a aquellos periodos impositivos, practicándose declaración-liquidación complementaria, sin imposición de sanciones ni recargos ni devengo de intereses de demora.

En el supuesto de que el sujeto pasivo haya de efectuar a su pagador devoluciones de rendimientos del trabajo percibidos en periodos impositivos anteriores, esas devoluciones se imputarán al periodo impositivo en el que se efectúe la devolución, salvo que se opte por imputarlas a aquellos periodos impositivos de los que procedan los rendimientos del trabajo devueltos. En ambos casos, las citadas devoluciones disminuirán los rendimientos del trabajo.

La opción a que se refieren los párrafos anteriores deberá ponerse de manifiesto a la Administración en la declaración correspondiente al ejercicio en que se efectúe el cobro o la devolución.

6\. Las rentas estimadas a que se refiere el artículo 8 de esta Ley Foral se imputarán al período impositivo en que se entiendan producidas.

7\. Las diferencias positivas o negativas que se produzcan en las cuentas representativas de saldos en divisas o en moneda extranjera, como consecuencia de la modificación experimentada en sus cotizaciones, se computarán en el momento del cobro o del pago respectivo.

8\. En el supuesto de que el sujeto pasivo pierda su condición por cambio de residencia, todas las rentas pendientes de imputación deberán integrarse en la base imponible correspondiente al último período impositivo que deba declararse por este impuesto, en las condiciones que se fijen reglamentariamente, practicándose, en su caso, autoliquidación complementaria, sin sanción ni intereses de demora ni recargo alguno.

Cuando el traslado de residencia se produzca a otro Estado miembro de la Unión Europea, el sujeto pasivo podrá optar por imputar las rentas pendientes conforme a lo dispuesto en el párrafo anterior, o por presentar a medida en que se vayan obteniendo cada una de las rentas pendientes de imputación, una autoliquidación complementaria sin sanción, ni intereses de demora ni recargo alguno, correspondiente al último período que deba declararse por este Impuesto. Esta autoliquidación se presentará en el plazo de declaración del período impositivo en el que hubiera correspondido imputar dichas rentas en caso de no haberse producido la pérdida de la condición de sujeto pasivo.

9\. Se imputará como rendimiento del capital mobiliario, a que se refiere el artículo 30.1, de cada periodo impositivo la diferencia entre el valor liquidativo de los activos afectos a la póliza al final y al comienzo del periodo impositivo en los contratos de seguro de vida en que el tomador asuma el riesgo de la inversión.

El importe de las rentas imputadas minorará el rendimiento derivado de la percepción de cantidades de los contratos.

No resultará de aplicación esta regla especial de imputación temporal en aquellos contratos en los que concurra alguna de las siguientes circunstancias:

A. No se otorgue al tomador la facultad de modificar las inversiones afectas a la póliza.

B. Las provisiones matemáticas se encuentren invertidas en:

a) Acciones o participaciones de instituciones de inversión colectiva, predeterminadas en los contratos, siempre que:

a') Se trate de instituciones de inversión colectiva adaptadas a la Ley 35/2003, de 4 de noviembre, de Instituciones de Inversión Colectiva.

b') Se trate de instituciones de inversión colectiva amparadas por la Directiva 2009/65/CE, del Parlamento Europeo y del Consejo de 13 de julio de 2009.

b) Conjuntos de activos reflejados de forma separada en el balance de la entidad aseguradora, siempre que se cumplan los siguientes requisitos:

a') La determinación de los activos integrantes de cada uno de los distintos conjuntos de activos separados deberá corresponder, en todo momento, a la entidad aseguradora, la cual, a estos efectos, gozará de plena libertad para elegir los activos, con sujeción, únicamente, a criterios generales predeterminados relativos al perfil de riesgo del conjunto de activos o a otras circunstancias objetivas.

b') La inversión de las provisiones de cada conjunto de activos deberá efectuarse en activos que cumplan las normas establecidas en el artículo 89 del Real Decreto 1060/2015, de 20 de noviembre, de ordenación, supervisión y solvencia de las entidades aseguradoras y reaseguradoras. En ningún caso podrá tratarse de bienes inmuebles o derechos reales inmobiliarios.

No obstante, se entenderá que cumplen tales requisitos aquellos conjuntos de activos que traten de desarrollar una política de inversión caracterizada por reproducir un determinado índice bursátil o de renta fija representativo de algunos de los mercados secundarios oficiales de valores de la Unión Europea.

c') El tomador únicamente tendrá la facultad de elegir, entre los distintos conjuntos separados de activos, en cuáles debe invertir la entidad aseguradora la provisión matemática del seguro, pero en ningún caso podrá intervenir en la determinación de los activos concretos en los que, dentro de cada conjunto separado, se inviertan tales provisiones.

En estos contratos el tomador o el asegurado podrán elegir, de conformidad con las especificaciones de la póliza, entre las distintas instituciones de inversión colectiva o conjuntos separados de activos, expresamente designados en los contratos, sin que puedan producirse especificaciones singulares para cada tomador o asegurado.

Las condiciones a que se refiere este apartado deberán cumplirse durante toda la vigencia del contrato.

10\. Cuando no se hubiera satisfecho la totalidad o parte de una renta, por encontrarse pendiente de resolución judicial la determinación del derecho a su percepción o su cuantía, los importes no satisfechos se imputarán al período impositivo en que aquélla adquiera firmeza.









```catala
scope NavarreTaxPeriodAndImputation:
  definition prorating_fraction equals
    if joint_filing then 1.0
    else (decimal of days_in_tax_period) /
      (decimal of (Integer.max of days_in_tax_year, 1))
  definition prorating_share equals
    Decimal.max of 0.0, Decimal.min of 1.0, prorating_fraction

  definition income_imputed_to_period equals
    if public_aid_imputed_to_operation_period then
      $1.00 * (decimal of (operation_installment_income + public_aid_amount))
    else if
      match delivery_date with pattern
      -- Absent: false
      -- Present content delivery: match last_installment_due_date with pattern
         -- Absent: false
         -- Present content due: due > (Date.add_round_down of delivery, 1 year)
    then $1.00 * (decimal of installments_collected_in_period)
    else $1.00 * (decimal of (operation_installment_income + public_aid_amount))

  definition pending_income_to_next_period equals
    $1.00 * ((decimal of operation_installment_income)
      - (if public_aid_imputed_to_operation_period
         then decimal of operation_installment_income
         else decimal of (if
           match delivery_date with pattern
           -- Absent: false
           -- Present content delivery: match last_installment_due_date with pattern
              -- Absent: false
              -- Present content due: due > (Date.add_round_down of delivery, 1 year)
           then installments_collected_in_period else operation_installment_income)))
```
