> Using BalearicIslands_cultural_and_research_donations_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-08 Deducciones por donaciones a la investigación (art. 5), al mecenazgo cultural (art. 5 bis) y al mecenazgo deportivo (art. 5 ter)

**Oracle ciego.** Todos los valores esperados de este fichero están deducidos a mano desde el texto
legal fijado y desde la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso,
y no proceden de ninguna ejecución. No se ha leído el módulo del Coder ni sus tests (`AGENTS.md`
§5.2): si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se escala con
el cierre JSON del ticket; **no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma `BOE-A-2014-6925`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo **5** (líneas 504-525), artículo **5 bis**
(líneas 526-545) y artículo **5 ter** (líneas 546-559).

Interfaz probada: la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/illes_balears.json`, huella
`aa193c8a85c6db3526a395608a484e4ccdbc4eaab68433ee075601b2c1e8599d`, con tres *scopes*
(`BalearicIslandsResearchDonationsDeduction`, `BalearicIslandsCulturalPatronageDeduction` y
`BalearicIslandsSportsPatronageDeduction`). Umbrales del backlog que este fichero cruza en sus
cuatro puntos: `$660.00`, `$1,200.00`, `$33,000.00`, `$52,800.00`, `15 %`, `25 %` y `365 días`;
clases de entrada declaradas: `negative_money` (campo `contract_days`) y `zero_divisor`
(`contract_days`).

## 0. Texto literal de los tres artículos (cita del BOE, sin resumir)

### Artículo 5 — líneas 504-525

```text
###### Artículo 5. Deducción autonómica por donaciones a determinadas entidades destinadas a la investigación, el desarrollo científico o tecnológico, o la innovación.

1\. Se establece una deducción del 25% de las donaciones dinerarias que se realicen durante el periodo impositivo, hasta el límite del 15% de la cuota íntegra autonómica, destinadas a financiar la investigación, el desarrollo científico o tecnológico, o la innovación, a favor de cualquiera de las siguientes entidades:

a) La Administración de la comunidad autónoma de las Illes Balears o las entidades instrumentales que dependen de la misma cuya finalidad esencial sea la investigación, el desarrollo científico o tecnológico, o la innovación.

b) La Universidad de las Illes Balears.

c) Las entidades sin finalidad lucrativa a que hacen referencia los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre y cuando el fin exclusivo o principal que persigan sea la investigación, el desarrollo científico o tecnológico, o la innovación, en el territorio de las Illes Balears y estén inscritas en el Registro Único de Fundaciones de las Illes Balears.

d) Las entidades parcialmente exentas del impuesto sobre sociedades a que se refiere el artículo 9.3 de la Ley 27/2014, de 27 de noviembre, del impuesto sobre sociedades.

2\. La efectividad de las citadas donaciones en cada periodo impositivo deberá acreditarse mediante un certificado de la entidad donataria.

Asimismo, en los casos de la letra c) del apartado anterior, la aplicación de la deducción exige que la consejería competente en materia de investigación, desarrollo científico o tecnológico, o innovación, declare, mediante una resolución, que la entidad donataria verifica los requisitos que establece la citada letra c).
```

### Artículo 5 bis — líneas 526-545

```text
###### Artículo 5 bis. Deducción autonómica por donaciones, cesiones de uso o contratos de comodato y convenios de colaboración empresarial, relativos al mecenazgo cultural, científico y de desarrollo tecnológico y al consumo cultural.

1\. Se establece una deducción del 15 % de las cuantías en que se valoren las donaciones, las cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de convenios de colaboración empresarial efectuados de acuerdo con lo que dispone la Ley 3/2015, de 23 de marzo, por la que se regula el consumo cultural y el mecenazgo cultural, científico y de desarrollo tecnológico, y se establecen medidas tributarias.

2\. El límite de la deducción aplicable es de 660 euros por ejercicio. En caso de que la cesión de uso o el contrato de comodato tenga una duración inferior a un año, esta deducción se debe prorratear en función del número de días del periodo anual. Si la duración es superior a un año, la deducción no se puede aplicar a más de tres ejercicios.

3\. La aplicación de esta deducción exige que la base imponible total del contribuyente no exceda de la cuantía de 33.000 euros en el caso de tributación individual y de 52.800 euros en el caso de tributación conjunta.

4\. Asimismo, se establece una deducción del 25% de las cuantías de las donaciones dinerarias o del valor del resto de donaciones y modalidades a que se refieren el apartado 1 del presente artículo y el artículo 3 de la mencionada Ley 3/2015, cuando el beneficiario del mecenazgo sea la Administración de la comunidad autónoma de las Illes Balears o cualquiera de las entidades instrumentales a que hace referencia la letra b) del artículo 4.1 de la misma Ley 3/2015 y el proyecto o la actividad cultural objeto del mecenazgo constituya un proyecto propio de la Administración de la comunidad autónoma o de sus entidades instrumentales.

En estos casos no serán aplicables los límites relativos a la base imponible del apartado 3 anterior, y el límite máximo de la deducción aplicable será de 1.200 euros por ejercicio, sin perjuicio del resto de las condiciones del apartado 2 de este mismo artículo.
```

### Artículo 5 ter — líneas 546-559

```text
###### Artículo 5 ter. Deducción autonómica por donaciones, cesiones de uso o contratos de comodato y convenios de colaboración, relativos al mecenazgo deportivo.

1\. Se establece una deducción del 15% de las cuantías en que se valoren las donaciones, las cesiones de uso o los contratos de comodato, y de las cuantías satisfechas en virtud de convenios de colaboración efectuados de acuerdo con lo dispuesto en la Ley 6/2015, de 30 de marzo, por la que se regula el mecenazgo deportivo y se establecen medidas tributarias.

2\. El límite de la deducción aplicable es de 660 euros por ejercicio. En caso de que la cesión de uso o el contrato de comodato tenga una duración inferior a un año, esta deducción se prorrateará en función del número de días del período anual. Si la duración es superior a un año, la deducción no se puede aplicar a más de tres ejercicios.

3\. La aplicación de esta deducción exige que la base imponible total del contribuyente no exceda de la cuantía de 33.000 euros en el caso de tributación individual y de 52.800 euros en el caso de tributación conjunta.
```

## 1. Lo que este fichero deduce a mano del BOE

### 1.1 Art. 5 — `BalearicIslandsResearchDonationsDeduction`

El apartado 1 fija un porcentaje y un tope, y el apartado 2 una condición de acreditación:

- **Porcentaje.** «una deducción del **25%** de las donaciones dinerarias que se realicen durante el
  periodo impositivo». Coeficiente exacto `25%` = `0.25`.
- **Tope.** «hasta el límite del **15% de la cuota íntegra autonómica**». La cuota íntegra
  autonómica llega como `regional_gross_tax` (salida de `BalearicIslandsGrossTax`, W2-IB-01), de
  modo que el tope es `0.15 × regional_gross_tax`, compuesto en `decimal`.
- **Condición.** «La efectividad de las citadas donaciones […] deberá acreditarse mediante un
  certificado de la entidad donataria» y, para la letra c), una resolución de la consejería. Es el
  hecho del llamador `requirements_met`: sin él no hay deducción, no una deducción reducida.

Fórmula deducida, con la cadena en `decimal` y una sola conversión a `money` (ADR 003 §3.c.1 y
§3.d.1), suelo en `$0` (ADR 003 §4.1, regla de las deducciones de la Oleada 2) y tope con `min`
(ADR 003 §3.b):

```
donation_deduction = max(0, 0.25 × research_donations_amount)
gross_tax_cap      = max(0, 0.15 × regional_gross_tax)
result             = $0 si not requirements_met
                     min(donation_deduction, gross_tax_cap) redondeado a céntimos si requirements_met
