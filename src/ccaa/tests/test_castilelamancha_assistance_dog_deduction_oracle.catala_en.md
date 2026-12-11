> Using CastileLaMancha_assistance_dog_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CM-13 Deducción por gastos veterinarios y vacunación de perros de asistencia (art. 12 nonies)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), artículo **12 nonies** (líneas 645-666) y artículo
**13.2** (líneas 673-676), al que remite su apartado 5.d). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/castilla_la_mancha.json`, con
huella `976e70f2d56a3b14079d1f65f4889d3e61598e3c7e21e69188161527d9254548`.

## 0. Texto de los artículos (cita literal)

### Artículo 12 nonies (líneas 645-666)

```text
###### Artículo 12 nonies. Deducción por gastos derivados de controles veterinarios y vacunación por la tenencia de perros de asistencia.

1\. Los contribuyentes podrán aplicar una deducción en la cuota íntegra autonómica del impuesto del 30 por ciento de las cantidades satisfechas en el periodo impositivo en concepto de gastos veterinarios y vacunación derivados de la tenencia de perros de asistencia.

2\. El importe máximo de la deducción será de 100 euros anuales por contribuyente y será aplicable durante todo el periodo de tenencia del animal por parte del contribuyente.

3\. A los efectos de este artículo, se entenderá por perros de asistencia, los definidos en la letra cc) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales y en los artículos 2.h) y 4 de la Ley 5/2018, de 21 de diciembre, de acceso al entorno de las personas con discapacidad acompañadas de perros de asistencia.

4\. Tendrán la consideración de gastos deducibles siempre que hayan sido efectivamente satisfechos por el contribuyente, los relativos a vacunaciones, desparasitación, esterilización y demás tratamientos que resulten obligatorios conforme a la normativa específica aplicable a los perros de asistencia.

5\. La deducción solo será aplicable cuando concurran los siguientes requisitos:

a) Que se haya reconocido la unidad de vinculación entre el sujeto pasivo y el perro de asistencia por parte de la Consejería competente en materia de bienestar social, conforme a la Ley 5/2018, de 21 de diciembre, o por otra comunidad autónoma.

b) Que los gastos estén debidamente justificados mediante factura expedida por profesional o centro veterinario legalmente autorizado.

c) Que los gastos no hayan sido subvencionados por entidades públicas o privadas.

d) Que no se superen los importes previstos en el artículo 13.2 relativos a la base imponible.

