> Using Extremadura_business_investment_deduction

# Tests (Oracle) — W2-EX-08 Deducción autonómica por inversión en la adquisición de acciones y participaciones sociales (art. 11 de Extremadura)

Oracle ciego del ticket `W2-EX-08` (art. 11 de la Ley de Extremadura, texto fijado en
`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md`, líneas 451-477, `BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`). Todos los valores esperados de este fichero están
deducidos **a mano** del texto legal, con la aritmética escrita junto a cada caso; ninguno procede de
una ejecución del módulo (`AGENTS.md` §5.2). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/extremadura.json`, con huella
`758a807661a23615cbc567566e4ec492994774c800d1de2686fb61205ba8fed2`: un solo *scope*,
`ExtremaduraCompanyInvestmentDeduction`, con dos entradas (`investment_amounts`,
`requirements_met`), dos `internal` (`coefficient`, `maximum_deduction`) y una salida
(`company_investment_deduction`).

## 0. El texto que fija la deducción (cita literal del BOE, sin resumir)

### Artículo 11 (líneas 451-477 del texto fijado)

```text
###### Artículo 11. Deducción autonómica por inversión en la adquisición de acciones y participaciones sociales como consecuencia de acuerdos de constitución de sociedades o ampliación de capital en las sociedades mercantiles.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas del 20 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles que revistan la forma de Sociedad Anónima, Sociedad de Responsabilidad Limitada, Sociedad Anónima Laboral, Sociedad de Responsabilidad Limitada Laboral o Sociedad Cooperativa.

El límite de deducción aplicable será de 4.000 euros anuales.

2\. Para la aplicación de la deducción deberán cumplirse los siguientes requisitos:

a) Que como consecuencia de la participación adquirida por el contribuyente, computada junto con la que posean de la misma entidad su cónyuge o personas unidas al contribuyente por razón de parentesco, en línea recta o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no se llegue a poseer durante ningún día del año natural más del 40 % del total del capital social de la entidad o de sus derechos de voto.

b) Las participaciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de tres años, siguientes a la constitución o ampliación, y este no debe ejercer funciones ejecutivas ni de dirección en la entidad.

c) Que la entidad de la que se adquieran las acciones o participaciones cumpla los siguientes requisitos:

1.º Que tenga su domicilio social y fiscal en la Comunidad Autónoma de Extremadura.

2.º Que desarrolle una actividad económica. A estos efectos no se considerará que desarrolla una actividad económica cuando tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4. Ocho Dos. a) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

3.° Que, para el caso en que la inversión efectuada corresponda a la constitución de la entidad, desde el primer ejercicio fiscal ésta cuente al menos con una persona con contrato laboral a jornada completa o con dos personas con contrato laboral a tiempo parcial, siempre que el cómputo total de horas en el supuesto de contrato laboral a tiempo parcial sea igual o superior al establecido para una persona con contrato laboral a jornada completa. En cualquier caso, los trabajadores deberán estar dados de alta en el Régimen correspondiente de la Seguridad Social y las condiciones del contrato deberán mantenerse durante al menos 24 meses.

4.º Que, para el caso en que la inversión efectuada corresponda a una ampliación de capital de la entidad, dicha entidad hubiera sido constituida dentro de los tres años anteriores a la ampliación de capital y la plantilla media de la entidad durante los dos ejercicios fiscales posteriores al de la ampliación se incremente respecto de la plantilla media que tuviera en los doce meses anteriores al menos en una persona con los requisitos del párrafo 3.º anterior, y dicho incremento se mantenga durante al menos otros veinticuatro meses.

Para el cálculo de la plantilla media total de la entidad y de su incremento se computará el número de personas empleadas, en los términos que disponga la legislación laboral, teniendo en cuenta la jornada contratada en relación con la jornada completa.

d) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la que se debe especificar la identidad de los inversores y el importe de la inversión respectiva.

