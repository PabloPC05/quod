> Using Murcia_transitional_housing_deductions

# Tests (Oracle) — W2-MU-03 Régimen transitorio de la deducción autonómica por inversión en vivienda habitual

Casos del **Oracle ciego** del ticket `W2-MU-03` (disposición transitoria única del texto
refundido de las disposiciones legales vigentes en la Región de Murcia en materia de tributos
cedidos, Decreto Legislativo 1/2010, de 5 de noviembre; arts. 68.1 y 78 de la LIRPF en la
redacción vigente a 31 de diciembre de 2012). Cada valor esperado está calculado **a mano** desde
el texto fijado, con la aritmética escrita junto a cada caso, y **no** procede de ninguna
ejecución del módulo (`AGENTS.md` §5.2). No se ha leído ni ejecutado la implementación del Coder
ni sus tests: si un caso falla, el hallazgo es que el módulo (o la spec congelada) no reproduce el
BOE, y se escala con el cierre JSON sin tocar el caso.

- **Texto fijado**: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma `CCAA_MURCIA`, commit
  `902fb303105ff498f4a69fb57d09f814e1c0e1d5`), disposición transitoria primera (líneas
  1876–1911, antiguo apartado único) en sus apartados 1 y 4; y
  `sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md` (instantánea `LIRPF_35_2006_PRE2013`),
  art. 68.1.1.º (líneas 1852–1880) y art. 78.1 y 78.2.a) (líneas 2157–2172).
- **Interfaz probada**: la `catala-metadata` congelada en `docs/wave2_backlog/murcia.json`, con
  huella `8420064c201655a6005e4c3309c15f54b998023e0166b44de1df1b913a7454d0`.
- **Efectos**: redacción vigente a 1 de enero de 2026 en la norma murciana; el tramo autonómico se
  resuelve con la LIRPF en su redacción a 31 de diciembre de 2012, que es la que la disposición
  transitoria única.4 manda aplicar por remisión (ADR 006 §8).

## 1. El texto que fija las cuantías

### Disposición transitoria primera (antes única), apartado 1

Los contribuyentes que aplicaron las deducciones autonómicas en el Impuesto sobre la Renta de las
Personas Físicas, por adquisición o rehabilitación de vivienda habitual, establecidas para los
ejercicios 1998, 1999 y 2000 «podrán aplicar una deducción del 2% de las cantidades satisfechas en
el ejercicio por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir
vivienda habitual del contribuyente, en el territorio de la Región de Murcia, siempre que, en el
primer caso, se trate de viviendas de nueva construcción. Esta deducción será del 3% en el caso de
contribuyentes cuya base imponible general menos el mínimo personal y familiar sea inferior a
24.200 euros, siempre que la base imponible del ahorro no supere 1.800 euros. En ambos casos
deberán concurrir el resto de requisitos regulados en el artículo 1, uno, de la citada Ley 9/1999,
de 27 de diciembre».

### Disposición transitoria primera, apartado 4

«La aplicación del tramo autonómico de la deducción por inversión en vivienda habitual para los
contribuyentes que hubiesen invertido en ésta con anterioridad a 1 de enero de 2013, se realizará
en los términos y condiciones que establezca la normativa estatal reguladora del régimen
transitorio aplicable a la citada deducción».

### Art. 68.1.1.º LIRPF a 31-12-2012

«Los contribuyentes podrán deducirse el 7,5 por ciento de las cantidades satisfechas en el período
de que se trate por la adquisición o rehabilitación de la vivienda que constituya o vaya a
constituir la residencia habitual del contribuyente. […] La base máxima de esta deducción será de
9.040 euros anuales».

### Art. 78.1 y 78.2.a) LIRPF a 31-12-2012

«1. El tramo autonómico de la deducción por inversión en vivienda habitual regulada en el artículo
68.1 de esta Ley será el resultado de aplicar a la base de la deducción, de acuerdo con los
requisitos y circunstancias previstas en el mismo, los porcentajes que […] hayan sido aprobados
por la Comunidad Autónoma. 2. Si la Comunidad Autónoma no hubiese aprobado los porcentajes a que
se refiere el apartado anterior, serán de aplicación los siguientes: a) Con carácter general el
7,5 por ciento».

