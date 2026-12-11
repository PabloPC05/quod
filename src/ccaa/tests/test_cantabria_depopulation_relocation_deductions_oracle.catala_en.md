> Using Cantabria_depopulation_relocation_deductions

# Tests (Oracle) — W2-CB-14 Deducciones por traslado de residencia y por traslado por razón de estudios a municipios en riesgo de despoblamiento (arts. 2.11.3 y 2.11.4)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2 y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que la implementación o la especificación congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), art. 2.11.3 (líneas 274-287) y art. 2.11.4 (líneas
288-291). La interfaz que se prueba es la `catala-metadata` congelada por el Planner (huella
`37449a8d1883da3ec2b30cc0140cc11266e06e153c2ee54e5932202f9677db55`):

- `CantabriaDepopulationRelocationDeduction`: `moved_to_depopulation_municipality_for_work content
  boolean`, `relocating_contributors content integer`,
  `regional_gross_tax_from_employment_and_business_income content money`,
  `internal deduction_before_limit content money`,
  `output depopulation_relocation_deduction content money`.
- `CantabriaDepopulationStudiesDeduction`: `eligible_studying_children content integer`,
  `prorated_share content decimal`, `internal deduction_amount content decimal`,
  `output depopulation_studies_deduction content money`.

## 0. Texto de los dos preceptos (cita literal)

**Art. 2.11.3:**

```text
11.3 Por los gastos ocasionados al trasladar la residencia habitual a un municipio afectado por riesgo de despoblamiento por motivos laborales por cuenta ajena o por cuenta propia.

El contribuyente podrá deducirse 500 euros en el periodo impositivo en el que se produzca el cambio de residencia y en el siguiente.

El traslado de la residencia habitual desde cualquier punto de España a un municipio afectado por riesgo de despoblamiento debe venir motivado por la realización de una actividad laboral bien por cuenta ajena o bien por cuenta propia.

Para consolidar el derecho a la deducción, es preciso que el contribuyente permanezca en la nueva residencia habitual durante el año en que se produce el traslado y los tres siguientes.

El incumplimiento de cualquiera de los dos requisitos anteriores dará lugar a la aplicación de lo dispuesto en el artículo 59.2.c) del Reglamento del Impuesto sobre la Renta de las Personas Físicas, aprobado por Real Decreto 439/2007, de 30 de marzo, debiendo el contribuyente añadir a la cuota líquida autonómica o complementaria devengada en el ejercicio en que se hayan incumplido los requisitos, la totalidad de las deducciones indebidamente practicadas, más los intereses de demora a que se refiere el artículo 26.6 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

El importe de la deducción no podrá exceder de la parte autonómica de la cuota íntegra procedente de los rendimientos del trabajo y de actividades económicas del ejercicio en que resulte aplicable la deducción.

Particularidades en caso de tributación conjunta. En el supuesto de tributación conjunta, la deducción de 500 euros se aplicará, en cada uno de los periodos impositivos en que sea aplicable la deducción, por cada uno de los contribuyentes que traslade su residencia en los términos anteriormente contemplados, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas que corresponda a los contribuyentes que generen derecho a la aplicación de la deducción.
```

**Art. 2.11.4:**

