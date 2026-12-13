> Using Iva_agriculture_compensation

# Tests (Oracle) — W4-IVR-04 Régimen especial de la agricultura, ganadería y pesca: compensación a tanto alzado, reintegro y deducción

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada por el Planner, con la aritmética escrita al lado de cada caso. No
procede de ninguna ejecución y no se ha leído el módulo del Coder ni sus tests (`AGENTS.md` §2 y
§5.2): si un caso falla, el hallazgo es que el módulo o la spec congelada están mal, y se escala con
el cierre JSON del ticket sin ajustar el caso.

Texto fijado (el único admisible):

- `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (BOE-A-1992-28740, commit
  `0867881142a53c353d9a33b19995bfa3eec1d349`) — art. 130 en las líneas 5083-5113, art. 131 en las
  líneas 5129-5135 y art. 134 en las líneas 5147-5153.
- `sources/liva_37_1992/2026/BOE-A-1992-28925.md` (BOE-A-1992-28925, commit
  `4e90a689cede4a4fd9acced448678cc731698503`) — RIVA 1624/1992, art. 48 en las líneas 2050-2064 y
  art. 49 en las líneas 2066-2080.

Interfaz que se prueba: la `catala-metadata` congelada en `docs/wave4_backlog/iva_regimenes.json`,
huella `ebcdd6509928c9f3f37e645d616069938b66175e6eacf6486e3521be83261dac`, con los *scopes*
`IvaAgricultureCompensation` e `IvaAgricultureCompensationRefund` y las enumeraciones
`IvaAgricultureCompensationClass` e `IvaAgricultureCompensationRefundObligor`.

## 0. Texto fijado (cita literal de los pasajes que resuelven los casos)

### Artículo 130 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5083-5087`

```text
A efectos de lo dispuesto en el capítulo I del Título VIII de esta Ley, se considerará que no originan el derecho a deducir las operaciones llevadas a cabo en el desarrollo de actividades a las que resulte aplicable este régimen especial.

Dos. Los empresarios acogidos al régimen especial de la agricultura, ganadería y pesca tendrán derecho a percibir una compensación a tanto alzado por las cuotas del Impuesto sobre el Valor Añadido que hayan soportado o satisfecho por las adquisiciones o importaciones de bienes o en los servicios que les hayan sido prestados, en la medida en que utilicen dichos bienes y servicios en la realización de actividades a las que resulte aplicable dicho régimen especial.

El derecho a percibir la compensación nacerá en el momento en que se realicen las operaciones a que se refiere el apartado siguiente.
```

### Artículo 130 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5089-5099`

```text
Tres. Los empresarios titulares de las explotaciones a las que sea de aplicación el régimen especial de la agricultura, ganadería y pesca tendrán derecho a percibir la compensación a que se refiere este artículo cuando realicen las siguientes operaciones:

1.º Las entregas de los productos naturales obtenidos en dichas explotaciones a otros empresarios o profesionales, cualquiera que sea el territorio en el que estén establecidos, con las siguientes excepciones:

a) Las efectuadas a empresarios que estén acogidos a este mismo régimen especial en el territorio de aplicación del impuesto y que utilicen los referidos productos en el desarrollo de las actividades a las que apliquen dicho régimen especial.

b) Las efectuadas a empresarios o profesionales que en el territorio de aplicación del impuesto realicen exclusivamente operaciones exentas del impuesto distintas de las enumeradas en el artículo 94, apartado uno de esta Ley.

2.º Las entregas a que se refiere el artículo 25 de esta Ley de los productos naturales obtenidos en dichas explotaciones, cuando el adquirente sea una persona jurídica que no actúe como empresario o profesional y no le afecte en el Estado miembro de destino la no sujeción establecida según los criterios contenidos en el artículo 14 de esta Ley.

3.º Las prestaciones de servicios a que se refiere el artículo 127 de esta Ley, cualquiera que sea el territorio en el que estén establecidos sus destinatarios y siempre que estos últimos no estén acogidos a este mismo régimen especial en el ámbito espacial del impuesto.
```

### Artículo 130 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5101-5101`

```text
Cuatro. Lo dispuesto en los apartados dos y tres de este artículo no será de aplicación cuando los sujetos pasivos acogidos al régimen especial de la agricultura, ganadería y pesca efectúen las entregas o exportaciones de productos naturales en el desarrollo de actividades a las que no fuese aplicable dicho régimen especial, sin perjuicio de su derecho a las deducciones establecidas en el Título VIII de esta Ley.
```

