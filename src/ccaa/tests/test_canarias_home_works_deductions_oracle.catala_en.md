> Using Canarias_home_works_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-07 Obras en la vivienda habitual: rehabilitación energética (art. 14 bis), adecuación por discapacidad (art. 14 ter) y límite conjunto del 15 % (art. 14 quater)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo 14 bis (líneas 513-543), artículo 14 ter
(líneas 545-571) y artículo 14 quater (líneas 573-577). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/canarias.json`, con huella
`e0199254148d8cf05123b0b08ed588b8a7e4728280d9cf2e4449e1223589c8c2`.

## 0. Texto de los tres artículos (cita literal)

###### Artículo 14 bis. Deducción por obras de rehabilitación energética de la vivienda habitual.

1\. Los contribuyentes podrán practicar la deducción del 12 % y con el límite del 10 % de la cuota íntegra autonómica de las cantidades destinadas a las obras de rehabilitación energética en la vivienda habitual del contribuyente en los términos expresados en el artículo anterior.

La vivienda habitual deberá ser propiedad del contribuyente.

No darán derecho a practicar esta deducción las obras realizadas en plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y otros elementos análogos.

A los efectos de la presente deducción, se entenderá por obras de rehabilitación energética las destinadas a la mejora del comportamiento energético de las edificaciones reduciendo su demanda energética, al aumento del rendimiento de los sistemas e instalaciones térmicas o a la incorporación de equipos que utilicen fuentes de energía renovables. También tendrán tal consideración las de mejora de las instalaciones de suministro e instalación de mecanismos que favorezcan el ahorro de agua, así como la implantación de redes de saneamiento separativas en el edificio y otros sistemas que favorezcan la reutilización de las aguas grises y pluviales en el mismo edificio o en la parcela o que reduzcan el volumen de vertido al sistema público de alcantarillado. En el supuesto de edificaciones en régimen de propiedad horizontal en que la obra de rehabilitación energética sea contratada por la comunidad de propietarios, el importe del gasto se imputará a los diferentes propietarios con derecho a deducción en función de su cuota de participación.

2\. La obra de rehabilitación energética deberá acreditarse mediante los certificados de calificación energética, en los términos establecidos en el Real Decreto 390/2021, de 1 de junio, por el que se aprueba el procedimiento básico para la certificación de la eficiencia energética de los edificios, debidamente inscritos en el Registro de certificados de eficiencia energética de edificios de la consejería competente en materia de transición ecológica y energía, en el que conste el certificado obtenido antes de la realización de las obras de rehabilitación energética y el expedido tras su finalización.

3\. La base de la deducción estará constituida por las cantidades satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuenta en entidades de crédito, a las personas o entidades que realicen las obras. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero de curso legal.

La base máxima anual de esta deducción será de 7000 euros por contribuyente.

El gasto de las obras de rehabilitación energética se deberá justificar a través de factura, que debe cumplir todas las condiciones establecidas en el Reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre. En el supuesto de edificaciones en régimen de propiedad horizontal en el que la obra de rehabilitación energética sea contratada por la comunidad de propietarios, esta certificará el importe del gasto imputable a cada vivienda y que ha sido efectivamente satisfecho por el propietario en el periodo impositivo.

La factura recibida por el contribuyente o, en su caso, la certificación emitida por la comunidad de propietarios deberá conservarse durante el plazo de prescripción, admitiéndose copia de la misma en el supuesto de que dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta.

4\. No generarán derecho a la presente deducción las cantidades destinadas a mobiliario o a electrodomésticos.

5\. Cuando dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta, su importe se prorrateará entre ellos por partes iguales.

6\. La presente deducción es incompatible con la deducción por cantidades destinadas a restauración, rehabilitación o reparación y con la deducción por inversión en vivienda habitual reguladas en los artículos 6 y 14, respectivamente, del presente texto refundido, no pudiendo aplicarse sobre las mismas cantidades ambas deducciones.

###### Artículo 14 ter. Deducción por obras de adecuación de la vivienda habitual por razón de discapacidad.

1\. Los contribuyentes que acrediten un grado de discapacidad igual o superior al 65% podrán deducir el 14% de las cantidades satisfechas durante el periodo impositivo en la adecuación de la vivienda que constituya o vaya a constituir su residencia habitual.

El porcentaje de deducción será del 18% si el contribuyente fuera mayor de 65 años.

2\. La presente deducción del 14% resultará igualmente aplicable cuando la discapacidad igual o superior al 65% sea padecida por el cónyuge, ascendientes o descendientes que convivan con el contribuyente y siempre que aquellos individualmente considerados no tengan rentas anuales, excluidas las exentas, superiores a 35.735 euros.

El porcentaje de deducción será del 18% si el cónyuge, ascendientes o descendientes fuera mayor de 65 años.

3\. Las obras e instalaciones en que consista la adecuación deberán resultar estrictamente necesarias para la accesibilidad y comunicación sensorial, de manera que faciliten el desenvolvimiento digno y adecuado de las personas con discapacidad, extremo que habrá de ser acreditado ante la administración tributaria mediante resolución o certificado expedido por la consejería competente en materia de valoración de discapacidad.

4\. La base de la deducción la constituyen las cantidades satisfechas durante el periodo impositivo en las obras e instalaciones en que consista la adecuación de la vivienda habitual.

5\. La base máxima de esta deducción será de 15.000 euros.

6\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos ascendientes o descendientes para un mismo periodo impositivo, la base máxima de la deducción se prorrateará entre ellos por partes iguales. No obstante, cuando los contribuyentes tengan distinto grado de parentesco con el ascendiente o descendiente, la aplicación de la reducción corresponderá a los de grado más cercano.

###### Artículo 14 quater. Límite en las deducciones de los artículos 6, 14, 14-bis y 14-ter.

El importe de las deducciones previstas en los artículos 6, 14, 14-bis y 14-ter del presente texto refundido no podrá superar el 15 por 100 de la cuota íntegra autonómica.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal** (ADR 003 §3.c.1 y §3.d.1). Cada importe esperado de este
   fichero se compone en `decimal` y se convierte a `money` una sola vez: ningún caso encadena dos
   productos ni dos divisiones sobre `money`.
2. **Art. 14 bis: dos topes de naturaleza distinta y en este orden.**
   - El de `7000 euros` (apartado 3) es una **base máxima** («La base máxima anual de esta deducción
     será de 7000 euros»), así que se aplica **antes** del producto: `12 % × min(cantidades;
     7.000,00)`.
   - El del `10 %` (apartado 1) es un **límite en cuota** («con el límite del 10 % de la cuota
     íntegra autonómica»), así que se aplica **después**, sobre el importe ya calculado:
     `min(12 % × base; 10 % × cuota íntegra autonómica)`.
   El tope en euros grava la base; el tope en cuota, el resultado. Confundirlos da 700,00 donde la
   ley manda 840,00 (§2.5 discrimina justo eso con la base y §2.6 a §2.9 con la cuota).
3. **Art. 14 ter: la base máxima es 15.000 euros y el porcentaje se elige por la persona cuya
   discapacidad genera el derecho.** El prorrateo del apartado 6 recae **solo sobre la base máxima**,
   no sobre el porcentaje («la base máxima de la deducción se prorrateará entre ellos por partes
   iguales»): con dos cotitulares, la base máxima es 7.500,00 y el porcentaje sigue siendo el 14 % o
   el 18 % (§3.16 a §3.20).
4. **Desigualdades y umbrales** (ADR 003 §1.1, §1.3 y ADR 002):
   - «un grado de discapacidad igual o superior al 65%» → `DisabilityLevel.AtLeast65`: el 65 % exacto
     cumple y el tramo `Between33And65` no (§3.2 y §3.8).
   - «si … fuera mayor de 65 años» → `completed_age >= 65`: **65 años cumplidos ya aplican el 18 %**
     y 64 no (§3.5, §3.6, §3.13 y §3.14).
   - «no tengan rentas anuales … superiores a 35.735 euros» → `<=`: 35.735,00 cumple y 35.735,01 no
     (§3.10 a §3.12).
   - «La base máxima anual de esta deducción será de 7000 euros» y «La base máxima de esta deducción
     será de 15.000 euros» → topes `Money.min`; el importe exactamente igual al tope pertenece a la
     deducción (§2.2 y §3.2).
   - «no podrá superar el 15 por 100» (art. 14 quater) → `<=`: con suma 120,00 y límite 120,00 no hay
     recorte (§4.3).
5. **Suelo `$0` en cada deducción** (ADR 003 §4.1). Una base negativa no puede producir una deducción
   negativa: §2.12, §2.14, §3.24 y §4.10 lo prueban con importes negativos literales.
6. **El reparto del art. 14 quater lo fija el ADR 006 §4**: factor `límite ÷ suma` en `decimal`, un
   solo redondeo por sumando, el céntimo residual a la deducción de mayor importe aplicado (en
   empate, la del artículo de número menor) y `Σ aplicadas = límite` exacto. Los casos §4.1 y §4.11
   son el caso de control del ADR y su frontera de empate; §4.13 es el redondeo que se pasa del
   límite y obliga a retirar el céntimo al mismo sumando.
7. **Los hechos acreditados del llamador no se recalculan aquí**: que la vivienda sea propiedad del
   contribuyente y habitual (art. 14 bis.1), que las obras no sean de garaje, jardín, piscina o
   análogo y que no sean mobiliario ni electrodomésticos (arts. 14 bis.1 y 14 bis.4), que la obra
   esté certificada (art. 14 bis.2), que el pago sea bancario y no en efectivo (art. 14 bis.3), que
   la adecuación sea estrictamente necesaria y esté acreditada por la consejería (art. 14 ter.3) y
   que las rentas excluyan las exentas (art. 14 ter.2) llegan como importes y enumeraciones ya
   depurados, conforme a la `catala-metadata` congelada (ADR 003 §4.2).
8. **La incompatibilidad del art. 14 bis.6 no se modela dentro de estos tres *scopes***: cada uno
   recibe un único importe y el art. 14 quater recibe los cuatro importes por separado, así que la
   exclusión («no pudiendo aplicarse sobre las mismas cantidades ambas deducciones») es una elección
   del llamador, no una `exception` del módulo. Queda como duda D-1 del cierre JSON.
9. **Este ticket no tiene escala autonómica ni columna «cuota íntegra» que contrastar.** Los tres
   artículos son «porcentaje × base con tope» y `regional_gross_tax` se recibe ya calculado. Los
   tramos y la coherencia de la cuota íntegra del cuadro del BOE se prueban en
   `src/ccaa/tests/test_canarias_scale_oracle.catala_en.md` (W2-CA-01); aquí lo único que se
   contrasta es el 10 % y el 15 % de esa cuota como límite.
10. **La fecha de devengo es el 31 de diciembre de 2026** (`|2026-12-31|`, art. 12 LIRPF), pero la
    interfaz congelada **no recibe ninguna fecha**: la edad llega ya cumplida en
    `taxpayer_completed_age` y en `cohabiting_disabled_person_completed_age` (ADR 002). Los literales
    de fecha de este fichero son, por tanto, contexto del devengo y no entradas del *scope* (§5).

## 2. Art. 14 bis — `12 % × min(cantidades; 7.000,00)` acotado al `10 %` de la cuota

`limited_base = min(cantidades; 7.000,00)`; `deduction_before_limit = 0,12 × limited_base`;
`quota_limit = 0,10 × cuota íntegra autonómica`; salida `= min(deducción; quota_limit)`, con suelo `$0`.

**Tabla a mano de la base máxima de 7.000 euros** (cuota íntegra autonómica 100.000,00, de modo que
el 10 % son 10.000,00 y no muerde):

| Cantidades | 12 % sin tope | ¿Muerde la base? | Esperado |
| ---: | ---: | :--- | ---: |
| `$6,999.99` | 839,9988 | no (u − 0,01) | `$840.00` |
| `$7,000.00` | 840,0000 | no (u) | `$840.00` |
| `$7,000.01` | 840,0012 | sí, pero el céntimo coincide (u + 0,01) | `$840.00` |
| `$7,000.10` | 840,0120 → 840,01 | sí, y el céntimo cambia | `$840.00` |
| `$20,000.00` | 2.400,0000 | sí | `$840.00` |

La fila `$7,000.10` es la que discrimina el tope sobre la base: sin tope daría `840,01` y con tope
`840,00`. El tope del apartado 3 es, por tanto, **840,00 €** de deducción y no 7.000 €.

**Tabla a mano del límite del 10 % de la cuota íntegra** (base 7.000,00, deducción 840,00):

| Cuota íntegra autonómica | 10 % = límite | ¿Muerde? | Esperado |
| ---: | ---: | :--- | ---: |
| `$8,000.00` | 800,00 | sí | `$800.00` |
| `$8,399.90` | 839,99 | sí, un céntimo por debajo | `$839.99` |
| `$8,400.00` | 840,00 | empate exacto (u) | `$840.00` |
| `$8,400.01` | 840,001 → 840,00 | no (u + 0,01) | `$840.00` |

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Base_Under_6999_99:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Base_Under_6999_99:
  # u - 0,01 de la base máxima del art. 14 bis.3: 6.999,99 x 12 % = 839,9988 -> 840,00.
  # Devengo del período impositivo 2026: |2026-12-31| (art. 12 LIRPF).
  definition result.rehabilitation_expenses equals $6,999.99
  definition result.regional_gross_tax equals $100,000.00
  assertion result.energy_rehabilitation_deduction = $840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Base_Exact_7000:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Base_Exact_7000:
  # u de la base máxima: 7.000,00 x 12 % = 840,00 exactos.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.energy_rehabilitation_deduction = $840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Base_Over_7000_01:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Base_Over_7000_01:
  # u + 0,01: 7.000,01 x 12 % = 840,0012 -> 840,00; la base se acota en 7.000,00 antes del producto.
  definition result.rehabilitation_expenses equals $7,000.01
  definition result.regional_gross_tax equals $100,000.00
  assertion result.energy_rehabilitation_deduction = $840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Base_Maximum_Bites_7000_10:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Base_Maximum_Bites_7000_10:
  # 7.000,10 x 12 % = 840,012 -> 840,01 sin tope; con la base acotada en 7.000,00 -> 840,00.
  # Es el caso que discrimina si el tope del art. 14 bis.3 se aplica sobre la base o sobre el resultado.
  definition result.rehabilitation_expenses equals $7,000.10
  definition result.regional_gross_tax equals $100,000.00
  assertion result.energy_rehabilitation_deduction = $840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Base_Well_Above_20000:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Base_Well_Above_20000:
  # 20.000,00 x 12 % = 2.400,00 sin tope; acotada la base en 7.000,00 -> 840,00.
  definition result.rehabilitation_expenses equals $20,000.00
  definition result.regional_gross_tax equals $100,000.00
  assertion result.energy_rehabilitation_deduction = $840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_Bites_8000:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_Bites_8000:
  # 10 % de 8.000,00 = 800,00 < 840,00: muerde el límite del art. 14 bis.1.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $8,000.00
  assertion result.energy_rehabilitation_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_8399_90:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_8399_90:
  # 10 % de 8.399,90 = 839,99: un céntimo por debajo de la deducción de 840,00.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $8,399.90
  assertion result.energy_rehabilitation_deduction = $839.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_Exact_8400:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_Exact_8400:
  # 10 % de 8.400,00 = 840,00, exactamente la deducción: el límite no recorta nada.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $8,400.00
  assertion result.energy_rehabilitation_deduction = $840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_Over_8400_01:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Quota_Limit_Over_8400_01:
  # u + 0,01 del límite: 10 % de 8.400,01 = 840,001 -> 840,00.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $8,400.01
  assertion result.energy_rehabilitation_deduction = $840.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_General_Rate_1000:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_General_Rate_1000:
  # Regla general del 12 % sin que muerda ningún tope: 1.000,00 x 12 % = 120,00.
  definition result.rehabilitation_expenses equals $1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.energy_rehabilitation_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Zero_Expenses:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Zero_Expenses:
  # $0 se prueba en $0: 0,00 x 12 % = 0,00.
  definition result.rehabilitation_expenses equals $0.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.energy_rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Zero_Cents_0_01:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Zero_Cents_0_01:
  # $0 se prueba en $0,01: 0,01 x 12 % = 0,0012 -> 0,00.
  definition result.rehabilitation_expenses equals $0.01
  definition result.regional_gross_tax equals $10,000.00
  assertion result.energy_rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Negative_Expenses:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Negative_Expenses:
  # Importe negativo literal fuera de dominio: el suelo $0 del ADR 003 §4.1 manda 0,00.
  definition result.rehabilitation_expenses equals -$1,000.00
  definition result.regional_gross_tax equals $10,000.00
  assertion result.energy_rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Zero_Gross_Tax:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Zero_Gross_Tax:
  # Cuota íntegra autonómica $0,00: el 10 % es 0,00 y la deducción queda agotada.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals $0.00
  assertion result.energy_rehabilitation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Energy_Negative_Gross_Tax:
  output result scope Canarias_home_works_deductions.CanariasEnergyRehabilitationDeduction
scope Test_Oracle_Canarias_W2CA07_Energy_Negative_Gross_Tax:
  # Cuota íntegra autonómica negativa (fuera de dominio): el límite se acota en $0 y la deducción es 0,00.
  definition result.rehabilitation_expenses equals $7,000.00
  definition result.regional_gross_tax equals -$5,000.00
  assertion result.energy_rehabilitation_deduction = $0.00
```

