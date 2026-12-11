> Using CastileLaMancha_relocation_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CM-11 Deducción por traslado de vivienda habitual (art. 12 quater)

**Oracle ciego.** Cada valor esperado de este fichero está calculado **a mano** desde el texto
legal fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso
falla, el hallazgo es que la implementación (o la `catala-metadata` congelada) no reproduce el BOE,
y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (norma `BOE-A-2014-1368`,
commit `48d5294f256160c6c3bca73b014a17696f623da0`), artículo **12 quater**, apartados 1 (líneas
521-531) y 2 (línea 533). La interfaz que se prueba es la `catala-metadata` congelada por el Planner
en `docs/wave2_backlog/castilla_la_mancha.json`, con huella
`ff401a912c40e49d23fd95012568fedd8403ccea00ed5511a36b71969c1e842e`: un solo *scope*
(`CastileLaManchaRelocationDeduction`) con cinco entradas, tres internos y una salida.

## 0. Texto literal del artículo (cita del BOE, sin resumir)

### Art. 12 quater (líneas 521-534)

```text
###### Artículo 12 quater. Deducción por traslado de vivienda habitual.

1\. El contribuyente podrá deducirse 500 euros en la cuota íntegra autonómica en el periodo impositivo en el que se produzca el cambio de residencia, así como en el siguiente, por los gastos ocasionados al trasladar la residencia habitual por motivos laborales a un municipio de Castilla-La Mancha de los incluidos en las zonas a que se refiere el artículo 12 de la Ley 2/2021, de 7 de mayo, de Medidas Económicas, Sociales y Tributarias frente a la Despoblación y para el Desarrollo del Medio Rural en Castilla-La Mancha, en las siguientes circunstancias:

a) La base liquidable del periodo impositivo en el que se hubieran comenzado a aplicar las deducciones aludidas en el punto anterior, deberá ser inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

b) El importe de la deducción no podrá exceder de la parte autonómica de la cuota íntegra procedente de los rendimientos del trabajo y de las actividades económicas del ejercicio en que resulte aplicable la deducción.

c) En el supuesto de tributación conjunta, la deducción de 500 euros se aplicará, en cada uno de los periodos impositivos en que sea aplicable la deducción, por cada uno de los contribuyentes que traslade su residencia en los términos anteriormente comentados, con el límite de la parte autonómica de la cuota íntegra procedente de rendimientos del trabajo y de actividades económicas que corresponda a los contribuyentes que generen derecho a la aplicación de la deducción.

d) Para consolidar el derecho a la deducción, es preciso que el contribuyente permanezca en la nueva residencia habitual durante el año en que se produce el traslado y los tres siguientes.

2\. El incumplimiento de cualquiera de los dos requisitos anteriores dará lugar a la devolución de las cantidades deducidas de la cuota íntegra autonómica del ejercicio en que se produzca el incumplimiento, con los correspondientes intereses de demora.
```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 Fórmula

El art. 12 quater.1 da tres piezas y ninguna escala: un importe fijo de **500 euros**, una puerta de
base liquidable (letra a) y un techo de cuota (letra b), y en tributación conjunta el importe fijo se
multiplica por el número de contribuyentes que trasladan su residencia (letra c). Con el suelo `$0`
de ADR 003 §4.1 y **una sola** conversión a `money` (ADR 003 §3.c.1 y §3.d.4):

```
combined_taxable_base = general_taxable_base + savings_taxable_base
income_limit_met     = combined_taxable_base < 22.946,00  si Individual
                       combined_taxable_base < 31.485,00  si Joint
gross_amount         = 500,00 × relocating_taxpayers        (en decimal)
relocation_deduction = si income_limit_met
                         max($0, min(gross_amount, regional_gross_tax_on_employment_and_business_income))
                       si no, $0
```

Los tres importes legales del precepto son la base liquidable comparada, el importe fijo y el techo;
el único que se compone con otro es el importe fijo, y su producto es exacto (500,00 × un entero no
tiene fracción de céntimo), de modo que **ningún caso de este fichero depende de un redondeo**. Esa
es también la razón de que el fichero no contenga casos de medio céntimo: no existen en este
artículo, y fabricarlos supondría inventar una frontera que la ley no tiene.

### 1.2 «Inferior a» deja el valor exacto fuera

