> Module Iva_base_special_rules
> Using Fiscal_types

# W4-IVA-02 — Base imponible: reglas especiales de la contraprestación no dineraria, el precio único, el autoconsumo, la vinculación, las comisiones, el oro y la divisa (art. 79)

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`: `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, líneas 3157 a 3238). El ticket no fija ninguna línea del
RIVA (`sources/liva_37_1992/2026/BOE-A-1992-28925.md`, `BOE-A-1992-28925`, norma `RIVA_1624_1992`),
de modo que no se transcribe texto suyo: las siete reglas especiales que se modelan son las del
cuerpo de la Ley.

Los nueve apartados del art. 79 son siete reglas independientes sobre la base imponible: la
contraprestación no dineraria o parcialmente dineraria (apartado uno), el reparto por valor de
mercado con precio único (apartado dos), el autoconsumo y la transferencia de bienes y de servicios
(apartados tres y cuatro), la vinculación (apartado cinco), las cuatro operaciones de comisión en
nombre propio (apartados seis a nueve), el oro de inversión aportado por el destinatario (apartado
diez) y la contraprestación en divisa (apartado once). El apartado doce no añade una regla propia:
remite al artículo anterior. Cada `scope` publica la base de su regla y el llamador elige cuál
invoca.

Decisiones de modelado que la letra de los apartados no cierra y que se aplican aquí:

1. **El apartado doce se cumple fuera de las siete reglas especiales** (ADR 014 §9). El apartado doce
   manda incluir o excluir en estas bases «los gastos o componentes comprendidos, respectivamente, en
   los apartados dos y tres del artículo anterior». Cada `scope` recibe la contraprestación ya
   ajustada con el módulo del art. 78 (`Iva_base_modification` e `Iva_taxable_base`) y aquí no se
   repiten las siete partidas del art. 78, que multiplicarían por ocho el contrato de entrada.
2. **Las tres reglas del apartado uno se encadenan como excepciones.** El párrafo segundo fija la
   base que rige mientras no se acredite el importe acordado; el párrafo primero es su excepción
   cuando ese importe se acredita —es el «lo contrario» del «salvo que se acredite lo contrario»—;
   y el párrafo tercero, que empieza «No obstante», suma la parte no dineraria y la dineraria. La
   acreditación es un hecho del llamador y el módulo no valora la prueba.
3. **Apartado uno, párrafo tercero: la parte dineraria tiene que ser positiva** (ADR 022, duda del
   mismo lote sobre el art. 79.uno). La regla presupone que «la contraprestación consistiera
   parcialmente en dinero»: con parte dineraria nula la contraprestación es enteramente no dineraria
   y mandan el párrafo primero o los apartados tres y cuatro.
4. **Apartado dos: `split_applies` es la aplicabilidad del reparto, no la calculabilidad del
   cociente** (ADR 022 §1.1). El único límite que el precepto pone al reparto del párrafo primero es
   la accesoriedad del párrafo segundo, así que la salida es la negación de
   `is_accessory_prestation_of_a_principal_operation`. La condición «por precio único se entreguen
   bienes o se presten servicios de diversa naturaleza» no la declara el booleano: la afirma el
   llamador al invocar el `scope`.
5. **Apartado dos con la suma de valores de mercado en $0.00** (ADR 022 §1.2): el reparto sigue
   rigiendo, las dos bases son $0.00 y el módulo no reparte el precio único por otra vía —ni por
   mitades, ni a la parte con más valor de mercado, ni como base residual—, porque ninguna de esas
   tres reglas está en el BOE y elegir una sería inventar una cifra. Con un precio único positivo y
   un valor de mercado total nulo la operación es económicamente incoherente, así que ese dato es un
   error del llamador que el módulo no corrige (ADR 003 §4.4). Cuando la accesoriedad excluye el
   reparto, las dos bases son también $0.00 y el precio se grava con la operación principal
   (ADR 022 §1.3).
6. **Apartado dos: una sola conversión y proporción acotada.** La proporción se compone en `decimal`
   —cociente del valor de mercado de cada parte entre la suma de los dos, acotado en `[0, 1]`
   (ADR 003 §3.e.2)— y se aplica una sola vez al precio único, con el único redondeo al céntimo
   (ADR 003 §3.c.1).
7. **Apartados tres y cuatro: una enumeración de cuatro clases.** Las reglas 1.ª a 3.ª comparten la
   misma magnitud de salida —la base del autoconsumo y de la transferencia de bienes— y el apartado
   cuatro añade el autoconsumo de servicios, así que la clase la declara el llamador y el módulo
   aplica la magnitud que cada regla le asigna. La regla 2.ª suma al coste de los bienes y servicios
   utilizados «los gastos de personal efectuados con la misma finalidad»; el apartado cuatro suma al
   coste de prestación «la amortización de los bienes cedidos».
8. **Apartado cinco: la regla del valor normal de mercado exige la vinculación y uno de los tres
   requisitos.** `market_value_rule_applies` publica su concurrencia para que el Oracle pruebe cada
   letra por separado. Las dos negaciones de las letras a) y b) —«no tenga derecho a deducir
   totalmente el impuesto» y «una operación que no genere el derecho a la deducción»— son literales
   del precepto y no condiciones añadidas para silenciar un `Conflict` (AGENTS.md §1.2).