## 2. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud | Entrada / interno del `scope` | Operador / importe |
| :--- | :--- | :--- | :--- |
| DT 1.1 | cantidades satisfechas en el ejercicio por adquisición o rehabilitación | `housing_investment_amounts` | 2 % o 3 % de ese importe, sin otro tope |
| DT 1.1 | vivienda de nueva construcción «en el primer caso» | `new_construction_housing` | `false` → no hay deducción por adquisición |
| DT 1.1 | base imponible general menos el mínimo personal y familiar | `general_tax_base` − `state_personal_and_family_allowance` | `<` 24.200 («sea inferior a») |
| DT 1.1 | base imponible del ahorro | `savings_tax_base` | `<=` 1.800 («no supere») |
| DT 1.1 | tipo aplicable | interno `coefficient` | 3 % si se cumplen las dos condiciones; si no, 2 % |
| DT 1.4 + art. 78.2.a) | tramo autonómico de la deducción estatal | `MurciaPre2013HousingDeduction.housing_investment_amounts` | 7,5 % de la base |
| Art. 68.1.1.º | base máxima de la deducción | interno `maximum_deduction_base` | 9.040,00 |
| ADR 003 §4.1 | suelo de la deducción | salida | `$0` |

## 3. Las lecturas que se prueban (y por qué)

1. **«sea inferior a 24.200 euros» es `<` y el umbral exacto queda fuera del 3 %.** ADR 003 §1.1
   traduce «inferior a U» como `< U`: con base general menos mínimo de 24.200,00 exactos la
   deducción es del 2 % (§4.2), y sólo 24.199,99 entra en el 3 % (§4.1). El céntimo de más (24.200,01)
   vuelve al 2 % (§4.3).
2. **«no supere 1.800 euros» es `<=` y el umbral exacto queda dentro.** ADR 003 §1.1 traduce «no
   supere U» como `<= U`: la base del ahorro de 1.800,00 exactos mantiene el 3 % (§5.2) y 1.800,01
   lo pierde (§5.3).
3. **Las dos condiciones del 3 % se exigen a la vez.** El texto encadena «siempre que»: base general
   menos mínimo por debajo del umbral **y** base del ahorro sin superar el suyo. Con la base del
   ahorro en el umbral pero la base general por encima, el tipo es el 2 % (§5.4).
4. **El mínimo personal y familiar se resta de la base imponible general, no de la base del
   ahorro ni del importe invertido.** La DT dice «cuya base imponible general menos el mínimo
   personal y familiar»: los casos §4.4 a §4.6 fijan la resta con el mismo importe invertido y el
   mismo ahorro, y una base general de 30.000,00 que cruza el umbral según el mínimo (5.800,01 →
   24.199,99 → 3 %; 5.800,00 → 24.200,00 → 2 %; 5.799,99 → 24.200,01 → 2 %).
5. **El 2 % del apartado 1 no lleva la base máxima de 9.040,00 del art. 68.1.1.º.** Esa base máxima
   pertenece a la deducción estatal del art. 68.1 —y por eso se aplica al tramo autonómico del
   apartado 4, que se calcula «en los términos y condiciones» de la normativa estatal—, mientras
   que el apartado 1 define su base como «las cantidades satisfechas en el ejercicio» sin tope
   alguno. Los casos §6.1 a §6.3 recorren la frontera de 9.040,00 en el 3 % (271,20 / 271,20 /
   271,20, sin salto) y §6.4 y §6.5 la superan con 20.000,00 invertidos (600,00 y 400,00, no
   271,20): un módulo que aplicara el tope a las dos deducciones fallaría en §6.4.
6. **«siempre que, en el primer caso, se trate de viviendas de nueva construcción» es una condición
   de la deducción por adquisición.** Con `new_construction_housing` falso no hay deducción (§7.1 y
   §7.2, en las dos ramas de tipo). El llamador acredita el hecho; el `scope` lo consume como
   condición (ADR 003 §4.2). Ver la duda D-2 del cierre: la interfaz congelada no permite declarar
   una rehabilitación sin adquisición.
7. **El porcentaje se aplica una sola vez sobre las cantidades y se redondea al céntimo una sola
   vez** (ADR 003 §3.d). Los casos §8.1 a §8.6 fijan el céntimo con productos de fracción no exacta:
   12.345,67 × 3 % = 370,3701 → 370,37; 12.345,67 × 2 % = 246,9134 → 246,91; 3.333,33 × 3 % =
   99,9999 → 100,00; 0,33 × 2 % = 0,0066 → 0,01; 0,16 × 3 % = 0,0048 → 0,00.
