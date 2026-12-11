> Using LaRioja_sport_and_ela_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-LR-12 Deducciones para fomentar el ejercicio físico y la práctica deportiva y para los enfermos de ELA (art. 32.17 y 32.18)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación congelada están mal, y se escala con el cierre JSON del ticket.

Norma fijada: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), **artículo 32.17** (líneas 743-762) y **artículo 32.18**
(líneas 763-778). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, con huella
`ad7d47586da417dd3d6d469be2cb9d30ddf65f718bd7754e3990fe9d003139be`. Los dos *scopes* del módulo son
`LaRiojaSportDeduction` (art. 32.17) y `LaRiojaElaDeduction` (art. 32.18), y la estructura de gasto
deportivo es `LaRiojaSportExpense` (`amounts_paid`, `beneficiary_over_65`,
`beneficiary_disability_level`).

## 0. Texto de los artículos (cita literal)

### Artículo 32.17

```text
17\. Deducción para fomentar el ejercicio físico y la práctica deportiva.

Con efectos desde el 1 de enero de 2023, los gastos del contribuyente, del cónyuge y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar en servicios relativos al ejercicio físico y la práctica deportiva darán derecho a una deducción del 30 % o del 100 % en el caso de mayores de 65 años y de quienes acrediten un grado de discapacidad igual o superior al 33 %. El límite máximo de esta deducción será 300 euros anuales.

Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales.

Exclusivamente darán derecho a esta deducción las cantidades desembolsadas por los siguientes servicios relativos al ejercicio físico y la práctica deportiva:

a) Los prestados en gimnasios e instalaciones deportivas.

b) Los prestados por las entidades inscritas en el Registro del Deporte de La Rioja.

c) Las clases para la práctica del deporte o la educación física.

d) Las licencias federativas emitidas por una federación riojana.

Asimismo, será necesario que los servicios estén originados en el periodo impositivo y sean realizados en el ámbito territorial de La Rioja.

Esta deducción quedará condicionada a su justificación documental mediante la correspondiente factura completa u ordinaria, en los términos previstos por la legislación sobre las obligaciones de facturación, sin que en ningún caso tenga tal condición la factura simplificada.

```

### Artículo 32.18

```text
18\. Deducción destinada a los enfermos de ELA.

Los gastos del contribuyente, del cónyuge, y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar relacionados con el diagnóstico y tratamiento de la esclerosis lateral amiotrófica darán derecho a una deducción del 50 %. El límite máximo de esta deducción será 2.000 euros anuales.

Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales.

Exclusivamente darán derecho a esta deducción las cantidades desembolsadas por los siguientes conceptos:

a) Los servicios prestados por profesionales sanitarios.

b) Los tratamientos sanitarios prescritos por profesionales sanitarios.

c) Los destinados a paliar los síntomas de la enfermedad.

Esta deducción quedará condicionada a su justificación documental mediante la correspondiente factura completa u ordinaria, en los términos previstos por la legislación sobre las obligaciones de facturación, sin que en ningún caso tenga tal condición la factura simplificada.

```

## 1. Convenciones con las que se fijan los valores esperados (ADR 003)

