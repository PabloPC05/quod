> Using Cantabria_education_deduction

# Tests (Oracle) — W2-CB-07 Deducción por gastos de educación: libros de texto y enseñanza de idiomas extraescolar (art. 2.13 [Sic])

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), apartado **2.13 [Sic]** (líneas 342-353) y, como
descarte expreso, el apartado **13** de la deducción por inflación de 2022 (líneas 338-341). La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cantabria.json`, con huella
`4d6f47d63544d0ee84519ac82aff04c6f5eec5c6b0150baf56e0c1ab558e7797`: un solo scope
(`CantabriaEducationDeduction`) con tres entradas (`textbook_expenses_paid`,
`extracurricular_language_expenses_paid`, `prorated_share`) y una salida (`education_deduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Art. 2.13 [Sic] — Deducción por gastos de educación (líneas 342-353)

```text
13 [Sic]. Deducción por gastos de educación.

El contribuyente podrá deducirse:

– El 100 por ciento de las cantidades satisfechas por los gastos destinados a la adquisición de libros de texto editados para las enseñanzas obligatorias cursada por sus hijos o descendientes.

– El 15 por cien de las cantidades satisfechas durante el período impositivo, por la enseñanza de idiomas como actividad extraescolar, recibida por sus hijos o descendientes durante las etapas correspondientes a la enseñanza obligatoria en centros docentes, u otros centros públicos o privados o por personas físicas dadas de alta en el correspondiente epígrafe del impuesto sobre actividades económicas.

La suma de las dos deducciones anteriores no podrá ser superior a 200 euros por unidad familiar, prorrateándose por mitad para cada progenitor en caso de declaración individual.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.
```

### Art. 13 — Deducción por la inflación de 2022 (líneas 338-341), descartada por el texto

```text
13\. Deducción para mitigar el impacto de la inflación en la adquisición de productos básicos en 2022. Los contribuyentes podrán aplicar, durante el período impositivo 2022, una deducción para mitigar el impacto de la inflación en la adquisición de productos básicos en 2022 de 100 euros en tributación individual o de 200 euros en tributación conjunta.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.
```

## 1. Regla que este fichero deduce a mano del texto del BOE

El precepto que se prueba contiene cuatro párrafos con contenido normativo y ninguno introduce una
escala, un mínimo personal ni una tabla de cuota íntegra, así que el fichero no tiene tramos de
escala que recorrer (el `> Using Fiscal_types` de otros tickets de Cantabria no hace falta aquí: el
scope solo maneja `money` y `decimal`, ambos nativos).

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «El 100 por ciento de las cantidades satisfechas por los gastos destinados a la adquisición de libros de texto» | sumando de libros = `1.00 × textbook_expenses_paid`, sin tope propio | lectura literal, umbral `100 %` del backlog |
| «El 15 por cien de las cantidades satisfechas […] por la enseñanza de idiomas como actividad extraescolar» | sumando de idiomas = `0.15 × extracurricular_language_expenses_paid`, sin tope propio | lectura literal, umbral `15 %` del backlog |
| «La suma de las dos deducciones anteriores no podrá ser superior a 200 euros» | el tope de `$200.00` es **conjunto** de los dos sumandos y no se aplica a cada uno por separado; «no podrá ser superior a» es `<=` (el valor exacto 200,00 cabe) | art. 2.13 [Sic] párrafo tercero + ADR 003 §1.1 y §3.b |
| «por unidad familiar» | el tope se aplica **antes** del reparto: `min(suma, 200)` y después la fracción | art. 2.13 [Sic] párrafo tercero |
| «prorrateándose por mitad para cada progenitor en caso de declaración individual» | la salida se multiplica por la fracción que entrega el llamador (`prorated_share`), acotada en `[0, 1]` | art. 2.13 [Sic] párrafo tercero + ADR 003 §3.e.2 |
| «La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas mediante tarjeta […] En ningún caso […] entregas de dinero en efectivo» | la base entra ya acotada y atribuida por el llamador; el scope no la reconstruye | ADR 003 §4.2 (contrato de `input`) |
| deducción en cuota | el resultado nunca es negativo: suelo `$0.00`, y en **cada sumando** por separado | ADR 003 §4.1 (regla de las deducciones de la Oleada 2) |
| cadena de varios factores | porcentajes, suma, tope y fracción se arrastran en `decimal` y se convierten a `money` una sola vez | ADR 003 §3.c.1 y §3.d |
| apartado 13 (inflación 2022) | no entra: se aplica «durante el período impositivo 2022» y este modelo es de 2026 | art. 13, líneas 338-341 |