9. **Apartado cinco: el «valor normal de mercado» es un dato del llamador.** Los párrafos finales lo
   definen por remisión a lo que pagaría un destinatario en la misma fase de comercialización a un
   proveedor independiente y, en su defecto, al precio de adquisición o a la totalidad de los costes,
   y remiten además al art. 16 del texto refundido de la Ley del Impuesto sobre Sociedades, que no
   está fijado en `sources/`. Entra como `normal_market_value` (ADR 003 §4.2 y ADR 014, tabla de
   fuentes no disponibles).
10. **Apartados seis a nueve: una enumeración con el signo de la comisión.** Las cuatro reglas son la
    misma operación con el importe de la comisión restado (apartados seis y ocho) o sumado (apartados
    siete y nueve), y el comisionista actúa en todas en nombre propio, que es el ámbito del precepto.
11. **Apartados diez y once: el oro y la divisa.** En el oro se añade al importe total de la
    contraprestación el valor de mercado del oro aportado, que el llamador determina «en la fecha de
    devengo»; la exención del art. 140 bis.uno.1.º que cita el precepto entra como hecho de entrada y
    no se modela. En la divisa, la conversión es un solo producto compuesto en `decimal` y convertido
    a `money` una sola vez (ADR 003 §3.c.1).
12. **Ninguna base se acota en `$0`** (ADR 003 §4.1 y ADR 023 §2.2). El art. 79 no contiene ninguna
    cláusula de no negatividad y una base conserva su signo: una contraprestación o un valor de
    mercado negativos son datos fuera del dominio del llamador y el signo se ve. El suelo de `$0` que
    el ADR 003 §4.1 reserva a las deducciones en cuota no alcanza a ninguna salida de este módulo,
    que publica bases.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_nucleo.json`, ticket
`W4-IVA-02`, huella `4e8e260718ea225904cd0a8c808b252b270d1453d3ccd765cbd1bddacc460189`, la de la
recongelación del ADR 022). Se pega completa y sin cambios:

```catala-metadata
declaration scope IvaNonMonetaryConsideration:
  # Art. 79.uno: contraprestación no dineraria o parcialmente dineraria.
  input agreed_amount_in_money content money
  input value_by_self_consumption_rules content money
  input monetary_part_amount content money
  input agreed_amount_is_accredited content boolean
  internal partial_monetary_total content money
  output taxable_base content money

declaration scope IvaMixedOperationSplit:
  # Art. 79.dos: varios bienes o servicios con precio único, en proporción al
  # valor de mercado de cada uno.
  # `split_applies` dice si el reparto del párrafo primero rige para la
  # operación, es decir, si el párrafo segundo no lo excluye por accesoriedad: es
  # un predicado legal y no informa de si el cociente es calculable (ADR 022 §1).
  # Con la suma de valores de mercado en $0.00 el reparto rige igualmente y las
  # dos bases son $0.00; con un precio único positivo ese dato es error del
  # llamador (ADR 003 §4.4). Si la accesoriedad excluye el reparto, las dos bases
  # son también $0.00 y el precio se grava con la operación principal.
  input single_price_amount content money
  input goods_market_value content money
  input services_market_value content money
  input is_accessory_prestation_of_a_principal_operation content boolean
  internal market_value_total content money
  internal goods_share content decimal
  internal services_share content decimal
  output split_applies content boolean
  output goods_taxable_base content money
  output services_taxable_base content money

declaration enumeration IvaSelfConsumptionClass:
  # Art. 79.tres, reglas 1.ª a 3.ª, y art. 79.cuatro.
  -- GoodsDeliveredInTheSameStateAsAcquired
  -- GoodsTransformedByTheTaxpayer
  -- GoodsWhoseValueHasAltered
  -- Services

declaration scope IvaSelfConsumptionBase:
  # Art. 79.tres y 79.cuatro: base imponible del autoconsumo y de la
  # transferencia de bienes.
  input self_consumption_class content IvaSelfConsumptionClass
  input acquisition_base_amount content money
  input cost_of_goods_and_services_used content money
  input personnel_expenses_amount content money
  input value_at_delivery content money
  input service_provision_cost content money
  input assigned_assets_depreciation_amount content money
  internal transformation_cost content money
  output taxable_base content money

declaration scope IvaLinkedPartyBase:
  # Art. 79.cinco: valor normal de mercado cuando existe vinculación.
  input parties_are_linked content boolean
  input stipulated_consideration content money
  input normal_market_value content money
  input recipient_has_total_deduction_right content boolean
  input taxpayer_applies_prorrata content boolean
  input operation_generates_right_to_deduction content boolean
  internal stipulated_below_market_value content boolean
  internal stipulated_above_market_value content boolean
  internal valuation_rule_condition_met content boolean
  output market_value_rule_applies content boolean
  output taxable_base content money

