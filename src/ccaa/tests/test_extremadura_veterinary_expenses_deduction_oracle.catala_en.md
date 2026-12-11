> Using Extremadura_veterinary_expenses_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-EX-14 Deducción por gastos veterinarios de animales de compañía y perros de asistencia (art. 11 nonies)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículo **11 nonies**, líneas 661-692. La interfaz que
se prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/extremadura.json`,
con huella `2c66de3ae3e509c2cfa6aadb5a296963ae655b4b9b078659efc6d7d8c0c0d73d`.

## 0. Texto del artículo (cita literal)

```text
###### Artículo 11 nonies. Deducción en la cuota íntegra autonómica por gastos veterinarios.

1\. Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo en concepto de gastos por servicios veterinarios derivados de la tenencia de animales de compañía o de perros de asistencia.

El importe máximo de la deducción será de 100 euros por declaración, incrementándose hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de perros de asistencia.

2\. A los efectos de este artículo, se entenderá por:

a) Animales de compañía, los definidos en el párrafo a) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales o norma que la sustituya.

b) Perros de asistencia, los definidos en el párrafo cc) del artículo 3 de la Ley 7/2023, de 28 de marzo, y en su normativa reglamentaria de desarrollo.

Asimismo, se entenderán comprendidos en esta definición los perros de aviso que, cumpliendo los requisitos establecidos en la normativa estatal que regule la actividad y bienestar de los perros de asistencia, se destinen a la protección y acompañamiento de las personas víctimas de violencia de género, siempre que tengan dicha consideración conforme a lo previsto en la Ley Orgánica 1/2004, de 28 de diciembre, de Medidas de Protección Integral con la Violencia de Género, o en las normas que las sustituyan.

c) Gastos por servicios veterinarios: los correspondientes a consultas veterinarias, vacunaciones, desparasitaciones, pruebas diagnósticas, intervenciones quirúrgicas, tratamientos farmacológicos, hospitalización, servicios de urgencias, atención especializada, así como cualquier otro servicio profesional prestado por personal veterinario legalmente habilitado.

Quedan excluidos los gastos de carácter meramente estético, recreativo o accesorio que no respondan a una necesidad sanitaria del animal.

3\. Serán requisitos para la aplicación de la deducción:

– Que en el caso de animales de compañía se ostente la titularidad en los términos establecidos en el apartado dd) del artículo 3 de la Ley 7/2023, de 28 de marzo, de protección de los derechos y el bienestar de los animales o norma que la sustituya.

– Que en el caso de perros de asistencia el contribuyente forme parte de la unidad de vinculación, o sea el representante legal de la persona usuaria cuando aquella carezca de capacidad de obrar, en los términos establecidos en el Real Decreto 409/2025, de 27 de mayo, por el que se regula la actividad y bienestar de los perros de asistencia o norma que la sustituya.

– Que, en todo caso, la suma de la base imponible general y del ahorro del contribuyente no sea superior a 30.000 euros en tributación individual o 55.000 euros en caso de tributación conjunta.

4\. La base de esta deducción estará constituida por los importes efectivamente abonados por el contribuyente, siempre que se encuentren debidamente justificados mediante la correspondiente factura expedida a su favor por un profesional o centro veterinario legalmente autorizado.

  <small>Se añade por la disposición final 2.14 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

  <small>Téngase en cuenta que esta adición tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>