8. **Suelo `$0` (ADR 003 §4.1)**: un importe negativo no genera deducción negativa (§9.3, §9.4 y
   §10.4). Con importe cero la deducción es cero (§9.1, §9.2 y §10.1) y con un céntimo invertido el
   producto (0,0003 y 0,00075) se redondea a cero (§9.2 y §10.2).
9. **El tramo autonómico del apartado 4 es el 7,5 % del art. 78.2.a) sobre las cantidades, con la
   base máxima de 9.040,00** (ADR 006 §8). El texto fijado de Murcia no aprueba un porcentaje de
   ese tramo: la deducción del art. 1.Uno es propia, con sus requisitos, y el apartado 2 remite a
   ella por separado. Los casos §10.5 a §10.7 recorren la frontera de 9.040,00 (9.039,99 → 677,99925
   → 678,00; 9.040,00 → 678,00; 9.040,01 → tope 9.040,00 → 678,00) y los dos casos de control del
   ADR están en §10.8 (12.000,00 → 678,00) y §10.9 (5.000,00 → 375,00).
10. **No hay escala autonómica en este ticket.** Los artículos del ticket (DT única, arts. 68.1 y
    78 LIRPF) no contienen ningún cuadro de tramos ni columna «cuota íntegra»: la comprobación de
    límites de tramo de ADR 003 §1.2 no tiene aquí objeto, y por eso no hay caso que la ejerza.
11. **No hay `label` ni `exception` en el texto de estos preceptos.** El 2 % y el 3 % no son una
    cadena de excepciones sino dos tipos alternativos seleccionados por una conjunción de
    condiciones; la única condición previa del apartado 1 («viviendas de nueva construcción») se
    modela como puerta del hecho, no como excepción. No hay, por tanto, precedencia entre etiquetas
    que probar (AGENTS.md §1.2: las excepciones legales se modelan con `label`/`exception` y aquí
    el BOE no crea ninguna).

## 4. Art. 68.1 / DT 1.1 — la base general menos el mínimo frente a 24.200,00

Umbral `u` = 24.200,00 €. En todos los casos el importe invertido es 10.000,00 €, que da 2 % →
200,00 y 3 % → 300,00: los dos tipos se distinguen al céntimo.

| Caso | Base general | Mínimo | Base − mínimo | Ahorro | Tipo | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| §4.1 | 24.199,99 | 0,00 | 24.199,99 | 0,00 | 3 % | 300,00 |
| §4.2 | 24.200,00 | 0,00 | 24.200,00 | 0,00 | 2 % | 200,00 |
| §4.3 | 24.200,01 | 0,00 | 24.200,01 | 0,00 | 2 % | 200,00 |
| §4.4 | 30.000,00 | 5.800,01 | 24.199,99 | 0,00 | 3 % | 300,00 |
| §4.5 | 30.000,00 | 5.800,00 | 24.200,00 | 0,00 | 2 % | 200,00 |
| §4.6 | 30.000,00 | 5.799,99 | 24.200,01 | 0,00 | 2 % | 200,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Base_After_Allowance_Below_24200:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Base_After_Allowance_Below_24200:
  # u - 0,01 del umbral: 24.199,99 < 24.200,00 y ahorro 0,00 <= 1.800,00 → 3 %.
  # 10.000,00 × 3 % = 300,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Base_After_Allowance_At_24200:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Base_After_Allowance_At_24200:
  # u del umbral: 24.200,00 no es «inferior a 24.200 euros», así que el tipo es el 2 %.
  # 10.000,00 × 2 % = 200,00. Si el módulo usara <= saldría 300,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Base_After_Allowance_Over_24200:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Base_After_Allowance_Over_24200:
  # u + 0,01 del umbral: 24.200,01 → 2 %. 10.000,00 × 2 % = 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,200.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Allowance_Subtracted_Below_24200:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Allowance_Subtracted_Below_24200:
  # La DT resta el mínimo de la base general: 30.000,00 - 5.800,01 = 24.199,99 < 24.200,00 → 3 %.
  # 10.000,00 × 3 % = 300,00. Sin restar el mínimo saldría 2 % = 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.state_personal_and_family_allowance equals $5,800.01
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Allowance_Subtracted_At_24200:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Allowance_Subtracted_At_24200:
  # 30.000,00 - 5.800,00 = 24.200,00 exactos → no es inferior → 2 %.
  # 10.000,00 × 2 % = 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.state_personal_and_family_allowance equals $5,800.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Allowance_Subtracted_Over_24200:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Allowance_Subtracted_Over_24200:
  # 30.000,00 - 5.799,99 = 24.200,01 → 2 %. 10.000,00 × 2 % = 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.state_personal_and_family_allowance equals $5,799.99
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