3\. El incumplimiento de los requisitos y de las condiciones establecidas conlleva la pérdida del beneficio fiscal, y el contribuyente debe incluir en la declaración del impuesto correspondiente al ejercicio en el que se produjo el incumplimiento la parte del impuesto que se dejó de pagar como consecuencia de la deducción practicada junto con los intereses de demora devengados.
```

## 1. La fórmula que se prueba, deducida del texto

El art. 11.1 párrafo primero da el tipo («el 20 % de las cantidades invertidas durante el ejercicio»)
y el párrafo segundo el tope («el límite de deducción aplicable será de 4.000 euros anuales»). El
art. 11.2 condiciona la aplicación de la deducción al cumplimiento conjunto de sus letras a) a d), y el
art. 11.3 confirma que sin los requisitos no hay beneficio. La spec congelada entrega las letras a) a
d) resueltas en un único booleano `requirements_met`, que es un hecho acreditado del llamador
(ADR 003 §4.2). Por tanto:

```text
deducción = min(0,20 × investment_amounts, $4,000.00), acotada en $0 y solo si requirements_met
```

Consecuencias que este fichero fija por la salida:

| Regla deducida del texto | Se prueba en |
| :--- | :--- |
| El tipo es el 20 % de la cantidad invertida, sin tramos ni escalas («del 20 %», tipo único) | §2 |
| El tope es un importe anual de 4.000 euros, no un porcentaje | §4 |
| Sin los requisitos del art. 11.2 no hay deducción (art. 11.3) | §5 |
| Una deducción en cuota es una minoración y nunca es negativa (ADR 003 §4.1, regla de las deducciones de la Oleada 2) | §6 |
| Un solo redondeo al céntimo al final de la cadena (ADR 003 §3.c.1 y §3.d) | §3 |

El ticket no declara umbrales en dinero (`boundary_thresholds: []`), no tiene escala autonómica y no
declara las clases de entrada `zero_divisor`, `empty_and_singleton_list` ni `boundary_dates`: el
módulo no recibe listas, ni fechas, ni ningún divisor (la única operación es un producto por un tipo
constante), así que esas clases no tienen superficie donde probarse. La única clase declarada es
`negative_money` (§6).

## 2. El tipo del 20 % sobre la cantidad invertida

Productos exactos, sin fracción de céntimo y muy por debajo del tope. El caso de `$10,000.00` es el
que separa aplicar el 20 % del tope de aplicarlo a un importe recortado antes (recortar primero
`$10,000.00` no cambia nada, pero el caso de `$25,000.00` de §4 sí).

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Rate_Ten_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Rate_Ten_Thousand:
  # 20 % × 10.000,00 = 2.000,00 → $2,000.00.
  definition result.investment_amounts equals $10,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Rate_Five_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Rate_Five_Thousand:
  # 20 % × 5.000,00 = 1.000,00 → $1,000.00.
  definition result.investment_amounts equals $5,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Rate_One_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Rate_One_Thousand:
  # 20 % × 1.000,00 = 200,00 → $200.00.
  definition result.investment_amounts equals $1,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Rate_Five_Hundred:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Rate_Five_Hundred:
  # 20 % × 500,00 = 100,00 → $100.00.
  definition result.investment_amounts equals $500.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Rate_Fifty:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Rate_Fifty:
  # 20 % × 50,00 = 10,00 → $10.00.
  definition result.investment_amounts equals $50.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $10.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Rate_Two_Cents:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Rate_Two_Cents:
  # 20 % × 0,02 = 0,004 → por debajo del medio céntimo → $0.00.
  definition result.investment_amounts equals $0.02
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Rate_Three_Cents:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Rate_Three_Cents:
  # 20 % × 0,03 = 0,006 → por encima del medio céntimo → $0.01. Con importes de céntimos
  # el redondeo se ve entero: truncar daría $0.00.
  definition result.investment_amounts equals $0.03
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.01
```

## 3. El redondeo: un solo paso, al céntimo, al final

