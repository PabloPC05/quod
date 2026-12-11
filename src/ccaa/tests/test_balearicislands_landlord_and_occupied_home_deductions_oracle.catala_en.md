> Using BalearicIslands_landlord_and_occupied_home_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-05 Deducciones del arrendador de vivienda permanente y por gastos de vivienda ocupada ilegalmente o con lanzamiento suspendido

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo **4 quater** (líneas 424-457) y artículo
**4 sexties** (líneas 482-503). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner, con huella
`2d09fa4edcb1e34ef0fb63298ac4a96cdf9d8b5a0a957269b9454ccb8222afec`: cuatro scopes
(`BalearicIslandsLandlordInsurancePremiumDeduction`, `BalearicIslandsLandlordExpensesDeduction`,
`BalearicIslandsLeaseRenewalDeduction` y `BalearicIslandsIllegallyOccupiedHomeDeduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Artículo 4 quater — Deducciones para el arrendador (líneas 424-457)

```text
###### Artículo 4 quater. Deducciones para el arrendador de bienes inmuebles destinados a vivienda permanente en el territorio de las Illes Balears.

1\. Se establece una deducción en la cuota íntegra autonómica por la cuantía correspondiente al 75 % de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de primas de seguros que cubran total o parcialmente el impago de las rentas a que el contribuyente tenga derecho por razón del arrendamiento a terceros de uno o varios inmuebles situados en las Illes Balears destinados a vivienda, con un máximo de 440 euros anuales, siempre que se cumplan los siguientes requisitos:

a) Que la duración inicial del contrato de arrendamiento de la vivienda con un mismo arrendatario sea igual o superior a un año, sin perjuicio de las prórrogas obligatorias para el arrendador reguladas en el artículo 9 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos.

b) Que se haya constituido el depósito de la fianza a que hace referencia el artículo 36.1 de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, a favor del Instituto Balear de la Vivienda.

c) Que el contribuyente declare en el impuesto sobre la renta de las personas físicas el rendimiento derivado de las rentas del arrendamiento de la vivienda como rendimientos del capital inmobiliario.

2\. Asimismo, se establece una deducción en la cuota íntegra autonómica, compatible con la deducción regulada en el apartado anterior y aplicable por una sola vez en el primer ejercicio fiscal en que se verifiquen todos los requisitos de esta deducción, por la cuantía correspondiente al 50 % de los gastos satisfechos por el contribuyente durante el ejercicio en concepto de primas de seguros de daños, de gastos de conservación y reparación y, si procede, del resto de gastos inherentes a la comunidad de propietarios, de gastos tributarios, de gastos vinculados a la formalización de los contratos de arrendamiento y de gastos para obtener certificados de eficiencia energética relacionados con las viviendas arrendadas, con un máximo de 1.500 euros, siempre que se trate de viviendas situadas en las Illes Balears y se cumplan todos los requisitos establecidos en las letras a), b) y c) del apartado anterior, así como los siguientes requisitos adicionales:

a) Que la vivienda no se haya arrendado durante, como mínimo, los dos ejercicios fiscales inmediatamente anteriores al ejercicio fiscal en que se aplique la deducción.

b) Que el importe de la renta del arrendamiento para cada arrendatario no sea superior a 15 euros mensuales por metro cuadrado de superficie útil de la vivienda arrendada.

c) Que los gastos se satisfagan en el mismo periodo impositivo.

El límite máximo de 1.500 euros a que se refiere el primer párrafo de este apartado se tiene que incrementar hasta los 1.800 euros para los contribuyentes que, cumpliendo todos los requisitos aplicables a esta deducción, arrienden la vivienda a la Administración de la comunidad autónoma de las Illes Balears o a un ente integrante del sector público instrumental de esta administración para su subarrendamiento a los beneficiarios correspondientes en el marco de los programas de Alquiler Seguro u otros específicos aprobados al efecto por la comunidad autónoma.

3\. Por otro lado, con carácter compatible con la deducción del apartado 1 e incompatible con la deducción del apartado 2, se establece una deducción en la cuota íntegra autonómica, aplicable por una sola vez, equivalente al 50 % del rendimiento neto, con un máximo anual de 800 euros o la parte proporcional correspondiente al periodo impositivo por vivienda y de 2.000 euros por contribuyente, en los casos de renovación temporal de arrendamientos de viviendas, o de nuevos arrendamientos que se produzcan antes del transcurso de seis meses desde la finalización del anterior, en los que la renta exigible al arrendatario no se incremente, o se incremente como máximo de acuerdo con el índice de referencia para la actualización anual de los contratos de arrendamiento a que se refiere la disposición adicional undécima de la Ley 29/1994, de 24 de noviembre, de arrendamientos urbanos, respecto de la renta exigible en el contrato de arrendamiento anterior, siempre que se trate de viviendas situadas en las Illes Balears y se cumplan todos los requisitos establecidos en las letras a), b) y c) del apartado 1.

4\. En cualquier caso, la aplicación de las deducciones a que se refieren los tres apartados anteriores exige el arrendamiento de la totalidad de la vivienda en un único contrato y que la base imponible total del contribuyente no supere el importe de 84.480 euros en el caso de tributación conjunta y de 52.800 euros en el caso de tributación individual, así como la justificación documental, mediante los contratos, las facturas o los documentos equivalentes correspondientes en cada caso, que se deberán que mantener a disposición de la administración tributaria.

> <small>Se modifica el apartado 3 y se añade el 4 por la disposición final 67.3 de la Ley 4/2026, de 11 de junio. [Ref. BOE-A-2026-15579#df-67](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-15579)</small>

> <small>Se modifica por la disposición final 11.1 de la Ley 7/2024, de 11 de diciembre. [Ref. BOE-A-2025-720#df-11](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-720)</small>

> <small>Se modifica por la disposición final 2.2 de la Ley 12/2023, de 29 de diciembre. [Ref. BOE-A-2024-1569](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1569)</small>

> <small>Se modifica por la disposición final 4.8 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

> <small>Se añade por la disposición final 2.4 de la Ley 13/2017, de 29 de diciembre. [Ref. BOE-A-2018-929](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-929)</small>

```

### Artículo 4 sexties — Vivienda ocupada ilegalmente o con lanzamiento suspendido (líneas 482-503)

```text
###### Artículo 4 sexties. Deducción autonómica para compensar los gastos derivados de una vivienda ocupada ilegalmente o por razón de suspensión del lanzamiento.

1\. Se establece una deducción del 40%, con el límite de 500 euros, de los gastos satisfechos por el contribuyente propietario de un inmueble ocupado ilegalmente o sobre el que se haya suspendido el lanzamiento por encontrarse el arrendatario en situación de vulnerabilidad económica que le impida encontrar una alternativa para sí mismo y para las personas con quienes convive, siempre que en este último caso, además, el arrendador tenga derecho a deducir en la determinación de los rendimientos del capital inmobiliario del mismo ejercicio fiscal la deuda del arrendatario en concepto de saldo de dudoso cobro, de acuerdo con la legislación estatal reguladora del impuesto sobre la renta de las personas físicas.

2\. Los gastos deducibles son los siguientes:

a) El impuesto sobre bienes inmuebles.

b) La tasa de residuos sólidos urbanos.

