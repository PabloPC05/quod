> Using Canarias_relocation_and_unemployment_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-16 Deducción por traslado de residencia entre islas (art. 8) y por contribuyentes desempleados (art. 16 bis)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), artículo 8 (líneas 293-309) y artículo 16 bis (líneas
681-699). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/canarias.json`, con huella
`3646fe7976d1f6afacbc1378e5387147ad69bb2fcbb41c7fff8991b43dc2cb4e`.

## 0. Texto de los dos artículos (cita literal)

###### Artículo 8. Deducción por traslado de residencia.

1\. Los contribuyentes que trasladen su residencia habitual desde la isla en la que esta figurare a cualquiera de las demás islas del archipiélago para realizar una actividad laboral por cuenta ajena o una actividad económica, siempre que permanezcan en la isla de destino durante el año en el que se produzca el traslado y los tres siguientes, podrán practicar una deducción de 300 euros en la cuota íntegra autonómica en el periodo impositivo en el que se produzca el cambio de residencia y en el siguiente, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas en cada uno de los dos ejercicios en que sea aplicable la deducción.

2\. En el supuesto de tributación conjunta, la deducción de 300 euros se aplicará, en cada uno de los dos periodos impositivos en los que sea aplicable la deducción, a cada uno de los contribuyentes que traslade su residencia en los términos previstos en el apartado anterior, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas que corresponda a las personas contribuyentes que generen derecho a la aplicación de la deducción.

3\. El incumplimiento de las condiciones de la deducción regulada en el apartado anterior dará lugar a la integración de las cantidades deducidas en la cuota íntegra autonómica del ejercicio en el que se produce el incumplimiento, con los correspondientes intereses de demora.

4\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; y en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

###### Artículo 16 bis. Deducción por contribuyentes desempleados.

Los contribuyentes que perciban prestaciones por desempleo podrán deducir la cantidad de 120 euros siempre que concurran todos los siguientes requisitos:

– Estar en situación legal de desempleo durante más de seis meses del periodo impositivo.

– La suma de los rendimientos íntegros del trabajo ha de ser superior a 15.876 euros e igual o inferior a 22.000 euros, tanto en tributación individual como en tributación conjunta.

– La suma de la base imponible general y del ahorro, excluida la parte correspondiente a los rendimientos del trabajo, no podrá superar la cantidad de 1.600 euros.

## 1. Convenciones con las que se fijan los valores esperados

1. **Un solo redondeo por magnitud legal** (ADR 003 §3.c.1 y §3.d). Los dos artículos son
   «importe fijo × contribuyentes con derecho, acotado por un tope»: el producto se compone en
   `decimal` y se convierte a `money` una sola vez. Todos los casos están elegidos para que las
   operaciones intermedias sean exactas al céntimo (300,00 y 120,00 por contribuyente; los topes y
   los umbrales se comparan, no se prorratean), así que aquí no hay discriminador de redondeo: no
   existe ninguna división en ninguno de los dos *scopes*.
2. **Art. 8.1: la cuantía es por contribuyente y el tope es de cuota.** «podrán practicar una
   deducción de 300 euros […] con el límite de la parte autonómica de la cuota íntegra procedente de
   rendimientos del trabajo y de actividades económicas». El orden es `min(300,00 × n; tope)`: el
   tope no multiplica la base (no hay base) ni se reparte entre los contribuyentes; el art. 8.2 dice
   que en conjunta la deducción se aplica «a cada uno» y que el límite es el que «corresponda a las
   personas contribuyentes que generen derecho», es decir, un único importe agregado, que es el que
   el *scope* recibe en `regional_gross_tax_from_employment_and_business_income` (§2, §3).
3. **Art. 8.2: la cuantía sale del conteo, no de la modalidad.** `relocating_contributors_count` es
   el número de contribuyentes que trasladan su residencia y generan derecho; el art. 8.1 no lo
   condiciona a la modalidad y el art. 8.2 solo aclara que en conjunta se aplica a cada uno. §2.17
   fija la lectura con el conteo a dos y `filing_mode` individual (600,00).
4. **Art. 8.4: «no hayan obtenido rentas […] por importe superior a» → `<=`** (ADR 003 §1.1, fila
   «no supere / no exceda»): 46.455,00 exactos **sí** tienen derecho y 46.455,01 no; en conjunta,
   61.770,00 sí y 61.770,01 no (§3).
5. **Art. 8.4: «rentas» es la base imponible general más la del ahorro** (art. 17 del mismo texto:
   las referencias a «renta» se entienden hechas a la base imponible general y del ahorro, y así lo
   fija el ADR 006 §5 para la misma expresión). El *scope* recibe las dos bases por separado, así que
   la suma es lo que se compara con el umbral; §3.10 a §3.14 discriminan que se suman las dos y no se
   toma solo la general.
6. **Art. 8.4: el umbral depende de `filing_mode`.** Individual 46.455,00 y conjunta 61.770,00; §3.8
   y §3.9 son el mismo importe de renta (50.000,00) en las dos modalidades, con resultados opuestos.
7. **Art. 16 bis: los tres guiones son copulativos** («siempre que concurran todos los siguientes
   requisitos»), de modo que el incumplimiento de uno solo deja la deducción en `$0.00` aunque los
   otros dos se cumplan, y lo deja en cero para **todos** los contribuyentes de la declaración, no
   solo para el que incumple (§4.6, §5, §6, §7.12).
8. **Art. 16 bis, guion primero: «durante más de seis meses» → `> 6`.** Seis meses exactos **no**
   cumplen y siete sí (§5.3 y §5.4); la entrada es un número entero de meses y su frontera es el
   entero 6, no un céntimo.
9. **Art. 16 bis, guion segundo: «superior a 15.876 euros e igual o inferior a 22.000 euros»** →
   `15.876,00 < x <= 22.000,00` (ADR 003 §1.1): 15.876,00 no cumple, 15.876,01 sí; 22.000,00 cumple,
   22.000,01 no (§6). El tramo es el mismo en individual y en conjunta, así que **no se dobla**; el
   *scope* no recibe `filing_mode` y no hay nada que discriminar por modalidad.
10. **Art. 16 bis, guion tercero: la base del requisito es `general_tax_base + savings_tax_base −
   employment_income_in_tax_base`** y la comparación es `<= 1.600,00` («no podrá superar»): 1.600,00
   exactos cumplen y 1.600,01 no (§7). La resta se hace en `money`, que en este caso es exacta al
   céntimo con las entradas elegidas.
11. **Suelo `$0` en las dos deducciones** (ADR 003 §4.1, `rounding_notes` del ticket): ni un conteo
    negativo ni un tope de cuota negativo producen un importe negativo; §2.5, §2.16, §4.5 y las
    entradas negativas de §8 lo fijan.
12. **«Siempre que permanezcan en la isla de destino durante el año […] y los tres siguientes»**
    (art. 8.1) y la integración de lo deducido con intereses de demora (art. 8.3, y la misma regla
    para el art. 16 bis) son requisitos de permanencia y regularización posterior: no se recalculan
    dentro del período, llegan como hechos acreditados del llamador (ADR 003 §4.2 y `notes` del
    ticket). Igual sucede con «perciban prestaciones por desempleo» y con «estar en situación legal
    de desempleo», que el *scope* recibe resumidos en `unemployed_contributors_count` y en
    `legal_unemployment_months`. Queda como duda del cierre JSON.
13. **Este ticket no tiene escala autonómica ni columna «cuota íntegra» que contrastar.** Los dos
    artículos son «importe fijo × contribuyentes con tope»; la cuota íntegra autonómica de la que se
    recorta llega ya calculada en `regional_gross_tax_from_employment_and_business_income`. Los
    tramos de la escala y la coherencia de su columna «Cuota íntegra» se prueban en
    `src/ccaa/tests/test_canarias_scale_oracle.catala_en.md` (W2-CA-01).

## 2. Art. 8.1 y 8.2 — los 300 euros, el número de contribuyentes y el tope de cuota

Referencia de los casos (§2): renta muy por debajo de los dos umbrales del art. 8.4 — general
$20,000.00 y ahorro $0.00 en individual, general $40,000.00 y ahorro $0.00 en conjunta — de modo
que `income_limit_met` es cierto y lo único que se mueve es el conteo o el tope.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Zero_Contributors_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Zero_Contributors_0_00:
  # Frontera 0 del conteo: 300,00 × 0 = 0,00 (art. 8.1 y 8.2).
  definition result.relocating_contributors_count equals 0
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_One_Contributor_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_One_Contributor_300_00:
  # Art. 8.1: un contribuyente, 300,00. Tope muy holgado (5.000,00), renta 20.000,00 <= 46.455,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Joint_600_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Joint_600_00:
  # Art. 8.2: en conjunta se aplica «a cada uno de los contribuyentes que traslade su residencia»:
  # 300,00 × 2 = 600,00. Renta familiar 40.000,00 <= 61.770,00.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Three_Contributors_Joint_900_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Three_Contributors_Joint_900_00:
  # Art. 8.2 sin tope de número de contribuyentes: 300,00 × 3 = 900,00.
  definition result.relocating_contributors_count equals 3
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_Count_Clamped_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_Count_Clamped_0_00:
  # Entrada fuera de dominio (conteo negativo). Convención del ticket y ADR 003 §4.1: la deducción
  # en cuota no puede ser negativa; 300,00 × (−1) = −300,00 se acota en 0,00.
  definition result.relocating_contributors_count equals -1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_Equals_300_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_Equals_300_300_00:
  # Frontera del tope (u = 300,00) con un contribuyente: min(300,00; 300,00) = 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $300.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_299_99_299_99:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_299_99_299_99:
  # u − 0,01 del tope: min(300,00; 299,99) = 299,99 (el tope recorta y se aplica al céntimo).
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $299.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $299.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_300_01_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_300_01_300_00:
  # u + 0,01 del tope: min(300,00; 300,01) = 300,00; el exceso de cuota no se deduce.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $300.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Cap_599_99:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Cap_599_99:
  # Dos contribuyentes con el tope un céntimo por debajo de 600,00: min(600,00; 599,99) = 599,99.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $599.99
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $599.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Cap_600_600_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Cap_600_600_00:
  # El tope es uno solo y agregado (art. 8.2: el que «corresponda a las personas contribuyentes
  # que generen derecho»): min(300,00 × 2; 600,00) = 600,00.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $600.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Cap_600_01_600_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Contributors_Cap_600_01_600_00:
  # u + 0,01 con dos contribuyentes: min(600,00; 600,01) = 600,00.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $600.01
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_Zero_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_Zero_0_00:
  # Frontera $0 del tope: min(300,00; 0,00) = 0,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_One_Cent_0_01:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_One_Cent_0_01:
  # Frontera $0,01 del tope: min(300,00; 0,01) = 0,01 (el tope muerde al céntimo).
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_119_99_119_99:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_119_99_119_99:
  # Fronteras alrededor del importe fijo de 120,00 del art. 16 bis leídas como tope de cuota, que es
  # lo único que el art. 8 permite mover: min(300,00; 119,99) = 119,99.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $119.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $119.99
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_120_01_120_01:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Cap_120_01_120_01:
  # El otro lado: min(300,00; 120,01) = 120,01. El art. 8 no redondea el tope a euros ni a
  # múltiplos de 120,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $120.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $120.01
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_Cap_Clamped_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_Cap_Clamped_0_00:
  # negative_money literal en el tope: min(300,00; −100,00) = −100,00, que el suelo de $0 del
  # ADR 003 §4.1 y de las rounding_notes del ticket convierte en 0,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals -$100.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Count_Individual_600_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Two_Count_Individual_600_00:
  # Coherencia de `relocating_contributors_count` con `filing_mode`: el conteo es el número de
  # contribuyentes con derecho y el art. 8.1 y 8.2 no lo condicionan a la modalidad, así que con dos
  # trasladados y tope holgado el resultado es 300,00 × 2 = 600,00 aunque la declaración sea
  # individual. Es una entrada incoherente en la práctica (en individual cada cónyuge declara su
  # propio traslado), y el caso fija la lectura geométrica: la cuantía sale del conteo.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $600.00
```

