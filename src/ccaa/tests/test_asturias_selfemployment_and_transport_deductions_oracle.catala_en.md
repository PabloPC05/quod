> Using Asturias_selfemployment_and_transport_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-12 Establecimiento como autónomos y gastos de transporte público en concejos en riesgo de despoblamiento (arts. 14 quinquies y 14 sexies)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo 14 quinquies (líneas 509-529) y artículo 14
sexies (líneas 531-559). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/asturias.json`, con huella
`20a4caafb84e258afbddc72be275e5540ef1e783d0261292da3ed5158a28460a`.

## 0. Texto de los artículos (cita literal)

**Artículo 14 quinquies. Deducción para contribuyentes que se establezcan como trabajadores por cuenta propia, o autónomos en concejos en riesgo de despoblamiento o en crisis demográfica.**

1\. Tendrán derecho a practicar una deducción de 1.000 euros los contribuyentes que comiencen el ejercicio de una actividad en el Principado de Asturias como trabajadores autónomos o por cuenta propia cuando su residencia habitual se ubique en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

2\. A efectos de la presente deducción, y con independencia de su situación de alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente, no tendrán la consideración de trabajadores por cuenta propia o autónomos, los autónomos colaboradores ni los socios de sociedades mercantiles de capital.

3\. Esta deducción se aplicará en el período impositivo en el que se produzca el inicio de la actividad, entendiendo por tal la fecha del alta en el régimen especial de la Seguridad Social o en la mutualidad de previsión social correspondiente. La situación de alta habrá de mantenerse durante un período mínimo de un año, salvo fallecimiento dentro de dicho período.

4\. No podrán beneficiarse de la presente deducción quienes, en los seis meses inmediatamente anteriores a la fecha de inicio de la actividad que sirve de base a la deducción, hubieran cesado en la misma actividad. A estos efectos, se entenderá como fecha de cese en la actividad la de la baja en el régimen especial de la Seguridad Social o, en su caso, en la mutualidad correspondiente.

5\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta. En el supuesto de tributación conjunta, si más de un contribuyente de la unidad familiar cumpliese los requisitos para la aplicación de la deducción, el importe de la misma será el resultado de multiplicar la deducción de 1.000 euros por el número de contribuyentes con derecho a deducción.

6\. **(Suprimido)**

**Artículo 14 sexies. Deducción por gastos de transporte público para residentes en concejos en riesgo de despoblamiento o en crisis demográfica.**

1\. Los contribuyentes que tengan su residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias, podrán practicar una deducción por el importe de los gastos en que incurran para adquirir abonos de transporte público de carácter unipersonal y nominal, con el límite de 100 euros.

2\. Adicionalmente, los contribuyentes podrán deducirse por cada descendiente que genere derecho a la aplicación del mínimo por descendientes regulado en el artículo 58 de la Ley del Impuesto y que curse estudios de bachillerato, de formación profesional o enseñanzas universitarias fuera del concejo en riesgo de despoblación, el 10 por ciento de los gastos de transporte originados con el límite de 300 euros, siempre y cuando los citados gastos se deban a la adquisición de abonos de transporte público de carácter unipersonal y nominal.

Cuando varios contribuyentes tengan distinto grado de parentesco con quien curse los estudios que originan el derecho a la deducción, solamente podrán practicar la deducción los de grado más cercano.

Cuando el descendiente conviva con más de un contribuyente con los que tenga idéntico grado de parentesco, el importe de la deducción se prorrateará entre ellos por partes iguales aplicándose la deducción en la declaración de aquellos que cumplan los requisitos establecidos.

En el supuesto de tributación conjunta, si más de un contribuyente de la unidad familiar cumpliese los requisitos para la aplicación de la deducción de hasta 100 euros, el importe de la misma será el resultado de multiplicar la deducción por el número de contribuyentes con derecho a deducción, siempre con el límite de los gastos efectivos en los que se haya incurrido.

3\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

4\. Esta deducción se aplicará en el período impositivo en el que se efectúe el gasto con independencia del período de vigencia del abono adquirido.

5\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

6\. **(Suprimido)**

## 1. Reglas de traducción aplicadas (ADR 003 y ADR 007)

| Fórmula del BOE | Operador / cadena | Fuente |
| :--- | :--- | :--- |
| «1.000 euros» (art. 14 quinquies.1) | `$1,000.00` | importe fijo del ticket |
| «no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta» (arts. 14 quinquies.5 y 14 sexies.5) | `base imponible <= $35,000.00` en individual, `<= $45,000.00` en conjunta | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| base imponible de la declaración | `general_tax_base + savings_tax_base` | ADR 007 §7 (Asturias), que mide el umbral sobre la suma de las bases general y del ahorro (Manual AEAT, casillas [0435] y [0460]) |
| «el importe de la misma será el resultado de multiplicar la deducción de 1.000 euros por el número de contribuyentes con derecho» (art. 14 quinquies.5) | `$1,000.00 × entitled_taxpayers` en conjunta | lectura literal; `docs/wave2_backlog/asturias.json`: «no es un prorrateo, es una multiplicación, y el scope la aplica con `entitled_taxpayers` sin dividir por nadie» |
| «con el límite de 100 euros» (art. 14 sexies.1) | tope de `100,00` por contribuyente con derecho | lectura literal; Manual de Renta 2025 citado en el backlog: «un importe máximo por contribuyente» |
| «multiplicar la deducción por el número de contribuyentes con derecho a deducción, siempre con el límite de los gastos efectivos» (art. 14 sexies.2, párrafo cuarto) | en conjunta el tope pasa a `100,00 × n` y la deducción es `min(gastos efectivos; 100,00 × n)` | lectura literal del párrafo cuarto |
| «el 10 por ciento de los gastos de transporte originados con el límite de 300 euros» (art. 14 sexies.2) | por descendiente: `min(10 % × gastos_i; 300,00)` | lectura literal; backlog: «10 por ciento con tope de 300 euros por descendiente» |
| deducciones de cuota, incluidos sus sumandos | suelo `$0` en la deducción y en cada sumando por separado | ADR 003 §4.1 |
| cadena de más de una operación | se arrastra en `decimal` y se convierte a `money` una sola vez (la `catala-metadata` lo impone con `transport_pass_limit` y `descendant_increments`, ambos `decimal`) | ADR 003 §3.c.1, §3.d.1 y `AGENTS.md` §5.4 |
| redondeo final del `decimal` a `money` | al céntimo más próximo, mitad alejándose de cero | ADR 003 §3.d (`docs/CATALA_1X_SPEC.md` §2) |

### 1.1 Cuál es la magnitud de cada apartado

1. **Art. 14 quinquies.1 y .5 — importe fijo por contribuyente con derecho.** 1.000,00; en conjunta
   se multiplica por el número de contribuyentes de la unidad familiar con derecho. No hay prorrateo
   ni tope adicional: el texto no los fija.
2. **Art. 14 quinquies.2, .3 y .4 — requisitos que llegan resueltos.** El *scope* no recibe ni el alta,
   ni su mantenimiento durante un año, ni el cese en los seis meses anteriores, ni la residencia en el
   concejo, ni la exclusión de autónomos colaboradores y socios de sociedades de capital: son hechos
   del llamador (§7). Por eso aquí no se prueban.
3. **Art. 14 sexies.1 — gastos con tope.** La deducción es el importe de los gastos en abonos
   unipersonales y nominales, con el límite de 100,00. En conjunta con varios contribuyentes con
   derecho, el párrafo cuarto del apartado 2 multiplica ese límite por el número de contribuyentes,
   pero nunca se deduce más que los gastos efectivos: `min(gastos; 100,00 × n)`. Con `n = 1` la
   conjunta coincide con la individual.
4. **Art. 14 sexies.2 — incremento por descendiente.** Un 10 % de los gastos de transporte de cada
   descendiente que curse estudios fuera del concejo, con el tope de 300,00 **por descendiente** y
   tanto en individual como en conjunta. El llamador entrega un elemento de la lista por descendiente,
   ya atribuido a este contribuyente y ya prorrateado entre los de idéntico grado de parentesco
   (§7).
5. **Art. 14 sexies.5 — condición de derecho.** Si la base imponible supera el umbral, la deducción
   completa —los dos sumandos— es 0,00: el apartado 5 condiciona «esta deducción», no solo el tope de
   100 euros.
6. **Composición del art. 14 sexies.** `public_transport_deduction = min(gastos; 100 × n) + Σ
   min(10 % × gastos_i; 300)`, cada sumando acotado en `$0` por separado (ADR 003 §4.1) y una sola
   conversión a `money` al final.

## 2. Cuentas a mano — Art. 14 quinquies (`AsturiasNewSelfEmploymentDeduction`)

| Caso | Modalidad | `n` | Base general | Base ahorro | Base imponible | Cadena exacta | Esperado |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| 2.1 | Individual | 1 | 0,00 | 0,00 | 0,00 | 0,00 ≤ 35.000,00 → 1.000 × 1 | $1,000.00 |
| 2.2 | Individual | 1 | 0,01 | 0,00 | 0,01 | 0,01 ≤ 35.000,00 → 1.000 | $1,000.00 |
| 2.3 | Individual | 1 | 34.999,99 | 0,00 | 34.999,99 | ≤ 35.000,00 → 1.000 | $1,000.00 |
| 2.4 | Individual | 1 | 35.000,00 | 0,00 | 35.000,00 | = 35.000,00, «no resulte superior» → 1.000 | $1,000.00 |
| 2.5 | Individual | 1 | 35.000,01 | 0,00 | 35.000,01 | > 35.000,00 → 0,00 | $0.00 |
| 2.6 | Individual | 1 | 20.000,00 | 15.000,00 | 35.000,00 | 1.000 | $1,000.00 |
| 2.7 | Individual | 1 | 20.000,00 | 15.000,01 | 35.000,01 | > → 0,00 | $0.00 |
| 2.8 | Individual | 1 | 35.500,00 | −500,00 | 35.000,00 | 1.000 | $1,000.00 |
| 2.9 | Individual | 1 | 36.000,00 | −500,00 | 35.500,00 | > → 0,00 | $0.00 |
| 2.10 | Individual | 1 | 40.000,00 | 0,00 | 40.000,00 | > 35.000,00 → 0,00 | $0.00 |
| 2.11 | Conjunta | 0 | 10.000,00 | 0,00 | 10.000,00 | 1.000 × 0 | $0.00 |
| 2.12 | Conjunta | 2 | 0,00 | 0,00 | 0,00 | 1.000 × 2 | $2,000.00 |
| 2.13 | Conjunta | 1 | 44.999,99 | 0,00 | 44.999,99 | ≤ 45.000,00 → 1.000 | $1,000.00 |
| 2.14 | Conjunta | 1 | 45.000,00 | 0,00 | 45.000,00 | = 45.000,00 → 1.000 | $1,000.00 |
| 2.15 | Conjunta | 1 | 45.000,01 | 0,00 | 45.000,01 | > → 0,00 | $0.00 |
| 2.16 | Conjunta | 2 | 40.000,00 | 0,00 | 40.000,00 | 40.000 ≤ 45.000 → 1.000 × 2 | $2,000.00 |
| 2.17 | Conjunta | 2 | 45.000,00 | 0,00 | 45.000,00 | 1.000 × 2 | $2,000.00 |
| 2.18 | Conjunta | 2 | 45.000,01 | 0,00 | 45.000,01 | > → 0,00 | $0.00 |
| 2.19 | Conjunta | 3 | 30.000,00 | 5.000,00 | 35.000,00 | 1.000 × 3 | $3,000.00 |

Las filas 2.6 y 2.7 fijan que el umbral se mide sobre la **suma** de las dos bases, no sobre la
general sola; 2.16 frente a 2.10 fijan que el umbral depende de la modalidad (40.000,00 cabe en
conjunta y no en individual); 2.17 frente a 2.18 fijan que el límite prevalece sobre el número de
contribuyentes.

## 3. Cuentas a mano — Art. 14 sexies (`AsturiasPublicTransportDeduction`)

### 3.1 Tope del apartado 1 y multiplicación del párrafo cuarto del apartado 2

`Parte A = min(gastos; 100,00)` en individual y `min(gastos; 100,00 × n)` en conjunta.

| Caso | Modalidad | `n` | Gastos | Tope | Cadena exacta | Esperado |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: |
| 3.1 | Individual | 1 | 0,00 | 100,00 | min(0,00; 100,00) | $0.00 |
| 3.2 | Individual | 1 | 0,01 | 100,00 | min(0,01; 100,00) | $0.01 |
| 3.3 | Individual | 1 | 99,99 | 100,00 | min(99,99; 100,00) | $99.99 |
| 3.4 | Individual | 1 | 100,00 | 100,00 | min(100,00; 100,00) | $100.00 |
| 3.5 | Individual | 1 | 100,01 | 100,00 | min(100,01; 100,00) | $100.00 |
| 3.6 | Individual | 1 | 500,00 | 100,00 | min(500,00; 100,00) | $100.00 |
| 3.7 | Conjunta | 2 | 150,00 | 200,00 | min(150,00; 200,00) | $150.00 |
| 3.8 | Conjunta | 2 | 199,99 | 200,00 | min(199,99; 200,00) | $199.99 |
| 3.9 | Conjunta | 2 | 200,00 | 200,00 | min(200,00; 200,00) | $200.00 |
| 3.10 | Conjunta | 2 | 200,01 | 200,00 | min(200,01; 200,00) | $200.00 |
| 3.11 | Conjunta | 2 | 250,00 | 200,00 | min(250,00; 200,00) | $200.00 |
| 3.12 | Conjunta | 1 | 100,01 | 100,00 | min(100,01; 100,00) | $100.00 |
| 3.13 | Conjunta | 3 | 300,01 | 300,00 | min(300,01; 300,00) | $300.00 |
| 3.14 | Conjunta | 0 | 150,00 | 0,00 | min(150,00; 0,00) | $0.00 |
| 3.15 | Individual | 1 | −10,00 | 100,00 | suelo del sumando | $0.00 |

El caso 3.7 es el que discrimina las dos lecturas del párrafo cuarto: si en conjunta se aplicara
primero el tope de 100 y se multiplicara después, daría 100,00 × 2 = 200,00, falso porque el texto
cierra con «siempre con el límite de los gastos efectivos en los que se haya incurrido». 3.11, en
cambio, coincide por los dos caminos y sirve de control.

### 3.2 Incremento del apartado 2 (10 % con tope de 300,00 por descendiente)

`Parte B = Σ_i min(10 % × gastos_i; 300,00)`, en `decimal` y con una sola conversión final.

| Caso | Gastos por descendiente | 10 % | Tope | Sumando | Parte B |
| :--- | :--- | ---: | ---: | ---: | ---: |
| 3.16 | [150,00] | 15,00 | 300,00 | 15,00 | 15,00 |
| 3.17 | [1.000,00] | 100,00 | 300,00 | 100,00 | 100,00 |
| 3.18 | [0,01] | 0,001 | 300,00 | 0,001 | 0,001 → $0.00 |
| 3.19 | [2.999,90] | 299,99 | 300,00 | 299,99 | 299,99 |
| 3.20 | [3.000,00] | 300,00 | 300,00 | 300,00 | 300,00 |
| 3.21 | [3.000,01] | 300,001 | 300,00 | 300,00 | 300,00 |
| 3.22 | [3.100,00] | 310,00 | 300,00 | 300,00 | 300,00 |
| 3.23 | [3.100,00; 3.200,00] | 310,00 / 320,00 | 300,00 | 300,00 + 300,00 | 600,00 |
| 3.24 | [1.500,00; 2.500,00] | 150,00 / 250,00 | 300,00 | 150,00 + 250,00 | 400,00 |
| 3.25 | [1.234,57; 1.234,57] | 123,457 cada uno | 300,00 | 123,457 + 123,457 | 246,914 → $246.91 |
| 3.26 | [−100,00] | −10,00 | 300,00 | suelo del sumando: 0,00 | 0,00 |

El caso 3.23 fija que el tope de 300,00 es **por descendiente** (si fuera un tope único de la
deducción, daría 300,00). El caso 3.25 fija la conversión única (ADR 003 §3.d): redondear cada 10 %
daría 123,46 × 2 = 246,92, un céntimo por encima del cociente exacto 246,914.

### 3.3 Composición de la deducción y condición de renta

| Caso | Modalidad | `n` | Gastos | Descendientes | Base imponible | Cadena exacta | Esperado |
| :--- | :--- | ---: | ---: | :--- | ---: | :--- | ---: |
| 3.27 | Individual | 1 | 50,00 | [1.500,00] | 20.000,00 | 50,00 + 150,00 | $200.00 |
| 3.28 | Individual | 1 | 50,00 | [1.234,57] | 20.000,00 | 50,00 + 123,457 = 173,457 | $173.46 |
| 3.29 | Individual | 1 | 50,00 | [−100,00] | 20.000,00 | 50,00 + 0,00 | $50.00 |
| 3.30 | Individual | 1 | 50,00 | [1.500,00] | 35.000,00 | base = 35.000,00 → 200,00 | $200.00 |
| 3.31 | Individual | 1 | 50,00 | [1.500,00] | 35.000,01 | base > 35.000,00 → 0,00 | $0.00 |
| 3.32 | Individual | 1 | 50,00 | [] | 35.000,01 (20.000,00 + 15.000,01) | base > 35.000,00 → 0,00 | $0.00 |
| 3.33 | Individual | 1 | 50,00 | [] | 35.000,00 (36.000,00 − 1.000,00) | base = 35.000,00 → 50,00 | $50.00 |
| 3.34 | Conjunta | 2 | 250,00 | [1.500,00] | 45.000,00 (30.000,00 + 15.000,00) | min(250; 200) + 150,00 | $350.00 |
| 3.35 | Conjunta | 2 | 250,00 | [1.500,00] | 45.000,01 (30.000,00 + 15.000,01) | base > 45.000,00 → 0,00 | $0.00 |

Las filas 3.30 y 3.31 son las fronteras del umbral de 35.000,00 en la deducción de transporte; 3.34
y 3.35, las del de 45.000,00 en conjunta. La fila 3.31 prueba además que el umbral del apartado 5 no
solo recorta el tope de 100 euros: anula también el incremento por descendientes.

## 4. Cadena de excepciones y prelación

La `catala-metadata` congelada no declara `label` ni `exception` para estos dos *scope*: los dos
artículos no contienen supuestos excluyentes entre sí dentro de un mismo *scope*, así que no hay
excepción que hacer prevalecer sobre otra. La prelación que el texto sí impone, y que aquí se prueba,
es la de los apartados, que se aplican como condiciones encadenadas:

1. **Art. 14 quinquies.5 → apartado 1.** La condición de base imponible prevalece sobre el importe:
   por encima del umbral, 0,00 aunque el contribuyente cumpla todo lo demás (2.5, 2.7, 2.9, 2.15,
   2.18).
2. **Art. 14 quinquies.5, segunda frase → importe del apartado 1.** El número de contribuyentes
   multiplica, no prorratea (2.16, 2.17, 2.19).
3. **Art. 14 sexies.5 → apartados 1 y 2.** La condición de base imponible anula los dos sumandos
   (3.31, 3.32, 3.35).
4. **Art. 14 sexies.2, párrafo cuarto → apartado 1.** El multiplicador de la conjunta afecta al tope
   de 100 euros, no al incremento del 10 % por descendiente, que ya se calcula «por cada descendiente»
   (3.34: 200,00 + 150,00, no 200,00 + 300,00).
5. **Tope de gastos efectivos → multiplicador de la conjunta.** El tope ampliado nunca supera los
   gastos: `min(gastos; 100,00 × n)` (3.7 frente a 3.11).

## 5. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| $35,000.00, base imponible individual (art. 14 quinquies.5) | 34.999,99 → $1,000.00 (2.3) | 35.000,00 → $1,000.00 (2.4) | 35.000,01 → $0.00 (2.5) |
| $35,000.00, base imponible individual (art. 14 sexies.5) | 20.000,00 + 15.000,00 = 35.000,00 → $200.00 (3.30) | 35.000,00 → $200.00 (3.30) | 35.000,01 → $0.00 (3.31) |
| $45,000.00, base imponible conjunta (art. 14 quinquies.5) | 44.999,99 → $1,000.00 (2.13) | 45.000,00 → $1,000.00 (2.14) | 45.000,01 → $0.00 (2.15) |
| $45,000.00, base imponible conjunta (art. 14 sexies.5) | 30.000,00 + 14.999,99 caería bajo el mismo tope que 45.000,00 (3.34) | 45.000,00 → $350.00 (3.34) | 45.000,01 → $0.00 (3.35) |
| $100.00, tope del apartado 1 en individual | 99,99 → $99.99 (3.3) | 100,00 → $100.00 (3.4) | 100,01 → $100.00 (3.5) |
| $100.00 × n, tope del párrafo cuarto en conjunta (`n = 2`) | 199,99 → $199.99 (3.8) | 200,00 → $200.00 (3.9) | 200,01 → $200.00 (3.10) |
| $300.00, tope del apartado 2 por descendiente | 2.999,90 de gasto → 299,99 → $299.99 (3.19) | 3.000,00 de gasto → 300,00 → $300.00 (3.20) | 3.000,01 de gasto → 300,001 → $300.00 (3.21) |
| 10 % del apartado 2 | [0,01] → 0,001 → $0.00 (3.18) | [1.000,00] → $100.00 (3.17) | [3.100,00] → tope → $300.00 (3.22) |
| $0 de las dos deducciones | $0.00 de gasto → $0.00 (3.1) | — | $0.01 de gasto → $0.01 (3.2) |
| $0.00 de base imponible | 0,00 → $1,000.00 (2.1) | — | 0,01 → $1,000.00 (2.2) |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (declarada) | `savings_tax_base = -$500.00` (2.8, 2.9) y `-$1,000.00` (3.33); `transport_pass_expenses = -$10.00` (3.15); `descendants_studying_outside_council_expenses = [-$100.00]` (3.26 sobre el incremento y 3.29 sobre la deducción completa) |
| `zero_divisor` (declarada) | `entitled_taxpayers = 0` en los dos *scope* (2.11 y 3.14) y `general_tax_base = $0.00` (2.1 y 2.12): el texto no divide por el número de contribuyentes —multiplica—, pero un módulo que dividiera tiene que dar $0.00 y no romperse |
| `empty_and_singleton_list` (declarada) | lista vacía `[]` (3.1, 3.32, 3.33) y listas de un solo elemento `[$150.00]` (3.16), `[$1,000.00]` (3.17), `[$0.01]` (3.18); además listas de dos elementos (3.24, 3.25) |
| `boundary_dates` (no declarada por el ticket) | no aplica: ninguno de los dos *scope* recibe una fecha (el alta, el cese, la residencia y el período del gasto llegan resueltos del llamador, §7) |

## 6. Casos

### 6.1 Art. 14 quinquies — importe fijo y base imponible individual

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_Zero_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_Zero_1_000_00:
  # Art. 14 quinquies.1 y .5: base imponible 0,00 ≤ 35.000,00 en individual → 1.000,00 × 1.
  # Frontera $0 del umbral y de la propia base imponible.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_0_01_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_0_01_1_000_00:
  # Frontera $0.01 de la base imponible: sigue muy por debajo de 35.000,00 → 1.000,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_34_999_99_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_34_999_99_1_000_00:
  # u − 0,01 del umbral de 35.000,00 (art. 14 quinquies.5): 34.999,99 ≤ 35.000,00 → 1.000,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_35_000_00_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_35_000_00_1_000_00:
  # u del umbral: «no resulte superior a 35.000 euros» incluye el valor exacto (ADR 003 §1.1)
  # → la deducción se practica entera, 1.000,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_35_000_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_35_000_01_0_00:
  # u + 0,01 del umbral: 35.000,01 supera el límite del art. 14 quinquies.5 → no hay derecho, 0,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Both_Bases_35_000_00_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Both_Bases_35_000_00_1_000_00:
  # Art. 14 quinquies.5 mide «la base imponible», que es la suma de la general y la del ahorro:
  # 20.000,00 + 15.000,00 = 35.000,00, justo en el límite → 1.000,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Both_Bases_35_000_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Both_Bases_35_000_01_0_00:
  # Un céntimo más en la base del ahorro: 20.000,00 + 15.000,01 = 35.000,01 > 35.000,00 → 0,00.
  # Discrimina el umbral medido sobre la suma frente al medido solo sobre la base general.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Negative_Savings_At_Limit_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Negative_Savings_At_Limit_1_000_00:
  # Base del ahorro negativa (clase negative_money): 35.500,00 + (−500,00) = 35.000,00 → 1.000,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $35,500.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Negative_Savings_Above_Limit_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Negative_Savings_Above_Limit_0_00:
  # Control del caso anterior: 36.000,00 + (−500,00) = 35.500,00 > 35.000,00 → 0,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_40_000_00_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Individual_Base_40_000_00_0_00:
  # Los mismos 40.000,00 del caso conjunto 2.16 en tributación individual: superan el umbral de
  # 35.000,00 del art. 14 quinquies.5 → 0,00. Fija que el umbral depende de la modalidad.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $0.00
```