| Fórmula del BOE | Operador en el modelo | Fuente |
| :--- | :--- | :--- |
| «una deducción del 30 % o del 100 % en el caso de mayores de 65 años y de quienes acrediten un grado de discapacidad igual o superior al 33 %» (art. 32.17) | por persona: 100 % si `beneficiary_over_65` **o** el grado es 33 % o más; 30 % en otro caso | lectura literal (disyunción) |
| «mayores de 65 años» (art. 32.17) | hecho acreditado del llamador: `beneficiary_over_65 = true` | ADR 003 §1.1, fila «mayor de N años» (`completed_age >= N`), resuelto a la fecha de devengo por el art. 61.3.ª LIRPF |
| «grado de discapacidad igual o superior al 33 %» (art. 32.17) | `beneficiary_disability_level` distinto de `None` | ADR 003 §1.1, fila «igual o superior a U» (`>= U`) |
| «El límite máximo de esta deducción será 300 euros anuales» (art. 32.17) | `Money.min` del importe de la deducción con `$300.00`, **después** del porcentaje | ADR 003 §3.b |
| «El límite máximo de esta deducción será 2.000 euros anuales» (art. 32.18) | `Money.min` del importe de la deducción con `$2,000.00`, **después** del porcentaje | ADR 003 §3.b |
| «las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales» (arts. 32.17 y 32.18) | `÷ max(taxpayers_sharing_deduction, 1)` del importe y del tope, con una sola conversión a `money` al final | ADR 003 §3.c.1, §3.d.1 y §3.e.2 |
| «30 %», «50 %» y «100 %» | fracción en `[0, 1]` (`0.3`, `0.5`, `1.0`) | ADR 003 §3.e.2 |

Consecuencias que se usan en las cuentas:

1. **Un solo redondeo por magnitud, y redondea** (ADR 003 §3.c.1 y §3.d.1). El porcentaje, la suma
   de los gastos y el prorrateo se arrastran en `decimal`, y la conversión a `money` se hace una vez,
   al céntimo más próximo y **mitad al alza en valor absoluto** (`src/core/fiscal_types.catala_en.md`
   §4.2: `$1 / 8 = $0.13`). Por eso `30 % × 0,05 = 0,015` da `0,02`, `30 % × 0,01 = 0,003` da
   `0,00`, `50 % × 0,01 = 0,005` da `0,01` y `50 % × 0,05 = 0,025` da `0,03`. Un módulo que truncara
   fallaría los casos `…_Five_Cents` de las dos deducciones.
2. **El 30 % y el 100 % son tipos alternativos de la misma magnitud, no dos deducciones que se
   sumen.** El texto coordina dos grupos de personas («mayores de 65 años» y «quienes acrediten un
   grado de discapacidad igual o superior al 33 %») con una «o» inicial, de modo que **basta uno** de
   los dos hechos para el 100 %: quien cumple los dos no acumula 130 % ni 200 %, y quien no cumple
   ninguno se queda en el 30 %. Las cuatro combinaciones están probadas (§2.4 a §2.7).
3. **El porcentaje se predica de los gastos de cada persona, no del total de la lista.** El art. 32.17
   habla «de los gastos del contribuyente, del cónyuge y de aquellas personas que den derecho a la
   aplicación del mínimo personal y familiar», y la estructura `LaRiojaSportExpense` lleva un importe y
   su condición por cada una de esas personas. Los casos con dos personas de distinta condición (§2.9 y
   §2.10) discriminan esta lectura frente a la de aplicar un solo tipo al total.
4. **El tope de 300,00 y el de 2.000,00 son importes de la deducción, no bases.** El art. 32.17 dice
   «el límite máximo **de esta deducción**» y el art. 32.18 lo mismo, así que se aplican **después** del
   porcentaje: `min(30 % × gastos; 300,00)` y `min(50 % × gastos; 2.000,00)`. El tipo se aplica a la
   totalidad de lo satisfecho y no a una base recortada a 1.000,00 ni a 4.000,00 euros.
5. **El tope es único por declaración y se prorratea junto con las cantidades**: 300,00 al año y
   2.000,00 al año, divididos entre los contribuyentes con derecho a la deducción; con dos
   contribuyentes el tope de cada uno es 150,00 y 1.000,00 respectivamente (§5).
6. **Suelo `$0` en la deducción y en cada sumando por separado** (ADR 003 §4.1): un gasto negativo de
   una persona no resta de la deducción de otra (§6.1 y §6.2). Es una minoración de la cuota, nunca un
   importe negativo.
7. **Los umbrales de 65 años y del 33 % no llegan al módulo como fechas ni como edades**: la
   `catala-metadata` congelada recibe un `boolean` y un `Fiscal_types.DisabilityLevel` ya resueltos por
   el llamador (`AGENTS.md` §5.2 y ADR 003 §4.2: lo que no está en `sources/` no se modela aquí). Este
   Oracle los prueba en el único punto que el modelo expone —`false` frente a `true`, `None` frente a
   `Between33And65` y `AtLeast65`— y los documenta como fronteras del llamador (§4).
