> Using Murcia_rent_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-MU-04 Deducción autonómica por arrendamiento de vivienda habitual (Murcia 1.Trece)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (BOE-A-2011-10542, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículo **1.Trece**, líneas 431-460. La interfaz que
se prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/murcia.json`, con
huella `769a936808c7608c935c33f11572dc2e7dc286385088be137291f0f1a366bbb5`.

## 0. Texto del artículo (cita literal de `sources/`, líneas 431-460)

Trece. Deducción autonómica por arrendamiento de vivienda habitual.

1\. Los contribuyentes que durante el periodo impositivo satisfagan cantidades en concepto de alquiler de su vivienda habitual situada en la Comunidad Autónoma de la Región de Murcia podrán aplicar sobre la cuota íntegra autonómica una deducción del 10 % de las cantidades no subvencionadas satisfechas en el ejercicio, con el límite de 300 euros anuales por contrato de arrendamiento, tanto en tributación individual como en conjunta.

2\. La base de esta deducción estará constituida por las cantidades justificadas con factura o recibo satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que sean arrendadores de la vivienda. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

3\. Para la aplicación de esta deducción deberán cumplirse los siguientes requisitos:

1\) Que concurra en el contribuyente alguna de las siguientes circunstancias:

a) Que el contribuyente tenga cuarenta años o menos a la fecha de devengo del impuesto.

b) Que forme parte de una familia que tenga la consideración legal de numerosa.

c) Que padezca una discapacidad con un grado reconocido igual o superior al 65 %.

2\) Que se trate del arrendamiento de la vivienda habitual del contribuyente, ocupada efectivamente por el mismo y localizada en el territorio de la Comunidad Autónoma de la Región de Murcia. El concepto de vivienda habitual será el contenido en la normativa del impuesto sobre la renta de las personas físicas.

3\) Que el contribuyente sea titular de un contrato de arrendamiento por el cual se haya presentado, a fecha de devengo del impuesto sobre la renta de las personas físicas, el correspondiente modelo del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados. En el caso de que a esta fecha no hubiera finalizado el plazo de declaración por el del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, la presentación podrá realizarse antes de la finalización de dicho plazo. En el supuesto de matrimonios en régimen de gananciales, la deducción corresponderá a los cónyuges por partes iguales, aunque el contrato de arrendamiento conste sólo a nombre de uno de ellos.

4\) Que la base imponible general menos el mínimo personal y familiar del contribuyente sea inferior a 40.000 euros, siempre que la base imponible del ahorro no supere los 1.800 euros.

En caso de tributación conjunta, el requisito de la edad debe cumplirlo al menos uno de los cónyuges.

5\) Que ni el contribuyente ni ninguno de los miembros de su unidad familiar sean titulares de más del 50 % del pleno dominio o de un derecho real de uso o disfrute de otra vivienda.

6\) Que el contribuyente no tenga derecho durante el mismo período impositivo a deducción alguna por inversión en vivienda habitual.

4\. Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total, sin exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes iguales en la declaración de cada uno de ellos.


## 1. Convenciones con las que se fijan los valores esperados

1. **«sea inferior a 40.000 euros»** → `general_tax_base - state_personal_and_family_allowance <
   $40,000.00`, con el valor exacto **fuera** (ADR 003 §1.1, fila «inferior a / menor de»). Por eso
   39.999,99 cumple y 40.000,00 no.
2. **«no supere los 1.800 euros»** → `savings_tax_base <= $1,800.00`, con el valor exacto **dentro**
   (ADR 003 §1.1, fila «no supere / no exceda / hasta»). Por eso 1.800,00 cumple y 1.800,01 no.
3. **Los dos umbrales del apartado 3.4 son copulativos y no se suman.** El texto condiciona la
   deducción a que la base general menos el mínimo sea inferior a 40.000 «siempre que la base
   imponible del ahorro no supere los 1.800»: son dos comparaciones independientes, la primera
   sobre una magnitud **neta del mínimo** y la segunda sobre la base del ahorro sola. Ningún caso de
   este fichero compara con 40.000 ni con 1.800 la suma de las dos bases (§6.4 lo prueba al revés:
   cumple con la suma muy por encima de 40.000).
4. **«una deducción del 10 %»** → un solo producto en `decimal` (`0.10 × rent_amounts`) con un único
   redondeo al céntimo al convertirlo a `money` (ADR 003 §3.d.1). Casos de redondeo en §3.5 a §3.8,
   elegidos para que la mitad exacta se vea: 123,445 → 123,45 y 123,444 → 123,44.
5. **«con el límite de 300 euros anuales por contrato de arrendamiento»** → tope **del importe de la
   deducción**, no de la base: el 10 % del alquiler acotado superiormente en `$300.00`. El tope
   muerde a partir de 3.000,00 de alquiler y el importe máximo es `$300.00` (§4).
6. **El tope se aplica antes del prorrateo.** El apartado 4 dice «el importe total, sin exceder del
   límite establecido por contrato de arrendamiento, se prorrateará por partes iguales»: primero se
   topa el importe total y después se reparte. Con 5.000,00 de alquiler y dos declarantes el
   resultado es `300,00 / 2 = 150,00` y **no** `500,00 / 2 = 250,00` (§10.9 y §10.10).
7. **«se prorrateará por partes iguales»** → `importe × (1 / n)` con `n` blindado con
   `Integer.max of (n, 1)` y el coeficiente acotado en `[0, 1]` (ADR 003 §3.e.2 y §3.e.4). Con
   `n = 1` el coeficiente vale 1 y la deducción no se reduce; con `n = 0` —dato fuera de dominio,
   porque el apartado 4 presupone al menos un titular con derecho— la guarda del divisor devuelve el
   importe íntegro (§10.11), que es el mismo resultado que con `n = 1`.
8. **«cuarenta años o menos a la fecha de devengo»** → edad en años **cumplidos** a la fecha de
   devengo, `<= 40` (ADR 003 §1.1, fila «menor de N años» con el rango de enteros cerrado por los
   dos extremos). Quien cumple 40 el día anterior al devengo tiene 40 y cumple; quien los cumplió
   hace un año tiene 41 y no cumple. El aniversario se recorta al último día del mes cuando el día
   de nacimiento no existe en el año de referencia, y para un nacido el 29 de febrero el aniversario
   es el 28 de febrero en año no bisiesto (ADR 001, apartado de `CompletedAge`), de modo que
   1988-02-29 cumple 41 años el 2029-02-28 (§7.9) y todavía tiene 39 el 2028-02-28, que es un año
   bisiesto y su aniversario aún no ha llegado (§7.7).
9. **«una discapacidad con un grado reconocido igual o superior al 65 %»** → `AtLeast65` cumple (el
   65 exacto es «igual»); `Between33And65` y `None` no cumplen esa letra (§8). La enumeración
   `Fiscal_types.DisabilityLevel` es la del tipo compartido de `src/core/fiscal_types.catala_en.md`.
10. **Las tres circunstancias del apartado 3.1 son alternativas, no excepciones.** «Que concurra
    alguna de las siguientes circunstancias» (a, b, c) es una disyunción: cada una se prueba en
    solitario con las otras dos fallando (§7.10 con edad 41 y familia no numerosa; §8.1 con
    discapacidad y sin edad ni familia; §8.4 al revés) y no hay `label`/`exception` que probar,
    porque el texto no hace prevalecer ninguna sobre otra. Los requisitos 3.2, 3.3, 3.5 y 3.6 del
    mismo apartado son copulativos y cada uno baja el importe a `$0.00` por separado (§9).
11. **Hechos que acredita el llamador y que la `catala-metadata` congelada no recibe como entrada:**
    que la vivienda sea la habitual, esté ocupada efectivamente y radique en Murcia (3.2), que se
    haya presentado el modelo del ITPAJD del contrato (3.3) y que el pago no sea en efectivo (2) son
    hechos constitutivos: quien invoca el *scope* afirma que concurren (ADR 003 §4.2). No hay campo
    donde hacerlos fallar y este fichero no los prueba.
12. **«tanto en tributación individual como en conjunta»** (apartado 1) y **«en caso de tributación
    conjunta, el requisito de la edad debe cumplirlo al menos uno de los cónyuges»** (apartado 3.4,
    párrafo segundo) no tienen entrada propia: el *scope* no recibe modo de declaración y el
    llamador entrega la fecha de nacimiento «de quien cumple el requisito de edad», según el
    contrato congelado. Los casos de edad de §7 prueban por tanto la edad de ese titular.
13. **Suelo `$0` en la deducción** (ADR 003 §4.1): un alquiler negativo o nulo no puede producir una
    deducción negativa que sume a la cuota (§3.1, §3.2 y §11).
14. **Redondeo de `money` al céntimo más próximo, mitad al alza** (ADR 003 §3.d.1 y
    `src/core/fiscal_types.catala_en.md` §4): 1.234,55 × 10 % = 123,455 → `$123.46`;
    1.234,45 × 10 % = 123,445 → `$123.45`; 200,00 ÷ 3 = 66,6667 → `$66.67`.

## 2. Aritmética a mano del artículo

| Concepto | Fórmula | Tope / suelo |
| :--- | :--- | ---: |
| Deducción (apartados 1, 3 y 4) | `min(10 % × rent_amounts, $300.00) × (1 ÷ max(taxpayers_sharing_deduction, 1))` si concurren los requisitos; si no, `$0.00` | tope `$300.00`, suelo `$0.00` |

### 2.1 El 10 % y el suelo (apartado 1)

| Alquiler | 10 % exacto | Importe |
| ---: | ---: | ---: |
| `$0.00` | 0,000 | `$0.00` |
| `$0.01` | 0,001 | `$0.00` |
| `$1,000.00` | 100,00 | `$100.00` |
| `$2,000.00` | 200,00 | `$200.00` |
| `$1,234.44` | 123,444 | `$123.44` |
| `$1,234.45` | 123,445 | `$123.45` |
| `$1,234.54` | 123,454 | `$123.45` |
| `$1,234.55` | 123,455 | `$123.46` |

### 2.2 El tope de `$300.00` (apartado 1)

| Punto | Alquiler | 10 % exacto | Importe |
| :--- | ---: | ---: | ---: |
| bien por debajo | `$2,999.90` | 299,990 | `$299.99` |
| u − 0,01 | `$2,999.99` | 299,999 | `$300.00` |
| u | `$3,000.00` | 300,000 | `$300.00` |
| u + 0,01 | `$3,000.01` | 300,001 → tope | `$300.00` |
| u + 0,10 | `$3,000.10` | 300,010 → tope | `$300.00` |
| tope mordiendo | `$10,000.00` | 1.000,00 → tope | `$300.00` |
| tope máximo | `$999,999.99` | 99.999,999 → tope | `$300.00` |

`u − 0,01` ya da `$300.00` porque 299,999 redondea al alza: la frontera que discrimina el tope
sobre el producto es `$2,999.95`, y por eso están los casos de `$2,999.90` y de `$2,999.99`.

### 2.3 Umbral `$40,000.00` de la base general neta del mínimo (apartado 3.4)

| Punto | Base general | Mínimo | Base − mínimo | ¿Cumple? |
| :--- | ---: | ---: | ---: | :--- |
| u − 0,01 | `$39,999.99` | `$0.00` | 39.999,99 | sí |
| u | `$40,000.00` | `$0.00` | 40.000,00 | **no** |
| u + 0,01 | `$40,000.01` | `$0.00` | 40.000,01 | **no** |
| con mínimo, u − 0,01 | `$60,000.00` | `$20,000.01` | 39.999,99 | sí |
| con mínimo, u | `$60,000.00` | `$20,000.00` | 40.000,00 | **no** |
| mínimo mayor que la base | `$10,000.00` | `$12,000.00` | −2.000,00 | sí |
| base general negativa | `-$1,000.00` | `$0.00` | −1.000,00 | sí |

### 2.4 Umbral `$1,800.00` de la base del ahorro (apartado 3.4)

| Punto | Base del ahorro | ¿Cumple? |
| :--- | ---: | :--- |
| u − 0,01 | `$1,799.99` | sí |
| u | `$1,800.00` | sí |
| u + 0,01 | `$1,800.01` | **no** |
| negativa | `-$500.00` | sí |

### 2.5 Edad de 40 años a la fecha de devengo (apartado 3.1.a)

| Devengo | Nacimiento | Años cumplidos | ¿Cumple 3.1.a)? |
| :--- | :--- | ---: | :--- |
| `\|2026-12-31\|` | `\|1987-12-31\|` | 39 | sí |
| `\|2026-12-31\|` | `\|1986-12-31\|` | 40 | sí |
| `\|2026-12-31\|` | `\|1986-12-30\|` | 40 (y un día) | sí |
| `\|2026-12-31\|` | `\|1985-12-31\|` | 41 | **no** |
| `\|2026-01-01\|` | `\|1986-01-01\|` | 40 | sí |
| `\|2026-01-01\|` | `\|1985-01-01\|` | 41 | **no** |
| `\|2028-02-28\|` | `\|1988-02-29\|` | 39 (año bisiesto, aniversario aún no llegado) | sí |
| `\|2028-02-29\|` | `\|1988-02-29\|` | 40 | sí |
| `\|2029-02-28\|` | `\|1988-02-29\|` | 41 (aniversario recortado al 28) | **no** |
| `\|2024-02-29\|` | `\|1983-02-28\|` | 41 | **no** |
| `\|2026-12-31\|` | `\|1960-01-01\|` | 66 | **no** |

### 2.6 Prorrateo del apartado 4

| Declarantes | Importe topado | Reparto exacto | Importe |
| ---: | ---: | ---: | ---: |
| 1 | 200,00 | 200,00 | `$200.00` |
| 2 | 200,00 | 100,00 | `$100.00` |
| 3 | 200,00 | 66,6667 | `$66.67` |
| 4 | 200,00 | 50,00 | `$50.00` |
| 6 sobre 100,00 | 100,00 | 16,6667 | `$16.67` |
| 7 sobre 100,00 | 100,00 | 14,2857 | `$14.29` |
| 2 sobre 3.000,00 | 300,00 | 150,00 | `$150.00` |
| 2 sobre 5.000,00 | 300,00 (tope antes) | 150,00 | `$150.00` |
| 3 sobre 5.000,00 | 300,00 (tope antes) | 100,00 | `$100.00` |
| 0 (fuera de dominio) | 200,00 | 200,00 (guarda del divisor) | `$200.00` |

## 3. Suelo `$0` y el 10 % del apartado 1

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Zero:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Zero:
  # Alquiler nulo: no hay cantidades satisfechas y por tanto no hay base de la
  # deducción (art. 1.Trece.1 y .2). 10 % de 0,00 = 0,000 → $0.00.
  # Caso base del fichero: devengo 2026-12-31, nacimiento 1990-06-15 (36 años,
  # cumple 3.1.a), sin familia numerosa ni discapacidad, base general 20.000,00 −
  # mínimo 5.000,00 = 15.000,00 (< 40.000), ahorro 0,00 (<= 1.800), sin otra
  # vivienda, sin deducción por inversión en vivienda habitual, un declarante.
  definition result.rent_amounts equals $0.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_One_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_One_Cent:
  # El punto inferior de la escala del céntimo: 10 % de 0,01 = 0,001, que redondea
  # a $0.00 (ADR 003 §3.d.1). El suelo $0 se prueba en $0 y en $0.01 (ADR 003 §4.1).
  definition result.rent_amounts equals $0.01
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Thousand:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Thousand:
  # 10 % de 1.000,00 = 100,00 exactos, muy por debajo del tope de 300,00.
  definition result.rent_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Two_Thousand:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Two_Thousand:
  # 10 % de 2.000,00 = 200,00 exactos. Es el caso base que reutilizan §5, §6, §7,
  # §8 y §10: cualquier requisito que falle en esos bloques baja este importe a
  # $0.00, y cualquier prorrateo lo divide.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Rounding_Below_Half:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Rounding_Below_Half:
  # 1.234,44 × 10 % = 123,444 → tercer decimal 4: redondeo a la baja → $123.44.
  definition result.rent_amounts equals $1,234.44
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $123.44
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Rounding_Exact_Half:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Rounding_Exact_Half:
  # 1.234,45 × 10 % = 123,445: mitad exacta de céntimo, se redondea al alza
  # (ADR 003 §3.d.1 y fiscal_types §4) → $123.45.
  definition result.rent_amounts equals $1,234.45
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $123.45
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Rounding_Above_Half:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Rounding_Above_Half:
  # 1.234,54 × 10 % = 123,454 → tercer decimal 4: a la baja → $123.45.
  definition result.rent_amounts equals $1,234.54
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $123.45
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Rounding_Up:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Rounding_Up:
  # 1.234,55 × 10 % = 123,455: mitad exacta, al alza → $123.46. Con 1.234,56 el
  # producto es 123,456, tercer decimal 6, y el resultado es el mismo $123.46.
  definition result.rent_amounts equals $1,234.55
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $123.46
```

## 4. El tope de `$300.00` por contrato de arrendamiento (apartado 1)

```catala
#[test]
declaration scope Test_Oracle_Murcia_Cap_Under_Dime:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Cap_Under_Dime:
  # 2.999,90 × 10 % = 299,99: un céntimo por debajo del tope, no lo alcanza →
  # $299.99.
  definition result.rent_amounts equals $2,999.90
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $299.99
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Cap_Under_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Cap_Under_Cent:
  # u − 0,01 del tope: 2.999,99 × 10 % = 299,999 → redondeo al alza → $300.00. La
  # frontera del producto está en 2.999,95 y no en 2.999,99, por eso este caso y el
  # anterior están los dos.
  definition result.rent_amounts equals $2,999.99
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Cap_At:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Cap_At:
  # u del tope: 3.000,00 × 10 % = 300,00 exactos, que es exactamente el límite y no
  # lo excede → $300.00.
  definition result.rent_amounts equals $3,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Cap_Over_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Cap_Over_Cent:
  # u + 0,01 del tope: 3.000,01 × 10 % = 300,001, el tope muerde → $300.00, y no
  # por redondeo sino por límite: el producto exacto excede el tope.
  definition result.rent_amounts equals $3,000.01
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Cap_Over_Dime:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Cap_Over_Dime:
  # 3.000,10 × 10 % = 300,010: el tope muerde con holgura de un céntimo → $300.00.
  definition result.rent_amounts equals $3,000.10
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Cap_Far:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Cap_Far:
  # 10.000,00 × 10 % = 1.000,00, más de tres veces el tope → $300.00.
  definition result.rent_amounts equals $10,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Cap_Maximum:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Cap_Maximum:
  # 999.999,99 × 10 % = 99.999,999: el importe máximo del artículo es el tope de
  # 300 euros anuales por contrato, cualquiera que sea el alquiler → $300.00.
  definition result.rent_amounts equals $999,999.99
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

## 5. Umbral `$40,000.00` de la base general menos el mínimo (apartado 3.4)

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Base_Under_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_General_Base_Under_Cent:
  # u − 0,01: 39.999,99 − 0,00 = 39.999,99 es inferior a 40.000,00 → cumple 3.4.
  # Ahorro 0,00 cumple también. 10 % de 2.000,00 = 200,00 → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Base_At:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_General_Base_At:
  # u: 40.000,00 − 0,00 = 40.000,00 NO es inferior a 40.000,00 («inferior a» es
  # estricto, ADR 003 §1.1) → no hay deducción → $0.00, aunque el alquiler y el
  # resto de requisitos son idénticos a los del caso anterior.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Base_Over_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_General_Base_Over_Cent:
  # u + 0,01: 40.000,01 − 0,00 = 40.000,01 no es inferior a 40.000,00 → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Base_Minus_Allowance_Under_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_General_Base_Minus_Allowance_Under_Cent:
  # El umbral se aplica a la base MENOS el mínimo, no a la base sola: 60.000,00 −
  # 20.000,01 = 39.999,99 cumple → $200.00. Comparar la base sola (60.000,00)
  # habría denegado la deducción.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $20,000.01
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Base_Minus_Allowance_At:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_General_Base_Minus_Allowance_At:
  # 60.000,00 − 20.000,00 = 40.000,00 exactos: no es inferior a 40.000 → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $20,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Allowance_Above_General_Base:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Allowance_Above_General_Base:
  # Mínimo mayor que la base general: 10.000,00 − 12.000,00 = −2.000,00, que es
  # inferior a 40.000,00 y por tanto cumple el requisito tal como está escrito. El
  # texto no pone suelo en la resta; si el módulo acotara la diferencia en $0 el
  # resultado sería el mismo, pero no puede denegar la deducción por ello → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $12,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Base_Negative:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_General_Base_Negative:
  # Base imponible general negativa (arts. 48.a y 50.3 LIRPF): −1.000,00 − 0,00 =
  # −1.000,00 < 40.000,00 → cumple 3.4 y la deducción del alquiler no se ve
  # afectada → $200.00. Evidencia de la clase negative_money sobre una base.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

## 6. Umbral `$1,800.00` de la base imponible del ahorro (apartado 3.4)

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Under_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Savings_Under_Cent:
  # u − 0,01 del ahorro: 1.799,99 no supera 1.800,00 → cumple el «siempre que».
  # General 20.000,00 − 5.000,00 = 15.000,00 (< 40.000) → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,799.99
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_At:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Savings_At:
  # u: 1.800,00 exactos SÍ cumplen («no supere» es <=, ADR 003 §1.1) → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,800.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Over_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Savings_Over_Cent:
  # u + 0,01: 1.800,01 supera los 1.800,00 → no hay deducción → $0.00, con el resto
  # de requisitos idéntico al caso anterior.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,800.01
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Not_Summed_With_General_Base:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Savings_Not_Summed_With_General_Base:
  # El umbral de 1.800 se aplica a la base del ahorro SOLA y el de 40.000 a la
  # general neta del mínimo. Aquí 1.800,00 <= 1.800,00 y 39.000,00 < 40.000,00,
  # aunque la suma de las dos bases (40.800,00) supere los 40.000 → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $39,000.00
  definition result.savings_tax_base equals $1,800.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Fails_With_General_Base_Ok:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Savings_Fails_With_General_Base_Ok:
  # General 30.000,00 − 0,00 = 30.000,00 cumple, pero el ahorro de 1.800,01 no. Los
  # dos umbrales son copulativos: basta que falle uno → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,800.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Negative:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Savings_Negative:
  # Base del ahorro negativa (dato fuera de dominio del llamador): −500,00 no supera
  # 1.800,00 → cumple 3.4 → $200.00. Evidencia adicional de negative_money.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

## 7. Edad de 40 años a la fecha de devengo (apartado 3.1.a)

Todos los casos de este bloque llevan `large_family_title = false` y `disability_level = None`, de
modo que la única circunstancia del apartado 3.1 que puede cumplirse es la edad.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Thirty_Nine:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Thirty_Nine:
  # Nacido el 1987-12-31 y devengo el 2026-12-31: cumple 39 años ese mismo día →
  # «cuarenta años o menos» se cumple → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1987-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Forty_Exactly:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Forty_Exactly:
  # u del umbral de edad: 40 años cumplidos exactamente el día del devengo
  # (1986-12-31 → 2026-12-31) cumplen «cuarenta años o menos» → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Forty_Plus_One_Day:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Forty_Plus_One_Day:
  # 1986-12-30 → 2026-12-31: cumplió 40 años el día anterior y ya tiene 40 y un
  # día. Los años son cumplidos, así que sigue cumpliendo «cuarenta años o menos»
  # (el umbral no se agota el día del 40 cumpleaños) → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Forty_One:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Forty_One:
  # u + 1 año: 1985-12-31 → 2026-12-31 = 41 años cumplidos, fuera de «cuarenta
  # años o menos», sin familia numerosa ni discapacidad → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Forty_On_January_First:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Forty_On_January_First:
  # Devengo el primer día del año y nacimiento el mismo día del mes: 1986-01-01 →
  # 2026-01-01 = 40 años exactos → $200.00. Fija el cómputo en el aniversario y no
  # en el 31 de diciembre del ejercicio.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-01-01|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Forty_One_On_January_First:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Forty_One_On_January_First:
  # 1985-01-01 → 2026-01-01 = 41 años exactos → fuera del umbral → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1985-01-01|
  definition result.accrual_date equals |2026-01-01|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Leap_Birth_Before_Anniversary:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Leap_Birth_Before_Anniversary:
  # Nacido el 29 de febrero de 1988 con devengo el 28 de febrero de 2028 (año
  # bisiesto): el aniversario de ese año es el 29 de febrero y todavía no ha
  # llegado, así que tiene 39 años → $200.00. El 29 de febrero nacido no cumple
  # años el 28 de febrero de un año bisiesto.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2028-02-28|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Leap_Birth_Leap_Accrual:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Leap_Birth_Leap_Accrual:
  # Nacido el 29 de febrero de 1988 con devengo el 29 de febrero de 2028 (año
  # bisiesto): 40 años exactos, el aniversario existe y es ese día → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Leap_Birth_Clipped_Anniversary:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Leap_Birth_Clipped_Anniversary:
  # Nacido el 29 de febrero de 1988 con devengo el 28 de febrero de 2029 (año no
  # bisiesto): el aniversario se recorta al último día del mes, 2029-02-28
  # (ADR 001), y ese mismo día cumple 41 años → fuera de «cuarenta años o menos»
  # → $0.00. Es el caso que discrimina el recorte: si el aniversario se llevara al
  # 1 de marzo, el contribuyente tendría 40 años y la deducción sería $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2029-02-28|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Leap_Accrual_After_Forty_One:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Leap_Accrual_After_Forty_One:
  # Nacido el 28 de febrero de 1983 con devengo el 29 de febrero de 2024: el
  # aniversario de 2024 ya pasó (28 de febrero), así que tiene 41 años → $0.00.
  # Es el complemento del caso anterior sobre un devengo bisiesto: el que
  # discrimina «años cumplidos» de «año de devengo − año de nacimiento» es §7.3
  # (40 años y un día, que cumple), no este.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1983-02-28|
  definition result.accrual_date equals |2024-02-29|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Age_Sixty_Six:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Age_Sixty_Six:
  # Bien por encima del umbral: 1960-01-01 → 2026-12-31 = 66 años, sin familia
  # numerosa ni discapacidad → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1960-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 8. Familia numerosa y discapacidad del 65 % (apartado 3.1.b y 3.1.c)

```catala
#[test]
declaration scope Test_Oracle_Murcia_Disability_At_Least_Sixty_Five:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Disability_At_Least_Sixty_Five:
  # u del umbral del 65 %: grado reconocido «igual o superior al 65 %» → AtLeast65
  # cumple la letra c) por sí sola. Con 41 años y sin familia numerosa, la única
  # circunstancia que concurre es la discapacidad → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Disability_Between_Thirty_Three_And_Sixty_Five:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Disability_Between_Thirty_Three_And_Sixty_Five:
  # u − 1: un grado entre el 33 % y el 65 % no alcanza el «igual o superior al
  # 65 %» de la letra c). Con 41 años y sin familia numerosa no concurre ninguna
  # circunstancia del apartado 3.1 → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Subjective_Requirements_All_Fail:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Subjective_Requirements_All_Fail:
  # Las tres letras del apartado 3.1 fallan a la vez: 41 años, sin familia
  # numerosa y sin discapacidad reconocida. No se cumple 3.1 y no hay deducción,
  # aunque 3.4, 3.5 y 3.6 se cumplan → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Large_Family:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Large_Family:
  # Letra b) en solitario: familia con la consideración legal de numerosa, con 41
  # años y sin discapacidad → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1985-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals true
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

## 9. Requisitos 3.5 y 3.6 (otra vivienda y deducción por inversión en vivienda habitual)

```catala
#[test]
declaration scope Test_Oracle_Murcia_Owns_Over_Half_Of_Another_Dwelling:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Owns_Over_Half_Of_Another_Dwelling:
  # Requisito 3.5: ser titular de más del 50 % del pleno dominio de otra vivienda
  # excluye la deducción → $0.00, con todo lo demás cumplido.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals true
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Entitled_To_Home_Investment_Deduction:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Entitled_To_Home_Investment_Deduction:
  # Requisito 3.6: tener derecho en el mismo período a alguna deducción por
  # inversión en vivienda habitual excluye esta deducción → $0.00. Es la
  # incompatibilidad declarada en el fragmento, que el llamador acredita.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Both_Housing_Requirements_Fail:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Both_Housing_Requirements_Fail:
  # Los dos requisitos de vivienda fallan a la vez (3.5 y 3.6). Sigue siendo una
  # sola deducción denegada con suelo $0, no una acumulación de exclusiones → $0.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals true
  definition result.entitled_to_home_investment_deduction equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

## 10. Prorrateo por partes iguales del apartado 4

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_One:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_One:
  # Un solo contribuyente con derecho: el coeficiente vale 1 y la deducción no se
  # reduce → 200,00 × 1 = $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Two_Even:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Two_Even:
  # Dos contribuyentes con derecho (art. 1.Trece.3.3, cónyuges en gananciales, y
  # apartado 4): 200,00 ÷ 2 = 100,00 exactos → $100.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Three_Repeating:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Three_Repeating:
  # 200,00 ÷ 3 = 66,6666…: un solo redondeo al céntimo, mitad al alza → $66.67.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.primary_residence_rent_deduction = $66.67
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Four_Even:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Four_Even:
  # 200,00 ÷ 4 = 50,00 exactos → $50.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.primary_residence_rent_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Six_Repeating:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Six_Repeating:
  # Alquiler 1.000,00 → 10 % = 100,00; 100,00 ÷ 6 = 16,6666… → $16.67.
  definition result.rent_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.primary_residence_rent_deduction = $16.67
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Seven_Repeating:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Seven_Repeating:
  # Alquiler 1.000,00 → 10 % = 100,00; 100,00 ÷ 7 = 14,2857… → $14.29 (el tercer
  # decimal es 5 y se redondea al alza).
  definition result.rent_amounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.primary_residence_rent_deduction = $14.29
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Two_At_Cap:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Two_At_Cap:
  # 10 % de 3.000,00 = 300,00 exactos, que es el tope; 300,00 ÷ 2 = 150,00 →
  # $150.00. Prueba que el tope limita el importe total del contrato antes de
  # repartirlo entre los dos declarantes.
  definition result.rent_amounts equals $3,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Two_Cap_Before_Split:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Two_Cap_Before_Split:
  # 10 % de 5.000,00 = 500,00, se topa a 300,00 y después se reparte: 300,00 ÷ 2 =
  # 150,00 → $150.00. Repartir antes de topar daría 250,00 y duplicaría el límite
  # legal por contrato; el apartado 4 dice «el importe total, sin exceder del
  # límite establecido por contrato de arrendamiento, se prorrateará».
  definition result.rent_amounts equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Three_Cap_Before_Split:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Three_Cap_Before_Split:
  # 5.000,00 × 10 % = 500,00 → tope 300,00 → 300,00 ÷ 3 = 100,00 exactos →
  # $100.00 (sin topar antes sería 166,67).
  definition result.rent_amounts equals $5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Sharing_Zero_Guarded:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Sharing_Zero_Guarded:
  # División por cero (clase zero_divisor): el llamador entrega 0 declarantes con
  # derecho, dato fuera de dominio porque el apartado 4 presupone al menos uno. El
  # divisor se blinda con Integer.max of (n, 1) (ADR 003 §3.e.4) y el coeficiente
  # se acota en [0, 1] (ADR 003 §3.e.2): coeficiente 1 y deducción íntegra →
  # $200.00. No es $0.00 —ningún precepto priva de la deducción por un dato
  # imposible— ni una división sin guarda.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.primary_residence_rent_deduction = $200.00
```

## 11. Importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Negative:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Negative:
  # Alquiler negativo literal (dato fuera de dominio): 10 % de −1.000,00 = −100,00,
  # que el suelo $0 de toda deducción (ADR 003 §4.1) deja en $0.00. Una deducción
  # negativa no puede minorar la cuota al revés.
  definition result.rent_amounts equals -$1,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Negative_Cent:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Negative_Cent:
  # El importe negativo más pequeño: 10 % de −0,01 = −0,001 → suelo $0 → $0.00.
  definition result.rent_amounts equals -$0.01
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Rent_Negative_Shared:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Rent_Negative_Shared:
  # Alquiler negativo con dos declarantes: 10 % de −5.000,00 = −500,00; el suelo se
  # aplica igual y el prorrateo de un importe nulo sigue siendo $0.00.
  definition result.rent_amounts equals -$5,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_Allowance_Negative:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_Allowance_Negative:
  # Mínimo personal y familiar negativo (dato fuera de dominio del llamador):
  # 10.000,00 − (−5.000,00) = 15.000,00 < 40.000,00 → la deducción del alquiler se
  # mantiene íntegra → $200.00.
  definition result.rent_amounts equals $2,000.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals false
  definition result.disability_level equals None
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals -$5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $200.00
```

## 12. Caso de control: todos los requisitos cumplidos en el tope

```catala
#[test]
declaration scope Test_Oracle_Murcia_All_Requirements_Met_At_Cap:
  output result scope Murcia_rent_deduction.MurciaPrimaryResidenceRentDeduction
scope Test_Oracle_Murcia_All_Requirements_Met_At_Cap:
  # Caso de control completo: 39 años, familia numerosa, base general 30.000,00 −
  # 5.000,00 = 25.000,00 (< 40.000), ahorro 1.800,00 (<= 1.800, frontera del
  # umbral), sin otra vivienda, sin deducción por inversión en vivienda habitual,
  # alquiler 6.000,00 → 10 % = 600,00 → tope 300,00; un solo declarante → $300.00.
  definition result.rent_amounts equals $6,000.00
  definition result.taxpayer_birth_date equals |1987-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.large_family_title equals true
  definition result.disability_level equals None
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,800.00
  definition result.state_personal_and_family_allowance equals $5,000.00
  definition result.owns_over_half_of_another_dwelling equals false
  definition result.entitled_to_home_investment_deduction equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.primary_residence_rent_deduction = $300.00
```

## 13. Índice de casos y valor esperado

| Sección | Casos | Qué fija |
| :--- | ---: | :--- |
| §3 | 8 | suelo `$0` en `$0` y `$0.01`, el 10 % del apartado 1 y el redondeo único al céntimo (mitad al alza) |
| §4 | 7 | tope `$300.00` por contrato en `$299.99`, `$300.00` y `$300.01`, y su condición de importe máximo |
| §5 | 7 | umbral `$40,000.00` en `u − 0,01`, `u` y `u + 0,01`, sobre la base neta del mínimo |
| §6 | 6 | umbral `$1,800.00` del ahorro en `u − 0,01`, `u` y `u + 0,01`, sin sumarse a la base general |
| §7 | 11 | 40 años cumplidos a la fecha de devengo, con fines de mes y 29 de febrero bisiesto |
| §8 | 4 | las tres letras del apartado 3.1 como alternativas y el 65 % de discapacidad |
| §9 | 3 | requisitos 3.5 y 3.6 como exclusiones independientes |
| §10 | 10 | prorrateo del apartado 4, con el tope antes del reparto y el divisor cero blindado |
| §11 | 4 | importes negativos literales (clase `negative_money`) |
| §12 | 1 | caso de control con todos los requisitos cumplidos en el tope |

Total: 61 escenarios `#[test]` independientes, todos con `assertion` sobre la única salida
`primary_residence_rent_deduction`.
