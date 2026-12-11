> Using Catalonia_angel_investor_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CT-10 Deducción en concepto de inversión por un ángel inversor (art. 612-9)

Oracle ciego del ticket `W2-CT-10` (art. 612-9 del Decreto Legislativo 1/2024, de 26 de marzo,
por el que se aprueba el texto refundido de los preceptos legales de la Generalitat de Cataluña en
materia de tributos cedidos). Los valores esperados de este fichero están deducidos **a mano** del
texto fijado, con la aritmética escrita junto a cada caso, y no proceden de ninguna ejecución del
módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`), artículo 612-9 completo, líneas 346–378. La interfaz
que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/cataluna.json`, con huella
`19379d1ca351ff9199544c03ea0e4dc6e742d8cf7925137ae727b8051a94c5d9`.

## 0. El texto que fija la deducción

###### Artículo 612-9. Deducción en concepto de inversión por un ángel inversor por la adquisición de acciones o participaciones sociales de entidades nuevas o de creación reciente.

1\. Los contribuyentes se pueden aplicar una deducción del 40 % de las cantidades invertidas durante el ejercicio en la adquisición de acciones o participaciones sociales como consecuencia de acuerdos de constitución de sociedades o de ampliación de capital en las sociedades mercantiles a que se refiere el apartado 2. El importe máximo de esta deducción es de 12.000 euros. En caso de declaración conjunta estos límites se aplican a cada una de las personas contribuyentes.

2\. Para poder aplicar la deducción establecida por el apartado 1 deben cumplirse los siguientes requisitos y condiciones:

a) La participación conseguida por el contribuyente, computada junto con las del cónyuge o personas unidas por razón de parentesco, en línea directa o colateral, por consanguinidad o afinidad hasta el tercer grado incluido, no puede ser superior al 35 % del capital social de la sociedad objeto de la inversión o de sus derechos de voto.

b) La entidad en la que debe materializarse la inversión debe cumplir los siguientes requisitos:

Primero. Debe tener naturaleza de sociedad anónima, sociedad limitada, sociedad anónima laboral o sociedad limitada laboral.

Segundo. Debe tener el domicilio social y fiscal en Cataluña.

Tercero. Debe desempeñar una actividad económica. A tal efecto, no debe tener por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo dispuesto por el artículo 4.8.dos.a) de la Ley 19/1991, de 6 de junio, del impuesto sobre el patrimonio.

Cuarto. Debe contar, como mínimo, con una persona ocupada con contrato laboral, a jornada completa y dada de alta en el régimen general de la Seguridad Social.

Quinto. Si la inversión se ha hecho mediante una ampliación de capital, la sociedad mercantil se debe haber constituido en los tres años anteriores a la fecha de esta ampliación, y no puede cotizar en el mercado nacional de valores ni en el mercado alternativo bursátil.

Sexto. El volumen de facturación anual no debe superar un millón de euros.

c) El contribuyente puede formar parte del consejo de administración de la sociedad en la que ha materializado la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas o de dirección. Tampoco puede mantener una relación laboral con la entidad objeto de la inversión.

d) Las operaciones en las que sea aplicable la deducción deben formalizarse en escritura pública, en la que debe especificarse la identidad de los inversores y el importe de la respectiva inversión.

e) Las participaciones adquiridas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de tres años.

f) Los requisitos establecidos por los apartados segundo, tercero y cuarto del apartado 2.b) y el límite máximo de participación regulado por el apartado 2.a deben cumplirse durante un período mínimo de tres años, a partir de la fecha de efectividad del acuerdo de ampliación de capital o constitución que origine el derecho a la deducción.

3\. El incumplimiento de los requisitos y las condiciones establecidos por los apartados 2.a), e) y f) comporta la pérdida del beneficio fiscal y el contribuyente debe incluir en la declaración del impuesto correspondiente al ejercicio en el que se ha producido el incumplimiento la parte del impuesto que se ha dejado de pagar como consecuencia de la deducción practicada, junto con los intereses de demora devengados.

4\. La deducción referida en los apartados anteriores es del 50 %, con un límite de 12.000 euros, en el caso de sociedades creadas o participadas por universidades o centros de investigación.