c) Los gastos de suministro de los servicios de la vivienda, como por ejemplo electricidad, agua, gas y telecomunicaciones.

d) Los gastos ordinarios de comunidad.

e) Los gastos de conservación y mantenimiento de la vivienda.

f) Los gastos asociados a procedimientos judiciales cuya finalidad sea la recuperación de la posesión del inmueble.

3\. Para poder aplicar esta deducción, la base imponible total del contribuyente no puede superar el importe de 33.000 euros en el caso de tributación individual, ni el importe de 52.800 euros en el caso de tributación conjunta.

> <small>Se añade por la disposición final 2.3 de la Ley 6/2025, de 23 de julio. [Ref. BOE-A-2025-22028](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-22028)</small>

```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 Art. 4 quater.1 (`BalearicIslandsLandlordInsurancePremiumDeduction`)

«la cuantía correspondiente al 75 % de los gastos satisfechos … en concepto de primas de seguros …,
con un máximo de 440 euros anuales», y el apartado 4 añade el límite de base imponible y el requisito
de arrendar la totalidad de la vivienda en un único contrato:

`deducción = max($0, min($440.00, 75 % × primas))` cuando `requirements_met` (letras a, b y c del
apartado 1) y el límite de base imponible del apartado 4 se cumplen; `$0.00` si alguno falla.

### 1.2 Art. 4 quater.2 (`BalearicIslandsLandlordExpensesDeduction`)

«el 50 % de los gastos satisfechos …, con un máximo de 1.500 euros», elevado a 1.800 cuando se
arrienda a la Administración autonómica o a su sector público instrumental:

`deducción = max($0, min(tope, 50 % × gastos))`, con `tope = $1,800.00` si
`rented_to_public_administration` y `$1,500.00` en caso contrario, y las mismas dos condiciones de
aplicación que el apartado 1 (requisitos propios y límite de base imponible del apartado 4).

### 1.3 Art. 4 quater.3 (`BalearicIslandsLeaseRenewalDeduction`)

«equivalente al 50 % del rendimiento neto, con un máximo anual de 800 euros o la parte proporcional
correspondiente al periodo impositivo por vivienda y de 2.000 euros por contribuyente». El tope por
vivienda es un prorrateo anual del importe de 800 euros:

`tope_vivienda = 800 × (period_days ÷ 365)`, con la fracción acotada en `[0, 1]` (ADR 003 §3.e.2) y
`deducción = max($0, min($2,000.00, tope_vivienda, 50 % × rendimiento neto))`.

El tope de 2.000 euros es «por contribuyente», es decir, la suma de todas las viviendas; el scope
recibe el rendimiento neto de una vivienda y su `period_days`, así que dentro de este scope el tope de
800 nunca puede superar los 2.000 y el de 2.000 no muerde nunca (§6 y §14.1 lo documentan y lo
prueban).

### 1.4 Art. 4 sexties (`BalearicIslandsIllegallyOccupiedHomeDeduction`)

«una deducción del 40%, con el límite de 500 euros, de los gastos satisfechos»:

`deducción = max($0, min($500.00, 40 % × gastos))` cuando la base imponible total no supera los
33.000 euros en individual ni los 52.800 en conjunta (apartado 3). El apartado 2 enumera los gastos
deducibles y el llamador entrega la parte proporcional al tiempo de ocupación; no hay ningún booleano
de requisitos en la metadata congelada de este scope.

### 1.5 Los límites de base imponible son `<=` y la base imponible total es la suma de sus componentes

Las dos redacciones, «no supere el importe de 84.480 euros … y de 52.800 euros» (apartado 4) y «no
puede superar el importe de 33.000 euros …, ni el importe de 52.800 euros» (art. 4 sexties.3), son
`<=`: el valor exacto queda dentro (ADR 003 §1.1, fila «no supere U / no exceda U / hasta U»). La base
imponible total es `general_tax_base + savings_tax_base` y se compara en `decimal`, sin redondear
(ADR 003 §3.d).

## 2. Art. 4 quater.1 — el 75 % y el tope de 440 euros

Base imponible de todos los casos de este bloque: `general_tax_base = $20,000.00` más
`savings_tax_base = $5,000.00`, es decir **25.000,00** ≤ 52.800,00 en tributación individual, de modo
que el límite del apartado 4 nunca es lo que decide. `requirements_met = true`.

La frontera del tope está en `440,00 ÷ 0,75 = 586,666…` euros de primas, que no es un importe con dos
decimales; por eso se fija con los tres céntimos de prima que la rodean (586,65 → 439,9875;
586,66 → 439,995; 586,67 → 440,0025).

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Seventy_Five_Percent_1_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Seventy_Five_Percent_1_000:
  # 75 % × 1.000,00 = 750,00, muy por encima del tope: $440.00. El caso fija el
  # 75 % frente al 50 % y al 40 % de los otros dos artículos, y que el máximo anual
  # de 440 euros es lo que manda.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Under_586_65:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Under_586_65:
  # u − 0,01 del tope: 75 % × 586,65 = 439,9875 → al céntimo, $439.99, todavía por
  # debajo de los 440,00 euros del apartado 1.
  definition result.insurance_premiums_paid equals $586.65
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $439.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_At_586_66:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_At_586_66:
  # u del tope: 75 % × 586,66 = 439,995 → medio céntimo exacto, mitad al alza →
  # $440.00 (no $439.99, que es el redondeo al par). El céntimo que llega al tope.
  definition result.insurance_premiums_paid equals $586.66
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Over_586_67:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Over_586_67:
  # u + 0,01 del tope: 75 % × 586,67 = 440,0025 → el tope recorta a $440.00, nunca
  # $440.01.
  definition result.insurance_premiums_paid equals $586.67
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Not_Binding_400:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Not_Binding_400:
  # 75 % × 400,00 = 300,00 exactos: el tope de 440 es un máximo, no un importe fijo,
  # así que la deducción es $300.00 y no $440.00.
  definition result.insurance_premiums_paid equals $400.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Far_5_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Cap_Far_5_000:
  # 75 % × 5.000,00 = 3.750,00, más de ocho veces el tope: $440.00 y nunca 3.750,00.
  definition result.insurance_premiums_paid equals $5,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Zero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Zero:
  # $0 en $0: sin primas satisfechas no hay base → $0.00.
  definition result.insurance_premiums_paid equals $0.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_One_Cent:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_One_Cent:
  # $0,01 de primas: 75 % × 0,01 = 0,0075 → medio céntimo al alza en valor absoluto
  # → $0.01. El suelo $0 no muerde y el céntimo sí se ve.
  definition result.insurance_premiums_paid equals $0.01
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Rounding_Half_Up:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Rounding_Half_Up:
  # Un solo redondeo al céntimo (ADR 003 §3.d): 75 % × 0,02 = 0,015 → medio céntimo
  # exacto → mitad al alza → $0.02, no $0.01 ni $0.00.
  definition result.insurance_premiums_paid equals $0.02
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Rounding_Below_Half:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Rounding_Below_Half:
  # 75 % × 0,03 = 0,0225 → el tercer decimal no llega a medio céntimo → $0.02.
  # Junto con el caso anterior fija el criterio mitad al alza del redondeo único.
  definition result.insurance_premiums_paid equals $0.03
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Negative_Premiums_Floor:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Negative_Premiums_Floor:
  # Importe negativo literal: 75 % × (−1.000,00) = −750,00. El suelo $0 del ADR 003
  # §4.1 (toda deducción en cuota es una minoración) lo deja en $0.00, nunca −750,00.
  definition result.insurance_premiums_paid equals -$1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Requirements_Not_Met:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Requirements_Not_Met:
  # Las letras a), b) y c) del apartado 1 son requisitos de aplicación, no de
  # cuantía: con primas de 1.000,00 (que darían 440,00) y `requirements_met` falso
  # la deducción es $0.00.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.00
```

