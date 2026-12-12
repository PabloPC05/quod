> Module Bizkaia_business_investment_deductions
> Using Fiscal_types

# W2-BI-24 — Participación de los trabajadores, inversión en pymes y Fondos Europeos (arts. 89, 90 y 90 bis)

Tres deducciones de la cuota íntegra del IRPF de Bizkaia que comparten estructura —un porcentaje
sobre las cantidades satisfechas en el período, acotado por un límite anual en euros— y que la
Norma Foral 13/2013 regula en tres preceptos seguidos: el art. 89 bonifica la participación de las
personas trabajadoras en la empresa en que prestan servicios, el art. 90 la inversión en
microempresas, pequeñas y medianas empresas de nueva o reciente creación, innovadoras o vinculadas
con la economía plateada, y el art. 90 bis la inversión en Fondos Europeos para el impulso de la
innovación. Cada uno de los tres *scopes* devuelve el importe de su deducción, ya acotado en su
límite anual y en `$0`; la aplicación a la cuota, el orden con las demás deducciones y el tope
conjunto del 20 por 100 de la base liquidable del art. 90.7 son de los tickets de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/bizkaia/NF-13-2013.md` (norma
`CCAA_BIZKAIA` del `sources/MANIFEST.json`, texto derivado del PDF oficial consolidado a 2026-01-01,
SHA-256 `2b7cc6bf5473…`, ADR 008), líneas 2554 a 2650: los artículos 89, 90 y 90 bis de la Norma
Foral 13/2013, de 5 de diciembre, del Impuesto sobre la Renta de las Personas Físicas.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los dos apartados del art. 89 comparten tipo y no comparten límite.** El apartado 1 da «una
   deducción del 10 por 100, con un límite anual máximo de 1.200 euros y del 15 por 100, con el
   límite de 1.800 euros si son mujeres»; el apartado 3 repite los mismos dos tipos —«del 10 por
   100 […] y del 15 por 100 […] si son mujeres»— y solo eleva los límites, a 6.000 y 9.000 euros,
   para «las cantidades satisfechas en metálico en el período impositivo, provenientes de préstamos
   de Fondos constituidos por las Administraciones Públicas vascas». El contrato congelado trae una
   sola base y un booleano `financed_by_basque_public_funds`, de modo que el booleano selecciona el
   régimen de límites y el llamador entrega en `cash_paid_for_shares` las cantidades del supuesto
   que corresponda (duda abierta 1).
2. **Los tipos entran como porcentaje literal y se arrastran en `decimal`.** El 10 y el 15 por 100
   son los mismos en los dos apartados del art. 89, y el art. 90 usa cuatro —25, 30, 35 y 40 por
   100—, el art. 90 bis uno: 15. En todos los casos el porcentaje multiplica a una base en `money`
   y el producto se queda en `decimal` hasta la conversión final (ADR 003 §3.d.1).
3. **Un solo redondeo por resultado legal (ADR 003 §3.d.1 y AGENTS.md §5.4).** La cadena
   tipo × base, acotada por `Decimal.min` en el límite anual, se compone entera en `decimal` y se
   convierte a `money` una única vez con `$1.00 * (…)`; convertir el producto a `money` antes de
   compararlo con el tope redondearía dos veces y decidiría el céntimo en el sitio equivocado.
4. **Los límites son importes legales enteros.** 1.200, 1.800, 6.000, 9.000 y 750 euros no tienen
   fracción de céntimo, así que entran como `1200.0`, `1800.0`, `6000.0`, `9000.0` y `750.0` con
   `Decimal.min` sobre la misma cadena exacta y no hace falta redondear el producto antes de
   acotarlo (ADR 003 §3.b y §3.c.3).
5. **La base del art. 90 excluye la participación que supere el 25 por 100 del capital.** El
   apartado 3 manda que no formen parte de la base «las acciones o participaciones que impliquen
   una participación en el capital de la entidad superior al 25 por 100», computando la totalidad de
   las que posea la persona contribuyente «y las personas o entidades vinculadas con el mismo» y
   también las del cónyuge o pareja de hecho y los parientes hasta el segundo grado. El porcentaje
   se computa sobre el capital de la entidad, que el contrato congelado no recibe, así que el
   llamador entrega en `shares_over_25_percent_of_capital` el valor de adquisición de las
   participaciones que quedan fuera de la base y el *scope* las resta (duda abierta 2).
6. **Suelo `$0` en toda deducción y en cada base (ADR 003 §4.1).** Una deducción en cuota es una
   minoración y su importe nunca es negativo: la cadena se acota en `$0` después de componerse, con
   `Money.max of $0, (…)`. La base del art. 90 se acota también en `$0` en cuanto a la resta del
   apartado 3, para que un importe de participaciones excluidas superior al de la inversión deje la
   base en cero en lugar de generar una deducción negativa. Una cantidad satisfecha negativa, que es
   un dato fuera de dominio del llamador (ADR 003 §4.4), se ve acotada en `$0` y no en la salida.
7. **Las cantidades depositadas del art. 90 bis, párrafo segundo, llegan por el mismo campo.** El
   precepto da «idéntica deducción por las cantidades que se depositen en entidades de crédito, en
   cuentas destinadas a la adquisición de participaciones en dichos fondos»; las dos vías son
   alternativas y comparten el 15 por 100 y el límite de 750 euros del apartado 2, así que el
   llamador suma en `amounts_paid_for_fund_units` las cantidades de la vía que haya utilizado.
8. **El tope del 20 por 100 de la base liquidable del art. 90.7 no vive aquí.** El apartado 7 limita
   «la cantidad máxima deducible en el período impositivo» al 20 por 100 «de la base liquidable
   correspondiente al o a la contribuyente»: es un tope conjunto sobre la cuota, no un límite de esta
   deducción, y el contrato congelado no recibe la base liquidable. Lo aplica el ticket de cierre que
   agregue las deducciones (nota 2 del backlog, `global_caps`).
9. **Los requisitos, plazos y certificaciones son hechos acreditados del llamador (ADR 003 §4.2 y
   §4.4).** El art. 89.2 —valores no admitidos a negociación, consideración de micro, pequeña o
   mediana empresa, oferta a toda la plantilla en igualdad de condiciones, participación no superior
   al 5 por 100 y mantenimiento durante cinco años— y los arts. 90.1, 90.4, 90.5 y 90.6 —medios
   personales y materiales, formas sociales admitidas, no admisión a negociación, plazo de
   adquisición y de permanencia, empresas en crisis y certificación de la entidad— no se reconstruyen
   en el módulo: el llamador solo entrega cantidades que ya los cumplen. Los plazos de mantenimiento
   y el ingreso de lo indebido con intereses de demora (art. 89.2.f, art. 90.8 y art. 90 bis.3) son
   obligaciones de reintegro, no magnitudes de la deducción.
10. **Las tres deducciones son opciones que se ejercitan con la declaración.** El art. 89.4, el art.
    90.9 y el art. 90 bis.5 remiten a la opción expresa al presentar la declaración (art. 105); el
    llamador entrega `$0` en las que no se ejerciten, y el módulo no modela la opción ni el plazo
    para modificarla.
11. **Sin `label` ni `exception`.** Los tres *scopes* tienen una sola regla de cálculo y ninguna
    hipótesis alternativa que pueda concurrir sobre la misma salida: los supuestos de cada artículo
    se resuelven con el booleano de la interfaz (mujer, financiación con Fondos públicos, empresa
    innovadora o de economía plateada), no con excepciones que encadenar, así que no hay condición
    negativa que silencie un `Conflict` (AGENTS.md §1.2).
12. **Ningún apartado de los ADR menciona los artículos 89, 90 y 90 bis.** Las convenciones
    aplicadas son las transversales del ADR 003 (§3.d para el redondeo, §4.1 para el suelo y §4.2 y
    §4.4 para los datos del llamador) y la fuente foral del ADR 008.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-24`,