```text
11.4 Por gastos de traslado por razón de estudios en municipios afectados por riesgo de despoblamiento.

El contribuyente con residencia habitual en municipios afectados por riesgo de despoblamiento podrá deducirse 200 euros por cada hijo estudiante menor de 25 años, que no tenga rentas anuales iguales o superiores a 8.000 euros, que curse estudios de bachillerato, formación profesional o enseñanzas universitarias fuera del municipio. En el caso de tributación individual esta deducción se prorrateará por mitad a cada progenitor.
```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Operador / cálculo | Fuente |
| :--- | :--- | :--- |
| «El contribuyente podrá deducirse 500 euros … por cada uno de los contribuyentes que traslade su residencia» (art. 2.11.3) | `500,00 × relocating_contributors` por período | lectura literal de la cuantía fija y de su repetición «por cada uno» |
| «en el periodo impositivo en el que se produzca el cambio de residencia y en el siguiente» (art. 2.11.3) | el `boolean` de la entrada dice si el período es uno de los dos que devengan; el scope calcula **un** período | la interfaz congelada no tiene entrada de período ni de año de traslado |
| «El importe de la deducción no podrá exceder de la parte autonómica de la cuota íntegra procedente de los rendimientos del trabajo y de actividades económicas» (art. 2.11.3) | `Money.min of deducción, (cuota)` en `money`, comparación exacta al céntimo | ADR 003 §3.b («los topes se expresan con `Money.min`/`Money.max` sobre `money`») |
| «con el límite de la parte autonómica … que corresponda a los contribuyentes que generen derecho» + Manual 2025 («límite … único para la declaración en su conjunto … se aplicará al importe total de la deducción (1.000 euros)») | un solo tope sobre el total, **no** un tope por contribuyente | spec congelada §`regional_gross_tax_…`; caso §7 de este fichero |
| «200 euros por cada hijo estudiante menor de 25 años» (art. 2.11.4) | `200,00 × eligible_studying_children` | lectura literal de la cuantía por hijo |
| «menor de 25 años» (art. 2.11.4) | `completed_age < 25`: el hijo de 25 años cumplidos no computa | ADR 003 §1.1, fila «menor de N años», y ADR 002 (años cumplidos) |
| «que no tenga rentas anuales iguales o superiores a 8.000 euros» (art. 2.11.4) | el requisito de exclusión es `rentas >= 8.000,00`; entra el hijo con rentas `< 8.000,00`, de modo que 8.000,00 exactos quedan fuera | ADR 003 §1.1, fila «igual o superior a U» |
| «esta deducción se prorrateará por mitad a cada progenitor» (art. 2.11.4) | `importe × prorated_share`, fracción acotada en `[0, 1]`; en individual el llamador entrega `0,5` | ADR 003 §3.e.2 y §4.1 |
| Redondeo del art. 2.11.4 | la cadena `200,00 × hijos × fracción` se arrastra en `decimal` y se convierte a `money` **una sola vez**, al céntimo más próximo y mitad al alza | ADR 003 §3.c.1, §3.d y §3.e.1 |
| Suelo de las dos deducciones | toda deducción se acota en `$0`, y el suelo se aplica a **cada sumando** por separado | ADR 003 §4.1 (regla de las deducciones de la Oleada 2) |

### 1.1 Lo que este ticket no tiene

1. **No hay escala.** Ninguno de los dos preceptos trae tramos, tipos ni columna «cuota íntegra»: la
   cuota que limita el art. 2.11.3 llega como `money` ya calculada por la escala autonómica de
   Cantabria (Oleada 1 / otro ticket). La comprobación de la columna «cuota íntegra» del cuadro del
   BOE (ADR 003 §1.2) **no se aplica aquí**; en su lugar se comprueban las fronteras del tope con la
   cuota, el céntimo a céntimo.
2. **No hay `label` ni `exception`.** La `catala-metadata` congelada no publica ninguno, así que no
   hay cadena de excepciones que probar dentro de los dos scopes. Las dos causas de pérdida del
   derecho del art. 2.11.3 (no permanecer cuatro años, o que el traslado no sea laboral) no son
   supuestos del cálculo: el `boolean` de la entrada dice si el contribuyente cumple, y la
   regularización con intereses de demora es un acto de gestión, no un importe de la cuota.
3. **No hay fechas ni entradas de edad o de renta por hijo.** El art. 2.11.4 compara la edad
   (`< 25` años) y las rentas del hijo (`< 8.000,00`), pero la interfaz congelada no recibe ni fechas
   ni rentas: recibe `eligible_studying_children`, el contador **ya filtrado** por el llamador, como
   declara la spec. Las fronteras de esos dos umbrales se documentan aquí en §8 fijando el contador
   que corresponde a cada lado del umbral, y la falta de una entrada observable se registra como duda
   en `docs/ticket_reports/W2-CB-14__oracle.json` (la clase `boundary_dates` del backlog no tiene
   ninguna entrada de fecha sobre la que ejercerse).
4. **Las entradas `relocating_contributors` y `eligible_studying_children` son contadores.** El
   suelo `$0` de ADR 003 §4.1 se prueba con contadores negativos (clase `negative_money`), y la
   cuota íntegra negativa se prueba como importe negativo literal.

## 2. Aritmética a mano

### 2.1 Art. 2.11.3 — 500 euros por contribuyente y tope en la cuota