```

## 1. Convenciones con las que se fijan los valores esperados

1. **El porcentaje es el 30 por 100 de las cantidades satisfechas** (art. 11 nonies.1, «una deducción
   del 30 % de las cantidades satisfechas en el período impositivo»). Se calcula en `decimal`
   (`0.3 × total`) y se convierte a `money` una sola vez, redondeando al céntimo más próximo y con el
   medio céntimo alejándose de cero (ADR 003 §3.d.1 y §3.e.1). No se trunca: el truncamiento de
   ADR 003 §3.e.1 es exclusivo del art. 80.2 LIRPF y este artículo no es ese.
2. **La base es la suma de los dos tipos de gasto** (`companion_animal_veterinary_expenses` +
   `assistance_dog_veterinary_expenses`), y el tope se aplica **después** del producto, ya en `money`
   (ADR 007 §2: un único tope, que vale 200 euros cuando hay gastos de perros de asistencia y 100 en
   el resto de los casos). Los casos §5 están elegidos para que una lectura de dos topes sumables
   —100 + 200 = 300— devuelva otro número y el caso falle.
3. **Suelo de `$0` en cada sumando y en el resultado** (ADR 003 §4.1): un gasto negativo se computa
   como `$0`, nunca como un importe que reste base a la deducción, y la deducción nunca es negativa.
   El suelo del resultado es inalcanzable con bases no negativas, pero sí con bases negativas, que es
   el motivo de que §8 pruebe importes negativos en las cuatro entradas de dinero.
4. **El límite de base imponible es una condición de aplicación, no un tope de importe** (art. 11
   nonies.3, último guión: «Que, en todo caso, la suma de la base imponible general y del ahorro del
   contribuyente no sea superior a 30.000 euros en tributación individual o 55.000 euros en caso de
   tributación conjunta»). «No sea superior a» es una comparación `≤`: en el umbral exacto la
   deducción se aplica y un céntimo más la anula por completo (no la reduce a prorrata).
5. **Los topes de 100 y 200 euros son importes fijos**, no umbrales del backlog: sus fronteras se
   prueban sobre los gastos que los agotan (`x` tal que `0,3 × x` cruza el tope), y los umbrales en
   dinero del ticket que `scripts/check_boundaries.py` vigila —`$30,000.00` y `$55,000.00`— se prueban
   por sus tres puntos en §6 y §7.
6. **Los requisitos del art. 11 nonies.3 que no son el límite de base imponible no tienen entrada en
   la `catala-metadata` congelada**: la titularidad del animal de compañía, la pertenencia a la unidad
   de vinculación del perro de asistencia y la factura del art. 11 nonies.4 son hechos acreditados que
   el llamador no entrega al *scope*. Todos los casos los presuponen cumplidos, que es la única
   lectura compatible con la interfaz; el contraste queda en `open_doubts` del cierre JSON.

Salvo donde el caso diga otra cosa, la base imponible es la de un contribuyente holgadamente dentro
del límite (20.000,00 de base general y 7.000,00 de ahorro, tributación individual): así el único
recorte que actúa en §2 a §5 es el del tope de 100 o 200 euros, y el porcentaje queda aislado.

## 2. Art. 11 nonies.1 — el 30 % y el redondeo al céntimo

```catala
#[test]
declaration scope Test_W2EX14_Zero_Expenses:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Zero_Expenses:
  # Sin gastos: 30 % × (0,00 + 0,00) = 0,00. Ni el tope ni el suelo actúan.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_One_Cent:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_One_Cent:
  # 0,30 × 0,01 = 0,003 → 0,00 (el céntimo más próximo es 0,00).
  definition result.companion_animal_veterinary_expenses equals $0.01
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Two_Cents:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Two_Cents:
  # 0,30 × 0,02 = 0,006 → 0,01 (el tercer decimal es 6: redondeo al alza).
  definition result.companion_animal_veterinary_expenses equals $0.02
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.01
```
```catala
#[test]
declaration scope Test_W2EX14_Five_Cents_Half_Cent_Up:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Five_Cents_Half_Cent_Up:
  # 0,30 × 0,05 = 0,015, medio céntimo exacto → 0,02 (redondeo alejándose de cero,
  # ADR 003 §3.e.1). Un módulo que truncara en céntimos devolvería 0,01 y otro que
  # redondeara al par devolvería 0,02 por casualidad, pero daría 0,34 en el caso siguiente:
  # este caso combinado con Test_W2EX14_One_Fifteen_Half_Cent delata el truncamiento y
  # el de 1,15 delata el «mitad al par».
  definition result.companion_animal_veterinary_expenses equals $0.05
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.02
```
```catala
#[test]
declaration scope Test_W2EX14_One_Fifteen_Half_Cent:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_One_Fifteen_Half_Cent:
  # 0,30 × 1,15 = 0,345, medio céntimo exacto → 0,35 alejándose de cero. El «mitad al
  # par» daría 0,34 y el truncamiento 0,34: las dos variantes que este caso descarta.
  definition result.companion_animal_veterinary_expenses equals $1.15
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.35
```
```catala
#[test]
declaration scope Test_W2EX14_One_Hundred_Expenses:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_One_Hundred_Expenses:
  # 0,30 × 100,00 = 30,00. Fija el tipo del art. 11 nonies.1 en el 30 por 100: con el
  # 15 % daría 15,00, con el 20 % 20,00 y con el 35 % 35,00.
  definition result.companion_animal_veterinary_expenses equals $100.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $30.00