declaration enumeration IvaCommissionOperationClass:
  # Art. 79.seis a 79.nueve: operaciones de comisión en nombre propio.
  -- GoodsFromPrincipalToCommissionAgent
  -- GoodsFromCommissionAgentToPrincipal
  -- ServiceRenderedForThirdParty
  -- ServiceAcquiredForThirdParty

declaration scope IvaCommissionBase:
  # Art. 79.seis a 79.nueve: base imponible de las operaciones del comitente y
  # del comisionista que actúa en nombre propio.
  input commission_operation_class content IvaCommissionOperationClass
  input consideration_agreed_by_commission_agent content money
  input commission_amount content money
  output taxable_base content money

declaration scope IvaInvestmentGoldSuppliedBase:
  # Art. 79.diez: oro de inversión aportado por el destinatario cuya adquisición
  # o importación estuvo exenta.
  input consideration_amount content money
  input investment_gold_market_value_at_accrual content money
  input operation_uses_investment_gold_supplied_by_recipient content boolean
  input recipient_gold_acquisition_was_exempt content boolean
  output taxable_base content money

declaration scope IvaForeignCurrencyBase:
  # Art. 79.once: contraprestación fijada en moneda distinta de la española.
  input consideration_in_foreign_currency content money
  input bank_of_spain_selling_rate_at_accrual content decimal
  output taxable_base content money
```

## Artículo 79. Base imponible. Reglas especiales

###### Artículo 79. Base imponible. Reglas especiales.

### Uno. Contraprestación no dineraria y parcialmente dineraria

Uno. En las operaciones cuya contraprestación no consista en dinero se considerará como base imponible el importe, expresado en dinero, que se hubiera acordado entre las partes.

Salvo que se acredite lo contrario, la base imponible coincidirá con los importes que resulten de aplicar las reglas previstas en los apartados tres y cuatro siguientes.

No obstante, si la contraprestación consistiera parcialmente en dinero, se considerará base imponible el resultado de añadir al importe, expresado en dinero, acordado entre las partes, por la parte no dineraria de la contraprestación, el importe de la parte dineraria de la misma, siempre que dicho resultado fuere superior al determinado por aplicación de lo dispuesto en los párrafos anteriores.

La base del apartado uno es una cadena de tres reglas y el módulo la publica con las tres
excepciones encadenadas (nota 2): el importe acreditado acordado entre las partes, el importe que
resulta de las reglas de los apartados tres y cuatro cuando no se acredita, y la suma de las dos
partes cuando la contraprestación es parcialmente dineraria y su resultado supera el de los párrafos
anteriores.

```catala
scope IvaNonMonetaryConsideration:
  # Contrato del llamador (art. 79.uno, párrafo primero): «el importe, expresado en dinero, que se
  # hubiera acordado entre las partes».
  # -- agreed_amount_in_money: importe acordado entre las partes para la parte no dineraria.
  # Contrato del llamador (art. 79.uno, párrafo segundo): «los importes que resulten de aplicar las
  # reglas previstas en los apartados tres y cuatro siguientes».
  # -- value_by_self_consumption_rules: importe de las reglas 1.ª a 3.ª del apartado tres y del
  #    apartado cuatro de este artículo.
  # Contrato del llamador (art. 79.uno, párrafo tercero): «el importe de la parte dineraria de la
  # misma».
  # -- monetary_part_amount: parte dineraria de la contraprestación.
  # Contrato del llamador (art. 79.uno, párrafo segundo): «Salvo que se acredite lo contrario».
  # -- agreed_amount_is_accredited: el importe acordado entre las partes está acreditado.

  # Art. 79.uno, párrafo tercero: «el resultado de añadir al importe [...] el importe de la parte
  # dineraria de la misma». Es una suma de dos importes legales (ADR 003 §3.b), sin redondeo.
  definition partial_monetary_total equals
    agreed_amount_in_money + monetary_part_amount

  # Art. 79.uno, párrafo segundo: «Salvo que se acredite lo contrario, la base imponible coincidirá
  # con los importes que resulten de aplicar las reglas previstas en los apartados tres y cuatro
  # siguientes». Es la base que rige mientras no se acredite el importe acordado (nota 2).
  label self_consumption_rules_art_79_uno_paragraph_two
  definition taxable_base equals value_by_self_consumption_rules

  # Art. 79.uno, párrafo primero: la base es «el importe, expresado en dinero, que se hubiera
  # acordado entre las partes», que es el «lo contrario» del párrafo segundo y, por tanto, su
  # excepción cuando se acredita. La cadena pone el supuesto del precepto en positivo, sin ninguna
  # condición negativa que silencie un `Conflict` (AGENTS.md §1.2).
  label non_monetary_agreed_amount_art_79_uno_paragraph_one
  exception self_consumption_rules_art_79_uno_paragraph_two
  definition taxable_base
  under condition agreed_amount_is_accredited
  consequence equals agreed_amount_in_money

  # Art. 79.uno, párrafo tercero: «No obstante, si la contraprestación consistiera parcialmente en
  # dinero, se considerará base imponible el resultado de añadir [...] el importe de la parte
  # dineraria de la misma, siempre que dicho resultado fuere superior al determinado por aplicación
  # de lo dispuesto en los párrafos anteriores». La parte dineraria tiene que ser positiva (nota 3,
  # ADR 022) y el resultado se compara con el de los dos párrafos que la excepción desplaza.
  label partial_monetary_consideration_art_79_uno_paragraph_three
  exception non_monetary_agreed_amount_art_79_uno_paragraph_one
  definition taxable_base
  under condition
    (monetary_part_amount > $0)
      and (partial_monetary_total
             > (if agreed_amount_is_accredited then agreed_amount_in_money
                else value_by_self_consumption_rules))
  consequence equals partial_monetary_total
