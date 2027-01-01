> Module Iva_prorrata_general
> Using Fiscal_types

# Ley 37/1992 (LIVA) — Artículos 102, 103 y 104. Regla de prorrata: aplicación, clases y prorrata general

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`: `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, líneas 4339 a 4428). El texto concordante del RIVA
(`sources/liva_37_1992/2026/BOE-A-1992-28925.md`, `BOE-A-1992-28925`, commit
`4e90a689cede4a4fd9acced448678cc731698503`, norma `RIVA_1624_1992`) no añade ninguna magnitud al
cálculo de los tres artículos: las reglas de las cesiones de divisas, pagarés y valores del
art. 104.dos son datos del llamador (nota 10).

Los tres artículos son una sola cadena de tres decisiones: si la regla de prorrata procede
(art. 102), qué modalidad se aplica (art. 103) y qué porcentaje y qué importe salen de la
modalidad general (art. 104). Cada `scope` publica la suya y el llamador las encadena.

Decisiones de modelado que la letra de los tres artículos no cierra y que se aplican aquí:

1. **La prorrata procede solo si concurren los dos tipos de operación.** El art. 102.uno la activa
   cuando el sujeto pasivo «efectúe conjuntamente entregas de bienes o prestaciones de servicios
   que originen el derecho a la deducción y otras operaciones de análoga naturaleza que no habiliten
   para el ejercicio del citado derecho». Es una conjunción literal: `and` de las dos entradas, sin
   ninguna condición negativa añadida (AGENTS.md §1.2).
2. **La deducción íntegra del art. 102.dos presupone la regla del apartado uno.** El apartado dos
   empieza «No obstante lo dispuesto en el apartado anterior», de modo que la dispensa desplaza el
   límite que el apartado uno impone; sin prorrata no hay límite que desplazar y la deducción ya es
   íntegra por el régimen general (art. 104.uno solo limita «en los casos de aplicación de la regla
   de prorrata general»). `full_deduction_applies` exige por eso la concurrencia de la regla y el
   destino a los autoconsumos del art. 9.1.º c) —bienes constitutivos de las existencias— y d).
3. **El porcentaje de deducción es un entero redondeado hacia arriba, no una fracción** (ADR 014
   §2). El art. 104.dos manda «multiplicando por 100» la fracción y después «se redondeará en la
   unidad superior»: se redondea el porcentaje, no la fracción, y `decimal` no tiene primitiva de
   techo, así que el techo se compone truncando con `integer of` y sumando uno cuando el porcentaje
   no es exacto. Los dos casos están fijados en los tests: una prorrata del 63,00 por ciento se
   queda en 63 y un 63,0001 por ciento sube a 64.
4. **La fracción del art. 104.dos son cinco agregados ya clasificados por el llamador** (ADR 014
   §6): el numerador suma las operaciones que originan el derecho y su ajuste del art. 104.cuatro;
   el denominador suma además las que no lo originan con su ajuste y resta el agregado del
   art. 104.tres, que «no se computarán en ninguno de los términos de la relación». El agregado no
   computable se resta del denominador y no del numerador: son operaciones que tampoco originan
   derecho. El ajuste del art. 104.cuatro entra separado por término porque el precepto no dice a
   cuál de los dos va el importe sustituido y asignarlo a uno solo desplazaría la fracción.
5. **El umbral del 10 por ciento del art. 103.dos.2.º se compara en `decimal`** (ADR 003 §3.a) para
   no desplazarlo un céntimo, y es inclusivo: «exceda en un 10 por ciento o más» hace que el valor
   exacto del 10 por ciento ya obligue a la prorrata especial. Se exige además que exista exceso
   —la comparación se hace entre los dos montantes— para que un año natural sin cuotas deducibles
   en ninguna de las dos reglas no active la especial por 0 ≥ 0.
6. **Denominador nulo: el porcentaje no está definido.** Con denominador cero la ley no fija ningún
   porcentaje y el *scope* publica `Absent`, no un cero por ciento, que sería una afirmación sobre
   el gravamen (ADR 003 §3.e.4). `deduction_percentage_defined` permite distinguir «sin prorrata»
   de «prorrata del cero por ciento» sin abrir el opcional.