## 1. Cómo se deduce a mano cada valor esperado

### 1.1 La única magnitud que se calcula

La `catala-metadata` congelada publica **un** scope, `CataloniaAngelInvestorDeduction`, con dos
entradas (`investment_amount: money` y
`university_or_research_created_or_participated_company: boolean`), tres `internal`
(`applicable_percentage`, `deduction_before_cap`, `maximum_amount`) y una salida
(`angel_investor_deduction: money`). El cálculo es el del apartado 1 con el tipo del apartado 4:

`angel_investor_deduction = min( P × investment_amount ; $12,000.00 )`, acotado además en `$0.00`

donde `P = 0.40` si `university_or_research_created_or_participated_company` es falso y `P = 0.50` si
es verdadero («La deducción referida en los apartados anteriores es del 50 %, con un límite de
12.000 euros», apartado 4: el tipo cambia, el tope **no** cambia).

### 1.2 El tope es sobre la deducción, no sobre la inversión

El apartado 1 dice «El importe máximo **de esta deducción** es de 12.000 euros»: el tope se aplica
al producto ya calculado, no a las cantidades invertidas. Por eso la frontera del tope se escribe
en la base que lo produce y no en 12.000,00 de inversión:

- al 40 %: `12.000,00 ÷ 0,40 = 30.000,00` de inversión.
- al 50 %: `12.000,00 ÷ 0,50 = 24.000,00` de inversión.

Una implementación que topara la inversión en 30.000,00 daría, con 25.000,00 invertidos y sociedad
universitaria, `12.000,00 × 50 % = 6.000,00` en lugar de `12.500,00 → 12.000,00`; el caso `26`
(25.000,00 → 12.000,00) y el `13` (25.000,00 → 10.000,00) separan esa lectura de la correcta.

### 1.3 Redondeo: una sola conversión a `money`, al céntimo más próximo y mitad al alza

`P × investment_amount` se compone en `decimal` y se convierte a `money` una sola vez (ADR 003
§3.c.1 y §3.d.1; nota de redondeo de la especificación congelada). Los casos con fracción de
céntimo fijan el criterio:

- `$1,234.57 × 0,40 = 493.828` → `$493.83` (redondeo; truncar daría 493,82).
- `$12.55 × 0,50 = 6.275` → `$6.28` (mitad al alza; truncar daría 6,27 y el redondeo al par daría
  también 6,28, así que este caso descarta el truncamiento pero no distingue par de impar).
- `$29,999.99 × 0,40 = 11,999.996` → `$12,000.00`; truncar daría 11.999,99 y el tope no llega a
  morder porque el producto es menor que 12.000,00.
- `$23,999.99 × 0,50 = 11,999.995` → `$12,000.00` (mitad exacta al alza; truncar daría 11.999,99).

### 1.4 Suelo en `$0.00`

La deducción es una minoración de cuota y su importe nunca es negativo (ADR 003 §4.1, regla de las
deducciones de la Oleada 2): un `investment_amount` negativo por debajo del dominio deja la salida
en `$0.00` y no en un importe negativo. El suelo se aplica al resultado y no hay sumandos que
acotar por separado, porque la deducción tiene un único término universal.

### 1.5 Los `internal` no son aseverables

`applicable_percentage`, `deduction_before_cap` y `maximum_amount` son `internal` del subscope y
un test de Catala no puede definirlos ni aseverarlos. El 40 %, el 50 % y el tope se prueban **por
la salida**, que es lo único que ve el consumidor; el tipo se discrimina comparando el mismo
importe con el booleano en falso y en verdadero (`06`/`18`, `07`/`20`, `13`/`26`).

## 2. Casos del 40 % (apartado 1, sociedad ordinaria)

### 02. Inversión cero

`0,40 × 0,00 = 0,00`; no hay nada que deducir.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Inversion_Cero:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Inversion_Cero:
  # Art. 612-9.1: «una deducción del 40 % de las cantidades invertidas». Sin inversión, $0.00.
  definition result.investment_amount equals $0.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $0.00