### 6.2 Art. 14 quinquies — tributación conjunta y multiplicación por contribuyentes

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_No_Entitled_Taxpayers_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_No_Entitled_Taxpayers_0_00:
  # Clase zero_divisor sobre el número de contribuyentes: ningún miembro de la unidad familiar
  # cumple los requisitos → 1.000,00 × 0 = 0,00.
  definition result.entitled_taxpayers equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_Zero_Two_Taxpayers_2_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_Zero_Two_Taxpayers_2_000_00:
  # Base imponible 0,00 con dos contribuyentes con derecho en conjunta: 1.000,00 × 2 = 2.000,00.
  definition result.entitled_taxpayers equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_44_999_99_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_44_999_99_1_000_00:
  # u − 0,01 del umbral de 45.000,00 en conjunta, con un solo contribuyente con derecho:
  # 44.999,99 ≤ 45.000,00 → 1.000,00 × 1.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_45_000_00_1_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_45_000_00_1_000_00:
  # u del umbral en conjunta: «no resulte superior a 45.000 euros» incluye el valor exacto
  # (ADR 003 §1.1) → 1.000,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_45_000_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Base_45_000_01_0_00:
  # u + 0,01 del umbral en conjunta: 45.000,01 > 45.000,00 → no hay derecho, 0,00.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Two_Taxpayers_40_000_00_2_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Two_Taxpayers_40_000_00_2_000_00:
  # Art. 14 quinquies.5, segunda frase: dos contribuyentes con derecho → 1.000,00 × 2 = 2.000,00.
  # La base de 40.000,00 cabe en el umbral de la conjunta (45.000,00) → se practica entera.
  definition result.entitled_taxpayers equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Two_Taxpayers_45_000_00_2_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Two_Taxpayers_45_000_00_2_000_00:
  # La multiplicación y el umbral coinciden en su frontera: base 45.000,00 (se cumple) y dos
  # contribuyentes con derecho → 1.000,00 × 2 = 2.000,00.
  definition result.entitled_taxpayers equals 2
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Two_Taxpayers_45_000_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Two_Taxpayers_45_000_01_0_00:
  # El límite prevalece sobre el número de contribuyentes: 45.000,01 > 45.000,00 → 0,00 aunque
  # haya dos contribuyentes que cumplan los demás requisitos.
  definition result.entitled_taxpayers equals 2
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Three_Taxpayers_3_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_Oracle_Asturias_W2AS12_New_Self_Employment_Joint_Three_Taxpayers_3_000_00:
  # Tres contribuyentes con derecho con base 30.000,00 + 5.000,00 = 35.000,00 (≤ 45.000,00):
  # 1.000,00 × 3 = 3.000,00. Prueba que el número multiplica y no se prorratea.
  definition result.entitled_taxpayers equals 3
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $3,000.00
```

### 6.3 Art. 14 sexies.1 — gastos de abonos con el tope de 100 euros

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Empty_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Empty_0_00:
  # Sin gastos en abonos y lista de descendientes vacía (clase empty_and_singleton_list):
  # min(0,00; 100,00) + 0 = 0,00. Frontera $0 de la deducción.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_0_01_0_01:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_0_01_0_01:
  # Frontera $0.01: el céntimo de gasto se deduce entero, min(0,01; 100,00) = 0,01.
  definition result.transport_pass_expenses equals $0.01
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_99_99_99_99:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_99_99_99_99:
  # u − 0,01 del tope de 100 euros del art. 14 sexies.1: min(99,99; 100,00) = 99,99.
  definition result.transport_pass_expenses equals $99.99
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $99.99
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_100_00_100_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_100_00_100_00:
  # u del tope: con 100,00 de gasto la deducción es exactamente el límite, 100,00.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_100_01_100_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_100_01_100_00:
  # u + 0,01 del tope: el exceso sobre 100 euros no se deduce, min(100,01; 100,00) = 100,00.
  definition result.transport_pass_expenses equals $100.01
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_500_00_100_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Expenses_500_00_100_00:
  # Muy por encima del tope: min(500,00; 100,00) = 100,00.
  definition result.transport_pass_expenses equals $500.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Negative_Expenses_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Negative_Expenses_0_00:
  # Clase negative_money sobre los gastos: un gasto negativo no puede generar una deducción
  # negativa (ADR 003 §4.1, suelo $0 en cada sumando) → 0,00.
  definition result.transport_pass_expenses equals -$10.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```