```
```catala
#[test]
declaration scope Test_W2EX14_Two_Hundred_Expenses:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Two_Hundred_Expenses:
  # 0,30 × 200,00 = 60,00, todavía por debajo del tope de 100,00.
  definition result.companion_animal_veterinary_expenses equals $200.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $60.00
```
```catala
#[test]
declaration scope Test_W2EX14_249_99_Expenses:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_249_99_Expenses:
  # 0,30 × 249,99 = 74,997 → 75,00 (tercer decimal 7, sin duda de redondeo).
  definition result.companion_animal_veterinary_expenses equals $249.99
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $75.00
```

## 3. Art. 11 nonies.1 — tope de 100 euros por declaración (sin perros de asistencia)

El tope de 100,00 se agota cuando `0,3 × gastos ≳ 100,00`, es decir en `333,3333…` euros de gasto.
Los casos bajan y suben alrededor de ese punto en céntimos y comprueban que el tope actúa **después**
del redondeo (un producto de 100,002 se redondea a 100,00 y no se recorta; uno de 100,005 se
redondea a 100,01 y sí).

```catala
#[test]
declaration scope Test_W2EX14_Cap_333_31:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Cap_333_31:
  # Último céntimo de gasto que no agota el tope: 0,30 × 333,31 = 99,993 → 99,99.
  definition result.companion_animal_veterinary_expenses equals $333.31
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $99.99
```
```catala
#[test]
declaration scope Test_W2EX14_Cap_Reached_At_333_33:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Cap_Reached_At_333_33:
  # Primer punto en que el producto llega al tope: 0,30 × 333,33 = 99,999 → 100,00, y el
  # tope deja el resultado en 100,00.
  definition result.companion_animal_veterinary_expenses equals $333.33
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Cap_Over_Product_At_333_35:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Cap_Over_Product_At_333_35:
  # Aquí el redondeo da 100,01 (0,30 × 333,35 = 100,005 → 100,01) y es el tope, no el
  # céntimo, el que devuelve 100,00. Distingue «redondear y luego topar» de «topar sin
  # llegar a 100,01».
  definition result.companion_animal_veterinary_expenses equals $333.35
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Cap_400_Expenses:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Cap_400_Expenses:
  # 0,30 × 400,00 = 120,00 > 100,00 → 100,00. Con un solo animal de compañía el tope
  # es el de 100 y no el de 200, aunque el producto lo supere.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```

## 4. Art. 11 nonies.1 — tope de 200 euros (gastos vinculados a perros de asistencia)

El incremento «hasta un máximo de 200 euros cuando los gastos estén vinculados a la tenencia de
perros de asistencia» se activa en cuanto hay gasto del segundo tipo, por pequeño que sea. El tope de
200,00 se agota en `666,6666…` euros de gasto.

```catala
#[test]
declaration scope Test_W2EX14_Assistance_Only_One_Cent:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Assistance_Only_One_Cent:
  # Un céntimo de gasto de perro de asistencia y nada más: 0,30 × 0,01 = 0,003 → 0,00.
  # El tope aplicable ya sería el de 200, pero el producto no llega a un céntimo.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Assistance_Raises_Cap_To_200:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Assistance_Raises_Cap_To_200:
  # Un céntimo de gasto de perro de asistencia basta para que el tope sea el de 200:
  # 0,30 × (400,00 + 0,01) = 0,30 × 400,01 = 120,003 → 120,00, y 120,00 < 200,00, de modo
  # que el resultado es 120,00. Con el tope de 100 (si el incremento exigiera algo más que
  # un gasto positivo) el resultado sería 100,00: es el caso que fija la condición del
  # incremento en «hay gasto de perros de asistencia», sin importe mínimo.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $120.00
```
```catala
#[test]
declaration scope Test_W2EX14_Cap_200_Half_Cent_Up:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Cap_200_Half_Cent_Up:
  # 0,30 × 666,65 = 199,995, medio céntimo exacto → 200,00 alejándose de cero; el tope
  # de 200,00 no recorta nada. Un módulo que truncara daría 199,99.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $666.65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Cap_200_Just_Over:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Cap_200_Just_Over:
  # 0,30 × 666,70 = 200,01 > 200,00 → 200,00: el tope de 200 actúa sobre el producto ya
  # redondeado.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $666.70
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Cap_200_Far_Over:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Cap_200_Far_Over:
  # 0,30 × 700,00 = 210,00 > 200,00 → 200,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $700.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```