```

### 03. Primer céntimo de inversión: `$0.00 + 0.01`

`0,40 × 0,01 = 0,004` → se convierte a `money` al céntimo más próximo → `$0.00`. El primer céntimo
invertido no genera todavía un céntimo de deducción; es el extremo inferior de la escala de
importes y descarta cualquier redondeo hacia arriba indiscriminado.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Inversion_Un_Centimo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Inversion_Un_Centimo:
  # 0,40 × 0,01 = 0,004 → $0.00.
  definition result.investment_amount equals $0.01
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $0.00
```

### 04. Fracción de céntimo que redondea al alza

`0,40 × 1.234,57 = 493,828` → `$493.83`. Truncar daría 493,82: este caso fija que la conversión a
`money` redondea y no trunca (ADR 003 §3.d, mitad al alza; la fracción no es exactamente media, así
que el caso no depende del criterio de desempate).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Inversion_Mil_Doscientos_Treinta_Y_Cuatro:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Inversion_Mil_Doscientos_Treinta_Y_Cuatro:
  # 0,40 × 1.234,57 = 493,828 → $493.83.
  definition result.investment_amount equals $1,234.57
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $493.83
```

### 05. Inversión redonda por debajo del tope: `$1,000.00`

`0,40 × 1.000,00 = 400,00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Inversion_Mil:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Inversion_Mil:
  # 0,40 × 1.000,00 = $400.00.
  definition result.investment_amount equals $1,000.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $400.00
```

### 06. El tipo del 40 % con `$10,000.00` (par de control del `$10,000.00` al 50 %)

`0,40 × 10.000,00 = 4.000,00`. El mismo importe con el booleano en verdadero da 5.000,00 (`18`):
los dos casos juntos fijan que el 50 % **sustituye** al 40 % y no se suma.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cuarenta_Diez_Mil:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cuarenta_Diez_Mil:
  # 0,40 × 10.000,00 = $4,000.00 (al 50 % el mismo importe da 5.000,00: B02).
  definition result.investment_amount equals $10,000.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $4,000.00
```

### 07. El tipo del 40 % con `$20,000.00` (par de control del `$20,000.00` al 50 %)

`0,40 × 20.000,00 = 8.000,00`, frente a 10.000,00 al 50 % (`20`). Ninguno de los dos topa.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cuarenta_Veinte_Mil:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cuarenta_Veinte_Mil:
  # 0,40 × 20.000,00 = $8,000.00.
  definition result.investment_amount equals $20,000.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $8,000.00
```

### 08. Frontera inferior del tope al 40 %: `$29,999.98`

`0,40 × 29.999,98 = 11.999,992` → `$11,999.99`. Un céntimo por debajo del tope en la deducción
(11.999,99 frente a 12.000,00).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Menos_Dos_Centimos:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Menos_Dos_Centimos:
  # 0,40 × 29.999,98 = 11.999,992 → $11,999.99.
  definition result.investment_amount equals $29,999.98
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $11,999.99
```

### 09. `u - 0.01` de la base que produce el tope al 40 %: `$29,999.99`

`0,40 × 29.999,99 = 11.999,996` → la conversión a `money` redondea a `$12,000.00`. El producto está
por debajo del tope y aun así llega a 12.000,00: el tope no recorta nada, es el redondeo el que
alcanza la cifra. Es el caso que distingue «producto menor que el tope» de «producto ya recortado».

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Menos_Un_Centimo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Menos_Un_Centimo:
  # 0,40 × 29.999,99 = 11.999,996 → $12,000.00 sin que el tope muerda.
  definition result.investment_amount equals $29,999.99
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $12,000.00
```

### 10. `u` del tope al 40 %: `$30,000.00`

`0,40 × 30.000,00 = 12.000,00`: la deducción coincide exactamente con el tope. El límite pertenece
al tramo superior («el importe máximo es de 12.000 euros»), así que 12.000,00 se admite íntegro.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Exacto:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Exacto:
  # 0,40 × 30.000,00 = 12.000,00 = el tope, que no recorta.
  definition result.investment_amount equals $30,000.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $12,000.00
```