La letra a) dice «deberá ser **inferior a** 22.946 euros en tributación individual o a 31.485 euros
en tributación conjunta». «Inferior a U» es `< U` y el valor exacto **no** cumple (ADR 003 §1.1,
fila «inferior a U, menor de U»). Por tanto cada umbral se prueba en `u − 0,01` (cumple), `u` (no
cumple) y `u + 0,01` (no cumple), y se prueba **en los dos modos**, porque el umbral cambia con el
modo: 22.946,00 en conjunta sí cumple y 31.484,99 en individual no.

La magnitud limitada es la **suma** de las dos bases que la metadata recibe (`combined_taxable_base`
es un interno de la spec congelada), no cada una por separado: 11.473,00 + 11.473,00 = 22.946,00 en
individual no cumple aunque ninguno de los dos sumandos llegue solo al umbral (§2, caso
`Individual_Base_Sum_Not_Parts`).

### 1.3 El techo de la letra b) es de la cuota, y se aplica después del producto

La letra b) acota «el importe de la deducción» contra la parte autonómica de la cuota íntegra del
trabajo y de las actividades económicas: es un techo sobre la **deducción ya compuesta**, no un
requisito de cuota que anule la deducción. Con un contribuyente el orden es indiferente, pero con
varios (letra c) el producto `500,00 × n` se calcula primero y el techo se aplica después:
2 contribuyentes con cuota de 999,99 dan **999,99**, no 500,00 ni 1.000,00 (§5, caso
`Joint_Two_Taxpayers_Cuota_One_Cent_Below`). El techo es `<=` («no podrá exceder de»), de modo que la
cuota exactamente igual al importe lo concede entero (§4, casos `Cuota_Exact_Amount` y
`Cuota_One_Cent_Above_Amount`).

### 1.4 El contador de contribuyentes de la letra c)

La letra c) solo habla de «en el supuesto de tributación conjunta», y la metadata recibe un
`relocating_taxpayers` (`integer`) que la spec usa en los dos modos. En individual el contribuyente
es uno (caso `Individual_One_Taxpayer`, que da el mismo resultado que el caso de un solo
contribuyente en conjunta); la coherencia de que en individual el contador valga 1 es un contrato del
llamador y por eso **no se prueba** un contador de 2 en modo individual. Los recuentos 0 y −1 sí se
prueban como frontera aritmética del producto y del suelo (§5): con 0 el producto es 0,00 y con −1 el
producto es −500,00, que el suelo de ADR 003 §4.1 (toda deducción en cuota es una minoración y su
importe nunca es negativo) deja en **$0.00**.

### 1.5 La cadena de excepciones no existe en este artículo

El art. 12 quater no contiene supuestos alternativos ni prelaciones: el apartado 1 fija **un** importe
con tres circunstancias que se cumplen todas a la vez (a, b y c son requisitos, no un menú) y el
apartado 2 regula la devolución si se incumple el requisito de permanencia de la letra d). No hay,
por tanto, ningún `label` que el texto haga prevalecer sobre otro y ningún caso de excepción que
probar en este fichero; la ausencia es deliberada y queda anotada en el cierre JSON como decisión.
Lo único que un módulo podría hacer mal en este punto es convertir la letra a) en una excepción de la
letra b) o silenciar una con `not`, y eso lo delatan los casos de §2 a §7, que combinan las dos
puertas en todos sus cruces.

### 1.6 Lo que este ticket no tiene

- **No hay escala autonómica.** El *scope* recibe la cuota ya calculada
  (`regional_gross_tax_on_employment_and_business_income`) y la base liquidable ya resuelta; los
  tramos y la columna «cuota íntegra» del cuadro del BOE son del ticket `CastileLaMancha_scale`
  (W2-CM-01). Este fichero no puede probar ni un tramo ni la coherencia del cuadro: no llega a verlos.
- **No hay fechas.** El período impositivo del cambio y el siguiente, y la permanencia de cuatro años
  de la letra d), no llegan como entradas: el llamador solo invoca el *scope* en los ejercicios a los
  que alcanza la deducción y regulariza el incumplimiento por el apartado 2. La clase `boundary_dates`
  no aplica.
- **No hay listas** ni divisores en la metadata congelada: `empty_and_singleton_list` y `zero_divisor`
  no aplican. La única clase declarada por el backlog es `negative_money` y se cubre en §6 y §5.