| Caso | Traslado laboral | Contribuyentes | Importe `500 × n` | Cuota límite | `Money.min` | Deducción |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| §4.1 | sí | 0 | `0` | 10.000,00 | `0` | `0,00` |
| §4.2 | sí | 1 | `500` | 10.000,00 | `500` | `500,00` |
| §4.3 | sí | 2 | `1.000` | 10.000,00 | `1.000` | `1.000,00` |
| §4.4 | sí | 3 | `1.500` | 10.000,00 | `1.500` | `1.500,00` |
| §5.1 | no | 1 | `0` | 10.000,00 | `0` | `0,00` |
| §5.2 | no | 2 | `0` | 10.000,00 | `0` | `0,00` |
| §6.1 | sí | 1 | `500` | 0,00 | `min(500, 0)` | `0,00` |
| §6.2 | sí | 1 | `500` | 0,01 | `min(500, 0,01)` | `0,01` |
| §6.3 | sí | 1 | `500` | 499,99 | `min(500, 499,99)` | `499,99` |
| §6.4 | sí | 1 | `500` | 500,00 | `min(500, 500)` | `500,00` |
| §6.5 | sí | 1 | `500` | 500,01 | `min(500, 500,01)` | `500,00` |
| §6.6 | sí | 1 | `500` | 1.000,00 | `min(500, 1.000)` | `500,00` |
| §7.1 | sí | 2 | `1.000` | 999,99 | `min(1.000, 999,99)` | `999,99` |
| §7.2 | sí | 2 | `1.000` | 1.000,00 | `min(1.000, 1.000)` | `1.000,00` |
| §7.3 | sí | 2 | `1.000` | 1.000,01 | `min(1.000, 1.000,01)` | `1.000,00` |
| §7.4 | sí | 2 | `1.000` | 500,00 | `min(1.000, 500)` | `500,00` |
| §8.1 | sí | −1 | `−500` acotado en `$0` | 10.000,00 | `min(0, 10.000)` | `0,00` |
| §8.2 | sí | −2 | `−1.000` acotado en `$0` | 10.000,00 | `min(0, 10.000)` | `0,00` |
| §8.3 | sí | 1 | `500` | −100,00 | `min(500, −100)` = `−100` acotado en `$0` | `0,00` |
| §8.4 | sí | 1 | `500` | −0,01 | `min(500, −0,01)` acotado en `$0` | `0,00` |

El caso que discrimina la lectura del párrafo final del art. 2.11.3 es **§7.4**: con dos
contribuyentes que trasladan la residencia y una cuota íntegra de 500,00 euros, el tope es **único
sobre el total** (el Manual 2025 lo cifra en 1.000 euros para el importe total de la deducción), de
modo que la deducción es `min(1.000, 500) = 500,00`. Un modelo que aplicara el tope contribuyente a
contribuyente daría `min(500, 500) + min(500, 500) = 1.000,00` y se pasaría de la cuota.

### 2.2 Art. 2.11.4 — 200 euros por hijo, prorrateo y redondeo único

| Caso | Hijos | Fracción | Producto exacto en `decimal` | Deducción |
| :--- | ---: | ---: | ---: | ---: |
| §9.1 | 0 | 1,0 | `200 × 0 = 0` | `0,00` |
| §9.2 | 1 | 1,0 | `200 × 1 = 200` | `200,00` |
| §9.3 | 2 | 1,0 | `200 × 2 = 400` | `400,00` |
| §9.4 | 3 | 1,0 | `200 × 3 = 600` | `600,00` |
| §9.5 | 5 | 1,0 | `200 × 5 = 1.000` | `1.000,00` |
| §10.1 | 1 | 0,5 | `200 × 0,5 = 100` | `100,00` |
| §10.2 | 2 | 0,5 | `400 × 0,5 = 200` | `200,00` |
| §10.3 | 3 | 0,5 | `600 × 0,5 = 300` | `300,00` |
| §10.4 | 4 | 0,5 | `800 × 0,5 = 400` | `400,00` |
| §11.1 | 1 | 0,0 | `200 × 0 = 0` | `0,00` |
| §11.2 | 1 | −0,01 → acotada a 0 | `200 × 0 = 0` | `0,00` |
| §11.3 | 2 | −0,5 → acotada a 0 | `400 × 0 = 0` | `0,00` |
| §11.4 | 2 | 1,5 → acotada a 1 | `400 × 1 = 400` | `400,00` |
| §11.5 | 3 | 2,0 → acotada a 1 | `600 × 1 = 600` | `600,00` |
| §12.1 | 1 | 0,333333 | `66,6666` | `66,67` |
| §12.2 | 2 | 0,333333 | `133,3332` | `133,33` |
| §12.3 | 3 | 0,333333 | `199,9998` | `200,00` |
| §12.4 | 1 | 0,333335 | `66,667` | `66,67` |
| §12.5 | 1 | 0,500025 | `100,005` | `100,01` |
| §12.6 | 1 | 0,000025 | `0,005` | `0,01` |
| §12.7 | 1 | 0,001 | `0,2` | `0,20` |
| §13.1 | −1 | 1,0 | `−200` acotado en `$0` | `0,00` |
| §13.2 | −1 | 0,5 | `−100` acotado en `$0` | `0,00` |
| §13.3 | −2 | 1,0 | `−400` acotado en `$0` | `0,00` |