## 3. Art. 4 quater.1 — el límite de base imponible del apartado 4 (52.800 / 84.480)

«la base imponible total del contribuyente no supere el importe de 84.480 euros en el caso de
tributación conjunta y de 52.800 euros en el caso de tributación individual»: `<=` (ADR 003 §1.1), con
la base imponible total como suma de la general y la del ahorro. Primas fijas de 1.000,00 en todos los
casos, que darían 440,00 si el límite se cumple.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Ind_Under_52_799_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Ind_Under_52_799_99:
  # u − 0,01 del límite individual: 50.000,00 + 2.799,99 = 52.799,99 ≤ 52.800,00
  # → la deducción nace, $440.00.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,799.99
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Ind_At_52_800:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Ind_At_52_800:
  # u del límite individual: 50.000,00 + 2.800,00 = 52.800,00 exactos. «No supere»
  # es <= y el valor exacto queda dentro → $440.00.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Ind_Over_52_800_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Ind_Over_52_800_01:
  # u + 0,01 del límite individual: 52.800,01 ya lo supera → sin deducción, $0.00,
  # aunque las primas sean de 1.000,00 y los requisitos se cumplan.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.01
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_Under_84_479_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_Under_84_479_99:
  # u − 0,01 del límite de la conjunta: 70.000,00 + 14.479,99 = 84.479,99 → $440.00.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,479.99
  definition result.filing_mode equals Joint
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_At_84_480:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_At_84_480:
  # u del límite de la conjunta: 70.000,00 + 14.480,00 = 84.480,00 exactos → $440.00.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Joint
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_Over_84_480_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_Over_84_480_01:
  # u + 0,01 del límite de la conjunta: 84.480,01 → $0.00.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.01
  definition result.filing_mode equals Joint
  assertion result.landlord_insurance_premium_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_Above_Individual:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Joint_Above_Individual:
  # Base de 60.000,00 en conjunta: supera el límite individual de 52.800 pero no el
  # de la conjunta de 84.480 → $440.00. Discrimina que el límite aplicado es el del
  # modo de tributación y no un único umbral.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.landlord_insurance_premium_deduction = $440.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Individual_At_Joint_Limit:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Individual_At_Joint_Limit:
  # La misma base de 84.480,00 en tributación INDIVIDUAL: supera el límite de 52.800
  # → $0.00. El límite alto es solo de la conjunta.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Negative_Base:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q1_Income_Negative_Base:
  # Base imponible negativa literal (−1.000,00 + 0,00 = −1.000,00): «no supere
  # 52.800» se cumple, así que el límite no bloquea y la deducción es $440.00. Fija
  # que un negativo de la base no se propaga al importe de la deducción.
  definition result.insurance_premiums_paid equals $1,000.00
  definition result.requirements_met equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.landlord_insurance_premium_deduction = $440.00