huella `9e363cfe5223d26f3d8e46cabbfc2fbef4aa29207c1c66fad40e082e48753dfd`), sin sub-scopes y sin
cambios.

```catala-metadata
declaration scope BizkaiaWorkerParticipationDeduction:
  # Art. 89.1: 10 % con 1.200 euros y 15 % con 1.800 para mujeres. Art. 89.3: 10 % con 6.000 y
  # 15 % con 9.000 cuando procede de préstamos de Fondos de las Administraciones Públicas vascas.
  input cash_paid_for_shares content money
  input taxpayer_is_woman content boolean
  input financed_by_basque_public_funds content boolean
  output worker_participation_deduction content money

declaration scope BizkaiaNewCompanyInvestmentDeduction:
  # Art. 90.1 y 90.2: 25 % (30 % si mujer) y 35 % (40 % si mujer) para innovadoras o economía
  # plateada; art. 90.3: la base excluye la participación superior al 25 % del capital.
  input acquisition_value_of_shares content money
  input shares_over_25_percent_of_capital content money
  input taxpayer_is_woman content boolean
  input innovative_or_silver_economy_company content boolean
  output new_company_investment_deduction content money

declaration scope BizkaiaEuropeanFundsDeduction:
  # Art. 90 bis: 15 % de las cantidades satisfechas, con el límite de 750 euros anuales.
  input amounts_paid_for_fund_units content money
  output european_funds_deduction content money
```