## 3. Art. 8.4 — fronteras de los 46.455,00 y 61.770,00 euros

Tope de cuota holgado ($5,000.00) y un solo contribuyente en todos los casos, para que lo único que
decida el resultado sea el umbral de renta. «No hayan obtenido rentas […] por importe superior a» →
`<=` (ADR 003 §1.1).

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46454_99_Individual:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46454_99_Individual:
  # u − 0,01 del umbral individual: 46.454,99 <= 46.455,00 → art. 8.4 cumplido → 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46455_00_Individual:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46455_00_Individual:
  # u exacta del umbral individual: 46.455,00 no es «superior a» 46.455,00 → tiene derecho → 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46455_01_Individual:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46455_01_Individual:
  # u + 0,01 del umbral individual: 46.455,01 es superior → art. 8.4 incumplido → 0,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46456_00_Individual:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_46456_00_Individual:
  # Un euro por encima del umbral individual: 0,00, aunque el tope de cuota sea holgado.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $46,456.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_61769_99_Joint:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_61769_99_Joint:
  # u − 0,01 del umbral de la unidad familiar: 61.769,99 <= 61.770,00 → 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_61770_00_Joint:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_61770_00_Joint:
  # u exacta del umbral de la unidad familiar: 61.770,00 no es «superior a» → 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_61770_01_Joint:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_61770_01_Joint:
  # u + 0,01 del umbral de la unidad familiar: 61.770,01 es superior → 0,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_50000_Individual_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_50000_Individual_0_00:
  # Discriminador del umbral por modalidad (art. 8.4): 50.000,00 supera los 46.455,00 individuales
  # aunque no llegue a los 61.770,00 de la conjunta → 0,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_50000_Joint_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_50000_Joint_300_00:
  # Misma renta que el caso anterior en tributación conjunta: 50.000,00 <= 61.770,00 → 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_General_30000_Savings_16455:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_General_30000_Savings_16455:
  # Art. 8.4 con el art. 17 («renta» = base imponible general y del ahorro): 30.000,00 + 16.455,00
  # = 46.455,00 exactos → tiene derecho → 300,00. Si solo se mirara la general (30.000,00) el
  # resultado sería el mismo, pero el caso siguiente lo discrimina.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Savings_Pushes_Over_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Savings_Pushes_Over_0_00:
  # Discriminador de la suma: general 20.000,00 (muy por debajo del umbral) + ahorro 26.455,01 =
  # 46.455,01 > 46.455,00 → art. 8.4 incumplido → 0,00. Tomando solo la general daría 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $26,455.01
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Savings_Just_Below_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Savings_Just_Below_300_00:
  # 20.000,00 + 26.454,99 = 46.454,99 <= 46.455,00 → 300,00 (el céntimo decide, no el euro).
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $26,454.99
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Joint_61770_00_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Joint_61770_00_300_00:
  # Umbral de la unidad familiar por la suma de bases: 50.000,00 + 11.770,00 = 61.770,00 exactos
  # → 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Joint_61770_01_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Split_Joint_61770_01_0_00:
  # 50.000,00 + 11.770,01 = 61.770,01 > 61.770,00 → 0,00 en la declaración conjunta.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.01
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Failed_Two_Contributors_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Income_Failed_Two_Contributors_0_00:
  # El art. 8.4 es una condición de la unidad familiar, no de cada contribuyente: con 61.770,01 la
  # deducción de los dos trasladados cae entera (600,00 → 0,00), no solo la de uno.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_General_Base_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_General_Base_300_00:
  # negative_money en la base: −1.000,00 de base general no es «superior a 46.455,00» → el requisito
  # del art. 8.4 se cumple y la deducción no se ve afectada: 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_Savings_Base_300_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Negative_Savings_Base_300_00:
  # negative_money en la base del ahorro: 20.000,00 + (−1.000,00) = 19.000,00 <= 46.455,00 → 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $5,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```