Con un tipo del 20 % sobre un importe de dos decimales, el producto tiene **cuatro** decimales
(`0,20 × A`), y la mitad exacta de un céntimo es inalcanzable: en céntimos, el producto vale `N / 5`
siendo `N` los céntimos de `A`, de modo que la fracción de céntimo solo puede ser `,2`, `,4`, `,6` u
`,8` — nunca `,5`. Por eso estos casos fijan el redondeo con las dos fracciones vecinas al medio
céntimo (`…2`/`…4` por debajo, `…6`/`…8` por encima), que es donde el truncamiento y el redondeo
divergen, y la conversión a `money` redondea alejándose de cero (ADR 003 §3.d).

Céntimos del producto: `N / 5` céntimos.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_2:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_2:
  # 20 % × 1.000,01 = 200,002 → tercer decimal 2, por debajo del medio céntimo → $200.00.
  # Truncar daría lo mismo; el caso de al lado (…3) es el que discrimina.
  definition result.investment_amounts equals $1,000.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_4:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_4:
  # 20 % × 1.000,02 = 200,004 → por debajo del medio céntimo → $200.00.
  definition result.investment_amounts equals $1,000.02
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_6:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_6:
  # 20 % × 1.000,03 = 200,006 → por encima del medio céntimo → $200.01. Truncar daría
  # $200.00: es el caso que separa redondear de truncar.
  definition result.investment_amounts equals $1,000.03
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $200.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_8:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Third_Decimal_8:
  # 20 % × 1.000,04 = 200,008 → $200.01.
  definition result.investment_amounts equals $1,000.04
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $200.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Four_Cents_Twelve:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Four_Cents_Twelve:
  # 20 % × 10.000,12 = 2.000,024 → $2,000.02. El céntimo de la base no se pierde: la
  # cadena va en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1).
  definition result.investment_amounts equals $10,000.12
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $2,000.02
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Four_Cents_Thirteen:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Four_Cents_Thirteen:
  # 20 % × 10.000,13 = 2.000,026 → $2,000.03.
  definition result.investment_amounts equals $10,000.13
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $2,000.03
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Irregular_Seventeen_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Irregular_Seventeen_Thousand:
  # 20 % × 17.777,77 = 3.555,554 → $3,555.55.
  definition result.investment_amounts equals $17,777.77
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $3,555.55
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Round_Irregular_Nineteen_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Round_Irregular_Nineteen_Thousand:
  # 20 % × 19.111,11 = 3.822,222 → $3,822.22.
  definition result.investment_amounts equals $19,111.11
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $3,822.22
```

## 4. El tope de 4.000 euros anuales

El tope muerde cuando `0,20 × A > 4.000,00`, es decir a partir de `A = 20.000,00` (donde el producto
es exactamente el límite y este no recorta todavía). Pero el producto se redondea **antes** de
compararse con el tope, y con un importe de dos decimales `0,20 × A` en céntimos vale `N / 5`: en
`A = 19.999,99` el producto es `3.999,998` y ya redondea a `4.000,00`, y en `A = 20.000,01` y
`20.000,02` el producto redondea a `4.000,00`. El primer céntimo de inversión en el que el tope reduce
algo es **`A = 20.000,03`**, cuyo producto (`4.000,006`) redondearía a `4.000,01` sin tope. Frontera
probada: `u − 0,01` no aplica a este tope como cantidad invertida, así que se cubre la frontera del
tope en la **deducción** (`3.999,99` / `4.000,00`) con `19.999,95`, `19.999,99`, `20.000,00`,
`20.000,02` y `20.000,03`, y varios importes muy por encima.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_Just_Below:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_Just_Below:
  # 20 % × 19.999,94 = 3.999,988 → $3,999.99, un céntimo por debajo del tope.
  definition result.investment_amounts equals $19,999.94
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_Exact_Below:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_Exact_Below:
  # 20 % × 19.999,95 = 3.999,990 exacto → $3,999.99: el último importe cuyo producto
  # redondeado es 3.999,99 sin que el tope intervenga.
  definition result.investment_amounts equals $19,999.95
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $3,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_Rounding_Reaches:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_Rounding_Reaches:
  # 20 % × 19.999,99 = 3.999,998 → el redondeo ya llega al tope: $4,000.00. Con
  # truncamiento daría 3.999,99.
  definition result.investment_amounts equals $19,999.99
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_Exact_Limit:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_Exact_Limit:
  # 20 % × 20.000,00 = 4.000,00, exactamente el límite del párrafo segundo: el tope no
  # recorta y la salida es $4,000.00.
  definition result.investment_amounts equals $20,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_One_Cent_Over:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_One_Cent_Over:
  # 20 % × 20.000,01 = 4.000,002 → redondea a 4.000,00 antes del tope → $4,000.00.
  definition result.investment_amounts equals $20,000.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_Two_Cents_Over:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_Two_Cents_Over:
  # 20 % × 20.000,02 = 4.000,004 → todavía redondea a 4.000,00 → $4,000.00.
  definition result.investment_amounts equals $20,000.02
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_First_Cent_Cut:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_First_Cent_Cut:
  # 20 % × 20.000,03 = 4.000,006 → sin tope la deducción sería 4.000,01; el límite de
  # 4.000 euros anuales del art. 11.1 la deja en $4,000.00. Es el primer céntimo que el
  # tope recorta de verdad.
  definition result.investment_amounts equals $20,000.03
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_Five_Cents_Over:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_Five_Cents_Over:
  # 20 % × 20.000,05 = 4.000,010 → $4,000.00 por el tope (sin tope: 4.000,01).
  definition result.investment_amounts equals $20,000.05
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_Twenty_Five_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_Twenty_Five_Thousand:
  # 20 % × 25.000,00 = 5.000,00 → tope → $4,000.00. Discrimina el orden: quien recorte
  # la inversión antes de aplicar el 20 % (20 % × 4.000,00) obtendría $800.00.
  definition result.investment_amounts equals $25,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_One_Hundred_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_One_Hundred_Thousand:
  # 20 % × 100.000,00 = 20.000,00 → tope → $4,000.00.
  definition result.investment_amounts equals $100,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Cap_One_Million:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Cap_One_Million:
  # 20 % × 1.000.000,00 = 200.000,00 → tope → $4,000.00. El tope es un importe, no un
  # porcentaje de la inversión: la deducción no crece con la base.
  definition result.investment_amounts equals $1,000,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $4,000.00
```