## 3. Art. 14 ter — `tasa × min(cantidades; 15.000,00 ÷ cotitulares)`

`applicable_rate = 18 %` si la persona cuya discapacidad genera el derecho tiene `>= 65` años
cumplidos y `14 %` si no; la base máxima es 15.000,00 prorrateada por partes iguales entre los
cotitulares (art. 14 ter.6) y el divisor se blinda con `Integer.max of (n, 1)`.

**Tabla a mano de la base máxima de 15.000 euros, sin prorrateo:**

| Cantidades | 14 % sin tope | 18 % sin tope | ¿Muerde? | Esperado al 14 % | Esperado al 18 % |
| ---: | ---: | ---: | :--- | ---: | ---: |
| `$14,999.99` | 2.099,9986 | — | no (u − 0,01) | `$2,100.00` | — |
| `$15,000.00` | 2.100,0000 | 2.700,0000 | no (u) | `$2,100.00` | `$2,700.00` |
| `$15,000.01` | 2.100,0014 | — | sí, céntimo igual (u + 0,01) | `$2,100.00` | — |
| `$15,000.10` | 2.100,0140 → 2.100,01 | — | sí, céntimo distinto | `$2,100.00` | — |
| `$20,000.00` | — | 3.600,0000 | sí | — | `$2,700.00` |