```

«hasta el límite del 15%» es `<=`: el límite pertenece al tramo que cierra y una deducción
exactamente igual al tope se aplica íntegra (ADR 003 §1.2), sin arrastre a ejercicios siguientes
(el art. 5 no lo prevé).

### 1.2 Art. 5 bis — `BalearicIslandsCulturalPatronageDeduction`

Dos ramas con dos salidas distintas y dos topes distintos:

- **Rama del 15 % (apartados 1 a 3).** `0.15 × cultural_patronage_amount`, con tope de **660 euros
  por ejercicio** (apartado 2) y condicionada a que «la base imponible total del contribuyente no
  exceda de la cuantía de **33.000 euros** en el caso de tributación individual y de **52.800
  euros** en el caso de tributación conjunta» (apartado 3). La base imponible total es la suma de
  `general_tax_base` y `savings_tax_base` (arts. 48 y 49 LIRPF: base imponible general más base
  imponible del ahorro). «no exceda de» es `<=`, con el valor exacto dentro (ADR 003 §1.1, fila
  «no supere U», «no exceda U»).
- **Rama del 25 % (apartado 4).** `0.25 × cultural_patronage_amount` cuando el beneficiario es la
  Administración autonómica o sus entidades instrumentales y el proyecto es propio
  (`own_project_of_the_administration`), con «el límite máximo de la deducción aplicable será de
  **1.200 euros** por ejercicio» y con los límites de base imponible del apartado 3 expresamente
  excluidos («no serán aplicables los límites relativos a la base imponible del apartado 3»).
- **Prorrateo (apartado 2), común a las dos ramas** («sin perjuicio del resto de las condiciones del
  apartado 2 de este mismo artículo»). «En caso de que la cesión de uso o el contrato de comodato
  tenga una duración **inferior a un año**, esta deducción se debe prorratear en función del número
  de días del periodo anual». «inferior a un año» es `< 365` días (ADR 003 §1.1, fila «inferior a
  U», con el año del período impositivo computado sobre 365 días, ADR 003 §2.1 y la nota de
  redondeo del ticket). El factor es `contract_days ÷ 365`, acotado en `[0, 1]`:

```
factor = min(1, max(0, contract_days ÷ 365))
```

  y se aplica **multiplicando a la cuantía**, no al tope: lo que el texto prorratea es «esta
  deducción» sobre las cuantías del apartado 1, y el tope de 660 / 1.200 euros sigue siendo anual.
  Con `contract_days = 365` el factor es exactamente 1 y no hay prorrateo (así se entrega también en
  las donaciones puras, que no tienen duración: el artículo solo prorratea cesiones de uso y
  comodatos). Con `contract_days > 365` el factor se acota en 1, porque el texto solo prevé el
  prorrateo «inferior a un año» y el límite de tres ejercicios es una restricción plurianual que no
  cabe en una liquidación anual.

Fórmula deducida:

```
generic_deduction     = $0 si not income_limit_met
                        min(660, max(0, 0.15 × importe) × factor) redondeado a céntimos
own_project_deduction = $0 si not own_project_of_the_administration
                        min(1200, max(0, 0.25 × importe) × factor) redondeado a céntimos
```

El Manual de la AEAT que la spec cita cierra el tope como «único y global para el conjunto» de las
donaciones, cesiones de uso, comodatos y convenios: el tope se aplica una sola vez por ejercicio
sobre la cuantía total, que es lo que representa la única entrada `cultural_patronage_amount`.

### 1.3 Art. 5 ter — `BalearicIslandsSportsPatronageDeduction`

Es el art. 5 bis sin la rama del 25 %: `0.15 × sports_patronage_amount`, con el mismo tope de **660
euros por ejercicio**, el mismo prorrateo por días y el mismo límite de base imponible de **33.000 /
52.800 euros**. La única diferencia de redacción relevante es formal («se prorrateará» frente a «se
debe prorratear»). Fórmula:

```
deduction_amount = min(660, max(0, 0.15 × importe) × factor) redondeado a céntimos
result           = $0 si not income_limit_met, deduction_amount si income_limit_met
```

### 1.4 Cadena de excepciones

**Ninguna.** La `catala-metadata` congelada no declara ningún `label` ni ningún `exception` en los
tres *scopes*, y el texto tampoco contiene supuestos de prelación entre ramas que se excluyan: el
apartado 4 del art. 5 bis empieza con «Asimismo» y añade una deducción, y lo único que hace es
**desactivar un límite** para su propia rama («en estos casos no serán aplicables los límites
relativos a la base imponible del apartado 3»). Esa prelación se modela como dos salidas
independientes (`cultural_patronage_deduction` y `cultural_patronage_own_project_deduction`), cada
una con su tope, y se prueba en los casos C20 a C26. Donde el texto sí impone una condición dura —el
certificado del art. 5.2— la metadata la resuelve con la entrada booleana `requirements_met`, que no
es una excepción sino un requisito: casos I21 y I22.

### 1.5 Umbrales del backlog y dónde se cruzan

| Umbral | `0` / primer céntimo | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- | :--- |
| `$660.00` (art. 5 bis.2 y 5 ter.2) | C01 (`$0.00`), C03 (`$0.01`) | C08 `$659.99` | C09 `$660.00` | C10 `$660.00` |
| `$1,200.00` (art. 5 bis.4) | C01 (rama del 25 %: `$0.00`) | C21 `$1,199.99` | C22 `$1,200.00` | C23 `$1,200.00` |
| `$33,000.00` (base imponible, individual) | C01 (base `$0.00`: cumple) | C12 `$32,999.99`: cumple | C13 `$33,000.00`: cumple | C14 `$33,000.01`: no cumple |
| `$52,800.00` (base imponible, conjunta) | C16 | C16 `$52,799.99`: cumple | C15 `$52,800.00`: cumple | C17 `$52,800.01`: no cumple |
| `15 %` (art. 5 bis.1 y 5 ter.1) | C03 `$0.03 → $0.00` | C04 `$0.10 → $0.02` | C05 `$1.00 → $0.15` | C06 `$1,234.50 → $185.18` |
| `15 %` (tope de la cuota, art. 5.1) | I17 cuota `$0.00` | I12 `$1,499.99` | I13 `$1,500.00` | I14 `$1,500.00` |
| `25 %` (art. 5.1 y 5 bis.4) | I02 `$0.01 → $0.00` | I05 `$4.00 → $1.00` | I09 `$2,640.00 → $660.00` | C06 (rama del 25 %) `$1,234.50 → $308.63` |
| `365 días` (art. 5 bis.2 y 5 ter.2) | C31 `0 días → $0.00` | C28 `364 días → $658.19` | C29 `365 días → $660.00` | C30 `366 días → $660.00` |

El tope del 15 % de la cuota (art. 5.1) se mide además sobre cuotas con céntimos, donde el producto
tiene fracción de céntimo y el redondeo del tope es lo único que decide el importe: I23
(`0,15 × 10.000,10 = 1.500,015 → $1,500.02`) e I24 (`0,15 × 12.345,67 = 1.851,8505 → $1,851.85`).

`regional_gross_tax` negativo y donaciones negativas cubren `negative_money`; `contract_days` a `0`,
negativo y por encima de 365 cubre `zero_divisor` y la acotación de la fracción en `[0, 1]`.

**Nota de lectura sobre `zero_divisor`.** El divisor del prorrateo es el año del período (365), no
`contract_days`: no hay cociente con denominador cero. El caso de `contract_days = 0` se prueba de
todos modos (C31, C40, D19) porque es el valor que un módulo que dividiera por los días de contrato
convertiría en un error, y el resultado correcto es `$0.00` por el factor 0, no una excepción.

## 2. Art. 5 — `BalearicIslandsResearchDonationsDeduction`

### 2.1 Suelo, primer céntimo y el 25 %

#### I01. Donación nula

Cuota `$100,000.00` → tope `0,15 × 100.000,00 = 15.000,00`. Donación `$0.00` → `0,25 × 0,00 = 0,00`.
Mínimo de 0,00 y 15.000,00 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Donacion_Cero:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Donacion_Cero:
  # 0,25 × 0,00 = 0,000; tope 0,15 × 100.000,00 = 15.000,00. Mínimo → $0.00.
  definition result.research_donations_amount equals $0.00
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

#### I02. Un céntimo de donación

`0,25 × 0,01 = 0,0025` → por debajo de medio céntimo, `$0.00`. Es el `$0.01` de la entrada que
todavía no genera deducción.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Un_Centimo:
  # 0,25 × 0,01 = 0,0025 → $0.00 (0,0025 < 0,005).
  definition result.research_donations_amount equals $0.01
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

#### I03. Dos céntimos: mitad exacta al alza

`0,25 × 0,02 = 0,005` exacto, justo medio céntimo → `$0.01` (ADR 003 §3.d.1: mitad al alza; truncar
daría `$0.00`). Es el primer escenario que discrimina redondeo de truncamiento.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Dos_Centimos_Mitad_Al_Alza:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Dos_Centimos_Mitad_Al_Alza:
  # 0,25 × 0,02 = 0,005 exacto → $0.01 (mitad al alza). Truncar daría $0.00.
  definition result.research_donations_amount equals $0.02
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.01
```

