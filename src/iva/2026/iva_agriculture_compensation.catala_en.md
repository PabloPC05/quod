> Module Iva_agriculture_compensation
> Using Fiscal_types

# Ley 37/1992 (LIVA) — Artículos 130, 131 y 134. Régimen especial de la agricultura, ganadería y pesca: compensación a tanto alzado, reintegro y deducción

Texto literal de los arts. 130, 131 y 134 de la Ley 37/1992 copiado sin modificar de
`sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma `LIVA_37_1992` del
`sources/MANIFEST.json`: `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, líneas 5081 a 5153; el apartado uno del art. 130 no
figura en los `source_lines` del ticket pero se transcribe porque fija la cara opuesta del
régimen —las cuotas soportadas de estas actividades no se deducen— y sin él la compensación no se
entiende). El texto concordante del RIVA se copia igual de literal de
`sources/liva_37_1992/2026/BOE-A-1992-28925.md` (norma `RIVA_1624_1992`, `BOE-A-1992-28925`,
commit `4e90a689cede4a4fd9acced448678cc731698503`, líneas 2050 a 2080): el art. 48 fija los
plazos del reintegro que hace la Hacienda Pública y el momento del que hace el adquirente, y el
art. 49 el recibo y el Libro Registro especial que documentan la deducción.

Los tres artículos son una sola cadena de dos pasos. El art. 130 calcula la compensación a tanto
alzado que percibe el titular de la explotación —un porcentaje sobre el precio de venta, con los
tributos indirectos y los gastos accesorios fuera de la base— y dice además cuándo nace el
derecho a percibirla. Los arts. 131 y 134 cierran el circuito: quién devuelve esa compensación
cuando la operación se exporta o se expide a otro Estado miembro y cómo la deduce de sus cuotas
devengadas quien la satisfizo, con la excepción del recargo de equivalencia.

Decisiones de modelado que la letra de los tres artículos no cierra y que se aplican aquí:

1. **La compensación es un solo producto, con una única conversión a `money`** (ADR 003 §3.d). El
   porcentaje del art. 130.cinco es una fracción en `[0, 1]` —`12%` y `10.5%`—, la base se lleva a
   `decimal` y la cadena no vuelve a `money` hasta cerrar el producto: `$1.00 * (base * porcentaje)`.
   No hay ningún intermedio `money` que redondee dos veces.
2. **La clase de operación entra del llamador (art. 130.cinco.1.º y 2.º).** El precepto reparte el
   12 por 100 y el 10,5 por 100 entre «productos naturales obtenidos en explotaciones agrícolas o
   forestales» con sus servicios accesorios y «productos naturales obtenidos en explotaciones
   ganaderas o pesqueras» con los suyos. Esa calificación es un criterio cualitativo sobre el bien
   entregado o el servicio prestado, no un dato calculable desde `sources/`, así que entra como
   `operation_class` y el módulo solo aplica el porcentaje que el precepto asigna a cada clase.
3. **La base de la compensación es el precio de venta menos los tributos indirectos y los gastos
   accesorios cargados separadamente (art. 130.cinco, párrafo segundo).** El precepto ordena no
   computarlos, de modo que la base es la diferencia. Con `operation_without_monetary_consideration`
   cierto no hay precio del que restar y el párrafo tercero manda aplicar el porcentaje «sobre el
   valor de mercado de los productos entregados o de los servicios prestados», que entra tal cual.
   Los tres importes del precio y sus deducciones son datos del llamador, ya redondeados al céntimo.
4. **La base conserva su signo (ADR 003 §4.1).** Si el llamador entrega tributos y gastos que
   superan el precio de venta, la diferencia sale negativa y la compensación también, a la vista:
   el art. 130.cinco no contiene ninguna cláusula de no negatividad y el suelo de `$0` alcanza a las
   deducciones en cuota, no a la base de un cálculo (ADR 023 §2).