```

## 4. Art. 4 quater.2 — el 50 %, el tope de 1.500 y el de 1.800

Base imponible: 25.000,00 en individual (20.000,00 + 5.000,00) y `requirements_met = true` en todos
los casos, salvo donde se dice lo contrario. La frontera del tope de 1.500 está en 3.000,00 euros de
gastos; la del de 1.800, en 3.600,00.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Fifty_Percent_1_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Fifty_Percent_1_000:
  # 50 % × 1.000,00 = 500,00 → $500.00, con el tope de 1.500 sin morder. Fija el
  # porcentaje frente al 75 % del apartado 1 y al 40 % del art. 4 sexties.
  definition result.expenses_paid equals $1,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_Under_2_999_98:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_Under_2_999_98:
  # u − 0,01 del tope de 1.500: 50 % × 2.999,98 = 1.499,99 → $1,499.99.
  definition result.expenses_paid equals $2,999.98
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,499.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_At_3_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_At_3_000:
  # u del tope: 50 % × 3.000,00 = 1.500,00 exactos → $1,500.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_Over_3_000_02:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_Over_3_000_02:
  # u + 0,01 del tope: 50 % × 3.000,02 = 1.500,01 → recortado a $1,500.00.
  definition result.expenses_paid equals $3,000.02
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_Not_Extended_3_600:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Cap_Not_Extended_3_600:
  # 50 % × 3.600,00 = 1.800,00 SIN arrendar a la Administración autonómica: el tope
  # incrementado no aplica y la deducción es $1,500.00, nunca $1,800.00.
  definition result.expenses_paid equals $3,600.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_Under_3_599_98:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_Under_3_599_98:
  # u − 0,01 del tope incrementado: 50 % × 3.599,98 = 1.799,99 → $1,799.99. Sigue
  # por debajo de 1.800,00 con el arrendamiento a la Administración.
  definition result.expenses_paid equals $3,599.98
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,799.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_At_3_600:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_At_3_600:
  # u del tope incrementado: 50 % × 3.600,00 = 1.800,00 → $1,800.00.
  definition result.expenses_paid equals $3,600.00
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_Over_3_600_02:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_Over_3_600_02:
  # u + 0,01 del tope incrementado: 50 % × 3.600,02 = 1.800,01 → $1,800.00.
  definition result.expenses_paid equals $3,600.02
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_Not_Binding_1_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Cap_Not_Binding_1_000:
  # El mismo gasto de 1.000,00 arrendando a la Administración: 50 % × 1.000,00 =
  # 500,00 → $500.00. La condición del párrafo final eleva el tope, no el
  # porcentaje: no convierte 1.000,00 de gasto en 1.800,00 de deducción.
  definition result.expenses_paid equals $1,000.00
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Zero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Zero:
  # $0 en $0 → $0.00.
  definition result.expenses_paid equals $0.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_One_Cent:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_One_Cent:
  # $0,01 de gastos: 50 % × 0,01 = 0,005 → medio céntimo exacto, mitad al alza →
  # $0.01.
  definition result.expenses_paid equals $0.01
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Rounding_Half_Up:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Rounding_Half_Up:
  # Un solo redondeo (ADR 003 §3.d): 50 % × 1.234,55 = 617,275 → mitad al alza →
  # $617.28.
  definition result.expenses_paid equals $1,234.55
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $617.28
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Rounding_Below_Half:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Rounding_Below_Half:
  # 50 % × 1.234,54 = 617,27 exactos → $617.27. Con el caso anterior fija el céntimo
  # de la frontera del redondeo.
  definition result.expenses_paid equals $1,234.54
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $617.27
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Negative_Expenses_Floor:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Negative_Expenses_Floor:
  # Importe negativo literal: 50 % × (−3.000,00) = −1.500,00 → el suelo del ADR 003
  # §4.1 lo deja en $0.00.
  definition result.expenses_paid equals -$3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Requirements_Not_Met:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Requirements_Not_Met:
  # Con gastos de 3.000,00 (que darían 1.500,00) y `requirements_met` falso —la
  # vivienda sí se arrendó en los dos ejercicios anteriores, o la renta supera los
  # 15 euros mensuales por metro cuadrado, o los gastos no son del mismo periodo—
  # la deducción es $0.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Requirements_Not_Met:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Public_Requirements_Not_Met:
  # El tope incrementado exige «cumpliendo todos los requisitos aplicables a esta
  # deducción»: con `rented_to_public_administration = true` y los requisitos
  # incumplidos la deducción es $0.00 y no $1,800.00.
  definition result.expenses_paid equals $3,600.00
  definition result.rented_to_public_administration equals true
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $0.00
```

## 5. Art. 4 quater.2 — el límite de base imponible del apartado 4

Gastos fijos de 3.000,00 (que dan 1.500,00 si el límite se cumple), `requirements_met = true` y
`rented_to_public_administration = false`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Ind_Under_52_799_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Ind_Under_52_799_99:
  # 50.000,00 + 2.799,99 = 52.799,99 ≤ 52.800,00 → $1,500.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,799.99
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Ind_At_52_800:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Ind_At_52_800:
  # Base imponible de 52.800,00 exactos → «no supere» se cumple → $1,500.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Ind_Over_52_800_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Ind_Over_52_800_01:
  # 52.800,01 supera el límite individual → $0.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.01
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_Under_84_479_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_Under_84_479_99:
  # 70.000,00 + 14.479,99 = 84.479,99 → $1,500.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,479.99
  definition result.filing_mode equals Joint
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_At_84_480:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_At_84_480:
  # 84.480,00 exactos en conjunta → $1,500.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Joint
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_Over_84_480_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_Over_84_480_01:
  # 84.480,01 en conjunta → $0.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.01
  definition result.filing_mode equals Joint
  assertion result.landlord_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_Above_Individual:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Joint_Above_Individual:
  # 60.000,00 en conjunta: por encima del límite individual y por debajo del de la
  # conjunta → $1,500.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.landlord_expenses_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Individual_At_Joint_Limit:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q2_Income_Individual_At_Joint_Limit:
  # La misma base de 84.480,00 en individual supera los 52.800 → $0.00.
  definition result.expenses_paid equals $3,000.00
  definition result.rented_to_public_administration equals false
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Individual
  assertion result.landlord_expenses_deduction = $0.00