La fila `$15,000.10` discrimina el tope sobre la base: sin tope daría `2.100,01`.

**Tabla a mano del prorrateo del art. 14 ter.6** (base máxima 15.000,00 ÷ cotitulares):

| Cotitulares | Base máxima | Cantidades | 14 % | 18 % |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 15.000,00 | 15.000,00 | `$2,100.00` | `$2,700.00` |
| 2 | 7.500,00 | 15.000,00 | `$1,050.00` | — |
| 2 | 7.500,00 | 20.000,00 | `$1,050.00` | `$1,350.00` |
| 2 | 7.500,00 | 7.000,00 | `$980.00` | — |
| 3 | 5.000,00 | 15.000,00 | `$700.00` | — |

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Under_14999_99:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Under_14999_99:
  # u - 0,01 de la base máxima del art. 14 ter.5: 14.999,99 x 14 % = 2.099,9986 -> 2.100,00.
  # Contribuyente con discapacidad >= 65 % y 64 años: 14 %, no 18 %.
  definition result.adaptation_expenses equals $14,999.99
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Exact_15000:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Exact_15000:
  # u de la base máxima: 15.000,00 x 14 % = 2.100,00 exactos.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Over_15000_01:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Over_15000_01:
  # u + 0,01: 15.000,01 x 14 % = 2.100,0014 -> 2.100,00; la base se acota en 15.000,00.
  definition result.adaptation_expenses equals $15,000.01
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Maximum_Bites_15000_10:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Base_Maximum_Bites_15000_10:
  # 15.000,10 x 14 % = 2.100,014 -> 2.100,01 sin tope; con la base acotada en 15.000,00 -> 2.100,00.
  definition result.adaptation_expenses equals $15,000.10
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Age_65_Exact_Rate_18:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Age_65_Exact_Rate_18:
  # Frontera de los 65 años (ADR 002): 65 cumplidos ya aplican el 18 %. 15.000,00 x 18 % = 2.700,00.
  # Devengo del período impositivo 2026: |2026-12-31| (art. 12 LIRPF).
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 65
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,700.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Age_64_Rate_14:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Age_64_Rate_14:
  # Un año por debajo de la frontera: 64 años -> 14 %. 15.000,00 x 14 % = 2.100,00.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Age_70_Above_Base:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Age_70_Above_Base:
  # 20.000,00 acotado en 15.000,00, al 18 %: 2.700,00 (sin tope serían 3.600,00).
  definition result.adaptation_expenses equals $20,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 70
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,700.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Level_Between33And65:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Level_Between33And65:
  # «igual o superior al 65%»: el tramo 33-65 % no genera derecho aunque el contribuyente tenga 70 años.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.taxpayer_completed_age equals 70
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Level_None:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Level_None:
  # Sin discapacidad acreditada en ninguna de las dos personas, el art. 14 ter no da derecho a nada.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 70
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Income_35735:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Income_35735:
  # Art. 14 ter.2, frontera de rentas: 35.735,00 cumple («no ... superiores a 35.735 euros»).
  # El descendiente conviviente tiene 30 años -> 14 %: 15.000,00 x 14 % = 2.100,00.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $35,735.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Income_Over_35735_01:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Income_Over_35735_01:
  # u + 0,01: 35.735,01 supera el umbral y el apartado 2 no da derecho a la deducción.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $35,735.01
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Income_Under_35734_99:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Income_Under_35734_99:
  # u - 0,01: 35.734,99 cumple; 15.000,00 x 14 % = 2.100,00.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $35,734.99
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Age_65_Rate_18:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Age_65_Rate_18:
  # Art. 14 ter.2, segundo párrafo: el ascendiente conviviente de 65 años cumplidos sube al 18 %.
  # 15.000,00 x 18 % = 2.700,00, con rentas de 30.000,00 (por debajo del umbral).
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 65
  definition result.cohabiting_disabled_person_non_exempt_income equals $30,000.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,700.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Age_64_Rate_14:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Cohabiting_Age_64_Rate_14:
  # Con 64 años el ascendiente conviviente no sube el porcentaje: 15.000,00 x 14 % = 2.100,00.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 64
  definition result.cohabiting_disabled_person_non_exempt_income equals $30,000.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Own_Path_Not_Bound_By_Cohabiting_Income:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Own_Path_Not_Bound_By_Cohabiting_Income:
  # Cadena de excepciones: el límite de rentas del art. 14 ter.2 grava solo la vía del cónyuge,
  # ascendiente o descendiente. Si el derecho nace del propio contribuyente (art. 14 ter.1), una
  # persona conviviente con 40.000,00 de rentas no lo anula ni lo promociona: sigue el 14 % de sus
  # 64 años -> 15.000,00 x 14 % = 2.100,00 (con el 18 % serían 2.700,00; con 0,00 sería el error opuesto).
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 70
  definition result.cohabiting_disabled_person_non_exempt_income equals $40,000.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Full_Base:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Full_Base:
  # Art. 14 ter.6: base máxima 15.000,00 / 2 = 7.500,00; 15.000,00 de gasto se acota en 7.500,00.
  # 7.500,00 x 14 % = 1.050,00 (el porcentaje no se prorratea).
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $10,000.00
  definition result.taxpayers_sharing_deduction_base equals 2
  assertion result.disability_home_adaptation_deduction = $1,050.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Above_Base:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Above_Base:
  # 20.000,00 de gasto con dos cotitulares: base 7.500,00 -> 1.050,00.
  definition result.adaptation_expenses equals $20,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $10,000.00
  definition result.taxpayers_sharing_deduction_base equals 2
  assertion result.disability_home_adaptation_deduction = $1,050.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Under_Prorated_Base:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Under_Prorated_Base:
  # Por debajo de la base prorrateada no hay tope: 7.000,00 x 14 % = 980,00.
  definition result.adaptation_expenses equals $7,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $10,000.00
  definition result.taxpayers_sharing_deduction_base equals 2
  assertion result.disability_home_adaptation_deduction = $980.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Three:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Three:
  # Tres cotitulares: 15.000,00 / 3 = 5.000,00 de base; 5.000,00 x 14 % = 700,00.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $10,000.00
  definition result.taxpayers_sharing_deduction_base equals 3
  assertion result.disability_home_adaptation_deduction = $700.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Rate_18:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Two_Rate_18:
  # Base prorrateada 7.500,00 con ascendiente de 70 años: 7.500,00 x 18 % = 1.350,00.
  definition result.adaptation_expenses equals $20,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 70
  definition result.cohabiting_disabled_person_non_exempt_income equals $10,000.00
  definition result.taxpayers_sharing_deduction_base equals 2
  assertion result.disability_home_adaptation_deduction = $1,350.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Zero_Guarded:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Sharing_Zero_Guarded:
  # Divisor nulo: 0 cotitulares se blinda con Integer.max of (0, 1) y la base máxima queda en 15.000,00.
  # 15.000,00 x 14 % = 2.100,00, sin división por cero.
  definition result.adaptation_expenses equals $15,000.00
  definition result.taxpayer_disability_level equals None
  definition result.taxpayer_completed_age equals 40
  definition result.cohabiting_disabled_person_level equals AtLeast65
  definition result.cohabiting_disabled_person_completed_age equals 30
  definition result.cohabiting_disabled_person_non_exempt_income equals $10,000.00
  definition result.taxpayers_sharing_deduction_base equals 0
  assertion result.disability_home_adaptation_deduction = $2,100.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Zero_Expenses:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Zero_Expenses:
  # $0 se prueba en $0: la base es 0,00 y la deducción también.
  definition result.adaptation_expenses equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Zero_Cents_0_01:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Zero_Cents_0_01:
  # $0 se prueba en $0,01: 0,01 x 14 % = 0,0014 -> 0,00.
  definition result.adaptation_expenses equals $0.01
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Disability_Negative_Expenses:
  output result scope Canarias_home_works_deductions.CanariasDisabilityHomeAdaptationDeduction