> <small>Se añade por el art. 18.7 de la Ley 1/2026, de 26 de marzo. [Ref. BOE-A-2026-23387](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-23387)</small>
```

### Artículo 13.2 (líneas 673-676), al que remite el art. 12 nonies.5.d)

```text
2\. La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4, 5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.
```

## 1. Convenciones con las que se fijan los valores esperados

1. **El porcentaje es el 30 por 100 de las cantidades satisfechas** (art. 12 nonies.1). La deducción
   bruta es `30 % × veterinary_expenses_paid`. Un caso a 100,00 euros de gasto que espera 30,00
   distingue este módulo de los que aplican el 15 % (Andalucía) y del 20 % (Castilla-La Mancha 12 bis).
2. **Un solo redondeo, y redondea alejándose de cero** (ADR 003 §3.c.1, §3.e.1). La cadena se hace en
   `decimal` y se convierte a `money` una sola vez: `30 % × 1,15 = 0,345 → 0,35` (§2.5) y
   `30 % × 0,05 = 0,015 → 0,02` (§2.4). Los dos casos caen en el medio céntimo exacto: el primero
   distingue el redondeo alejándose de cero del «mitad al par» (`0,345 → 0,34`) y el segundo lo
   distingue del truncamiento (`0,015 → 0,01`).
3. **El tope de 100 euros es un importe de deducción, no una base** (art. 12 nonies.2: «El importe
   máximo **de la deducción** será de 100 euros anuales»). Se aplica **después** del porcentaje:
   `min(30 % × gastos; $100.00)`, y el 30 % se aplica a la totalidad de lo satisfecho, no a una base
   recortada a 333,33 euros. El umbral efectivo en gastos es 333,3333… euros; por eso
   `30 % × 333,32 = 99,996 → 100,00` ya agota el tope (§2.9) y `30 % × 333,31 = 99,993 → 99,99` no
   (§2.8).
4. **«por contribuyente»** (art. 12 nonies.2): el *scope* devuelve la deducción de **un**
   contribuyente. En tributación conjunta el tope **no** se duplica: con 1.000,00 euros de gastos y
   modalidad conjunta la deducción es 100,00 y no 200,00 (§4.5). El *scope* es el mismo en las dos
   modalidades y lo único que cambia con `filing_mode` es el umbral de base imponible (art. 13.2).
5. **«no sea superior a 27.000 euros … o a 36.000 euros»** (art. 13.2, traído por el art. 12
   nonies.5.d) → `<= U` (ADR 003 §1.1, fila «no supere»): el valor exacto del umbral **cumple** y
   `u + 0,01` **no cumple**. El umbral es 27.000,00 en tributación individual y 36.000,00 en
   conjunta, y se elige por `filing_mode`.
6. **La magnitud limitada es la suma de las dos bases, no cada una** (art. 13.2: «entendiendo como
   tal la suma de la base imponible general y la del ahorro»). 20.000,00 + 7.000,00 = 27.000,00 pasa
   el umbral individual aunque ninguna base llegue sola al umbral (§3.2), y 20.000,00 + 7.000,01 =
   27.000,01 no pasa (§3.3).
7. **Las bases negativas entran en la suma con su signo** (art. 48.a LIRPF: la base del ahorro
   negativa se compensa; ADR 003 §4.4): el *scope* no las corrige ni las acota a cero. Una suma
   negativa no es «superior a 27.000 euros», así que el límite se cumple (§5.4 y §5.5).
8. **Suelo en `$0` de la deducción** (ADR 003 §4.1), aplicado a la deducción y no a la entrada: un
   gasto negativo entra con su signo y el `$0` lo corta al final (§5.1 a §5.3). El suelo se aplica
   **después** del porcentaje y del tope, de modo que ninguna combinación de entradas puede devolver
   un importe negativo.
9. **Orden de los dos recortes: primero el 30 %, después el tope de 100,00, y el suelo al final**, es
   decir `max($0, min(30 % × gastos; $100.00))` **solo si** se cumple el límite del art. 13.2; en otro
   caso la deducción es `$0.00` y el tope no actúa (§6.2 y §6.4). Un límite de base imponible
   incumplido no se compensa con un gasto pequeño ni con el tope.
10. **Clases de entrada del ticket: solo `negative_money`**, con evidencia literal en gastos (§5.1 a
    §5.3) y en las bases (§5.4 a §5.6). El ticket no declara `zero_divisor` (el *scope* no divide por
    ninguna entrada: el 30 % es un producto y el tope un `Money.min`), ni
    `empty_and_singleton_list` (no recibe listas), ni `boundary_dates` (no recibe fechas: el
    art. 12 nonies.2 resuelve la duración con «durante todo el periodo de tenencia del animal», que
    el *scope* no acota).
11. **No hay escala autonómica en este ticket.** El art. 12 nonies es una deducción de cuota que se
    resta de la cuota íntegra autonómica; los tramos y la columna «Cuota íntegra» de la escala de
    Castilla-La Mancha (art. 13 bis) se prueban en `test_castilelamancha_scale_oracle.catala_en.md`.
    Ningún caso de este fichero necesita `regional_gross_tax`: la deducción no se prorratea por
    cuota.
12. **Los requisitos 5.a), 5.b) y 5.c) no tienen entrada en la `catala-metadata` congelada**: la
    unidad de vinculación reconocida, la factura del veterinario autorizado y la ausencia de
    subvención son hechos acreditados que el llamador no entrega al *scope*. Todos los casos de este
    fichero los presuponen cumplidos, que es la única lectura compatible con la interfaz; el
    contraste está en `open_doubts` del cierre JSON.

## 2. Art. 12 nonies.1 y .2 — el 30 % y el máximo de 100,00 euros

Todos los casos de este apartado cumplen el art. 12 nonies.5.d): base imponible general 20.000,00 +
ahorro 7.000,00 = 27.000,00 ≤ 27.000,00, tributación individual. Así el único recorte que actúa es el
del apartado 2 y se aísla el porcentaje.

```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_Zero:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_Zero:
  # $0 de gastos con el límite de base imponible cumplido: 30 % × 0,00 = 0,00; ni el
  # tope ni el suelo actúan.
  definition result.veterinary_expenses_paid equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_One_Cent:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_One_Cent:
  # $0,01: 30 % × 0,01 = 0,003 → 0,00 (el céntimo más próximo es 0,00).
  definition result.veterinary_expenses_paid equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_Two_Cents:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_Two_Cents:
  # $0,02: 30 % × 0,02 = 0,006 → 0,01.
  definition result.veterinary_expenses_paid equals $0.02
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_Five_Cents_Half_Cent:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_Five_Cents_Half_Cent:
  # $0,05: 30 % × 0,05 = 0,015, medio céntimo exacto → 0,02 (redondeo alejándose de
  # cero, ADR 003 §3.e.1). Un módulo que truncara devolvería 0,01.
  definition result.veterinary_expenses_paid equals $0.05
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.02
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_One_Fifteen_Half_Cent:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_One_Fifteen_Half_Cent:
  # $1,15: 30 % × 1,15 = 0,345, medio céntimo exacto → 0,35 alejándose de cero.
  # El «mitad al par» daría 0,34 y este caso lo delata.
  definition result.veterinary_expenses_paid equals $1.15
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.35
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_One_Hundred:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_One_Hundred:
  # 30 % × 100,00 = 30,00. Fija el tipo del art. 12 nonies.1 en el 30 por 100: con
  # el 15 % daría 15,00 y con el 20 % daría 20,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_Two_Hundred:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_Two_Hundred:
  # 30 % × 200,00 = 60,00, por debajo del tope.
  definition result.veterinary_expenses_paid equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $60.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Expenses_249_99:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Expenses_249_99:
  # 30 % × 249,99 = 74,997 → 75,00 (el tercer decimal es 7: no hay duda de redondeo).
  definition result.veterinary_expenses_paid equals $249.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $75.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_Below_333_31:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_Below_333_31:
  # Primer punto de frontera del tope de 100,00: 30 % × 333,31 = 99,993 → 99,99.
  # El umbral efectivo en gastos está en 333,3166… euros.
  definition result.veterinary_expenses_paid equals $333.31
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $99.99
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_Rounds_Up_To_100:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_Rounds_Up_To_100:
  # 30 % × 333,32 = 99,996 → 100,00 ya agota el tope por redondeo: min(100,00; 100,00)
  # = 100,00. Un módulo que truncara devolvería 99,99 y aquí se ve.
  definition result.veterinary_expenses_paid equals $333.32
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_At_Threshold_333_33:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_At_Threshold_333_33:
  # 30 % × 333,33 = 99,999 → 100,00: es el primer céntimo de gasto que llega al tope
  # sin superarlo (333,33 ≈ 1.000/3).
  definition result.veterinary_expenses_paid equals $333.33
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_Above_333_34:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_Above_333_34:
  # 30 % × 333,34 = 100,002 → 100,00: el tope muerde ya en el céntimo siguiente al
  # umbral (min(100,00; 100,00) = 100,00).
  definition result.veterinary_expenses_paid equals $333.34
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_666_67:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_666_67:
  # 30 % × 666,67 = 200,001 → 200,00 → tope: 100,00.
  definition result.veterinary_expenses_paid equals $666.67
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_One_Thousand:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_One_Thousand:
  # 30 % × 1.000,00 = 300,00 → tope: 100,00.
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_Ten_Thousand:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_Ten_Thousand:
  # 30 % × 10.000,00 = 3.000,00 → tope: 100,00. El tope es del importe de la
  # deducción, no de la base (convención §1.3): el 30 % no se aplica a una base
  # recortada a 333,33 euros.
  definition result.veterinary_expenses_paid equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $100.00