5. **El derecho a percibir la compensación es un hecho del llamador (art. 130.dos, párrafo final,
   con el tres y el cuatro).** El art. 130.dos hace nacer el derecho «en el momento en que se
   realicen las operaciones a que se refiere el apartado siguiente», el art. 130.tres enumera esas
   operaciones con dos excepciones —las entregas a empresarios acogidos al mismo régimen y las
   efectuadas a quienes realizan exclusivamente operaciones exentas distintas de las del art. 94.uno—
   y el art. 130.cuatro lo excluye cuando las entregas o exportaciones se hacen en actividades a las
   que no se aplica el régimen. Resolver esas condiciones exigiría el registro del destinatario y de
   sus actividades, que no está en la interfaz congelada, así que el hecho entra como
   `compensation_right_has_arisen`: sin derecho, la compensación es `$0.00`.
6. **El obligado al reintegro del art. 131 se modela como dos ramas encadenadas** (AGENTS.md §1.2).
   El número 2.º es la regla general —el adquirente de los bienes y el destinatario de los servicios
   establecidos en el territorio de aplicación— y el número 1.º es su excepción: en las entregas
   exportadas o expedidas a otro Estado miembro y en los servicios prestados a destinatarios
   establecidos fuera del territorio, el reintegro lo hace la Hacienda Pública. Se declara con
   `label` y `exception`, nunca con una condición negativa en la rama general.
7. **La deducción del art. 134.uno se acota en `$0`** (ADR 003 §4.1). La compensación satisfecha se
   deduce «de las cuotas devengadas», así que es una deducción en cuota y su importe no puede ser
   negativo aunque el llamador entregue un pago con signo contrario.
8. **La excepción del art. 134.dos es una excepción encadenada a la regla del apartado uno**
   (AGENTS.md §1.2), y exige la concurrencia de los dos hechos que el precepto nombra: que al sujeto
   pasivo «sea aplicable el régimen especial del recargo de equivalencia» y que las adquisiciones
   sean «de los productos naturales destinados a su comercialización al amparo de dicho régimen
   especial». Concurrir uno solo no excluye la deducción, y por eso el módulo publica
   `deduction_excluded` como conjunción de los dos.
9. **El requisito documental y los plazos son del llamador (art. 134.tres y RIVA 48 y 49).** El
   recibo expedido por el propio sujeto pasivo, su anotación en el Libro Registro especial y los
   veinte primeros días naturales posteriores a cada trimestre natural no cambian el importe de la
   compensación ni el de la deducción: son requisitos de ejercicio que el módulo no puede comprobar
   sin el documento. El art. 131 y el RIVA 48 fijan además el momento del reintegro —la entrega del
   producto o la prestación del servicio accesorio, «cualquiera que sea el día fijado para el pago
   del precio»—, que el módulo documenta y no calcula.
10. **Quedan fuera el art. 129 y los arts. 132 y 133.** El art. 129 regula las obligaciones
    registrales del régimen, el art. 132 declara la naturaleza tributaria de las controversias y el
    art. 133 la devolución de las compensaciones indebidas; ninguno de los tres añade una magnitud
    al cálculo de la compensación, de su reintegro o de su deducción.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_regimenes.json`,
ticket `W4-IVR-04`, huella
`ebcdd6509928c9f3f37e645d616069938b66175e6eacf6486e3521be83261dac`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration enumeration IvaAgricultureCompensationClass:
  # Art. 130.cinco: clases de operación y porcentaje de la compensación a tanto alzado.
  -- AgriculturalOrForestryProductsAndAccessoryServices
  -- LivestockOrFishingProductsAndAccessoryServices

declaration scope IvaAgricultureCompensation:
  # Art. 130.dos, tres y cinco: compensación a tanto alzado por las cuotas soportadas.
  input operation_class content IvaAgricultureCompensationClass
  input compensation_right_has_arisen content boolean
  input sale_price_of_the_products_or_services content money
  input indirect_taxes_included_in_the_price content money
  input separately_charged_accessory_expenses content money
  input operation_without_monetary_consideration content boolean
  input market_value_of_the_products_or_services content money
  internal compensation_percentage content decimal
  output compensation_amount content money

declaration enumeration IvaAgricultureCompensationRefundObligor:
  # Art. 131: obligado al reintegro de la compensación.
  -- PublicTreasury
  -- AcquirerOrRecipient

declaration scope IvaAgricultureCompensationRefund:
  # Arts. 131 y 134: reintegro de la compensación y su deducción por quien la satisface.
  input operation_is_an_export_or_a_dispatch_to_another_member_state content boolean
  input services_rendered_to_recipients_established_outside_the_application_territory content boolean
  input payer_is_under_the_retail_surcharge_regime content boolean
  input acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime content boolean
  input compensation_paid content money
  output refund_obligor content IvaAgricultureCompensationRefundObligor
  output deductible_compensation content money
  output deduction_excluded content boolean
```