- **No hay porcentajes.** El 500 % no existe: el importe es una cuantía fija en euros. Los únicos
  umbrales en porcentaje de la comunidad viven en otros artículos.

### 1.7 Selección de casos que no se escriben

- `relocating_taxpayers = 2` en modo `Individual`: fuera de dominio del llamador (§1.4).
- Cuota autonómica negativa en un importe grande: el suelo `$0` se prueba una vez (§4,
  `Cuota_Negative`) y repetirlo con otras cifras no añade información.
- Bases negativas de magnitud arbitraria: se prueban tres combinaciones (§6) que separan las tres
  lecturas posibles (signo conservado en cada sumando, signo conservado en la suma, recorte a cero).

## 2. Art. 12 quater.1.a) — umbral individual de 22.946,00 (frontera en `u − 0,01`, `u`, `u + 0,01`)

Base compuesta de las dos bases que recibe el *scope*; cuota autonómica de trabajo y actividades
económicas `$2,207.00` (muy por encima del importe fijo, para que solo decida la puerta de base),
`relocating_taxpayers = 1` y modo `Individual`.

| General | Ahorro | Suma | ¿`< 22.946,00`? | Deducción |
| ---: | ---: | ---: | :--- | ---: |
| 0,00 | 0,00 | 0,00 | sí | $500.00 |
| 0,01 | 0,00 | 0,01 | sí | $500.00 |
| 20.000,00 | 2.945,99 | **22.945,99** | sí (`u − 0,01`) | $500.00 |
| 20.000,00 | 2.946,00 | **22.946,00** | **no** (`u`) | $0.00 |
| 20.000,00 | 2.946,01 | **22.946,01** | no (`u + 0,01`) | $0.00 |
| 11.473,00 | 11.473,00 | **22.946,00** | **no** (`u`), aunque cada sumando no llega | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Zero:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Zero:
  # 0,00 + 0,00 = 0,00 < 22.946,00 → cumple la letra a). min(500,00; 2.207,00) = 500,00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_One_Cent:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_One_Cent:
  # 0,01 + 0,00 = 0,01 < 22.946,00 → cumple. Deducción 500,00 (techo de cuota no llega).
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Below_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Below_Threshold:
  # u − 0,01: 20.000,00 + 2.945,99 = 22.945,99 < 22.946,00 → cumple → 500,00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,945.99
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Exact_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Exact_Threshold:
  # u: 20.000,00 + 2.946,00 = 22.946,00. «Inferior a» excluye el valor exacto (ADR 003 §1.1)
  # → no cumple → $0.00. Un módulo con `<=` devolvería 500,00 y el caso lo delata.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,946.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Above_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Above_Threshold:
  # u + 0,01: 20.000,00 + 2.946,01 = 22.946,01 > 22.946,00 → no cumple → $0.00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,946.01
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Sum_Not_Parts:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_Sum_Not_Parts:
  # 11.473,00 + 11.473,00 = 22.946,00 = u. Ningún sumando llega solo al umbral, pero la letra a)
  # limita la base liquidable (la suma) → no cumple → $0.00. Un módulo que mirase solo la base
  # general devolvería 500,00 y el caso lo delata.
  definition result.general_taxable_base equals $11,473.00
  definition result.savings_taxable_base equals $11,473.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

## 3. Art. 12 quater.1.a) — umbral conjunto de 31.485,00 y cruces entre los dos modos