Los cuatro casos que discriminan el cálculo son §11.4, §12.3, §12.5 y §12.6:

- **§11.4** fija el acotado de la fracción en `[0, 1]` (ADR 003 §3.e.2): con `prorated_share = 1,5`
  y dos hijos, multiplicar sin acotar daría `600,00`, que excede el «200 euros por cada hijo».
- **§12.3** fija el **redondeo único** sobre la cadena completa: `200 × 3 = 600` y
  `600 × 0,333333 = 199,9998 → 200,00`. Redondeando hijo a hijo saldría `66,67 + 66,67 + 66,67 =
  200,01`, que es el resultado que el ADR 003 §3.c.1 y §3.d prohíben.
- **§12.5** fija el lado del empate al medio céntimo: `200 × 0,500025 = 100,005 → 100,01` (mitad al
  alza). Truncar daría `100,00`.
- **§12.6** fija el mismo empate por abajo del céntimo: `200 × 0,000025 = 0,005 → 0,01`. Un `money`
  que redondeara en cada paso, o un truncamiento, dejaría `0,00`.

## 3. Notas de cierre

- **Clase `negative_money`:** importes negativos literales en las dos direcciones del art. 2.11.3
  (cuota íntegra negativa, §8.3 y §8.4) y contadores negativos en los dos scopes (§8.1, §8.2,
  §13.1 a §13.3), todos acotados en `$0` por ADR 003 §4.1.
- **Clase `boundary_dates`:** el scope no recibe ninguna fecha; el umbral de edad del art. 2.11.4 se
  documenta en §8 por el contador del llamador y la carencia se escala como duda.
- **Umbral `$8.000,00`:** §8.3 lo fija en `7.999,99` (entra), `8.000,00` (no entra) y `8.000,01` (no
  entra). **Umbral `25 años`:** §8.1 y §8.2 lo fijan en 24 años cumplidos (entra) y 25 cumplidos (no
  entra); en años cumplidos no existe el `u-0,01` de un importe, el escalón es `69 → 70` en días.

## 4. Art. 2.11.3 — cuantía por contribuyente que traslada su residencia

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_No_Contributor:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_No_Contributor:
  # Art. 2.11.3: sin contribuyente que traslade su residencia no hay «por cada uno» que retribuir.
  # Cálculo: 500 × 0 = 0,00; min(0, 10.000,00) = 0,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 0
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_One_Contributor:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_One_Contributor:
  # Art. 2.11.3: «El contribuyente podrá deducirse 500 euros», con cuota íntegra holgada.
  # Cálculo: 500 × 1 = 500,00; min(500,00, 10.000,00) = 500,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Two_Contributors:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Two_Contributors:
  # Art. 2.11.3, párrafo final: «se aplicará ... por cada uno de los contribuyentes que traslade su
  # residencia»; en tributación conjunta son los dos cónyuges.
  # Cálculo: 500 × 2 = 1.000,00; min(1.000,00, 10.000,00) = 1.000,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Three_Contributors:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Three_Contributors:
  # Art. 2.11.3: la cuantía es por contribuyente y no tiene tope por número de personas; el
  # «hasta 1.000 euros» del Manual es la conjunta de dos cónyuges, no un techo de la norma.
  # Cálculo: 500 × 3 = 1.500,00; min(1.500,00, 10.000,00) = 1.500,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 3
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $1,500.00
```

## 5. Art. 2.11.3 — el traslado debe venir motivado por una actividad laboral

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Not_For_Work_One_Contributor:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Not_For_Work_One_Contributor:
  # Art. 2.11.3, párrafo tercero: «El traslado ... debe venir motivado por la realización de una
  # actividad laboral bien por cuenta ajena o bien por cuenta propia». Sin ese motivo no hay
  # deducción, aunque haya traslado y cuota íntegra de sobra.
  # Cálculo: 0 contribuyentes con derecho × 500 = 0,00.
  definition result.moved_to_depopulation_municipality_for_work equals false
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Not_For_Work_Two_Contributors:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Not_For_Work_Two_Contributors:
  # Art. 2.11.3, párrafo tercero: el requisito se predica del traslado y, por tanto, de los dos
  # contribuyentes de la conjunta; ninguno de los dos genera el derecho.
  # Cálculo: 0,00; el tope de la cuota no puede elevar un importe nulo.
  definition result.moved_to_depopulation_municipality_for_work equals false
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```

