> Module Lis_instalment_payment
> Using Fiscal_types

# W4-IS-08 — Pagos fraccionados del Modelo 202: modalidad del art. 40.2 y modalidad del art. 40.3

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-08`; artículos: LIS 40). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `3b46fca6ec7d5a9253cd3251b18e76fa8da8b7ebbc3f749d6f86af61c2d88419`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LisInstalmentPaymentObligation:
  # Art. 40.1 y 40.3: obligación de efectuar el pago fraccionado y modalidad aplicable.
  input entity_under_article_29_4_or_5 content boolean
  input net_turnover_previous_twelve_months content money
  input period_instalment_option_exercised content boolean
  output instalment_payment_required content boolean
  output period_instalment_modality_compulsory content boolean
  output period_instalment_modality_applies content boolean

declaration scope LisPriorPeriodInstalmentPayment:
  # Art. 40.2: base de la cuota íntegra del último período con plazo de declaración vencido y
  # porcentaje del 18 por ciento.
  input prior_period_gross_tax content money
  input prior_period_deductions_and_bonuses content money
  input prior_period_withholdings_and_payments_on_account content money
  internal instalment_payment_base content money
  output instalment_payment_amount content money

declaration scope LisPeriodInstalmentPayment:
  # Art. 40.3: cinco séptimos del tipo de gravamen sobre la base imponible del período.
  input partial_period_taxable_base content money
  input applicable_tax_rate content decimal
  input period_bonuses content money
  input withholdings_and_payments_on_account content money
  input prior_instalments_of_the_period content money
  internal instalment_percentage content decimal
  internal gross_instalment_payment content money
  output instalment_payment_amount content money
```

Texto literal del artículo 40 copiado de `sources/lis_27_2014/2026/BOE-A-2014-12328.md`,
BOE-A-2014-12328, commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`, líneas 2208–2236:

```text
###### Artículo 40. El pago fraccionado.

1\. En los primeros 20 días naturales de los meses de abril, octubre y diciembre, los contribuyentes deberán efectuar un pago fraccionado a cuenta de la liquidación correspondiente al período impositivo que esté en curso el día 1 de cada uno de los meses indicados.

No deberán efectuar el referido pago fraccionado ni estarán obligadas a presentar la correspondiente declaración las entidades a las que se refieren los apartados 4 y 5 del artículo 29 de esta Ley.

2\. La base para calcular el pago fraccionado será la cuota íntegra del último período impositivo cuyo plazo de declaración estuviese vencido el primer día de los 20 naturales a que hace referencia el apartado anterior, minorado en las deducciones y bonificaciones que le fueren de aplicación al contribuyente, así como en las retenciones e ingresos a cuenta correspondientes a aquél.

Cuando el último período impositivo concluido sea de duración inferior al año se tomará también en cuenta la parte proporcional de la cuota de períodos impositivos anteriores, hasta completar un período de 12 meses.

La cuantía del pago fraccionado previsto en este apartado será el resultado de aplicar a la base el porcentaje del 18 por ciento.

3\. Los pagos fraccionados también podrán realizarse, a opción del contribuyente, sobre la parte de la base imponible del período de los 3, 9 u 11 primeros meses de cada año natural determinada según las normas previstas en esta Ley.

Los contribuyentes cuyo período impositivo no coincida con el año natural realizarán el pago fraccionado sobre la parte de la base imponible correspondiente a los días transcurridos desde el inicio del período impositivo hasta el día anterior al inicio de cada uno de los períodos de ingreso del pago fraccionado a que se refiere el apartado 1. En estos supuestos, el pago fraccionado será a cuenta de la liquidación correspondiente al período impositivo que esté en curso el día anterior al inicio de cada uno de los citados períodos de pago.