#### I04. Tres céntimos: por encima de la mitad

`0,25 × 0,03 = 0,0075` → `$0.01`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Tres_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Tres_Centimos:
  # 0,25 × 0,03 = 0,0075 → $0.01.
  definition result.research_donations_amount equals $0.03
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.01
```

#### I05. Cuatro euros: el 25 % exacto en el primer euro

`0,25 × 4,00 = 1,00` exacto → `$1.00`. Fija el coeficiente `25%` sin fracción de céntimo: un módulo
que aplicara el 15 % del mecenazgo daría `$0.60`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuatro_Euros_25_Exacto:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuatro_Euros_25_Exacto:
  # 0,25 × 4,00 = 1,00 exacto → $1.00. Con el 15 % daría $0.60.
  definition result.research_donations_amount equals $4.00
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1.00
```

### 2.2 Un solo redondeo en el producto

#### I06. `$1,234.50` → `308,625`

`0,25 × 1.234,50 = 308,625` exacto → `$308.63` (mitad al alza). Truncar daría `$308.62`, y el tope
de `15.000,00` no interviene.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Redondeo_Mitad_Exacta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Redondeo_Mitad_Exacta:
  # 0,25 × 1.234,50 = 308,625 → $308.63 (mitad al alza; truncar daría $308.62).
  definition result.research_donations_amount equals $1,234.50
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $308.63
```

#### I07. `$1,000.10` → `250,025`

`0,25 × 1.000,10 = 250,025` exacto → `$250.03`; truncar daría `$250.02`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Redondeo_Mitad_Exacta_Alta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Redondeo_Mitad_Exacta_Alta:
  # 0,25 × 1.000,10 = 250,025 → $250.03 (truncar daría $250.02).
  definition result.research_donations_amount equals $1,000.10
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $250.03
```

#### I08. Producto exacto al céntimo

`0,25 × 1.234,56 = 308,64` exacto → `$308.64`: la fracción de céntimo no depende del caso de I06.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Producto_Exacto_Al_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Producto_Exacto_Al_Centimo:
  # 0,25 × 1.234,56 = 308,64 exacto → $308.64.
  definition result.research_donations_amount equals $1,234.56
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $308.64
```

### 2.3 El tope es el 15 % de la cuota íntegra autonómica

Cuota `$4,400.00` → tope `0,15 × 4.400,00 = 660,00`: el mismo umbral de 660 euros del backlog, aquí
alcanzado por el 15 % del art. 5 y no por el tope del art. 5 bis. Discrimina el coeficiente del tope
(si el módulo aplicara el 25 % a la cuota, el tope sería 1.100,00).

#### I09. Donación que da exactamente el tope (`$2,640.00`)

`0,25 × 2.640,00 = 660,00` = tope. «hasta el límite» incluye el límite → `$660.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Tope_Exacto_660:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Tope_Exacto_660:
  # Tope: 0,15 × 4.400,00 = 660,00. Donación 2.640,00 → 0,25 × 2.640,00 = 660,00 →
  # $660.00 (el límite se aplica íntegro, ADR 003 §1.2).
  definition result.research_donations_amount equals $2,640.00
  definition result.regional_gross_tax equals $4,400.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $660.00
```

#### I10. Un céntimo por debajo del tope (`$2,639.96`)

`0,25 × 2.639,96 = 659,99` → `$659.99`. Sin recorte.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Tope_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Tope_Menos_Un_Centimo:
  # 0,25 × 2.639,96 = 659,99 < 660,00 → $659.99.
  definition result.research_donations_amount equals $2,639.96
  definition result.regional_gross_tax equals $4,400.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $659.99
```

#### I11. Un céntimo por encima del tope (`$2,640.04`)

`0,25 × 2.640,04 = 660,01` → el tope recorta → `$660.00`. Sin tope sería `$660.01`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Tope_Mas_Un_Centimo:
  # 0,25 × 2.640,04 = 660,01 > 660,00 → $660.00. Sin `min` sería $660.01.
  definition result.research_donations_amount equals $2,640.04
  definition result.regional_gross_tax equals $4,400.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $660.00
```

### 2.4 La frontera del 15 % sobre una cuota de `$10,000.00` (tope `$1,500.00`)

#### I12. Deducción `1.499,99` (`S = $5,999.96`)

`0,25 × 5.999,96 = 1.499,99` < `1.500,00` → `$1,499.99`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Menos_Un_Centimo:
  # Tope 0,15 × 10.000,00 = 1.500,00; 0,25 × 5.999,96 = 1.499,99 → $1,499.99.
  definition result.research_donations_amount equals $5,999.96
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,499.99
```

#### I13. Deducción igual al tope (`S = $6,000.00`)

`0,25 × 6.000,00 = 1.500,00` = tope → `$1,500.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Exacto:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Exacto:
  # 0,25 × 6.000,00 = 1.500,00 = tope → $1,500.00.
  definition result.research_donations_amount equals $6,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,500.00
```

#### I14. Deducción un céntimo por encima del tope (`S = $6,000.04`)

`0,25 × 6.000,04 = 1.500,01` → recortado → `$1,500.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Mas_Un_Centimo:
  # 0,25 × 6.000,04 = 1.500,01 → tope 1.500,00 → $1,500.00.
  definition result.research_donations_amount equals $6,000.04
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,500.00
```

#### I15. Exceso grande sobre el tope (`S = $60,000.00`)