## 6. Art. 2.11.3 — frontera del tope en la cuota íntegra (un contribuyente, importe 500,00)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Zero_Cuota:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Zero_Cuota:
  # Art. 2.11.3: «El importe de la deducción no podrá exceder de la parte autonómica de la cuota
  # íntegra procedente de los rendimientos del trabajo y de actividades económicas». Frontera
  # inferior del importe: cuota 0,00.
  # Cálculo: min(500,00, 0,00) = 0,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.00
  assertion result.depopulation_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_One_Cent:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_One_Cent:
  # Art. 2.11.3: con cuota íntegra de un céntimo, el tope deja pasar exactamente ese céntimo.
  # Cálculo: min(500,00, 0,01) = 0,01.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.01
  assertion result.depopulation_relocation_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Below_Amount:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Below_Amount:
  # Art. 2.11.3: «u − 0,01» del importe de 500 euros; la cuota recorta la deducción al céntimo.
  # Cálculo: min(500,00, 499,99) = 499,99.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $499.99
  assertion result.depopulation_relocation_deduction = $499.99
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Equal_Amount:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Equal_Amount:
  # Art. 2.11.3: «u» exacto del importe de 500 euros; el tope no recorta ni un céntimo, porque la
  # deducción «no podrá exceder» de la cuota y 500,00 no la excede (ADR 003 §3.b, comparación exacta
  # en `money`).
  # Cálculo: min(500,00, 500,00) = 500,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $500.00
  assertion result.depopulation_relocation_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Above_Amount:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Above_Amount:
  # Art. 2.11.3: «u + 0,01» del importe de 500 euros; la deducción se queda en su cuantía legal y no
  # se aprovecha del exceso de cuota.
  # Cálculo: min(500,00, 500,01) = 500,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $500.01
  assertion result.depopulation_relocation_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Double_Amount:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Limit_Double_Amount:
  # Art. 2.11.3: el tope es un máximo, no una fórmula: una cuota íntegra del doble del importe no
  # duplica la deducción.
  # Cálculo: min(500,00, 1.000,00) = 500,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $1,000.00
  assertion result.depopulation_relocation_deduction = $500.00
```

## 7. Art. 2.11.3 — el tope es único sobre el total de la conjunta (dos contribuyentes, importe 1.000,00)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Below_Total:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Below_Total:
  # Art. 2.11.3, párrafo final: el límite es la parte autonómica de la cuota «que corresponda a los
  # contribuyentes que generen derecho», y el Manual 2025 lo declara «único para la declaración en
  # su conjunto ... se aplicará al importe total de la deducción (1.000 euros)».
  # Cálculo: min(1.000,00, 999,99) = 999,99.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $999.99
  assertion result.depopulation_relocation_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Equal_Total:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Equal_Total:
  # Art. 2.11.3, párrafo final: el tope cierra exactamente en el importe total de la conjunta.
  # Cálculo: min(1.000,00, 1.000,00) = 1.000,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $1,000.00
  assertion result.depopulation_relocation_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Above_Total:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Above_Total:
  # Art. 2.11.3, párrafo final: con cuota de sobra la deducción no pasa del importe total legal.
  # Cálculo: min(1.000,00, 1.000,01) = 1.000,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $1,000.01
  assertion result.depopulation_relocation_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Half_Total:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Joint_Limit_Half_Total:
  # Art. 2.11.3, párrafo final + Manual 2025: con dos contribuyentes y una cuota íntegra de 500,00
  # euros, el tope se aplica UNA vez al total de la deducción (1.000,00), no una vez por
  # contribuyente. Aplicarlo por contribuyente daría min(500, 500) + min(500, 500) = 1.000,00 y
  # excedería la cuota.
  # Cálculo: min(1.000,00, 500,00) = 500,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $500.00
  assertion result.depopulation_relocation_deduction = $500.00
```