## Artículo 89. Deducción por participación de los trabajadores en la empresa.

Artículo 89. Deducción por participación de los trabajadores en la empresa.

1. Las personas contribuyentes podrán aplicar una deducción del 10 por 100, con un límite anual máximo de 1.200 euros y del 15 por 100, con el límite de 1.800 euros si son mujeres, de las cantidades satisfechas en metálico en el período impositivo destinadas a la adquisición o suscripción de acciones o participaciones en la entidad o en cualquiera del grupo de sociedades, en la que prestan sus servicios como personas trabajadoras.

2. Además de lo anterior, deben reunirse los siguientes requisitos:

a) Los valores no deben estar admitidos a negociación en alguno de los mercados regulados.

b) Las entidades deben tener la consideración de micro, pequeña o mediana empresa, según lo previsto en la Norma Foral del Impuesto sobre Sociedades.

c) En el caso de grupo de sociedades previsto en el artículo 42 del Código de Comercio, también será de aplicación esta deducción respecto de las acciones o participaciones de cualquier sociedad que forme parte del grupo y que cumpla los requisitos establecidos en las dos letras anteriores.

d) La adquisición o suscripción debe derivarse de una oferta realizada a todos los trabajadores de las entidades, en igualdad de condiciones para todos ellos, sin que suponga discriminación para alguno o algunos de ellos.

e) Cada trabajador, conjuntamente con su cónyuge o pareja de hecho, y familiares hasta el cuarto grado inclusive, no deben tener una participación directa o indirecta en la entidad o en cualquier otra del grupo, superior al 5 por 100.

f) Las acciones o participaciones que dan derecho a esta deducción deben mantenerse durante al menos cinco años. El incumplimiento de este plazo motivará la obligación de ingresar las cantidades deducidas de forma indebida, con los correspondientes intereses de demora. Este ingreso se realizará sumando la cantidad indebidamente deducida a la cuota diferencial correspondiente al período impositivo en que se produzca el incumplimiento. No obstante, el contribuyente podrá optar por realizar el ingreso de las cantidades indebidamente deducidas, con los correspondientes intereses de demora, en un momento anterior.

g) En el caso de aportaciones al capital social de cooperativas, las aportaciones deberán tener el carácter de obligatorias de acuerdo con lo dispuesto en la Ley 11/2019, de 20 de diciembre, de Cooperativas de Euskadi.