```

## 6. Art. 4 quater.3 — el 50 % del rendimiento neto y los topes de 800 y 2.000

Base imponible 25.000,00 en individual (20.000,00 + 5.000,00) y `requirements_met = true`, salvo
donde se dice lo contrario. Con `period_days = 365` el tope por vivienda es el anual de 800,00; la
frontera del 50 % del rendimiento neto está por tanto en 1.600,00.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Fifty_Percent_1_000_365_Days:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Fifty_Percent_1_000_365_Days:
  # 50 % × 1.000,00 = 500,00, con el tope anual de 800,00 sin morder → $500.00.
  # `period_days = 365` es el periodo impositivo completo (art. 5.1 CC).
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Cap_Under_1_599_98:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Cap_Under_1_599_98:
  # u − 0,01 del tope anual: 50 % × 1.599,98 = 799,99 → $799.99.
  definition result.net_rental_income equals $1,599.98
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $799.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Cap_At_1_600:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Cap_At_1_600:
  # u del tope anual: 50 % × 1.600,00 = 800,00 exactos → $800.00.
  definition result.net_rental_income equals $1,600.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Cap_Over_1_600_02:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Cap_Over_1_600_02:
  # u + 0,01 del tope anual: 50 % × 1.600,02 = 800,01 → recortado a $800.00.
  definition result.net_rental_income equals $1,600.02
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Two_Thousand_Per_Taxpayer_Not_Binding:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Two_Thousand_Per_Taxpayer_Not_Binding:
  # 50 % × 4.000,00 = 2.000,00, exactamente el tope «por contribuyente». El tope por
  # vivienda (800,00 con 365 días) muerde antes, así que la deducción es $800.00: el
  # tope de 2.000 euros no es el que recorta dentro de este scope.
  definition result.net_rental_income equals $4,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Zero_Income:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Zero_Income:
  # Rendimiento neto $0 → $0.00, con 365 días y los requisitos cumplidos.
  definition result.net_rental_income equals $0.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_One_Cent_Income:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_One_Cent_Income:
  # 50 % × 0,01 = 0,005 → medio céntimo al alza → $0.01.
  definition result.net_rental_income equals $0.01
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Rounding_Half_Up:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Rounding_Half_Up:
  # Un solo redondeo (ADR 003 §3.d): 50 % × 1.234,55 = 617,275 → $617.28.
  definition result.net_rental_income equals $1,234.55
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $617.28
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Rounding_Below_Half:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Rounding_Below_Half:
  # 50 % × 1.234,54 = 617,27 exactos → $617.27.
  definition result.net_rental_income equals $1,234.54
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $617.27
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Negative_Income_Floor:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Negative_Income_Floor:
  # Rendimiento neto negativo literal: 50 % × (−1.000,00) = −500,00 → el suelo del
  # ADR 003 §4.1 lo deja en $0.00.
  definition result.net_rental_income equals -$1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Requirements_Not_Met:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Requirements_Not_Met:
  # Con rendimiento de 1.000,00 (que daría 500,00) y `requirements_met` falso —no hay
  # renovación temporal ni nuevo arrendamiento dentro de los seis meses, o la renta
  # se incrementó por encima del índice de referencia, o fallan las letras a) a c) del
  # apartado 1— la deducción es $0.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Full_Year_Requirements_Met:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Full_Year_Requirements_Met:
  # Caso de control del periodo completo: 365 días, requisitos cumplidos y 3.000,00 de
  # rendimiento neto → 50 % = 1.500,00 recortado por el tope anual de 800,00 →
  # $800.00. Fija que el tope de 365 días es 800,00 y no 2.000,00.
  definition result.net_rental_income equals $3,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```

## 7. Art. 4 quater.3 — la parte proporcional al periodo y la clase `zero_divisor`

«un máximo anual de 800 euros o la parte proporcional correspondiente al periodo impositivo por
vivienda»: el tope se prorratea por `period_days ÷ 365`, con la fracción acotada en `[0, 1]` (ADR 003
§3.e.2). Los días elegidos dan productos exactos (73 → 1/5; 146 → 2/5; 219 → 3/5) para que la frontera
del prorrateo no dependa del redondeo.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Seventy_Three_Days:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Seventy_Three_Days:
  # 73 días: 800,00 × 73 ÷ 365 = 800,00 × 0,2 = 160,00 exactos. 50 % × 1.000,00 =
  # 500,00, así que manda el tope proporcional: $160.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 73
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $160.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_One_Hundred_Forty_Six_Days:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_One_Hundred_Forty_Six_Days:
  # 146 días: 800,00 × 146 ÷ 365 = 320,00 exactos → $320.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 146
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $320.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Two_Hundred_Nineteen_Days:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Two_Hundred_Nineteen_Days:
  # 219 días: 800,00 × 219 ÷ 365 = 480,00 exactos → $480.00. El prorrateo crece con
  # los días del periodo impositivo.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 219
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Three_Hundred_Sixty_Four_Days:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Three_Hundred_Sixty_Four_Days:
  # u − 1 día de los 365: 800,00 × 364 ÷ 365 = 797,808219178… → un solo redondeo al
  # céntimo → $797.81. 50 % × 1.600,00 = 800,00 muerde contra el tope proporcional,
  # de modo que la deducción es $797.81 y no $800.00.
  definition result.net_rental_income equals $1,600.00
  definition result.period_days equals 364
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $797.81
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_One_Day:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_One_Day:
  # 1 día: 800,00 × 1 ÷ 365 = 2,191780821… → $2.19, aunque el 50 % del rendimiento
  # sea 50,00. Es el mínimo no nulo del prorrateo.
  definition result.net_rental_income equals $100.00
  definition result.period_days equals 1
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $2.19
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Three_Hundred_Sixty_Six_Days:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Three_Hundred_Sixty_Six_Days:
  # u + 1 día de los 365: la fracción 366/365 = 1,0027397… se acota en [0, 1]
  # (ADR 003 §3.e.2), así que el tope se queda en el anual de 800,00 y la deducción es
  # $800.00, nunca 802,19. Un periodo impositivo no puede exceder el año.
  definition result.net_rental_income equals $1,600.00
  definition result.period_days equals 366
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Zero_Days_Zero_Divisor:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Zero_Days_Zero_Divisor:
  # Clase `zero_divisor` sobre `period_days` (el backlog lo declara en
  # `zero_divisor_fields`). La spec congelada protege el cociente con
  # `Integer.max of 1, period_days` (`rounding_notes` del ticket), así que 0 días cuentan como
  # 1 y el tope proporcional es 800 × 1 ÷ 365 = 2,1917… → $2.19 (corrección del Integrador).
  # Un período de 0 días está fuera de dominio (art. 12 LIRPF).
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 0
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $2.19
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Negative_Days:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Negative_Days:
  # Días negativos literales (−30): la spec congelada acota el factor con
  # `Integer.max of 1, period_days` (`rounding_notes` del ticket), así que −30 días cuentan
  # como 1 y el tope proporcional es 800 ÷ 365 = 2,19 → $2.19 (corrección del Integrador).
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals -30
  definition result.requirements_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $2.19