### Artículo 130 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5103-5113`

```text
Cinco. La compensación a tanto alzado a que se refiere el apartado tres de este artículo será la cantidad resultante de aplicar, al precio de venta de los productos o de los servicios indicados en dicho apartado, el porcentaje que proceda de entre los que se indican a continuación:

1.º El 12 por 100, en las entregas de productos naturales obtenidos en explotaciones agrícolas o forestales y en los servicios de carácter accesorio de dichas explotaciones.

2.º El 10,5 por 100, en las entregas de productos naturales obtenidos en explotaciones ganaderas o pesqueras y en los servicios de carácter accesorio de dichas explotaciones.

Para la determinación de los referidos precios, no se computarán los tributos indirectos que graven las citadas operaciones, ni los gastos accesorios o complementarios a las mismas cargados separadamente al adquirente, tales como comisiones, embalajes, portes, transportes, seguros, financieros u otros.

En las operaciones realizadas sin contraprestación dineraria, los referidos porcentajes se aplicarán sobre el valor de mercado de los productos entregados o de los servicios prestados.

El porcentaje aplicable en cada operación será el vigente en el momento en que nazca el derecho a percibir la compensación.
```

### Artículo 131 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5129-5135`

```text
###### Artículo 131. Obligados al reintegro de las compensaciones.

El reintegro de las compensaciones a que se refiere el artículo 130 de esta Ley se efectuará por:

1.º La Hacienda Pública por las entregas de bienes que sean objeto de exportación o de expedición o transporte a otro Estado miembro y por los servicios comprendidos en el régimen especial prestados a destinatarios establecidos fuera del territorio de aplicación del Impuesto.

2.º El adquirente de los bienes que sean objeto de entregas distintas de las mencionadas en el número anterior y el destinatario de los servicios comprendidos en el régimen especial establecido en el territorio de aplicación del impuesto.
```

### Artículo 134 — `sources/liva_37_1992/2026/BOE-A-1992-28740.md:5147-5153`

```text
###### Artículo 134. Deducción de las compensaciones correspondientes al régimen especial de la agricultura, ganadería y pesca.

Uno. Los sujetos pasivos que hayan satisfecho las compensaciones a que se refiere el artículo 130 de esta Ley podrán deducir su importe de las cuotas devengadas por las operaciones que realicen aplicando lo dispuesto en el Título VIII de esta Ley respecto de las cuotas soportadas deducibles.

Dos. Se exceptúan de lo dispuesto en el apartado anterior los sujetos pasivos a quienes sea aplicable el régimen especial del recargo de equivalencia en relación con las adquisiciones de los productos naturales destinados a su comercialización al amparo de dicho régimen especial.

Tres. Para ejercitar el derecho establecido en este artículo deberán estar en posesión del documento emitido por ellos mismos en la forma y con los requisitos que se determinen reglamentariamente.
```

### RIVA 1624/1992, art. 48 — `sources/liva_37_1992/2026/BOE-A-1992-28925.md:2050-2064`

```text
###### Artículo 48. Reintegro de las compensaciones.

1\. Las solicitudes de reintegro de las compensaciones que, de acuerdo con lo dispuesto en el artículo 131, número 1., de la Ley del Impuesto, deba efectuar la Hacienda Pública, deberán presentarse en la Administración o Delegación de la Agencia Estatal de Administración Tributaria donde radique el domicilio fiscal del sujeto pasivo, durante los veinte primeros días naturales posteriores a cada trimestre natural.

No obstante, la solicitud de devolución correspondiente al último trimestre natural del año podrá presentarse durante los treinta primeros días naturales del mes de enero inmediatamente posterior.

La solicitud deberá ajustarse al modelo aprobado por el Ministro de Economía y Hacienda.

2\. El reintegro de las compensaciones que, de acuerdo con lo dispuesto en el número 2.º del artículo 131 de la Ley del Impuesto, deba ser efectuado por el adquirente de los bienes o el destinatario de los servicios comprendidos en el régimen especial, se realizará en el momento en que tenga lugar la entrega de los productos agrícolas, forestales, ganaderos o pesqueros o se presten los servicios accesorios indicados, cualquiera que sea el día fijado para el pago del precio que le sirve de base. El reintegro se documentará mediante la expedición del recibo al que se refiere el apartado 1 del artículo 16 del Reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre.

No obstante lo dispuesto en el párrafo anterior, el reintegro de las compensaciones podrá efectuarse, mediando acuerdo entre los interesados, en el momento del cobro total o parcial del precio correspondiente a los bienes o servicios de que se trate y en proporción a ellos.

<small>Se modifica el apartado 2 por el art. 1.11 del Real Decreto 1073/2014, de 19 de diciembre. [Ref. BOE-A-2014-13252](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-13252).</small>

<small>Se modifica el apartado 2 por el art. 2.11 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)</small>
```