3. Asimismo, las personas contribuyentes podrán aplicar una deducción del 10 por 100, con un límite anual máximo de 6.000 euros y del 15 por 100, con un límite de 9.000 euros si son mujeres, de las cantidades satisfechas en metálico en el período impositivo, provenientes de préstamos de Fondos constituidos por las Administraciones Públicas vascas, que se destinen a la adquisición o suscripción de acciones o participaciones en la entidad o en cualquiera del grupo de sociedades, en la que prestan sus servicios como personas trabajadoras.

Los valores objeto de adquisición o suscripción no deben estar admitidos a negociación en ninguno de los mercados regulados y las entidades a las que pertenezcan deben tener la consideración de micro, pequeña o mediana empresa, según lo previsto en la Norma Foral del Impuesto sobre Sociedades.

Reglamentariamente se podrán establecer requisitos adicionales para la aplicación de la deducción contemplada en este apartado.

4. A efectos de lo previsto en el apartado 3 del artículo 117 de la Norma Foral General Tributaria del Territorio Histórico de Bizkaia, para poder practicar las deducciones contempladas en este artículo se precisará que el o la contribuyente opte expresamente por su aplicación al presentar la declaración del ejercicio al que correspondan. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de declaración del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

## Artículo 90. Deducción por inversión en microempresas, pequeñas o medianas empresas de nueva o reciente creación, innovadoras o vinculadas con la economía plateada.

Artículo 90. Deducción por inversión en microempresas, pequeñas o medianas empresas de nueva o reciente creación, innovadoras o vinculadas con la economía plateada.

1. Las personas contribuyentes podrán aplicar una deducción del 25 por 100 y del 30 por 100 si son mujeres, de las cantidades satisfechas por la suscripción o adquisición de acciones o participaciones en empresas que tengan la consideración de microempresa, pequeña o mediana empresa conforme a lo dispuesto en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades, pudiendo, además de la aportación temporal al capital, aportar sus conocimientos empresariales o profesionales adecuados para el desarrollo de la entidad en la que invierten, en los términos que establezca el acuerdo de inversión entre el o la contribuyente y la entidad.

Para la aplicación de esta deducción es necesario que la empresa cuente con los medios personales y materiales para el ejercicio de la nueva actividad económica. No se considerará cumplido este requisito respecto de las sociedades creadas como consecuencia de una operación de fusión, escisión, aportación de activos, cesión global del activo y pasivo, aportaciones de ramas de actividad, agrupaciones de interés económico, uniones temporales de empresas y cualquier otra forma u operación que no implique de forma real y efectiva la aparición de una nueva actividad económica.

No darán derecho a la aplicación de la presente deducción la suscripción o adquisición de acciones o participaciones en una entidad a través de la cual se ejerza la misma actividad que se venía ejerciendo anteriormente mediante otra titularidad.

2. La deducción establecida en el apartado anterior será del 35 por 100 y del 40 por 100 para las mujeres, de las cantidades satisfechas, cuando se trate de la suscripción o adquisición de acciones o participaciones de empresas innovadoras o de aquellas cuyo objeto social se encuentre directamente vinculado con la economía plateada, que tengan la consideración de microempresa, pequeña o mediana empresa conforme a lo dispuesto en el artículo 13 de la Norma Foral del Impuesto sobre Sociedades.

A los efectos de lo dispuesto en este apartado:

a) Se considerarán empresas innovadoras las que cumplan, en el ejercicio de toma de la participación, lo dispuesto en el apartado 80 del artículo 2 del Reglamento (UE) número 651/2014, de la Comisión, de 17 de junio de 2014, por el que se declaran determinadas categorías de ayudas compatibles con el mercado interior en aplicación de los artículos 107 y 108 del Tratado.

b) Se entenderá por economía plateada el conjunto de las oportunidades derivadas del impacto económico y social de las actividades realizadas y demandadas por el sector de las personas mayores. Los requisitos y condiciones para considerar que el objeto social de una entidad se encuentra directamente vinculado con este sector se determinarán de forma reglamentaria.