Para que la opción a que se refiere este apartado sea válida y produzca efectos, deberá ser ejercida en la correspondiente declaración censal, durante el mes de febrero del año natural a partir del cual deba surtir efectos, siempre y cuando el período impositivo a que se refiera la citada opción coincida con el año natural. En caso contrario, el ejercicio de la opción deberá realizarse en la correspondiente declaración censal, durante el plazo de 2 meses a contar desde el inicio de dicho período impositivo o dentro del plazo comprendido entre el inicio de dicho período impositivo y la finalización del plazo para efectuar el primer pago fraccionado correspondiente al referido período impositivo cuando este último plazo fuera inferior a 2 meses.

El contribuyente quedará vinculado a esta modalidad del pago fraccionado respecto de los pagos correspondientes al mismo período impositivo y siguientes, en tanto no se renuncie a su aplicación a través de la correspondiente declaración censal que deberá ejercitarse en los mismos plazos establecidos en el párrafo anterior.

No obstante, estarán obligados a aplicar la modalidad a que se refiere este apartado los contribuyentes cuyo importe neto de la cifra de negocios haya superado la cantidad de 6 millones de euros durante los 12 meses anteriores a la fecha en que se inicie el período impositivo al que corresponda el pago fraccionado.

La cuantía del pago fraccionado previsto en este apartado será el resultado de aplicar a la base el porcentaje que resulte de multiplicar por cinco séptimos el tipo de gravamen redondeado por defecto. De la cuota resultante se deducirán las bonificaciones del Capítulo III del presente título, otras bonificaciones que le fueren de aplicación al contribuyente, las retenciones e ingresos a cuenta practicados sobre los ingresos del contribuyente, y los pagos fraccionados efectuados correspondientes al período impositivo.

4\. Los porcentajes previstos en los dos apartados anteriores podrán ser modificados por la Ley de Presupuestos Generales del Estado.

5\. El pago fraccionado tendrá la consideración de deuda tributaria.
```

## Contrato de las entradas

`net_turnover_previous_twelve_months` es el importe neto de la cifra de negocios de los doce
meses anteriores al inicio del período impositivo que contiene el pago en curso, tal como determina
el llamador conforme al art. 101 LIS. `period_instalment_option_exercised` refleja la opción censal
vigente para el período. Las entidades de los apartados 4 y 5 del art. 29 quedan excluidas de la
obligación del art. 40.1 y tampoco aplican la modalidad del apartado 3.

En el art. 40.2, la cuota íntegra recibida corresponde al último período con plazo vencido y sus
deducciones, bonificaciones, retenciones e ingresos a cuenta. Si ese período dura menos de doce
meses, el llamador debe completar la cuota proporcional de períodos anteriores hasta doce meses,
como ordena el segundo párrafo. Este módulo no recibe duración ni historia de períodos y no puede
reconstruir esa proporción.

En el art. 40.3, `applicable_tax_rate` es una fracción entre 0 y 1 procedente del tipo aplicable
del art. 29. `partial_period_taxable_base` es la base imponible acumulada del tramo de 3, 9 u 11
meses (o de los días equivalentes para un período no coincidente con el año natural), ya calculada
por el llamador. Para el régimen ordinario de la clave 17 del modelo 202, el porcentaje
se trunca en puntos porcentuales enteros tras multiplicar el tipo por cinco séptimos
(ADR 011, adenda al §8.1). El producto de la base por ese porcentaje se redondea una sola
vez al céntimo. Después se restan las bonificaciones,
retenciones, ingresos a cuenta y pagos previos recibidos.

No se aplica suelo `$0` a las bases ni al saldo final: el art. 40 no dice que esos importes no
puedan ser negativos. El límite inferior de una cuota deducible no se puede importar desde otros
artículos (ADR 003 §4.1). En particular, el resultado conserva el signo de entradas negativas para
hacer visible al llamador el dato o saldo que debe revisar.

El texto aplicable de la disposición adicional decimocuarta se transcribe a continuación. Sus
entradas para calcular el resultado positivo de pérdidas y ganancias y los ajustes de rentas
exentas o bonificadas no forman parte de la interfaz congelada de W4-IS-08; no se añade una regla
parcial sin esas entradas. El art. 40.4 remite a la Ley de Presupuestos Generales del Estado, que
no forma parte de las fuentes fijadas para este ticket.

```text
###### Disposición adicional decimocuarta. Modificaciones en el régimen legal de los pagos fraccionados.