## Artículo 130. Régimen de deducciones y compensaciones.

###### Artículo 130. Régimen de deducciones y compensaciones.

Uno. Los sujetos pasivos acogidos al régimen especial de la agricultura, ganadería y pesca no podrán deducir las cuotas soportadas o satisfechas por las adquisiciones o importaciones de bienes de cualquier naturaleza o por los servicios que les hayan sido prestados, en la medida en que dichos bienes o servicios se utilicen en la realización de las actividades a las que sea aplicable este régimen especial.

A efectos de lo dispuesto en el capítulo I del Título VIII de esta Ley, se considerará que no originan el derecho a deducir las operaciones llevadas a cabo en el desarrollo de actividades a las que resulte aplicable este régimen especial.

Dos. Los empresarios acogidos al régimen especial de la agricultura, ganadería y pesca tendrán derecho a percibir una compensación a tanto alzado por las cuotas del Impuesto sobre el Valor Añadido que hayan soportado o satisfecho por las adquisiciones o importaciones de bienes o en los servicios que les hayan sido prestados, en la medida en que utilicen dichos bienes y servicios en la realización de actividades a las que resulte aplicable dicho régimen especial.

El derecho a percibir la compensación nacerá en el momento en que se realicen las operaciones a que se refiere el apartado siguiente.

Tres. Los empresarios titulares de las explotaciones a las que sea de aplicación el régimen especial de la agricultura, ganadería y pesca tendrán derecho a percibir la compensación a que se refiere este artículo cuando realicen las siguientes operaciones:

1.º Las entregas de los productos naturales obtenidos en dichas explotaciones a otros empresarios o profesionales, cualquiera que sea el territorio en el que estén establecidos, con las siguientes excepciones:

a) Las efectuadas a empresarios que estén acogidos a este mismo régimen especial en el territorio de aplicación del impuesto y que utilicen los referidos productos en el desarrollo de las actividades a las que apliquen dicho régimen especial.

b) Las efectuadas a empresarios o profesionales que en el territorio de aplicación del impuesto realicen exclusivamente operaciones exentas del impuesto distintas de las enumeradas en el artículo 94, apartado uno de esta Ley.

2.º Las entregas a que se refiere el artículo 25 de esta Ley de los productos naturales obtenidos en dichas explotaciones, cuando el adquirente sea una persona jurídica que no actúe como empresario o profesional y no le afecte en el Estado miembro de destino la no sujeción establecida según los criterios contenidos en el artículo 14 de esta Ley.

3.º Las prestaciones de servicios a que se refiere el artículo 127 de esta Ley, cualquiera que sea el territorio en el que estén establecidos sus destinatarios y siempre que estos últimos no estén acogidos a este mismo régimen especial en el ámbito espacial del impuesto.

Cuatro. Lo dispuesto en los apartados dos y tres de este artículo no será de aplicación cuando los sujetos pasivos acogidos al régimen especial de la agricultura, ganadería y pesca efectúen las entregas o exportaciones de productos naturales en el desarrollo de actividades a las que no fuese aplicable dicho régimen especial, sin perjuicio de su derecho a las deducciones establecidas en el Título VIII de esta Ley.

Cinco. La compensación a tanto alzado a que se refiere el apartado tres de este artículo será la cantidad resultante de aplicar, al precio de venta de los productos o de los servicios indicados en dicho apartado, el porcentaje que proceda de entre los que se indican a continuación:

1.º El 12 por 100, en las entregas de productos naturales obtenidos en explotaciones agrícolas o forestales y en los servicios de carácter accesorio de dichas explotaciones.

2.º El 10,5 por 100, en las entregas de productos naturales obtenidos en explotaciones ganaderas o pesqueras y en los servicios de carácter accesorio de dichas explotaciones.

Para la determinación de los referidos precios, no se computarán los tributos indirectos que graven las citadas operaciones, ni los gastos accesorios o complementarios a las mismas cargados separadamente al adquirente, tales como comisiones, embalajes, portes, transportes, seguros, financieros u otros.

En las operaciones realizadas sin contraprestación dineraria, los referidos porcentajes se aplicarán sobre el valor de mercado de los productos entregados o de los servicios prestados.

El porcentaje aplicable en cada operación será el vigente en el momento en que nazca el derecho a percibir la compensación.

- <small>Téngase en cuenta que esta última actualización del apartado 5 surte efectos desde el 1 de septiembre de 2012.</small>

- <small>Se modifica el apartado 5, con efectos desde el 1 de septiembre de 2012, por el art. 23.4 del Real Decreto-ley 20/2012, de 13 de julio. [Ref. BOE-A-2012-9364](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9364).</small>

- <small>Se modifica el apartado 5 por el art. 79.3 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765).</small>

- <small>Se modifica el apartado 5 por el art. 5 de la Ley 4/2006, de 29 de marzo. [Ref. BOE-A-2006-5692](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-5692).</small>

- <small>Se modifica el apartado 5 por el art. 2 del Real Decreto-Ley 10/2000, de 6 de octubre. [Ref. BOE-A-2000-18137](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-18137).</small>

