> Using Iva_base_special_rules

# Tests (Coder) — W4-IVA-02. Base imponible: reglas especiales de la contraprestación no dineraria, el precio único, el autoconsumo, la vinculación, las comisiones, el oro y la divisa (art. 79 LIVA)

Los umbrales del backlog son `$0` —la contraprestación no dineraria de importe cero del art. 79.uno
y el oro aportado sin valor del art. 79.diez— y `0` —la suma de valores de mercado nula en la
proporción del art. 79.dos—. Cada uno se prueba en sus tres literales:

| Umbral | Inferior | Umbral | Superior |
| :--- | :--- | :--- | :--- |
| `$0` del art. 79.uno | no existe: la base sería un importe negativo | `$0.00` acordado y acreditado → `$0.00` | `$0.01` acordado y acreditado → `$0.01` |
| `$0` del art. 79.diez | no existe | oro de mercado `$0.00` → base = contraprestación | oro de mercado `$0.01` → base = contraprestación + `$0.01` |
| `0` del art. 79.dos | no existe: una suma negativa no es una proporción | valores `$0.00` + `$0.00` y precio `$0.00` → las dos bases `$0.00` | valores `$0.01` + `$0.00` y precio `$0.01` → bienes `$0.01`, servicios `$0.00` |
| `0` del art. 79.once | no existe | tipo `0.0` → base `$0.00` | contraprestación `$0.01` al tipo `1.10` → `$0.01` |

El umbral `$0` se prueba en `$0` y en `$0.01` como manda `AGENTS.md` §3. Las dos clases de entrada del
ticket se cubren en el apartado 8: `negative_money` con un precio único negativo y con un valor de
mercado negativo, y `zero_divisor` con los dos divisores del art. 79.dos —`goods_market_value` y
`services_market_value`— en `$0.00`, que es el supuesto que el ADR 022 §1.2 resuelve con las dos
bases en `$0.00` y sin repartir el precio único por otra vía.

Los importes esperados están calculados a mano desde el art. 79 y el redondeo único de `money` de
`src/core/fiscal_types.catala_en.md` §4 (mitad hacia arriba en valor absoluto), sin ejecutar el
módulo.

## 1. Art. 79.uno — contraprestación no dineraria y parcialmente dineraria

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Importe_Acordado_Acreditado:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Importe_Acordado_Acreditado:
  # Art. 79.uno, párrafo primero: «se considerará como base imponible el importe, expresado en
  # dinero, que se hubiera acordado entre las partes».
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $400.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Importe_No_Acreditado:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Importe_No_Acreditado:
  # Art. 79.uno, párrafo segundo: «Salvo que se acredite lo contrario, la base imponible coincidirá
  # con los importes que resulten de aplicar las reglas previstas en los apartados tres y cuatro
  # siguientes».
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $400.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $400.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Parcialmente_Dineraria_Suma_Superior:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Parcialmente_Dineraria_Suma_Superior:
  # Art. 79.uno, párrafo tercero: «se considerará base imponible el resultado de añadir al importe
  # [...] el importe de la parte dineraria de la misma, siempre que dicho resultado fuere superior
  # al determinado por aplicación de lo dispuesto en los párrafos anteriores». Aquí $1,000.00 de
  # parte no dineraria más $200.00 de parte dineraria superan los $400.00 de las reglas de los
  # apartados tres y cuatro.
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $400.00
  definition result.monetary_part_amount equals $200.00
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $1,200.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Parcialmente_Dineraria_Suma_No_Superior:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Parcialmente_Dineraria_Suma_No_Superior:
  # Art. 79.uno, párrafo tercero: la suma solo desplaza a los párrafos anteriores «siempre que dicho
  # resultado fuere superior». Con $100.00 más $10.00 frente a los $400.00 del apartado tres y del
  # apartado cuatro, manda el párrafo segundo.
  definition result.agreed_amount_in_money equals $100.00
  definition result.value_by_self_consumption_rules equals $400.00
  definition result.monetary_part_amount equals $10.00
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $400.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Parcialmente_Dineraria_Acreditada:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Parcialmente_Dineraria_Acreditada:
  # Art. 79.uno, párrafo tercero con el párrafo primero: con el importe acordado acreditado, la suma
  # de las dos partes siempre supera al importe de la parte no dineraria, de modo que el párrafo
  # tercero desplaza la base del párrafo primero.
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $900.00
  definition result.monetary_part_amount equals $200.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $1,200.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Parte_Dineraria_Cero:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Parte_Dineraria_Cero:
  # Art. 79.uno, párrafo tercero: la regla presupone que «la contraprestación consistiera
  # parcialmente en dinero». Con la parte dineraria en $0.00 la contraprestación es enteramente no
  # dineraria y manda el párrafo segundo (nota 3 del módulo y ADR 022).
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $1,500.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $1,500.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Parte_Dineraria_Un_Centimo:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Parte_Dineraria_Un_Centimo:
  # Art. 79.uno, párrafo tercero: el céntimo de parte dineraria ya hace que la contraprestación sea
  # parcialmente dineraria, y $1,000.01 superan los $1,000.00 de los párrafos anteriores.
  definition result.agreed_amount_in_money equals $1,000.00
  definition result.value_by_self_consumption_rules equals $1,000.00
  definition result.monetary_part_amount equals $0.01
  definition result.agreed_amount_is_accredited equals false
  assertion result.taxable_base = $1,000.01
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Frontera_Cero:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Frontera_Cero:
  # Umbral `$0` del art. 79.uno, punto inferior: el importe acordado en $0.00 y acreditado da una
  # base de $0.00, sin suelo ni corrección (nota 12 del módulo).
  definition result.agreed_amount_in_money equals $0.00
  definition result.value_by_self_consumption_rules equals $0.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Frontera_Un_Centimo:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Frontera_Un_Centimo:
  # Umbral `$0` del art. 79.uno, punto superior: el céntimo acordado no se acota ni se redondea.
  definition result.agreed_amount_in_money equals $0.01
  definition result.value_by_self_consumption_rules equals $0.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Uno_Importe_Negativo:
  output result scope Iva_base_special_rules.IvaNonMonetaryConsideration