## 5. Los requisitos del art. 11.2 como precondición de la deducción

El art. 11.2 exige el cumplimiento conjunto de las letras a) a d) «para la aplicación de la
deducción», y el art. 11.3 dice que el incumplimiento «conlleva la pérdida del beneficio fiscal». Con
`requirements_met` falso la deducción es `$0` sea cual sea la inversión, incluida la que quedaría justo
en el tope. Los requisitos son hechos acreditados del llamador (ADR 003 §4.2): el 40 % del capital
medido «durante ningún día del año natural», los tres años de mantenimiento, la plantilla de 24 meses
y la escritura pública no se recalculan aquí.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Requirements_False_Ten_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Requirements_False_Ten_Thousand:
  # Inversión de 10.000,00 (que con los requisitos daría 2.000,00) y requisitos del
  # art. 11.2 incumplidos → pérdida del beneficio del art. 11.3 → $0.00.
  definition result.investment_amounts equals $10,000.00
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Requirements_False_At_Cap:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Requirements_False_At_Cap:
  # Inversión exactamente en el punto donde el producto iguala el tope: 20.000,00 ×
  # 20 % = 4.000,00, pero sin los requisitos → $0.00.
  definition result.investment_amounts equals $20,000.00
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Requirements_False_Over_Cap:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Requirements_False_Over_Cap:
  # Inversión de 1.000.000,00 con requisitos incumplidos → $0.00 (y no 4.000,00).
  definition result.investment_amounts equals $1,000,000.00
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Requirements_False_Zero:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Requirements_False_Zero:
  # Inversión nula con requisitos incumplidos: 20 % × 0,00 = 0,00 y el art. 11.3 no
  # añade nada → $0.00.
  definition result.investment_amounts equals $0.00
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

