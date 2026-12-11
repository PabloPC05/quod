> Using Murcia_sport_veterinary_and_internet_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-MU-17 Deducciones por acceso a internet (1.Dieciocho), práctica deportiva (1.Veintidós) y gastos veterinarios (1.Veinticinco)

**Oracle ciego.** Cada valor esperado de este fichero está deducido **a mano** del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre
JSON del ticket.

Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículos **1.Dieciocho** (líneas 531-552),
**1.Veintidós** (líneas 631-644) y **1.Veinticinco** (líneas 677-688). La interfaz que se prueba es
la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/murcia.json`, con huella
`48ae91c784dc54ddd612ff2cede2b97d34aa00dd8929a01d966a73696fd5ba2b`.

## 0. Texto de los artículos (cita literal)

### Artículo 1.Dieciocho

```text
Dieciocho. Deducción por gastos por acceso a internet.

1\. Los contribuyentes que durante el ejercicio accedan a Internet mediante la contratación de líneas de alta velocidad pueden deducir el 30 % de las cantidades satisfechas, en concepto de cuota de alta y cuotas mensuales, con un límite máximo de 300 euros y según los siguientes requisitos:

a) El contribuyente deberá tener su residencia habitual en alguno de los municipios de la Región de Murcia cuya población de derecho a 31 de diciembre sea inferior a 15.000 habitantes.

b) Solo puede aplicarse en el ejercicio en que se celebre el contrato de conexión.

c) La línea de alta velocidad contratada debe estar destinada a uso exclusivo en la vivienda habitual del contribuyente y no vinculada al ejercicio de cualquier actividad empresarial o profesional.

d) No resulta de aplicación si el contrato de conexión supone simplemente un cambio de compañía prestadora del servicio y el contrato con la compañía anterior se ha realizado en otro ejercicio. Tampoco resulta de aplicación cuando se contrate la conexión a una línea de alta velocidad y el contribuyente mantenga, simultáneamente, otras líneas contratadas en ejercicios anteriores.

2\. El límite máximo de la deducción se aplica respecto a todas las cantidades satisfechas durante el ejercicio, ya correspondan a un solo contrato de conexión o a varios que se mantengan simultáneamente.

3\. Si en la misma vivienda habitual convive más de un contribuyente con derecho a la deducción, la misma se prorrateará entre todos ellos a partes iguales.

Esta deducción solo puede aplicarse una única vez por vivienda y por contribuyente, independientemente del régimen de ocupación de la citada vivienda.

Esta deducción solo puede aplicarse una única vez por vivienda y por contribuyente, independientemente del régimen de ocupación de la citada vivienda.

4\. El contribuyente deberá disponer de los justificantes acreditativos de la contratación de la línea y del pago de las cuotas del servicio.
```

### Artículo 1.Veintidós

```text
Veintidós. Deducción por gastos asociados a la práctica del deporte y actividades saludables.

1\. Los contribuyentes podrán deducir un 30 % de las cantidades satisfechas en el periodo impositivo en gastos asociados a los servicios relativos al ejercicio físico y a la práctica deportiva siguientes: los prestados en gimnasios y centros deportivos, por las cuotas de pertenencia a las federaciones deportivas, por servicios de entrenamiento prestados por técnicos y entrenadores deportivos y por la práctica de pilates y yoga.

En el caso de mayores de sesenta y cinco años la deducción ascenderá al 100 % de estas cantidades.

En ningún caso se integrarán en la base de esta deducción las cuotas estatutarias periódicas abonadas a entidades o clubes sociales o entidades deportivas sin ánimo de lucro.

Esta deducción tendrá un límite máximo anual de 150 euros. El límite de deducción se establecerá por contribuyente y los desembolsos podrán ir destinados a actividades desarrolladas por el contribuyente, su cónyuge y aquellas personas que den derecho a la aplicación de los mínimos familiares por descendientes y ascendientes.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y del ahorro no supere la cantidad de 25.000 euros en declaraciones individuales y 40.000 euros en declaraciones conjuntas.