## 5. DT 1.1 — la base del ahorro frente a 1.800,00

Umbral `u` = 1.800,00 €. La base general menos el mínimo se deja en 24.199,99 (3 %) salvo en §5.4.
Importe invertido 10.000,00 € en todos: 3 % → 300,00 y 2 % → 200,00.

| Caso | Ahorro | Base − mínimo | Tipo | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| §5.1 | 1.799,99 | 24.199,99 | 3 % | 300,00 |
| §5.2 | 1.800,00 | 24.199,99 | 3 % | 300,00 |
| §5.3 | 1.800,01 | 24.199,99 | 2 % | 200,00 |
| §5.4 | 1.800,00 | 24.200,00 | 2 % | 200,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Savings_Below_1800:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Savings_Below_1800:
  # u - 0,01 del umbral del ahorro: 1.799,99 <= 1.800,00 → 3 %.
  # 10.000,00 × 3 % = 300,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $1,799.99
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Savings_At_1800:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Savings_At_1800:
  # u del umbral del ahorro: «no supere 1.800 euros» admite el valor exacto (ADR 003 §1.1, <=).
  # 1.800,00 <= 1.800,00 → 3 %. 10.000,00 × 3 % = 300,00. Con < saldría 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $1,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Savings_Over_1800:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Savings_Over_1800:
  # u + 0,01 del umbral del ahorro: 1.800,01 supera el límite → 2 %.
  # 10.000,00 × 2 % = 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $1,800.01
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Savings_At_But_General_Over:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Savings_At_But_General_Over:
  # Las dos condiciones se exigen a la vez («siempre que»): el ahorro está en el umbral
  # (1.800,00 <= 1.800,00) pero la base general menos el mínimo es 24.200,00, que no es
  # inferior al umbral → 2 %. 10.000,00 × 2 % = 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $1,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

## 6. DT 1.1 — el 2 % y el 3 % no llevan la base máxima de 9.040,00 del art. 68.1.1.º

Frontera de 9.040,00 € aplicada al importe invertido, con el 3 % concedido
(base general 24.199,99 y ahorro 0,00). Cuentas: 9.039,99 × 3 % = 271,1997 → 271,20;
9.040,00 × 3 % = 271,20; 9.040,01 × 3 % = 271,2003 → 271,20; y con 20.000,00 invertidos,
3 % → 600,00 y 2 % → 400,00 (271,20 sería el resultado de aplicar el tope del art. 68.1.1.º, que
el apartado 1 de la DT no recoge).

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Amount_Below_9040:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Amount_Below_9040:
  # u - 0,01 de la base máxima estatal, con 3 %: 9.039,99 × 3 % = 271,1997 → 271,20.
  definition result.housing_investment_amounts equals $9,039.99
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $271.20
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Amount_At_9040:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Amount_At_9040:
  # u de la base máxima estatal: 9.040,00 × 3 % = 271,20 exactos.
  definition result.housing_investment_amounts equals $9,040.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $271.20
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Amount_Over_9040:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Amount_Over_9040:
  # u + 0,01: 9.040,01 × 3 % = 271,2003 → 271,20. La deducción del apartado 1 no tiene tope:
  # el importe satisface el 3 % completo y no se recorta a la base de 9.040,00.
  definition result.housing_investment_amounts equals $9,040.01
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $271.20
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Amount_20000_Three_Percent:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Amount_20000_Three_Percent:
  # 20.000,00 = 2 × 9.040,00 + 1.920,00: si el apartado 1 arrastrara la base máxima estatal
  # saldría 271,20. El texto no la recoge, así que 20.000,00 × 3 % = 600,00.
  definition result.housing_investment_amounts equals $20,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Amount_20000_Two_Percent:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Amount_20000_Two_Percent:
  # Mismo importe en la rama del 2 %: 20.000,00 × 2 % = 400,00.
  definition result.housing_investment_amounts equals $20,000.00
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $400.00
```

## 7. DT 1.1 — «viviendas de nueva construcción»

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Not_New_Construction_Three_Percent_Branch:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Not_New_Construction_Three_Percent_Branch:
  # «siempre que, en el primer caso, se trate de viviendas de nueva construcción»: con el hecho
  # sin acreditar no nace la deducción por adquisición, aunque se cumplan los dos umbrales del
  # 3 %. 0,00, no 300,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals false
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Not_New_Construction_Two_Percent_Branch:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Not_New_Construction_Two_Percent_Branch:
  # La condición del «primer caso» no depende del tipo: con 2 % concedido y el hecho sin
  # acreditar, la deducción sigue siendo 0,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals false
  assertion result.transitional_housing_deduction = $0.00
```