8. **El divisor nunca es cero** (ADR 003 §3.e.2): `max(taxpayers_sharing_deduction, 1)`. La
   precondición del contrato es `>= 1`, y el divisor a `0` se comporta como `1` en lugar de lanzar una
   división por cero (§5.6 y §5.7). Es la evidencia de la clase `zero_divisor` que declara el backlog.
9. **El art. 32.17 tiene una cláusula de efecto temporal** (art. 32.17: «Con efectos desde el 1 de
   enero de 2023») y una de período (art. 32.17: «será necesario que los servicios estén originados en
   el periodo impositivo»). Ninguna de las dos discrimina dentro de la Oleada 2: todos los períodos
   modelados son posteriores a 2023 y el período impositivo es el del devengo que el llamador entrega
   en `accrual_date` (`consumes` del backlog, desde `TaxPeriod`). Lo que sí se prueba es que la fecha
   de devengo —incluido un 29 de febrero bisiesto y los fines de mes— **no altera** la deducción
   (§6.3), porque el texto no la condiciona a ningún día concreto.
10. **No hay escala autonómica en este ticket.** Los arts. 32.17 y 32.18 son deducciones que se restan
    de la cuota íntegra autonómica; los tramos y la columna «Cuota íntegra» de la escala de La Rioja se
    prueban en `test_larioja_scale_oracle.catala_en.md` y no se replican aquí.
11. **No hay cadena de excepciones que probar.** Ni el art. 32.17 ni el art. 32.18 declaran
    incompatibilidad ni remiten a otro apartado que haga prevalecer un supuesto sobre otro, a
    diferencia de los arts. 32.11.3, 32.12.4.º, 32.14.f y 32.16 de la misma ley. La única prelación
    interna del art. 32.17 es el tipo del 100 % sobre el tipo general del 30 % (§1.2), que se resuelve
    por persona y no con un `label`. En consecuencia, las dos deducciones **son compatibles y no se
    prorratean entre sí**: cada una tiene su propio porcentaje y su propio tope (§7).

## 2. Art. 32.17 — el tipo del 30 % o del 100 %, por persona