## 8. Art. 2.11.3 — entradas fuera del dominio económico (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Contributors_One:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Contributors_One:
  # ADR 003 §4.1 (regla de las deducciones): una entrada fuera de dominio que produzca un importe
  # negativo deja la deducción en `$0`; el suelo se aplica al sumando antes del tope.
  # Cálculo: 500 × (−1) = −500,00 → max($0, −500,00) = 0,00; min(0,00, 10.000,00) = 0,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals -1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Contributors_Two:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Contributors_Two:
  # ADR 003 §4.1: el suelo no depende del tamaño del negativo.
  # Cálculo: 500 × (−2) = −1.000,00 → 0,00; min(0,00, 10.000,00) = 0,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals -2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  assertion result.depopulation_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Cuota:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Cuota:
  # Art. 2.11.3 + ADR 003 §4.1: una cuota íntegra límite negativa es una entrada fuera de dominio y
  # no puede convertir la deducción en un importe negativo que engrose la cuota.
  # Cálculo: min(500,00, −100,00) = −100,00 → max($0, −100,00) = 0,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals -$100.00
  assertion result.depopulation_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Cuota_One_Cent:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationRelocationDeduction
scope Test_Oracle_Cantabria_W2CB14_Relocation_Negative_Cuota_One_Cent:
  # Art. 2.11.3 + ADR 003 §4.1: la frontera del importe negativo, en un céntimo por debajo de cero.
  # Cálculo: min(500,00, −0,01) = −0,01 → 0,00.
  definition result.moved_to_depopulation_municipality_for_work equals true
  definition result.relocating_contributors equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals -$0.01
  assertion result.depopulation_relocation_deduction = $0.00
```

## 9. Art. 2.11.4 — 200 euros por hijo estudiante que cumple los requisitos

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_No_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_No_Children:
  # Art. 2.11.4: sin hijo que cumpla los requisitos no hay «por cada hijo» que retribuir; lista
  # vacía de hijos elegibles.
  # Cálculo: 200 × 0 × 1 = 0,00.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_One_Child:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_One_Child:
  # Art. 2.11.4: «podrá deducirse 200 euros por cada hijo estudiante»; un solo hijo elegible, en
  # tributación conjunta (la fracción de reparto es 1).
  # Cálculo: 200 × 1 × 1 = 200,00.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Two_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Two_Children:
  # Art. 2.11.4: la cuantía es por cada hijo, sin tope por número de hijos y sin escala.
  # Cálculo: 200 × 2 × 1 = 400,00.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Three_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Three_Children:
  # Art. 2.11.4: tres hijos elegibles.
  # Cálculo: 200 × 3 × 1 = 600,00.
  definition result.eligible_studying_children equals 3
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Five_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Five_Children:
  # Art. 2.11.4: cinco hijos elegibles; la cuantía crece linealmente con el contador.
  # Cálculo: 200 × 5 × 1 = 1.000,00.
  definition result.eligible_studying_children equals 5
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $1,000.00
```

## 10. Art. 2.11.4 — el prorrateo por mitad de la declaración individual

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_One_Child:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_One_Child:
  # Art. 2.11.4: «En el caso de tributación individual esta deducción se prorrateará por mitad a
  # cada progenitor», es decir, la fracción 0,5.
  # Cálculo: 200 × 1 × 0,5 = 100,00.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.5
  assertion result.depopulation_studies_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_Two_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_Two_Children:
  # Art. 2.11.4: el prorrateo se aplica al importe total, no hijo a hijo (aquí da lo mismo porque la
  # mitad es exacta en céntimos).
  # Cálculo: 400 × 0,5 = 200,00.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals 0.5
  assertion result.depopulation_studies_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_Three_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_Three_Children:
  # Art. 2.11.4: tres hijos en declaración individual.
  # Cálculo: 600 × 0,5 = 300,00.
  definition result.eligible_studying_children equals 3
  definition result.prorated_share equals 0.5
  assertion result.depopulation_studies_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_Four_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Individual_Four_Children:
  # Art. 2.11.4: cuatro hijos en declaración individual.
  # Cálculo: 800 × 0,5 = 400,00.
  definition result.eligible_studying_children equals 4
  definition result.prorated_share equals 0.5
  assertion result.depopulation_studies_deduction = $400.00