## 5. ADR 007 §2 — un tope único sobre la suma, no dos topes sumables

El ADR 007 §2 decide que «el importe máximo de la deducción» es uno solo, que se incrementa a 200
euros con gastos de perros de asistencia, aplicado a la deducción del 30 % de la **suma** de los dos
tipos de gasto. Una lectura de dos bloques (100 por animales de compañía + 200 por perros de
asistencia, hasta 300) devolvería otros importes en los casos de este apartado; el caso de control
del ADR es el primero.

```catala
#[test]
declaration scope Test_W2EX14_Adr_Control_600_Plus_200:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Adr_Control_600_Plus_200:
  # Caso de control del ADR 007 §2 (W2-EX-14). Base: 600,00 + 200,00 = 800,00;
  # 0,30 × 800,00 = 240,00; tope con perro de asistencia 200,00; 240,00 > 200,00 → 200,00.
  # Con dos topes sumables el 30 % no llegaría a agotar los 300 y daría 240,00.
  definition result.companion_animal_veterinary_expenses equals $600.00
  definition result.assistance_dog_veterinary_expenses equals $200.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Adr_Control_400_Companion_Only:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Adr_Control_400_Companion_Only:
  # Segundo caso de control del ADR 007 §2. Sin perro de asistencia: 0,30 × 400,00 = 120,00
  # y tope de 100,00 → 100,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Single_Cap_400_Plus_400:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Single_Cap_400_Plus_400:
  # 400,00 + 400,00 = 800,00; 0,30 × 800,00 = 240,00; tope único 200,00 → 200,00. Con dos
  # topes sumables daría 240,00 (120,00 de cada bloque, ninguno agotado).
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $400.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Single_Cap_1000_Plus_1000:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Single_Cap_1000_Plus_1000:
  # 1.000,00 + 1.000,00 = 2.000,00; 0,30 × 2.000,00 = 600,00; tope único 200,00 → 200,00.
  # Con dos topes sumables daría 300,00, que es la cifra que el ADR 007 §2 descarta.
  definition result.companion_animal_veterinary_expenses equals $1,000.00
  definition result.assistance_dog_veterinary_expenses equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Single_Cap_800_Assistance_Only:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Single_Cap_800_Assistance_Only:
  # 0,00 + 800,00 = 800,00; 0,30 × 800,00 = 240,00; tope 200,00 → 200,00. Es el mismo
  # cálculo que el caso de control del ADR pero con todo el gasto en el segundo bloque: el
  # tope no depende de cómo se reparta la base entre los dos tipos.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $800.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $200.00
```

## 6. Art. 11 nonies.3, último guión — frontera de 30.000 euros en tributación individual

«…no sea superior a 30.000 euros en tributación individual»: 29.999,99 y 30.000,00 cumplen el
requisito; 30.000,01 no lo cumple y anula la deducción entera, sin prorrateo. En los tres casos el
producto sería 100,00 (`0,30 × 400,00 = 120,00`, tope 100,00), de modo que lo único que cambia el
resultado es el límite.

```catala
#[test]
declaration scope Test_W2EX14_Individual_29999_99:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_29999_99:
  # 29.999,99 + 0,00 = 29.999,99 ≤ 30.000,00 → límite cumplido:
  # 0,30 × 400,00 = 120,00, tope 100,00 → 100,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Individual_30000_00:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_30000_00:
  # En el umbral exacto: 30.000,00 + 0,00 = 30.000,00, que no es superior a 30.000,00 →
  # límite cumplido → 100,00. Un módulo con «<» estricto devolvería 0,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Individual_30000_01:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_30000_01:
  # Un céntimo por encima: 30.000,01 > 30.000,00 → la deducción no se aplica → 0,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Individual_Split_At_30000_00:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_Split_At_30000_00:
  # El límite se mide sobre la SUMA de las dos bases: 20.000,00 + 10.000,00 = 30.000,00 →
  # cumplido → 0,30 × 400,00 = 120,00, tope 100,00 → 100,00. Con el límite aplicado a cada
  # base por separado también se cumpliría, así que este caso fija la suma exacta.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Individual_Split_At_30000_01:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_Split_At_30000_01:
  # 20.000,00 + 10.000,01 = 30.000,01 > 30.000,00 → 0,00, aunque la base general por sí
  # sola esté muy por debajo del umbral: la norma suma, no compara base a base.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Individual_Over_Limit_With_Assistance_Dog:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_Over_Limit_With_Assistance_Dog:
  # El límite de base imponible manda sobre el tope incrementado: con perro de asistencia
  # el producto sería 0,30 × 800,00 = 240,00 y el resultado 200,00, pero 30.000,01 >
  # 30.000,00 en individual → 0,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $800.00
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Individual_Mid_Range_Above_Joint_Limit:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Individual_Mid_Range_Above_Joint_Limit:
  # En tributación individual el umbral es el de 30.000 y no el de 55.000:
  # 40.000,00 ≤ 55.000,00 pero 40.000,00 > 30.000,00 → 0,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```