1\. Los contribuyentes cuyo importe neto de la cifra de negocios en los 12 meses anteriores a la fecha en que se inicie el período impositivo, sea al menos 10 millones de euros, deberán tener en cuenta, en relación con los pagos fraccionados que se realicen en la modalidad prevista en el apartado 3 del artículo 40 de esta Ley, las siguientes especialidades:

a) La cantidad a ingresar no podrá ser inferior, en ningún caso, al 23 por ciento del resultado positivo de la cuenta de pérdidas y ganancias del ejercicio de los 3, 9 u 11 primeros meses de cada año natural o, para contribuyentes cuyo período impositivo no coincida con el año natural, del ejercicio transcurrido desde el inicio del período impositivo hasta el día anterior al inicio de cada período de ingreso del pago fraccionado, determinado de acuerdo con el Código de Comercio y demás normativa contable de desarrollo, minorado exclusivamente en los pagos fraccionados realizados con anterioridad, correspondientes al mismo período impositivo. En el caso de contribuyentes a los que resulte de aplicación el tipo de gravamen previsto en el párrafo primero del apartado 6 del artículo 29 de esta Ley, el porcentaje establecido en este párrafo será del 25 por ciento.

Quedará excluido del resultado positivo referido, el importe del mismo que se corresponda con rentas derivadas de operaciones de quita o espera consecuencia de un acuerdo de acreedores del contribuyente, incluyéndose en dicho resultado aquella parte de su importe que se integre en la base imponible del período impositivo. También quedará excluido, a estos efectos, el importe del resultado positivo consecuencia de operaciones de aumento de capital o fondos propios por compensación de créditos que no se integre en la base imponible por aplicación del apartado 2 del artículo 17 de esta Ley.

En el caso de entidades parcialmente exentas a las que resulte de aplicación el régimen fiscal especial establecido en el Capítulo XIV del Título VII de esta Ley, se tomará como resultado positivo el correspondiente exclusivamente a rentas no exentas. En el caso de entidades a las que resulte de aplicación la bonificación establecida en el artículo 34 de esta Ley, se tomará como resultado positivo el correspondiente exclusivamente a rentas no bonificadas.

En el caso de Empresas Navieras a las que resulte de aplicación la bonificación establecida en el artículo 76, apartados 1 y 2, de la Ley 19/1994, de 6 de julio, de modificación del Régimen Económico y Fiscal de Canarias, se tomará como resultado positivo el correspondiente exclusivamente a rentas no bonificadas.

En el caso de las Empresas Navieras que tributan por el Régimen Especial en función del Tonelaje establecido en el Capítulo XVI de esta Ley, los pagos fraccionados se calcularán sobre el importe de la base imponible obtenida con arreglo a lo establecido en el artículo 114.1 de esta Ley.

Lo dispuesto en esta letra no resultará de aplicación a las entidades a las que se refieren los apartados 3, 4 y 5 del artículo 29 de esta Ley ni a las referidas en la Ley 11/2009, de 26 de octubre, por la que se regulan las Sociedades Anónimas Cotizadas de Inversión en el Mercado Inmobiliario, ni a las entidades de capital-riesgo reguladas en la Ley 22/2014, de 12 de noviembre, por la que se regulan las entidades de capital-riesgo, otras entidades de inversión colectiva de tipo cerrado y las sociedades gestoras de entidades de inversión colectiva de tipo cerrado, y por la que se modifica la Ley 35/2003, de 4 de noviembre, de Instituciones de Inversión Colectiva.