```

### Dos. Precio único y reparto en proporción al valor de mercado

Dos. Cuando en una misma operación y por precio único se entreguen bienes o se presten servicios de diversa naturaleza, incluso en los supuestos de transmisión de la totalidad o parte de un patrimonio empresarial, la base imponible correspondiente a cada uno de ellos se determinará en proporción al valor de mercado de los bienes entregados o de los servicios prestados.

Lo dispuesto en el párrafo anterior no se aplicará cuando dichos bienes o servicios constituyan el objeto de prestaciones accesorias de otra principal sujeta al impuesto.

El reparto del párrafo primero rige salvo que el párrafo segundo lo excluya porque los bienes o los
servicios sean accesorios de otra operación principal sujeta al impuesto (nota 4). El módulo publica
esa aplicabilidad en `split_applies` y, con ella, la base de cada parte.

```catala
scope IvaMixedOperationSplit:
  # Contrato del llamador (art. 79.dos, párrafo primero): «por precio único se entreguen bienes o se
  # presten servicios de diversa naturaleza».
  # -- single_price_amount: precio único de la operación.
  # Contrato del llamador (art. 79.dos, párrafo primero): «el valor de mercado de los bienes
  # entregados».
  # -- goods_market_value: valor de mercado de los bienes entregados.
  # Contrato del llamador (art. 79.dos, párrafo primero): «el valor de mercado [...] de los
  # servicios prestados».
  # -- services_market_value: valor de mercado de los servicios prestados.
  # Contrato del llamador (art. 79.dos, párrafo segundo): «cuando dichos bienes o servicios
  # constituyan el objeto de prestaciones accesorias de otra principal sujeta al impuesto».
  # -- is_accessory_prestation_of_a_principal_operation: la operación es accesoria de otra
  #    principal sujeta al impuesto.

  # Art. 79.dos, párrafo segundo con el párrafo primero: el reparto rige salvo la accesoriedad
  # (nota 4 y ADR 022 §1.1). No depende de si el cociente es calculable.
  definition split_applies equals
    not (is_accessory_prestation_of_a_principal_operation)

  # Art. 79.dos, párrafo primero: la suma de los dos valores de mercado es el denominador de la
  # proporción. Es una suma de dos importes legales (ADR 003 §3.b) y conserva su signo (nota 12).
  definition market_value_total equals
    goods_market_value + services_market_value

  # Art. 79.dos, párrafo primero: la proporción del valor de mercado de los bienes, acotada en
  # `[0, 1]` (ADR 003 §3.e.2). Con la suma en `$0.00` no hay cociente que calcular y la proporción
  # queda en `0.0`: el reparto sigue rigiendo y las bases salen del literal `$0.00` (nota 5 y
  # ADR 022 §1.2).
  definition goods_share equals
    if market_value_total <= $0 then 0.0
    else
      Decimal.max of
        (0.0, Decimal.min of
                (1.0, (decimal of goods_market_value) / (decimal of market_value_total)))

  definition services_share equals
    if market_value_total <= $0 then 0.0
    else
      Decimal.max of
        (0.0, Decimal.min of
                (1.0, (decimal of services_market_value) / (decimal of market_value_total)))

  # Art. 79.dos, párrafo primero: la base de cada bien o servicio es su proporción del precio
  # único, con un solo producto sobre `money` (nota 6 y ADR 003 §3.c.1). Cuando la accesoriedad del
  # párrafo segundo excluye el reparto, las dos bases son `$0.00` y el precio se grava con la
  # operación principal; cuando la suma de valores de mercado es `$0.00` tampoco hay producto y las
  # dos bases son el literal `$0.00` (notas 5 y 6).
  definition goods_taxable_base equals
    if split_applies and market_value_total > $0 then
      $1.00 * ((decimal of single_price_amount) * goods_share)
    else $0.00

  definition services_taxable_base equals
    if split_applies and market_value_total > $0 then
      $1.00 * ((decimal of single_price_amount) * services_share)
    else $0.00
