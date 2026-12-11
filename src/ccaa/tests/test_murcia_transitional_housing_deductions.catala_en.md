> Using Murcia_transitional_housing_deductions
> Using Fiscal_types

# Tests (Coder) — W2-MU-03. Régimen transitorio de la deducción autonómica por inversión en vivienda habitual

Los umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`) y las
dos bases de la deducción en `$0` y `$0.01`, con los importes calculados a mano desde el texto legal:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$24,200.00` | disposición transitoria única.1, «base imponible general menos el mínimo personal y familiar sea inferior a 24.200 euros» | `general_base_after_allowance` del apartado 1 | 3 % con 24.199,99 (29.999,99 de base general menos 5.800,00 de mínimo); 2 % con 24.200,00 y con 24.200,01: 300,00 y 200,00 euros sobre 10.000,00 satisfechos |
| `$1,800.00` | disposición transitoria única.1, «la base imponible del ahorro no supere 1.800 euros» | `increased_rate_applies` del apartado 1 | tipo incrementado con 1.799,99 y con 1.800,00; tipo general con 1.800,01 |
| `$9,040.00` | art. 68.1.1.º LIRPF a 31-12-2012, «La base máxima de esta deducción será de 9.040 euros anuales» | base de la deducción del apartado 4 | 677,99925 y 678,00 euros en los tres puntos, todos 678,00; el tope se ve en 12.000,00 (678,00 y no 900,00) |
| `2 %` | disposición transitoria única.1 | tipo del apartado 1 fuera del supuesto del 3 % | 10.000,00 satisfechos dan 200,00 euros |
| `3 %` | disposición transitoria única.1 | tipo del apartado 1 dentro del supuesto incrementado | 10.000,00 satisfechos dan 300,00 euros |
| `7,5 %` | art. 78.2.a) LIRPF a 31-12-2012, «Con carácter general el 7,5 por ciento» | tipo del apartado 4, por debajo de la base máxima | 6.000,00 satisfechos dan 450,00 euros (con el 7 % darían 420,00 y con el 10 % del art. 78.2.b), 600,00) |

El umbral `$0` se prueba en los dos scopes en `$0` y en `$0.01`: ni el 2, el 3 ni el 7,5 por 100 de un
céntimo llegan al céntimo de deducción y las dos salidas quedan en `$0.00`.

La clase de entrada del ticket se cubre así:

- `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la
  deducción se acota en `$0` porque ninguna deducción en cuota puede ser negativa (ADR 003 §4.1). Una
  base imponible general negativa —supuesto legal de los arts. 48.a y 50.3 LIRPF— se conserva con su
  signo, de modo que la resta del mínimo da un importe negativo que sigue siendo inferior a 24.200
  euros y el tipo incrementado se aplica con normalidad.

## 1. Disposición transitoria única.1 — umbral de 24.200 euros

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_General_24200_Frontera_Inferior:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_General_24200_Frontera_Inferior:
  # 29.999,99 - 5.800,00 = 24.199,99 < 24.200,00 y base del ahorro 0,00 <= 1.800,00: 3 % de 10.000,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_General_24200_Frontera_Exacta:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_General_24200_Frontera_Exacta:
  # 30.000,00 - 5.800,00 = 24.200,00: el precepto pide «inferior a», así que ya no hay tipo incrementado: 2 %.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_General_24200_Frontera_Superior:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_General_24200_Frontera_Superior:
  # 30.000,01 - 5.800,00 = 24.200,01: por encima del umbral, 2 % de 10.000,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Frontera_24200_U_Menos_Literal:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Frontera_24200_U_Menos_Literal:
  # Frontera inferior del umbral con la diferencia del precepto en un solo importe:
  # 24.199,99 - 0,00 = 24.199,99 es inferior a 24.200,00, así que el 3 % del apartado 1 se
  # aplica sobre los 10.000,00 euros satisfechos.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Frontera_24200_U_Mas_Literal:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Frontera_24200_U_Mas_Literal:
  # Frontera superior del mismo umbral: 24.200,01 - 0,00 no es inferior a 24.200,00 y el tipo
  # vuelve al 2 % general del apartado 1, 200,00 euros sobre 10.000,00 satisfechos.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,200.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

## 2. Disposición transitoria única.1 — umbral de 1.800 euros de base del ahorro

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_Ahorro_1800_Frontera_Inferior:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_Ahorro_1800_Frontera_Inferior:
  # Base del ahorro 1.799,99 «no supera» 1.800,00 y la base general tras el mínimo es 24.199,99: 3 %.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $1,799.99
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_Ahorro_1800_Frontera_Exacta:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_Ahorro_1800_Frontera_Exacta:
  # «No supere 1.800 euros» es `<=`: 1.800,00 exactos todavía permiten el 3 % (300,00 y no 200,00).
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $1,800.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_Ahorro_1800_Frontera_Superior:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_Ahorro_1800_Frontera_Superior:
  # 1.800,01 supera el límite de la base del ahorro: tipo general del 2 %, 200,00 euros.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $1,800.01
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

## 3. Disposición transitoria única.1 — base `$0`, `$0.01`, nueva construcción y negativos

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_Cero:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_Cero:
  # Cantidad satisfecha 0,00 con el tipo incrementado: la deducción es 0,00.
  definition result.housing_investment_amounts equals $0.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_Un_Centimo:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_Un_Centimo:
  # 3 % de 0,01 = 0,0003: no llega al céntimo de deducción.
  definition result.housing_investment_amounts equals $0.01
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Sin_Nueva_Construccion:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Sin_Nueva_Construccion:
  # «siempre que, en el primer caso, se trate de viviendas de nueva construcción»: sin el hecho acreditado no hay deducción.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals false
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Cantidad_Satisfecha_Negativa:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Cantidad_Satisfecha_Negativa:
  # Cantidad satisfecha fuera de dominio (negativa): la deducción se acota en 0,00 (ADR 003 §4.1).
  definition result.housing_investment_amounts equals -$2,000.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado1_Base_General_Negativa:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction

scope Test_W2MU03_Apartado1_Base_General_Negativa:
  # Base imponible general negativa (arts. 48.a y 50.3 LIRPF): -1.000,00 - 5.800,00 = -6.800,00, que
  # sigue siendo inferior a 24.200,00, así que el 3 % se aplica con normalidad sobre 10.000,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

## 4. Disposición transitoria única.4 — base máxima de 9.040 euros del art. 68.1.1.º

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Base_Maxima_9040_Frontera_Inferior:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Base_Maxima_9040_Frontera_Inferior:
  # 7,5 % de 9.039,99 = 677,99925 -> 678,00 euros.
  definition result.housing_investment_amounts equals $9,039.99
  assertion result.pre2013_housing_deduction = $678.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Base_Maxima_9040_Frontera_Exacta:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Base_Maxima_9040_Frontera_Exacta:
  # 7,5 % de la base máxima 9.040,00 = 678,00 euros exactos.
  definition result.housing_investment_amounts equals $9,040.00
  assertion result.pre2013_housing_deduction = $678.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Base_Maxima_9040_Frontera_Superior:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Base_Maxima_9040_Frontera_Superior:
  # 9.040,01 supera la base máxima: la base se acota en 9.040,00 y la deducción sigue siendo 678,00.
  definition result.housing_investment_amounts equals $9,040.01
  assertion result.pre2013_housing_deduction = $678.00
```

## 5. Disposición transitoria única.4 — tipo del 7,5 por 100 y casos de control

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Base_Maxima_Acota_En_12000:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Base_Maxima_Acota_En_12000:
  # Caso de control del ADR 006 §8: 12.000,00 satisfechos, base min(12.000,00; 9.040,00) = 9.040,00 y
  # deducción 7,5 % x 9.040,00 = 678,00, no el 7,5 % de 12.000,00 (900,00).
  definition result.housing_investment_amounts equals $12,000.00
  assertion result.pre2013_housing_deduction = $678.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Porcentaje_Siete_Y_Medio:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Porcentaje_Siete_Y_Medio:
  # Art. 78.2.a) LIRPF a 31-12-2012 bajo la base máxima: 7,5 % de 6.000,00 = 450,00 (con el 7 %
  # serían 420,00 y con el 10 % del art. 78.2.b), 600,00).
  definition result.housing_investment_amounts equals $6,000.00
  assertion result.pre2013_housing_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Caso_De_Control_5000:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Caso_De_Control_5000:
  # Caso de control del ADR 006 §8: 5.000,00 satisfechos dan 7,5 % x 5.000,00 = 375,00 euros.
  definition result.housing_investment_amounts equals $5,000.00
  assertion result.pre2013_housing_deduction = $375.00
```

## 6. Disposición transitoria única.4 — base `$0`, `$0.01` y negativos

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Base_Cero:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Base_Cero:
  # Sin cantidades satisfechas no hay deducción.
  definition result.housing_investment_amounts equals $0.00
  assertion result.pre2013_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Base_Un_Centimo:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Base_Un_Centimo:
  # 7,5 % de 0,01 = 0,00075: no llega al céntimo de deducción.
  definition result.housing_investment_amounts equals $0.01
  assertion result.pre2013_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU03_Apartado4_Cantidad_Satisfecha_Negativa:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction

scope Test_W2MU03_Apartado4_Cantidad_Satisfecha_Negativa:
  # Cantidad satisfecha fuera de dominio (negativa): la deducción se acota en 0,00 (ADR 003 §4.1).
  definition result.housing_investment_amounts equals -$1,000.00
  assertion result.pre2013_housing_deduction = $0.00
```
