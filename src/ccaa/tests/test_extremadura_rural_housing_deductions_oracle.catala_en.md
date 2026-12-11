> Using Extremadura_rural_housing_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-EX-09 Deducciones por vivienda habitual en zonas rurales (art. 11 bis) e intereses de financiación ajena para jóvenes (art. 11 quater)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado y desde la especificación congelada, con la aritmética escrita al lado de cada caso, y no
procede de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni
sus tests: si un caso falla, el hallazgo es que el módulo o la especificación están mal, y se
escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículos **11 bis** (líneas 479-510) y **11 quater**
(líneas 525-550), con el artículo **12 bis** (líneas 705-718) para la exclusión de los límites de
renta. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/extremadura.json`, con huella
`36215a4bc4e4b60630f546dd315ef707109422ca93672c927cac0a8f3bd32ee0`.

## 0. Regla que este fichero deduce a mano del BOE

### 0.1 Art. 11 bis — vivienda habitual en zonas rurales

El apartado 1 concede «el 10 por ciento de las cantidades que durante el período impositivo
satisfagan por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su
residencia habitual», con dos requisitos copulativos: que la vivienda esté en un municipio o entidad
local menor con población de derecho «inferior a 3.000 habitantes» y que la adquisición o
rehabilitación se haya producido «a partir de la fecha de entrada en vigor» de la ley de medidas
ante el reto demográfico y territorial de Extremadura. El Manual práctico de Renta 2025 fija esa
entrada en vigor el **1 de enero de 2022**.

El apartado 2 fija la base: las cantidades satisfechas, minoradas por las subvenciones de la Junta
de Extremadura, con una base máxima total de 180.000 euros (o el importe de la vivienda si es menor)
y una base máxima anual de 9.040 euros. El apartado 5 exige la comprobación de la situación
patrimonial, que entra como hecho acreditado del llamador.

Fórmula deducida:

```text
si población < 3.000 y fecha_adquisición >= 2022-01-01 y patrimonio_verificado
  base = max($0.00, cantidades_satisfechas − subvenciones)
  base_ejercicio = min(base, $9,040.00)
  deducción = redondeo_al_céntimo(0,10 × base_ejercicio)
si no
  deducción = $0.00
```

La base máxima total de 180.000 euros no puede morder en un solo ejercicio porque 9.040 < 180.000:
los tres puntos de frontera del umbral dan el mismo importe que el tope anual. Se prueban igualmente
para dejar constancia de que el módulo no lo confunde con el tope anual.

### 0.2 Art. 11 quater — intereses de financiación ajena para jóvenes

El apartado 1 concede «el 25 % de los intereses satisfechos durante el período impositivo por
préstamos hipotecarios obtenidos para financiar la adquisición de su vivienda habitual, con una base
de deducción máxima de 1.000,00 euros anuales», con cuatro requisitos copulativos: residencia
habitual en Extremadura, menos de 36 años a la fecha de devengo, primera vivienda y que la suma de
las bases imponibles general y del ahorro no supere 30.000 euros en tributación individual y 55.000
euros en tributación conjunta.

El art. 12 bis excluye esos límites de renta para los contribuyentes con residencia habitual en
municipios o entidades locales menores con población inferior a 3.000 habitantes que, además, formen
parte de una familia numerosa o sean ascendientes separados legalmente, o sin vínculo matrimonial,
con dos hijos en las condiciones de su letra b).

Fórmula deducida:

```text
límite_renta = si filing_mode = Individual entonces $30,000.00 sino $55,000.00
art_12_bis = población < 3.000 y (familia_numerosa o ascendiente_con_dos_hijos)
renta_ok = (general + ahorro <= límite_renta) o art_12_bis
si residencia y primera_vivienda y edad_cumplida < 36 y renta_ok
  base = min(max($0.00, intereses), $1,000.00)
  deducción = redondeo_al_céntimo(0,25 × base)
si no
  deducción = $0.00