### 6.4 Art. 14 sexies.2, párrafo cuarto — conjunta: el tope se multiplica y los gastos lo cierran

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_150_00_150_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_150_00_150_00:
  # Art. 14 sexies.2, párrafo cuarto: con dos contribuyentes con derecho el tope pasa a
  # 100,00 × 2 = 200,00, pero «siempre con el límite de los gastos efectivos»:
  # min(150,00; 200,00) = 150,00. Si se aplicara primero el tope de 100 y se multiplicara
  # después, saldría 200,00: el caso discrimina las dos lecturas.
  definition result.transport_pass_expenses equals $150.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_199_99_199_99:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_199_99_199_99:
  # u − 0,01 del tope conjunto de 200,00 (100,00 × 2): min(199,99; 200,00) = 199,99.
  definition result.transport_pass_expenses equals $199.99
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $199.99
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_200_00_200_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_200_00_200_00:
  # u del tope conjunto: min(200,00; 200,00) = 200,00.
  definition result.transport_pass_expenses equals $200.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_200_01_200_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_200_01_200_00:
  # u + 0,01 del tope conjunto: min(200,01; 200,00) = 200,00.
  definition result.transport_pass_expenses equals $200.01
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_250_00_200_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_250_00_200_00:
  # Los gastos superan el tope ampliado: min(250,00; 200,00) = 200,00. Un módulo que no
  # multiplicara el tope en conjunta daría 100,00.
  definition result.transport_pass_expenses equals $250.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_One_Taxpayer_100_01_100_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_One_Taxpayer_100_01_100_00:
  # Con un solo contribuyente con derecho la conjunta repite el tope de la individual:
  # 100,00 × 1 = 100,00 → min(100,01; 100,00) = 100,00.
  definition result.transport_pass_expenses equals $100.01
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Three_Taxpayers_300_01_300_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Three_Taxpayers_300_01_300_00:
  # Tres contribuyentes con derecho: tope 100,00 × 3 = 300,00 → min(300,01; 300,00) = 300,00.
  definition result.transport_pass_expenses equals $300.01
  definition result.entitled_taxpayers equals 3
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_No_Entitled_Taxpayers_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_No_Entitled_Taxpayers_0_00:
  # Clase zero_divisor: ningún contribuyente con derecho a la deducción de hasta 100 euros →
  # tope 100,00 × 0 = 0,00 y min(150,00; 0,00) = 0,00.
  definition result.transport_pass_expenses equals $150.00
  definition result.entitled_taxpayers equals 0
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $0.00
```

### 6.5 Art. 14 sexies.2 — incremento del 10 % con tope de 300 euros por descendiente

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_150_00_15_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_150_00_15_00:
  # Lista de un solo elemento (clase empty_and_singleton_list): 10 % × 150,00 = 15,00, muy por
  # debajo del tope de 300,00 → 15,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$150.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $15.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Ten_Percent_1_000_00_100_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Ten_Percent_1_000_00_100_00:
  # Valor exacto del tipo del art. 14 sexies.2: 10 % × 1.000,00 = 100,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,000.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_0_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_0_01_0_00:
  # Frontera $0.01 del gasto del descendiente: 10 % × 0,01 = 0,001 → 0,00 al convertir a money
  # una sola vez (ADR 003 §3.d: el redondeo final es al céntimo más próximo).
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$0.01]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_2_999_90_299_99:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_2_999_90_299_99:
  # u − 0,10 del tope de 300,00 en términos de gasto: 10 % × 2.999,90 = 299,990 → 299,99, aún
  # por debajo del tope.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$2,999.90]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $299.99
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_3_000_00_300_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_3_000_00_300_00:
  # u del tope: 10 % × 3.000,00 = 300,00 exactos → la deducción toca el límite sin recortarse.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,000.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_3_000_01_300_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_3_000_01_300_00:
  # u + 0,01 del tope en términos de gasto: 10 % × 3.000,01 = 300,001 → el tope recorta a 300,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,000.01]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_3_100_00_300_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_3_100_00_300_00:
  # Muy por encima del tope: 10 % × 3.100,00 = 310,00 → se deduce el tope, 300,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,100.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_Per_Descendant_600_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendant_Cap_Per_Descendant_600_00:
  # El tope de 300,00 es por descendiente: dos descendientes por encima de él suman
  # 300,00 + 300,00 = 600,00. Si el tope fuera único para la deducción, daría 300,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,100.00; $3,200.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Two_Descendants_400_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Two_Descendants_400_00:
  # Dos descendientes sin alcanzar el tope: 10 % × 1.500,00 = 150,00 y 10 % × 2.500,00 = 250,00
  # → 400,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,500.00; $2,500.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendants_Single_Rounding_246_91:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Descendants_Single_Rounding_246_91:
  # Conversión única (ADR 003 §3.d.1): 10 % × 1.234,57 = 123,457 por descendiente; la suma
  # 123,457 + 123,457 = 246,914 se convierte a money una sola vez → 246,91. Redondear cada
  # sumando daría 123,46 × 2 = 246,92, un céntimo más.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,234.57; $1,234.57]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $246.91
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Negative_Descendant_Addend_Floored_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Negative_Descendant_Addend_Floored_0_00:
  # Clase negative_money sobre la lista de descendientes: 10 % × (−100,00) = −10,00. El suelo
  # $0 se aplica a cada sumando por separado (ADR 003 §4.1), así que el sumando vale 0,00 y no
  # resta nada a la deducción → 0,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [-$100.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```