```

## 8. Art. 4 quater.3 — el límite de base imponible del apartado 4

Rendimiento neto fijo de 1.000,00 y 365 días (daría 500,00 si el límite se cumple),
`requirements_met = true`.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Ind_Under_52_799_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Ind_Under_52_799_99:
  # 50.000,00 + 2.799,99 = 52.799,99 ≤ 52.800,00 → $500.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,799.99
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Ind_At_52_800:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Ind_At_52_800:
  # Base imponible de 52.800,00 exactos → $500.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Ind_Over_52_800_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Ind_Over_52_800_01:
  # 52.800,01 → $0.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.01
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_Under_84_479_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_Under_84_479_99:
  # 70.000,00 + 14.479,99 = 84.479,99 → $500.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,479.99
  definition result.filing_mode equals Joint
  assertion result.lease_renewal_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_At_84_480:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_At_84_480:
  # 84.480,00 exactos en conjunta → $500.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Joint
  assertion result.lease_renewal_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_Over_84_480_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_Over_84_480_01:
  # 84.480,01 en conjunta → $0.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.01
  definition result.filing_mode equals Joint
  assertion result.lease_renewal_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_Above_Individual:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Joint_Above_Individual:
  # 60.000,00 en conjunta: por encima del límite individual y por debajo del de la
  # conjunta → $500.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.lease_renewal_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Individual_At_Joint_Limit:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Q3_Income_Individual_At_Joint_Limit:
  # 84.480,00 en individual supera los 52.800 → $0.00.
  definition result.net_rental_income equals $1,000.00
  definition result.period_days equals 365
  definition result.requirements_met equals true
  definition result.general_tax_base equals $70,000.00
  definition result.savings_tax_base equals $14,480.00
  definition result.filing_mode equals Individual
  assertion result.lease_renewal_deduction = $0.00
```

## 9. Art. 4 sexties — el 40 % y el tope de 500 euros

Base imponible 20.000,00 en individual (dentro de los 33.000 del apartado 3). La frontera del tope
está en `500,00 ÷ 0,40 = 1.250,00` euros de gastos.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Forty_Percent_1_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Forty_Percent_1_000:
  # 40 % × 1.000,00 = 400,00 → $400.00. Fija el 40 % frente al 50 % y al 75 % de los
  # otros dos artículos.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_Under_1_249_98:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_Under_1_249_98:
  # u − 0,01 del tope: 40 % × 1.249,98 = 499,992 → $499.99.
  definition result.deductible_expenses equals $1,249.98
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_At_1_250:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_At_1_250:
  # u del tope: 40 % × 1.250,00 = 500,00 exactos → $500.00.
  definition result.deductible_expenses equals $1,250.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_Over_1_250_02:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_Over_1_250_02:
  # u + 0,01 del tope: 40 % × 1.250,02 = 500,008 → recortado a $500.00.
  definition result.deductible_expenses equals $1,250.02
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_Far_2_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Cap_Far_2_000:
  # 40 % × 2.000,00 = 800,00 → el límite de 500 euros lo deja en $500.00 y nunca en
  # 800,00.
  definition result.deductible_expenses equals $2,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Zero:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Zero:
  # $0 en $0 → $0.00.
  definition result.deductible_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_One_Cent:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_One_Cent:
  # $0,01 de gastos: 40 % × 0,01 = 0,004, que no llega a medio céntimo → $0.00. El
  # suelo $0 se alcanza por redondeo, no por acotación del signo.
  definition result.deductible_expenses equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Two_Cents:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Two_Cents:
  # El céntimo siguiente: 40 % × 0,02 = 0,008 → $0.01. Entre este caso y el anterior
  # queda fijado el primer céntimo de la deducción del art. 4 sexties.
  definition result.deductible_expenses equals $0.02
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Rounding_Below:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Rounding_Below:
  # Un solo redondeo (ADR 003 §3.d): 40 % × 1.234,51 = 493,804 → $493.80.
  definition result.deductible_expenses equals $1,234.51
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $493.80
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Rounding_Above:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Rounding_Above:
  # 40 % × 1.234,53 = 493,812 → $493.81. Con el 40 % no existe el empate exacto en
  # medio céntimo (0,4 × un importe con céntimos nunca deja un 5 en la tercera
  # decimal), de modo que la frontera se prueba por los dos lados.
  definition result.deductible_expenses equals $1,234.53
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $493.81
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Negative_Expenses_Floor:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Negative_Expenses_Floor:
  # Importe negativo literal: 40 % × (−1.000,00) = −400,00 → el suelo del ADR 003
  # §4.1 lo deja en $0.00.
  definition result.deductible_expenses equals -$1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $0.00
```

## 10. Art. 4 sexties.3 — el límite de base imponible (33.000 / 52.800)

«no puede superar el importe de 33.000 euros en el caso de tributación individual, ni el importe de
52.800 euros en el caso de tributación conjunta»: `<=` (ADR 003 §1.1). Gastos fijos de 1.000,00, que
dan 400,00 si el límite se cumple.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Ind_Under_32_999_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Ind_Under_32_999_99:
  # 30.000,00 + 2.999,99 = 32.999,99 ≤ 33.000,00 → $400.00.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,999.99
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Ind_At_33_000:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Ind_At_33_000:
  # Base imponible de 33.000,00 exactos: «no puede superar» es <= y el valor exacto
  # queda dentro → $400.00.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Ind_Over_33_000_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Ind_Over_33_000_01:
  # 33.000,01 supera el límite individual → $0.00.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_Under_52_799_99:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_Under_52_799_99:
  # 50.000,00 + 2.799,99 = 52.799,99 ≤ 52.800,00 → $400.00.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,799.99
  definition result.filing_mode equals Joint
  assertion result.illegally_occupied_home_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_At_52_800:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_At_52_800:
  # 52.800,00 exactos en conjunta → $400.00.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.00
  definition result.filing_mode equals Joint
  assertion result.illegally_occupied_home_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_Over_52_800_01:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_Over_52_800_01:
  # 52.800,01 en conjunta → $0.00.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.01
  definition result.filing_mode equals Joint
  assertion result.illegally_occupied_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_Above_Individual:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Joint_Above_Individual:
  # 40.000,00 en conjunta: por encima de los 33.000 del límite individual y por
  # debajo de los 52.800 del de la conjunta → $400.00. El límite de 33.000 nunca se
  # aplica a la conjunta.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.illegally_occupied_home_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Individual_At_Joint_Limit:
  output result scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Art4Sexties_Income_Individual_At_Joint_Limit:
  # 52.800,00 en tributación individual: supera los 33.000 del art. 4 sexties.3
  # → $0.00, aunque coincida con el límite de la conjunta.
  definition result.deductible_expenses equals $1,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $2,800.00
  definition result.filing_mode equals Individual
  assertion result.illegally_occupied_home_deduction = $0.00
```