```

### 0.3 Edad, operadores y redondeo

- «Menos de 36 años» es `completed_age < 36` a la fecha de devengo (art. 61.3.ª LIRPF y ADR 002
  integrado en ADR 003 §2.1): el que cumple 36 años el mismo día del devengo ya no deduce. La edad se
  calcula con `Fiscal_types.CompletedAge`; el aniversario se recorta al último día del mes cuando el
  día de nacimiento no existe en el año de referencia (ADR 003 §2.2).
- «Inferior a 3.000 habitantes» es `población < 3000`; 3.000 exactos quedan fuera.
- «A partir del 1 de enero de 2022» es `fecha_adquisición >= |2022-01-01|`; el 31 de diciembre de 2021
  queda fuera.
- «No supere» es `<=` (ADR 003 §1.1): los 30.000 y los 55.000 exactos quedan dentro.
- Cada porcentaje se aplica con un solo producto sobre la base ya acotada y una sola conversión a
  `money`, al céntimo más próximo con la mitad al alza (ADR 003 §3.d.1). Toda deducción se acota en
  `$0` (ADR 003 §4.1).
- Este ticket no contiene escala autonómica ni columna «Cuota íntegra» del BOE que contrastar: las
  dos deducciones son «porcentaje × base acotada» y no hay tramos.

## 1. Aritmética a mano

### 1.1 Art. 11 bis — tope anual de `$9,040.00`

| Punto | `housing_acquisition_or_rehabilitation_amounts` | Subvenciones | Base computable | Producto | Importe |
| :--- | ---: | ---: | ---: | ---: | ---: |
| u − 0,01 | `$9,039.99` | `$0.00` | 9.039,99 | 903,999 → 904,00 | `$904.00` |
| u − 0,01 exacto | `$9,039.80` | `$0.00` | 9.039,80 | 903,98 | `$903.98` |
| u | `$9,040.00` | `$0.00` | 9.040,00 | 904,00 | `$904.00` |
| u + 0,01 | `$9,040.01` | `$0.00` | 9.040,00 | 904,00 | `$904.00` |

### 1.2 Art. 11 bis — tope total de `$180,000.00` (no observable en un ejercicio)

| Punto | Cantidades | Base computable tras el tope anual | Importe |
| :--- | ---: | ---: | ---: |
| u − 0,01 | `$179,999.99` | 9.040,00 | `$904.00` |
| u | `$180,000.00` | 9.040,00 | `$904.00` |
| u + 0,01 | `$180,000.01` | 9.040,00 | `$904.00` |

### 1.3 Art. 11 bis — minoración por subvenciones

| Cantidades | Subvenciones | Base neta | Base tras el tope anual | Importe |
| ---: | ---: | ---: | ---: | ---: |
| `$20,000.00` | `$10,960.00` | 9.040,00 | 9.040,00 | `$904.00` |
| `$10,000.00` | `$2,000.00` | 8.000,00 | 8.000,00 | `$800.00` |
| `$15,000.00` | `$5,000.00` | 10.000,00 | 9.040,00 | `$904.00` |
| `$2,000.00` | `$1,500.00` | 500,00 | 500,00 | `$50.00` |
| `$5,000.00` | `$6,000.00` | −1.000,00 → 0,00 | 0,00 | `$0.00` |

La tercera fila discrimina el orden correcto: la subvención se resta del importe satisfecho y después
se aplica el máximo anual. Si el módulo aplicara primero el tope de 9.040 y restara después la
subvención, daría 4.040 × 0,10 = `$404.00`.

### 1.4 Art. 11 quater — tope de `$1,000.00`

| Punto | `mortgage_interest_paid` | Base computable | Producto | Importe |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 | `$999.99` | 999,99 | 249,9975 → 250,00 | `$250.00` |
| u − 0,01 exacto | `$999.80` | 999,80 | 249,95 | `$249.95` |
| u | `$1,000.00` | 1.000,00 | 250,00 | `$250.00` |
| u + 0,01 | `$1,000.01` | 1.000,00 | 250,00 | `$250.00` |
| tope mordiendo | `$2,000.00` | 1.000,00 | 250,00 | `$250.00` |

### 1.5 Art. 11 quater — límites de renta

| Modo | General | Ahorro | Suma | ¿Supera el límite? | Importe con el resto de requisitos |
| :--- | ---: | ---: | ---: | :--- | ---: |
| Individual | `$19,999.99` | `$10,000.00` | 29.999,99 | No | `$250.00` |
| Individual | `$20,000.00` | `$10,000.00` | 30.000,00 | No (es el límite) | `$250.00` |
| Individual | `$20,000.01` | `$10,000.00` | 30.000,01 | Sí | `$0.00` |
| Conjunta | `$30,000.00` | `$24,999.99` | 54.999,99 | No | `$250.00` |
| Conjunta | `$30,000.00` | `$25,000.00` | 55.000,00 | No (es el límite) | `$250.00` |
| Conjunta | `$30,000.01` | `$25,000.00` | 55.000,01 | Sí | `$0.00` |

## 2. Art. 11 bis — `ExtremaduraRuralPrimaryResidenceDeduction`

Todos los casos parten de un municipio de 2.999 habitantes, adquisición del `|2022-01-01|`,
patrimonio verificado `true` y devengo `|2026-12-31|`, salvo donde el propio caso diga otra cosa.

### 2.1 Tope anual de `$9,040.00`

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Anual_Justo_Debajo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Anual_Justo_Debajo:
  # u − 0,01: 9.039,99 × 0,10 = 903,999 → al céntimo más próximo, 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,039.99
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Anual_Justo_Debajo_Exacto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Anual_Justo_Debajo_Exacto:
  # u − 0,01 sin redondeo de por medio: 9.039,80 × 0,10 = 903,98 exactos.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,039.80
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $903.98
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Anual_Exacto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Anual_Exacto:
  # u: 9.040,00 × 0,10 = 904,00 exactos. El tope anual es el máximo de un ejercicio.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Anual_Justo_Encima:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Anual_Justo_Encima:
  # u + 0,01: 9.040,01 se acota a 9.040,00 antes de multiplicar; el céntimo de más no deduce.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.01
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

### 2.2 Tope total de `$180,000.00` (no observable en un solo ejercicio)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Total_Justo_Debajo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Total_Justo_Debajo:
  # u − 0,01 del tope total: 179.999,99. El tope anual de 9.040 muerde primero y el
  # importe es el mismo que en la frontera anual: 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $179,999.99
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Total_Exacto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Total_Exacto:
  # u del tope total: 180.000,00. El tope anual de 9.040 sigue mandando: 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $180,000.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Total_Justo_Encima:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Total_Justo_Encima:
  # u + 0,01 del tope total: 180.000,01. El tope total recorta la base, pero el tope
  # anual de 9.040 ya la había recortado antes: 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $180,000.01
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

### 2.3 Minoración por subvenciones (art. 11 bis.2)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Deja_En_El_Tope:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Deja_En_El_Tope:
  # 20.000,00 − 10.960,00 = 9.040,00 de base neta; 9.040,00 × 0,10 = 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $20,000.00
  definition result.public_subsidies_received equals $10,960.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Base_Neta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Base_Neta:
  # 10.000,00 − 2.000,00 = 8.000,00; 8.000,00 × 0,10 = 800,00. Sin restar la
  # subvención daría 1.000,00: el caso fija la minoración del apartado 2.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $10,000.00
  definition result.public_subsidies_received equals $2,000.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Antes_Del_Tope_Anual:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Antes_Del_Tope_Anual:
  # 15.000,00 − 5.000,00 = 10.000,00 de base neta; el tope anual la reduce a 9.040,00
  # y la deducción es 904,00. Aplicar primero el tope y restar después daría 404,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $15,000.00
  definition result.public_subsidies_received equals $5,000.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Base_Pequena:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Base_Pequena:
  # 2.000,00 − 1.500,00 = 500,00; 500,00 × 0,10 = 50,00 exactos.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $2,000.00
  definition result.public_subsidies_received equals $1,500.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Mayor_Que_El_Importe:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Subvencion_Mayor_Que_El_Importe:
  # 5.000,00 − 6.000,00 = −1.000,00. Una base negativa no tiene encaje en una deducción
  # que minora la cuota: se acota en $0,00 y el 10 % no se aplica (ADR 003 §4.1).
  definition result.housing_acquisition_or_rehabilitation_amounts equals $5,000.00
  definition result.public_subsidies_received equals $6,000.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Importe_Negativo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Importe_Negativo:
  # Clase negative_money: un importe satisfecho negativo es un dato fuera de dominio,
  # no un supuesto regulado. La base se acota en $0,00 y la deducción también.
  definition result.housing_acquisition_or_rehabilitation_amounts equals -$1,000.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

### 2.4 Frontera de `3.000` habitantes

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Poblacion_2999:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Poblacion_2999:
  # u − 1 del umbral entero: 2.999 habitantes, «inferior a 3.000» se cumple.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Poblacion_3000:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Poblacion_3000:
  # u del umbral: 3.000 habitantes. «Inferior a 3.000» es estricto, así que 3.000
  # queda fuera → $0,00 aunque la base sea la máxima.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 3000
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Poblacion_3001:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Poblacion_3001:
  # u + 1: 3.001 habitantes, fuera del supuesto → $0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 3001
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

### 2.5 Frontera del `1 de enero de 2022`

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Fecha_2021_12_31:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Fecha_2021_12_31:
  # u − 1 día: adquisición el 31-12-2021, anterior a la entrada en vigor → $0,00.
  # La fecha es fin de mes y ejercicio, y prueba la clase boundary_dates.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2021-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Fecha_2022_01_01:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Fecha_2022_01_01:
  # u: adquisición el 01-01-2022, «a partir de» incluye el primer día → 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Fecha_2022_01_02:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Fecha_2022_01_02:
  # u + 1 día: 02-01-2022, dentro del supuesto → 904,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-02|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Fecha_29_Febrero_Bisiesto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Fecha_29_Febrero_Bisiesto:
  # 29-02-2024, día bisiesto: posterior al 01-01-2022, luego cumple. Fija que una fecha
  # válida de 29 de febrero no se rechaza ni se recorta.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2024-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $904.00
```