```

## 3. Art. 12 nonies.5.d) con el art. 13.2 — umbral de 27.000,00 en tributación individual

`income_limit_met = (general_tax_base + savings_tax_base) <= $27,000.00` con `Individual` y
`<= $36,000.00` con `Joint` (convenciones §1.5 y §1.6). Gastos 100,00 euros en todos los casos, de
modo que el límite es lo único que cambia el resultado: 30,00 si la deducción procede y 0,00 si no.

```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_Below_27_000:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_Below_27_000:
  # Suma 20.000,00 + 6.999,99 = 26.999,99 ≤ 27.000,00: procede. 30 % × 100,00 = 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_At_27_000:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_At_27_000:
  # Suma 20.000,00 + 7.000,00 = 27.000,00, el umbral exacto: «no sea superior a
  # 27.000 euros» incluye el valor exacto (ADR 003 §1.1) → procede, 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_Above_27_000:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_Above_27_000:
  # Suma 20.000,00 + 7.000,01 = 27.000,01 > 27.000,00: no procede, 0,00 aunque el
  # gasto esté acreditado y el 30 % diera 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_General_27_000_01:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_General_27_000_01:
  # La base general sola supera el umbral: 27.000,01 + 0,00 = 27.000,01 > 27.000,00 →
  # 0,00. El umbral se mide sobre la suma, pero con la base del ahorro a cero la suma
  # es la base general.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_General_26_999_99:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_General_26_999_99:
  # Espejo del caso anterior por abajo: 26.999,99 + 0,00 = 26.999,99 ≤ 27.000,00 →
  # 30 % × 100,00 = 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_General_27_000:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_General_27_000:
  # 27.000,00 + 0,00 = 27.000,00, umbral exacto en una sola base → procede, 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_Split_Over_Limit:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_Split_Over_Limit:
  # Ninguna base llega sola al umbral, pero la suma sí: 25.000,00 + 2.000,01 =
  # 27.000,01 > 27.000,00 → 0,00. Delata un módulo que compare cada base por separado.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $2,000.01
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