## 11. Los umbrales que la metadata congelada recibe como `requirements_met`

Cuatro umbrales del backlog viven dentro de un booleano del llamador y no son aritmética del módulo:
«un año» (apartados 1.a y 3), «dos ejercicios» (apartado 2.a), «15 euros mensuales por metro
cuadrado» (apartado 2.b) y «seis meses» (apartado 3). La evidencia de esa clase de entrada es el par
de casos con el mismo importe y `requirements_met` en `true` y en `false`:

| Umbral del backlog | Texto | Casos |
| --- | --- | --- |
| un año | «la duración inicial … sea igual o superior a un año» | §2 y §3 (`requirements_met = true` → 440,00) frente a §2 `Requirements_Not_Met` ($0.00) |
| dos ejercicios | «la vivienda no se haya arrendado durante, como mínimo, los dos ejercicios fiscales inmediatamente anteriores» | §4 y §5 (true → 1.500,00) frente a §4 `Requirements_Not_Met` ($0.00) |
| 15 euros mensuales por metro cuadrado | «la renta … no sea superior a 15 euros mensuales por metro cuadrado de superficie útil» | §4 y §5 (true → 1.500,00) frente a §4 `Requirements_Not_Met` ($0.00) |
| seis meses | «nuevos arrendamientos que se produzcan antes del transcurso de seis meses desde la finalización del anterior» | §6, §7 y §8 (true → 500,00) frente a §6 `Requirements_Not_Met` ($0.00) |

El art. 4 sexties no tiene ningún `requirements_met`: sus presupuestos son la titularidad del inmueble
y la situación de ocupación o de lanzamiento suspendido, y el llamador ya los acredita al entregar la
parte proporcional de gastos del apartado 2.

## 12. Compatibilidad e incompatibilidad entre los tres apartados del art. 4 quater

El texto traza la relación entre los tres apartados: el 2 es «compatible con la deducción regulada en
el apartado anterior», y el 3 es «compatible con la deducción del apartado 1 e incompatible con la
deducción del apartado 2». La `catala-metadata` congelada no declara ningún `label` ni ninguna
`exception`: los tres apartados son tres scopes independientes y la incompatibilidad se resuelve, como
en el resto de la Oleada 2, entregando `$0.00` al scope que no se aplica. Lo que estos casos fijan es
que la suma de las tres **nunca** es la suma de las tres deducciones completas.

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Compatibility_Art1_And_Art2:
  output seguros scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
  output gastos scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
  output renovacion scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Compatibility_Art1_And_Art2:
  # El contribuyente aplica el apartado 1 (primas de impago) y el apartado 2 (gastos
  # de la vivienda), que el texto declara compatibles: 75 % × 1.000,00 = 750,00
  # topado en $440.00 y 50 % × 1.000,00 = $500.00. Al apartado 3 le entrega $0,00 de
  # rendimiento neto porque es incompatible con el apartado 2 → $0.00. Total $940.00,
  # nunca 440 + 500 + 500.
  definition seguros.insurance_premiums_paid equals $1,000.00
  definition seguros.requirements_met equals true
  definition seguros.general_tax_base equals $20,000.00
  definition seguros.savings_tax_base equals $5,000.00
  definition seguros.filing_mode equals Individual
  definition gastos.expenses_paid equals $1,000.00
  definition gastos.rented_to_public_administration equals false
  definition gastos.requirements_met equals true
  definition gastos.general_tax_base equals $20,000.00
  definition gastos.savings_tax_base equals $5,000.00
  definition gastos.filing_mode equals Individual
  definition renovacion.net_rental_income equals $0.00
  definition renovacion.period_days equals 365
  definition renovacion.requirements_met equals true
  definition renovacion.general_tax_base equals $20,000.00
  definition renovacion.savings_tax_base equals $5,000.00
  definition renovacion.filing_mode equals Individual
  assertion seguros.landlord_insurance_premium_deduction = $440.00
  assertion gastos.landlord_expenses_deduction = $500.00
  assertion renovacion.lease_renewal_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Compatibility_Art1_And_Art3:
  output seguros scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
  output gastos scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordExpensesDeduction
  output renovacion scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLeaseRenewalDeduction
scope Test_Oracle_BalearicIslands_IB05_Compatibility_Art1_And_Art3:
  # La otra combinación permitida: apartado 1 (75 % × 1.000,00 = 750,00 → $440.00) y
  # apartado 3 (50 % × 1.000,00 = 500,00, tope anual 800,00 → $500.00), ambos
  # compatibles según el texto, con el apartado 2 a $0,00 de gastos → $0.00. Total
  # $940.00 por las dos vías permitidas.
  definition seguros.insurance_premiums_paid equals $1,000.00
  definition seguros.requirements_met equals true
  definition seguros.general_tax_base equals $20,000.00
  definition seguros.savings_tax_base equals $5,000.00
  definition seguros.filing_mode equals Individual
  definition gastos.expenses_paid equals $0.00
  definition gastos.rented_to_public_administration equals false
  definition gastos.requirements_met equals true
  definition gastos.general_tax_base equals $20,000.00
  definition gastos.savings_tax_base equals $5,000.00
  definition gastos.filing_mode equals Individual
  definition renovacion.net_rental_income equals $1,000.00
  definition renovacion.period_days equals 365
  definition renovacion.requirements_met equals true
  definition renovacion.general_tax_base equals $20,000.00
  definition renovacion.savings_tax_base equals $5,000.00
  definition renovacion.filing_mode equals Individual
  assertion seguros.landlord_insurance_premium_deduction = $440.00
  assertion gastos.landlord_expenses_deduction = $0.00
  assertion renovacion.lease_renewal_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_IB05_Compatibility_Sexties_Independent:
  output arrendador scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsLandlordInsurancePremiumDeduction
  output ocupada scope BalearicIslands_landlord_and_occupied_home_deductions.BalearicIslandsIllegallyOccupiedHomeDeduction