### 2.6 Situación patrimonial y base cero

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Patrimonio_No_Verificado:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Patrimonio_No_Verificado:
  # Art. 11 bis.5: sin la comprobación patrimonial no hay derecho, aunque la base sea
  # la máxima → $0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $9,040.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals false
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Base_Cero:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Base_Cero:
  # Base cero: 0,00 × 0,10 = 0,00.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.00
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Base_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Base_Un_Centimo:
  # Base de un céntimo: 0,01 × 0,10 = 0,001 → al céntimo más próximo, 0,00. El texto
  # no fija un importe mínimo de deducción.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $0.01
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $0.00
```

### 2.7 Redondeo único del 10 %

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Redondeo_1234_56:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Redondeo_1234_56:
  # 1.234,56 × 0,10 = 123,456 → 123,46 al céntimo más próximo.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,234.56
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Rural_Redondeo_Mitad_Al_Alza:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraRuralPrimaryResidenceDeduction
scope Test_Oracle_Extremadura_EX09_Rural_Redondeo_Mitad_Al_Alza:
  # 1.000,05 × 0,10 = 100,005: medio céntimo exacto que se redondea al alza → 100,01.
  # Truncar daría 100,00 y el redondeo al par daría 100,00: el caso discrimina.
  definition result.housing_acquisition_or_rehabilitation_amounts equals $1,000.05
  definition result.public_subsidies_received equals $0.00
  definition result.acquisition_or_rehabilitation_date equals |2022-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.municipality_population equals 2999
  definition result.patrimony_increase_verified equals true
  assertion result.rural_primary_residence_deduction = $100.01
```