## 6. Suelo de `$0` y la clase de entrada `negative_money`

El art. 11.1 no dice que la deducción pueda ser negativa, y una deducción en cuota es una minoración:
la salida nunca baja de `$0` (ADR 003 §4.1, regla de las deducciones de la Oleada 2). Un importe
invertido negativo está fuera del dominio del texto («cantidades invertidas»), pero el *scope* no
inventa importes y la salida se acota. El acotado y el tope son intercambiables en el signo: con
cualquier orden de aplicación de `min(…, $4,000.00)` y `max($0, …)` el resultado es `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Negative_Five_Thousand:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Negative_Five_Thousand:
  # Importe negativo literal: 20 % × (-5.000,00) = -1.000,00 → el suelo de $0 lo deja en
  # $0.00.
  definition result.investment_amounts equals -$5,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Negative_One_Cent:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Negative_One_Cent:
  # -0,01 × 20 % = -0,002 → redondea a -0,00 y el suelo lo deja en $0.00: el céntimo
  # negativo más pequeño no se cuela como deuda negativa.
  definition result.investment_amounts equals -$0.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Negative_At_Cap:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Negative_At_Cap:
  # -20.000,00 × 20 % = -4.000,00 → acotado en $0.00 y no en -4.000,00.
  definition result.investment_amounts equals -$20,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Negative_Huge:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Negative_Huge:
  # -1.000.000,00 × 20 % = -200.000,00 → $0.00.
  definition result.investment_amounts equals -$1,000,000.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Negative_Requirements_False:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Negative_Requirements_False:
  # Las dos causas se acumulan: importe negativo y requisitos incumplidos → $0.00.
  definition result.investment_amounts equals -$5,000.00
  definition result.requirements_met equals false
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_Zero_Investment:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_Zero_Investment:
  # Sin inversión: 20 % × 0,00 = 0,00 → $0.00, y el suelo no cambia nada.
  definition result.investment_amounts equals $0.00
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX08_One_Cent_Investment:
  output result scope Extremadura_business_investment_deduction.ExtremaduraCompanyInvestmentDeduction
scope Test_Oracle_Extremadura_EX08_One_Cent_Investment:
  # Un céntimo de inversión: 20 % × 0,01 = 0,002 → $0.00. `$0` se prueba en `$0,00` y
  # en `$0,01`, como pide AGENTS.md §3.
  definition result.investment_amounts equals $0.01
  definition result.requirements_met equals true
  assertion result.company_investment_deduction = $0.00
```

## 7. Cuadro de casos y por qué discriminan