3\. La base de esta deducción estará constituida por las cantidades justificadas con factura, que deberá cumplir las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción.
```

### Artículo 1.Veinticinco

```text
Veinticinco. Deducción por gastos veterinarios.

1\. Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de gastos por servicios veterinarios prestados a sus animales domésticos. El importe máximo de la deducción será de 100 euros.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y del ahorro no supere la cantidad de 25.000 euros en declaraciones individuales y 40.000 euros en declaraciones conjuntas.

3\. La base de esta deducción estará constituida por las cantidades justificadas mediante la correspondiente factura.
```

  <small>Se modifican los apartados 5, 10, 11, 13, 17, 18 y se añaden los apartados 19 a 25, con efectos de 1 de enero de 2025, por el art. 55.1 a 13 de la Ley 3/2025, de 23 de julio. [Ref. BOE-A-2025-16147](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-16147)</small>

  <small>Se modifican los apartados 1, 5, 11, 12, 13, 15, 16 y se añaden los apartados 17 y 18, con efectos desde el 1 de enero de 2024, por el art. 55.1 a 10 de la Ley 4/2023, de 28 de diciembre. [Ref. BOE-A-2024-2045](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-2045)</small>

## 1. Reglas deducidas del texto y convenciones aplicadas

| Precepto | Redacción del BOE | Traducción a la spec congelada | Anclaje |
| :--- | :--- | :--- | :--- |
| 1.Dieciocho.1 | «pueden deducir el 30 % de las cantidades satisfechas … con un límite máximo de 300 euros» | `coefficient = 30%`, `maximum_deduction = $300.00` | ADR 003 §1.1: el tope es del importe de la deducción |
| 1.Dieciocho.1.a) | «población de derecho a 31 de diciembre sea inferior a 15.000 habitantes» | `municipality_population < 15000` | ADR 003 §1.1, fila «inferior a U»: el valor exacto queda fuera |
| 1.Dieciocho.2 | «se aplica respecto a todas las cantidades satisfechas durante el ejercicio» | el tope de 300,00 se aplica a la suma del ejercicio, que es `internet_access_amounts` | texto literal |
| 1.Dieciocho.3 | «la misma se prorrateará entre todos ellos a partes iguales» | la **deducción** (no el tope) se divide entre `taxpayers_sharing_deduction` | texto literal, «la misma» = la deducción |
| 1.Veintidós.1 | «un 30 %» / «mayores de sesenta y cinco años … 100 %», tope «150 euros» | `coefficient = 30%` si `taxpayer_age < 65`, `100%` si `>= 65`; `maximum_deduction = $150.00` | ADR 002 y ADR 003 §1.4: «mayores de N años» es `completed_age >= N` |
| 1.Veintidós.2 / 1.Veinticinco.2 | «no supere … 25.000 euros en declaraciones individuales y 40.000 … conjuntas» | `general_tax_base + savings_tax_base <= $25,000.00` (Individual) / `<= $40,000.00` (Joint); si se supera, la deducción es `$0.00` | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| 1.Veinticinco.1 | «deducción del 30 % … El importe máximo de la deducción será de 100 euros» | `coefficient = 30%`, `maximum_deduction = $100.00` | texto literal |
| ADR 003 §3.d, §4.1 | redondeo único y suelo `$0` | toda la cadena en `decimal` y una sola conversión a `money`; cada salida acotada en `$0` | ADR 003 |

Notas de modelado que ningún caso puede contradecir:

1. **Un solo redondeo.** El porcentaje, el tope y el prorrateo se componen en `decimal` y se
   convierten a `money` una sola vez; los casos con mitad de céntimo exacta (§3.5, §4.6, §5.5)
   distinguen el redondeo único del truncamiento y del redondeo por operación (ADR 003 §3.e.1).
2. **Suelo `$0` en la salida.** Un importe satisfecho negativo (dato fuera de dominio) da `$0.00`,
   no un importe negativo (ADR 003 §4.1, regla de las deducciones de la Oleada 2).
3. **Hechos acreditados del llamador.** El ejercicio de celebración del contrato y su exclusividad
   en la vivienda habitual (1.Dieciocho.1.b a d), la naturaleza de los gastos deportivos y la
   exclusión de las cuotas estatutarias de entidades sin ánimo de lucro (1.Veintidós.1, párrafo
   tercero), la factura (1.Veintidós.3, 1.Veinticinco.3) y la unicidad por vivienda y contribuyente
   (1.Dieciocho.3) no tienen entrada en la `catala-metadata` congelada: son hechos que el llamador
   afirma. Ningún caso de este fichero los pone en cuestión.
4. **Sin escala.** Las tres deducciones son minoraciones de la cuota íntegra autonómica que entrega
   la Oleada 1: no hay tramos de escala ni columna «cuota íntegra» que comprobar en este ticket.

## 2. Art. 1.Dieciocho — acceso a Internet: 30 % con tope de 300,00 y prorrateo

`internet_access_deduction = max($0, min(30 % × internet_access_amounts, $300.00) ÷ max(taxpayers_sharing_deduction, 1))`
si `municipality_population < 15000`, y `$0.00` en caso contrario. Todos los casos de este
apartado, salvo los tres de población, declaran un municipio de 5.000 habitantes de derecho.

```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Zero_Amount:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Zero_Amount:
  # $0 de la entrada: 30 % × 0,00 = 0,00; ni el suelo ni el tope actúan.
  definition result.internet_access_amounts equals $0.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_One_Cent:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_One_Cent:
  # $0,01 de la entrada: 30 % × 0,01 = 0,003 → 0,00 al céntimo más próximo.
  definition result.internet_access_amounts equals $0.01
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Hundred:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Hundred:
  # 30 % × 100,00 = 30,00, muy por debajo del tope.
  definition result.internet_access_amounts equals $100.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Cap_Below_300:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Cap_Below_300:
  # Primer céntimo por debajo del tope: 30 % × 999,98 = 299,994 → $299.99.
  definition result.internet_access_amounts equals $999.98
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $299.99
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_999_99_Rounds_To_Cap:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_999_99_Rounds_To_Cap:
  # 30 % × 999,99 = 299,997 → 300,00 por redondeo (no por el tope). Un módulo que
  # truncara devolvería 299,99 y este caso lo delata (ADR 003 §3.e.1).
  definition result.internet_access_amounts equals $999.99
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Exactly_300:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Exactly_300:
  # Umbral del tope: 30 % × 1.000,00 = 300,00 exactos; `min` no recorta ni un céntimo.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_1000_01:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_1000_01:
  # u + 0,01 de la base del tope: 30 % × 1.000,01 = 300,003 → el tope lo deja en $300.00.
  definition result.internet_access_amounts equals $1,000.01
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_5000:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_5000:
  # 30 % × 5.000,00 = 1.500,00 → tope: $300.00. El tope es del importe de la deducción,
  # no de la base (ADR 003 §1.1).
  definition result.internet_access_amounts equals $5,000.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Population_14999:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Population_14999:
  # 14.999 < 15.000: el requisito de población se cumple y la deducción nace entera.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 14999
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Population_15000:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Population_15000:
  # «inferior a 15.000 habitantes»: el valor exacto queda fuera (ADR 003 §1.1) → $0.00,
  # aunque las cantidades y el número de contribuyentes cumplan.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 15000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Population_15001:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Population_15001:
  # 15.001 habitantes: por encima del umbral, la deducción no nace → $0.00.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 15001
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Population_Zero:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Population_Zero:
  # Extremo del censo: 0 habitantes de derecho también es «inferior a 15.000» (el texto no
  # fija un mínimo) → $300.00.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Shared_Two:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Shared_Two:
  # Dos contribuyentes con derecho en la vivienda (1.Dieciocho.3): 300,00 ÷ 2 = $150.00.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.internet_access_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Shared_Three:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Shared_Three:
  # Tres contribuyentes: 300,00 ÷ 3 = 100,00 exactos.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.internet_access_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Shared_Seven:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Shared_Seven:
  # Siete contribuyentes: 300,00 ÷ 7 = 42,857142857… → $42.86 con redondeo único.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.internet_access_deduction = $42.86
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Shared_Four:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Shared_Four:
  # 30 % × 1.200,00 = 360,00 → tope 300,00; entre cuatro: 300,00 ÷ 4 = $75.00. El tope se
  # aplica a la deducción del ejercicio y después se prorratea (1.Dieciocho.2 y .3).
  definition result.internet_access_amounts equals $1,200.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.internet_access_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Shared_Below_Cap:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Shared_Below_Cap:
  # Caso que separa las dos lecturas del prorrateo. 30 % × 600,00 = 180,00, por debajo del
  # tope; «la misma se prorrateará» (1.Dieciocho.3) prorratea la DEDUCCIÓN, no el tope:
  # 180,00 ÷ 2 = $90.00. La lectura que prorrateara el tope antes (min(180,00; 150,00) =
  # 150,00) daría $150.00; queda anotada como duda en el cierre JSON.
  definition result.internet_access_amounts equals $600.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.internet_access_deduction = $90.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Zero_Divisor:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Zero_Divisor:
  # zero_divisor: el llamador entrega 0 contribuyentes con derecho. El divisor se blinda con
  # `Integer.max of (n, 1)` (ADR 003 §3.e.2): 300,00 ÷ 1 = $300.00, sin división por cero.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Negative_Sharing:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Negative_Sharing:
  # Dato fuera de dominio: un número negativo de contribuyentes. El blindaje del divisor
  # devuelve max(−2, 1) = 1 y la deducción es 300,00 ÷ 1 = $300.00, nunca un importe negativo.
  definition result.internet_access_amounts equals $1,000.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.internet_access_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Negative_Amount:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Negative_Amount:
  # negative_money: 30 % × (−500,00) = −150,00 → suelo de $0 (ADR 003 §4.1).
  definition result.internet_access_amounts equals -$500.00
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Internet_Negative_Cent:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaInternetAccessDeduction
scope Test_Oracle_W2MU17_Internet_Negative_Cent:
  # negative_money en el céntimo: 30 % × (−0,01) = −0,003; el suelo devuelve $0,00 y no un
  # cero negativo.
  definition result.internet_access_amounts equals -$0.01
  definition result.municipality_population equals 5000
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.internet_access_deduction = $0.00
```

## 3. Art. 1.Veintidós — práctica deportiva: 30 % (100 % desde 65 años), tope de 150,00 y límite de renta

`sport_and_healthy_activities_deduction = max($0, min(coefficient × sport_expenses, $150.00))` con
`coefficient = 100%` si `taxpayer_age >= 65` y `30%` en otro caso, **solo si**
`general_tax_base + savings_tax_base <= $25,000.00` en `Individual` y `<= $40,000.00` en `Joint`;
si la suma supera el límite, la deducción es `$0.00`. Los casos que no dicen otra cosa declaran
`taxpayer_age = 40`, base general 20.000,00, base del ahorro 0,00 y declaración `Individual`
(20.000,00 ≤ 25.000,00: requisito cumplido).

```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Zero:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Zero:
  # $0 de gastos con todos los requisitos: 30 % × 0,00 = 0,00.
  definition result.sport_expenses equals $0.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_One_Cent:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_One_Cent:
  # $0,01: 30 % × 0,01 = 0,003 → 0,00.
  definition result.sport_expenses equals $0.01
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Hundred:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Hundred:
  # 30 % × 100,00 = 30,00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Cap_Below_150:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Cap_Below_150:
  # Primer céntimo por debajo del tope: 30 % × 499,98 = 149,994 → $149.99.
  definition result.sport_expenses equals $499.98
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $149.99
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Exactly_150:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Exactly_150:
  # Umbral del tope: 30 % × 500,00 = 150,00 exactos; el `min` no recorta.
  definition result.sport_expenses equals $500.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Over_150:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Over_150:
  # u + 0,01 de la base del tope: 30 % × 500,01 = 150,003 → $150.00 (el tope absorbe el
  # céntimo; no se devuelve 150,00 por redondeo sino por acotación).
  definition result.sport_expenses equals $500.01
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_1000:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_1000:
  # 30 % × 1.000,00 = 300,00 → tope de $150.00, que es «anual … por contribuyente».
  definition result.sport_expenses equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Age_64:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Age_64:
  # 64 años cumplidos: todavía NO es «mayor de sesenta y cinco años» → 30 % × 100,00 = $30.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 64
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Age_65:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Age_65:
  # Valor exacto del umbral de edad: 65 cumplidos ya es «mayor de sesenta y cinco años»
  # (ADR 002 y ADR 003 §1.4, `completed_age >= 65`) → 100 % × 100,00 = $100.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Age_66:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Age_66:
  # 66 años: sigue el 100 % → 100,00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 66
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Age_65_Below_Cap:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Age_65_Below_Cap:
  # Con el 100 % el tope muerde en 150,00 euros de gasto: 149,99 × 100 % = $149.99.
  definition result.sport_expenses equals $149.99
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $149.99
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Age_65_Exactly_150:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Age_65_Exactly_150:
  # 150,00 × 100 % = 150,00 exactos.
  definition result.sport_expenses equals $150.00
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Age_65_Over_150:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Age_65_Over_150:
  # 150,01 × 100 % = 150,01 → tope de $150.00. El 100 % no levanta el límite anual.
  definition result.sport_expenses equals $150.01
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Income_Below_Individual_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Income_Below_Individual_Limit:
  # u − 0,01 del límite individual: 24.999,99 + 0,00 = 24.999,99 ≤ 25.000,00, no supera el
  # límite → deducción viva: 30 % × 100,00 = $30.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Income_Exactly_Individual_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Income_Exactly_Individual_Limit:
  # «no supere la cantidad de 25.000 euros»: el valor exacto queda DENTRO (ADR 003 §1.1,
  # fila «no supere U») → 30 % × 100,00 = $30.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Income_Over_Individual_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Income_Over_Individual_Limit:
  # u + 0,01: 25.000,01 > 25.000,00 supera el límite → la deducción no se aplica: $0.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Income_Sum_Below_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Income_Sum_Below_Limit:
  # El límite se compara con la SUMA (1.Veintidós.2): 20.000,00 + 4.999,99 = 24.999,99 ≤
  # 25.000,00 → $30.00. Un módulo que solo mirara la base general también acertaría aquí,
  # de ahí el caso siguiente.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Income_Sum_Over_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Income_Sum_Over_Limit:
  # 20.000,00 + 5.000,01 = 25.000,01 > 25.000,00: la base general sola estaría dentro, la
  # suma no → $0.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Income_Sum_Exactly_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Income_Sum_Exactly_Limit:
  # 20.000,00 + 5.000,00 = 25.000,00 exactos, dentro del límite → $30.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Joint_Over_Individual_But_Under_Joint:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Joint_Over_Individual_But_Under_Joint:
  # 30.000,00 supera el límite individual pero no el de la conjunta (40.000,00) → con
  # `Joint` la deducción vive: 30 % × 100,00 = $30.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Individual_Same_Income_Fails:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Individual_Same_Income_Fails:
  # La misma base de 30.000,00 en `Individual` supera los 25.000,00 → $0.00. El umbral lo
  # elige la modalidad de tributación.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Joint_Below_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Joint_Below_Limit:
  # u − 0,01 del límite conjunto: 39.999,99 ≤ 40.000,00 → $30.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Joint_Exactly_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Joint_Exactly_Limit:
  # 40.000,00 exactos: «no supere» → dentro → $30.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.sport_and_healthy_activities_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Joint_Over_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Joint_Over_Limit:
  # 40.000,01 > 40.000,00 → $0.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Age_65_Income_Fails:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Age_65_Income_Fails:
  # El 100 % no exime del requisito de renta: 65 años y 25.000,01 de base → $0.00.
  definition result.sport_expenses equals $100.00
  definition result.taxpayer_age equals 65
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Negative_Expenses:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Negative_Expenses:
  # negative_money: 30 % × (−500,00) = −150,00 → suelo de $0 (ADR 003 §4.1).
  definition result.sport_expenses equals -$500.00
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Sport_Negative_Cent:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaSportAndHealthyActivitiesDeduction
scope Test_Oracle_W2MU17_Sport_Negative_Cent:
  # negative_money en el céntimo: 30 % × (−0,01) = −0,003 → $0.00, sin cero negativo.
  definition result.sport_expenses equals -$0.01
  definition result.taxpayer_age equals 40
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_and_healthy_activities_deduction = $0.00
```

## 4. Art. 1.Veinticinco — gastos veterinarios: 30 % con tope de 100,00 y límite de renta

`veterinary_expenses_deduction = max($0, min(30 % × veterinary_expenses, $100.00))`, solo si
`general_tax_base + savings_tax_base <= $25,000.00` (`Individual`) o `<= $40,000.00` (`Joint`); si
la suma supera el límite, `$0.00`. Los casos que no dicen otra cosa declaran base general
20.000,00, base del ahorro 0,00 y `Individual`.

```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Zero:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Zero:
  # $0 de gastos con el requisito de renta cumplido: 30 % × 0,00 = 0,00.
  definition result.veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_One_Cent:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_One_Cent:
  # $0,01: 30 % × 0,01 = 0,003 → 0,00.
  definition result.veterinary_expenses equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_100_01:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_100_01:
  # 30 % × 100,01 = 30,003 → $30.00. Fija que el tope de 100,00 es del importe de la
  # DEDUCCIÓN y no de la base: con 100,01 euros de gastos la deducción no toca el techo.
  definition result.veterinary_expenses equals $100.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_200:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_200:
  # 30 % × 200,00 = 60,00.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Cap_Below_100:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Cap_Below_100:
  # Primer céntimo por debajo del tope: 30 % × 333,30 = 99,99 exactos → $99.99.
  definition result.veterinary_expenses equals $333.30
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $99.99
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Rounds_To_Cap:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Rounds_To_Cap:
  # 30 % × 333,32 = 99,996 → $100.00 por redondeo (no por el tope). Un módulo que
  # truncara devolvería 99,99 y este caso lo delata (ADR 003 §3.e.1).
  definition result.veterinary_expenses equals $333.32
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Exactly_100:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Exactly_100:
  # 30 % × 333,33 = 99,999 → $100.00. El umbral de la base que hace morder el tope está en
  # 333,3333… euros, así que $100.01 de deducción no es alcanzable: lo absorbido es el tope.
  definition result.veterinary_expenses equals $333.33
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Over_Cap:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Over_Cap:
  # 30 % × 333,34 = 100,002 → el tope lo deja en $100.00.
  definition result.veterinary_expenses equals $333.34
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_1000:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_1000:
  # 30 % × 1.000,00 = 300,00 → tope de $100.00.
  definition result.veterinary_expenses equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Income_Below_Individual_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Income_Below_Individual_Limit:
  # u − 0,01: 24.999,99 ≤ 25.000,00 → 30 % × 200,00 = $60.00.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Income_Exactly_Individual_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Income_Exactly_Individual_Limit:
  # 25.000,00 exactos: «no supere» → dentro (ADR 003 §1.1) → $60.00.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Income_Over_Individual_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Income_Over_Individual_Limit:
  # 25.000,01 > 25.000,00 → la deducción no se aplica: $0.00, aunque el gasto esté facturado.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Joint_Over_Individual_But_Under_Joint:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Joint_Over_Individual_But_Under_Joint:
  # 30.000,00 con `Joint`: el límite es 40.000,00 → $60.00 (en `Individual` serían $0.00).
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Joint_Below_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Joint_Below_Limit:
  # u − 0,01 del límite conjunto: 39.999,99 ≤ 40.000,00 → $60.00.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Joint_Exactly_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Joint_Exactly_Limit:
  # 40.000,00 exactos → dentro → $60.00.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Joint_Over_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Joint_Over_Limit:
  # 40.000,01 > 40.000,00 → $0.00.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Income_Sum_Over_Limit:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Income_Sum_Over_Limit:
  # El límite se compara con la suma de las dos bases (1.Veinticinco.2): 20.000,00 +
  # 5.000,01 = 25.000,01 > 25.000,00 → $0.00.
  definition result.veterinary_expenses equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Negative_Expenses:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Negative_Expenses:
  # negative_money: 30 % × (−500,00) = −150,00 → suelo de $0 (ADR 003 §4.1).
  definition result.veterinary_expenses equals -$500.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_W2MU17_Vet_Negative_Cent:
  output result scope Murcia_sport_veterinary_and_internet_deductions.MurciaVeterinaryExpensesDeduction