```

### Tres y cuatro. Autoconsumo y transferencia de bienes

Tres. En los supuestos de autoconsumo y de transferencia de bienes, comprendidos en el artículo 9, números 1.º y 3.º, de esta Ley, serán de aplicación las siguientes reglas para la determinación de la base imponible:

1.ª Si los bienes fuesen entregados en el mismo estado en que fueron adquiridos sin haber sido sometidos a proceso alguno de fabricación, elaboración o transformación por el propio sujeto pasivo, o por su cuenta, la base imponible será la que se hubiese fijado en la operación por la que se adquirieron dichos bienes.

Tratándose de bienes importados, la base imponible será la que hubiera prevalecido para la liquidación del impuesto a la importación de los mismos.

2.ª Si los bienes entregados se hubiesen sometido a procesos de elaboración o transformación por el transmitente o por su cuenta, la base imponible será el coste de los bienes o servicios utilizados por el sujeto pasivo para la obtención de dichos bienes, incluidos los gastos de personal efectuados con la misma finalidad.

3.ª No obstante, si el valor de los bienes entregados hubiese experimentado alteraciones como consecuencia de su utilización, deterioro, obsolescencia, envilecimiento, revalorización o cualquier otra causa, se considerará como base imponible el valor de los bienes en el momento en que se efectúe la entrega.

A los efectos de lo dispuesto en la regla 3.ª precedente, se presumirá que ha tenido lugar un deterioro total cuando las operaciones a que se refiere el presente apartado Tres tengan por objeto bienes adquiridos por entidades sin fines lucrativos definidas de acuerdo con lo dispuesto en el artículo 2 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que se destinen por las mismas a los fines de interés general que desarrollen de acuerdo con lo dispuesto por el artículo 3, apartado 1.º, de dicha Ley.

Cuatro. En los casos de autoconsumo de servicios, se considerará como base imponible el coste de prestación de los servicios incluida, en su caso, la amortización de los bienes cedidos.

Las tres reglas del apartado tres y el supuesto del apartado cuatro comparten la misma salida, la
base del autoconsumo, así que entran como una enumeración de cuatro clases (nota 7): la base de la
operación de adquisición, el coste de los bienes y servicios utilizados con los gastos de personal,
el valor de los bienes en el momento de la entrega y el coste de prestación de los servicios con la
amortización de los bienes cedidos.

```catala
scope IvaSelfConsumptionBase:
  # Contrato del llamador (art. 79.tres, reglas 1.ª a 3.ª, y art. 79.cuatro): la regla aplicable al
  # autoconsumo o a la transferencia de bienes.
  # -- self_consumption_class: clase del autoconsumo.
  # Contrato del llamador (art. 79.tres, regla 1.ª): «la base imponible será la que se hubiese fijado
  # en la operación por la que se adquirieron dichos bienes», que para los importados es la que
  # hubiera prevalecido en el impuesto a la importación.
  # -- acquisition_base_amount: base de la operación de adquisición.
  # Contrato del llamador (art. 79.tres, regla 2.ª): «el coste de los bienes o servicios utilizados
  # por el sujeto pasivo para la obtención de dichos bienes».
  # -- cost_of_goods_and_services_used: coste de los bienes y servicios empleados.
  # Contrato del llamador (art. 79.tres, regla 2.ª): «incluidos los gastos de personal efectuados
  # con la misma finalidad».
  # -- personnel_expenses_amount: gastos de personal efectuados con la misma finalidad.
  # Contrato del llamador (art. 79.tres, regla 3.ª): «el valor de los bienes en el momento en que se
  # efectúe la entrega».
  # -- value_at_delivery: valor de los bienes en el momento de la entrega.
  # Contrato del llamador (art. 79.cuatro): «el coste de prestación de los servicios».
  # -- service_provision_cost: coste de prestación de los servicios.
  # Contrato del llamador (art. 79.cuatro): «incluida, en su caso, la amortización de los bienes
  # cedidos».
  # -- assigned_assets_depreciation_amount: amortización de los bienes cedidos.

  # Art. 79.tres, regla 2.ª: el coste de «los bienes o servicios utilizados por el sujeto pasivo
  # para la obtención de dichos bienes, incluidos los gastos de personal efectuados con la misma
  # finalidad». Es una suma de dos importes legales y no se acota en `$0` (nota 12).
  definition transformation_cost equals
    cost_of_goods_and_services_used + personnel_expenses_amount

  # Art. 79.tres y 79.cuatro: la base es la magnitud que cada regla asigna a su clase. La regla 3.ª
  # desplaza a las dos anteriores cuando el valor de los bienes ha experimentado alteraciones por su
  # utilización, deterioro, obsolescencia, envilecimiento, revalorización o cualquier otra causa, y
  # el llamador la declara con su clase; el apartado cuatro añade la amortización de los bienes
  # cedidos al coste de prestación (nota 7).
  definition taxable_base equals
    match self_consumption_class with pattern
    -- GoodsDeliveredInTheSameStateAsAcquired: acquisition_base_amount
    -- GoodsTransformedByTheTaxpayer: transformation_cost
    -- GoodsWhoseValueHasAltered: value_at_delivery
    -- Services: service_provision_cost + assigned_assets_depreciation_amount