## 4. Art. 12 nonies.5.d) con el art. 13.2 — umbral de 36.000,00 en tributación conjunta

```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Joint_Below_36_000:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Joint_Below_36_000:
  # Conjunta: 30.000,00 + 5.999,99 = 35.999,99 ≤ 36.000,00 → 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Joint_At_36_000:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Joint_At_36_000:
  # Conjunta: 30.000,00 + 6.000,00 = 36.000,00, umbral exacto → procede, 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Joint_Above_36_000:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Joint_Above_36_000:
  # Conjunta: 30.000,00 + 6.000,01 = 36.000,01 > 36.000,00 → 0,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Joint_Same_Bases_As_Individual_Above:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Joint_Same_Bases_As_Individual_Above:
  # Las mismas bases que §3.3 (20.000,00 + 7.000,01 = 27.000,01) en conjunta: están
  # por debajo de 36.000,00 → procede, 30,00. Este par (§3.3 frente a este caso) es la
  # prueba de que el umbral se elige con filing_mode y no es fijo.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Joint_Cap_Not_Doubled:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Joint_Cap_Not_Doubled:
  # «100 euros anuales por contribuyente» (art. 12 nonies.2): en conjunta el tope no se
  # duplica en este scope, que devuelve la deducción de un contribuyente.
  # 30 % × 1.000,00 = 300,00 → 100,00 (no 200,00).
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Income_Individual_30_000_Fails:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Income_Individual_30_000_Fails:
  # 30.000,00 en tributación individual supera los 27.000,00 → 0,00, aunque la misma
  # suma pase en conjunta (§4.5). Un módulo con un solo umbral fijo falla en uno de los dos.
  definition result.veterinary_expenses_paid equals $1,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

## 5. Clase `negative_money` — importes negativos en los gastos y en las bases

```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Negative_Expenses:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Negative_Expenses:
  # negative_money: 30 % × (−500,00) = −150,00 → suelo de $0 (ADR 003 §4.1).
  definition result.veterinary_expenses_paid equals -$500.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Negative_Cent:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Negative_Cent:
  # negative_money en el céntimo: 30 % × (−0,01) = −0,003 → −0,00; el suelo devuelve
  # exactamente $0,00 y no un cero negativo.
  definition result.veterinary_expenses_paid equals -$0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Negative_Half_Cent:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Negative_Half_Cent:
  # 30 % × (−1,15) = −0,345 → −0,35 alejándose de cero; el suelo lo lleva a $0,00
  # (el signo no cambia el redondeo, solo el suelo lo corta).
  definition result.veterinary_expenses_paid equals -$1.15
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Negative_General_Base:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Negative_General_Base:
  # negative_money en la base general: −5.000,00 + 10.000,00 = 5.000,00 ≤ 27.000,00 →
  # procede. 30 % × 100,00 = 30,00. Una base negativa no se acota a cero: entra con su
  # signo en la suma (ADR 003 §4.4).
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Both_Bases_Negative:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Both_Bases_Negative:
  # Las dos bases negativas: −20.000,00 + (−7.000,00) = −27.000,00. Una suma negativa
  # no es «superior a 27.000 euros», así que el límite del art. 13.2 se cumple y la
  # deducción procede: 30 % × 100,00 = 30,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals -$20,000.00
  definition result.savings_tax_base equals -$7,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Negative_Savings_Base_At_Limit:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Negative_Savings_Base_At_Limit:
  # La base del ahorro negativa compensa (art. 48.a LIRPF): 30.000,00 + (−3.000,00) =
  # 27.000,00, umbral exacto → procede, 30,00. Con el ahorro a cero el mismo caso sería
  # 30.000,00 > 27.000,00 y la deducción 0,00.
  definition result.veterinary_expenses_paid equals $100.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals -$3,000.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Negative_Expenses_Over_Limit:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Negative_Expenses_Over_Limit:
  # Las dos clases de recorte a la vez con signos opuestos: gastos −500,00 y base
  # imponible 30.000,00 (individual, fuera del límite) → 0,00. Ni el suelo deja pasar un
  # negativo ni el límite incumplido se puede compensar.
  definition result.veterinary_expenses_paid equals -$500.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```

## 6. Combinaciones del tope y del límite de base imponible

```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_Within_Joint_Limit:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_Within_Joint_Limit:
  # Tope y límite a la vez, los dos cumplidos: gastos 666,67 (30 % = 200,001 → 200,00,
  # tope 100,00) y base 36.000,00 en conjunta (umbral exacto) → 100,00.
  definition result.veterinary_expenses_paid equals $666.67
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Cap_With_Limit_Failed:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Cap_With_Limit_Failed:
  # El mismo gasto con la base un céntimo por encima: 36.000,01 > 36.000,00 → 0,00. El
  # tope no rescata una deducción cuyo requisito 5.d) no se cumple.
  definition result.veterinary_expenses_paid equals $666.67
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Zero_Expenses_Over_Limit:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Zero_Expenses_Over_Limit:
  # Gasto $0,00 con la base fuera del límite: 0,00 tanto por el porcentaje como por el
  # requisito 5.d). El caso no distingue las dos causas, pero fija que el resultado es
  # $0,00 y no un importe negativo o indeterminado.
  definition result.veterinary_expenses_paid equals $0.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Full_Cap_Over_Limit:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Full_Cap_Over_Limit:
  # Gasto muy alto con la base un céntimo por encima del umbral individual:
  # 30 % × 10.000,00 = 3.000,00 habría dado 100,00, pero 27.000,01 > 27.000,00 → 0,00.
  definition result.veterinary_expenses_paid equals $10,000.00
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.assistance_dog_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2CM13_Assistance_Dog_Maximum_Just_Below_Cap:
  output result scope CastileLaMancha_assistance_dog_deduction.CastileLaManchaAssistanceDogDeduction