La magnitud que se comprueba, escrita entera, es:

```text
suma  = max(0, 1.00 × libros) + max(0, 0.15 × idiomas)      (en decimal)
tope  = min(suma, 200)
salida = max($0.00, ⌊(tope × fracción)⌋ al céntimo, mitad al alza en valor absoluto)
```

Con la única salvedad documentada en `open_doubts` del cierre (el suelo por sumando frente al suelo
solo del resultado), todos los casos de este fichero se resuelven con esa fórmula.

## 2. Umbral del 100 % — libros de texto

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_Full:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_Full:
  # 100 % × 150,00 = 150,00; 15 % × 0,00 = 0,00; suma 150,00 ≤ 200,00; fracción 1 →
  # 150,00 × 1 = 150,00 → $150.00. Si el módulo aplicara el 15 % también a los libros
  # saldrían $22.50 y si aplicara un tipo distinto del 100 %, cualquier otra cifra.
  definition result.textbook_expenses_paid equals $150.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_Under_Cap_199_99:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_Under_Cap_199_99:
  # u − 0,01 del tope de 200 euros, con el 100 % solo: 199,99 × 1 = 199,99;
  # 199,99 ≤ 200,00, luego no hay recorte y la salida conserva el céntimo: $199.99.
  definition result.textbook_expenses_paid equals $199.99
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $199.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_At_Cap_200_00:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_At_Cap_200_00:
  # u del tope: «no podrá ser superior a 200 euros» es <= (ADR 003 §1.1), así que
  # 200,00 cabe entero y la deducción es $200.00. Si el módulo usara < estricto,
  # el resultado seguiría siendo 200,00 por el suelo legal del tope, pero este caso
  # fija que el valor exacto está dentro.
  definition result.textbook_expenses_paid equals $200.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_Over_Cap_200_01:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_100_Textbooks_Over_Cap_200_01:
  # u + 0,01 del tope: 200,01 > 200,00, la suma sí supera el límite y se recorta a
  # $200.00 (no 200,01).
  definition result.textbook_expenses_paid equals $200.01
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_100_One_Cent:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_100_One_Cent:
  # El céntimo se ve: 100 % × 0,01 = 0,01 → $0.01. Frontera inferior del suelo $0
  # (el escalón inmediatamente por encima de $0.00).
  definition result.textbook_expenses_paid equals $0.01
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.01
```

## 3. Umbral del 15 % — enseñanza de idiomas extraescolar

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Full:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Full:
  # 15 % × 100,00 = 15,00; libros 0,00; suma 15,00 ≤ 200,00; fracción 1 → $15.00.
  # Si el 15 % se aplicara al revés (100 − 15) o los idiomas fueran al 100 %, saldría
  # 85,00 o 100,00.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $100.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Half_Share:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Half_Share:
  # 15 % × 100,00 = 15,00; tope no aplica; fracción 0,5 → 15,00 × 0,5 = 7,50 → $7.50.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $100.00
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $7.50
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_15_Third_Decimal_Half_Up:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_15_Third_Decimal_Half_Up:
  # 15 % × 10,10 = 1,515. Es exactamente medio céntimo y `money` redondea al céntimo
  # más próximo, mitad al alza en valor absoluto (ADR 003 §3.d.1 notch 4) → $1.52.
  # Truncar daría $1.51.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $10.10
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $1.52
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_15_One_Cent_Rounds_To_Zero:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_15_One_Cent_Rounds_To_Zero:
  # 15 % × 0,01 = 0,0015, que está por debajo de medio céntimo: al céntimo da $0.00.
  # Frontera de $0 (el $0.00 se alcanza por redondeo, no porque el módulo lo imponga).
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $0.01
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Cap_Under:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Cap_Under:
  # Solo idiomas: 15 % × 1.333,20 = 199,98 → por debajo del tope → $199.98.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $1,333.20
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $199.98
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Cap_Over:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Percent_15_Language_Cap_Over:
  # Solo idiomas: 15 % × 1.333,34 = 200,001, ya supera el tope → se recorta a
  # $200.00. Que el recorte se haga sobre el valor exacto (200,001) y no sobre un
  # 15 % previamente redondeado a céntimos (200,00) no cambia el resultado aquí,
  # porque el tope es el mismo 200,00; el caso fija que no se entrega $200.01.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $1,333.34
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

## 4. El tope de 200 euros es conjunto y por unidad familiar

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Cap_Joint_Sum_At_200_00:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Cap_Joint_Sum_At_200_00:
  # Suma de los dos sumandos justo en el tope: 100 % × 150,02 = 150,02 y
  # 15 % × 333,20 = 49,98; 150,02 + 49,98 = 200,00 exactos → $200.00.
  definition result.textbook_expenses_paid equals $150.02
  definition result.extracurricular_language_expenses_paid equals $333.20
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Cap_Joint_Sum_Over_200_01:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Cap_Joint_Sum_Over_200_01:
  # Un céntimo más de libros que en el caso anterior: 150,03 + 49,98 = 200,01,
  # supera el tope conjunto → $200.00 (no 200,01).
  definition result.textbook_expenses_paid equals $150.03
  definition result.extracurricular_language_expenses_paid equals $333.20
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Cap_Joint_Not_Per_Deduction:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Cap_Joint_Not_Per_Deduction:
  # El texto dice «La suma de las dos deducciones anteriores no podrá ser superior a
  # 200 euros»: el tope es de la suma, no de cada sumando. 100 % × 200,00 = 200,00 y
  # 15 % × 100,00 = 15,00 → suma 215,00 → recorte → $200.00. Un tope por deducción
  # daría min(200,200) + min(15,200) = $215.00.
  definition result.textbook_expenses_paid equals $200.00
  definition result.extracurricular_language_expenses_paid equals $100.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Cap_Sum_Under_200_00:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Cap_Sum_Under_200_00:
  # Los dos sumandos a la vez sin llegar al tope: 120,00 + 15 % × 200,00 (30,00) =
  # 150,00 → $150.00. Aplicar el 15 % a la suma (15 % × 320,00 = 48,00) daría $48.00.
  definition result.textbook_expenses_paid equals $120.00
  definition result.extracurricular_language_expenses_paid equals $200.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Cap_Applied_Before_Proration:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Cap_Applied_Before_Proration:
  # «200 euros por unidad familiar, prorrateándose por mitad»: primero el tope de la
  # unidad familiar y después el reparto. 100 % × 600,00 = 600,00 → min(600,00;
  # 200,00) = 200,00 → × 0,5 = 100,00 → $100.00. Sin tope saldría $300.00.
  definition result.textbook_expenses_paid equals $600.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $100.00
```