### 11. `u + 0.01` del tope al 40 %: `$30,000.01`

`0,40 × 30.000,01 = 12.000,004` → el tope recorta a `$12,000.00`. Sin tope la deducción sería
12.000,00 redondeado, pero la cifra exacta supera el límite legal por 0,004 euros: el tope se aplica
sobre el producto exacto en `decimal` y no sobre un producto ya redondeado (ADR 003 §3.b).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Mas_Un_Centimo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cuarenta_Mas_Un_Centimo:
  # 0,40 × 30.000,01 = 12.000,004 > 12.000,00 → tope $12,000.00.
  definition result.investment_amount equals $30,000.01
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $12,000.00
```

### 12. Un millón de euros invertidos al 40 %

`0,40 × 1.000.000,00 = 400.000,00` → `$12,000.00`. El tope es un tope de deducción: una inversión
muy por encima de la base que lo produce deja la deducción clavada en 12.000,00.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cuarenta_Un_Millon:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cuarenta_Un_Millon:
  # 0,40 × 1.000.000,00 = 400.000,00 → tope $12,000.00.
  definition result.investment_amount equals $1,000,000.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $12,000.00
```

### 13. Al 40 % con `$25,000.00`: el tope todavía no muerde

`0,40 × 25.000,00 = 10.000,00`. Con el booleano en verdadero el mismo importe da 12.000,00 (`26`):
si el modelo topase la **inversión** en 30.000,00 en vez de la deducción, los dos casos coincidirían
al 50 % y este par dejaría de discriminar.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cuarenta_Veinticinco_Mil:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cuarenta_Veinticinco_Mil:
  # 0,40 × 25.000,00 = $10,000.00 (al 50 % el mismo importe da 12.000,00: B10).
  definition result.investment_amount equals $25,000.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $10,000.00
```

### 14. Importe negativo literal: `-$5,000.00`

`0,40 × (-5.000,00) = -2.000,00`, que la deducción acota en `$0.00` (ADR 003 §4.1: una minoración de
cuota nunca es negativa). Es la evidencia de la clase de entrada `negative_money`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cuarenta_Negativo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cuarenta_Negativo:
  # 0,40 × (-5.000,00) = -2.000,00 → suelo $0.00.
  definition result.investment_amount equals -$5,000.00
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $0.00
```

### 15. Importe negativo de un céntimo: `-$0.01`

`0,40 × (-0,01) = -0,004` → `$0.00`. Es el extremo negativo más próximo a cero: ni siquiera aquí
aparece un importe negativo en la salida (con truncamiento hacia cero el producto sería -0,00, que
tampoco es negativo, así que este caso fija el suelo y no el redondeo).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cuarenta_Negativo_Un_Centimo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cuarenta_Negativo_Un_Centimo:
  # 0,40 × (-0,01) = -0,004 → suelo $0.00.
  definition result.investment_amount equals -$0.01
  definition result.university_or_research_created_or_participated_company equals false
  assertion result.angel_investor_deduction = $0.00
```

## 3. Casos del 50 % (apartado 4, sociedades creadas o participadas por universidades o centros de investigación)

El apartado 4 no crea una segunda deducción: «la deducción referida en los apartados anteriores es
del 50 %, con un límite de 12.000 euros». Es el mismo cálculo con otro tipo y el **mismo** tope de
12.000,00, así que los casos siguientes son los mismos importes del apartado 2 con el booleano en
verdadero, más las fronteras del tope propias del 50 %.

### 17. Inversión cero al 50 %

`0,50 × 0,00 = 0,00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cincuenta_Cero:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cincuenta_Cero:
  # 0,50 × 0,00 = $0.00.
  definition result.investment_amount equals $0.00
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $0.00
```

### 18. El 50 % con `$10,000.00` (par de control del `$10,000.00` al 40 %)

`0,50 × 10.000,00 = 5.000,00`, frente a 4.000,00 en `06`. Si el modelo sumara los dos tipos
aplicaría el 90 %, y si ignorara el booleano daría 4.000,00.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cincuenta_Diez_Mil:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cincuenta_Diez_Mil:
  # 0,50 × 10.000,00 = $5,000.00.
  definition result.investment_amount equals $10,000.00
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $5,000.00
```