| Inversión | Requisitos | Cálculo a mano | Esperado |
| ---: | :---: | :--- | ---: |
| `$0.00` | sí | 0,20 × 0,00 = 0,00 | `$0.00` |
| `$0.01` | sí | 0,20 × 0,01 = 0,002 → 0,00 | `$0.00` |
| `$0.02` | sí | 0,20 × 0,02 = 0,004 → 0,00 | `$0.00` |
| `$0.03` | sí | 0,20 × 0,03 = 0,006 → 0,01 | `$0.01` |
| `$50.00` | sí | 0,20 × 50,00 = 10,00 | `$10.00` |
| `$500.00` | sí | 0,20 × 500,00 = 100,00 | `$100.00` |
| `$1,000.00` | sí | 0,20 × 1.000,00 = 200,00 | `$200.00` |
| `$1,000.01` | sí | 200,002 → 200,00 | `$200.00` |
| `$1,000.03` | sí | 200,006 → 200,01 | `$200.01` |
| `$5,000.00` | sí | 0,20 × 5.000,00 = 1.000,00 | `$1,000.00` |
| `$10,000.00` | sí | 0,20 × 10.000,00 = 2.000,00 | `$2,000.00` |
| `$10,000.13` | sí | 2.000,026 → 2.000,03 | `$2,000.03` |
| `$17,777.77` | sí | 3.555,554 → 3.555,55 | `$3,555.55` |
| `$19,111.11` | sí | 3.822,222 → 3.822,22 | `$3,822.22` |
| `$19,999.94` | sí | 3.999,988 → 3.999,99 | `$3,999.99` |
| `$19,999.95` | sí | 3.999,990 → 3.999,99 | `$3,999.99` |
| `$19,999.99` | sí | 3.999,998 → 4.000,00 | `$4,000.00` |
| `$20,000.00` | sí | 4.000,00 = tope | `$4,000.00` |
| `$20,000.03` | sí | 4.000,006 → 4.000,01, tope 4.000,00 | `$4,000.00` |
| `$25,000.00` | sí | 5.000,00, tope 4.000,00 | `$4,000.00` |
| `$100,000.00` | sí | 20.000,00, tope 4.000,00 | `$4,000.00` |
| `$1,000,000.00` | sí | 200.000,00, tope 4.000,00 | `$4,000.00` |
| `$10,000.00` | no | art. 11.3 | `$0.00` |
| `-$0.01` | sí | -0,002 → suelo | `$0.00` |
| `-$5,000.00` | sí | -1.000,00 → suelo | `$0.00` |
| `-$20,000.00` | sí | -4.000,00 → suelo | `$0.00` |
| `-$1,000,000.00` | sí | -200.000,00 → suelo | `$0.00` |

## 8. Fronteras de umbral declaradas en el backlog

El fragmento del Planner no declara umbrales en dinero (`boundary_thresholds: []`) ni hay escalas en
el artículo, así que no hay `u − 0,01` / `u` / `u + 0,01` sobre un umbral del backlog. El único
importe fijo del ticket (`fixed_amounts: ["$4,000.00"]`) es el tope del párrafo segundo del art. 11.1,
y sus tres puntos se prueban en `$3,999.99` (deducción) con inversiones de `$19,999.94` y
`$19,999.95`, en `$4,000.00` con `$20,000.00`, y en `$4,000.01` **inalcanzable por el tope** con
`$20,000.03` y `$20,000.05`, que es justo lo que el tope impide: la salida se queda en `$4,000.00`.
La escala autonómica no interviene: el art. 11 da un tipo único del 20 % y no remite a ningún cuadro
de cuota íntegra.

## 9. Dudas que este fichero deja abiertas

Ninguna de las tres cambia un resultado de estos casos; se registran en
`docs/ticket_reports/W2-EX-08__oracle.json`.

1. **El 40 % del art. 11.2.a) se mide «durante ningún día del año natural»** y computando la
   participación del cónyuge y de los parientes hasta el tercer grado. Es un hecho del llamador
   (ADR 003 §4.2) y la spec no recibe ni el porcentaje ni el parentesco: no hay duda de cálculo, sí
   de que la auditoría confirme que `requirements_met` documenta ese contrato.
2. **Los tres años del art. 11.2.b) y los 24 meses de la plantilla del art. 11.2.c)** pueden
   incumplirse en un ejercicio posterior al de la inversión, y el art. 11.3 obliga entonces a
   regularizar con intereses de demora. El *scope* solo modela el ejercicio: la regularización queda
   fuera de su firma.
3. **La escritura pública del art. 11.2.d)** es un requisito de forma que el texto no cuantifica.

La spec congelada no contradice el BOE en ningún punto comprobado: el 20 %, el tope de 4.000 euros
anuales y la subordinación al cumplimiento de los requisitos del art. 11.2 coinciden literalmente con
las líneas 451-477 del texto fijado.