## 8. DT 1.1 — un solo redondeo al céntimo (ADR 003 §3.d)

| Caso | Importe | Tipo | Producto exacto | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| §8.1 | 12.345,67 | 3 % | 370,3701 | 370,37 |
| §8.2 | 12.345,67 | 2 % | 246,9134 | 246,91 |
| §8.3 | 3.333,33 | 3 % | 99,9999 | 100,00 |
| §8.4 | 0,33 | 2 % | 0,0066 | 0,01 |
| §8.5 | 0,16 | 3 % | 0,0048 | 0,00 |
| §8.6 | 100.000,00 | 2 % | 2.000,00 | 2.000,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Rounding_Three_Percent:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Rounding_Three_Percent:
  # 12.345,67 × 3 % = 370,3701 → 370,37 (un solo redondeo, al final).
  definition result.housing_investment_amounts equals $12,345.67
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $370.37
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Rounding_Two_Percent:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Rounding_Two_Percent:
  # 12.345,67 × 2 % = 246,9134 → 246,91.
  definition result.housing_investment_amounts equals $12,345.67
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Rounding_Up_To_Whole_Euro:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Rounding_Up_To_Whole_Euro:
  # 3.333,33 × 3 % = 99,9999 → 100,00. Fija que el producto se redondea al céntimo y no se
  # trunca (sería 99,99).
  definition result.housing_investment_amounts equals $3,333.33
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Rounding_Up_To_One_Cent:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Rounding_Up_To_One_Cent:
  # 0,33 × 2 % = 0,0066 → 0,01 (el céntimo más próximo, no cero por truncamiento).
  definition result.housing_investment_amounts equals $0.33
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Rounding_Down_To_Zero:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Rounding_Down_To_Zero:
  # 0,16 × 3 % = 0,0048 → 0,00.
  definition result.housing_investment_amounts equals $0.16
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Two_Percent_Exact_On_Large_Amount:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Two_Percent_Exact_On_Large_Amount:
  # El tipo del caso general es exactamente el 2 % del texto: 100.000,00 × 2 % = 2.000,00.
  # Un 3 % aplicado por error daría 3.000,00.
  definition result.housing_investment_amounts equals $100,000.00
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Three_Percent_Exact_On_Large_Amount:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Three_Percent_Exact_On_Large_Amount:
  # El tipo incrementado es exactamente el 3 %: 100.000,00 × 3 % = 3.000,00.
  definition result.housing_investment_amounts equals $100,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $1,800.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $3,000.00