## 7. Art. 11 nonies.3, último guión — frontera de 55.000 euros en tributación conjunta

«…o 55.000 euros en caso de tributación conjunta»: 54.999,99 y 55.000,00 cumplen; 55.000,01 no. Con
perro de asistencia el producto sería 240,00 y el resultado 200,00, salvo que el límite lo anule.

```catala
#[test]
declaration scope Test_W2EX14_Joint_54999_99:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Joint_54999_99:
  # 54.999,99 ≤ 55.000,00 → límite cumplido → 0,30 × 800,00 = 240,00, tope 200,00 → 200,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $800.00
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Joint_55000_00:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Joint_55000_00:
  # En el umbral exacto de la conjunta: 55.000,00 no es superior a 55.000,00 → 200,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $800.00
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Joint_55000_01:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Joint_55000_01:
  # 55.000,01 > 55.000,00 → 0,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $800.00
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Joint_Split_At_55000_00:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Joint_Split_At_55000_00:
  # La suma de las dos bases en la conjunta: 30.000,00 + 25.000,00 = 55.000,00 → 200,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $800.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $25,000.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $200.00
```
```catala
#[test]
declaration scope Test_W2EX14_Joint_Split_At_55000_01:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Joint_Split_At_55000_01:
  # 30.000,00 + 25.000,01 = 55.000,01 > 55.000,00 → 0,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $800.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $25,000.01
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Joint_Between_The_Two_Limits:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Joint_Between_The_Two_Limits:
  # La conjunta admite bases que la individual rechaza: 31.000,00 ≤ 55.000,00 → límite
  # cumplido → 0,30 × 400,00 = 120,00, tope 100,00 → 100,00. Con el umbral de 30.000
  # aplicado por error daría 0,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $31,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Joint_Zero_Expenses_At_Limit:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Joint_Zero_Expenses_At_Limit:
  # $0 de gastos con la base en el umbral de la conjunta: 0,30 × 0,00 = 0,00.
  definition result.companion_animal_veterinary_expenses equals $0.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.veterinary_expenses_deduction = $0.00
```

## 8. `edge_classes: negative_money` — importes negativos literales

El art. 11 nonies.4 define la base como «los importes efectivamente abonados por el contribuyente»:
un importe negativo no es una cantidad abonada y no puede ampliar la base ni la deducción. Por el
suelo de `$0` de cada sumando (ADR 003 §4.1) se computa como `$0`, y la deducción tampoco puede ser
negativa. Los cuatro casos negativos van uno por entrada de dinero, para que ninguna quede sin
evidencia: los dos gastos, la base general y la base del ahorro.