7. **Suelo de `$0` en cada sumando y fracción acotada en `[0, 1]`.** Cada agregado entra acotado en
   `$0` para que un importe fuera de dominio no reste del resto (ADR 003 §4.1), y el cociente se
   acota en `[0, 1]` (ADR 003 §3.e.2) porque un agregado no computable mayor que el término de las
   operaciones que no originan derecho daría una fracción superior a la unidad.
8. **El art. 104.uno aplica el porcentaje entero una sola vez.** El porcentaje se convierte a
   fracción en `[0, 1]` y la cadena se queda en `decimal` hasta la única conversión a `money`
   (AGENTS.md §5.4, ADR 003 §3.c.1 y §3.d). Las cuotas no deducibles por los arts. 95 y 96 se
   restan del impuesto soportado antes del producto, que es lo que manda el párrafo segundo del
   apartado uno.
9. **El art. 104.cinco y el art. 104.seis no se modelan** (ADR 014 §10): el prorrateo por costes de
   las ejecuciones de obra realizadas fuera del territorio depende de la contabilidad analítica del
   sujeto pasivo, y la imputación temporal remite a la Aduana y al documento único administrativo,
   que no están fijados en `sources/`. El importe y la fecha entran del llamador en los agregados.
10. **Las reglas especiales de las cesiones de divisas, pagarés y valores del art. 104.dos son
    datos del llamador.** Los párrafos tercero a quinto fijan un importe distinto para el
    denominador en cada una de esas tres clases de operación (contraprestación de la reventa,
    comisiones, intereses, precio de adquisición, plusvalías); el llamador entrega el importe ya
    calculado en `operations_granting_deduction_amount` o
    `operations_not_granting_deduction_amount`, y el módulo no reclasifica operaciones.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_nucleo.json`, ticket
`W4-IVA-09`, huella `a41beb59bcd52c816c7b7757feb6432f379e08b9f2358b31cebee05ef77b3f69`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope IvaProrrataApplicability:
  # Art. 102.uno y 102.dos: cuándo procede la regla de prorrata.
  input carries_out_operations_granting_deduction content boolean
  input carries_out_operations_not_granting_deduction content boolean
  input operation_is_self_consumption_of_stocks_or_under_article_9_one_d content boolean
  output prorrata_rule_applies content boolean
  # `full_deduction_applies` publica la dispensa del art. 102.dos —que presupone la regla del
  # apartado uno y el destino a los autoconsumos del art. 9.1.º c) y d)—, no la deducción
  # íntegra como resultado: sin prorrata la deducción ya es íntegra por el régimen general
  # (ADR 026 §5.3).
  output full_deduction_applies content boolean

declaration scope IvaProrrataClass:
  # Art. 103.uno y 103.dos: prorrata general o prorrata especial.
  input taxpayer_opts_for_special_prorrata content boolean
  input general_prorrata_deduction_total content money
  input special_prorrata_deduction_total content money
  output special_prorrata_applies content boolean
  output general_exceeds_special_by_ten_percent_or_more content boolean

declaration scope IvaGeneralProrrataPercentage:
  # Art. 104.dos, 104.tres y 104.cuatro: porcentaje de deducción de la prorrata
  # general, redondeado en la unidad superior.
  input operations_granting_deduction_amount content money
  input operations_not_granting_deduction_amount content money
  input consideration_to_taxable_base_adjustment_granting content money
  input consideration_to_taxable_base_adjustment_not_granting content money
  # Art. 104.tres: el agregado de las seis clases que «no se computarán en ninguno de los
  # términos de la relación» —establecimientos permanentes fuera del territorio, cuotas del
  # Impuesto, entregas de bienes de inversión, operaciones inmobiliarias o financieras que no
  # sean actividad habitual «incluidas las que no gocen de exención», operaciones no sujetas
  # del art. 7 y autoconsumos del art. 9.1.º d)—. Se resta de los DOS términos y no solo del
  # denominador (ADR 026 §5.2).
  input operations_not_computable_amount content money
  # Parte de ese mismo agregado que, sin el art. 104.tres, figuraría en el numerador: las
  # operaciones financieras del número 4.º «incluidas las que no gocen de exención», que por
  # el art. 94.uno.1.º a) sí originan el derecho a deducir, y las entregas de bienes de
  # inversión del número 3.º. Es un dato del llamador, comprendido entre $0 y
  # `operations_not_computable_amount`; el resto del agregado es la parte que solo figuraba en
  # el denominador. Sin este reparto el precepto no se puede aplicar, porque el mismo importe
  # excluido cambia la fracción según el término del que sale (ADR 026 §5.2).
  input operations_not_computable_granting_amount content money
  internal numerator_amount content money
  internal denominator_amount content money
  internal prorrata_fraction content decimal
  output deduction_percentage content optional of integer
  output deduction_percentage_defined content boolean

declaration scope IvaProrrataDeductionAmount:
  # Art. 104.uno: cuotas deducibles del periodo con el porcentaje de prorrata.
  input supported_quotas_amount content money
  input non_deductible_quotas_under_articles_95_and_96 content money
  input deduction_percentage content integer
  internal deducible_quotas_amount content money
  internal deduction_share content decimal
  output deductible_amount content money
```