## 3. Art. 11 quater — `ExtremaduraYoungMortgageInterestDeduction`

Todos los casos parten de residencia en Extremadura `true`, primera vivienda `true`, nacimiento
`|1991-01-01|` (35 años al devengo `|2026-12-31|`), bases `$10,000.00 + $10,000.00 = $20,000.00`,
tributación individual, municipio de 5.000 habitantes y sin título de familia numerosa ni condición
de ascendiente con dos hijos, salvo donde el propio caso diga otra cosa.

### 3.1 Frontera de los 36 años

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Edad_35:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Edad_35:
  # Nacido el 01-01-1991, devengo 31-12-2026: 35 años cumplidos, «menos de 36» se
  # cumple. 1.000,00 × 0,25 = 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Edad_36_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Edad_36_Exacta:
  # u del umbral: nacido el 31-12-1990, el 31-12-2026 cumple 36 años. «Menos de 36»
  # es < estricto, así que el mismo día del aniversario queda fuera → $0,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Edad_35_Vespera_De_36:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Edad_35_Vespera_De_36:
  # El día anterior al 36.º cumpleaños: nacido el 31-12-1990, devengo 30-12-2026.
  # El aniversario aún no ha llegado → 35 años → 250,00. Distingue el cómputo que
  # incrementa la edad el día del aniversario del que la incrementa al día siguiente.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Fin_De_Mes_Vespera:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Fin_De_Mes_Vespera:
  # Aniversario en el último día de un mes de 31 días: nacido el 31-01-1990 y devengo
  # el 30-01-2026. El aniversario de 2026 (31-01-2026) aún no ha llegado → 35 años
  # → 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-01-31|
  definition result.accrual_date equals |2026-01-30|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Fin_De_Mes_Aniversario:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Fin_De_Mes_Aniversario:
  # El mismo contribuyente un día después: devengo 31-01-2026, el aniversario ya ha
  # llegado → 36 años → $0,00. Fija el lado inclusivo del aniversario.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-01-31|
  definition result.accrual_date equals |2026-01-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_29_Febrero_Vespera:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_29_Febrero_Vespera:
  # Nacido el 29-02-1988 con devengo el 28-02-2024. 2024 es bisiesto: el aniversario
  # de 2024 es el 29-02-2024 y el 28-02-2024 todavía no lo alcanza → 2024 − 1988 − 1
  # = 35 años → 250,00. Fija la clase boundary_dates con un 29 de febrero bisiesto.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-28|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_29_Febrero_Aniversario:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_29_Febrero_Aniversario:
  # El 29-02-2024 es el 36.º cumpleaños del nacido el 29-02-1988 → edad 36 el mismo
  # día del devengo → $0,00. Un módulo que recortase siempre el aniversario al 28 de
  # febrero daría 36 un día antes; este caso y el anterior fijan el cómputo.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