```

## 11. Art. 2.11.4 — acotado de la fracción en `[0, 1]` (ADR 003 §3.e.2)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Zero:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Zero:
  # Art. 2.11.4 + ADR 003 §3.e.2: la frontera inferior del prorrateo es la fracción nula, que deja
  # la deducción en cero sin ser un importe negativo.
  # Cálculo: 200 × 1 × 0 = 0,00.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.0
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Negative_One_Cent:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Negative_One_Cent:
  # ADR 003 §3.e.2: la fracción se acota en [0, 1]; una fracción de −0,01 vale 0 y no resta nada.
  # Cálculo: 200 × 1 × max(0, −0,01) = 200 × 0 = 0,00.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals -0.01
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Negative_Half:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Negative_Half:
  # ADR 003 §3.e.2 y §4.1: una fracción negativa acotada en 0 no puede producir una deducción
  # negativa que engrose la cuota, y no invierte el signo del importe de los dos hijos.
  # Cálculo: 400 × max(0, −0,5) = 0,00.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals -0.5
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Above_One:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Above_One:
  # ADR 003 §3.e.2: la fracción se acota en 1; con dos hijos, multiplicar sin acotar daría 600,00 y
  # excedería el «200 euros por cada hijo» del art. 2.11.4.
  # Cálculo: 400 × min(1, 1,5) = 400 × 1 = 400,00.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals 1.5
  assertion result.depopulation_studies_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Two:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Share_Two:
  # ADR 003 §3.e.2: el acotado no depende del exceso; una fracción de 2 vale 1.
  # Cálculo: 600 × min(1, 2,0) = 600,00 (y no 1.200,00).
  definition result.eligible_studying_children equals 3
  definition result.prorated_share equals 2.0
  assertion result.depopulation_studies_deduction = $600.00
```

## 12. Art. 2.11.4 — redondeo único al céntimo (ADR 003 §3.c.1 y §3.d)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_One_Child:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_One_Child:
  # ADR 003 §3.d: se redondea al céntimo más próximo y mitad al alza, una sola vez.
  # Cálculo: 200 × 1 × 0,333333 = 66,6666 → 66,67.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.333333
  assertion result.depopulation_studies_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Two_Children:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Two_Children:
  # ADR 003 §3.d: el redondeo final no depende de que la fracción termine en céntimos.
  # Cálculo: 400 × 0,333333 = 133,3332 → 133,33.
  definition result.eligible_studying_children equals 2
  definition result.prorated_share equals 0.333333
  assertion result.depopulation_studies_deduction = $133.33
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Three_Children_Single_Conversion:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Three_Children_Single_Conversion:
  # ADR 003 §3.c.1: la cadena `200 × hijos × fracción` se arrastra en decimal y se convierte a
  # `money` una sola vez. Redondear hijo a hijo daría 66,67 + 66,67 + 66,67 = 200,01.
  # Cálculo: 600 × 0,333333 = 199,9998 → 200,00.
  definition result.eligible_studying_children equals 3
  definition result.prorated_share equals 0.333333
  assertion result.depopulation_studies_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Above_Half_Cent:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Above_Half_Cent:
  # ADR 003 §3.d: por encima del medio céntimo se sube al céntimo siguiente.
  # Cálculo: 200 × 0,333335 = 66,667 → 66,67.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.333335
  assertion result.depopulation_studies_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Half_Cent_Up:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Half_Cent_Up:
  # ADR 003 §3.d: empate exacto al medio céntimo, mitad al alza. Truncar daría 100,00 (ADR 003
  # §3.e.1: se redondea, no se trunca, fuera del art. 80.2 LIRPF).
  # Cálculo: 200 × 0,500025 = 100,005 → 100,01.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.500025
  assertion result.depopulation_studies_deduction = $100.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Half_Cent_Up_From_Zero:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_Half_Cent_Up_From_Zero:
  # ADR 003 §3.d: el empate al medio céntimo por debajo del primer céntimo también sube; un
  # truncamiento dejaría 0,00 y un `money` que redondeara por pasos podría perder el céntimo.
  # Cálculo: 200 × 0,000025 = 0,005 → 0,01.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.000025
  assertion result.depopulation_studies_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_One_Thousandth:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Rounding_One_Thousandth:
  # ADR 003 §3.d: caso de redondeo no ambiguo que fija las unidades (euros con dos decimales).
  # Cálculo: 200 × 0,001 = 0,2 → 0,20.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 0.001
  assertion result.depopulation_studies_deduction = $0.20
```

## 13. Art. 2.11.4 — contadores fuera de dominio (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Negative_Children_Joint:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Negative_Children_Joint:
  # ADR 003 §4.1: un contador negativo da un sumando negativo que se acota en `$0`; no puede restar
  # de la cuota autonómica.
  # Cálculo: 200 × (−1) × 1 = −200,00 → max($0, −200,00) = 0,00.
  definition result.eligible_studying_children equals -1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Negative_Children_Individual:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Negative_Children_Individual:
  # ADR 003 §4.1: el suelo se aplica al sumando y después el prorrateo, de modo que el importe sigue
  # siendo 0,00 y no un negativo a la mitad.
  # Cálculo: 200 × (−1) × 0,5 = −100,00 → max($0, −100,00) = 0,00.
  definition result.eligible_studying_children equals -1
  definition result.prorated_share equals 0.5
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Negative_Children_Two:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Negative_Children_Two:
  # ADR 003 §4.1: el suelo no depende del tamaño del negativo.
  # Cálculo: 200 × (−2) × 1 = −400,00 → 0,00.
  definition result.eligible_studying_children equals -2
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```