## Artículo 102. Regla de prorrata.

###### Artículo 102. Regla de prorrata.

Uno. La regla de prorrata será de aplicación cuando el sujeto pasivo, en el ejercicio de su actividad empresarial o profesional, efectúe conjuntamente entregas de bienes o prestaciones de servicios que originen el derecho a la deducción y otras operaciones de análoga naturaleza que no habiliten para el ejercicio del citado derecho.

Dos. No obstante lo dispuesto en el apartado anterior, los sujetos pasivos podrán deducir íntegramente las cuotas soportadas en las adquisiciones o importaciones de bienes o en las prestaciones de servicios en la medida en que se destinen a la realización de los autoconsumos a que se refiere el artículo 9, número 1.º, letra c), que tengan por objeto bienes constitutivos de las existencias y de los autoconsumos comprendidos en la letra d) del mismo artículo y número de esta Ley.

- <small>Se modifica el apartado 1 por el art. único.2 de la Ley 3/2006, de 29 de marzo. [Ref. BOE-A-2006-5691](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-5691).</small>

- <small>Se modifica el apartado 1 por el art. 6.15 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

La regla de prorrata y su dispensa, en dos salidas booleanas: la regla procede cuando concurren
las dos clases de operación del apartado uno (nota 1) y la deducción íntegra del apartado dos
alcanza a las cuotas destinadas a los autoconsumos que el apartado dos nombra, dentro de la regla
que el apartado uno activa (nota 2).

```catala
scope IvaProrrataApplicability:
  # Contrato del llamador (art. 102.uno): «efectúe conjuntamente entregas de bienes o
  # prestaciones de servicios que originen el derecho a la deducción».
  # -- carries_out_operations_granting_deduction: hay operaciones que originan el derecho.
  # Contrato del llamador (art. 102.uno): «y otras operaciones de análoga naturaleza que no
  # habiliten para el ejercicio del citado derecho».
  # -- carries_out_operations_not_granting_deduction: hay operaciones que no lo originan.
  # Contrato del llamador (art. 102.dos, con el art. 9.1.º c) y d)): las cuotas soportadas se
  # destinan a los autoconsumos de bienes constitutivos de las existencias o del art. 9.1.º d).
  # -- operation_is_self_consumption_of_stocks_or_under_article_9_one_d: destino del gasto.

  # Art. 102.uno: la prorrata es de aplicación cuando concurren las dos clases de operación
  # (nota 1). El texto no establece prelación ni umbral entre ellas: es una conjunción.
  definition prorrata_rule_applies equals
    carries_out_operations_granting_deduction
      and carries_out_operations_not_granting_deduction

  # Art. 102.dos: «No obstante lo dispuesto en el apartado anterior», las cuotas soportadas
  # destinadas a esos autoconsumos se deducen íntegramente. La dispensa desplaza el límite del
  # apartado uno, así que lo presupone (nota 2).
  definition full_deduction_applies equals
    prorrata_rule_applies
      and operation_is_self_consumption_of_stocks_or_under_article_9_one_d
```