Las dos notas de consolidación del BOE van copiadas **sin el `>` inicial** porque en un
`.catala_en.md` una línea que empiece por `>` es directiva de módulo y el `typecheck` global
rompería. El contenido es el del BOE, sin otra alteración que el marcador de cita.

### RIVA 1624/1992, art. 49 — `sources/liva_37_1992/2026/BOE-A-1992-28925.md:2066-2080`

```text
###### Artículo 49. Deducción de las compensaciones.

1\. Para ejercitar el derecho a la deducción de las compensaciones a que se refiere el artículo 134 de la Ley del Impuesto, los empresarios o profesionales que las hayan satisfecho deberán estar en posesión del recibo expedido por ellos mismos a que se refiere el apartado 1 del artículo 16 del Reglamento por el que se regulan las obligaciones de facturación, aprobado por el Real Decreto 1619/2012, de 30 de noviembre. Dicho documento constituirá el justificante de las adquisiciones efectuadas a los efectos de la referida deducción.

2\. Los citados documentos únicamente justificarán el derecho a la deducción cuando se ajusten a lo dispuesto en el citado artículo 16 del mencionado Reglamento y se anoten en un Libro Registro especial que dichos adquirentes deberán cumplimentar. A este Libro Registro le serán aplicables, en cuanto resulten procedentes, los mismos requisitos que se establecen para el Libro Registro de facturas recibidas.

3\. Los originales y las copias de los recibos a que se refieren los apartados 1 y 2 anteriores se conservarán durante el plazo de prescripción del impuesto.

<small>Se modifican los apartados 1 y 2 por el art. 1.12 del Real Decreto 1073/2014, de 19 de diciembre. [Ref. BOE-A-2014-13252](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-13252).</small>

<small>Se modifica por el art. 2.12 del Real Decreto 1496/2003, de 28 de noviembre. [Ref. BOE-A-2003-21845](https://www.boe.es/buscar/doc.php?id=BOE-A-2003-21845)</small>

<small>Se modifica el apartado 3 por el art. 1.8 del Real Decreto 3422/2000, de 15 de diciembre. [Ref. BOE-A-2000-22718](https://www.boe.es/buscar/doc.php?id=BOE-A-2000-22718)</small>

<small>Redactado el apartado 1 conforme a la corrección de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3300](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3300)</small>
```

Mismas cuatro notas de consolidación, copiadas sin el `>` inicial por la razón del apartado
anterior.

## 1. Cómo se deducen los valores esperados

1. **El porcentaje es una fracción `decimal` en `[0, 1]`** (ADR 003 §3.e.2): «el 12 por 100» es
   `0.12` y «el 10,5 por 100» es `0.105`, y nunca se convierte a `money`. La compensación es un
   único producto `money × decimal` con un único redondeo al céntimo más próximo, mitad al alza
   (ADR 003 §3.c.1 y §3.d.1). `12%` y `10.5%` son la misma magnitud escrita como porcentaje.
2. **La base de la compensación se compone en `money`**, porque sus tres componentes —precio de
   venta, tributos indirectos y gastos accesorios cargados separadamente— son importes legales ya
   redondeados que el llamador entrega (nota de redondeo del backlog, ADR 003 §3.d). La composición
   es una resta de dos restas, no un producto encadenado: el único redondeo es el del producto final
   por el porcentaje.
3. **El art. 130.cinco, párrafo segundo, excluye de la base dos partidas y solo dos:** «los
   tributos indirectos que graven las citadas operaciones» y «los gastos accesorios o
   complementarios a las mismas cargados separadamente al adquirente». No se excluye nada más: ni el
   beneficio, ni los costes de producción, ni los gastos cargados conjuntamente (el precepto exige
   que estén «cargados separadamente al adquirente»).
4. **El art. 130.cinco, párrafo tercero, cambia la base, no solo el redondeo:** «En las operaciones
   realizadas sin contraprestación dineraria, los referidos porcentajes se aplicarán sobre el valor de
   mercado». Por eso el `scope` recibe `operation_without_monetary_consideration` y
   `market_value_of_the_products_or_services`, y en esos casos la base es el valor de mercado
   (`market_value_of_the_products_or_services`). Los casos de §2.3 dejan los tributos y los gastos
   accesorios a `$0.00` para que el valor esperado no dependa de una lectura discutible (duda abierta
   del cierre).