scope Test_Oracle_Canarias_W2CA07_Disability_Negative_Expenses:
  # Importe negativo literal fuera de dominio: el suelo $0 del ADR 003 §4.1 manda 0,00.
  definition result.adaptation_expenses equals -$5,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.taxpayer_completed_age equals 64
  definition result.cohabiting_disabled_person_level equals None
  definition result.cohabiting_disabled_person_completed_age equals 0
  definition result.cohabiting_disabled_person_non_exempt_income equals $0.00
  definition result.taxpayers_sharing_deduction_base equals 1
  assertion result.disability_home_adaptation_deduction = $0.00
```

## 4. Art. 14 quater — tope conjunto del `15 %` sobre la suma, con reparto a prorrata (ADR 006 §4)

`suma = Σ deducciones`; `límite = 0,15 × cuota íntegra autonómica` (con suelo `$0`);
si `suma <= límite` no hay recorte; si no, `factor = límite ÷ suma` en `decimal`, cada importe
aplicado es su producto redondeado una sola vez y el céntimo residual se asigna a la deducción de
mayor importe aplicado (en empate, la del artículo de número menor), de modo que la suma de las
partes sea exactamente el límite.

**Caso de control del ADR 006 §4** (cuota 800,00; art. 6 = 60,00, art. 14 = 10,00, art. 14 bis =
40,00, art. 14 ter = 20,00; suma 130,00):

| Artículo | Importe | × 120/130 | Redondeo | Tras el céntimo |
| :--- | ---: | ---: | ---: | ---: |
| 6 | 60,00 | 55,384615… | 55,38 | **55,39** (mayor importe) |
| 14 | 10,00 | 9,230769… | 9,23 | 9,23 |
| 14 bis | 40,00 | 36,923076… | 36,92 | 36,92 |
| 14 ter | 20,00 | 18,461538… | 18,46 | 18,46 |
| **Suma** | 130,00 | | **119,99** | **120,00** |

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Control_Case_ADR006:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Control_Case_ADR006:
  # Caso de control del ADR 006 §4: límite 15 % x 800,00 = 120,00 sobre una suma de 130,00.
  # Factor 120/130 = 0,9230769230...; los cuatro redondeos suman 119,99 y el céntimo residual
  # va a la mayor (art. 6, 55,38) -> 55,39. Total aplicado 120,00 exactos.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$55.39; $9.23; $36.92; $18.46]
  assertion result.applied_housing_deductions_total = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_No_Cut_Below_Limit:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_No_Cut_Below_Limit:
  # Suma 130,00 < límite 15 % x 1.000,00 = 150,00: las cuatro se aplican íntegras.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_housing_deductions = [$60.00; $10.00; $40.00; $20.00]
  assertion result.applied_housing_deductions_total = $130.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Sum_Exactly_At_Limit:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Sum_Exactly_At_Limit:
  # Frontera «no podrá superar»: suma 120,00 = límite 15 % x 800,00 = 120,00. No hay recorte
  # (factor 1) y el céntimo no se toca.
  definition result.housing_deductions equals [$50.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$50.00; $10.00; $40.00; $20.00]
  assertion result.applied_housing_deductions_total = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Limit_One_Cent_Under:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Limit_One_Cent_Under:
  # u - 0,01 de la cuota: 15 % x 799,99 = 119,9985 -> 120,00, porque el límite es un importe en
  # céntimos; el recorte es el mismo que en el caso de control (130,00 > 120,00) y el céntimo
  # residual vuelve al art. 6.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $799.99
  assertion result.applied_housing_deductions = [$55.39; $9.23; $36.92; $18.46]
  assertion result.applied_housing_deductions_total = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Limit_One_Cent_Over:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Limit_One_Cent_Over:
  # u + 0,01 de la cuota: 15 % x 800,01 = 120,0015 -> 120,00; idéntico resultado.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $800.01
  assertion result.applied_housing_deductions = [$55.39; $9.23; $36.92; $18.46]
  assertion result.applied_housing_deductions_total = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Empty_List:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Empty_List:
  # Lista vacía: no hay deducciones que repartir y el total es 0,00 sin dividir por cero.
  definition result.housing_deductions equals []
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = []
  assertion result.applied_housing_deductions_total = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Singleton_List:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Singleton_List:
  # Lista de un solo elemento: 130,00 x 120/130 = 120,00, exactamente el límite, sin residual.
  definition result.housing_deductions equals [$130.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$120.00]
  assertion result.applied_housing_deductions_total = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Zero_Sum:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Zero_Sum:
  # Divisor nulo: la suma es 0,00, así que no hay factor que calcular y los importes quedan en 0,00.
  definition result.housing_deductions equals [$0.00; $0.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$0.00; $0.00]
  assertion result.applied_housing_deductions_total = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Zero_Gross_Tax:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Zero_Gross_Tax:
  # Cuota íntegra autonómica $0,00: el límite es 0,00 y las cuatro deducciones se anulan.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $0.00
  assertion result.applied_housing_deductions = [$0.00; $0.00; $0.00; $0.00]
  assertion result.applied_housing_deductions_total = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Negative_Gross_Tax:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Negative_Gross_Tax:
  # Cuota íntegra autonómica negativa (fuera de dominio): el límite se acota en $0 y todo queda a 0,00.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals -$800.00
  assertion result.applied_housing_deductions = [$0.00; $0.00; $0.00; $0.00]
  assertion result.applied_housing_deductions_total = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Exact_Apportionment:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Exact_Apportionment:
  # Factor exacto 150,00 / 300,00 = 0,5: las tres quedan en 50,00 y no hay céntimo residual.
  definition result.housing_deductions equals [$100.00; $100.00; $100.00]
  definition result.regional_gross_tax equals $1,000.00
  assertion result.applied_housing_deductions = [$50.00; $50.00; $50.00]
  assertion result.applied_housing_deductions_total = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Tie_Residual_To_Lower_Article:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Tie_Residual_To_Lower_Article:
  # Empate en el mayor importe aplicado: 60,00 x 120/130 = 55,3846 -> 55,38 en el art. 6 y en el
  # art. 14 (los dos empatados); 10,00 -> 9,23. Los redondeos suman 119,99 y el céntimo residual
  # corresponde al artículo de número menor, es decir al primero -> [55,39; 55,38; 9,23].
  definition result.housing_deductions equals [$60.00; $60.00; $10.00]
  definition result.regional_gross_tax equals $800.00
  assertion result.applied_housing_deductions = [$55.39; $55.38; $9.23]
  assertion result.applied_housing_deductions_total = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA07_Cap_Rounding_Over_Limit:
  output result scope Canarias_home_works_deductions.CanariasHousingDeductionsCap
scope Test_Oracle_Canarias_W2CA07_Cap_Rounding_Over_Limit:
  # 15 % x 799,00 = 119,85 sobre una suma de 130,00; factor 119,85/130 = 0,9219230769...
  # 60,00 -> 55,315384 -> 55,32; 10,00 -> 9,219230 -> 9,22; 40,00 -> 36,876923 -> 36,88;
  # 20,00 -> 18,438461 -> 18,44. Los redondeos suman 119,86, un céntimo POR ENCIMA del límite: se
  # retira a la mayor (art. 6, 55,32 -> 55,31) para que la suma sea exactamente 119,85.
  definition result.housing_deductions equals [$60.00; $10.00; $40.00; $20.00]
  definition result.regional_gross_tax equals $799.00
  assertion result.applied_housing_deductions = [$55.31; $9.22; $36.88; $18.44]
  assertion result.applied_housing_deductions_total = $119.85
```