## Artículo 103. Clases de prorrata y criterios de aplicación.

###### Artículo 103. Clases de prorrata y criterios de aplicación.

Uno. La regla de prorrata tendrá dos modalidades de aplicación: general y especial.

La regla de prorrata general se aplicará cuando no se den las circunstancias indicadas en el apartado siguiente.

Dos. La regla de prorrata especial será aplicable en los siguientes supuestos:

1.º Cuando los sujetos pasivos opten por la aplicación de dicha regla en los plazos y forma que se determinen reglamentariamente.

2.º Cuando el montante total de las cuotas deducibles en un año natural por aplicación de la regla de prorrata general exceda en un 10 por ciento o más del que resultaría por aplicación de la regla de prorrata especial.

- <small>Se modifica el apartado 2.2º por el art. 1.26 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

Los dos supuestos del apartado dos desplazan a la prorrata general del apartado uno: la opción del
sujeto pasivo y el exceso del 10 por ciento o más del montante de cuotas deducibles de la general
sobre el de la especial (nota 5).

```catala
scope IvaProrrataClass:
  # Contrato del llamador (art. 103.dos.1.º): «Cuando los sujetos pasivos opten por la
  # aplicación de dicha regla en los plazos y forma que se determinen reglamentariamente».
  # -- taxpayer_opts_for_special_prorrata: la opción se ha ejercitado en plazo y forma.
  # Contrato del llamador (art. 103.dos.2.º): «el montante total de las cuotas deducibles en un
  # año natural por aplicación de la regla de prorrata general».
  # -- general_prorrata_deduction_total: montante de la prorrata general del año natural.
  # Contrato del llamador (art. 103.dos.2.º): «el que resultaría por aplicación de la regla de
  # prorrata especial».
  # -- special_prorrata_deduction_total: montante de la prorrata especial del mismo año.

  # Art. 103.dos.2.º: «exceda en un 10 por ciento o más del que resultaría por aplicación de la
  # regla de prorrata especial». La comparación va en `decimal` (nota 5 y ADR 003 §3.a) y el
  # umbral es inclusivo: el 10 por ciento exacto ya obliga. La segunda condición exige que haya
  # exceso, para que dos montantes nulos no activen la especial.
  definition general_exceeds_special_by_ten_percent_or_more equals
    general_prorrata_deduction_total > special_prorrata_deduction_total
      and (decimal of general_prorrata_deduction_total)
            >= (decimal of special_prorrata_deduction_total) * 110%

  # Art. 103.uno y 103.dos: la especial sustituye a la general en los dos supuestos del
  # apartado dos.
  definition special_prorrata_applies equals
    taxpayer_opts_for_special_prorrata
      or general_exceeds_special_by_ten_percent_or_more
```

## Artículo 104. La prorrata general.

###### Artículo 104. La prorrata general.

Uno. En los casos de aplicación de la regla de prorrata general, sólo será deducible el impuesto soportado en cada período de liquidación en el porcentaje que resulte de lo dispuesto en el apartado dos siguiente.

Para la aplicación de lo dispuesto en el párrafo anterior no se computarán en el impuesto soportado las cuotas que no sean deducibles en virtud de lo dispuesto en los artículos 95 y 96 de esta Ley.

Dos. El porcentaje de deducción a que se refiere el apartado anterior se determinará multiplicando por 100 el resultante de una fracción en la que figuren:

1.º En el numerador, el importe total, determinado para cada año natural, de las entregas de bienes y prestaciones de servicios que originen el derecho a la deducción, realizadas por el sujeto pasivo en el desarrollo de su actividad empresarial o profesional o, en su caso, en el sector diferenciado que corresponda.