scope Test_W4IVA02_Coder_Uno_Importe_Negativo:
  # Clase de entrada `negative_money`: el art. 79.uno no acota la base a $0, así que un importe
  # acordado negativo —un dato fuera del dominio del llamador— se ve con su signo (nota 12 y
  # ADR 023 §2.2).
  definition result.agreed_amount_in_money equals -$1,234.56
  definition result.value_by_self_consumption_rules equals -$1,000.00
  definition result.monetary_part_amount equals $0.00
  definition result.agreed_amount_is_accredited equals true
  assertion result.taxable_base = -$1,234.56
```

## 2. Art. 79.dos — precio único y reparto en proporción al valor de mercado

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Reparto_En_Proporcion:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Reparto_En_Proporcion:
  # Art. 79.dos, párrafo primero: «la base imponible correspondiente a cada uno de ellos se
  # determinará en proporción al valor de mercado de los bienes entregados o de los servicios
  # prestados». $250.00 y $750.00 sobre $1,000.00 son las proporciones 0,25 y 0,75 del precio único.
  definition result.single_price_amount equals $1,000.00
  definition result.goods_market_value equals $250.00
  definition result.services_market_value equals $750.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $250.00
  assertion result.services_taxable_base = $750.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Reparto_Sobre_Precio_Distinto_Del_Valor:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Reparto_Sobre_Precio_Distinto_Del_Valor:
  # Art. 79.dos, párrafo primero: la base de cada parte es su proporción del valor de mercado
  # aplicada al precio único, no el valor de mercado mismo. Con $300.00 y $100.00 de valor de
  # mercado sobre un precio único de $2,000.00 las proporciones son 0,75 y 0,25, y las bases
  # $1,500.00 y $500.00.
  definition result.single_price_amount equals $2,000.00
  definition result.goods_market_value equals $300.00
  definition result.services_market_value equals $100.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.goods_taxable_base = $1,500.00
  assertion result.services_taxable_base = $500.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Proporcion_No_Exacta:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Proporcion_No_Exacta:
  # Art. 79.dos, párrafo primero: $333.33 sobre $1,000.00 de valor de mercado deja una proporción de
  # 0,33333 que, aplicada una sola vez a un precio único de $1,000.00, da $333.33 (ADR 003 §3.c.1).
  definition result.single_price_amount equals $1,000.00
  definition result.goods_market_value equals $333.33
  definition result.services_market_value equals $666.67
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.goods_taxable_base = $333.33
  assertion result.services_taxable_base = $666.67
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Accesoria_De_Operacion_Principal:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Accesoria_De_Operacion_Principal:
  # Art. 79.dos, párrafo segundo: «Lo dispuesto en el párrafo anterior no se aplicará cuando dichos
  # bienes o servicios constituyan el objeto de prestaciones accesorias de otra principal sujeta al
  # impuesto». El reparto no rige y las dos bases son $0.00: el precio se grava con la operación
  # principal (ADR 022 §1.3).
  definition result.single_price_amount equals $1,000.00
  definition result.goods_market_value equals $250.00
  definition result.services_market_value equals $750.00
  definition result.is_accessory_prestation_of_a_principal_operation equals true
  assertion result.split_applies = false
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Suma_De_Valores_Cero:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Suma_De_Valores_Cero:
  # Clase de entrada `zero_divisor` y umbral `0` del art. 79.dos: los dos divisores del ticket en
  # $0.00. El reparto sigue rigiendo, la proporción no tiene valor y las dos bases son el literal
  # $0.00 (ADR 022 §1.2). El caso coherente es el del precio único también nulo.
  definition result.single_price_amount equals $0.00
  definition result.goods_market_value equals $0.00
  definition result.services_market_value equals $0.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Suma_De_Valores_Cero_Precio_Positivo:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Suma_De_Valores_Cero_Precio_Positivo:
  # Art. 79.dos con la suma de valores de mercado en $0.00 y un precio único positivo: es un error
  # del llamador que el módulo no sanciona ni corrige, y el reparto no inventa ninguna cifra
  # (ADR 022 §1.2 y ADR 003 §4.4). Las dos bases siguen siendo $0.00.
  definition result.single_price_amount equals $1,000.00
  definition result.goods_market_value equals $0.00
  definition result.services_market_value equals $0.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.split_applies = true
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Frontera_Cero_Un_Centimo:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Frontera_Cero_Un_Centimo:
  # Umbral `0` del art. 79.dos, punto superior: con un valor de mercado de un céntimo y otro nulo la
  # proporción es 1 y 0, y el precio único de $0.01 se reparte entero al bien.
  definition result.single_price_amount equals $0.01
  definition result.goods_market_value equals $0.01
  definition result.services_market_value equals $0.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.goods_taxable_base = $0.01
  assertion result.services_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Valor_De_Mercado_Negativo:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Valor_De_Mercado_Negativo:
  # Clase de entrada `negative_money`: un valor de mercado negativo es un dato fuera del dominio del
  # llamador. Las dos proporciones se acotan en `[0, 1]` (ADR 003 §3.e.2), así que el bien aporta 0 y
  # el servicio se lleva el precio único entero; el módulo no reparte el precio por otra vía.
  definition result.single_price_amount equals $1,000.00
  definition result.goods_market_value equals -$100.00
  definition result.services_market_value equals $300.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.goods_taxable_base = $0.00
  assertion result.services_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Dos_Precio_Unico_Negativo:
  output result scope Iva_base_special_rules.IvaMixedOperationSplit

scope Test_W4IVA02_Coder_Dos_Precio_Unico_Negativo:
  # Clase de entrada `negative_money`: el art. 79.dos no acota la base a $0 y el signo del precio
  # único se conserva en las dos bases (nota 12 y ADR 023 §2.2).
  definition result.single_price_amount equals -$1,000.00
  definition result.goods_market_value equals $500.00
  definition result.services_market_value equals $500.00
  definition result.is_accessory_prestation_of_a_principal_operation equals false
  assertion result.goods_taxable_base = -$500.00
  assertion result.services_taxable_base = -$500.00
```