### 19. Mitad exacta de céntimo: `$12.55` al 50 %

`0,50 × 12,55 = 6,275` → `$6.28` (el céntimo se alcanza alejándose de cero, ADR 003 §3.d.1).
Truncar daría 6,27; el caso fija el criterio de desempate que la spec hereda de la AEAT.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cincuenta_Mitad_Exacta:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cincuenta_Mitad_Exacta:
  # 0,50 × 12,55 = 6,275 → $6.28.
  definition result.investment_amount equals $12.55
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $6.28
```

### 20. El 50 % con `$20,000.00` (par de control del `$20,000.00` al 40 %)

`0,50 × 20.000,00 = 10.000,00`, frente a 8.000,00 en `07`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cincuenta_Veinte_Mil:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cincuenta_Veinte_Mil:
  # 0,50 × 20.000,00 = $10,000.00.
  definition result.investment_amount equals $20,000.00
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $10,000.00
```

### 21. Frontera inferior del tope al 50 %: `$23,999.98`

`0,50 × 23.999,98 = 11.999,99` → `$11,999.99`: un céntimo por debajo del tope.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Menos_Dos_Centimos:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Menos_Dos_Centimos:
  # 0,50 × 23.999,98 = 11.999,99 → $11,999.99.
  definition result.investment_amount equals $23,999.98
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $11,999.99
```

### 22. `u - 0.01` del tope al 50 %: `$23,999.99`

`0,50 × 23.999,99 = 11.999,995` → `$12,000.00` (mitad exacta al alza). El producto queda por debajo
del tope y el redondeo lo lleva a la cifra del límite.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Menos_Un_Centimo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Menos_Un_Centimo:
  # 0,50 × 23.999,99 = 11.999,995 → $12,000.00.
  definition result.investment_amount equals $23,999.99
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $12,000.00
```

### 23. `u` del tope al 50 %: `$24,000.00`

`0,50 × 24.000,00 = 12.000,00`: la deducción alcanza el tope exactamente y se admite íntegra.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Exacto:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Exacto:
  # 0,50 × 24.000,00 = 12.000,00 = el tope, que no recorta.
  definition result.investment_amount equals $24,000.00
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $12,000.00
```

### 24. `u + 0.01` del tope al 50 %: `$24,000.01`

`0,50 × 24.000,01 = 12.000,005` → el tope recorta a `$12,000.00` (sin tope, el redondeo de 12.000,005
sería 12.000,01).

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Mas_Un_Centimo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Tope_Cincuenta_Mas_Un_Centimo:
  # 0,50 × 24.000,01 = 12.000,005 → tope $12,000.00.
  definition result.investment_amount equals $24,000.01
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $12,000.00
```

### 25. Un millón de euros invertidos al 50 %

`0,50 × 1.000.000,00 = 500.000,00` → `$12,000.00`.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cincuenta_Un_Millon:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cincuenta_Un_Millon:
  # 0,50 × 1.000.000,00 = 500.000,00 → tope $12,000.00.
  definition result.investment_amount equals $1,000,000.00
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $12,000.00
```

### 26. Al 50 % con `$25,000.00`: el tope sí muerde

`0,50 × 25.000,00 = 12.500,00` → `$12,000.00`, frente a los 10.000,00 que da el mismo importe al
40 % (`13`). Es el par que prueba que el tope se aplica a la deducción y no a la inversión.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cincuenta_Veinticinco_Mil:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cincuenta_Veinticinco_Mil:
  # 0,50 × 25.000,00 = 12.500,00 → tope $12,000.00.
  definition result.investment_amount equals $25,000.00
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $12,000.00
```

### 27. Importe negativo literal al 50 %: `-$1,000.00`

`0,50 × (-1.000,00) = -500,00` → `$0.00`. Segunda evidencia de `negative_money`, en la otra rama del
booleano, para que el suelo no dependa del tipo aplicado.