2.º En el denominador, el importe total, determinado para el mismo período de tiempo, de las entregas de bienes y prestaciones de servicios realizadas por el sujeto pasivo en el desarrollo de su actividad empresarial o profesional o, en su caso, en el sector diferenciado que corresponda, incluidas aquellas que no originen el derecho a deducir.

En las operaciones de cesión de divisas, billetes de banco y monedas que sean medios legales de pago, exentas del impuesto, el importe a computar en el denominador será el de la contraprestación de la reventa de dichos medios de pago, incrementado, en su caso, en el de las comisiones percibidas y minorado en el precio de adquisición de las mismas o, si éste no pudiera determinarse, en el precio de otras divisas, billetes o monedas de la misma naturaleza adquiridas en igual fecha.

En las operaciones de cesión de pagarés y valores no integrados en la cartera de las entidades financieras, el importe a computar en el denominador será el de la contraprestación de la reventa de dichos efectos incrementado, en su caso, en el de los intereses y comisiones exigibles y minorado en el precio de adquisición de los mismos.

Tratándose de valores integrados en la cartera de las entidades financieras deberán computarse en el denominador de la prorrata los intereses exigibles durante el período de tiempo que corresponda y, en los casos de transmisión de los referidos valores, las plusvalías obtenidas.

La prorrata de deducción resultante de la aplicación de los criterios anteriores se redondeará en la unidad superior.

Tres. Para la determinación del porcentaje de deducción no se computarán en ninguno de los términos de la relación:

1.º Las operaciones realizadas desde establecimientos permanentes situados fuera del territorio de aplicación del Impuesto.

2.º Las cuotas del Impuesto sobre el Valor Añadido que hayan gravado directamente las operaciones a que se refiere el apartado anterior.

3.º El importe de las entregas y exportaciones de los bienes de inversión que el sujeto pasivo haya utilizado en su actividad empresarial o profesional.

4.º El importe de las operaciones inmobiliarias o financieras que no constituyan actividad empresarial o profesional habitual del sujeto pasivo.

En todo caso se reputará actividad empresarial o profesional habitual del sujeto pasivo la de arrendamiento.

Tendrán la consideración de operaciones financieras a estos efectos las descritas en el artículo 20, apartado uno, número 18.º de esta Ley, incluidas las que no gocen de exención.

5.º Las operaciones no sujetas al impuesto según lo dispuesto en el artículo 7 de esta Ley.

6.º Las operaciones a que se refiere el artículo 9, número 1.º, letra d) de esta Ley.

Cuatro. A los efectos del cálculo de la prorrata, se entenderá por importe total de las operaciones la suma de las contraprestaciones correspondientes a las mismas, determinadas según lo establecido en los artículos 78 y 79 de esta Ley, incluso respecto de las operaciones exentas o no sujetas al impuesto.

A efectos de lo dispuesto en el párrafo anterior, en aquellas operaciones en las que la contraprestación fuese inferior a la base imponible del Impuesto sobre el Valor Añadido deberá computarse el importe de esta última en lugar de aquélla.

Tratándose de entregas con destino a otros Estados miembros o de exportaciones definitivas, en defecto de contraprestación se tomará como importe de la operación el valor de mercado en el interior del territorio de aplicación del impuesto de los productos entregados o exportados.

Cinco. En las ejecuciones de obras y prestaciones de servicios realizadas fuera del territorio de aplicación del impuesto se tomará como importe de la operación el resultante de multiplicar la total contraprestación por el coeficiente obtenido de dividir la parte de coste soportada en territorio de aplicación del impuesto por el coste total de la operación.

A efectos de lo dispuesto en el párrafo anterior, no se computarán los gastos de personal dependiente de la empresa.

Seis. Para efectuar la imputación temporal serán de aplicación, respecto de la totalidad de operaciones incluidas en los apartados anteriores, las normas sobre el devengo del impuesto establecidas en el Título IV de esta Ley.