## 5. El prorrateo entre progenitores (`prorated_share` acotado en [0, 1])

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Share_Zero:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Share_Zero:
  # Frontera inferior de la fracción: 100 % × 300,00 = 300,00; 15 % × 100,00 = 15,00;
  # suma 315,00 → tope 200,00 → × 0,0 = $0.00.
  definition result.textbook_expenses_paid equals $300.00
  definition result.extracurricular_language_expenses_paid equals $100.00
  definition result.prorated_share equals 0.0
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Share_Half_On_Cap:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Share_Half_On_Cap:
  # La mitad exacta de los 200,00 que la ley reserva a cada progenitor en declaración
  # individual: min(200,00; 200,00) × 0,5 = 100,00 → $100.00.
  definition result.textbook_expenses_paid equals $200.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Share_Half_Half_Cent_Away_From_Zero:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Share_Half_Half_Cent_Away_From_Zero:
  # 100 % × 100,01 = 100,01; × 0,5 = 50,005; medio céntimo → mitad al alza en valor
  # absoluto → $50.01. Truncar daría $50.00.
  definition result.textbook_expenses_paid equals $100.01
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $50.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Share_Third_Single_Rounding:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Share_Third_Single_Rounding:
  # Cadena en decimal y una sola conversión a `money` (ADR 003 §3.d.1):
  # 15 % × 10,10 = 1,515; × 0,3 = 0,4545 → $0.45. Si el 15 % se redondeara antes a
  # $1.52 y luego se multiplicara, saldría $0.46.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $10.10
  definition result.prorated_share equals 0.3
  assertion result.education_deduction = $0.45
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Share_Above_One_Clamped:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Share_Above_One_Clamped:
  # La fracción se acota en [0, 1] (ADR 003 §3.e.2): 1,50 se lee como 1,0.
  # 100 % × 150,00 = 150,00 → × 1 = $150.00. Sin acotar saldría $225.00.
  definition result.textbook_expenses_paid equals $150.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.5
  assertion result.education_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Share_Above_One_Clamped_With_Cap:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Share_Above_One_Clamped_With_Cap:
  # Tope y acotación a la vez: 100 % × 400,00 = 400,00 → min(400,00; 200,00) =
  # 200,00; fracción 1,20 acotada a 1,0 → 200,00 → $200.00. Sin acotar la fracción
  # saldrían $240.00.
  definition result.textbook_expenses_paid equals $400.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.2
  assertion result.education_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Share_Negative_Clamped_To_Zero:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Share_Negative_Clamped_To_Zero:
  # Fracción negativa −0,50: la acotación en [0, 1] la lleva a 0,0 y la deducción es
  # $0.00 (no un importe negativo: las deducciones en cuota nunca restan, ADR 003 §4.1).
  definition result.textbook_expenses_paid equals $150.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals -0.5
  assertion result.education_deduction = $0.00