```

### Cinco. Vinculación entre las partes

Cinco. Cuando exista vinculación entre las partes que intervengan en una operación, su base imponible será su valor normal de mercado.

La vinculación podrá probarse por cualquiera de los medios admitidos en derecho. Se considerará que existe vinculación en los siguientes supuestos:

a) En el caso de que una de las partes intervinientes sea un sujeto pasivo del Impuesto sobre Sociedades o un contribuyente del Impuesto sobre la Renta de las Personas Físicas o del Impuesto sobre la Renta de No Residentes, cuando así se deduzca de las normas reguladoras de dichos Impuestos que sean de aplicación.

b) En las operaciones realizadas entre los sujetos pasivos y las personas ligadas a ellos por relaciones de carácter laboral o administrativo.

c) En las operaciones realizadas entre el sujeto pasivo y su cónyuge o sus parientes consanguíneos hasta el tercer grado inclusive.

d) En las operaciones realizadas entre una entidad sin fines lucrativos a las que se refiere el artículo 2 de la Ley 49/2002, de 23 de diciembre, sobre Régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo y sus fundadores, asociados, patronos, representantes estatutarios, miembros de los órganos de gobierno, los cónyuges o parientes hasta el tercer grado inclusive de cualquiera de ellos.

e) En las operaciones realizadas entre una entidad que sea empresario o profesional y cualquiera de sus socios, asociados, miembros o partícipes.

Esta regla de valoración únicamente será aplicable cuando se cumplan los siguientes requisitos:

a) Que el destinatario de la operación no tenga derecho a deducir totalmente el impuesto correspondiente a la misma y la contraprestación pactada sea inferior a la que correspondería en condiciones de libre competencia.

b) Cuando el empresario profesional que realice la entrega de bienes o prestación de servicios determine sus deducciones aplicando la regla de prorrata y, tratándose de una operación que no genere el derecho a la deducción, la contraprestación pactada sea inferior al valor normal de mercado.

c) Cuando el empresario o profesional que realice la entrega de bienes o prestación de servicios determine sus deducciones aplicando la regla de prorrata y, tratándose de una operación que genere el derecho a la deducción, la contraprestación pactada sea superior al valor normal de mercado.

A los efectos de esta Ley, se entenderá por valor normal de mercado aquel que, para adquirir los bienes o servicios en cuestión en ese mismo momento, un destinatario, en la misma fase de comercialización en la que se efectúe la entrega de bienes o prestación de servicios, debería pagar en el territorio de aplicación del Impuesto en condiciones de libre competencia a un proveedor independiente.

Cuando no exista entrega de bienes o prestación de servicios comparable, se entenderá por valor de mercado:

a) Con respecto a las entregas de bienes, un importe igual o superior al precio de adquisición de dichos bienes o bienes similares o, a falta de precio de compra, a su precio de coste, determinado en el momento de su entrega.

b) Con respecto a las prestaciones de servicios, la totalidad de los costes que su prestación le suponga al empresario o profesional.

A efectos de los dos párrafos anteriores, será de aplicación, en cuanto proceda, lo dispuesto en el artículo 16 del texto refundido de la Ley del Impuesto sobre Sociedades, aprobado por el Real Decreto Legislativo 4/2004, de 5 de marzo.

La regla de valoración del párrafo primero no es automática: el párrafo penúltimo la condiciona a
que concurra, además de la vinculación, uno de los tres requisitos de las letras a), b) y c). El
módulo publica la concurrencia en `market_value_rule_applies` para que cada letra se pueda probar por
separado (nota 8) y el «valor normal de mercado» entra como dato del llamador (nota 9).

```catala
scope IvaLinkedPartyBase:
  # Contrato del llamador (art. 79.cinco, párrafos primero y segundo): «Cuando exista vinculación
  # entre las partes que intervengan en una operación».
  # -- parties_are_linked: existe vinculación de las letras a) a e) o probada por cualquier medio
  #    admitido en derecho.
  # Contrato del llamador (art. 78 con el art. 79.doce): la contraprestación pactada en la operación,
  # ya ajustada en los términos de los apartados dos y tres del artículo anterior (nota 1).
  # -- stipulated_consideration: contraprestación pactada entre las partes.
  # Contrato del llamador (art. 79.cinco, párrafos finales): «el valor normal de mercado».
  # -- normal_market_value: valor normal de mercado de la operación (nota 9).
  # Contrato del llamador (art. 79.cinco, letra a): «Que el destinatario de la operación no tenga
  # derecho a deducir totalmente el impuesto correspondiente a la misma».
  # -- recipient_has_total_deduction_right: el destinatario deduce totalmente el impuesto.
  # Contrato del llamador (art. 79.cinco, letras b) y c)): «el empresario profesional [...] determine
  # sus deducciones aplicando la regla de prorrata».
  # -- taxpayer_applies_prorrata: el sujeto pasivo deduce aplicando la regla de prorrata.
  # Contrato del llamador (art. 79.cinco, letras b) y c)): si la operación genera el derecho a la
  # deducción.
  # -- operation_generates_right_to_deduction: la operación genera derecho a deducir.

  # Art. 79.cinco, letras a) a c): las dos comparaciones de la contraprestación pactada con el valor
  # normal de mercado. Son comparaciones de importes legales en `money` (ADR 003 §3.b).
  definition stipulated_below_market_value equals
    stipulated_consideration < normal_market_value

  definition stipulated_above_market_value equals
    stipulated_consideration > normal_market_value

  # Art. 79.cinco, letra a): destinatario sin derecho a deducir totalmente el impuesto y
  # contraprestación inferior a la que correspondería en condiciones de libre competencia.
  # Letra b): prorrata, operación que no genera el derecho a la deducción y contraprestación inferior
  # al valor normal de mercado.
  # Letra c): prorrata, operación que genera el derecho a la deducción y contraprestación superior al
  # valor normal de mercado. Las tres letras son alternativas del mismo requisito (nota 8).
  definition valuation_rule_condition_met equals
    (not (recipient_has_total_deduction_right) and stipulated_below_market_value)
      or (taxpayer_applies_prorrata
            and not (operation_generates_right_to_deduction)
            and stipulated_below_market_value)
      or (taxpayer_applies_prorrata
            and operation_generates_right_to_deduction
            and stipulated_above_market_value)

  # Art. 79.cinco, párrafo penúltimo: «Esta regla de valoración únicamente será aplicable cuando se
  # cumplan los siguientes requisitos», además de la vinculación del párrafo primero.
  definition market_value_rule_applies equals
    parties_are_linked and valuation_rule_condition_met

  # El art. 78 y el art. 79.doce son la regla general: sin vinculación, o con vinculación pero sin
  # ninguno de los tres requisitos, la base es la contraprestación pactada.
  label ordinary_consideration_rule_art_78
  definition taxable_base equals stipulated_consideration

  # Art. 79.cinco, párrafo primero: «su base imponible será su valor normal de mercado», como
  # excepción de la regla general y no como condición negativa de ella (AGENTS.md §1.2).
  label linked_party_market_value_rule_art_79_cinco
  exception ordinary_consideration_rule_art_78
  definition taxable_base
  under condition market_value_rule_applies
  consequence equals normal_market_value