## 5. Clases de entrada del ticket (`edge_classes_strict: true`)

1. **`negative_money`**: §2.12 (`-$1,000.00` de obras), §2.14 (`-$5,000.00` de cuota), §3.24
   (`-$5,000.00` de adecuación) y §4.10 (`-$800.00` de cuota). El valor esperado en los cuatro es
   `$0.00` por el suelo del ADR 003 §4.1.
2. **`zero_divisor`**: `taxpayers_sharing_deduction_base equals 0` en §3.21 (divisor del art. 14
   ter.6, blindado con `Integer.max of (n, 1)`) y suma `$0.00` en §4.8 (divisor del factor de
   prorrata del ADR 006 §4), más cuota `$0.00` en §2.13, §3.15 y §4.9.
3. **`empty_and_singleton_list`**: §4.6 con `[]` y §4.7 con `[$130.00]`. Una lista vacía no debe
   dividir por cero y una de un elemento debe consumir el límite entero si lo supera.
4. **`boundary_dates`**: la interfaz congelada **no recibe ninguna fecha** —la edad llega cumplida en
   `taxpayer_completed_age` (ADR 002)—, así que la clase se documenta con el devengo del período,
   `|2026-12-31|` (art. 12 LIRPF, fin de mes), en §2.1 y §3.5, y con la regla de cómputo de la edad
   que ese devengo dispara: quien cumple años el 29 de febrero de un año bisiesto (`|2024-02-29|`)
   los cumple el 28 de febrero del año de vencimiento (art. 61.3.ª LIRPF, ADR 001). Al no haber
   entrada de fecha, no hay caso ejecutable que la pruebe; queda como duda D-4 del cierre JSON.