| Modo | General | Ahorro | Suma | Umbral | ¿Cumple? | Deducción |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| Joint | 20.000,00 | 11.484,99 | **31.484,99** | 31.485,00 | sí (`u − 0,01`) | $500.00 |
| Joint | 20.000,00 | 11.485,00 | **31.485,00** | 31.485,00 | **no** (`u`) | $0.00 |
| Joint | 20.000,00 | 11.485,01 | **31.485,01** | 31.485,00 | no (`u + 0,01`) | $0.00 |
| Joint | 20.000,00 | 2.946,00 | **22.946,00** | 31.485,00 | sí: es el umbral individual, no el conjunto | $500.00 |
| Individual | 20.000,00 | 11.484,99 | **31.484,99** | 22.946,00 | no: es el umbral conjunto, no el individual | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_Below_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_Below_Threshold:
  # u − 0,01 en conjunta: 20.000,00 + 11.484,99 = 31.484,99 < 31.485,00 → cumple.
  # Un contribuyente que traslada su residencia: 500,00 × 1 = 500,00 ≤ 2.207,00 → $500.00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,484.99
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_Exact_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_Exact_Threshold:
  # u: 20.000,00 + 11.485,00 = 31.485,00. «Inferior a» excluye el valor exacto → $0.00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,485.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_Above_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_Above_Threshold:
  # u + 0,01: 20.000,00 + 11.485,01 = 31.485,01 > 31.485,00 → no cumple → $0.00.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,485.01
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_At_Individual_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Base_At_Individual_Threshold:
  # 20.000,00 + 2.946,00 = 22.946,00 en conjunta: el umbral aplicable es 31.485,00 y el valor
  # exacto del umbral individual queda muy por debajo → cumple → $500.00. Un módulo que aplicara
  # el umbral de 22.946,00 en los dos modos devolvería $0.00 y el caso lo delata.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,946.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_At_Joint_Threshold:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Base_At_Joint_Threshold:
  # 20.000,00 + 11.484,99 = 31.484,99 en individual: el umbral es 22.946,00 y la suma lo supera
  # → no cumple → $0.00. Es el cruce simétrico del caso anterior.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,484.99
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

## 4. Art. 12 quater.1.b) — techo de la parte autonómica de la cuota íntegra del trabajo y de las actividades económicas

Base `$0.00` (cumple la letra a) en los dos modos), un contribuyente y modo `Individual`; solo cambia
la cuota.

| Cuota | `min(500,00; cuota)` | Deducción |
| ---: | ---: | ---: |
| 2.207,00 | 500,00 | $500.00 |
| 500,01 | 500,00 | $500.00 |
| **500,00** | 500,00 | **$500.00** («no podrá exceder» es `<=`) |
| **499,99** | 499,99 | **$499.99** |
| 0,01 | 0,01 | $0.01 |
| 0,00 | 0,00 | $0.00 |
| −1,00 | −1,00 → suelo | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Above_Amount:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Above_Amount:
  # Cuota 2.207,00 ≫ 500,00 → el techo de la letra b) no muerde: deducción $500.00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Exact_Amount:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Exact_Amount:
  # Cuota = 500,00 = importe legal. «No podrá exceder» admite la igualdad (ADR 003 §1.1)
  # → min(500,00; 500,00) = $500.00 *.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $500.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_One_Cent_Above_Amount:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_One_Cent_Above_Amount:
  # Cuota 500,01 > 500,00 → el importe queda en el tope legal: $500.00.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $500.01
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_One_Cent_Below_Amount:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_One_Cent_Below_Amount:
  # Cuota 499,99 < 500,00 → la deducción es la cuota entera, al céntimo: $499.99.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $499.99
  assertion result.relocation_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_One_Cent:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_One_Cent:
  # Cuota 0,01 → min(500,00; 0,01) = $0.01. Frontera inferior del techo de la letra b).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $0.01
  assertion result.relocation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Zero:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Zero:
  # Cuota 0,00 → no hay parte autonómica del trabajo contra la que deducir: $0.00 ($0 y $0.01).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $0.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Negative:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Cuota_Negative:
  # Cuota −1,00: dato fuera de dominio del llamador (ADR 003 §4.4). min(500,00; −1,00) = −1,00 y
  # el suelo de ADR 003 §4.1 deja la deducción en $0.00: es una minoración y nunca es negativa.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals -$1.00
  assertion result.relocation_deduction = $0.00