```catala
#[test]
declaration scope Test_W2EX14_Negative_Companion_Expenses:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Negative_Companion_Expenses:
  # Gasto de animal de compañía negativo: base 0,00 (suelo) + 0,00 = 0,00;
  # 0,30 × 0,00 = 0,00 → 0,00. Sin el suelo, 0,30 × −100,00 = −30,00 y el resultado
  # sería negativo o un importe distinto de cero.
  definition result.companion_animal_veterinary_expenses equals -$100.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Negative_Companion_With_Assistance:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Negative_Companion_With_Assistance:
  # El negativo del primer bloque no resta base al segundo: 0,00 (suelo) + 400,00 = 400,00;
  # 0,30 × 400,00 = 120,00; tope 200,00 por haber gasto de perro de asistencia → 120,00.
  # Sin el suelo sería 0,30 × 300,00 = 90,00 y con el tope de 100 daría 90,00: el caso
  # discrimina las dos cosas a la vez.
  definition result.companion_animal_veterinary_expenses equals -$100.00
  definition result.assistance_dog_veterinary_expenses equals $400.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $120.00
```
```catala
#[test]
declaration scope Test_W2EX14_Negative_Both_Expenses:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Negative_Both_Expenses:
  # Los dos gastos negativos: 0,00 + 0,00 = 0,00 → 0,00. Sin suelo por sumando sería
  # 0,30 × −150,00 = −45,00, y el suelo del resultado lo llevaría a 0,00 solo si estuviera
  # también en la base: el caso prueba el suelo de cada sumando, no el del resultado.
  definition result.companion_animal_veterinary_expenses equals -$100.00
  definition result.assistance_dog_veterinary_expenses equals -$50.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2EX14_Negative_General_Base:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Negative_General_Base:
  # Base general negativa: −2.000,00 + 0,00 = −2.000,00 ≤ 30.000,00 → límite cumplido (la
  # norma compara una suma con un umbral, no exige que la suma sea positiva) →
  # 0,30 × 400,00 = 120,00, tope 100,00 → 100,00.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2EX14_Negative_Savings_Base_Brings_Sum_Under_Limit:
  output result scope Extremadura_veterinary_expenses_deduction.ExtremaduraVeterinaryExpensesDeduction
scope Test_W2EX14_Negative_Savings_Base_Brings_Sum_Under_Limit:
  # 31.000,00 − 1.000,01 = 29.999,99 ≤ 30.000,00 → límite cumplido → 0,30 × 400,00 =
  # 120,00, tope 100,00 → 100,00. Es la misma suma que Test_W2EX14_Individual_29999_99
  # obtenida por compensación: confirma que el límite se mide sobre la suma y no sobre las
  # bases por separado.
  definition result.companion_animal_veterinary_expenses equals $400.00
  definition result.assistance_dog_veterinary_expenses equals $0.00
  definition result.general_tax_base equals $31,000.00
  definition result.savings_tax_base equals -$1,000.01
  definition result.filing_mode equals Individual
  assertion result.veterinary_expenses_deduction = $100.00
```

## 9. Lo que este fichero no prueba, y por qué

1. **No hay tramos de escala autonómica ni columna «cuota íntegra» del BOE.** El art. 11 nonies no es
   un tramo de escala y ninguna de sus magnitudes se calcula a partir de la escala de Extremadura: la
   deducción se aplica sobre la cuota íntegra autonómica, que es una entrada de otro *scope*. Esa
   cobertura vive en `src/ccaa/tests/test_extremadura_scale_oracle.catala_en.md` y en
   `src/core/tests/test_fiscal_math.catala_en.md` (ADR 003 §1.2).
2. **No hay cadena de `label`/`exception`.** El artículo no contiene excepciones que prevalezcan unas
   sobre otras: sus tres guiones del apartado 3 son requisitos acumulativos y el apartado 1 tiene una
   sola deducción con un tope que se incrementa. El único conflicto posible —que el límite de base
   imponible y el tope se apliquen a la vez— está cubierto por §6 y §7, donde el límite anula el
   resultado. Nada de este fichero exige, por tanto, `not (…)` ni excepciones hermanas.
3. **No hay `zero_divisor`, `empty_and_singleton_list` ni `boundary_dates`**, y el ticket no los
   declara (`edge_classes: ["negative_money"]`, `zero_divisor_fields: []`): la `catala-metadata`
   congelada no recibe divisores (el 30 % es un producto y el tope un `Money.min`), ni listas, ni
   fechas. El período impositivo es un dato del ejercicio, no una fecha de entrada del *scope*.
4. **Los requisitos no monetarios del art. 11 nonies.3 y la factura del art. 11 nonies.4 no tienen
   entrada**: titularidad del animal de compañía, unidad de vinculación del perro de asistencia y
   factura expedida a favor del contribuyente. Se presuponen cumplidos en todos los casos (§1.6) y su
   falta de campo queda en `open_doubts` del cierre JSON.
5. **Los gastos excluidos del art. 11 nonies.2.c), párrafo segundo** («carácter meramente estético,
   recreativo o accesorio») **no son una entrada del *scope***: el llamador entrega gastos ya
   depurados, y este fichero no puede probar la depuración, solo el cálculo sobre lo entregado.
6. **El alcance del incremento del tope** —un tope único de 200 euros frente a dos topes sumables de
   100 + 200— se prueba aquí en la lectura del ADR 007 §2 (§5), que es la que congela la
   `catala-metadata`. Si la auditoría adoptara la lectura contraria, los casos §5 cambiarían de valor
   esperado; la duda queda registrada en el cierre JSON.