## 3. Art. 79.tres y 79.cuatro — autoconsumo y transferencia de bienes

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Tres_Regla_Primera_Mismo_Estado:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_W4IVA02_Coder_Tres_Regla_Primera_Mismo_Estado:
  # Art. 79.tres, regla 1.ª: «la base imponible será la que se hubiese fijado en la operación por la
  # que se adquirieron dichos bienes». Los demás datos no se usan.
  definition result.self_consumption_class equals GoodsDeliveredInTheSameStateAsAcquired
  definition result.acquisition_base_amount equals $800.00
  definition result.cost_of_goods_and_services_used equals $300.00
  definition result.personnel_expenses_amount equals $100.00
  definition result.value_at_delivery equals $900.00
  definition result.service_provision_cost equals $500.00
  definition result.assigned_assets_depreciation_amount equals $50.00
  assertion result.taxable_base = $800.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Tres_Regla_Segunda_Transformacion:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_W4IVA02_Coder_Tres_Regla_Segunda_Transformacion:
  # Art. 79.tres, regla 2.ª: «el coste de los bienes o servicios utilizados por el sujeto pasivo
  # para la obtención de dichos bienes, incluidos los gastos de personal efectuados con la misma
  # finalidad»: $300.00 más $100.00.
  definition result.self_consumption_class equals GoodsTransformedByTheTaxpayer
  definition result.acquisition_base_amount equals $800.00
  definition result.cost_of_goods_and_services_used equals $300.00
  definition result.personnel_expenses_amount equals $100.00
  definition result.value_at_delivery equals $900.00
  definition result.service_provision_cost equals $500.00
  definition result.assigned_assets_depreciation_amount equals $50.00
  assertion result.taxable_base = $400.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Tres_Regla_Tercera_Valor_Alterado:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_W4IVA02_Coder_Tres_Regla_Tercera_Valor_Alterado:
  # Art. 79.tres, regla 3.ª: «se considerará como base imponible el valor de los bienes en el momento
  # en que se efectúe la entrega», que desplaza las dos reglas anteriores.
  definition result.self_consumption_class equals GoodsWhoseValueHasAltered
  definition result.acquisition_base_amount equals $800.00
  definition result.cost_of_goods_and_services_used equals $300.00
  definition result.personnel_expenses_amount equals $100.00
  definition result.value_at_delivery equals $900.00
  definition result.service_provision_cost equals $500.00
  definition result.assigned_assets_depreciation_amount equals $50.00
  assertion result.taxable_base = $900.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cuatro_Autoconsumo_De_Servicios:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_W4IVA02_Coder_Cuatro_Autoconsumo_De_Servicios:
  # Art. 79.cuatro: «se considerará como base imponible el coste de prestación de los servicios
  # incluida, en su caso, la amortización de los bienes cedidos»: $500.00 más $50.00.
  definition result.self_consumption_class equals Services
  definition result.acquisition_base_amount equals $800.00
  definition result.cost_of_goods_and_services_used equals $300.00
  definition result.personnel_expenses_amount equals $100.00
  definition result.value_at_delivery equals $900.00
  definition result.service_provision_cost equals $500.00
  definition result.assigned_assets_depreciation_amount equals $50.00
  assertion result.taxable_base = $550.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cuatro_Sin_Amortizacion:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_W4IVA02_Coder_Cuatro_Sin_Amortizacion:
  # Art. 79.cuatro: la amortización de los bienes cedidos es «en su caso», así que con $0.00 la base
  # es el coste de prestación solo.
  definition result.self_consumption_class equals Services
  definition result.acquisition_base_amount equals $800.00
  definition result.cost_of_goods_and_services_used equals $300.00
  definition result.personnel_expenses_amount equals $100.00
  definition result.value_at_delivery equals $900.00
  definition result.service_provision_cost equals $500.00
  definition result.assigned_assets_depreciation_amount equals $0.00
  assertion result.taxable_base = $500.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cuatro_Coste_De_Un_Centimo:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_W4IVA02_Coder_Cuatro_Coste_De_Un_Centimo:
  # Umbral `$0` del art. 79.cuatro: con el coste de prestación en $0.01 y sin amortización la base es
  # el céntimo, sin redondeo ni suelo.
  definition result.self_consumption_class equals Services
  definition result.acquisition_base_amount equals $0.00
  definition result.cost_of_goods_and_services_used equals $0.00
  definition result.personnel_expenses_amount equals $0.00
  definition result.value_at_delivery equals $0.00
  definition result.service_provision_cost equals $0.01
  definition result.assigned_assets_depreciation_amount equals $0.00
  assertion result.taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Tres_Coste_Cero:
  output result scope Iva_base_special_rules.IvaSelfConsumptionBase