3. La base de la deducción a que se refieren los apartados anteriores de este artículo estará formada por el valor de adquisición de las acciones o participaciones adquiridas o suscritas dentro del período impositivo, sin que puedan formar parte de la misma el valor de adquisición de las acciones o participaciones que impliquen una participación en el capital de la entidad superior al 25 por 100, tomando en consideración la totalidad de las acciones o participaciones poseídas por el o la contribuyente y las personas o entidades vinculadas con el mismo en los términos previstos en el artículo 42.3 de la Norma Foral del Impuesto sobre Sociedades.

A efectos del cálculo del porcentaje al que se refiere el párrafo anterior, se tendrá en cuenta la participación directa o indirecta del o de la contribuyente, junto con la que posean en la misma entidad su cónyuge o pareja de hecho o cualquier persona unida al o a la contribuyente por vínculo de parentesco, en línea recta o colateral, por consanguinidad o afinidad, hasta el segundo grado incluido.

4. Para aplicar las deducciones establecidas en los apartados anteriores:

a) La entidad cuyas acciones o participaciones se adquieran o suscriban, respecto de las que se vaya a aplicar, deberá revestir la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada, Cooperativa, Sociedad Anónima Laboral o Sociedad de Responsabilidad Limitada Laboral, en los términos previstos en el texto refundido de la Ley de Sociedades de Capital, aprobado por el Real Decreto Legislativo 1/2010, de 2 de julio, y en la Ley 44/2015, de 14 de octubre, de Sociedades Laborales y Participadas, y no estar admitida a negociación en ningún mercado organizado.

Este requisito deberá cumplirse durante todos los años de tenencia de la acción o participación y se entenderá, asimismo, cumplido cuando se adquieran o suscriban acciones o participaciones de entidades residentes en el extranjero que tengan una forma jurídica de naturaleza análoga a la de alguna de las previstas en esta letra a).

b) Las acciones o participaciones en la entidad deberán adquirirse por el o la contribuyente, bien en el momento de la constitución de aquélla, bien mediante ampliación de capital o adquirirse en el mercado secundario en los cinco años siguientes a dicha constitución, y permanecer en su patrimonio por un plazo superior a cinco años.

En el supuesto a que se refiere la letra a) del apartado 2 de este artículo, las acciones o participaciones deberán suscribirse o adquirirse en el plazo de los siete años siguientes a dicha constitución, aunque este plazo no será exigible en el supuesto de entidades que necesiten una inversión inicial de financiación de riesgo que, sobre la base de un plan de negocio elaborado con vistas a introducirse en un nuevo mercado geográfico o de productos, sea superior al 50 por 100 de la media de su volumen de operaciones anual en los cinco años anteriores.

5. La presente deducción no resultará de aplicación a las inversiones realizadas en las entidades que se encuentren en alguno de los siguientes supuestos:

a) Empresas que estén sujetas a una orden de recuperación pendiente tras una decisión previa de la Comisión Europea que haya declarado una ayuda ilegal e incompatible con el mercado interior.

b) Empresas en crisis de conformidad con lo dispuesto en el apartado 18 del artículo 2 del Reglamento (UE) número 651/2014, de la Comisión, de 17 de junio de 2014, por el que se declaran determinadas categorías de ayudas compatibles con el mercado interior en aplicación de los artículos 107 y 108 del Tratado.

c) Empresas que hubieran superado o que superaran con ocasión de la emisión de las acciones o participaciones a que hacen referencia los apartados 1 y 2 de este artículo el importe total de financiación de riesgo a que se refiere el apartado 9 del artículo 21 del Reglamento mencionado en la letra anterior.

6. Para la práctica de la presente deducción será necesario obtener una certificación expedida por la entidad cuyas acciones o participaciones se hayan suscrito o adquirido, indicando el cumplimiento de los requisitos exigidos a dicha entidad para tener derecho a la correspondiente deducción en el período impositivo en el que se produjo la adquisición de las mismas.