```

## 5. Art. 12 quater.1.c) — el importe se aplica por cada contribuyente que traslada su residencia

Base dentro del umbral del modo (`$31,000.00` en conjunta) salvo donde se indique.

| Modo | Contribuyentes | Cuota | `500 × n` | Deducción |
| :--- | ---: | ---: | ---: | ---: |
| Joint | 1 | 2.207,00 | 500,00 | $500.00 |
| Joint | 2 | 2.207,00 | 1.000,00 | $1,000.00 |
| Joint | 2 | **1.000,00** | 1.000,00 | $1,000.00 |
| Joint | 2 | **999,99** | 1.000,00 | **$999.99** |
| Joint | 2 | 0,00 | 1.000,00 | $0.00 |
| Joint | 3 | 2.207,00 | 1.500,00 | $1,500.00 |
| Joint | 3 | 1.400,00 | 1.500,00 | $1,400.00 |
| Joint | 4 | 2.207,00 | 2.000,00 | $2,000.00 |
| Individual | 1 | 2.207,00 | 500,00 | $500.00 |
| Individual | 0 | 2.207,00 | 0,00 | $0.00 |
| Individual | −1 | 2.207,00 | −500,00 → suelo | $0.00 |
| Joint | 2, base 31.485,00 | 10.000,00 | no se aplica: falla la letra a) | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_One_Taxpayer:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_One_Taxpayer:
  # Conjunta con un solo contribuyente que traslada: 500,00 × 1 = 500,00 ≤ 2.207,00 → $500.00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers:
  # 500,00 × 2 = 1.000,00; min(1.000,00; 2.207,00) = 1.000,00 → $1,000.00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Cuota_Exact:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Cuota_Exact:
  # Cuota 1.000,00 = 500,00 × 2: el techo admite la igualdad → $1,000.00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $1,000.00
  assertion result.relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Cuota_One_Cent_Below:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Cuota_One_Cent_Below:
  # 500,00 × 2 = 1.000,00, pero la cuota es 999,99: el techo de la letra b) muerde después del
  # producto → $999.99. Un módulo que topara antes de multiplicar daría 500,00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $999.99
  assertion result.relocation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Cuota_Zero:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Cuota_Zero:
  # Dos contribuyentes, pero cuota del trabajo y actividades económicas 0,00 → letra b) → $0.00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $0.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Three_Taxpayers:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Three_Taxpayers:
  # 500,00 × 3 = 1.500,00; min(1.500,00; 2.207,00) = 1.500,00 → $1,500.00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 3
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Three_Taxpayers_Cuota_Below:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Three_Taxpayers_Cuota_Below:
  # 500,00 × 3 = 1.500,00 > cuota 1.400,00 → la deducción es la cuota entera: $1,400.00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 3
  definition result.regional_gross_tax_on_employment_and_business_income equals $1,400.00
  assertion result.relocation_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Four_Taxpayers:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Four_Taxpayers:
  # 500,00 × 4 = 2.000,00; min(2.000,00; 2.207,00) = 2.000,00 → $2,000.00.
  definition result.general_taxable_base equals $31,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 4
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_One_Taxpayer:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_One_Taxpayer:
  # En individual el contribuyente es uno: 500,00 × 1 = 500,00 → $500.00, igual que en conjunta
  # con un solo traslado. La letra c) no añade nada en individual.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Zero_Taxpayers:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Zero_Taxpayers:
  # 500,00 × 0 = 0,00 y min(0,00; 2.207,00) = 0,00 → $0.00. La base y la cuota cumplen: el importe
  # lo apaga el recuento.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 0
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Negative_Taxpayers:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Negative_Taxpayers:
  # Recuento −1: 500,00 × (−1) = −500,00; min(−500,00; 2.207,00) = −500,00 y el suelo de
  # ADR 003 §4.1 deja la deducción en $0.00 (nunca negativa).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals -1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Base_Not_Met:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Base_Not_Met:
  # Base 31.485,00 = umbral conjunto exacto → falla la letra a) y la deducción es $0.00 aunque
  # haya dos contribuyentes y cuota de sobra (10.000,00): el techo de la letra b) no rescata la
  # puerta de base.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,485.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $10,000.00
  assertion result.relocation_deduction = $0.00
```

## 6. Clase de entrada `negative_money` — bases negativas

El art. 12 quater.1.a) limita la base liquidable con un «inferior a» y no dice nada del signo. Las
bases general y del ahorro pueden ser negativas (arts. 48.a y 49 LIRPF) y ADR 003 §4.1 manda
conservar su signo: solo se acota a `$0` la **deducción**, no la base que la alimenta. Los tres
casos separan las lecturas posibles:

| General | Ahorro | Suma | ¿`< 22.946,00`? | Deducción | Qué delata |
| ---: | ---: | ---: | :--- | ---: | :--- |
| −1.000,00 | 500,00 | −500,00 | sí | $500.00 | — |
| 23.000,00 | **−100,00** | 22.900,00 | sí | $500.00 | recortar el sumando negativo daría 23.000,00 → $0.00 |
| −30.000,00 | 0,00 | −30.000,00 | sí | $500.00 | — |
| −1.000,00 (Joint, 2) | 500,00 | −500,00 | sí | $1,000.00 (techo 2.207,00) | — |

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Negative_General_Base:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Negative_General_Base:
  # −1.000,00 + 500,00 = −500,00 «inferior a» 22.946,00 → cumple la letra a) → $500.00.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Negative_Savings_Base:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Negative_Savings_Base:
  # 23.000,00 + (−100,00) = 22.900,00 < 22.946,00 → cumple → $500.00. Recortar el sumando negativo
  # a $0 daría 23.000,00, no cumpliría y devolvería $0.00: el caso discrimina las dos lecturas.
  definition result.general_taxable_base equals $23,000.00
  definition result.savings_taxable_base equals -$100.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Both_Bases_Negative:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Both_Bases_Negative:
  # −30.000,00 + 0,00 = −30.000,00 < 22.946,00 → cumple → $500.00.
  definition result.general_taxable_base equals -$30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Negative_Base_Two_Taxpayers:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Negative_Base_Two_Taxpayers:
  # −1.000,00 + 500,00 = −500,00 < 31.485,00 → cumple; 500,00 × 2 = 1.000,00 ≤ 2.207,00
  # → $1,000.00.
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $2,207.00
  assertion result.relocation_deduction = $1,000.00
```

## 7. Los cruces de las dos puertas

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Base_Below_And_Cuota_Below:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Joint_Two_Taxpayers_Base_Below_And_Cuota_Below:
  # 20.000,00 + 11.484,99 = 31.484,99 < 31.485,00 (letra a) cumple) y 500,00 × 2 = 1.000,00
  # contra cuota 999,99 (letra b) muerde) → $999.99.
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $11,484.99
  definition result.filing_mode equals Joint
  definition result.relocating_taxpayers equals 2
  definition result.regional_gross_tax_on_employment_and_business_income equals $999.99
  assertion result.relocation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Below_Base_Cuota_Above:
  output result scope CastileLaMancha_relocation_deduction.CastileLaManchaRelocationDeduction
scope Test_Oracle_CastileLaMancha_W2CM11_Individual_Below_Base_Cuota_Above:
  # 20.000,00 + 2.945,99 = 22.945,99 < 22.946,00 y cuota 40.000,00: las dos puertas holgadas,
  # la deducción es el importe legal íntegro → $500.00 (el techo no se inventa un 0 ni un 500,01).
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $2,945.99
  definition result.filing_mode equals Individual
  definition result.relocating_taxpayers equals 1
  definition result.regional_gross_tax_on_employment_and_business_income equals $40,000.00
  assertion result.relocation_deduction = $500.00
```

## 8. Cobertura de las clases de entrada del backlog

| Clase | Declarada | Evidencia en este fichero |
| :--- | :--- | :--- |
| `negative_money` | sí | `-$1.00` (§4, `Cuota_Negative`), `-$1,000.00` y `-$30,000.00` (§6), `-$100.00` (§6) |
| `zero_divisor` | no | el artículo no divide por nada: no hay base, cuota ni recuento que sea denominador. Un `Money.max of (relocating_taxpayers, 1)` no sería un divisor, sería un invento de la implementación, y ningún caso lo exige |
| `empty_and_singleton_list` | no | la metadata congelada no recibe listas |
| `boundary_dates` | no | la metadata congelada no recibe fechas: el período del cambio y la permanencia de cuatro años de la letra d) son del llamador (§1.6) |

## 9. Resumen de umbrales probados

| Umbral | Artículo | Puntos probados | Casos |
| :--- | :--- | :--- | :--- |
| $22,946.00 (individual) | 12 quater.1.a) | 22.945,99 / 22.946,00 / 22.946,01 | §2 completo |
| $31,485.00 (conjunta) | 12 quater.1.a) | 31.484,99 / 31.485,00 / 31.485,01 | §3 completo |
| $500.00 (importe legal) | 12 quater.1 y 1.c) | 0,00 / 0,01 / 499,99 / 500,00 / 500,01 / 2.207,00 | §4 y §5 |
| Cuota = importe (techo de la letra b) | 12 quater.1.b) | cuota 499,99 / 500,00 / 500,01 con 1 contribuyente; 999,99 / 1.000,00 con 2; 1.400,00 con 3 | §4, §5, §7 |
| $0 del suelo | ADR 003 §4.1 | cuota −1,00, recuento −1, recuento 0, cuota 0,00 | §4, §5 |