5. **El derecho a la compensación es una entrada del llamador** (art. 130.dos, párrafo segundo, y
   art. 130.tres con sus excepciones a) y b), y art. 130.cuatro): sin derecho, la compensación es
   `$0.00` cualquiera que sea el precio. El art. 130.cuatro conserva además «su derecho a las
   deducciones establecidas en el Título VIII», que no es una magnitud de este `scope`.
6. **Los redondeos del producto se escriben al lado de cada caso**, con el tercer decimal a la vista:
   si el tercer decimal es 5 o más se sube el céntimo (mitad al alza), y si es 4 o menos se queda.

## 2. `IvaAgricultureCompensation` — art. 130.cinco: la compensación a tanto alzado

### 2.1 La base del art. 130.cinco, párrafo segundo: precio menos tributos y gastos accesorios

Base = `sale_price_of_the_products_or_services − indirect_taxes_included_in_the_price −
separately_charged_accessory_expenses`, y después `base × compensation_percentage` con un solo
redondeo. Todos los casos de este apartado son operaciones con contraprestación dineraria, con el
derecho ya nacido (art. 130.dos: «El derecho a percibir la compensación nacerá en el momento en que
se realicen las operaciones a que se refiere el apartado siguiente»).

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Agricultural_Plain_Price:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Agricultural_Plain_Price:
  # Art. 130.cinco.1.º: 1.000,00 × 0,12 = 120,00 exactos (sin tributos ni gastos accesorios).
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $120.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Livestock_Plain_Price:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Livestock_Plain_Price:
  # Art. 130.cinco.2.º: 1.000,00 × 0,105 = 105,00 exactos.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $105.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Agricultural_Indirect_Taxes_Excluded:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Agricultural_Indirect_Taxes_Excluded:
  # Art. 130.cinco, párrafo 2.º: el IVA repercutido no se computa.
  # (1.000,00 − 210,00) = 790,00; 790,00 × 0,12 = 94,80 exactos.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $210.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $94.80

#[test]
declaration scope Test_IvaAgricultureCompensation_Livestock_Accessory_Expenses_Excluded:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Livestock_Accessory_Expenses_Excluded:
  # Art. 130.cinco, párrafo 2.º: los portes cargados separadamente no se computan.
  # (1.000,00 − 50,00) = 950,00; 950,00 × 0,105 = 99,75 exactos.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $50.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $99.75

#[test]
declaration scope Test_IvaAgricultureCompensation_Agricultural_Both_Exclusions:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Agricultural_Both_Exclusions:
  # Art. 130.cinco, párrafo 2.º, las dos partidas a la vez.
  # (500,00 − 100,00 − 25,00) = 375,00; 375,00 × 0,12 = 45,00 exactos.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $500.00
  definition result.indirect_taxes_included_in_the_price equals $100.00
  definition result.separately_charged_accessory_expenses equals $25.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $45.00
```

### 2.2 El redondeo único del producto

Casos con fracción de céntimo, para fijar que hay **un solo** redondeo al céntimo y que es mitad al
alza (ADR 003 §3.c.1 y §3.d.1).

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Agricultural_Rounds_Half_Up:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Agricultural_Rounds_Half_Up:
  # 1.234,56 × 0,12 = 148,1472 → tercer decimal 7 → 148,15.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,234.56
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $148.15

#[test]
declaration scope Test_IvaAgricultureCompensation_Livestock_Rounds_Half_Up:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Livestock_Rounds_Half_Up:
  # 1.234,56 × 0,105 = 129,6288 → tercer decimal 8 → 129,63.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $1,234.56
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $129.63

#[test]
declaration scope Test_IvaAgricultureCompensation_Agricultural_Rounds_Down:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Agricultural_Rounds_Down:
  # 100,01 × 0,12 = 12,0012 → tercer decimal 1 → 12,00 (no 12,01).
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.01
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $12.00
```

### 2.3 Art. 130.cinco, párrafo tercero: operaciones sin contraprestación dineraria