scope Test_W4IVA02_Coder_Tres_Coste_Cero:
  # Art. 79.tres, regla 2.ª: con el coste de los bienes y los gastos de personal en $0.00 la base es
  # $0.00, que es el punto inferior del umbral `$0` en esa regla.
  definition result.self_consumption_class equals GoodsTransformedByTheTaxpayer
  definition result.acquisition_base_amount equals $800.00
  definition result.cost_of_goods_and_services_used equals $0.00
  definition result.personnel_expenses_amount equals $0.00
  definition result.value_at_delivery equals $900.00
  definition result.service_provision_cost equals $500.00
  definition result.assigned_assets_depreciation_amount equals $50.00
  assertion result.taxable_base = $0.00
```

## 4. Art. 79.cinco — vinculación y valor normal de mercado

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Letra_A_Sin_Deduccion_Total:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Letra_A_Sin_Deduccion_Total:
  # Art. 79.cinco, letra a): el destinatario no tiene derecho a deducir totalmente el impuesto y la
  # contraprestación pactada es inferior a la de libre competencia. La base es el valor normal de
  # mercado.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $800.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Letra_A_Con_Deduccion_Total:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Letra_A_Con_Deduccion_Total:
  # Art. 79.cinco, letra a): con el derecho a deducir totalmente el impuesto la letra no se cumple y,
  # sin ninguna otra, la regla de valoración no es aplicable: la base es la contraprestación pactada.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $800.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $800.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Letra_B_Prorrata_Sin_Derecho:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Letra_B_Prorrata_Sin_Derecho:
  # Art. 79.cinco, letra b): el sujeto pasivo deduce por prorrata, la operación no genera el derecho
  # a la deducción y la contraprestación pactada es inferior al valor normal de mercado.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $800.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Letra_B_Contraprestacion_Superior:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Letra_B_Contraprestacion_Superior:
  # Art. 79.cinco, letra b): el supuesto exige que la contraprestación pactada sea inferior al valor
  # normal de mercado; con $1,200.00 frente a $1,000.00 no se cumple, y la letra c) pide que la
  # operación genere el derecho a la deducción, que aquí no ocurre.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,200.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals false
  assertion result.taxable_base = $1,200.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Letra_C_Prorrata_Con_Derecho:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Letra_C_Prorrata_Con_Derecho:
  # Art. 79.cinco, letra c): prorrata, operación que genera el derecho a la deducción y
  # contraprestación pactada superior al valor normal de mercado.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,200.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Letra_C_Contraprestacion_Inferior:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Letra_C_Contraprestacion_Inferior:
  # Art. 79.cinco, letra c): con la operación generando el derecho a la deducción, el supuesto exige
  # una contraprestación superior al valor normal de mercado; con $800.00 no se cumple.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $800.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals true
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.taxable_base = $800.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Sin_Vinculacion:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Sin_Vinculacion:
  # Art. 79.cinco, párrafo primero: la regla del valor normal de mercado presupone la vinculación
  # entre las partes; sin ella la base es la contraprestación pactada aunque concurra la letra a).
  definition result.parties_are_linked equals false
  definition result.stipulated_consideration equals $800.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $800.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Contraprestacion_Igual_Al_Valor_De_Mercado:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Contraprestacion_Igual_Al_Valor_De_Mercado:
  # Art. 79.cinco, letras a) a c): las tres comparan la contraprestación con el valor normal de
  # mercado en términos estrictos, así que la igualdad no cumple ninguna de ellas.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $1,000.00
  definition result.normal_market_value equals $1,000.00
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals true
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Cinco_Frontera_Cero_Un_Centimo:
  output result scope Iva_base_special_rules.IvaLinkedPartyBase

scope Test_W4IVA02_Coder_Cinco_Frontera_Cero_Un_Centimo:
  # Art. 79.cinco, letra a): la frontera del céntimo separa la contraprestación nula del valor normal
  # de mercado de un céntimo.
  definition result.parties_are_linked equals true
  definition result.stipulated_consideration equals $0.00
  definition result.normal_market_value equals $0.01
  definition result.recipient_has_total_deduction_right equals false
  definition result.taxpayer_applies_prorrata equals false
  definition result.operation_generates_right_to_deduction equals true
  assertion result.market_value_rule_applies = true
  assertion result.taxable_base = $0.01
```