```

### Seis a nueve. Operaciones de comisión en nombre propio

Seis. En las transmisiones de bienes del comitente al comisionista en virtud de contratos de comisión de venta en los que el comisionista actúe en nombre propio, la base imponible estará constituida por la contraprestación convenida por el comisionista menos el importe de la comisión.

Siete. En las transmisiones de bienes del comisionista al comitente, en virtud de contratos de comisión de compra en los que el comisionista haya actuado en nombre propio, la base imponible estará constituida por la contraprestación convenida por el comisionista más el importe de la comisión.

Ocho. En las prestaciones de servicios realizadas por cuenta de tercero, cuando quien presta los servicios actúe en nombre propio, la base imponible de la operación realizada entre el comitente y el comisionista estará constituida por la contraprestación del servicio concertada por el comisionista menos el importe de la comisión.

Nueve. En las adquisiciones de servicios realizadas por cuenta de terceros, cuando quien adquiera los servicios actúe en nombre propio, la base imponible de la operación realizada entre el comisionista y el comitente estará constituida por la contraprestación del servicio convenida por el comisionista más el importe de la comisión.

Las cuatro reglas son la misma operación con el importe de la comisión restado de la contraprestación
del comisionista (apartados seis y ocho) o sumado a ella (apartados siete y nueve), así que entran
como una enumeración (nota 10).

```catala
scope IvaCommissionBase:
  # Contrato del llamador (art. 79.seis a 79.nueve): la clase de operación de comisión, en la que el
  # comisionista actúa siempre en nombre propio.
  # -- commission_operation_class: operación de comisión del precepto.
  # Contrato del llamador (art. 79.seis a 79.nueve): «la contraprestación convenida por el
  # comisionista».
  # -- consideration_agreed_by_commission_agent: contraprestación convenida por el comisionista.
  # Contrato del llamador (art. 79.seis a 79.nueve): «el importe de la comisión».
  # -- commission_amount: importe de la comisión.

  # Art. 79.seis: del comitente al comisionista en la comisión de venta, la base es la
  # contraprestación convenida por el comisionista menos la comisión.
  # Art. 79.siete: del comisionista al comitente en la comisión de compra, más la comisión.
  # Art. 79.ocho: servicios prestados por cuenta de tercero, menos la comisión.
  # Art. 79.nueve: servicios adquiridos por cuenta de tercero, más la comisión.
  # Las cuatro son sumas y restas de importes legales en `money` y la base conserva su signo
  # (nota 12).
  definition taxable_base equals
    match commission_operation_class with pattern
    -- GoodsFromPrincipalToCommissionAgent:
         consideration_agreed_by_commission_agent - commission_amount
    -- GoodsFromCommissionAgentToPrincipal:
         consideration_agreed_by_commission_agent + commission_amount
    -- ServiceRenderedForThirdParty:
         consideration_agreed_by_commission_agent - commission_amount
    -- ServiceAcquiredForThirdParty:
         consideration_agreed_by_commission_agent + commission_amount