## 4. Art. 16 bis — los 120 euros y el número de contribuyentes desempleados

Referencia de los casos (§4 a §7): doce meses de desempleo, rendimientos íntegros del trabajo
$18,000.00 (dentro del tramo 15.876,00 < x <= 22.000,00), base general $12,000.00, ahorro $0.00 y
$11,000.00 de rendimientos del trabajo dentro de la base, de modo que
12.000,00 + 0,00 − 11.000,00 = 1.000,00 <= 1.600,00. Los tres guiones se cumplen y solo se mueve el
conteo.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_One_Contributor_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_One_Contributor_120_00:
  # Art. 16 bis: 120,00 con los tres guiones cumplidos.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Zero_Contributors_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Zero_Contributors_0_00:
  # Frontera 0 del conteo: 120,00 × 0 = 0,00.
  definition result.unemployed_contributors_count equals 0
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Two_Contributors_240_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Two_Contributors_240_00:
  # Traslado a conjunta del Manual de Renta 2025 (cada contribuyente desempleado de la unidad
  # familiar aplica la suya): 120,00 × 2 = 240,00. El tramo de rendimientos no se dobla.
  definition result.unemployed_contributors_count equals 2
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Three_Contributors_360_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Three_Contributors_360_00:
  # 120,00 × 3 = 360,00, sin tope de número de contribuyentes en el art. 16 bis.
  definition result.unemployed_contributors_count equals 3
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $360.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Negative_Count_Clamped_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Negative_Count_Clamped_0_00:
  # Entrada fuera de dominio: 120,00 × (−1) = −120,00 se acota en 0,00 (ADR 003 §4.1).
  definition result.unemployed_contributors_count equals -1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Failed_Requirement_Two_Contributors_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Failed_Requirement_Two_Contributors_0_00:
  # Los guiones son copulativos y la deducción la pide la declaración, no el contribuyente: con dos
  # desempleados y un rendimiento de 15.000,00 (por debajo del tramo) el resultado es 0,00, no 240,00
  # ni 120,00.
  definition result.unemployed_contributors_count equals 2
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $15,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```

## 5. Art. 16 bis, guion primero — «durante más de seis meses»

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Zero_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Zero_0_00:
  # Frontera 0 de los meses: 0 no es «más de seis meses» → 0,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 0
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Five_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Five_0_00:
  # Un mes antes del umbral: 5 no es «más de seis» → 0,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 5
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Six_Not_Enough_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Six_Not_Enough_0_00:
  # u del guion primero: seis meses exactos NO son «más de seis meses» → 0,00 (ADR 003 §1.1).
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 6
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Seven_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Seven_120_00:
  # Primer mes que supera el umbral: siete meses → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Twelve_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Months_Twelve_120_00:
  # Doce meses (todo el período impositivo): 120,00; no hay prorrateo por meses ni reducción por
  # haber estado desempleado menos de un año.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```