No obstante, las exportaciones exentas del impuesto en virtud de lo establecido en el artículo 21 de esta Ley y las demás exportaciones definitivas de bienes se entenderán realizadas, a estos efectos, en el momento en que sea admitida por la Aduana la correspondiente solicitud de salida.

- <small>Se modifica el apartado 3.1 por el art. 78 de la Ley 22/2013, de 23 de diciembre. [Ref. BOE-A-2013-13616](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-13616).</small>

- <small>Se modifica el apartado 2.2º por el art. único.3 de la Ley 3/2006, de 29 de marzo. [Ref. BOE-A-2006-5691](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-5691).</small>

- <small>Se modifica el apartado 2.2º por el art. 6.1 de la Ley 6/2000, de 13 de diciembre. [Ref. BOE-A-2000-22616](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-22616).</small>

- <small>Se modifica el apartado 2.2º por el art. 6.10 de la Ley 55/1999, de 29 de diciembre. [Ref. BOE-A-1999-24786](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24786).</small>

- <small>Se modifica el tercer párrafo del apartado 2.2º por el art. único.9 de la Ley 9/1998, de 21 de abril. [Ref. BOE-A-1998-9477](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-9477).</small>

- <small>Se modifican los apartados 1 y 2 por el art. 6.16 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

- <small>Redactado conforme a la correción de errores publicada en BOE núm. 157, de 2 de julio de 1998. [Ref. BOE-A-1998-15586](https://www.boe.es/buscar/doc.php?id=BOE-A-1998-15586)</small>

El apartado dos da el porcentaje y el apartado uno lo aplica a las cuotas soportadas. La fracción se
compone de los cinco agregados que el llamador entrega ya clasificados (nota 4), el techo de la
«unidad superior» se aplica al porcentaje entero (nota 3) y el denominador nulo deja el porcentaje
sin definir (nota 6).

```catala
scope IvaGeneralProrrataPercentage:
  # Contrato del llamador (art. 104.dos.1.º): «el importe total, determinado para cada año
  # natural, de las entregas de bienes y prestaciones de servicios que originen el derecho a la
  # deducción». Incluye el importe de las cesiones de divisas, pagarés y valores ya calculado
  # según los párrafos tercero a quinto (nota 10).
  # -- operations_granting_deduction_amount: término del numerador del art. 104.dos.1.º.
  # Contrato del llamador (art. 104.dos.2.º): «el importe total ... incluidas aquellas que no
  # originen el derecho a deducir».
  # -- operations_not_granting_deduction_amount: término de las operaciones sin derecho.
  # Contrato del llamador (art. 104.cuatro, párrafo segundo): «en aquellas operaciones en las que
  # la contraprestación fuese inferior a la base imponible ... deberá computarse el importe de
  # esta última en lugar de aquélla», por término de la fracción.
  # -- consideration_to_taxable_base_adjustment_granting: sustitución sobre las operaciones que
  #    originan el derecho.
  # -- consideration_to_taxable_base_adjustment_not_granting: sustitución sobre las que no.
  # Contrato del llamador (art. 104.tres): agregado de las seis clases de operaciones que «no se
  # computarán en ninguno de los términos de la relación».
  # -- operations_not_computable_amount: agregado no computable del art. 104.tres.
  # Parte del agregado que originalmente figuraba en el numerador.
  # -- operations_not_computable_granting_amount: parte excluida del numerador.

  # Art. 104.dos.1.º, 104.tres y 104.cuatro: el numerador resta la parte del agregado no
  # computable que figuraría en operaciones con derecho. Cada sumando entra acotado en `$0`.
  definition numerator_amount equals
    Money.max of $0,
      ((Money.max of $0, operations_granting_deduction_amount)
        + (Money.max of $0, consideration_to_taxable_base_adjustment_granting)
        - (Money.max of $0, operations_not_computable_granting_amount))

  # Art. 104.dos.2.º con los apartados tres y cuatro: el denominador suma los cuatro agregados
  # originales y resta una sola vez el total no computable, excluido de ambos términos. El suelo
  # de `$0` evita un denominador negativo (ADR 026 §5.1).
  definition denominator_amount equals
    Money.max of $0,
      ((Money.max of $0, operations_granting_deduction_amount)
        + (Money.max of $0, operations_not_granting_deduction_amount)
        + (Money.max of $0, consideration_to_taxable_base_adjustment_granting)
        + (Money.max of $0, consideration_to_taxable_base_adjustment_not_granting)
        - (Money.max of $0, operations_not_computable_amount))

  # Art. 104.dos: la fracción, acotada en `[0, 1]` (nota 7 y ADR 003 §3.e.2). Sin denominador no
  # hay fracción y el `if` deja el cociente fuera de la evaluación de la división (nota 6).
  definition prorrata_fraction equals
    if denominator_amount <= $0 then 0.0
    else
      Decimal.max of
        (0.0, Decimal.min of
                (1.0, (decimal of numerator_amount) / (decimal of denominator_amount)))

  # Art. 104.dos, párrafo final, y nota 6: el porcentaje solo existe si hay denominador.
  definition deduction_percentage_defined equals denominator_amount > $0

  # Art. 104.dos: «multiplicando por 100» la fracción y «se redondeará en la unidad superior»
  # (nota 3 y ADR 014 §2). `integer of` trunca hacia cero sobre un `decimal`
  # (`src/core/fiscal_types.catala_en.md` §4.5), así que el techo es el truncamiento más uno
  # cuando el porcentaje no es exacto: un 63,00 por ciento se queda en 63 y un 63,0001 por ciento
  # pasa a 64.
  definition deduction_percentage equals
    if deduction_percentage_defined then
      Present content
        (if (prorrata_fraction * 100.0)
              = (decimal of (integer of (prorrata_fraction * 100.0)))
         then (integer of (prorrata_fraction * 100.0))
         else ((integer of (prorrata_fraction * 100.0)) + 1))
    else Absent
```

```catala
scope IvaProrrataDeductionAmount:
  # Contrato del llamador (art. 104.uno): «el impuesto soportado en cada período de liquidación».
  # -- supported_quotas_amount: cuotas soportadas del período.
  # Contrato del llamador (art. 104.uno, párrafo segundo): «las cuotas que no sean deducibles en
  # virtud de lo dispuesto en los artículos 95 y 96 de esta Ley».
  # -- non_deductible_quotas_under_articles_95_and_96: cuotas no deducibles del período.
  # Contrato del llamador (art. 104.dos): el porcentaje entero que publica
  # `Iva_prorrata_general.IvaGeneralProrrataPercentage.deduction_percentage`.
  # -- deduction_percentage: porcentaje de deducción de la prorrata general.

  # Art. 104.uno, párrafo segundo: las cuotas no deducibles por los arts. 95 y 96 no se computan
  # en el impuesto soportado (nota 8). El suelo de `$0` va en el sustraendo y en el resultado
  # (ADR 003 §4.1).
  definition deducible_quotas_amount equals
    Money.max of $0,
      (supported_quotas_amount
        - Money.max of $0, (non_deductible_quotas_under_articles_95_and_96))

  # Art. 104.uno, párrafo primero, con el art. 104.dos: el porcentaje entero se convierte a
  # fracción en `[0, 1]` (ADR 003 §3.e.2).
  definition deduction_share equals
    Decimal.max of
      (0.0, Decimal.min of (1.0, (decimal of deduction_percentage) / 100.0))

  # Art. 104.uno: «sólo será deducible el impuesto soportado ... en el porcentaje que resulte de
  # lo dispuesto en el apartado dos siguiente». La cadena se queda en `decimal` y se convierte a
  # `money` una sola vez, con el suelo de `$0` del resultado (nota 8 y ADR 003 §3.c.1, §3.d y
  # §4.1).
  definition deductible_amount equals
    Money.max of $0, ($1.00 * ((decimal of deducible_quotas_amount) * deduction_share))
```