scope Test_W2CM13_Assistance_Dog_Maximum_Just_Below_Cap:
  # El último céntimo de gasto que todavía no agota el tope, en conjunta y con el
  # límite justo en el umbral: 30 % × 333,31 = 99,993 → 99,99 con base 36.000,00.
  definition result.veterinary_expenses_paid equals $333.31
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Joint
  assertion result.assistance_dog_deduction = $99.99
```

## 7. Lo que este fichero no prueba, y por qué

1. **No hay casos de escala autonómica ni de la columna «Cuota íntegra» del art. 13 bis**: el
   art. 12 nonies no es un tramo de escala y ninguna de sus magnitudes se calcula a partir de la
   escala. Esa cobertura vive en `test_castilelamancha_scale_oracle.catala_en.md` y en
   `src/core/tests/test_fiscal_math.catala_en.md` (ADR 003 §1.2).
2. **No hay `zero_divisor`, `empty_and_singleton_list` ni `boundary_dates`**: la
   `catala-metadata` congelada no recibe divisores (el 30 % es un producto y el tope un
   `Money.min`), ni listas, ni fechas. La duración del art. 12 nonies.2 («durante todo el periodo de
   tenencia del animal por parte del contribuyente») no se acota en el *scope* y por eso no tiene
   frontera temporal que probar.
3. **`$100.00` no es un umbral de base imponible** sino un tope de deducción, y las fronteras de ese
   tope caen en los gastos: 333,31 / 333,32 / 333,33 / 333,34 euros (§2.8 a §2.11). Los umbrales en
   dinero del ticket ($27.000,00 y $36.000,00) se prueban por sus tres puntos en §3 y §4.
4. **La remisión del art. 12 nonies.5.d) al art. 13.2 es literal en el texto fijado** y el *scope*
   la modela como requisito propio; queda en `open_doubts` del cierre JSON que el art. 13.2 no
   enumere el art. 12 nonies entre las deducciones a las que impone su límite. Este fichero prueba la
   lectura de la spec congelada (el límite **sí** se aplica), no una lectura alternativa.