### 6.6 Art. 14 sexies — composición de los dos sumandos y condición de renta

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Both_Parts_200_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Both_Parts_200_00:
  # Los dos apartados se suman: min(50,00; 100,00) = 50,00 del apartado 1 más
  # 10 % × 1.500,00 = 150,00 del apartado 2 → 200,00.
  definition result.transport_pass_expenses equals $50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,500.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Both_Parts_Single_Rounding_173_46:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Both_Parts_Single_Rounding_173_46:
  # Conversión única sobre la deducción completa: 50,00 + 10 % × 1.234,57 = 50,00 + 123,457 =
  # 173,457 → 173,46.
  definition result.transport_pass_expenses equals $50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,234.57]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $173.46
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Negative_Addend_Does_Not_Reduce_50_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Negative_Addend_Does_Not_Reduce_50_00:
  # El suelo de cada sumando impide que un descendiente con gasto negativo reste de la parte de
  # abonos: 50,00 + 0,00 = 50,00 (y no 50,00 − 10,00 = 40,00).
  definition result.transport_pass_expenses equals $50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [-$100.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Base_35_000_00_200_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Base_35_000_00_200_00:
  # u del umbral del art. 14 sexies.5 en individual: base 35.000,00 «no resulta superior» →
  # la deducción se practica entera: 50,00 + 150,00 = 200,00.
  definition result.transport_pass_expenses equals $50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,500.00]
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Base_35_000_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Base_35_000_01_0_00:
  # u + 0,01 del umbral: 35.000,01 > 35.000,00 → 0,00 para la deducción completa, incluido el
  # incremento por descendientes (el apartado 5 condiciona «esta deducción»).
  definition result.transport_pass_expenses equals $50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,500.00]
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Both_Bases_35_000_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Both_Bases_35_000_01_0_00:
  # El umbral se mide sobre la suma: 20.000,00 + 15.000,01 = 35.000,01 > 35.000,00 → 0,00.
  definition result.transport_pass_expenses equals $50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Negative_Savings_50_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Individual_Negative_Savings_50_00:
  # Clase negative_money en la base del ahorro: 36.000,00 + (−1.000,00) = 35.000,00 ≤ 35.000,00
  # → se practica min(50,00; 100,00) = 50,00.
  definition result.transport_pass_expenses equals $50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_Base_45_000_00_350_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_Base_45_000_00_350_00:
  # u del umbral en conjunta: 30.000,00 + 15.000,00 = 45.000,00 → se practica la deducción
  # completa: min(250,00; 100,00 × 2) = 200,00 más 10 % × 1.500,00 = 150,00 → 350,00. El
  # multiplicador del párrafo cuarto no alcanza al incremento del apartado 2.
  definition result.transport_pass_expenses equals $250.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals [$1,500.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $350.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_Base_45_000_01_0_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_Oracle_Asturias_W2AS12_Public_Transport_Joint_Two_Taxpayers_Base_45_000_01_0_00:
  # u + 0,01 del umbral en conjunta: 30.000,00 + 15.000,01 = 45.000,01 > 45.000,00 → 0,00.
  definition result.transport_pass_expenses equals $250.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals [$1,500.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $0.00
```

## 7. Lo que no es ejercitable desde el contrato congelado

1. **Art. 14 quinquies.2, .3 y .4.** Los autónomos colaboradores y los socios de sociedades
   mercantiles de capital (apartado 2), el alta en el régimen especial y su mantenimiento durante un
   año salvo fallecimiento (apartado 3), el cese en la misma actividad en los seis meses anteriores
   (apartado 4) y la residencia en un concejo en riesgo de despoblamiento o en crisis demográfica
   (apartado 1) no son entradas del *scope*: `docs/wave2_backlog/asturias.json` lo dice en la nota
   de `entitled_taxpayers` («El alta, su mantenimiento un año, el cese en los seis meses anteriores y
   la residencia en el concejo los acredita el llamador»). Son precondiciones del llamador
   (ADR 003 §4.4) y un test que las forzara estaría probando algo que el contrato no expone. Los
   seis meses y el año serían, además, las dos únicas fronteras de fecha del bloque, y por eso
   `boundary_dates` no es una clase de entrada de este ticket.
2. **Art. 14 sexies.2, párrafos segundo y tercero.** El grado de parentesco más cercano y el
   prorrateo por partes iguales entre contribuyentes de idéntico grado llegan ya resueltos: la lista
   `descendants_studying_outside_council_expenses` trae «un elemento por descendiente … ya atribuido
   a este contribuyente». Un test no puede repartir lo que ya viene repartido.
3. **Art. 14 sexies.3 y .4.** La acreditación documental y el período impositivo del gasto son hechos
   del llamador (no hay entradas de fecha ni de acreditación).
4. **Art. 14 quinquies.5 en individual con más de un contribuyente con derecho.** La nota del
   backlog fija `entitled_taxpayers = 1` en tributación individual y el texto solo ordena multiplicar
   «en el supuesto de tributación conjunta». Un caso individual con `entitled_taxpayers = 2` sería una
   entrada contradictoria, así que no se le asigna valor esperado: queda como duda abierta (§7.1).
5. **La escala autonómica del art. 2.** No forma parte de este ticket (`W2-AS-01` la cubre, con su
   caso de control de 11.377,61 frente a los 11.377,62 de la columna del BOE, ADR 007 §5). Este
   fichero no declara ningún *scope* de escala y no la prueba.

## 7.1 Dudas que se escalan en el cierre JSON

1. **Granularidad de `transport_pass_expenses` en la conjunta.** El contrato recibe un solo importe
   de gastos para todos los contribuyentes con derecho, mientras el párrafo cuarto del apartado 2
   razona por contribuyente: `Σ min(gastos_i; 100)` no es igual a `min(Σ gastos_i; 100 × n)` cuando
   un contribuyente supera los 100 euros y otro no. Los casos de este fichero se han construido para
   que las dos lecturas coincidan salvo en la frontera que el texto sí decide (3.7 frente a 3.11), de
   modo que el desacuerdo queda documentado y no probado a ciegas. Severidad `media`, sin
   `needs_adr`: la lectura agregada es la única compatible con el contrato congelado y con la nota
   del backlog («gastos efectivos … de los contribuyentes con derecho»).
2. **`entitled_taxpayers` en tributación individual.** El *scope* multiplica por el número de
   contribuyentes sin mirar `filing_mode`; el texto solo manda multiplicar en conjunta. El contrato
   debe garantizar `1` en individual (así lo dice el backlog) y por eso no se prueba el caso. Si el
   módulo multiplicara en las dos modalidades no habría diferencia observable dentro del dominio
   declarado. Severidad `baja`, sin `needs_adr`.