```

### Diez. Oro de inversión aportado por el destinatario

Diez. En las entregas de bienes o prestaciones de servicios que no tengan por objeto o resultado oro de inversión y en las que se emplee oro aportado por el destinatario de la operación cuya adquisición o importación hubiese estado exenta por aplicación de la exención prevista en el apartado uno, número 1.º del artículo 140 bis de esta Ley o de su equivalente en la legislación de otro Estado miembro de la Comunidad, la base imponible resultará de añadir al importe total de la contraprestación, el valor de mercado de dicho oro, determinado en la fecha de devengo del Impuesto.

El apartado diez suma al importe total de la contraprestación el valor de mercado del oro aportado
por el destinatario cuando su adquisición o importación estuvo exenta por la exención del
art. 140 bis.uno.1.º (nota 11). Las dos condiciones del precepto son hechos del llamador y el módulo
publica la suma aditada o la contraprestación sola.

```catala
scope IvaInvestmentGoldSuppliedBase:
  # Contrato del llamador (art. 79.diez): «el importe total de la contraprestación».
  # -- consideration_amount: importe total de la contraprestación.
  # Contrato del llamador (art. 79.diez): «el valor de mercado de dicho oro, determinado en la fecha
  # de devengo del Impuesto».
  # -- investment_gold_market_value_at_accrual: valor de mercado del oro en la fecha de devengo.
  # Contrato del llamador (art. 79.diez): «en las que se emplee oro aportado por el destinatario de
  # la operación».
  # -- operation_uses_investment_gold_supplied_by_recipient: se emplea ese oro.
  # Contrato del llamador (art. 79.diez con el art. 140 bis.uno.1.º): «cuya adquisición o importación
  # hubiese estado exenta».
  # -- recipient_gold_acquisition_was_exempt: la adquisición o importación del oro estuvo exenta.

  # Art. 79.diez: la contraprestación del art. 78 es la regla general (nota 11).
  label ordinary_consideration_rule_art_78
  definition taxable_base equals consideration_amount

  # Art. 79.diez: «la base imponible resultará de añadir al importe total de la contraprestación, el
  # valor de mercado de dicho oro», como excepción de la regla general y no como condición negativa
  # de ella (AGENTS.md §1.2).
  label investment_gold_rule_art_79_diez
  exception ordinary_consideration_rule_art_78
  definition taxable_base
  under condition
    operation_uses_investment_gold_supplied_by_recipient
      and recipient_gold_acquisition_was_exempt
  consequence equals consideration_amount + investment_gold_market_value_at_accrual
```

### Once. Contraprestación fijada en divisa

Once. En las operaciones cuya contraprestación se hubiese fijado en moneda o divisa distintas de las españolas, se aplicará el tipo de cambio vendedor, fijado por el Banco de España, que esté vigente en el momento del devengo.

La conversión al tipo vendedor del Banco de España es un solo producto compuesto en `decimal` y
convertido a `money` una sola vez (nota 11 y ADR 003 §3.c.1). El tipo lo aporta el llamador porque
`sources/` no fija ninguna serie de cambios.

```catala
scope IvaForeignCurrencyBase:
  # Contrato del llamador (art. 79.once): «las operaciones cuya contraprestación se hubiese fijado en
  # moneda o divisa distintas de las españolas».
  # -- consideration_in_foreign_currency: contraprestación fijada en la divisa extranjera.
  # Contrato del llamador (art. 79.once): «el tipo de cambio vendedor, fijado por el Banco de España,
  # que esté vigente en el momento del devengo».
  # -- bank_of_spain_selling_rate_at_accrual: tipo vendedor del Banco de España en el devengo.

  # Art. 79.once: un solo producto compuesto en `decimal` y convertido a `money` una vez (nota 11 y
  # ADR 003 §3.c.1). La base conserva su signo (nota 12).
  definition taxable_base equals
    $1.00 * ((decimal of consideration_in_foreign_currency)
                * bank_of_spain_selling_rate_at_accrual)
```

### Doce. Remisión a los apartados dos y tres del artículo anterior

Doce. En la base imponible de las operaciones a que se refieren los apartados anteriores, en cuanto proceda, deberán incluirse o excluirse los gastos o componentes comprendidos, respectivamente, en los apartados dos y tres del artículo anterior.

El apartado doce no añade una regla propia de base imponible: manda incluir o excluir en estas bases
los gastos y componentes de los apartados dos y tres del art. 78. Cada `scope` recibe la
contraprestación ya ajustada con el módulo del art. 78 y aquí no se repiten sus siete partidas
(nota 1 y ADR 014 §9).

    > <small>Se modifica el apartado 3.3ª por la disposición final 3.1 de la Ley 7/2022, de 8 de abril. [Ref. BOE-A-2022-5809#df-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-5809)</small>

    > <small>Se modifica el apartado 1 por el art. 1.17 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

    > <small>Se modifica el apartado 5 por el art. 3.2 de la Ley 36/2006, de 29 de noviembre. [Ref. BOE-A-2006-20843](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-20843).</small>

    > <small>Se añade el apartado 10 y se renumeran los anteriores 10 y 11 como 11 y 12 por el art. 5.4 de la Ley 24/2001, de 27 de diciembre. [Ref. BOE-A-2001-24965](https://www.boe.es/buscar/doc.php?id=BOE-A-2001-24965).</small>

    > <small>Redactado el apartado 79.3.1ª conforme a la correción de errores publicada en BOE núm. 33, de 8 de febrero de 1993. [Ref. BOE-A-1993-3297](https://www.boe.es/buscar/doc.php?id=BOE-A-1993-3297)</small>