`deducción = max($0, min(Σ_i tipo_i × amounts_paid_i ; $300.00) ÷ max(n, 1))`, con
`tipo_i = 100 %` si `beneficiary_over_65` o el grado de discapacidad es 33 % o más, y `30 %` en otro
caso. Todos los casos de este apartado son de un solo contribuyente (`n = 1`) y de una sola persona
salvo donde se dice.

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Zero:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Zero:
  # $0 de la entrada: 30 % × 0,00 = 0,00. Ni el suelo ni el tope actúan.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $0.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_One_Cent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_One_Cent:
  # $0,01: 30 % × 0,01 = 0,003 → 0,00 (el céntimo más próximo es 0,00).
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $0.01 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Five_Cents:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Five_Cents:
  # $0,05: 30 % × 0,05 = 0,015 → 0,02 (mitad al alza en valor absoluto, ADR 003 §3.d.1).
  # Un módulo que truncara devolvería 0,01 y este caso lo delata.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $0.05 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.02
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Thirty_Percent_Basic:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Thirty_Percent_Basic:
  # Persona sin ninguno de los dos hechos: 30 % × 100,00 = 30,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Not_Over_65_Not_Disabled:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Not_Over_65_Not_Disabled:
  # Ni mayor de 65 años ni discapacidad del 33 %: el tipo general. 30 % × 200,00 = 60,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $60.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Over_65_Hundred_Percent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Over_65_Hundred_Percent:
  # Solo el hecho de la edad: «una deducción del 30 % o del 100 % en el caso de mayores de
  # 65 años» → 100 % × 200,00 = 200,00 (el tope de 300,00 no llega).
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Disability_33_Hundred_Percent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Disability_33_Hundred_Percent:
  # Solo el hecho de la discapacidad, en el valor exacto del umbral: «igual o superior al 33 %»
  # → Between33And65 es el grado del 33 % y cumple (ADR 003 §1.1). 100 % × 200,00 = 200,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: false -- beneficiary_disability_level: Between33And65 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Disability_At_Least_65:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Disability_At_Least_65:
  # Grado superior al 33 % (AtLeast65): sigue siendo «igual o superior al 33 %».
  # 100 % × 200,00 = 200,00, el mismo importe que con Between33And65: el texto no gradúa.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: false -- beneficiary_disability_level: AtLeast65 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Both_Facts_Do_Not_Add:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Both_Facts_Do_Not_Add:
  # Los dos hechos a la vez sobre la misma persona: el tipo sigue siendo el 100 %, no el 130 % ni
  # el 200 % (convención §1.2). 100 % × 200,00 = 200,00; la lectura aditiva daría 260,00 o 400,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: AtLeast65 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Two_Persons_Different_Rates:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Two_Persons_Different_Rates:
  # El tipo se predica de los gastos de cada persona (convención §1.3): 100 % × 200,00 = 200,00
  # (mayor de 65) y 30 % × 500,00 = 150,00 (segunda persona) → 350,00 → tope 300,00 → 300,00.
  # Un módulo que aplicara un solo tipo al total daría 400,00 (todo al 100 %) o 210,00 (todo al 30 %),
  # y en ambos casos chocaría con el tope: el caso que discrimina de verdad es §2.10.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None };
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $500.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Two_Persons_Below_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Two_Persons_Below_Cap:
  # Mismo reparto de tipos, con importes que no llegan al tope para que el tipo de cada persona se
  # vea en el resultado: 100 % × 100,00 = 100,00 + 30 % × 100,00 = 30,00 → 130,00.
  # Con un único tipo aplicado al total saldrían 200,00 (100 %) o 60,00 (30 %).
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: Between33And65 };
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $130.00
```

## 3. Art. 32.17 — fronteras del tope de 300,00 euros

El tope es un importe de la deducción (convención §1.4). Se prueba en `u - 0,01`, `u` y `u + 0,01`
tanto por la vía del 100 % —donde el importe satisfecho y la deducción coinciden hasta el tope, de modo
que la frontera se ve en euros de gasto— como por la vía del 30 %, donde la frontera está en
`300 ÷ 0,3 = 1.000,00` euros de gasto.

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Below_300:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Below_300:
  # u - 0,01 del tope por la vía del 100 %: 100 % × 299,99 = 299,99, por debajo de 300,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $299.99 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $299.99
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Exact_300:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Exact_300:
  # u exacto: 100 % × 300,00 = 300,00 = tope; min(300,00; 300,00) = 300,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $300.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Above_300:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Above_300:
  # u + 0,01: 100 % × 300,01 = 300,01 → tope: 300,00. El tope muerde en el céntimo exacto.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $300.01 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Below:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Below:
  # u - 0,01 del tope por la vía del 30 %: 30 % × 999,98 = 299,994 → 299,99 (un solo redondeo).
  # El umbral efectivo en gasto es 1.000,00 euros.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $999.98 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $299.99
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Rounds_To_300:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Rounds_To_300:
  # 30 % × 999,99 = 299,997 → 300,00 (mitad al alza, ADR 003 §3.d.1). La deducción ya vale el tope
  # aunque el gasto no llegue a 1.000,00: un módulo que truncara devolvería 299,99.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $999.99 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Exact:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Exact:
  # u exacto por la vía del 30 %: 30 % × 1.000,00 = 300,00 = tope.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Above:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Above:
  # u + 0,01 por la vía del 30 %: 30 % × 1.000,01 = 300,003 → 300,00 (el tope y el céntimo
  # coinciden: min(300,003; 300,00) = 300,00).
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.01 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Two_Cents_Above:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Thirty_Percent_Two_Cents_Above:
  # 30 % × 1.000,02 = 300,006 → 300,01 sin tope; el tope lo devuelve a 300,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.02 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Cap_Ten_Thousand:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Cap_Ten_Thousand:
  # 30 % × 10.000,00 = 3.000,00 → tope: 300,00. El tope es del importe de la deducción, no de la
  # base (convención §1.4): el 30 % se aplica a la totalidad del gasto.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $10,000.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```