scope Test_Oracle_W2MU17_Vet_Negative_Cent:
  # negative_money en el céntimo: 30 % × (−0,01) = −0,003 → $0.00, sin cero negativo.
  definition result.veterinary_expenses equals -$0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## 5. Resumen de los valores esperados y de su aritmética

| Umbral del ticket | Regla | Casos | Frontera que fija |
| :--- | :--- | :--- | :--- |
| 15.000 habitantes | `municipality_population < 15000` | §2 `Population_14999/15000/15001/Zero` | 14.999 → 300,00; 15.000 → $0.00; 15.001 → $0.00 |
| $300.00 | `min(30 % × A; 300,00) ÷ n` | §2 `Cap_Below_300`, `999_99_Rounds_To_Cap`, `Exactly_300`, `1000_01`, `5000` | A = 999,98 → $299.99; 999,99 → $300.00; 1.000,00 → $300.00; 1.000,01 → $300.00. El céntimo $300.01 no es alcanzable: el tope lo absorbe |
| $25,000.00 | `general + savings <= $25,000.00` (Individual) | §3 `Income_*`, §4 `Income_*` | 24.999,99 → deducción viva; 25.000,00 → viva; 25.000,01 → $0.00 |
| $40,000.00 | `<= $40,000.00` (Joint) | §3/§4 `Joint_*` | 39.999,99 → viva; 40.000,00 → viva; 40.000,01 → $0.00 |
| $150.00 | `min(coefficient × gastos; 150,00)` | §3 `Cap_Below_150`, `Exactly_150`, `Over_150`, `1000`, `Age_65_*` | 499,98 → $149.99; 500,00 → $150.00; 500,01 → $150.00; con 100 %, 149,99 → $149.99, 150,00 → $150.00, 150,01 → $150.00 |
| $100.00 | `min(30 % × gastos; 100,00)` | §4 `Cap_Below_100`, `Rounds_To_Cap`, `Exactly_100`, `Over_Cap`, `1000` | 333,30 → $99.99; 333,32 → $100.00; 333,33 → $100.00; 333,34 → $100.00. $100.01 no es alcanzable |
| 30 % | `coefficient = 0.30` | §2, §3 (`Age_64`), §4 | 100,00 de base → $30.00 en Internet, Deporte y Veterinaria |
| 100 % | `coefficient = 1.00` desde 65 años | §3 `Age_64/65/66` | 64 años → 30 %; 65 años → 100 %; 66 años → 100 % |
| 65 años | `taxpayer_age >= 65` | §3 `Age_64/65/66` | 100,00 de gasto: $30.00 / $100.00 / $100.00 |
| `zero_divisor` | `Integer.max of (n, 1)` | §2 `Zero_Divisor`, `Negative_Sharing` | 0 contribuyentes → $300.00; −2 contribuyentes → $300.00 |
| `negative_money` | suelo `$0` en la salida | §2/§3/§4 `Negative_*` | −$500.00 y −$0.01 → $0.00 en los tres scopes |

Casos que dependen de una lectura y no solo de la aritmética: `Internet_Shared_Below_Cap`
(prorrateo de la deducción frente a prorrateo del tope, §2) e `Internet_Shared_*` en general, donde
solo coinciden las dos lecturas cuando el tope muerde del todo (`30 % × A >= 300,00`). El resto de
los 62 casos es aritmética directa del texto fijado.