```

## 9. DT 1.1 — el cero, el céntimo y los importes negativos (clase `negative_money`)

| Caso | Importe | Base − mínimo | Ahorro | Tipo | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| §9.1 | 0,00 | 24.199,99 | 0,00 | 3 % | 0,00 |
| §9.2 | 0,01 | 24.199,99 | 0,00 | 3 % | 0,00 |
| §9.3 | −2.000,00 | 24.199,99 | 0,00 | 3 % | 0,00 |
| §9.4 | −0,01 | 24.200,00 | 0,00 | 2 % | 0,00 |
| §9.5 | 10.000,00 | −5.000,00 | 0,00 | 3 % | 300,00 |
| §9.6 | 10.000,00 | −2.000,00 (mínimo > base) | 0,00 | 3 % | 300,00 |
| §9.7 | 10.000,00 | 24.200,00 (mínimo negativo) | 0,00 | 2 % | 200,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Zero_Amount:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Zero_Amount:
  # Frontera inferior del importe: 0,00 × 3 % = 0,00.
  definition result.housing_investment_amounts equals $0.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_One_Cent_Amount:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_One_Cent_Amount:
  # 0,01 × 3 % = 0,0003 → 0,00 al céntimo.
  definition result.housing_investment_amounts equals $0.01
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Negative_Amount_Three_Percent:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Negative_Amount_Three_Percent:
  # Importe negativo literal (-2.000,00) con el 3 % concedido: el suelo de $0 de ADR 003 §4.1
  # impide la deducción negativa, y «cantidades satisfechas» no admite signo. Esperado 0,00;
  # un 3 % sin suelo daría -60,00.
  definition result.housing_investment_amounts equals -$2,000.00
  definition result.general_tax_base equals $24,199.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Negative_One_Cent_Two_Percent:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Negative_One_Cent_Two_Percent:
  # Importe -0,01 en la rama del 2 %: 0,00 por el suelo, no -0,0002 redondeado.
  definition result.housing_investment_amounts equals -$0.01
  definition result.general_tax_base equals $24,200.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Negative_General_Base:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Negative_General_Base:
  # Base imponible general negativa (-5.000,00, art. 48 LIRPF): -5.000,00 - 0,00 = -5.000,00
  # es inferior a 24.200,00 y el ahorro es 0,00 <= 1.800,00 → 3 %.
  # 10.000,00 × 3 % = 300,00. Igual con el interno acotado en $0.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals -$5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Allowance_Over_General_Base:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Allowance_Over_General_Base:
  # El mínimo personal y familiar (22.000,00) supera la base general (20.000,00) y la resta da
  # -2.000,00, inferior a 24.200,00 → 3 %. 10.000,00 × 3 % = 300,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $22,000.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Negative_Allowance:
  output result scope Murcia_transitional_housing_deductions.MurciaTransitionalHousingDeduction
scope Test_Oracle_Murcia_W2MU03_Negative_Allowance:
  # Mínimo negativo (-4.200,00): 20.000,00 - (-4.200,00) = 24.200,00, que no es inferior
  # → 2 %. 10.000,00 × 2 % = 200,00.
  definition result.housing_investment_amounts equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals -$4,200.00
  definition result.savings_tax_base equals $0.00
  definition result.new_construction_housing equals true
  assertion result.transitional_housing_deduction = $200.00
```

## 10. DT 1.4 y art. 78.2.a) — el 7,5 % con la base máxima de 9.040,00

Base = `min(cantidades, 9.040,00)`; deducción = 7,5 % de la base, redondeada una sola vez al
céntimo y con suelo `$0`.