## 4. Art. 32.18 — el 50 % con el tope de 2.000,00 euros

`deducción = max($0, min(50 % × amounts_paid ; $2,000.00) ÷ max(n, 1))`. El art. 32.18 no distingue
edades ni grados de discapacidad: el 50 % es único, así que los umbrales de este artículo son los del
tope (2.000,00 euros, frontera en 4.000,00 euros de gasto).

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Zero:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Zero:
  # $0 de gasto: 50 % × 0,00 = 0,00.
  definition result.amounts_paid equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_One_Cent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_One_Cent:
  # 50 % × 0,01 = 0,005 → 0,01 (mitad al alza en valor absoluto, ADR 003 §3.d.1). Es el caso que
  # separa el redondeo del truncamiento con un solo céntimo.
  definition result.amounts_paid equals $0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Two_Cents:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Two_Cents:
  # 50 % × 0,02 = 0,01 exacto: dos céntimos de gasto dan un céntimo de deducción.
  definition result.amounts_paid equals $0.02
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Five_Cents:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Five_Cents:
  # 50 % × 0,05 = 0,025 → 0,03 (mitad al alza). Truncar daría 0,02.
  definition result.amounts_paid equals $0.05
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.03
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Hundred:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Hundred:
  # 50 % × 100,00 = 50,00, muy por debajo del tope.
  definition result.amounts_paid equals $100.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $50.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Thousand:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Thousand:
  # 50 % × 1.000,00 = 500,00.
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Cap_Below_2000:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Cap_Below_2000:
  # u - 0,01 del tope: 50 % × 3.999,98 = 1.999,99, por debajo de 2.000,00.
  definition result.amounts_paid equals $3,999.98
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $1,999.99
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Cap_Exact_2000:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Cap_Exact_2000:
  # u exacto: 50 % × 4.000,00 = 2.000,00 = tope; min(2.000,00; 2.000,00) = 2.000,00.
  # El umbral efectivo del tope en gasto es 4.000,00 euros.
  definition result.amounts_paid equals $4,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Cap_Above_2000:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Cap_Above_2000:
  # u + 0,01: 50 % × 4.000,02 = 2.000,01 → tope: 2.000,00.
  definition result.amounts_paid equals $4,000.02
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Cap_Ten_Thousand:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Cap_Ten_Thousand:
  # 50 % × 10.000,00 = 5.000,00 → tope: 2.000,00. El tope es del importe de la deducción.
  definition result.amounts_paid equals $10,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $2,000.00