Adicionalmente, en el supuesto regulado en la letra a) del apartado 2, la entidad deberá aportar justificación documental del cumplimiento de los requisitos establecidos en el apartado 80 del artículo 2 del Reglamento a que se refieren las letras b) y c) del apartado anterior.

7. La cantidad máxima deducible en el período impositivo no podrá superar el 20 por 100 de la base liquidable correspondiente al o a la contribuyente, sin que los mismos fondos puedan dar derecho a deducción en más de una persona o entidad.

Las cantidades no deducidas por superarse los límites establecidos podrán aplicarse, respetando los mismos, en las declaraciones de los periodos impositivos que concluyan en los cinco años inmediatos y sucesivos.

8. En el caso de incumplimiento de los requisitos a los que se refieren los apartados 1 a 7 anteriores, la o el contribuyente deberá incluir, en la declaración correspondiente al período impositivo en que se hubiera producido dicho incumplimiento, la cuota derivada de la deducción junto con los intereses de demora correspondientes.

9. La práctica de la deducción regulada en este artículo constituye una opción que debe ser ejercitada con la presentación de la declaración, en el sentido de lo dispuesto en el artículo 105 de esta Norma Foral. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de declaración del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

## Artículo 90 bis. Deducción por inversión en Fondos Europeos para el impulso de la innovación.

Artículo 90 bis. Deducción por inversión en Fondos Europeos para el impulso de la innovación.

1. Los y las contribuyentes podrán aplicar una deducción del 15 por ciento de las cantidades satisfechas en el período impositivo, destinadas a la adquisición de participaciones de Fondos europeos para el impulso a la innovación que cumplan los requisitos previstos en el artículo 4 de la Norma Foral 02/2018, de 21 de marzo.

Asimismo los y las contribuyentes podrán aplicar idéntica deducción por las cantidades que se depositen en entidades de crédito, en cuentas destinadas a la adquisición de participaciones en dichos fondos.

2. La deducción a que se refiere el apartado anterior no podrá superar la cantidad de 750 euros anuales.

3. Las participaciones o las cantidades depositadas deberán mantenerse durante un plazo de cinco años a contar desde la fecha de la adquisición o desde la apertura del depósito.

No se entenderá incumplido el requisito de mantenimiento en el supuesto de fallecimiento del o de la contribuyente titular de las participaciones o del depósito antes de la finalización del plazo a que se refiere el párrafo anterior.

El incumplimiento por el o por la contribuyente del plazo de mantenimiento señalado, de la entidad financiera de destinar los importes depositados a la adquisición de participaciones en Fondos europeos para el impulso a la innovación o el incumplimiento por parte de estos de los requisitos previstos en el artículo 4 de la Norma Foral 02/2018, de 21 de marzo, motivará la obligación de ingresar las cantidades deducidas de forma indebida, con los correspondientes intereses de demora. Este ingreso se realizará sumando la cantidad indebidamente deducida a la cuota diferencial correspondiente al período impositivo en que se produzca cualquiera de dichos incumplimientos. No obstante, el o la contribuyente podrá optar por realizar el ingreso de las cantidades indebidamente deducidas, junto con los correspondientes intereses de demora, en un momento anterior.

4. Lo dispuesto en el presente artículo no será de aplicación respecto a las participaciones adquiridas en relación con las que el o la contribuyente haya aplicado lo dispuesto en el apartado 4 del artículo 48 de esta Norma Foral.

5. La práctica de la deducción regulada en este artículo constituye una opción que debe ser ejercitada con la presentación de la declaración, en el sentido de lo dispuesto en el artículo 105 de esta Norma Foral. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de declaración del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

CAPÍTULO VI DEDUCCIONES POR DONATIVOS

## Implementación

Los tres *scopes* componen su cadena en `decimal` —tipo porcentual por base, acotada en el límite
anual con `Decimal.min`— y la convierten a `money` una sola vez con `$1.00 * (…)`, acotando el
resultado en `$0` (notas 2, 3, 4 y 6).