```

## 6. Clase de entrada `negative_money` (importes satisfechos negativos)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Negative_Textbook_Only:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Negative_Textbook_Only:
  # Importe negativo literal en los libros: 100 % × (−50,00) = −50,00; el sumando se
  # acota a $0 y los idiomas aportan 0,00 → $0.00. Una deducción en cuota no puede
  # ser negativa (ADR 003 §4.1).
  definition result.textbook_expenses_paid equals -$50.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Negative_Language_Only:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Negative_Language_Only:
  # Idiomas negativos con libros válidos: 15 % × (−20,00) = −3,00 se acota a $0 y
  # queda 100 % × 100,00 = 100,00 → $100.00. Un módulo que restara el negativo daría
  # $97.00.
  definition result.textbook_expenses_paid equals $100.00
  definition result.extracurricular_language_expenses_paid equals -$20.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Negative_Textbook_With_Positive_Language:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Negative_Textbook_With_Positive_Language:
  # Los dos signos a la vez: libros −50,00 (sumando acotado a 0) e idiomas 50,00
  # (15 % × 50,00 = 7,50); suma 7,50 → $7.50. Si el suelo se aplicara solo al
  # resultado, la suma sería −50,00 + 7,50 = −42,50 y saldría $0.00: este caso es el
  # que distingue las dos lecturas, documentadas en `open_doubts` del cierre.
  definition result.textbook_expenses_paid equals -$50.00
  definition result.extracurricular_language_expenses_paid equals $50.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $7.50
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Negative_Both_Amounts:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Negative_Both_Amounts:
  # Los dos importes negativos: −100,00 y 15 % × (−100,00) = −15,00; los dos sumandos
  # acotados a $0 → $0.00. El tope no llega a operar sobre negativos.
  definition result.textbook_expenses_paid equals -$100.00
  definition result.extracurricular_language_expenses_paid equals -$100.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```

## 7. Suelo `$0`, base vacía y descarte del apartado 13 de 2022

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Zero_Everything:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Zero_Everything:
  # Sin gastos justificados: 0,00 + 0,00 = 0,00 → $0.00. Frontera $0 del suelo.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Inflation_2022_Not_Applied:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Inflation_2022_Not_Applied:
  # El apartado 13 de las líneas 338-341 (100 euros individual / 200 conjunta por la
  # inflación de 2022) no forma parte de esta deducción: se aplica «durante el
  # período impositivo 2022» y este scope es de 2026. Con todo a cero, la salida es
  # $0.00 y no $50.00 (mitad de los 100) ni $100.00.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 0.5
  assertion result.education_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB07_Empty_Base_With_Full_Share:
  output result scope Cantabria_education_deduction.CantabriaEducationDeduction
scope Test_Oracle_Cantabria_CB07_Empty_Base_With_Full_Share:
  # Base vacía (0,00 en los dos sumandos) con el reparto íntegro: 0,00 × 1,0 =
  # $0.00. El caso fija que el tope de 200,00 no se concede de oficio cuando no hay
  # gasto justificado.
  definition result.textbook_expenses_paid equals $0.00
  definition result.extracurricular_language_expenses_paid equals $0.00
  definition result.prorated_share equals 1.0
  assertion result.education_deduction = $0.00
```