## 6. Art. 16 bis, guion segundo — tramo 15.876,00 < x <= 22.000,00

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_Zero_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_Zero_0_00:
  # Frontera $0 de los rendimientos: 0,00 no es «superior a 15.876,00» → 0,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $0.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_15875_99_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_15875_99_0_00:
  # u − 0,01 del límite inferior: 15.875,99 no es «superior a 15.876,00» → 0,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $15,875.99
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_15876_00_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_15876_00_0_00:
  # u exacta del límite inferior: la ley pide «superior a 15.876 euros», así que 15.876,00 exactos
  # NO cumplen → 0,00. Es el caso que separa `>` de `>=`.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $15,876.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_15876_01_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_15876_01_120_00:
  # u + 0,01 del límite inferior: 15.876,01 ya es superior → dentro del tramo → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $15,876.01
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_21999_99_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_21999_99_120_00:
  # u − 0,01 del límite superior: 21.999,99 <= 22.000,00 → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $21,999.99
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_22000_00_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_22000_00_120_00:
  # u exacta del límite superior: «e igual o inferior a 22.000 euros» → 22.000,00 SÍ cumplen → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $22,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_22000_01_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Income_22000_01_0_00:
  # u + 0,01 del límite superior: 22.000,01 no es «igual o inferior a 22.000» → 0,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $22,000.01
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Negative_Income_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Negative_Income_0_00:
  # negative_money literal en los rendimientos íntegros: −1,00 no cae en el tramo → 0,00. No hay
  # reducción ni compensación con las bases del tercer guion.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals -$1.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```