```catala
#[test]
declaration scope Test_Oracle_Catalonia_Angel_Cincuenta_Negativo:
  output result scope Catalonia_angel_investor_deduction.CataloniaAngelInvestorDeduction

scope Test_Oracle_Catalonia_Angel_Cincuenta_Negativo:
  # 0,50 × (-1.000,00) = -500,00 → suelo $0.00.
  definition result.investment_amount equals -$1,000.00
  definition result.university_or_research_created_or_participated_company equals true
  assertion result.angel_investor_deduction = $0.00
```

## 4. Umbrales del texto que la interfaz congelada no expone

El ticket declara cinco umbrales de frontera. Tres de ellos **no son superficie del modelo**, y se
documentan aquí en lugar de inventar casos que la `catala-metadata` no admite:

| Umbral | Precepto | Por qué no hay caso |
| :--- | :--- | :--- |
| 40 % | 612-9.1 | Sí se prueba: es el tipo del apartado 1 (casos `02` a `15`). |
| 50 % | 612-9.4 | Sí se prueba: es el tipo del apartado 4 (casos `17` a `27`). |
| 35 % | 612-9.2.a) | Hecho acreditado del llamador: no hay entrada para la participación. |
| un millón de euros | 612-9.2.b) sexto | Hecho acreditado del llamador: no hay entrada para la facturación. |
| tres años | 612-9.2.b) quinto, e) y f) | Hecho acreditado del llamador: no hay entrada de fechas ni de permanencia. |

La lectura literal de esos tres umbrales, que el llamador debe aplicar al calificar el hecho antes
de invocar el scope, es la siguiente (queda como precondición documentada, no como caso):

- **35 %**: «no puede ser superior al 35 % del capital social … o de sus derechos de voto». Poseer
  exactamente el 35 % no incumple; el 35,01 % sí. El cómputo suma al cónyuge y a los parientes
  hasta el tercer grado.
- **Un millón de euros**: «El volumen de facturación anual no debe superar un millón de euros». Una
  facturación de exactamente 1.000.000,00 euros no supera el umbral; 1.000.000,01 sí.
- **Tres años**: tres plazos distintos con el mismo número. En el 2.b) quinto la sociedad debe
  haberse constituido «en los tres años anteriores a la fecha de esta ampliación» (frontera
  inferior: la ampliación no puede ser posterior al tercer aniversario de la constitución, con el
  cómputo del ADR 001 y los fines de mes del ADR 003, divergencia D-2). En el 2.e) las
  participaciones se mantienen «durante un período mínimo de tres años» (tres años exactos cumplen).
  En el 2.f) los requisitos del 2.b) segundo, tercero y cuarto y el límite del 2.a) se mantienen
  «durante un período mínimo de tres años» desde la efectividad del acuerdo.

## 5. Escala, cadena de excepciones y otras clases de entrada

- **No hay escala autonómica en este artículo.** El 612-9 no trae tabla de tramos ni columna
  «cuota íntegra»: el único porcentaje es un tipo fijo (40 % o 50 %) sobre un importe, no un tipo
  marginal sobre una base liquidable. Los puntos del encargo sobre los límites de los tramos y la
  coherencia de la columna de cuota no tienen objeto en este ticket; se cubren en
  `test_catalonia_scale_oracle.catala_en.md`.
- **No hay cadena de `label`/`exception` que probar.** El apartado 4 es una regla de tipo («la
  deducción … es del 50 %»), no un supuesto que se superponga a otro, y la spec congelada no declara
  ningún `exception`: el booleano
  `university_or_research_created_or_participated_company` selecciona el tipo y el tope es único.
  Los casos `06`/`18`, `07`/`20` y `13`/`26` son el par que fija que el 50 % **sustituye** al
  40 % y no se le suma.