## 6. Umbrales cubiertos y su frontera

| Umbral | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| `$7,000.00` (base máxima art. 14 bis.3) | §2.1 | §2.2 | §2.3 |
| `$15,000.00` (base máxima art. 14 ter.5) | §3.1 | §3.2 | §3.3 |
| `$35,735.00` (rentas art. 14 ter.2) | §3.12 | §3.10 | §3.11 |
| `10 %` (límite art. 14 bis.1) | §2.7 | §2.8 | §2.9 |
| `12 %` (tipo art. 14 bis.1) | §2.1, §2.10 | — | — |
| `14 %` (tipo art. 14 ter.1) | §3.1 | — | — |
| `15 %` (límite art. 14 quater) | §4.4 | §4.3 | §4.5 |
| `18 %` (tipo art. 14 ter.1 y 2) | §3.7, §3.13 | — | — |
| `65 años` (art. 14 ter.1 y 2) | §3.6, §3.14 (64) | §3.5, §3.13 (65) | — |
| `65 %` (discapacidad art. 14 ter.1) | §3.8 (`Between33And65`) | §3.2 (`AtLeast65`) | — |

Los porcentajes y las edades no tienen «céntimo» de frontera: su punto exacto es el caso `u`, y el
inmediatamente inferior (`64 años`, tramo `Between33And65`) es su `u − 0,01` conceptual.