La base pasa a ser el valor de mercado. Los tributos indirectos y los gastos accesorios se dejan a
`$0.00` para que el valor esperado no dependa de una lectura discutible del párrafo segundo (duda
abierta en el cierre).

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Agricultural_Market_Value:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Agricultural_Market_Value:
  # Operación sin contraprestación: base = valor de mercado. 1.000,00 × 0,12 = 120,00.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals true
  definition result.market_value_of_the_products_or_services equals $1,000.00
  assertion result.compensation_amount = $120.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Livestock_Market_Value:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Livestock_Market_Value:
  # Sin contraprestación y ganadera: 2.000,00 × 0,105 = 210,00 exactos.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals true
  definition result.market_value_of_the_products_or_services equals $2,000.00
  assertion result.compensation_amount = $210.00
```

## 3. Art. 130.dos, tres y cuatro: sin derecho no hay compensación

El art. 130.tres enumera las operaciones que hacen nacer el derecho y sus excepciones a) —entregas a
empresarios acogidos al mismo régimen que usan los productos en sus actividades— y b) —entregas a
quienes realizan exclusivamente operaciones exentas distintas de las del art. 94.uno—. El art.
130.cuatro añade el caso de las entregas o exportaciones hechas en actividades a las que no se aplica
el régimen. En los tres casos la compensación del art. 130.cinco no se devenga: `$0.00`.

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Right_Not_Arisen:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Right_Not_Arisen:
  # Art. 130.tres, excepciones a) y b): hay precio, pero la operación no da derecho.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals false
  definition result.sale_price_of_the_products_or_services equals $1,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Right_Not_Arisen_Livestock:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Right_Not_Arisen_Livestock:
  # Art. 130.tres, excepciones a) y b), clase ganadera: 500,00 × 0,105 se queda en 0,00.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals false
  definition result.sale_price_of_the_products_or_services equals $500.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Article_130_Four_Delivery_Outside_The_Regime:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Article_130_Four_Delivery_Outside_The_Regime:
  # Art. 130.cuatro: entrega o exportación en una actividad no cubierta por el régimen.
  # «no será de aplicación» el apartado dos: la compensación es 0,00 aunque el precio sea alto.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals false
  definition result.sale_price_of_the_products_or_services equals $10,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00
```

## 4. Los umbrales `12 %` y `10,5 %` del art. 130.cinco

El backlog declara como umbrales `12 %`, `10,5 %` y `$0`. Los dos porcentajes no son un umbral
abierto sino los dos valores exactos que el precepto asigna a las dos clases de la enumeración
cerrada: no existe una clase «12,01 %» ni «10,49 %» que probar en `u ± 0,01`, igual que en el ticket
de los tipos del art. 90. La frontera que sí existe es **entre las dos clases**, y el caso que la
discrimina es una base idéntica con las dos clases: si el módulo cruza los porcentajes, la aserción
falla por 1,50 euros en cada 100,00 de base.

El `internal compensation_percentage` no es aseverable desde un `scope` de test (un `internal` no se
puede definir ni leer fuera de su `scope`), así que el porcentaje se fija a través del importe, que es
la magnitud que el art. 130.cinco publica. Base `$100.00`: `12,00` frente a `10,50`; base
`$2,000.00`: `240,00` frente a `210,00`.

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Twelve_Percent_On_One_Hundred:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Twelve_Percent_On_One_Hundred:
  # Art. 130.cinco.1.º: 100,00 × 0,12 = 12,00 exactos (no 10,50).
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $12.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Ten_And_A_Half_Percent_On_One_Hundred:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Ten_And_A_Half_Percent_On_One_Hundred:
  # Art. 130.cinco.2.º: 100,00 × 0,105 = 10,50 exactos (no 12,00).
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $10.50