- <small>Se modifica el apartado 5 por el art. 71.4 de la Ley 54/1999, de 29 de diciembre. [Ref. BOE-A-1999-24785](https://www.boe.es/buscar/doc.php?id=BOE-A-1999-24785).</small>

- <small>Se modifica por el art. 6.30 de la Ley 66/1997, de 30 de diciembre. [Ref. BOE-A-1997-28053](https://www.boe.es/buscar/doc.php?id=BOE-A-1997-28053)</small>

El apartado uno y el último párrafo del apartado uno son la otra cara del régimen: quien se acoge a
él no deduce las cuotas soportadas de esas actividades y, a cambio, percibe la compensación del
apartado dos. El apartado cinco es el único que publica una magnitud y su porcentaje depende de la
clase de explotación de la que salen los productos (nota 2); la base excluye los tributos
indirectos y los gastos accesorios cargados separadamente y, sin contraprestación dineraria, es el
valor de mercado (nota 3). Todo ello con un solo producto y una sola conversión a `money` (nota 1)
y con el signo de la base intacto (nota 4).

```catala
scope IvaAgricultureCompensation:
  # Contrato del llamador (art. 130.cinco.1.º y 2.º): «El 12 por 100, en las entregas de productos
  # naturales obtenidos en explotaciones agrícolas o forestales y en los servicios de carácter
  # accesorio de dichas explotaciones» y «El 10,5 por 100, en las entregas de productos naturales
  # obtenidos en explotaciones ganaderas o pesqueras y en los servicios de carácter accesorio de
  # dichas explotaciones».
  # -- operation_class: clase de la explotación de la que salen los productos o los servicios.
  # Contrato del llamador (art. 130.dos, párrafo final, con el tres y el cuatro): el derecho nace
  # cuando se realizan las operaciones del apartado tres y no hay compensación en las excepciones
  # a) y b) de su número 1.º ni en las actividades a las que no se aplica el régimen.
  # -- compensation_right_has_arisen: se ha realizado una operación con derecho a la compensación.
  # Contrato del llamador (art. 130.cinco, párrafo primero): «el precio de venta de los productos o
  # de los servicios indicados en dicho apartado», con los tributos indirectos y los gastos
  # accesorios incluidos para que el `scope` los excluya.
  # -- sale_price_of_the_products_or_services: precio de venta de la operación.
  # Contrato del llamador (art. 130.cinco, párrafo segundo): «no se computarán los tributos
  # indirectos que graven las citadas operaciones».
  # -- indirect_taxes_included_in_the_price: tributos indirectos incluidos en ese precio.
  # Contrato del llamador (art. 130.cinco, párrafo segundo): «ni los gastos accesorios o
  # complementarios a las mismas cargados separadamente al adquirente, tales como comisiones,
  # embalajes, portes, transportes, seguros, financieros u otros».
  # -- separately_charged_accessory_expenses: esos gastos accesorios, incluidos en el precio.
  # Contrato del llamador (art. 130.cinco, párrafo tercero): «En las operaciones realizadas sin
  # contraprestación dineraria».
  # -- operation_without_monetary_consideration: la operación no tiene contraprestación dineraria.
  # Contrato del llamador (art. 130.cinco, párrafo tercero): «los referidos porcentajes se aplicarán
  # sobre el valor de mercado de los productos entregados o de los servicios prestados».
  # -- market_value_of_the_products_or_services: valor de mercado de esa operación.

  # Art. 130.cinco.1.º y 2.º: el porcentaje que proceda de entre los dos que el precepto enumera,
  # como fracción en `[0, 1]` (nota 2 y ADR 003 §3.e.2).
  definition compensation_percentage equals
    match operation_class with pattern
    -- AgriculturalOrForestryProductsAndAccessoryServices: 12%
    -- LivestockOrFishingProductsAndAccessoryServices: 10.5%

  # Art. 130.dos, tres y cuatro: sin derecho a percibir la compensación no hay compensación (nota
  # 5). Con derecho, el art. 130.cinco manda aplicar el porcentaje al precio de venta sin computar
  # los tributos indirectos ni los gastos accesorios cargados separadamente, o al valor de mercado
  # cuando no hay contraprestación dineraria (nota 3). La base conserva su signo (nota 4) y la
  # cadena se queda en `decimal` hasta la única conversión a `money` (nota 1 y ADR 003 §3.d).
  definition compensation_amount equals
    if compensation_right_has_arisen then
      $1.00 * ((decimal of
                 (if operation_without_monetary_consideration then
                    market_value_of_the_products_or_services
                  else
                    sale_price_of_the_products_or_services
                      - indirect_taxes_included_in_the_price
                      - separately_charged_accessory_expenses))
               * compensation_percentage)
    else $0.00
```

## Artículo 131. Obligados al reintegro de las compensaciones.

###### Artículo 131. Obligados al reintegro de las compensaciones.

El reintegro de las compensaciones a que se refiere el artículo 130 de esta Ley se efectuará por:

1.º La Hacienda Pública por las entregas de bienes que sean objeto de exportación o de expedición o transporte a otro Estado miembro y por los servicios comprendidos en el régimen especial prestados a destinatarios establecidos fuera del territorio de aplicación del Impuesto.

2.º El adquirente de los bienes que sean objeto de entregas distintas de las mencionadas en el número anterior y el destinatario de los servicios comprendidos en el régimen especial establecido en el territorio de aplicación del impuesto.

Los dos números del artículo se reparten el reintegro sin dejar ningún caso fuera: el número 2.º es
la regla general y el número 1.º nombra los dos supuestos en que el reintegro no lo hace el
adquirente ni el destinatario. El módulo los encadena en ese orden con `label` y `exception`
(nota 6 y AGENTS.md §1.2).

```catala
scope IvaAgricultureCompensationRefund:
  # Contrato del llamador (art. 131.1.º): «las entregas de bienes que sean objeto de exportación o
  # de expedición o transporte a otro Estado miembro».
  # -- operation_is_an_export_or_a_dispatch_to_another_member_state: la entrega sale del territorio.
  # Contrato del llamador (art. 131.1.º): «los servicios comprendidos en el régimen especial
  # prestados a destinatarios establecidos fuera del territorio de aplicación del Impuesto».
  # -- services_rendered_to_recipients_established_outside_the_application_territory: servicio
  #    prestado a un destinatario establecido fuera del territorio de aplicación.
  # Contrato del llamador (art. 134.dos): «los sujetos pasivos a quienes sea aplicable el régimen
  # especial del recargo de equivalencia».
  # -- payer_is_under_the_retail_surcharge_regime: el sujeto pasivo está en el recargo de
  #    equivalencia.
  # Contrato del llamador (art. 134.dos): «en relación con las adquisiciones de los productos
  # naturales destinados a su comercialización al amparo de dicho régimen especial».
  # -- acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime: la
  #    adquisición es de esos productos naturales para revenderlos en el régimen.
  # Contrato del llamador (art. 134.uno): «Los sujetos pasivos que hayan satisfecho las
  # compensaciones a que se refiere el artículo 130 de esta Ley podrán deducir su importe».
  # -- compensation_paid: compensación satisfecha al titular de la explotación.

  # Art. 131.2.º: la regla general es que el reintegro lo hace el adquirente de los bienes o el
  # destinatario de los servicios establecidos en el territorio de aplicación (nota 6).
  label art_131_two_acquirer_or_recipient
  definition refund_obligor equals AcquirerOrRecipient

  # Art. 131.1.º: la Hacienda Pública es la excepción de la regla general, para las entregas
  # exportadas o expedidas a otro Estado miembro y para los servicios prestados a destinatarios
  # establecidos fuera del territorio de aplicación (nota 6).
  label art_131_one_public_treasury
  exception art_131_two_acquirer_or_recipient
  definition refund_obligor
  under condition operation_is_an_export_or_a_dispatch_to_another_member_state or services_rendered_to_recipients_established_outside_the_application_territory
  consequence equals PublicTreasury

  # Art. 134.dos: la deducción se exceptúa solo cuando concurren los dos hechos que el precepto
  # nombra, el régimen especial del recargo de equivalencia y la adquisición de productos naturales
  # destinados a su comercialización al amparo de ese régimen (nota 8).
  definition deduction_excluded equals
    payer_is_under_the_retail_surcharge_regime
      and acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime

  # Art. 134.uno: «podrán deducir su importe de las cuotas devengadas por las operaciones que
  # realicen aplicando lo dispuesto en el Título VIII de esta Ley respecto de las cuotas soportadas
  # deducibles». Es una deducción en cuota, así que se acota en `$0` (nota 7 y ADR 003 §4.1).
  label art_134_uno_deduction_of_the_compensation
  definition deductible_compensation equals
    Money.max of $0, (compensation_paid)

  # Art. 134.dos: «Se exceptúan de lo dispuesto en el apartado anterior los sujetos pasivos a
  # quienes sea aplicable el régimen especial del recargo de equivalencia». Excepción encadenada a
  # la regla del apartado uno, nunca hermana ni por condición negativa (nota 8 y AGENTS.md §1.2).
  label art_134_dos_retail_surcharge_exception
  exception art_134_uno_deduction_of_the_compensation
  definition deductible_compensation
  under condition deduction_excluded
  consequence equals $0.00
```

## Artículo 134. Deducción de las compensaciones correspondientes al régimen especial de la agricultura, ganadería y pesca.

###### Artículo 134. Deducción de las compensaciones correspondientes al régimen especial de la agricultura, ganadería y pesca.

Uno. Los sujetos pasivos que hayan satisfecho las compensaciones a que se refiere el artículo 130 de esta Ley podrán deducir su importe de las cuotas devengadas por las operaciones que realicen aplicando lo dispuesto en el Título VIII de esta Ley respecto de las cuotas soportadas deducibles.

Dos. Se exceptúan de lo dispuesto en el apartado anterior los sujetos pasivos a quienes sea aplicable el régimen especial del recargo de equivalencia en relación con las adquisiciones de los productos naturales destinados a su comercialización al amparo de dicho régimen especial.

Tres. Para ejercitar el derecho establecido en este artículo deberán estar en posesión del documento emitido por ellos mismos en la forma y con los requisitos que se determinen reglamentariamente.

El apartado uno da la deducción y el apartado dos la retira en el recargo de equivalencia; el
apartado tres añade el recibo que la documenta, que el reglamento concreta y que el módulo recibe
del llamador (nota 9).

Del reglamento del Impuesto, en la redacción fijada en `sources/`:

###### Artículo 48. Reintegro de las compensaciones.

1\. Las solicitudes de reintegro de las compensaciones que, de acuerdo con lo dispuesto en el artículo 131, número 1., de la Ley del Impuesto, deba efectuar la Hacienda Pública, deberán presentarse en la Administración o Delegación de la Agencia Estatal de Administración Tributaria donde radique el domicilio fiscal del sujeto pasivo, durante los veinte primeros días naturales posteriores a cada trimestre natural.

No obstante, la solicitud de devolución correspondiente al último trimestre natural del año podrá presentarse durante los treinta primeros días naturales del mes de enero inmediatamente posterior.

La solicitud deberá ajustarse al modelo aprobado por el Ministro de Economía y Hacienda.

2\. El reintegro de las compensaciones que, de acuerdo con lo dispuesto en el número 2.º del artículo 131 de la Ley del Impuesto, deba ser efectuado por el adquirente de los bienes o el destinatario de los servicios comprendidos en el régimen especial, se realizará en el momento en que tenga lugar la entrega de los productos agrícolas, forestales, ganaderos o pesqueros o se presten los servicios accesorios indicados, cualquiera que sea el día fijado para el pago del precio que le sirve de base. El reintegro se documentará mediante la expedición del recibo al que se refiere el apartado 1 del artículo 16 del Reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre.

No obstante lo dispuesto en el párrafo anterior, el reintegro de las compensaciones podrá efectuarse, mediando acuerdo entre los interesados, en el momento del cobro total o parcial del precio correspondiente a los bienes o servicios de que se trate y en proporción a ellos.

- <small>Se modifica el apartado 2 por el art. 1.11 del Real Decreto 1073/2014, de 19 de diciembre. [Ref. BOE-A-2014-13252](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-13252).</small>

- <small>Se modifica el apartado 2 por el art. 2.11 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)</small>

###### Artículo 49. Deducción de las compensaciones.

1\. Para ejercitar el derecho a la deducción de las compensaciones a que se refiere el artículo 134 de la Ley del Impuesto, los empresarios o profesionales que las hayan satisfecho deberán estar en posesión del recibo expedido por ellos mismos a que se refiere el apartado 1 del artículo 16 del Reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre. Dicho documento constituirá el justificante de las adquisiciones efectuadas a los efectos de la referida deducción.

2\. Los citados documentos únicamente justificarán el derecho a la deducción cuando se ajusten a lo dispuesto en el citado artículo 16 del mencionado Reglamento y se anoten en un Libro Registro especial que dichos adquirentes deberán cumplimentar. A este Libro Registro le serán aplicables, en cuanto resulten procedentes, los mismos requisitos que se establecen para el Libro Registro de facturas recibidas.

3\. Los originales y las copias de los recibos a que se refieren los apartados 1 y 2 anteriores se conservarán durante el plazo de prescripción del impuesto.

- <small>Se modifican los apartados 1 y 2 por el art. 1.12 del Real Decreto 1073/2014, de 19 de diciembre. [Ref. BOE-A-2014-13252](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-13252).</small>

- <small>Se modifica por el art. 2.12 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)</small>

- <small>Se modifica el apartado 3 por el art. 1.8 del Real Decreto 3422/2000, de 15 de diciembre. [Ref. BOE-A-2000-22718](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-22718)</small>

- <small>Redactado el apartado 1 conforme a la corrección de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3300](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3300)</small>

Los dos artículos del reglamento no añaden ninguna magnitud: el art. 48 fija los plazos de la
solicitud de reintegro y el momento en que el adquirente devuelve la compensación —la entrega del
producto o la prestación del servicio accesorio, «cualquiera que sea el día fijado para el pago del
precio que le sirve de base»—, y el art. 49 el recibo y el Libro Registro especial que documentan
la deducción. El módulo los documenta y los deja en manos del llamador (nota 9).