| Caso | Cantidades | Base | Producto exacto | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| §10.1 | 0,00 | 0,00 | 0 | 0,00 |
| §10.2 | 0,01 | 0,01 | 0,00075 | 0,00 |
| §10.3 | −1,00 | 0,00 (suelo) | — | 0,00 |
| §10.4 | −12.000,00 | 0,00 (suelo) | — | 0,00 |
| §10.5 | 9.039,99 | 9.039,99 | 677,99925 | 678,00 |
| §10.6 | 9.040,00 | 9.040,00 | 678,00 | 678,00 |
| §10.7 | 9.040,01 | 9.040,00 | 678,00 | 678,00 |
| §10.8 | 12.000,00 | 9.040,00 | 678,00 | 678,00 |
| §10.9 | 5.000,00 | 5.000,00 | 375,00 | 375,00 |
| §10.10 | 2.000,00 | 2.000,00 | 150,00 | 150,00 |
| §10.11 | 4.000,00 | 4.000,00 | 300,00 | 300,00 |
| §10.12 | 1.234,56 | 1.234,56 | 92,592 | 92,59 |
| §10.13 | 1.333,33 | 1.333,33 | 99,99975 | 100,00 |

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Zero_Amount:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Zero_Amount:
  # 7,5 % × 0,00 = 0,00.
  definition result.housing_investment_amounts equals $0.00
  assertion result.pre2013_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_One_Cent_Amount:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_One_Cent_Amount:
  # 7,5 % × 0,01 = 0,00075 → 0,00.
  definition result.housing_investment_amounts equals $0.01
  assertion result.pre2013_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Negative_One_Euro:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Negative_One_Euro:
  # Importe negativo literal (-1,00): suelo de $0 (ADR 003 §4.1). Un 7,5 % sin suelo daría
  # -0,075 → -0,08.
  definition result.housing_investment_amounts equals -$1.00
  assertion result.pre2013_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Negative_Twelve_Thousand:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Negative_Twelve_Thousand:
  # -12.000,00: el suelo manda sobre el tope de la base máxima y sobre el producto.
  definition result.housing_investment_amounts equals -$12,000.00
  assertion result.pre2013_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Below_Maximum_Base:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Below_Maximum_Base:
  # u - 0,01 de la base máxima del art. 68.1.1.º: 9.039,99 × 7,5 % = 677,99925 → 678,00.
  definition result.housing_investment_amounts equals $9,039.99
  assertion result.pre2013_housing_deduction = $678.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_At_Maximum_Base:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_At_Maximum_Base:
  # u de la base máxima: 9.040,00 × 7,5 % = 678,00 exactos.
  definition result.housing_investment_amounts equals $9,040.00
  assertion result.pre2013_housing_deduction = $678.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Over_Maximum_Base:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Over_Maximum_Base:
  # u + 0,01: 9.040,01 se acota a la base máxima 9.040,00 → 678,00, no 678,00075.
  definition result.housing_investment_amounts equals $9,040.01
  assertion result.pre2013_housing_deduction = $678.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_ADR006_Control_12000:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_ADR006_Control_12000:
  # Caso de control del ADR 006 §8: base = min(12.000,00; 9.040,00) = 9.040,00 y
  # 9.040,00 × 7,5 % = 678,00. Sin el tope saldría 900,00.
  definition result.housing_investment_amounts equals $12,000.00
  assertion result.pre2013_housing_deduction = $678.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_ADR006_Control_5000:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_ADR006_Control_5000:
  # Caso de control del ADR 006 §8: 5.000,00 × 7,5 % = 375,00.
  definition result.housing_investment_amounts equals $5,000.00
  assertion result.pre2013_housing_deduction = $375.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Two_Thousand:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Two_Thousand:
  # 2.000,00 × 7,5 % = 150,00 exactos, muy por debajo del tope.
  definition result.housing_investment_amounts equals $2,000.00
  assertion result.pre2013_housing_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Four_Thousand:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Four_Thousand:
  # 4.000,00 × 7,5 % = 300,00 exactos. Con el 5 % del art. 1.Uno de Murcia saldría 200,00: el
  # apartado 4 remite el tramo a la normativa estatal, no al tipo de la deducción autonómica.
  definition result.housing_investment_amounts equals $4,000.00
  assertion result.pre2013_housing_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Rounding:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Rounding:
  # 1.234,56 × 7,5 % = 92,592 → 92,59 (un solo redondeo al céntimo).
  definition result.housing_investment_amounts equals $1,234.56
  assertion result.pre2013_housing_deduction = $92.59
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU03_Pre2013_Rounding_Up_To_Whole_Euro:
  output result scope Murcia_transitional_housing_deductions.MurciaPre2013HousingDeduction
scope Test_Oracle_Murcia_W2MU03_Pre2013_Rounding_Up_To_Whole_Euro:
  # 1.333,33 × 7,5 % = 99,99975 → 100,00. Truncar daría 99,99.
  definition result.housing_investment_amounts equals $1,333.33
  assertion result.pre2013_housing_deduction = $100.00
```

## 11. Cierre

- **Cobertura de umbrales del backlog**: 24.200,00 (§4), 1.800,00 (§5) y 9.040,00 (§6 y §10) en
  `u-0,01`, `u` y `u+0,01`; 2 %, 3 % y 7,5 % fijados por el importe esperado de cada rama (los dos
  casos de 100.000,00 del §8 y todo el §10).
- **Clases de borde**: `negative_money` en §9.3, §9.4, §9.5, §9.6, §9.7, §10.3 y §10.4. El ticket
  no declara `zero_divisor` (no hay divisores en estos preceptos), ni `empty_and_singleton_list`
  (no hay listas de entrada), ni `boundary_dates` (no hay plazos ni fechas de devengo en el
  contrato congelado).
- **Discrepancias con el BOE**: ninguna detectada en la spec congelada. Las dudas abiertas van al
  cierre JSON (`docs/ticket_reports/W2-MU-03__oracle.json`).