## 14. Art. 2.11.4 — fronteras de los umbrales del llamador (`8.000,00` euros y `25` años)

La interfaz congelada no recibe la edad ni las rentas del hijo: recibe el contador ya filtrado. Los
casos de esta sección fijan, por tanto, el efecto del umbral en el contador —lo que el llamador debe
entregar a cada lado— y no una comparación dentro del scope. Las dos fronteras del `$8.000,00` y las
de los 25 años quedan así documentadas al céntimo y al año, en el único lugar donde la interfaz
congelada las hace visibles.

| Caso | Hijo | ¿Cumple `< 8.000,00` de rentas? | ¿Cumple `< 25` años? | Contador | Deducción |
| :--- | :--- | :--- | :--- | ---: | ---: |
| §14.1 | rentas 7.999,99 · 24 años cumplidos | sí | sí | 1 | `200,00` |
| §14.2 | rentas 8.000,00 · 24 años cumplidos | no (`>= 8.000,00`) | sí | 0 | `0,00` |
| §14.3 | rentas 8.000,01 · 24 años cumplidos | no | sí | 0 | `0,00` |
| §14.4 | rentas 7.999,99 · 25 años cumplidos | sí | no (25 no es «menor de 25») | 0 | `0,00` |
| §14.5 | un hijo elegible y otro de 25 años | — | — | 1 | `200,00` |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Income_Below_Eight_Thousand:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Income_Below_Eight_Thousand:
  # Art. 2.11.4: «que no tenga rentas anuales iguales o superiores a 8.000 euros». «u − 0,01» del
  # umbral de rentas: 7.999,99 entra, y el llamador entrega un hijo elegible.
  # Cálculo: 200 × 1 × 1 = 200,00.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Income_Exactly_Eight_Thousand:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Income_Exactly_Eight_Thousand:
  # Art. 2.11.4: «iguales o superiores a 8.000 euros» excluye el importe exacto (ADR 003 §1.1,
  # fila «igual o superior a U» → `>= U` como causa de exclusión); «u» del umbral queda fuera y el
  # contador del llamador llega a 0.
  # Cálculo: 200 × 0 × 1 = 0,00.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Income_Above_Eight_Thousand:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Income_Above_Eight_Thousand:
  # Art. 2.11.4: «u + 0,01» del umbral de rentas: 8.000,01 sigue excluido y el contador llega a 0.
  # Cálculo: 200 × 0 × 1 = 0,00.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Age_Twenty_Five_Excluded:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Age_Twenty_Five_Excluded:
  # Art. 2.11.4 + ADR 003 §1.1 («menor de N años» = `completed_age < 25`, ADR 002 para el cómputo
  # por años cumplidos): el hijo de 25 años cumplidos no es «menor de 25» y el contador del llamador
  # llega a 0, aunque sus rentas estén por debajo de 8.000 euros.
  # Cálculo: 200 × 0 × 1 = 0,00.
  definition result.eligible_studying_children equals 0
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_Age_Twenty_Four_Included:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_Age_Twenty_Four_Included:
  # Art. 2.11.4 + ADR 003 §1.1: «u − 1 año» del umbral de edad, con un hijo de 24 años cumplidos que
  # cursa estudios fuera del municipio y está por debajo de las rentas del umbral.
  # Cálculo: 200 × 1 × 1 = 200,00.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB14_Studies_One_Eligible_One_Twenty_Five:
  output result scope Cantabria_depopulation_relocation_deductions.CantabriaDepopulationStudiesDeduction
scope Test_Oracle_Cantabria_W2CB14_Studies_One_Eligible_One_Twenty_Five:
  # Art. 2.11.4: el umbral de edad se aplica hijo a hijo; con un hijo de 24 años y otro de 25, el
  # contador del llamador es 1 y la deducción se calcula sobre ese único hijo.
  # Cálculo: 200 × 1 × 1 = 200,00.
  definition result.eligible_studying_children equals 1
  definition result.prorated_share equals 1.0
  assertion result.depopulation_studies_deduction = $200.00
```