```

## 5. Prorrateo «por partes iguales» y divisor a cero

El art. 32.17 y el art. 32.18 dicen lo mismo: «las cantidades satisfechas y el límite de la misma se
prorratearán por partes iguales». Se reparten las dos magnitudes, de modo que la cuenta es
`min(tipo × gastos ; tope) ÷ n` con un solo redondeo al final (ADR 003 §3.c.1). El divisor se acota con
`max(n, 1)` (ADR 003 §3.e.2): `n = 0` se comporta como `n = 1` y no lanza división por cero.

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Proration_Two_Taxpayers_Cap_Bites:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Proration_Two_Taxpayers_Cap_Bites:
  # Dos contribuyentes con derecho: 100 % × 400,00 = 400,00 ÷ 2 = 200,00 de cantidad satisfecha y
  # 300,00 ÷ 2 = 150,00 de tope → min(200,00; 150,00) = 150,00. Prueba que el tope también se
  # prorratea: sin prorratear el tope saldrían 200,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $400.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Proration_Two_Taxpayers_No_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Proration_Two_Taxpayers_No_Cap:
  # 30 % × 200,00 = 60,00 ÷ 2 = 30,00; tope 300,00 ÷ 2 = 150,00, que no muerde.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Proration_Three_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Proration_Three_Taxpayers:
  # 100 % × 900,00 = 900,00 ÷ 3 = 300,00 de cantidad y 300,00 ÷ 3 = 100,00 de tope
  # → min(300,00; 100,00) = 100,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $900.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.sport_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Proration_Four_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Proration_Four_Taxpayers:
  # 100 % × 400,00 = 400,00 ÷ 4 = 100,00 de cantidad y 300,00 ÷ 4 = 75,00 de tope → 75,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $400.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.sport_deduction = $75.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Proration_Two_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Proration_Two_Taxpayers:
  # 50 % × 4.000,00 = 2.000,00 ÷ 2 = 1.000,00 de cantidad y 2.000,00 ÷ 2 = 1.000,00 de tope
  # → 1.000,00.
  definition result.amounts_paid equals $4,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ela_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Proration_Two_Taxpayers_No_Cap:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Proration_Two_Taxpayers_No_Cap:
  # 50 % × 1.500,00 = 750,00 ÷ 2 = 375,00; tope 1.000,00, que no muerde.
  definition result.amounts_paid equals $1,500.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.ela_deduction = $375.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Proration_Three_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Proration_Three_Taxpayers:
  # 50 % × 600,00 = 300,00 ÷ 3 = 100,00.
  definition result.amounts_paid equals $600.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.ela_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Proration_Four_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Proration_Four_Taxpayers:
  # 50 % × 10.000,00 = 5.000,00 → tope 2.000,00 ÷ 4 = 500,00. El tope se prorratea antes de
  # aplicarse: sin prorratear saldrían 2.000,00.
  definition result.amounts_paid equals $10,000.00
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.ela_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Zero_Divisor:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Zero_Divisor:
  # zero_divisor: el divisor del reparto a 0 se acota con max(taxpayers_sharing_deduction, 1)
  # (ADR 003 §3.e.2), así que se comporta como un contribuyente: 30 % × 300,00 = 90,00 ÷ 1 = 90,00.
  # Un módulo que dividiera por el valor recibido lanzaría división por cero.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $300.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.sport_deduction = $90.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Zero_Divisor:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Zero_Divisor:
  # zero_divisor en el art. 32.18: 50 % × 1.000,00 = 500,00 ÷ max(0, 1) = 500,00.
  definition result.amounts_paid equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.ela_deduction = $500.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Singleton_Divisor:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Singleton_Divisor:
  # Un solo contribuyente con derecho (n = 1) sobre 100 % × 120,00 = 120,00: el reparto no altera
  # nada y el tope de 300,00 no muerde → 120,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $120.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $120.00
```

## 6. Clases de entrada que declara el ticket

### 6.1 `negative_money`

El suelo de `$0` es de la deducción y de **cada sumando por separado** (ADR 003 §4.1): un gasto
negativo de una persona no resta de la deducción que generan las demás.

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Negative_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Negative_Expense:
  # negative_money: 30 % × (−500,00) = −150,00 → suelo de $0.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: -$500.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Negative_Cent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Negative_Cent:
  # negative_money en el céntimo: 30 % × (−0,01) = −0,003 → −0,00; el suelo devuelve exactamente
  # $0,00 y no un cero negativo.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: -$0.01 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Negative_And_Positive_Persons:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Negative_And_Positive_Persons:
  # El suelo actúa sumando a sumando: 30 % × (−500,00) = −150,00 se acota a 0,00 y no resta de los
  # 100 % × 200,00 = 200,00 de la otra persona → 200,00 (con un suelo solo al final saldrían 50,00).
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: -$500.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None };
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Negative_Expense:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Negative_Expense:
  # negative_money: 50 % × (−1.000,00) = −500,00 → suelo de $0.
  definition result.amounts_paid equals -$1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Ela_Negative_Cent:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Ela_Negative_Cent:
  # negative_money en el céntimo: 50 % × (−0,01) = −0,005 → −0,01 → suelo de $0,00.
  definition result.amounts_paid equals -$0.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.ela_deduction = $0.00