## 5. Art. 79.seis a 79.nueve — operaciones de comisión en nombre propio

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Seis_Comision_De_Venta:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_W4IVA02_Coder_Seis_Comision_De_Venta:
  # Art. 79.seis: del comitente al comisionista, «la base imponible estará constituida por la
  # contraprestación convenida por el comisionista menos el importe de la comisión».
  definition result.commission_operation_class equals GoodsFromPrincipalToCommissionAgent
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $100.00
  assertion result.taxable_base = $900.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Siete_Comision_De_Compra:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_W4IVA02_Coder_Siete_Comision_De_Compra:
  # Art. 79.siete: del comisionista al comitente, la contraprestación convenida «más el importe de la
  # comisión».
  definition result.commission_operation_class equals GoodsFromCommissionAgentToPrincipal
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $100.00
  assertion result.taxable_base = $1,100.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Ocho_Servicios_Por_Cuenta_De_Tercero:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_W4IVA02_Coder_Ocho_Servicios_Por_Cuenta_De_Tercero:
  # Art. 79.ocho: «la base imponible de la operación realizada entre el comitente y el comisionista
  # estará constituida por la contraprestación del servicio concertada por el comisionista menos el
  # importe de la comisión».
  definition result.commission_operation_class equals ServiceRenderedForThirdParty
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $100.00
  assertion result.taxable_base = $900.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Nueve_Servicios_Adquiridos_Por_Cuenta_De_Tercero:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_W4IVA02_Coder_Nueve_Servicios_Adquiridos_Por_Cuenta_De_Tercero:
  # Art. 79.nueve: «la base imponible de la operación realizada entre el comisionista y el comitente
  # estará constituida por la contraprestación del servicio convenida por el comisionista más el
  # importe de la comisión».
  definition result.commission_operation_class equals ServiceAcquiredForThirdParty
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals $100.00
  assertion result.taxable_base = $1,100.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Seis_Comision_Cero:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_W4IVA02_Coder_Seis_Comision_Cero:
  # Art. 79.seis: con la comisión en $0.00 la base es la contraprestación convenida sin minoración;
  # es el punto inferior del umbral `$0` en las cuatro reglas de comisión.
  definition result.commission_operation_class equals GoodsFromPrincipalToCommissionAgent
  definition result.consideration_agreed_by_commission_agent equals $0.00
  definition result.commission_amount equals $0.00
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Siete_Comision_De_Un_Centimo:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_W4IVA02_Coder_Siete_Comision_De_Un_Centimo:
  # Art. 79.siete: la comisión de un céntimo se suma tal cual, sin redondeo.
  definition result.commission_operation_class equals GoodsFromCommissionAgentToPrincipal
  definition result.consideration_agreed_by_commission_agent equals $0.00
  definition result.commission_amount equals $0.01
  assertion result.taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Seis_Comision_Negativa:
  output result scope Iva_base_special_rules.IvaCommissionBase