## 7. Art. 16 bis, guion tercero — (general + ahorro) − rendimientos del trabajo <= 1.600,00

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Zero_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Zero_120_00:
  # Frontera $0 del resto: 11.000,00 + 0,00 − 11.000,00 = 0,00 <= 1.600,00 → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $11,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_One_Cent_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_One_Cent_120_00:
  # Frontera $0,01 del resto: 11.000,01 − 11.000,00 = 0,01 <= 1.600,00 → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $11,000.01
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_1599_99_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_1599_99_120_00:
  # u − 0,01 del umbral: 12.599,99 + 0,00 − 11.000,00 = 1.599,99 <= 1.600,00 → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,599.99
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_1600_00_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_1600_00_120_00:
  # u exacta del umbral («no podrá superar»): 12.600,00 − 11.000,00 = 1.600,00 SÍ cumple → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,600.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_1600_01_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_1600_01_0_00:
  # u + 0,01 del umbral: 12.600,01 − 11.000,00 = 1.600,01 > 1.600,00 → 0,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,600.01
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Direct_1599_99_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Direct_1599_99_120_00:
  # El umbral medido directamente sobre el resto, sin restar rendimientos: 1.599,99 (general) +
  # 0,00 (ahorro) − 0,00 = 1.599,99 <= 1.600,00 → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $1,599.99
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Direct_1600_01_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Direct_1600_01_0_00:
  # Mismo caso un céntimo por encima: 1.600,01 > 1.600,00 → 0,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $1,600.01
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Includes_Savings_1600_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Includes_Savings_1600_00:
  # El guion tercero suma la base del ahorro: 1.000,00 + 600,00 − 0,00 = 1.600,00 exactos → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $600.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Savings_Over_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Savings_Over_0_00:
  # Mismo caso con el ahorro un céntimo arriba: 1.000,00 + 600,01 = 1.600,01 > 1.600,00 → 0,00.
  # Es el discriminador de que el ahorro entra en la suma del guion tercero.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $600.01
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Negative_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Negative_120_00:
  # Resto negativo (los rendimientos del trabajo imputados a la base superan la base, caso de una
  # base imponible reducida por pérdidas): 12.000,00 − 20.000,00 = −8.000,00, que no es «superior a
  # 1.600,00» → el requisito se cumple → 120,00.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $20,000.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Negative_Base_120_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Negative_Base_120_00:
  # negative_money literal en la base general: −1.000,00 + 0,00 − 0,00 = −1.000,00 <= 1.600,00
  # → 120,00. El requisito es un techo, no un suelo.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Over_Two_Contributors_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Residual_Over_Two_Contributors_0_00:
  # Con dos desempleados y el resto un céntimo por encima del techo (1.600,01) la deducción es 0,00
  # para los dos: el requisito se mide una vez sobre la declaración, no una vez por contribuyente.
  definition result.unemployed_contributors_count equals 2
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,600.01
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```

## 8. Clases de entrada del ticket: `negative_money` y `zero_divisor`

**`negative_money`.** Importes negativos literales en cada magnitud de entrada de dinero:

| Campo | Caso | Resultado |
| :--- | :--- | :--- |
| `regional_gross_tax_from_employment_and_business_income` | §2.16 (`−$100.00`) | `$0.00` (suelo) |
| `general_tax_base` de `CanariasIslandRelocationDeduction` | §3.16 (`−$1,000.00`) | `$300.00` (no supera el umbral) |
| `savings_tax_base` de `CanariasIslandRelocationDeduction` | §3.17 (`−$1,000.00`) | `$300.00` |
| `gross_employment_income` | §6.8 (`−$1.00`) | `$0.00` (fuera del tramo) |
| `general_tax_base` de `CanariasUnemployedDeduction` | §7.11 (`−$1,000.00`) | `$120.00` |

Los conteos negativos van por el suelo `$0` (§2.5 y §4.5): el conteo no es un importe, pero un
resultado negativo tampoco sería un importe legal.

**`zero_divisor`.** El ticket declara `zero_divisor_fields: ["contributor"]`, y ese es el conteo de
contribuyentes con derecho, que es la única magnitud que en estos dos artículos hace de «cuántas
veces» se aplica la cuantía. Ninguno de los dos *scopes* divide —no hay prorrateo en el art. 8 ni en
el art. 16 bis—, así que el cero no puede producir una división por cero, pero sí es la frontera del
producto y de la protección `Integer.max of (n, 1)` que el ADR 003 §3.e.5 exige a cualquier divisor:
§2.1 y §4.2 fijan el resultado con el conteo a `0` (0,00), y el siguiente caso lo combina con el
tope de cuota también a `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Relocation_Zero_Count_And_Zero_Cap_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_Oracle_Canarias_W2CA16_Relocation_Zero_Count_And_Zero_Cap_0_00:
  # zero_divisor con el conteo a 0 y el tope a $0,00 a la vez: 300,00 × 0 = 0,00 y
  # min(0,00; 0,00) = 0,00. Ninguna de las dos magnitudes puede producir un importe.
  definition result.relocating_contributors_count equals 0
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Canarias_W2CA16_Unemployed_Zero_Count_With_Requirements_Met_0_00:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_Oracle_Canarias_W2CA16_Unemployed_Zero_Count_With_Requirements_Met_0_00:
  # zero_divisor aislado: los tres guiones cumplidos y el conteo a 0 → 120,00 × 0 = 0,00. El cero
  # del conteo no puede convertirse en un 120,00 por una protección `max(n, 1)`, y tampoco en un
  # error de división.
  definition result.unemployed_contributors_count equals 0
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $18,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $11,000.00
  assertion result.unemployed_deduction = $0.00