```

### 6.2 `empty_and_singleton_list`

El art. 32.17 recibe una lista de personas: se prueban los dos extremos del recorrido, la lista vacía
(no hay ningún gasto, deducción `$0,00`) y la lista de un solo elemento, que ya cubren todos los casos
de §2 a §5, aquí con el importe exacto de una factura redonda.

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Empty_List:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Empty_List:
  # empty_and_singleton_list (vacía): sin ningún gasto la suma es 0 y la deducción $0,00. El tope de
  # 300,00 no se aplica a una lista sin elementos ni el suelo produce un importe negativo.
  definition result.expenses equals []
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Singleton_List:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Singleton_List:
  # empty_and_singleton_list (un elemento): 30 % × 1.000,00 = 300,00 = tope → 300,00.
  definition result.expenses equals [LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $1,000.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Empty_List_Two_Taxpayers:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Empty_List_Two_Taxpayers:
  # Lista vacía con dos contribuyentes: el divisor existe pero el dividendo es 0 → $0,00.
  definition result.expenses equals []
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $0.00
```

### 6.3 `boundary_dates`

La deducción no depende de una fecha concreta: el art. 32.17 solo exige que los servicios «estén
originados en el periodo impositivo», y el período lo fija el devengo que el llamador entrega
(convención §1.9). Los casos fijan el mismo hecho económico en los días que rompen los cómputos de
plazos: fin de mes del ejercicio, 30 de junio, 31 de enero y 29 de febrero de un año bisiesto (período
acortado por fallecimiento, art. 13.2 LIRPF), y la deducción es la misma en todos.

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Accrual_Year_End:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Accrual_Year_End:
  # boundary_dates: devengo del 31 de diciembre (art. 12.2 LIRPF). 30 % × 100,00 = 30,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Accrual_June_End:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Accrual_June_End:
  # Mismo hecho económico con devengo el 30 de junio (fin de mes de 30 días): 30 % × 100,00 = 30,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2026-06-30|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Accrual_January_End:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Accrual_January_End:
  # Devengo el 31 de enero (fin de mes de 31 días): 30 % × 100,00 = 30,00.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2027-01-31|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Sport_Accrual_Leap_Day:
  output result scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