```catala
scope BizkaiaWorkerParticipationDeduction:
  # Art. 89.1: «una deducción del 10 por 100, con un límite anual máximo de 1.200 euros y del 15
  # por 100, con el límite de 1.800 euros si son mujeres». Art. 89.3: los mismos dos tipos, con un
  # límite anual máximo de 6.000 euros y de 9.000 si son mujeres, para las cantidades que provienen
  # de préstamos de Fondos constituidos por las Administraciones Públicas vascas. El booleano de la
  # interfaz elige el régimen de límites y el llamador entrega las cantidades del supuesto que
  # aplica (nota 1, duda abierta 1). El tipo se arrastra en `decimal`, el tope entra con
  # `Decimal.min` sobre esa misma cadena y la conversión a `money` es única (notas 2, 3 y 4,
  # ADR 003 §3.d.1); el importe se acota en `$0` porque una deducción en cuota no puede ser negativa
  # (nota 6, ADR 003 §4.1).
  definition worker_participation_deduction equals
    let applicable_rate equals
      (if taxpayer_is_woman then 15% else 10%)
    in
    let annual_limit equals
      (if financed_by_basque_public_funds
       then (if taxpayer_is_woman then 9000.0 else 6000.0)
       else (if taxpayer_is_woman then 1800.0 else 1200.0))
    in
    Money.max of $0,
      ($1.00
       * (Decimal.min of ((decimal of cash_paid_for_shares) * applicable_rate, annual_limit)))

scope BizkaiaNewCompanyInvestmentDeduction:
  # Art. 90.3: la base es «el valor de adquisición de las acciones o participaciones adquiridas o
  # suscritas dentro del período impositivo», sin que formen parte de ella las que «impliquen una
  # participación en el capital de la entidad superior al 25 por 100», que el llamador cuantifica en
  # `shares_over_25_percent_of_capital` (nota 5, duda abierta 2). La resta es exacta en `money` y se
  # acota en `$0` (nota 6, ADR 003 §4.1).
  # Art. 90.1: «una deducción del 25 por 100 y del 30 por 100 si son mujeres». Art. 90.2: «será del
  # 35 por 100 y del 40 por 100 para las mujeres» en las empresas innovadoras o cuyo objeto social
  # esté vinculado con la economía plateada. El tipo se arrastra en `decimal` y la conversión a
  # `money` es única, sin límite anual propio en el precepto (el del apartado 7 es de la cuota y va
  # al cierre, nota 8; ADR 003 §3.d.1).
  definition new_company_investment_deduction equals
    let deduction_base equals
      (Money.max of $0,
        (acquisition_value_of_shares - shares_over_25_percent_of_capital))
    in
    let applicable_rate equals
      (if innovative_or_silver_economy_company
       then (if taxpayer_is_woman then 40% else 35%)
       else (if taxpayer_is_woman then 30% else 25%))
    in
    Money.max of $0,
      ($1.00 * ((decimal of deduction_base) * applicable_rate))

scope BizkaiaEuropeanFundsDeduction:
  # Art. 90 bis.1: «una deducción del 15 por ciento de las cantidades satisfechas en el período
  # impositivo, destinadas a la adquisición de participaciones de Fondos europeos para el impulso a
  # la innovación», y «idéntica deducción por las cantidades que se depositen en entidades de
  # crédito» en cuentas destinadas a esa adquisición: las dos vías son alternativas y llegan por el
  # mismo campo (nota 7). Art. 90 bis.2: «no podrá superar la cantidad de 750 euros anuales». El
  # tipo y el tope se componen en `decimal` y la conversión a `money` es única (notas 3 y 4,
  # ADR 003 §3.d.1); el importe se acota en `$0` (nota 6, ADR 003 §4.1).
  definition european_funds_deduction equals
    Money.max of $0,
      ($1.00
       * (Decimal.min of ((decimal of amounts_paid_for_fund_units) * 15%, 750.0)))
```