- **Clases de entrada:** el ticket declara solo `negative_money`, cubierta con tres importes
  negativos literales en las dos ramas del booleano (`-$5,000.00`, `-$1,000.00`, `-$0.01`). Las
  clases `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no aplican: la interfaz
  congelada no tiene divisores, ni listas, ni fechas, ni ningún campo cuyo nombre contenga base,
  divisor, denominador, cotitulares, meses, días, períodos, miembros o cuotas.
- **Declaración conjunta:** el apartado 1 dice «En caso de declaración conjunta estos límites se
  aplican a cada una de las personas contribuyentes». El scope no recibe un indicador de tributación
  conjunta ni un número de declarantes, así que el tope que devuelve es **por contribuyente** y el
  llamador invoca el scope una vez por persona con la inversión de cada una. Dos personas con
  20.000,00 invertidos cada una deducen 8.000,00 cada una (caso `07` replicado por persona), no
  4.000,00 cada una: el tope no se divide. Caso de control en `07`: 20.000,00 → $8,000.00.
- **La pérdida del beneficio del apartado 3** (regularización con intereses de demora al incumplir
  los apartados 2.a), e) y f)) es una obligación de ejercicios posteriores, no un cálculo de este
  ejercicio: no hay entrada que la represente y no se prueba aquí.
- **Los `internal`** (`applicable_percentage`, `deduction_before_cap`, `maximum_amount`) no se
  definen ni se aseveran desde un test (un test de Catala no puede asignar un `internal` del
  subscope). El 40 %, el 50 % y el tope se prueban por la salida.

## 6. Índice de casos y valor esperado

| Caso | `investment_amount` | Universidad | Cálculo a mano | Esperado |
| :--- | ---: | :--- | :--- | ---: |
| `02` | $0.00 | no | 0,40 × 0,00 | $0.00 |
| `03` | $0.01 | no | 0,40 × 0,01 = 0,004 | $0.00 |
| `04` | $1,234.57 | no | 0,40 × 1.234,57 = 493,828 | $493.83 |
| `05` | $1,000.00 | no | 0,40 × 1.000,00 | $400.00 |
| `06` | $10,000.00 | no | 0,40 × 10.000,00 | $4,000.00 |
| `07` | $20,000.00 | no | 0,40 × 20.000,00 | $8,000.00 |
| `08` | $29,999.98 | no | 0,40 × 29.999,98 = 11.999,992 | $11,999.99 |
| `09` | $29,999.99 | no | 0,40 × 29.999,99 = 11.999,996 | $12,000.00 |
| `10` | $30,000.00 | no | 0,40 × 30.000,00 = 12.000,00 (tope) | $12,000.00 |
| `11` | $30,000.01 | no | 0,40 × 30.000,01 = 12.000,004 → tope | $12,000.00 |
| `12` | $1,000,000.00 | no | 0,40 × 1.000.000,00 = 400.000,00 → tope | $12,000.00 |
| `13` | $25,000.00 | no | 0,40 × 25.000,00 | $10,000.00 |
| `14` | -$5,000.00 | no | 0,40 × (-5.000,00) = -2.000,00 → suelo | $0.00 |
| `15` | -$0.01 | no | 0,40 × (-0,01) = -0,004 → suelo | $0.00 |
| `17` | $0.00 | sí | 0,50 × 0,00 | $0.00 |
| `18` | $10,000.00 | sí | 0,50 × 10.000,00 | $5,000.00 |
| `19` | $12.55 | sí | 0,50 × 12,55 = 6,275 | $6.28 |
| `20` | $20,000.00 | sí | 0,50 × 20.000,00 | $10,000.00 |
| `21` | $23,999.98 | sí | 0,50 × 23.999,98 = 11.999,99 | $11,999.99 |
| `22` | $23,999.99 | sí | 0,50 × 23.999,99 = 11.999,995 | $12,000.00 |
| `23` | $24,000.00 | sí | 0,50 × 24.000,00 = 12.000,00 (tope) | $12,000.00 |
| `24` | $24,000.01 | sí | 0,50 × 24.000,01 = 12.000,005 → tope | $12,000.00 |
| `25` | $1,000,000.00 | sí | 0,50 × 1.000.000,00 = 500.000,00 → tope | $12,000.00 |
| `26` | $25,000.00 | sí | 0,50 × 25.000,00 = 12.500,00 → tope | $12,000.00 |
| `27` | -$1,000.00 | sí | 0,50 × (-1.000,00) = -500,00 → suelo | $0.00 |