#[test]
declaration scope Test_IvaAgricultureCompensation_Twelve_Percent_On_Two_Thousand:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Twelve_Percent_On_Two_Thousand:
  # Art. 130.cinco.1.º: 2.000,00 × 0,12 = 240,00 exactos.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $2,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $240.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Ten_And_A_Half_Percent_On_Two_Thousand:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Ten_And_A_Half_Percent_On_Two_Thousand:
  # Art. 130.cinco.2.º: 2.000,00 × 0,105 = 210,00 exactos.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $2,000.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $210.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Base_Of_Two_Euros_Livestock:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Base_Of_Two_Euros_Livestock:
  # Base pequeña con el 10,5 por 100: 2,00 × 0,105 = 0,21 exactos (sin fracción de céntimo).
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $2.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.21
```

## 5. El umbral `$0` en `$0.00` y en `$0.01`

`$0` no es el suelo de la base —el art. 130.cinco no acota la base a cero, y ADR 003 §4.1 solo pone
suelo en las deducciones en cuota—, así que se prueba como el punto en que la compensación vale
exactamente `$0.00` y como el céntimo siguiente, que ya se redondea a `$0.00` con los dos porcentajes.
El punto inferior a `$0` es la clase `negative_money` de §6.

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Base_Composed_To_Zero:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Base_Composed_To_Zero:
  # Art. 130.cinco, párrafo 2.º: (100,00 − 100,00) = 0,00; 0,00 × 0,12 = 0,00.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $100.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_One_Cent_Base_Agricultural:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_One_Cent_Base_Agricultural:
  # 0,01 × 0,12 = 0,0012 → 0,00 al céntimo más próximo.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.01
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_One_Cent_Base_Livestock:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_One_Cent_Base_Livestock:
  # 0,01 × 0,105 = 0,00105 → 0,00 al céntimo más próximo.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.01
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Market_Value_Zero:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Market_Value_Zero:
  # Art. 130.cinco, párrafo 3.º, con valor de mercado nulo: 0,00 × 0,12 = 0,00.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals true
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Market_Value_One_Cent:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Market_Value_One_Cent:
  # Valor de mercado de 0,01: 0,01 × 0,12 = 0,0012 → 0,00.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals true
  definition result.market_value_of_the_products_or_services equals $0.01
  assertion result.compensation_amount = $0.00
```

## 6. `negative_money` — la base negativa conserva su signo

El art. 130.cinco ordena restar del precio de venta los tributos indirectos y los gastos accesorios
cargados separadamente; no dice qué pasa si esas partidas superan el precio, y ADR 003 §4.1 no pone
suelo en la base de un cálculo (el suelo `$0` es de las deducciones en cuota y de cada sumando de una
deducción, ADR 023 §2). Por tanto la base negativa **conserva su signo** y el producto también: es lo
que la nota de redondeo del backlog congela («si el llamador aporta componentes que superan el precio
el importe se conserva con su signo y se ve»).

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Negative_Base_Agricultural:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Negative_Base_Agricultural:
  # (100,00 − 150,00) = −50,00; −50,00 × 0,12 = −6,00 exactos, sin suelo a cero.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $150.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = -$6.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Negative_Base_Livestock:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Negative_Base_Livestock:
  # (100,00 − 250,00) = −150,00; −150,00 × 0,105 = −15,75 exactos.
  definition result.operation_class equals LivestockOrFishingProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $0.00
  definition result.separately_charged_accessory_expenses equals $250.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = -$15.75

#[test]
declaration scope Test_IvaAgricultureCompensation_Negative_Base_Of_One_Cent:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Negative_Base_Of_One_Cent:
  # (0,00 − 0,01) = −0,01; −0,01 × 0,12 = −0,0012 → 0,00 al céntimo más próximo.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals true
  definition result.sale_price_of_the_products_or_services equals $0.00
  definition result.indirect_taxes_included_in_the_price equals $0.01
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Negative_Base_Without_Right:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensation

scope Test_IvaAgricultureCompensation_Negative_Base_Without_Right:
  # Art. 130.tres sin derecho: la base negativa no se devenga, la compensación es 0,00.
  definition result.operation_class equals AgriculturalOrForestryProductsAndAccessoryServices
  definition result.compensation_right_has_arisen equals false
  definition result.sale_price_of_the_products_or_services equals $100.00
  definition result.indirect_taxes_included_in_the_price equals $150.00
  definition result.separately_charged_accessory_expenses equals $0.00
  definition result.operation_without_monetary_consideration equals false
  definition result.market_value_of_the_products_or_services equals $0.00
  assertion result.compensation_amount = $0.00