scope Test_W2LR12_Oracle_Sport_Accrual_Leap_Day:
  # boundary_dates: devengo el 29 de febrero de un año bisiesto, que es la fecha de un período
  # impositivo acortado por fallecimiento (art. 13 LIRPF). 30 % × 100,00 = 30,00: la deducción no
  # se reduce por un período inferior al año natural.
  definition result.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $100.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition result.accrual_date equals |2024-02-29|
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $30.00
```

## 7. Las dos deducciones son compatibles y no se prorratean entre sí

Ni el art. 32.17 ni el art. 32.18 declaran incompatibilidad —a diferencia de los arts. 32.11.3,
32.12.4.º, 32.14.f y 32.16 y de la disposición adicional segunda de la misma ley—, y el art. 32.17 no
excluye los gastos de los servicios que el art. 32.18 computa. Cada *scope* tiene su propio porcentaje
(30 %/100 % y 50 %), su propio tope (300,00 y 2.000,00) y su propio reparto: el hecho de que los gastos
de una misma persona puedan dar derecho a las dos deducciones no obliga a repartirlos ni a elegir
(convención §1.11). Los casos siguientes llevan las dos salidas en el mismo test para fijarlo.

```catala
#[test]
declaration scope Test_W2LR12_Oracle_Both_Deductions_Accumulate:
  output sport scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
  output ela scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Both_Deductions_Accumulate:
  # Una persona mayor de 65 años con 200,00 de gasto deportivo y 2.400,00 de gasto en ELA, sin
  # reparto (n = 1 en los dos scopes):
  #   art. 32.17 = 100 % × 200,00 = 200,00 (tope 300,00, no muerde);
  #   art. 32.18 = 50 % × 2.400,00 = 1.200,00 (tope 2.000,00, no muerde).
  # Total 1.400,00: ninguna de las dos se recorta por la existencia de la otra.
  definition sport.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $200.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition sport.accrual_date equals |2026-12-31|
  definition sport.taxpayers_sharing_deduction equals 1
  definition ela.amounts_paid equals $2,400.00
  definition ela.taxpayers_sharing_deduction equals 1
  assertion sport.sport_deduction = $200.00
  assertion ela.ela_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Both_Deductions_Own_Caps:
  output sport scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
  output ela scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Both_Deductions_Own_Caps:
  # Los dos topes muerden a la vez y cada uno acota solo su deducción: 30 % × 10.000,00 = 3.000,00
  # → tope 300,00 en el art. 32.17; 50 % × 10.000,00 = 5.000,00 → tope 2.000,00 en el art. 32.18.
  # Un módulo que compartiera un único tope daría 300,00 en las dos o 2.000,00 en las dos.
  definition sport.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $10,000.00 -- beneficiary_over_65: false -- beneficiary_disability_level: None }]
  definition sport.accrual_date equals |2026-12-31|
  definition sport.taxpayers_sharing_deduction equals 1
  definition ela.amounts_paid equals $10,000.00
  definition ela.taxpayers_sharing_deduction equals 1
  assertion sport.sport_deduction = $300.00
  assertion ela.ela_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Both_Deductions_Own_Proration:
  output sport scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
  output ela scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Both_Deductions_Own_Proration:
  # Reparto independiente con dos contribuyentes en las dos deducciones:
  #   art. 32.17 = 100 % × 400,00 = 400,00 ÷ 2 = 200,00 frente al tope 300,00 ÷ 2 = 150,00 → 150,00;
  #   art. 32.18 = 50 % × 1.500,00 = 750,00 ÷ 2 = 375,00 frente al tope 1.000,00 → 375,00.
  definition sport.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $400.00 -- beneficiary_over_65: true -- beneficiary_disability_level: None }]
  definition sport.accrual_date equals |2026-12-31|
  definition sport.taxpayers_sharing_deduction equals 2
  definition ela.amounts_paid equals $1,500.00
  definition ela.taxpayers_sharing_deduction equals 2
  assertion sport.sport_deduction = $150.00
  assertion ela.ela_deduction = $375.00
```
```catala
#[test]
declaration scope Test_W2LR12_Oracle_Both_Deductions_Same_Person_Below_Caps:
  output sport scope LaRioja_sport_and_ela_deductions.LaRiojaSportDeduction
  output ela scope LaRioja_sport_and_ela_deductions.LaRiojaElaDeduction
scope Test_W2LR12_Oracle_Both_Deductions_Same_Person_Below_Caps:
  # Persona con discapacidad del 33 % exacta y los dos gastos por debajo de los topes:
  #   art. 32.17 = 100 % × 150,00 = 150,00 (no 30 % × 150,00 = 45,00);
  #   art. 32.18 = 50 % × 300,00 = 150,00.
  # El grado de discapacidad del art. 32.17 no altera el tipo del 50 % del art. 32.18.
  definition sport.expenses equals [
              LaRioja_sport_and_ela_deductions.LaRiojaSportExpense { -- amounts_paid: $150.00 -- beneficiary_over_65: false -- beneficiary_disability_level: Between33And65 }]
  definition sport.accrual_date equals |2026-12-31|
  definition sport.taxpayers_sharing_deduction equals 1
  definition ela.amounts_paid equals $300.00
  definition ela.taxpayers_sharing_deduction equals 1
  assertion sport.sport_deduction = $150.00
  assertion ela.ela_deduction = $150.00
```