scope Test_W4IVA02_Coder_Seis_Comision_Negativa:
  # Clase de entrada `negative_money`: con la comisión en -$1,234.56 la resta del art. 79.seis suma,
  # y la base conserva su signo (nota 12 del módulo).
  definition result.commission_operation_class equals GoodsFromPrincipalToCommissionAgent
  definition result.consideration_agreed_by_commission_agent equals $1,000.00
  definition result.commission_amount equals -$1,234.56
  assertion result.taxable_base = $2,234.56
```

## 6. Art. 79.diez — oro de inversión aportado por el destinatario

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Diez_Oro_Aportado_Y_Exento:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_W4IVA02_Coder_Diez_Oro_Aportado_Y_Exento:
  # Art. 79.diez: «la base imponible resultará de añadir al importe total de la contraprestación, el
  # valor de mercado de dicho oro»: $1,000.00 más $250.00.
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $250.00
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  assertion result.taxable_base = $1,250.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Diez_Oro_No_Exento:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_W4IVA02_Coder_Diez_Oro_No_Exento:
  # Art. 79.diez: el supuesto exige que la adquisición o importación del oro «hubiese estado exenta»
  # por el art. 140 bis.uno.1.º; sin la exención la base es la contraprestación sola.
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $250.00
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals false
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Diez_Sin_Oro_Aportado:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_W4IVA02_Coder_Diez_Sin_Oro_Aportado:
  # Art. 79.diez: el apartado se aplica a las operaciones «en las que se emplee oro aportado por el
  # destinatario»; sin ese hecho la base es la contraprestación sola.
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $250.00
  definition result.operation_uses_investment_gold_supplied_by_recipient equals false
  definition result.recipient_gold_acquisition_was_exempt equals true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Diez_Oro_Sin_Valor:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_W4IVA02_Coder_Diez_Oro_Sin_Valor:
  # Umbral `$0` del art. 79.diez: con el valor de mercado del oro en $0.00 la suma no altera la
  # contraprestación.
  definition result.consideration_amount equals $1,000.00
  definition result.investment_gold_market_value_at_accrual equals $0.00
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  assertion result.taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Diez_Frontera_Un_Centimo:
  output result scope Iva_base_special_rules.IvaInvestmentGoldSuppliedBase

scope Test_W4IVA02_Coder_Diez_Frontera_Un_Centimo:
  # Umbral `$0` del art. 79.diez, punto superior: el valor de mercado de un céntimo se añade a la
  # contraprestación, y la contraprestación nula con el oro de un céntimo da un céntimo de base.
  definition result.consideration_amount equals $0.00
  definition result.investment_gold_market_value_at_accrual equals $0.01
  definition result.operation_uses_investment_gold_supplied_by_recipient equals true
  definition result.recipient_gold_acquisition_was_exempt equals true
  assertion result.taxable_base = $0.01
```