`0,25 × 60.000,00 = 15.000,00`, diez veces el tope → `$1,500.00`. Es donde un `min` ausente se ve de
un vistazo (`$15,000.00`).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Exceso_Grande:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Tope_Exceso_Grande:
  # 0,25 × 60.000,00 = 15.000,00 con tope 1.500,00 → $1,500.00. Sin `min`, $15,000.00.
  definition result.research_donations_amount equals $60,000.00
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,500.00
```

#### I16. El producto queda bajo el tope aunque el redondeo lo lleve al tope (`S = $5,999.99`)

`0,25 × 5.999,99 = 1.499,9975`: menor que `1.500,00` en exacto, de modo que el `min` no recorta, y al
redondear a céntimos da `$1,500.00`. Fija que el tope se compara **antes** de redondear y que
`1.499,9975` sube al céntimo siguiente.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Producto_Bajo_Tope_Redondea_Al_Tope:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Producto_Bajo_Tope_Redondea_Al_Tope:
  # 0,25 × 5.999,99 = 1.499,9975 < tope 1.500,00 → sin recorte → $1,500.00 al redondear.
  definition result.research_donations_amount equals $5,999.99
  definition result.regional_gross_tax equals $10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,500.00
```

### 2.5 Cuota cero, cuota negativa, donación negativa y falta de certificado

#### I17. Cuota íntegra autonómica nula

Tope `0,15 × 0,00 = 0,00`; donación `$1,000.00` → `min(250,00; 0,00) = 0,00` → `$0.00`. Sin tope el
módulo daría `$250.00`. Es el punto `0` del umbral del 15 % de la cuota.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Nula:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Nula:
  # Tope 0,15 × 0,00 = 0,00 con donación 1.000,00 → $0.00.
  definition result.research_donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

#### I18. Cuota de seis céntimos: el tope en su punto fraccionario

`0,15 × 0,06 = 0,009` → `min(250,00; 0,009) = 0,009` → `$0.01` (la tercera cifra decimal es 9, sube).
Fija que el tope se convierte a céntimos una sola vez y no se trunca a `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Seis_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Seis_Centimos:
  # 0,15 × 0,06 = 0,009 → $0.01. Truncar daría $0.00.
  definition result.research_donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $0.06
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.01
```

#### I19. Cuota íntegra negativa (`negative_money`)

`0,15 × -10.000,00 = -1.500,00`; `min(250,00; -1.500,00) = -1.500,00` y el suelo de ADR 003 §4.1 lo
lleva a `$0.00`. Una minoración de la cuota no puede ser negativa.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Negativa:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Negativa:
  # Tope 0,15 × (-10.000,00) = -1.500,00; el mínimo es negativo y el suelo lo lleva a $0.00.
  definition result.research_donations_amount equals $1,000.00
  definition result.regional_gross_tax equals -$10,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

#### I20. Donación negativa (`negative_money`)

`0,25 × -1.000,00 = -250,00`; `min(-250,00; 15.000,00) = -250,00` y el suelo → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Donacion_Negativa:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Donacion_Negativa:
  # 0,25 × (-1.000,00) = -250,00 → $0.00 por el suelo de la deducción (ADR 003 §4.1).
  definition result.research_donations_amount equals -$1,000.00
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $0.00
```

#### I21. Sin certificado del art. 5.2

Con donación de `$10,000.00` y cuota de `$100,000.00` la deducción sería `2.500,00`; el apartado 2
exige el certificado de la entidad donataria, así que sin él la deducción es `$0.00` (no reducida).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Sin_Certificado:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Sin_Certificado:
  # Art. 5.2: sin certificado no hay deducción. Con certificado serían 0,25 × 10.000,00 = 2.500,00.
  definition result.research_donations_amount equals $10,000.00
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals false
  assertion result.research_donations_deduction = $0.00
```

#### I22. Con certificado: el 25 % del art. 5.1 sin tope que muerda

`0,25 × 10.000,00 = 2.500,00` < `15.000,00` → `$2,500.00`. Es el contraste directo de I21.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Con_Certificado:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Con_Certificado:
  # 0,25 × 10.000,00 = 2.500,00 con tope 15.000,00 → $2,500.00.
  definition result.research_donations_amount equals $10,000.00
  definition result.regional_gross_tax equals $100,000.00
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $2,500.00
```

### 2.6 El tope del 15 % de la cuota se compone en `decimal` y se convierte una sola vez

Art. 5.1: «hasta el límite del 15% de la cuota íntegra autonómica». La cuota llega como
`regional_gross_tax` y el 15 % de una cuota con céntimos casi nunca es un importe de dos decimales,
de modo que ADR 003 §3.d.1 manda arrastrar el producto en `decimal` y redondear una sola vez a
`money`. Los casos de 2.4 usan una cuota entera (`$10,000.00`), cuyo tope `$1,500.00` no tiene
fracción; los dos siguientes usan cuotas con céntimos, donde redondear o truncar el tope cambia el
importe esperado y el caso discrimina.

#### I23. Cuota `$10,000.10`: el tope es `$1,500.02`, no `$1,500.01`

`0,15 × 10.000,10 = 1.500,015`, y medio céntimo va al alza (ADR 003 §3.d.1) → tope `$1,500.02`;
truncar daría `1.500,01`. Donación `$6,000.08`: `0,25 × 6.000,08 = 1.500,02`, exactamente el tope,
que se aplica íntegro porque «hasta el límite» es `<=` (ADR 003 §1.2) → `$1,500.02`. Con un tope
truncado el `min` daría `$1,500.01`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Fraccionaria_Mitad_Al_Alza:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Fraccionaria_Mitad_Al_Alza:
  # 0,15 × 10.000,10 = 1.500,015 → tope $1,500.02 (truncar daría $1,500.01);
  # 0,25 × 6.000,08 = 1.500,02 = tope → $1,500.02.
  definition result.research_donations_amount equals $6,000.08
  definition result.regional_gross_tax equals $10,000.10
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,500.02
```

#### I24. Cuota `$12,345.67`: el tope `$1,851.85` sí muerde

`0,15 × 12.345,67 = 1.851,8505` → `$1,851.85`. Donación `$8,000.00`: `0,25 × 8.000,00 = 2.000,00`,
por encima del tope → `$1,851.85`. Sin el tope la salida sería `$2,000.00`, así que el caso
discrimina las dos lecturas.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Investigacion_Cuota_Fraccionaria_Tope_Muerde:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsResearchDonationsDeduction

scope Test_Oracle_W2IB08_Investigacion_Cuota_Fraccionaria_Tope_Muerde:
  # Tope 0,15 × 12.345,67 = 1.851,8505 → $1,851.85; 0,25 × 8.000,00 = 2.000,00 → $1,851.85.
  definition result.research_donations_amount equals $8,000.00
  definition result.regional_gross_tax equals $12,345.67
  definition result.requirements_met equals true
  assertion result.research_donations_deduction = $1,851.85
```

## 3. Art. 5 bis — `BalearicIslandsCulturalPatronageDeduction`

Las dos salidas se aseveran en todos los casos. En los casos de donación pura se entrega
`contract_days = 365` (factor 1: el artículo solo prorratea cesiones de uso y comodatos de duración
inferior a un año). La base imponible total es `general_tax_base + savings_tax_base`.

### 3.1 Suelo, primer céntimo y el 15 %

#### C01. Importe nulo

`0,15 × 0,00 = 0,00` y `0,25 × 0,00 = 0,00`; base `0,00 + 0,00 = 0,00` ≤ `33.000,00`; sin proyecto
propio. Las dos salidas a `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Cero:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Cero:
  # 0,15 × 0,00 = 0,00 y 0,25 × 0,00 = 0,00; base total 0,00 ≤ 33.000,00; sin proyecto propio.
  definition result.cultural_patronage_amount equals $0.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C02. Tres céntimos: por debajo del primer céntimo de deducción