scope Test_Oracle_BalearicIslands_IB05_Compatibility_Sexties_Independent:
  # El art. 4 sexties no declara ninguna incompatibilidad con el art. 4 quater: son
  # deducciones por hechos distintos (primas de impago de una vivienda arrendada
  # frente a gastos de una vivienda ocupada), de modo que el mismo contribuyente puede
  # tener las dos, cada una con su base. 75 % × 1.000,00 = 750,00 → $440.00 y
  # 40 % × 1.000,00 = $400.00.
  definition arrendador.insurance_premiums_paid equals $1,000.00
  definition arrendador.requirements_met equals true
  definition arrendador.general_tax_base equals $20,000.00
  definition arrendador.savings_tax_base equals $5,000.00
  definition arrendador.filing_mode equals Individual
  definition ocupada.deductible_expenses equals $1,000.00
  definition ocupada.general_tax_base equals $20,000.00
  definition ocupada.savings_tax_base equals $0.00
  definition ocupada.filing_mode equals Individual
  assertion arrendador.landlord_insurance_premium_deduction = $440.00
  assertion ocupada.illegally_occupied_home_deduction = $400.00
```

## 13. Clases de entrada del ticket

El backlog declara `edge_classes: ["negative_money", "zero_divisor"]` y
`zero_divisor_fields: ["period_days"]`. No hay entradas de tipo lista ni fechas en la metadata
congelada de este ticket, así que `empty_and_singleton_list` y `boundary_dates` no tienen evidencia
posible y no se declaran.

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | §2 `Negative_Premiums_Floor` (−$1,000.00 → $0.00); §3 `Income_Negative_Base` (base −$1,000.00 → sí hay deducción); §4 `Negative_Expenses_Floor` (−$3,000.00 → $0.00); §6 `Negative_Income_Floor` (−$1,000.00 → $0.00); §9 `Negative_Expenses_Floor` (−$1,000.00 → $0.00) |
| `zero_divisor` | §7 `Zero_Days_Zero_Divisor` (`period_days = 0` → tope proporcional 0,00 → $0.00, sin división por cero) y `Negative_Days` (`period_days = −30`) |

## 14. Cobertura de umbrales y fronteras

| Umbral del backlog | Dónde se prueba | Cálculo a mano |
| --- | --- | --- |
| 75 % | §2 | 75 % × 400,00 = 300,00; 75 % × 1.000,00 = 750,00 |
| 50 % (apartado 2) | §4 | 50 % × 1.000,00 = 500,00; 50 % × 1.234,55 = 617,275 → 617,28 |
| 50 % (apartado 3) | §6 | 50 % × 1.000,00 = 500,00; 50 % × 1.234,55 = 617,275 → 617,28 |
| 40 % | §9 | 40 % × 1.000,00 = 400,00; 40 % × 1.234,51 = 493,804 → 493,80 |
| $440.00 | §2 | 586,65 → 439,9875 → 439,99; 586,66 → 439,995 → 440,00; 586,67 → 440,0025 → 440,00 |
| $1,500.00 | §4 | 2.999,98 → 1.499,99; 3.000,00 → 1.500,00; 3.000,02 → 1.500,01 → 1.500,00 |
| $1,800.00 | §4 | 3.599,98 → 1.799,99; 3.600,00 → 1.800,00; 3.600,02 → 1.800,01 → 1.800,00 |
| $800.00 | §6 | 1.599,98 → 799,99; 1.600,00 → 800,00; 1.600,02 → 800,01 → 800,00 |
| $2,000.00 | §6 | 50 % × 4.000,00 = 2.000,00, recortado antes por el tope por vivienda de 800,00 → $800.00 |
| $500.00 | §9 | 1.249,98 → 499,992 → 499,99; 1.250,00 → 500,00; 1.250,02 → 500,008 → 500,00 |
| $52,800.00 (individual, apartado 4) | §3, §5, §8 | 52.799,99 sí; 52.800,00 sí; 52.800,01 no |
| $84,480.00 (conjunta, apartado 4) | §3, §5, §8 | 84.479,99 sí; 84.480,00 sí; 84.480,01 no; y 84.480,00 en individual, no |
| $33,000.00 (individual, art. 4 sexties.3) | §10 | 32.999,99 sí; 33.000,00 sí; 33.000,01 no |
| $52,800.00 (conjunta, art. 4 sexties.3) | §10 | 52.799,99 sí; 52.800,00 sí; 52.800,01 no; y 52.800,00 en individual, no |
| 365 días | §6 y §7 | 364 días → 797,808… → 797,81; 365 → 800,00; 366 → fracción acotada a 1 → 800,00; 1 día → 2,1917… → 2,19; 73 días → 160,00 |
| un año, dos ejercicios, seis meses, 15 euros mensuales por metro cuadrado | §11 | viven en `requirements_met`: par true/false con el mismo importe en §2, §4 y §6 |

### 14.1 Por qué el tope de 2.000 euros no puede morder en este scope

El tope por vivienda es `800 × (period_days ÷ 365)` con la fracción acotada en `[0, 1]`, así que nunca
supera los 800,00 euros; el tope «por contribuyente» de 2.000 euros solo muerde cuando la suma de
varias viviendas lo excede, y el scope recibe `net_rental_income` y `period_days` de una sola vivienda.
El caso §6 `Two_Thousand_Per_Taxpayer_Not_Binding` lo fija en el único punto en que el 50 % del
rendimiento iguala el tope de 2.000 y comprueba que lo que recorta es el tope por vivienda ($800.00).

### 14.2 Una limitación del formato, no del modelo

Un scope de test de Catala solo expone los **outputs** del scope que prueba: los `internal` de la
metadata congelada (`income_limit_met`, `deductible_expenses`, `per_dwelling_cap`,
`deductible_income`, `deductible_expenses_share`) no se pueden aseverar desde aquí, y el typecheck los
rechaza con «is not a declared output of scope». Por eso todas las aserciones son sobre
`landlord_insurance_premium_deduction`, `landlord_expenses_deduction`, `lease_renewal_deduction` y
`illegally_occupied_home_deduction`, y cada caso está montado para que el importe del output
identifique unívocamente qué rama legal se ha aplicado.

### 14.3 La escala autonómica no pertenece a este ticket

Los tramos de la escala y la coherencia de la columna «cuota íntegra» del cuadro del BOE (ADR 003
§1.2) los prueba el ticket de la escala de Illes Balears (`BalearicIslands_scale`), no los dos
artículos de este módulo: aquí no hay ninguna escala, solo porcentajes con tope.