## 7. Art. 79.once — contraprestación fijada en divisa

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Once_Tipo_Vendedor:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_W4IVA02_Coder_Once_Tipo_Vendedor:
  # Art. 79.once: «se aplicará el tipo de cambio vendedor, fijado por el Banco de España, que esté
  # vigente en el momento del devengo». $1,000.00 por 1.10 son $1,100.00.
  definition result.consideration_in_foreign_currency equals $1,000.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.10
  assertion result.taxable_base = $1,100.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Once_Redondeo_Unico:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_W4IVA02_Coder_Once_Redondeo_Unico:
  # Art. 79.once: la conversión es un solo producto, así que $1,234.56 por 1.2345 se compone en
  # `decimal` y se redondea una sola vez al céntimo: 1.524,06432 son $1,524.06 (ADR 003 §3.c.1 y
  # §3.d). Redondear el producto intermedio en cada paso daría un céntimo de diferencia.
  definition result.consideration_in_foreign_currency equals $1,234.56
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.2345
  assertion result.taxable_base = $1,524.06
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Once_Tipo_Cero:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_W4IVA02_Coder_Once_Tipo_Cero:
  # Umbral `0` del art. 79.once: con el tipo vendedor en 0.0 la base es $0.00, el punto inferior del
  # umbral en el producto.
  definition result.consideration_in_foreign_currency equals $1,000.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 0.0
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Once_Frontera_Un_Centimo:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_W4IVA02_Coder_Once_Frontera_Un_Centimo:
  # Umbral `$0` del art. 79.once, punto superior: el céntimo de contraprestación por 1.10 son
  # 0,011 euros, que redondeados al céntimo son $0.01.
  definition result.consideration_in_foreign_currency equals $0.01
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.10
  assertion result.taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W4IVA02_Coder_Once_Contraprestacion_Negativa:
  output result scope Iva_base_special_rules.IvaForeignCurrencyBase

scope Test_W4IVA02_Coder_Once_Contraprestacion_Negativa:
  # Clase de entrada `negative_money`: el art. 79.once no acota el resultado a $0 y la base conserva
  # su signo (nota 12 del módulo).
  definition result.consideration_in_foreign_currency equals -$1,000.00
  definition result.bank_of_spain_selling_rate_at_accrual equals 1.10
  assertion result.taxable_base = -$1,100.00
```