`0,15 × 0,03 = 0,0045` → `$0.00`. Es el punto `0` del umbral `15 %` en la magnitud de entrada.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tres_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tres_Centimos:
  # 0,15 × 0,03 = 0,0045 → $0.00.
  definition result.cultural_patronage_amount equals $0.03
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C03. Cuatro céntimos: el primer céntimo de deducción

`0,15 × 0,04 = 0,006` → `$0.01`. Con C02 fija la frontera `$0.00` / `$0.01` de la salida.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Cuatro_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Cuatro_Centimos:
  # 0,15 × 0,04 = 0,006 → $0.01.
  definition result.cultural_patronage_amount equals $0.04
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.01
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C04. Diez céntimos: mitad exacta al alza

`0,15 × 0,10 = 0,015` exacto → `$0.02` (truncar daría `$0.01`).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Diez_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Diez_Centimos:
  # 0,15 × 0,10 = 0,015 → $0.02 (truncar daría $0.01).
  definition result.cultural_patronage_amount equals $0.10
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.02
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C05. Un euro: el 15 % exacto

`0,15 × 1,00 = 0,15` exacto → `$0.15`. Con el 25 % daría `$0.25`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Un_Euro:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Un_Euro:
  # 0,15 × 1,00 = 0,15 exacto → $0.15.
  definition result.cultural_patronage_amount equals $1.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.15
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

### 3.2 Redondeo único del 15 %

#### C06. `$1,234.50` → `185,175`

`0,15 × 1.234,50 = 185,175` → `$185.18` (mitad al alza; truncar daría `$185.17`).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Redondeo_Mitad_Exacta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Redondeo_Mitad_Exacta:
  # 0,15 × 1.234,50 = 185,175 → $185.18 (mitad al alza; truncar daría $185.17).
  definition result.cultural_patronage_amount equals $1,234.50
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $185.18
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C07. `$1,000.10` → `150,015`

`0,15 × 1.000,10 = 150,015` exacto → `$150.02`; truncar daría `$150.01`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Redondeo_Mitad_Exacta_Alta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Redondeo_Mitad_Exacta_Alta:
  # 0,15 × 1.000,10 = 150,015 → $150.02 (truncar daría $150.01).
  definition result.cultural_patronage_amount equals $1,000.10
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.02
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

### 3.3 El tope de 660 euros del apartado 2

`0,15 × A = 660,00` ⇔ `A = 4.400,00`.

#### C08. Un céntimo por debajo del tope (`A = $4,399.93`)

`0,15 × 4.399,93 = 659,9895` → `$659.99`. El `min` no recorta.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Menos_Un_Centimo:
  # 0,15 × 4.399,93 = 659,9895 → $659.99 < 660,00.
  definition result.cultural_patronage_amount equals $4,399.93
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $659.99
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C09. Tope exacto (`A = $4,400.00`)