```

## 7. `IvaAgricultureCompensationRefund` — art. 131: quién reintegra

El art. 131 reparte el reintegro en dos números y **el primero tiene dos miembros unidos por «y»**:
«La Hacienda Pública por las entregas de bienes que sean objeto de exportación o de expedición o
transporte a otro Estado miembro **y** por los servicios comprendidos en el régimen especial prestados
a destinatarios establecidos fuera del territorio de aplicación del Impuesto». El número 2.º se queda
con el resto («entregas distintas de las mencionadas en el número anterior» y «el destinatario de los
servicios … establecido en el territorio de aplicación del impuesto»). La tabla, con las dos entradas
booleanas del `scope`:

| `operation_is_an_export_or_a_dispatch_to_another_member_state` | `services_rendered_to_recipients_established_outside_the_application_territory` | `refund_obligor` | Art. |
| :--- | :--- | :--- | :--- |
| `true` | `false` | `PublicTreasury` | 131.1.º, primera mitad |
| `false` | `true` | `PublicTreasury` | 131.1.º, segunda mitad |
| `true` | `true` | `PublicTreasury` | 131.1.º, las dos mitades |
| `false` | `false` | `AcquirerOrRecipient` | 131.2.º |

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Refund_Exported_Delivery:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Refund_Exported_Delivery:
  # Art. 131.1.º: «La Hacienda Pública por las entregas de bienes que sean objeto de exportación
  # o de expedición o transporte a otro Estado miembro».
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals true
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $100.00
  assertion result.refund_obligor = PublicTreasury
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $100.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Refund_Service_Outside_The_Territory:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Refund_Service_Outside_The_Territory:
  # Art. 131.1.º: «y por los servicios … prestados a destinatarios establecidos fuera del
  # territorio de aplicación del Impuesto». Basta este miembro para que reintegre la Hacienda.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals true
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $100.00
  assertion result.refund_obligor = PublicTreasury

#[test]
declaration scope Test_IvaAgricultureCompensation_Refund_Both_Members_Of_Number_One:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Refund_Both_Members_Of_Number_One:
  # Art. 131.1.º: los dos miembros a la vez siguen dando Hacienda Pública, no un tercer obligado.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals true
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals true
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $100.00
  assertion result.refund_obligor = PublicTreasury

#[test]
declaration scope Test_IvaAgricultureCompensation_Refund_Internal_Delivery:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Refund_Internal_Delivery:
  # Art. 131.2.º: «El adquirente de los bienes que sean objeto de entregas distintas de las
  # mencionadas en el número anterior».
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $100.00
  assertion result.refund_obligor = AcquirerOrRecipient
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $100.00
```

## 8. Art. 134: la deducción de la compensación satisfecha y su excepción

El art. 134.uno permite deducir «su importe de las cuotas devengadas … respecto de las cuotas
soportadas deducibles», así que `deductible_compensation` es la compensación satisfecha. El art.
134.dos exceptúa a «los sujetos pasivos a quienes sea aplicable el régimen especial del recargo de
equivalencia **en relación con las adquisiciones de los productos naturales destinados a su
comercialización al amparo de dicho régimen especial**»: la excepción exige **las dos** condiciones, y
por eso hay dos entradas booleanas y no una. Cuando la excepción opera, no se deduce nada: `$0.00` y
`deduction_excluded` a `true`. El art. 134.tres (posesión del recibo) y el RIVA 49 son requisitos
documentales del llamador, no magnitudes del `scope`.

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Ordinary_Case:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Ordinary_Case:
  # Art. 134.uno: sin recargo de equivalencia, se deduce el importe satisfecho entero.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $100.00
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $100.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Excluded_By_Retail_Surcharge:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Excluded_By_Retail_Surcharge:
  # Art. 134.dos: recargo de equivalencia en relación con productos naturales adquiridos para
  # comercializarlos al amparo de ese régimen. No se deduce: 0,00.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals $100.00
  assertion result.deduction_excluded = true
  assertion result.deductible_compensation = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Retail_Surcharge_Without_Resale:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Retail_Surcharge_Without_Resale:
  # Art. 134.dos: estar en el recargo de equivalencia no basta; la excepción exige además que la
  # adquisición sea de productos naturales destinados a su comercialización al amparo del régimen.
  # Aquí el adquirente está en el recargo pero no revende al amparo de él: sí deduce.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $100.00
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $100.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Resale_Without_Retail_Surcharge:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Resale_Without_Retail_Surcharge:
  # Art. 134.dos, la otra mitad de la condición: si el sujeto no está en el recargo de
  # equivalencia, la adquisición para reventa no activa la excepción.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals $100.00
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $100.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Large_Amount_Excluded:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Large_Amount_Excluded:
  # Art. 134.dos: la excepción anula la deducción sea cual sea el importe satisfecho.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals $1,234.56
  assertion result.deduction_excluded = true
  assertion result.deductible_compensation = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Large_Amount_Ordinary:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Large_Amount_Ordinary:
  # Art. 134.uno: fuera de la excepción, el importe se deduce entero y al céntimo.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $1,234.56
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $1,234.56

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Negative_Amount_Excluded:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Negative_Amount_Excluded:
  # Art. 134.dos sobre una compensación de signo negativo: la excepción la deja en 0,00.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals -$100.00
  assertion result.deduction_excluded = true
  assertion result.deductible_compensation = $0.00