### 3.2 Tope de `$1,000.00` de la base

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Base_Justo_Debajo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Base_Justo_Debajo:
  # u − 0,01: 999,99 × 0,25 = 249,9975 → 250,00.
  definition result.mortgage_interest_paid equals $999.99
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Base_Justo_Debajo_Exacto:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Base_Justo_Debajo_Exacto:
  # u − 0,01 sin redondeo: 999,80 × 0,25 = 249,95 exactos.
  definition result.mortgage_interest_paid equals $999.80
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $249.95
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Base_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Base_Exacta:
  # u: 1.000,00 × 0,25 = 250,00 exactos.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Base_Justo_Encima:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Base_Justo_Encima:
  # u + 0,01: 1.000,01 se acota a 1.000,00 antes de multiplicar → 250,00.
  definition result.mortgage_interest_paid equals $1,000.01
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Base_Tope_Mordiendo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Base_Tope_Mordiendo:
  # Intereses de 2.000,00: la base se acota en 1.000,00 y el 25 % es 250,00.
  definition result.mortgage_interest_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

### 3.3 Intereses pequeños, cero y negativos

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Interes_500:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Interes_500:
  # 500,00 × 0,25 = 125,00 exactos: fija el 25 % frente a otros porcentajes.
  definition result.mortgage_interest_paid equals $500.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Interes_Cero:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Interes_Cero:
  # Sin intereses: 0,00 × 0,25 = 0,00.
  definition result.mortgage_interest_paid equals $0.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Interes_Un_Centimo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Interes_Un_Centimo:
  # 0,01 × 0,25 = 0,0025 → 0,00 al céntimo más próximo.
  definition result.mortgage_interest_paid equals $0.01
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Interes_Negativo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Interes_Negativo:
  # Clase negative_money: intereses negativos, dato fuera de dominio. La deducción se
  # acota en $0,00 y no aumenta la cuota (ADR 003 §4.1).
  definition result.mortgage_interest_paid equals -$1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