b) El porcentaje a que se refiere el último párrafo del apartado 3 del artículo 40 de esta Ley será el resultado de multiplicar por diecinueve veinteavos el tipo de gravamen redondeado por exceso.

2\. Lo previsto en esta disposición no resultará de aplicación a los pagos fraccionados cuyo plazo de declaración haya comenzado antes de la entrada en vigor del Real Decreto-ley 2/2016, de 30 de septiembre.

La excepción prevista en esta disposición para las entidades de capital-riesgo reguladas en la Ley 22/2014 no resultará de aplicación a los pagos fraccionados cuyo plazo de declaración haya comenzado antes de la entrada en vigor de la Ley 6/2018, de 3 de julio, de Presupuestos Generales del Estado para el año 2018.
```

```catala
scope LisInstalmentPaymentObligation:
  # Art. 40.1: regla de obligación para los contribuyentes, con excepción expresa para entidades
  # de los apartados 4 y 5 del art. 29. La excepción lleva label y exception; no se silencia con
  # una condición negativa en la regla general.
  label article_40_1_payment_requirement
  definition instalment_payment_required equals true

  label article_40_1_exemption_for_article_29_4_or_5_entities
  exception article_40_1_payment_requirement
  definition instalment_payment_required
  under condition entity_under_article_29_4_or_5
  consequence equals false

  # Art. 40.3, penúltimo párrafo: la modalidad es obligatoria solo si la cifra de negocios
  # «haya superado» seis millones; igual a seis millones no supera el umbral.
  label article_40_3_compulsory_modality_over_six_million
  definition period_instalment_modality_compulsory equals
    net_turnover_previous_twelve_months > $6,000,000.00

  label article_40_3_no_compulsory_modality_for_article_29_4_or_5_entities
  exception article_40_3_compulsory_modality_over_six_million
  definition period_instalment_modality_compulsory
  under condition entity_under_article_29_4_or_5
  consequence equals false

  # Art. 40.3: se aplica por obligación legal o por la opción censal vigente; el contribuyente
  # exento del art. 40.1 no queda sujeto a esta modalidad.
  label article_40_3_modality_applies
  definition period_instalment_modality_applies equals
    period_instalment_modality_compulsory or period_instalment_option_exercised

  label article_40_1_no_period_modality_for_article_29_4_or_5_entities
  exception article_40_3_modality_applies
  definition period_instalment_modality_applies
  under condition entity_under_article_29_4_or_5
  consequence equals false

scope LisPriorPeriodInstalmentPayment:
  # Art. 40.2: la base resta de la cuota íntegra las deducciones y bonificaciones aplicables y las
  # retenciones e ingresos a cuenta. Cada término es ya un importe legal en money.
  definition instalment_payment_base equals
    prior_period_gross_tax
      - prior_period_deductions_and_bonuses
      - prior_period_withholdings_and_payments_on_account

  # Art. 40.2: aplicar el 18 por ciento a la base determinada. Se conserva el signo: no hay en el
  # apartado una regla de suelo a cero para esta magnitud.
  definition instalment_payment_amount equals instalment_payment_base * 18%

scope LisPeriodInstalmentPayment:
  # Clave 17. El tipo es una fracción no negativa y `integer of` trunca hacia cero.
  definition instalment_percentage equals
    let percentage_points equals applicable_tax_rate * 100.0 * 5.0 / 7.0 in
    (decimal of (integer of percentage_points)) / 100.0

  definition gross_instalment_payment equals
    $1.00 * (instalment_percentage * (decimal of partial_period_taxable_base))

  # Art. 40.3, último párrafo: deducir las bonificaciones, retenciones e ingresos a cuenta y pagos
  # fraccionados anteriores. Son importes legales y se restan al pago bruto ya redondeado.
  definition instalment_payment_amount equals
    gross_instalment_payment
      - period_bonuses
      - withholdings_and_payments_on_account
      - prior_instalments_of_the_period
```