`0,15 × 4.400,00 = 660,00` = tope → `$660.00`. El límite pertenece al tramo inferior y se aplica
íntegro (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Exacto:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Exacto:
  # 0,15 × 4.400,00 = 660,00 = tope → $660.00.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C10. Un céntimo por encima del tope (`A = $4,400.07`)

`0,15 × 4.400,07 = 660,0105` → recortado a `660,00` → `$660.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Mas_Un_Centimo:
  # 0,15 × 4.400,07 = 660,0105 → $660.00. Sin `min` sería $660.01.
  definition result.cultural_patronage_amount equals $4,400.07
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C11. Exceso grande: `A = $100,000.00`

`0,15 × 100.000,00 = 15.000,00` → `$660.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Exceso_Grande:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_660_Exceso_Grande:
  # 0,15 × 100.000,00 = 15.000,00 con tope 660,00 → $660.00.
  definition result.cultural_patronage_amount equals $100,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

### 3.4 El límite de base imponible del apartado 3 (33.000 / 52.800 euros)

Con `A = $1,000.00` la deducción del 15 % es `150,00`, de modo que lo único que mueve el resultado es
el límite de renta.

#### C12. Individual, base total `$32,999.99` (`u − 0,01`)

`0,15 × 1.000,00 = 150,00`; `32.999,99 ≤ 33.000,00` cumple → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Ind_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Ind_Menos_Un_Centimo:
  # 20.000,00 + 12.999,99 = 32.999,99 ≤ 33.000,00 → $150.00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C13. Individual, base total `$33,000.00` (`u`)

«no exceda de» es `<=` (ADR 003 §1.1): el valor exacto cumple → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Ind_Exacta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Ind_Exacta:
  # 20.000,00 + 13.000,00 = 33.000,00, no excede → $150.00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C14. Individual, base total `$33,000.01` (`u + 0,01`)

Excede → sin deducción: `$0.00` (no `$150.00`).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Ind_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Ind_Mas_Un_Centimo:
  # 20.000,00 + 13.000,01 = 33.000,01 excede el límite individual → $0.00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C15. Conjunta, base total `$52,800.00` (`u`)

`30.000,00 + 22.800,00 = 52.800,00` ≤ `52.800,00` cumple → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Conjunta_Exacta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Conjunta_Exacta:
  # 30.000,00 + 22.800,00 = 52.800,00 ≤ 52.800,00 → $150.00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.00
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C16. Conjunta, base total `$52,799.99` (`u − 0,01`)

`30.000,00 + 22.799,99 = 52.799,99` ≤ `52.800,00` → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Conjunta_Menos_Un_Centimo:
  # 30.000,00 + 22.799,99 = 52.799,99 ≤ 52.800,00 → $150.00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,799.99
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C17. Conjunta, base total `$52,800.01` (`u + 0,01`)

Excede el límite de la conjunta → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_Conjunta_Mas_Un_Centimo:
  # 30.000,00 + 22.800,01 = 52.800,01 excede el límite de la conjunta → $0.00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.01
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C18. El límite depende del modo: base `$40,000.00` en individual

`40.000,00 > 33.000,00` → `$0.00`, aunque esté por debajo del límite de la conjunta.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_40_Mil_Individual:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_40_Mil_Individual:
  # 40.000,00 supera 33.000,00 en individual → $0.00, aunque no llega a 52.800,00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C19. La misma base en conjunta

`40.000,00 ≤ 52.800,00` → `$150.00`. C18 y C19 juntos discriminan el modo de tributación.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_40_Mil_Conjunta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Base_40_Mil_Conjunta:
  # La misma base total de 40.000,00 en conjunta no excede 52.800,00 → $150.00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $150.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

### 3.5 La rama del 25 % y su tope de 1.200 euros (apartado 4)

`0,25 × A = 1.200,00` ⇔ `A = 4.800,00`.

#### C20. Proyecto propio con importe de `$1,000.00`

15 %: `0,15 × 1.000,00 = 150,00` → `$150.00`. 25 %: `0,25 × 1.000,00 = 250,00` → `$250.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Proyecto_Propio_Basico:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Proyecto_Propio_Basico:
  # 0,15 × 1.000,00 = 150,00 y 0,25 × 1.000,00 = 250,00.
  definition result.cultural_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $150.00
  assertion result.cultural_patronage_own_project_deduction = $250.00
```

#### C21. Tope de 1.200 euros: un céntimo por debajo (`A = $4,799.96`)

`0,25 × 4.799,96 = 1.199,99` → `$1,199.99`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_1200_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_1200_Menos_Un_Centimo:
  # 0,25 × 4.799,96 = 1.199,99 < 1.200,00 → $1,199.99.
  definition result.cultural_patronage_amount equals $4,799.96
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $1,199.99
```

#### C22. Tope de 1.200 euros exacto (`A = $4,800.00`)

`0,25 × 4.800,00 = 1.200,00` = tope → `$1,200.00`. La rama del 15 % ya está topeada en `$660.00`
(`0,15 × 4.800,00 = 720,00 > 660,00`), lo que prueba que los dos topes son independientes.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_1200_Exacto:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_1200_Exacto:
  # 0,25 × 4.800,00 = 1.200,00 = tope → $1,200.00; el 15 % da 720,00 → tope 660,00 → $660.00.
  definition result.cultural_patronage_amount equals $4,800.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $1,200.00
```

#### C23. Tope de 1.200 euros: un céntimo por encima (`A = $4,800.04`)

`0,25 × 4.800,04 = 1.200,01` → recortado → `$1,200.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_1200_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_1200_Mas_Un_Centimo:
  # 0,25 × 4.800,04 = 1.200,01 → $1,200.00. Sin `min` sería $1,200.01.
  definition result.cultural_patronage_amount equals $4,800.04
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $1,200.00
```

#### C24. Exceso grande en las dos ramas (`A = $100,000.00`)

15 %: `15.000,00` → `$660.00`. 25 %: `25.000,00` → `$1,200.00`. El 25 % **no** se recorta al tope de
660: es el error que este caso descarta.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Dos_Topes_Exceso_Grande:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Dos_Topes_Exceso_Grande:
  # 0,15 × 100.000,00 = 15.000,00 → $660.00; 0,25 × 100.000,00 = 25.000,00 → $1,200.00.
  definition result.cultural_patronage_amount equals $100,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $1,200.00
```

#### C25. Sin proyecto propio la segunda salida es cero

`A = $100,000.00`, `own_project_of_the_administration = false`: `$660.00` y `$0.00`. Contraste con
C24.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Sin_Proyecto_Propio:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Sin_Proyecto_Propio:
  # Sin proyecto propio solo existe la rama del 15 %: $660.00 y $0.00.
  definition result.cultural_patronage_amount equals $100,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C26. La rama del 25 % no soporta el límite de base imponible

Base total `100.000,00` en individual: excede los dos límites, de modo que la rama del 15 % cae a
`$0.00`, y la del 25 % («no serán aplicables los límites relativos a la base imponible») da
`0,25 × 4.800,00 = 1.200,00` → `$1,200.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Proyecto_Propio_Sin_Limite_De_Base:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Proyecto_Propio_Sin_Limite_De_Base:
  # Base total 100.000,00 > 33.000,00: el 15 % cae a $0.00; el 25 % del apartado 4 no tiene
  # límite de base imponible → 0,25 × 4.800,00 = 1.200,00 → $1,200.00.
  definition result.cultural_patronage_amount equals $4,800.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $1,200.00
```

#### C27. Redondeo único en la rama del 25 %

`0,25 × 1.234,50 = 308,625` → `$308.63` (truncar daría `$308.62`). El 15 % del mismo importe da
`185,175` → `$185.18`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Proyecto_Propio_Redondeo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Proyecto_Propio_Redondeo:
  # 0,15 × 1.234,50 = 185,175 → $185.18; 0,25 × 1.234,50 = 308,625 → $308.63.
  definition result.cultural_patronage_amount equals $1,234.50
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $185.18
  assertion result.cultural_patronage_own_project_deduction = $308.63
```

### 3.6 El prorrateo por días del apartado 2 (umbral de 365 días)

Con `A = $4,400.00` el 15 % es `660,00` exacto, de modo que el factor se lee directamente en la
relación entre la salida y 660,00.

#### C28. `364 días` (`u − 1`): sí prorratea

`660,00 × 364 ÷ 365 = 240.240 ÷ 365 = 658,1917808…` → `$658.19`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_364_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_364_Dias:
  # 0,15 × 4.400,00 = 660,00; × 364 ÷ 365 = 658,1917808… → $658.19.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 364
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $658.19
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C29. `365 días` (`u`): no prorratea

Factor `365 ÷ 365 = 1` exacto → `$660.00`. «inferior a un año» es `<` (ADR 003 §1.1): el valor
exacto queda fuera del prorrateo.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_365_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_365_Dias:
  # 365 ÷ 365 = 1 → 0,15 × 4.400,00 = 660,00 → $660.00. Contraste con C28 (364 días).
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C30. `366 días` (`u + 1`): la fracción se acota en 1

`366 ÷ 365 = 1,00273…`, acotado a `1` → `$660.00`. Sin la cota superior sería `$661.81`, que es más
que el tope legal del ejercicio.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_366_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_366_Dias:
  # 366 ÷ 365 = 1,00273…, acotado a 1 → $660.00. Sin cota: 661,81.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 366
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $660.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C31. `0 días` (`zero_divisor`)

Factor `0 ÷ 365 = 0` → `$0.00`, sin excepción: el divisor es el año del período, no `contract_days`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_Cero_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_Cero_Dias:
  # 0 ÷ 365 = 0 → $0.00. El divisor protegido es 365, no los días de contrato.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C32. Días negativos (`negative_money`)

`-10 ÷ 365` es negativo y la fracción se acota en `[0, 1]` → factor 0 → `$0.00`. Un módulo que no
acotara devolvería una deducción negativa, que el suelo también llevaría a `$0.00`, así que el valor
esperado es el mismo por las dos vías.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Dias_Negativos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Dias_Negativos:
  # -10 ÷ 365 acotado en [0, 1] → 0 → $0.00.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals -10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C33. Un día de comodato

`660,00 × 1 ÷ 365 = 1,808219…` → `$1.81`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_Un_Dia:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_Un_Dia:
  # 660,00 × 1 ÷ 365 = 1,808219… → $1.81.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $1.81
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C34. `182 días`: 329,0958… → `$329.10`

`660,00 × 182 ÷ 365 = 120.120 ÷ 365 = 329,0958904…` → `$329.10`. Un céntimo por debajo de la mitad
exacta del período (182,5 días).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_182_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_182_Dias:
  # 660,00 × 182 ÷ 365 = 329,0958904… → $329.10.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 182
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $329.10
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C35. `183 días`: 330,9041… → `$330.90`

`660,00 × 183 ÷ 365 = 120.780 ÷ 365 = 330,9041096…` → `$330.90`. Con C34, la frontera de la mitad
del período (`2 × 183 = 366 ≥ 365`, ADR 003 §2.3).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_183_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_183_Dias:
  # 660,00 × 183 ÷ 365 = 330,9041096… → $330.90.
  definition result.cultural_patronage_amount equals $4,400.00
  definition result.contract_days equals 183
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $330.90
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C36. El tope de 660 también se prorratea (ADR 007 §12) (`A = $30,000.00`, `182 días`)

**Corrección del Integrador (ADR 007 §12):** el Manual práctico de la AEAT prorratea también el límite máximo de 660 euros en las cesiones y comodatos de menos de un año, así que el importe esperado es el del tope prorrateado, `$329.10`, y no la lectura original de abajo.

La lectura anterior, que queda superada por la corrección de arriba y se conserva como rastro del
cambio: `0,15 × 30.000,00 = 4.500,00`; `× 182 ÷ 365 = 2.243,8356164…`, muy por encima de 660,00, así que el
tope queda en `$660.00`. Si el módulo prorrateara el tope (`660,00 × 182 ÷ 365 = 329,10`) daría
`$329.10`: es el escenario que discrimina las dos lecturas. Frente a ella, el texto prorratea «esta
deducción» sobre las cuantías, no el límite, que es «por ejercicio»; la lectura que el fichero
ejecuta —y la que la AEAT publica— es la del tope prorrateado, `$329.10`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_Prorrateado:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Tope_Prorrateado:
  # 0,15 × 30.000,00 × 182 ÷ 365 = 2.243,8356…, por encima del tope prorrateado
  # 660,00 × 182 ÷ 365 = 329,1015… → $329.10 (ADR 007 §12, Manual práctico de la AEAT: para cesiones y comodatos de menos de un año «el límite máximo […] se debe prorratear en función del número de días del periodo anual»). Corrección del Integrador.
  definition result.cultural_patronage_amount equals $30,000.00
  definition result.contract_days equals 182
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $329.10
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C37. El prorrateo también alcanza a la rama del 25 %

`A = $4,800.00`, `182 días`, proyecto propio: el 15 % es `0,15 × 4.800,00 = 720,00`, que prorrateado
da `720,00 × 182 ÷ 365 = 359,0136986…` → `$359.01`; el 25 % es `1.200,00 × 182 ÷ 365 =
598,3561643…` → `$598.36`. «sin perjuicio del resto de las condiciones del apartado 2» somete las dos
ramas al prorrateo.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_Proyecto_Propio:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Prorrateo_Proyecto_Propio:
  # 0,15 × 4.800,00 = 720,00 × 182 ÷ 365 = 359,0136…, por encima del tope prorrateado
  # 660,00 × 182 ÷ 365 = 329,1015… → $329.10 (ADR 007 §12, Manual práctico de la AEAT: para cesiones y comodatos de menos de un año «el límite máximo […] se debe prorratear en función del número de días del periodo anual»). Corrección del Integrador;
  # 0,25 × 4.800,00 = 1.200,00 × 182 ÷ 365 = 598,3561… → $598.36.
  definition result.cultural_patronage_amount equals $4,800.00
  definition result.contract_days equals 182
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $329.10
  assertion result.cultural_patronage_own_project_deduction = $598.36
```

### 3.7 Entradas fuera de dominio (`negative_money`)

#### C38. Importe negativo sin proyecto propio

`0,15 × -1.000,00 = -150,00` → suelo → `$0.00`; la segunda salida no se calcula → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Negativo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Negativo:
  # 0,15 × (-1.000,00) = -150,00 → $0.00 por el suelo de la deducción.
  definition result.cultural_patronage_amount equals -$1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals false
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C39. Importe negativo con proyecto propio

`0,25 × -1.000,00 = -250,00` → `$0.00`; tampoco la rama del 25 % puede ser negativa.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Negativo_Proyecto_Propio:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Negativo_Proyecto_Propio:
  # 0,25 × (-1.000,00) = -250,00 → $0.00.
  definition result.cultural_patronage_amount equals -$1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

#### C40. Importe y días negativos a la vez

Las dos entradas fuera de dominio a la vez: factor 0 y producto negativo acotado → `$0.00` en las
dos salidas.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Y_Dias_Negativos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsCulturalPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Cultural_Importe_Y_Dias_Negativos:
  # Factor 0 (-10 ÷ 365 acotado) y producto negativo: $0.00 en las dos salidas.
  definition result.cultural_patronage_amount equals -$1,000.00
  definition result.contract_days equals -10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.own_project_of_the_administration equals true
  assertion result.cultural_patronage_deduction = $0.00
  assertion result.cultural_patronage_own_project_deduction = $0.00
```

## 4. Art. 5 ter — `BalearicIslandsSportsPatronageDeduction`

Misma estructura que la rama del 15 % del art. 5 bis, sin la rama del 25 %.

### 4.1 Suelo, primer céntimo y el 15 %

#### D01. Importe nulo

`0,15 × 0,00 = 0,00`; base `0,00` cumple → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Importe_Cero:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Importe_Cero:
  # 0,15 × 0,00 = 0,00 → $0.00.
  definition result.sports_patronage_amount equals $0.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

#### D02. Tres céntimos: por debajo del primer céntimo

`0,15 × 0,03 = 0,0045` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tres_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tres_Centimos:
  # 0,15 × 0,03 = 0,0045 → $0.00.
  definition result.sports_patronage_amount equals $0.03
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

#### D03. Cuatro céntimos: el primer céntimo de deducción

`0,15 × 0,04 = 0,006` → `$0.01`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Cuatro_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Cuatro_Centimos:
  # 0,15 × 0,04 = 0,006 → $0.01.
  definition result.sports_patronage_amount equals $0.04
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.01
```

#### D04. Diez céntimos: mitad exacta al alza

`0,15 × 0,10 = 0,015` → `$0.02` (truncar `$0.01`).

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Diez_Centimos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Diez_Centimos:
  # 0,15 × 0,10 = 0,015 → $0.02.
  definition result.sports_patronage_amount equals $0.10
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.02
```

#### D05. Un euro: el 15 % exacto

`0,15 × 1,00 = 0,15` → `$0.15`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Un_Euro:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Un_Euro:
  # 0,15 × 1,00 = 0,15 exacto → $0.15.
  definition result.sports_patronage_amount equals $1.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.15
```

### 4.2 Redondeo único del 15 %

#### D06. `$1,234.50` → `185,175` → `$185.18`

Mitad exacta al alza; truncar daría `$185.17`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Redondeo_Mitad_Exacta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Redondeo_Mitad_Exacta:
  # 0,15 × 1.234,50 = 185,175 → $185.18 (truncar daría $185.17).
  definition result.sports_patronage_amount equals $1,234.50
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $185.18
```

#### D07. `$1,000.10` → `150,015` → `$150.02`

Mitad exacta al alza; truncar daría `$150.01`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Redondeo_Mitad_Exacta_Alta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Redondeo_Mitad_Exacta_Alta:
  # 0,15 × 1.000,10 = 150,015 → $150.02.
  definition result.sports_patronage_amount equals $1,000.10
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $150.02
```

### 4.3 El tope de 660 euros del apartado 2

#### D08. Un céntimo por debajo (`A = $4,399.93`)

`0,15 × 4.399,93 = 659,9895` → `$659.99`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Menos_Un_Centimo:
  # 0,15 × 4.399,93 = 659,9895 → $659.99.
  definition result.sports_patronage_amount equals $4,399.93
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $659.99
```

#### D09. Tope exacto (`A = $4,400.00`)

`0,15 × 4.400,00 = 660,00` → `$660.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Exacto:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Exacto:
  # 0,15 × 4.400,00 = 660,00 = tope → $660.00.
  definition result.sports_patronage_amount equals $4,400.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $660.00
```

#### D10. Un céntimo por encima (`A = $4,400.07`)

`0,15 × 4.400,07 = 660,0105` → `$660.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Mas_Un_Centimo:
  # 0,15 × 4.400,07 = 660,0105 → $660.00.
  definition result.sports_patronage_amount equals $4,400.07
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $660.00
```

#### D11. Exceso grande (`A = $100,000.00`)

`0,15 × 100.000,00 = 15.000,00` → `$660.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Exceso_Grande:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_660_Exceso_Grande:
  # 0,15 × 100.000,00 = 15.000,00 → tope 660,00 → $660.00.
  definition result.sports_patronage_amount equals $100,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $660.00
```

### 4.4 El límite de base imponible del apartado 3

#### D12. Individual `$32,999.99` (`u − 0,01`)

`0,15 × 1.000,00 = 150,00`; cumple → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Ind_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Ind_Menos_Un_Centimo:
  # 20.000,00 + 12.999,99 = 32.999,99 ≤ 33.000,00 → $150.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $12,999.99
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $150.00
```

#### D13. Individual `$33,000.00` (`u`)

«no exceda de» es `<=` → cumple → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Ind_Exacta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Ind_Exacta:
  # 20.000,00 + 13.000,00 = 33.000,00, no excede → $150.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $150.00
```

#### D14. Individual `$33,000.01` (`u + 0,01`)

Excede → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Ind_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Ind_Mas_Un_Centimo:
  # 20.000,00 + 13.000,01 = 33.000,01 excede → $0.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

#### D15. Conjunta `$52,799.99` (`u − 0,01`)

`30.000,00 + 22.799,99 = 52.799,99` ≤ `52.800,00` → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Conjunta_Menos_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Conjunta_Menos_Un_Centimo:
  # 30.000,00 + 22.799,99 = 52.799,99 ≤ 52.800,00 → $150.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,799.99
  definition result.filing_mode equals Joint
  assertion result.sports_patronage_deduction = $150.00
```

#### D16. Conjunta `$52,800.00` (`u`)

`30.000,00 + 22.800,00 = 52.800,00` → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Conjunta_Exacta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Conjunta_Exacta:
  # 30.000,00 + 22.800,00 = 52.800,00 ≤ 52.800,00 → $150.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.00
  definition result.filing_mode equals Joint
  assertion result.sports_patronage_deduction = $150.00
```

#### D17. Conjunta `$52,800.01` (`u + 0,01`)

Excede → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Conjunta_Mas_Un_Centimo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_Conjunta_Mas_Un_Centimo:
  # 30.000,00 + 22.800,01 = 52.800,01 excede → $0.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $22,800.01
  definition result.filing_mode equals Joint
  assertion result.sports_patronage_deduction = $0.00
```

#### D18. El límite depende del modo: base `$40,000.00` en las dos modalidades

En individual `40.000,00 > 33.000,00` → `$0.00`; en conjunta `40.000,00 ≤ 52.800,00` → `$150.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_40_Mil_Individual:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_40_Mil_Individual:
  # 40.000,00 > 33.000,00 en individual → $0.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_40_Mil_Conjunta:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Base_40_Mil_Conjunta:
  # La misma base de 40.000,00 en conjunta ≤ 52.800,00 → $150.00.
  definition result.sports_patronage_amount equals $1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.sports_patronage_deduction = $150.00
```

### 4.5 Prorrateo y entradas fuera de dominio

#### D19. `0 días` (`zero_divisor`)

Factor 0 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Prorrateo_Cero_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Prorrateo_Cero_Dias:
  # 0 ÷ 365 = 0 → $0.00.
  definition result.sports_patronage_amount equals $4,400.00
  definition result.contract_days equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

#### D20. Días negativos (`negative_money`)

Factor acotado en 0 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Dias_Negativos:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Dias_Negativos:
  # -10 ÷ 365 acotado en [0, 1] → 0 → $0.00.
  definition result.sports_patronage_amount equals $4,400.00
  definition result.contract_days equals -10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

#### D21. `364 días`: sí prorratea

`660,00 × 364 ÷ 365 = 658,1917808…` → `$658.19`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Prorrateo_364_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Prorrateo_364_Dias:
  # 660,00 × 364 ÷ 365 = 658,1917808… → $658.19.
  definition result.sports_patronage_amount equals $4,400.00
  definition result.contract_days equals 364
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $658.19
```

#### D22. `366 días`: la fracción se acota en 1

`366 ÷ 365 = 1,00273…` → 1 → `$660.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Prorrateo_366_Dias:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Prorrateo_366_Dias:
  # 366 ÷ 365 = 1,00273… acotado a 1 → $660.00.
  definition result.sports_patronage_amount equals $4,400.00
  definition result.contract_days equals 366
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $660.00
```

#### D23. El tope de 660 también se prorratea (ADR 007 §12) (`A = $30,000.00`, `182 días`)

**Corrección del Integrador (ADR 007 §12):** el Manual práctico de la AEAT prorratea también el límite máximo de 660 euros en las cesiones y comodatos de menos de un año, así que el importe esperado es el del tope prorrateado, `$329.10`, y no la lectura original de abajo.

`0,15 × 30.000,00 = 4.500,00`; `× 182 ÷ 365 = 2.243,8356164…` → tope `$660.00`. Prorratear el tope
daría `$329.10`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_Prorrateado:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Tope_Prorrateado:
  # 0,15 × 30.000,00 × 182 ÷ 365 = 2.243,8356…, por encima del tope prorrateado
  # 660,00 × 182 ÷ 365 = 329,1015… → $329.10 (ADR 007 §12, Manual práctico de la AEAT: para cesiones y comodatos de menos de un año «el límite máximo […] se debe prorratear en función del número de días del periodo anual»). Corrección del Integrador.
  definition result.sports_patronage_amount equals $30,000.00
  definition result.contract_days equals 182
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $329.10
```

#### D24. Importe negativo (`negative_money`)

`0,15 × -1.000,00 = -150,00` → suelo → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Importe_Negativo:
  output result scope BalearicIslands_cultural_and_research_donations_deductions.BalearicIslandsSportsPatronageDeduction

scope Test_Oracle_W2IB08_Mecenazgo_Deportivo_Importe_Negativo:
  # 0,15 × (-1.000,00) = -150,00 → $0.00 por el suelo de la deducción.
  definition result.sports_patronage_amount equals -$1,000.00
  definition result.contract_days equals 365
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sports_patronage_deduction = $0.00
```

## 5. Cobertura y lo que este fichero no prueba

| Artículo | *Scope* | Casos | Umbrales cruzados |
| :--- | :--- | :--- | :--- |
| 5 | `BalearicIslandsResearchDonationsDeduction` | I01-I24 (24) | `25 %`, `15 %` de la cuota, `$660.00` (tope del 15 % de `$4,400.00`), `$1,500.00`, `$1,500.02` (I23), `$1,851.85` (I24) |
| 5 bis | `BalearicIslandsCulturalPatronageDeduction` | C01-C40 (40) | `15 %`, `25 %`, `$660.00`, `$1,200.00`, `$33,000.00`, `$52,800.00`, `365 días` |
| 5 ter | `BalearicIslandsSportsPatronageDeduction` | D01-D24 (25 escenarios; D18 se prueba en las dos modalidades) | `15 %`, `$660.00`, `$33,000.00`, `$52,800.00`, `365 días` |

No hay escala autonómica en este ticket: el art. 5 no transcribe ningún cuadro de tramos y el tope
del 15 % se mide sobre la cuota íntegra autonómica **ya calculada** (`regional_gross_tax`, W2-IB-01),
cuyos tramos y cuya columna «cuota íntegra» se prueban en W2-IB-01. Lo que aquí se fija es que ese
15 % se aplica sobre el total recibido y no sobre una de sus partes (I13, I14, I17).

No hay listas ni fechas en la interfaz congelada, así que las clases `empty_and_singleton_list` y
`boundary_dates` no pertenecen a este ticket: los tres *scopes* reciben importes, un `integer` de
días, dos bases, un enumerado de modo de tributación y un booleano. La única entrada que no es un
importe, `contract_days`, es donde se juegan `zero_divisor` (C31, D19) y `negative_money` (C32, C40,
D20), y `filing_mode` cubre las dos modalidades en las cuatro fronteras de base imponible (C12-C19,
D12-D18).

Fuera del alcance por texto: «la deducción no se puede aplicar a más de tres ejercicios» (art. 5 bis.2
y 5 ter.2) es una restricción plurianual que no cabe en una liquidación anual y que ningún campo de
la `catala-metadata` recoge; los dos *scopes* solo reciben los días de un contrato. Lo mismo ocurre
con el certificado y la resolución del art. 5.2, que entran como hecho del llamador
(`requirements_met`, I21-I22), y con la incompatibilidad del art. 5 quater.3 con el art. 5 bis, que
declara el fragmento como `incompatibilities` y no como entrada de este *scope*.