### 3.4 Redondeo único del 25 %

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Redondeo_100_02:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Redondeo_100_02:
  # 100,02 × 0,25 = 25,005: medio céntimo exacto al alza → 25,01. Truncar daría 25,00.
  definition result.mortgage_interest_paid equals $100.02
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $25.01
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Redondeo_123_46:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Redondeo_123_46:
  # 123,46 × 0,25 = 30,865 → 30,87 al céntimo más próximo.
  definition result.mortgage_interest_paid equals $123.46
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $30.87
```

### 3.5 Requisitos de residencia y primera vivienda

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Sin_Residencia:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Sin_Residencia:
  # Art. 11 quater.1.a): sin residencia habitual en Extremadura no hay deducción.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals false
  definition result.first_housing equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_No_Primera_Vivienda:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_No_Primera_Vivienda:
  # Art. 11 quater.1.c): no es su primera vivienda → $0,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

### 3.6 Límite de renta en tributación individual (`$30,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Renta_Individual_Justo_Debajo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Renta_Individual_Justo_Debajo:
  # u − 0,01: 19.999,99 + 10.000,00 = 29.999,99 <= 30.000,00 → 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Renta_Individual_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Renta_Individual_Exacta:
  # u: 20.000,00 + 10.000,00 = 30.000,00. «No supere» es <= y el límite exacto entra
  # → 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Renta_Individual_Justo_Encima:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Renta_Individual_Justo_Encima:
  # u + 0,01: 20.000,01 + 10.000,00 = 30.000,01 > 30.000,00 → sin derecho → $0,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

### 3.7 Límite de renta en tributación conjunta (`$55,000.00`)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Renta_Conjunta_Justo_Debajo:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Renta_Conjunta_Justo_Debajo:
  # u − 0,01 en conjunta: 30.000,00 + 24.999,99 = 54.999,99 <= 55.000,00 → 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $24,999.99
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Renta_Conjunta_Exacta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Renta_Conjunta_Exacta:
  # u en conjunta: 30.000,00 + 25.000,00 = 55.000,00; el límite exacto entra → 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $25,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Renta_Conjunta_Justo_Encima:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Renta_Conjunta_Justo_Encima:
  # u + 0,01 en conjunta: 30.000,01 + 25.000,00 = 55.000,01 > 55.000,00 → $0,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $25,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

### 3.8 Art. 12 bis: exclusión de los límites de renta

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Familia_Numerosa:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Familia_Numerosa:
  # Municipio de 2.999 habitantes y familia numerosa: el art. 12 bis elimina el límite
  # de 30.000, así que con 40.000 de bases sigue deduciendo 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Ascendiente_Dos_Hijos_Conjunta:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Ascendiente_Dos_Hijos_Conjunta:
  # Municipio de 2.999 habitantes y ascendiente con dos hijos en conjunta: se excluye
  # el límite de 55.000 y con 60.000 de bases sigue deduciendo 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $30,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.young_mortgage_interest_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Poblacion_3000:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Poblacion_3000:
  # Población de 3.000 exactos: el art. 12 bis exige «inferior a 3.000», así que no
  # se excluye el límite y con 40.000 de bases no hay deducción → $0,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Sin_Titulo_Ni_Ascendiente:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Sin_Titulo_Ni_Ascendiente:
  # Municipio pequeño pero sin familia numerosa ni condición de ascendiente: el art.
  # 12 bis no se aplica y el límite de 30.000 sigue vigente → $0,00 con 40.000.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Sin_Residencia:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Sin_Residencia:
  # El art. 12 bis no resucita la deducción si falta un requisito propio del art. 11
  # quater: sin residencia en Extremadura el resultado es $0,00 aunque haya familia
  # numerosa y municipio pequeño.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals false
  definition result.first_housing equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_No_Primera_Vivienda:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_No_Primera_Vivienda:
  # Tampoco el art. 12 bis sustituye el requisito de primera vivienda: sin él, $0,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Justo_Encima_Del_Limite:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Art12bis_Justo_Encima_Del_Limite:
  # En conjunta, 55.000,01 con municipio de 2.999 y familia numerosa: el art. 12 bis
  # excluye el límite y la deducción sigue siendo 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $25,000.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```

### 3.9 Suma de bases con un componente negativo

```catala
#[test]
declaration scope Test_Oracle_Extremadura_EX09_Joven_Suma_De_Bases_Cero:
  output result scope Extremadura_rural_housing_deductions.ExtremaduraYoungMortgageInterestDeduction
scope Test_Oracle_Extremadura_EX09_Joven_Suma_De_Bases_Cero:
  # General −1.000,00 + ahorro 1.000,00 = 0,00 <= 30.000,00: el límite de renta se
  # cumple. La base negativa es un dato del llamador y no anula la deducción por sí
  # sola. 1.000,00 × 0,25 = 250,00.
  definition result.mortgage_interest_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.residence_in_extremadura equals true
  definition result.first_housing equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.young_mortgage_interest_deduction = $250.00
```