```

### 8.1 El umbral `$0` en la deducción del art. 134

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_Zero:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_Zero:
  # Art. 134.uno con compensación satisfecha nula: 0,00 se deduce como 0,00.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $0.00
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $0.00

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_One_Cent:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_One_Cent:
  # Art. 134.uno con 0,01 satisfechos y sin excepción: se deduce el céntimo entero.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals false
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals false
  definition result.compensation_paid equals $0.01
  assertion result.deduction_excluded = false
  assertion result.deductible_compensation = $0.01

#[test]
declaration scope Test_IvaAgricultureCompensation_Deduction_One_Cent_Excluded:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Deduction_One_Cent_Excluded:
  # Art. 134.dos sobre 0,01 satisfechos: la excepción lo anula igual que cualquier importe.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals false
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals $0.01
  assertion result.deduction_excluded = true
  assertion result.deductible_compensation = $0.00
```

### 8.2 Los dos preceptos son independientes

El art. 131 decide **quién** reintegra y el art. 134 **cuánto** se deduce; el texto no hace que uno
condicione al otro. El caso mezcla a propósito el obligado del número 1.º con la excepción del art.
134.dos.

```catala
#[test]
declaration scope Test_IvaAgricultureCompensation_Refund_And_Deduction_Are_Independent:
  output result scope Iva_agriculture_compensation.IvaAgricultureCompensationRefund

scope Test_IvaAgricultureCompensation_Refund_And_Deduction_Are_Independent:
  # Art. 131.1.º con art. 134.dos: reintegra la Hacienda Pública y, a la vez, el sujeto que
  # satisface la compensación no puede deducirla porque está en el recargo de equivalencia.
  definition result.operation_is_an_export_or_a_dispatch_to_another_member_state equals true
  definition result.services_rendered_to_recipients_established_outside_the_application_territory equals false
  definition result.payer_is_under_the_retail_surcharge_regime equals true
  definition result.acquisition_is_of_natural_products_for_resale_under_the_retail_surcharge_regime equals true
  definition result.compensation_paid equals $500.00
  assertion result.refund_obligor = PublicTreasury
  assertion result.deduction_excluded = true
  assertion result.deductible_compensation = $0.00
```

## 9. Lo que este ticket no prueba (y por qué)

1. **No hay escala ni columna «cuota íntegra».** El art. 130.cinco solo asigna un porcentaje a cada
   una de las dos clases de operación; no hay tramos, límites ni cuota acumulada que contrastar con el
   cuadro del BOE, así que la regla del ADR 003 §1.2 —el límite pertenece al tramo inferior y la
   «cuota íntegra» cierra la comprobación— no tiene objeto aquí.
2. **No hay `label` ni `exception` que ordenar.** El art. 131 reparte el reintegro en dos números que
   se excluyen por construcción («las entregas … distintas de las mencionadas en el número anterior») y
   el art. 134.dos es una excepción única sin segunda excepción hermana. Las excepciones a) y b) del
   art. 130.tres y el art. 130.cuatro entran como hecho del llamador, no como excepciones del módulo:
   por eso no se prueba ninguna prelación entre `label`s.
3. **No hay divisor.** Ni el art. 130 ni el art. 131 ni el art. 134 contienen un cociente, un
   prorrateo ni una titularidad; `zero_divisor_fields` está vacío en el backlog y aquí no procede
   evidencia `zero_divisor`. Tampoco hay suelo `$0` en la base (ADR 003 §4.1 solo lo pone en las
   deducciones en cuota y en cada sumando de una deducción): la base negativa se prueba en §6.
4. **El porcentaje aplicable no se selecciona por fecha.** El último párrafo del art. 130.cinco dice
   que se aplica «el vigente en el momento en que nazca el derecho a percibir la compensación», pero el
   `scope` congelado no tiene entrada de fecha ni de tipo vigente: el porcentaje es el de la clase y
   nace con `compensation_right_has_arisen` (nota de redondeo del backlog). Por eso no hay casos con
   fecha en este fichero, y el 12 y el 10,5 por 100 son los de 2026.
5. **El plazo trimestral del RIVA 48 no se prueba.** «los veinte primeros días naturales posteriores a
   cada trimestre natural» y «los treinta primeros días naturales del mes de enero» son plazos de
   presentación de la solicitud de reintegro, y el `scope` congelado no tiene entrada de fecha: queda
   como duda del cierre.
6. **El RIVA 49 no se prueba.** El recibo del art. 16 del Reglamento de facturación y el Libro
   Registro especial son requisitos documentales del llamador, no importes; el art. 134.tres los
   recoge con la misma naturaleza.