```

## 9. Por qué no se aseveran los `internal`

La spec congelada declara cuatro `internal`: `income_limit_met` y `relocation_amount` en
`CanariasIslandRelocationDeduction`, y `unemployment_period_met` e `income_conditions_met` en
`CanariasUnemployedDeduction`. Un `internal` no es accesible desde un `output result scope` y no se
puede aseverar desde fuera del *scope*; además, su valor no es una magnitud legal, sino un
intermediario. Los ficheros fijan su efecto con los casos de la §3 y de la §5 a §7: cada umbral se
cruza en `u−0,01`, `u` y `u+0,01` con el resto de condiciones cumplidas, de modo que un
`income_limit_met` o un `income_conditions_met` mal escrito hace fallar el caso correspondiente
aunque el importe salga bien en el caso de referencia.

## 10. Cadena de excepciones: no hay ninguna en estos dos artículos

Ni el art. 8 ni el art. 16 bis tienen un supuesto que prevalezca sobre otro: el art. 8.4 es un
requisito de acceso («Solo tendrán derecho») y los tres guiones del art. 16 bis son copulativos
(«siempre que concurran todos los siguientes requisitos»). Por eso los dos *scopes* no necesitan
`label`/`exception`: no hay `Conflict` que resolver y el modelo no puede inventarse una prelación.

La prueba de que no se inventa ninguna es el conjunto de casos de **requisito fallido en solitario**
(§3.3 con el conteo y el tope intactos, §5.3, §6.7, §7.5, §4.6 y §7.12): en cada uno falla una sola
condición con las demás cumplidas y el resultado baja a `$0.00`, sin que ninguna otra condición lo
rescate.

El art. 8.3 (integración de lo deducido en la cuota íntegra autonómica del ejercicio del
incumplimiento, con intereses de demora) no es una excepción del cálculo del período: es una
regularización posterior, fuera de estos *scope*, y queda como hecho acreditado del llamador.

## 11. Escala autonómica: fuera de este ticket

Este fichero no prueba tramos de escala ni la columna «Cuota íntegra» del cuadro del BOE, porque los
dos artículos del ticket no contienen ninguna escala: la cuota íntegra autonómica y su parte
procedente de rendimientos del trabajo y de actividades económicas llegan ya calculadas en
`regional_gross_tax_from_employment_and_business_income`. Los tramos de la escala canaria y la
coherencia de su columna de cuota íntegra se prueban en
`src/ccaa/tests/test_canarias_scale_oracle.catala_en.md` (W2-CA-01), y el límite conjunto del 15 %
de los arts. 6, 14, 14 bis y 14 ter en `test_canarias_home_works_deductions_oracle.catala_en.md`
(W2-CA-07). Aquí lo único que se contrasta de la cuota es su papel de **tope** de la deducción por
traslado (§2.6 a §2.16).
