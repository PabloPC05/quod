> Using Pf_farming_forestry_and_objective_withholding

# Tests (Oracle) — W4-PF-04 Retenciones sobre actividades agrícolas, ganaderas, forestales y empresariales en estimación objetiva

Casos del **Oracle ciego**: cada valor esperado está deducido a mano del texto legal fijado y de la
`catala-metadata` congelada, nunca de una ejecución ni del módulo del Coder (`AGENTS.md` §5.2). Si un
caso no cuadra, el hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON; aquí
no se ajusta ninguna aserción.

Fuente única de los arts. 95.4, 95.5 y 95.6 RIRPF: `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`
(BOE-A-2007-6820, commit `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`) [RIRPF_439_2007]. Para los tipos
del art. 101.5 LIRPF, `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`
(BOE-A-2006-20764) [LIRPF_35_2006]. La interfaz que se prueba es la `catala-metadata` congelada por el
Planner, con huella `be69f55883ea831ad325a693d281c10d1f373476fc5b30df544409467eaa9a42`.

## Texto fijado de los preceptos que se prueban

Art. 95.4 (líneas 3031-3037), los tipos de las actividades agrícolas y ganaderas y su base:

```text
4\. Cuando los rendimientos sean contraprestación de una actividad agrícola o ganadera, se aplicarán los siguientes porcentajes de retención:

1.º Actividades ganaderas de engorde de porcino y avicultura: 1 por ciento.

2.º Restantes casos: 2 por ciento.

Estos porcentajes se aplicarán sobre los ingresos íntegros satisfechos, con excepción de las subvenciones corrientes y de capital y de las indemnizaciones.
```

Art. 95.4, párrafos tercero a quinto (líneas 3039-3049), qué es actividad agrícola o ganadera:

```text
A estos efectos se entenderán como actividades agrícolas o ganaderas aquellas mediante las cuales se obtengan directamente de las explotaciones productos naturales, vegetales o animales y no se sometan a procesos de transformación, elaboración o manufactura.

Se considerará proceso de transformación, elaboración o manufactura toda actividad para cuyo ejercicio sea preceptiva el alta en un epígrafe correspondiente a actividades industriales en las tarifas del Impuesto sobre Actividades Económicas.

Se entenderán incluidas entre las actividades agrícolas y ganaderas:

a) La ganadería independiente.

b) La prestación, por agricultores o ganaderos, de trabajos o servicios accesorios de naturaleza agrícola o ganadera, con los medios que ordinariamente son utilizados en sus explotaciones.

c) Los servicios de cría, guarda y engorde de ganado.
```

Art. 95.5 (línea 3051), el tipo forestal, con la misma base y la misma excepción:

```text
5\. Cuando los rendimientos sean contraprestación de una actividad forestal, se aplicará el tipo de retención del 2 por ciento sobre los ingresos íntegros satisfechos, con excepción de las subvenciones corrientes y de capital y de las indemnizaciones.
```

Art. 95.6.1.º (línea 3053), el tipo de la estimación objetiva, **sin** cláusula de excepción:

```text
6\. 1.º Cuando los rendimientos sean contraprestación de una de las actividades económicas previstas en el número 2.º de este apartado y se determine el rendimiento neto de la misma con arreglo al método de estimación objetiva, se aplicará el tipo de retención del 1 por ciento sobre los ingresos íntegros satisfechos.
```

Art. 95.6.2.º (líneas 3055-3076), la tabla de epígrafes del IAE, que es una calificación previa y no
lleva ninguna cifra que calcular:

```text
2.º Lo dispuesto en este apartado resultará de aplicación respecto de las actividades económicas clasificadas en los siguientes grupos y epígrafes de la Sección Primera de las Tarifas del Impuesto sobre Actividades Económicas:

|  |  |
| --- | --- |
| I.A.E. | Actividad económica |
| 314 y 315 | Carpintería metálica y fabricación de estructuras metálicas y calderería. |
| 316.2, 3, 4 y 9 | Fabricación de artículos de ferretería, cerrajería, tornillería, derivados del alambre, menaje y otros artículos en metales N.C.O.P. |
| 453 | Confección en serie de prendas de vestir y sus complementos, excepto cuando su ejecución se efectúe mayoritariamente por encargo a terceros. |
| 453 | Confección en serie de prendas de vestir y sus complementos ejecutada directamente por la propia empresa, cuando se realice exclusivamente para terceros y por encargo. |
| 463 | Fabricación en serie de piezas de carpintería, parqué y estructuras de madera para la construcción. |
| 468 | Industria del mueble de madera. |
| 474.1 | Impresión de textos o imágenes. |
| 501.3 | Albañilería y pequeños trabajos de construcción en general. |
| 504.1 | Instalaciones y montajes (excepto fontanería, frío, calor y acondicionamiento de aire). |
| 504.2 y 3 | Instalaciones de fontanería, frío, calor y acondicionamiento de aire. |
| 504.4, 5, 6, 7 y 8 | Instalación de pararrayos y similares. Montaje e instalación de cocinas de todo tipo y clase, con todos sus accesorios. Montaje e instalación de aparatos elevadores de cualquier clase y tipo. Instalaciones telefónicas, telegráficas, telegráficas sin hilos y de televisión, en edificios y construcciones de cualquier clase. Montajes metálicos e instalaciones industriales completas, sin vender ni aportar la maquinaria ni los elementos objeto de instalación o montaje. |
| 505.1, 2, 3 y 4 | Revestimientos, solados y pavimentos y colocación de aislamientos. |
| 505.5 | Carpintería y cerrajería. |
| 505.6 | Pintura de cualquier tipo y clase y revestimientos con papel, tejido o plásticos y terminación y decoración de edificios y locales. |
| 505.7 | Trabajos en yeso y escayola y decoración de edificios y locales. |
| 722 | Transporte de mercancías por carretera. |
| 757 | Servicios de mudanzas. |
```

Art. 95.6.3.º (líneas 3078-3094), la excepción de la comunicación de la estimación directa:

```text
3.º No procederá la práctica de la retención prevista en este apartado cuando, de acuerdo con lo dispuesto en el apartado 10 del artículo 99 de la Ley del Impuesto, el contribuyente que ejerza la actividad económica comunique al pagador que determina el rendimiento neto de la misma con arreglo al método de estimación directa, en cualquiera de sus modalidades.

En dichas comunicaciones se hará constar los siguientes datos:

a) Nombre, apellidos, domicilio fiscal y número de identificación fiscal del comunicante. En el caso de que la actividad económica se desarrolle a través de una entidad en régimen de atribución de rentas deberá comunicar, además, la razón social o denominación y el número de identificación fiscal de la entidad, así como su condición de representante de la misma.

b) Actividad económica que desarrolla de las previstas en el número 2.º anterior, con indicación del epígrafe del Impuesto sobre Actividades Económicas.

c) Que determina el rendimiento neto de dicha actividad con arreglo al método de estimación directa en cualquiera de sus modalidades.

d) Fecha y firma del comunicante.

e) Identificación de la persona o entidad destinataria de dicha comunicación.

Cuando con posterioridad el contribuyente volviera a determinar los rendimientos de dicha actividad con arreglo al método de estimación objetiva, deberá comunicar al pagador tal circunstancia, junto con los datos previstos en las letras a), b), d) y e) anteriores, antes del nacimiento de la obligación de retener.

En todo caso, el pagador quedará obligado a conservar las comunicaciones de datos debidamente firmadas.
```

Art. 101.5.b), c) y d) LIRPF (líneas 3838-3842), que fijan los mismos tipos y de donde viene el
reparto entre el 2 por ciento y el 1 por ciento:

```text
b) El 2 por ciento en el caso de rendimientos procedentes de actividades agrícolas o ganaderas, salvo en el caso de las actividades ganaderas de engorde de porcino y avicultura, en que se aplicará el 1 por ciento.

c) El 2 por ciento en el caso de rendimientos procedentes de actividades forestales.

d) El 1 por ciento para otras actividades empresariales que determinen su rendimiento neto por el método de estimación objetiva, en los supuestos y condiciones que reglamentariamente se establezcan.
```

## Reglas deducidas del texto (cada una con su caso)

| Regla | Deducción | Casos |
| :--- | :--- | :--- |
| R1 | Art. 95.4.2.º y 95.4.5.º (y 101.5.b y 101.5.c LIRPF): la actividad agrícola o ganadera que no sea engorde de porcino o avicultura tributa al **2 por ciento**, y la forestal también al 2 por ciento. El tipo llega por `withholding_rate` (spec congelada: «Este scope consume el tipo y no lo reconstruye»). | 1, 3, 9, 10, 11 |
| R2 | Art. 95.4.1.º (y 101.5.b LIRPF): el engorde de porcino y la avicultura tributan al **1 por ciento**. | 2, 12, 13, 14 |
| R3 | Art. 95.6.1.º (y 101.5.d LIRPF): la actividad económica de la tabla del art. 95.6.2.º cuyo rendimiento neto se determina por estimación objetiva tributa al **1 por ciento**. | 6, 15, 18 |
| R4 | Arts. 95.4, párrafo segundo, y 95.5: los porcentajes «se aplicarán sobre los ingresos íntegros satisfechos, con excepción de las subvenciones corrientes y de capital y de las indemnizaciones». Luego `withholding_base = gross_income_paid − current_and_capital_subsidies − compensation_payments` en las clases agrícola, ganadera y forestal. | 1, 2, 3, 17, 20, 21 |
| R5 | Art. 95.6.1.º: dice «sobre los ingresos íntegros satisfechos» y **no** repite la excepción, que el art. 95.6.3.º tampoco introduce. Luego en la clase de estimación objetiva `withholding_base = gross_income_paid`, sin restar subvenciones ni indemnizaciones. | 6, 8, 15, 22 |
| R6 | Art. 95.6.3.º: «No procederá la práctica de la retención **prevista en este apartado**» cuando el contribuyente comunique al pagador que determina el rendimiento neto por estimación directa. La excepción alcanza solo al apartado 6: en las clases de los arts. 95.4 y 95.5 la comunicación no libera de la retención. | 4, 5, 7 |
| R7 | La comunicación del art. 95.6.3.º suprime «la práctica de la retención», no la base: la base sigue siendo «los ingresos íntegros satisfechos» del art. 95.6.1.º y el importe retenido pasa a `$0.00`. | 7 |
| R8 | ADR 003 §3.d: el importe es un solo producto `money × decimal` con un único redondeo al céntimo; no hay producto ni división encadenados sobre `money`. | 23, 24 |
| R9 | ADR 023 §2: una base negativa conserva su signo; el suelo `$0` es de las deducciones en cuota, y esto es un importe a retener, no una deducción en cuota. | 19, 21, 22 |

## Umbrales y puntos probados

Los umbrales del ticket son los tipos del 2 por ciento y del 1 por ciento y el importe `$0`. Los
puntos de frontera son `u − 0.01`, `u` y `u + 0.01` de cada porcentaje, y `$0` con `$0.00` y `$0.01`
en la base (el punto inferior a `$0` es un importe negativo, que se prueba en los casos 19 a 22).

| Umbral | Puntos probados | Casos |
| --- | --- | --- |
| 2 por ciento (0.02) | 0.0199, 0.02, 0.0201 | 9, 10, 11 |
| 1 por ciento (0.01) | 0.0099, 0.01, 0.0101 | 12, 13, 14 (y 15 en la clase del art. 95.6) |
| `$0` | base `$0.00` y base `$0.01` | 16, 17, 18 |
| `negative_money` | `-$1,000.00` como ingreso, `-$500.00` como subvención, base negativa | 19, 20, 21, 22 |

Cada caso define **todas** las entradas del scope, incluidas las que su rama no usa, para que el
resultado no dependa de una lectura distinta de un valor que se ha quedado sin definir.

## 1. Art. 95.4 y 95.5 — base con exclusión de subvenciones e indemnizaciones

Caso de control común de la familia: `gross_income_paid = $10,000.00`,
`current_and_capital_subsidies = $1,200.00`, `compensation_payments = $300.00`, luego
`withholding_base = $10,000.00 − $1,200.00 − $300.00 = $8,500.00`.

### 1.1 Caso 1 — agrícola o ganadera (restantes casos): 2 por ciento

`$8,500.00 × 0.02 = $170.00`; la retención procede (art. 95.4.2.º).

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Agricultural_Exclusion_2pct:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Agricultural_Exclusion_2pct:
  # Art. 95.4.1.º y 2.º: no es engorde de porcino ni avicultura, así que es «restantes casos» y
  # el tipo es el 2 por ciento (101.5.b LIRPF salvo la excepción del engorde).
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $10,000.00
  # Art. 95.4, párrafo segundo: «con excepción de las subvenciones corrientes y de capital y de
  # las indemnizaciones».
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Base: $10,000.00 - $1,200.00 - $300.00 = $8,500.00
  assertion result.withholding_base = $8,500.00
  assertion result.retention_required = true
  # $8,500.00 * 0.02 = $170.00
  assertion result.withholding_amount = $170.00
```

### 1.2 Caso 2 — engorde de porcino y avicultura: 1 por ciento

Misma base (`$8,500.00`), tipo del art. 95.4.1.º: `$8,500.00 × 0.01 = $85.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Pork_Poultry_Exclusion_1pct:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Pork_Poultry_Exclusion_1pct:
  # Art. 95.4.1.º: «Actividades ganaderas de engorde de porcino y avicultura: 1 por ciento».
  definition result.activity_class equals PorkOrPoultryFatteningActivity
  definition result.withholding_rate equals 0.01
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Base: $10,000.00 - $1,200.00 - $300.00 = $8,500.00
  assertion result.withholding_base = $8,500.00
  assertion result.retention_required = true
  # $8,500.00 * 0.01 = $85.00
  assertion result.withholding_amount = $85.00
```

### 1.3 Caso 3 — forestal: el art. 95.5 repite la base y el 2 por ciento

`$8,500.00 × 0.02 = $170.00`. El art. 95.5 dice literalmente «sobre los ingresos íntegros
satisfechos, con excepción de las subvenciones corrientes y de capital y de las indemnizaciones», la
misma base que el art. 95.4.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Forestry_Exclusion_2pct:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Forestry_Exclusion_2pct:
  # Art. 95.5: «se aplicará el tipo de retención del 2 por ciento sobre los ingresos íntegros
  # satisfechos, con excepción de las subvenciones corrientes y de capital y de las
  # indemnizaciones». 101.5.c LIRPF: el 2 por ciento de las actividades forestales.
  definition result.activity_class equals ForestryActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $8,500.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $170.00
```

## 2. Art. 95.6 — base sin exclusión y la no retención del 95.6.3.º

### 2.1 Caso 6 — estimación objetiva: 1 por ciento sin restar subvenciones ni indemnizaciones

Art. 95.6.1.º aplica el 1 por ciento «sobre los ingresos íntegros satisfechos» y no menciona la
excepción de los arts. 95.4 y 95.5; el art. 95.6.3.º tampoco la introduce. Luego
`withholding_base = $10,000.00` (no `$8,500.00`) y `$10,000.00 × 0.01 = $100.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Objective_No_Exclusion_1pct:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Objective_No_Exclusion_1pct:
  # Art. 95.6.1.º: «se aplicará el tipo de retención del 1 por ciento sobre los ingresos íntegros
  # satisfechos», sin la cláusula de excepción de los arts. 95.4 y 95.5.
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 0.01
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Base: los ingresos íntegros satisfechos, sin excluir subvenciones ni indemnizaciones.
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.01 = $100.00
  assertion result.withholding_amount = $100.00
```

### 2.2 Caso 7 — la comunicación del art. 95.6.3.º suprime la retención del apartado 6

Mismas entradas que el caso 6 con `taxpayer_communicated_direct_estimation_to_payer = true`: «No
procederá la práctica de la retención prevista en este apartado». El importe retenido es `$0.00` y
la retención no procede; la base sigue siendo los ingresos íntegros del art. 95.6.1.º (`$10,000.00`),
porque el precepto suprime la práctica de la retención, no la definición de la base.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Objective_Direct_Estimation_No_Withholding:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Objective_Direct_Estimation_No_Withholding:
  # Art. 95.6.3.º: «No procederá la práctica de la retención prevista en este apartado cuando [...]
  # el contribuyente [...] comunique al pagador que determina el rendimiento neto de la misma con
  # arreglo al método de estimación directa».
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 0.01
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals true
  # La base del art. 95.6.1.º no cambia: el 95.6.3.º suprime la retención, no la base.
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = false
  assertion result.withholding_amount = $0.00
```

### 2.3 Caso 4 — la comunicación no libera de la retención de los arts. 95.4 y 95.5

El art. 95.6.3.º limita la excepción a «la retención **prevista en este apartado**», y el apartado 6
es el de la estimación objetiva. En una actividad agrícola o ganadera del art. 95.4 la comunicación
de la estimación directa no exonera al pagador: la retención sigue siendo
`$8,500.00 × 0.02 = $170.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Agricultural_Direct_Estimation_Still_Withheld:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Agricultural_Direct_Estimation_Still_Withheld:
  # Art. 95.6.3.º: «la retención prevista en este apartado», es decir la del apartado 6. El art.
  # 95.4 no tiene excepción de comunicación, así que el tipo del 2 por ciento se practica igual.
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals true
  assertion result.withholding_base = $8,500.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $170.00
```

### 2.4 Caso 5 — ídem en la actividad forestal del art. 95.5

El art. 95.5 tampoco prevé la comunicación de la estimación directa: `$8,500.00 × 0.02 = $170.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Forestry_Direct_Estimation_Still_Withheld:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Forestry_Direct_Estimation_Still_Withheld:
  # Art. 95.5, sin excepción de comunicación; el 95.6.3.º solo alcanza al apartado 6.
  definition result.activity_class equals ForestryActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals true
  assertion result.withholding_base = $8,500.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $170.00
```

### 2.5 Caso 8 — solo subvenciones, y aun así no se excluyen en el art. 95.6

`gross_income_paid = $5,000.00` con `current_and_capital_subsidies = $500.00` e indemnizaciones a
cero: en la estimación objetiva la base sigue siendo el ingreso íntegro (`$5,000.00`, no
`$4,500.00`) y el importe es `$5,000.00 × 0.01 = $50.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Objective_Subsidies_Not_Excluded:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Objective_Subsidies_Not_Excluded:
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 0.01
  definition result.gross_income_paid equals $5,000.00
  definition result.current_and_capital_subsidies equals $500.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Art. 95.6.1.º: «sobre los ingresos íntegros satisfechos», sin excepción de subvenciones.
  assertion result.withholding_base = $5,000.00
  assertion result.retention_required = true
  # $5,000.00 * 0.01 = $50.00
  assertion result.withholding_amount = $50.00
```

## 3. Frontera del 2 por ciento (art. 95.4.2.º y 95.5): 0.0199, 0.02 y 0.0201

Base de control de los tres: `$10,000.00` sin subvenciones ni indemnizaciones.

| Punto | `withholding_rate` | `withholding_amount` |
| --- | --- | --- |
| `u − 0.01` | 0.0199 | $199.00 |
| `u` | 0.02 | $200.00 |
| `u + 0.01` | 0.0201 | $201.00 |

### 3.1 Caso 9 — 0.0199

`$10,000.00 × 0.0199 = $199.00` (exacto en céntimos: 1.000.000 céntimos × 0.0199 = 19.900 céntimos).

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Two_Percent_Below:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Two_Percent_Below:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.0199
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.0199 = $199.00
  assertion result.withholding_amount = $199.00
```

### 3.2 Caso 10 — 0.02

`$10,000.00 × 0.02 = $200.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Two_Percent_At:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Two_Percent_At:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.02 = $200.00
  assertion result.withholding_amount = $200.00
```

### 3.3 Caso 11 — 0.0201

`$10,000.00 × 0.0201 = $201.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Two_Percent_Above:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Two_Percent_Above:
  definition result.activity_class equals ForestryActivity
  definition result.withholding_rate equals 0.0201
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.0201 = $201.00
  assertion result.withholding_amount = $201.00
```

## 4. Frontera del 1 por ciento (arts. 95.4.1.º y 95.6.1.º): 0.0099, 0.01 y 0.0101

Base de control: `$10,000.00`.

| Punto | `withholding_rate` | `withholding_amount` |
| --- | --- | --- |
| `u − 0.01` | 0.0099 | $99.00 |
| `u` | 0.01 | $100.00 |
| `u + 0.01` | 0.0101 | $101.00 |

### 4.1 Caso 12 — 0.0099

`$10,000.00 × 0.0099 = $99.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_One_Percent_Below:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_One_Percent_Below:
  definition result.activity_class equals PorkOrPoultryFatteningActivity
  definition result.withholding_rate equals 0.0099
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.0099 = $99.00
  assertion result.withholding_amount = $99.00
```

### 4.2 Caso 13 — 0.01

`$10,000.00 × 0.01 = $100.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_One_Percent_At:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_One_Percent_At:
  definition result.activity_class equals PorkOrPoultryFatteningActivity
  definition result.withholding_rate equals 0.01
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.01 = $100.00
  assertion result.withholding_amount = $100.00
```

### 4.3 Caso 14 — 0.0101

`$10,000.00 × 0.0101 = $101.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_One_Percent_Above:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_One_Percent_Above:
  definition result.activity_class equals PorkOrPoultryFatteningActivity
  definition result.withholding_rate equals 0.0101
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.0101 = $101.00
  assertion result.withholding_amount = $101.00
```

### 4.4 Caso 15 — el 1 por ciento del art. 95.6.1.º sobre la base sin exclusión

La misma frontera superior del 1 por ciento, pero en la clase de la estimación objetiva:
`withholding_base = $10,000.00` (las subvenciones de `$1,200.00` **no** se excluyen, R5) y
`$10,000.00 × 0.0101 = $101.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_One_Percent_Above_Objective:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_One_Percent_Above_Objective:
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 0.0101
  definition result.gross_income_paid equals $10,000.00
  definition result.current_and_capital_subsidies equals $1,200.00
  definition result.compensation_payments equals $300.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Art. 95.6.1.º: la base son los ingresos íntegros, sin la excepción del art. 95.4.
  assertion result.withholding_base = $10,000.00
  assertion result.retention_required = true
  # $10,000.00 * 0.0101 = $101.00
  assertion result.withholding_amount = $101.00
```

## 5. Frontera de `$0` en la base: `$0.00` y `$0.01`

### 5.1 Caso 16 — base `$0.00` con la retención procedente

Sin ingresos, la base es `$0.00` y el importe `$0.00`, pero la obligación de retener existe: el art.
95.4 no la condiciona a que la base sea positiva, y el suelo `$0` de ADR 003 §4.1 es de las
deducciones en cuota, no de una base de retención.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Zero_Base:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Zero_Base:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $0.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Base: $0.00 - $0.00 - $0.00 = $0.00
  assertion result.withholding_base = $0.00
  assertion result.retention_required = true
  # $0.00 * 0.02 = $0.00
  assertion result.withholding_amount = $0.00
```

### 5.2 Caso 17 — base `$0.01`: la exclusión deja un céntimo de base

`gross_income_paid = $100.00` y `current_and_capital_subsidies = $99.99` dejan
`withholding_base = $0.01`; el importe es `$0.01 × 0.02 = $0.0002`, que redondeado al céntimo
(ADR 003 §3.d) es `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_One_Cent_Base:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_One_Cent_Base:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $100.00
  definition result.current_and_capital_subsidies equals $99.99
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Base: $100.00 - $99.99 - $0.00 = $0.01
  assertion result.withholding_base = $0.01
  assertion result.retention_required = true
  # $0.01 * 0.02 = $0.0002 -> $0.00 (un solo redondeo al céntimo)
  assertion result.withholding_amount = $0.00
```

### 5.3 Caso 18 — base `$0.00` en la clase del art. 95.6

Sin ingresos y con subvenciones a cero, la base es `$0.00` también en la estimación objetiva y la
retención procede: `$0.00 × 0.01 = $0.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Zero_Base_Objective:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Zero_Base_Objective:
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 0.01
  definition result.gross_income_paid equals $0.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $0.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $0.00
```

## 6. Clase de entrada `negative_money` — el signo se conserva

### 6.1 Caso 19 — ingresos íntegros negativos

`gross_income_paid = -$1,000.00` (una rectificación de ingresos satisfechos): la base es
`-$1,000.00` y el importe `-$1,000.00 × 0.02 = -$20.00`. ADR 023 §2: una base negativa conserva su
signo, no se eleva a `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Negative_Gross_Income:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Negative_Gross_Income:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals -$1,000.00
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = -$1,000.00
  assertion result.retention_required = true
  # -$1,000.00 * 0.02 = -$20.00
  assertion result.withholding_amount = -$20.00
```

### 6.2 Caso 20 — subvención negativa (reintegro) que **aumenta** la base

`current_and_capital_subsidies = -$500.00`: la excepción del art. 95.4 resta la subvención, y restar
una subvención negativa la suma, luego
`withholding_base = $10,000.00 − (-$500.00) − $0.00 = $10,500.00` y
`$10,500.00 × 0.02 = $210.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Negative_Subsidy:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Negative_Subsidy:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $10,000.00
  # Reintegro de una subvención percibida en un ejercicio anterior: importe negativo literal.
  definition result.current_and_capital_subsidies equals -$500.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Base: $10,000.00 - (-$500.00) - $0.00 = $10,500.00
  assertion result.withholding_base = $10,500.00
  assertion result.retention_required = true
  # $10,500.00 * 0.02 = $210.00
  assertion result.withholding_amount = $210.00
```

### 6.3 Caso 21 — subvenciones e indemnizaciones mayores que los ingresos

`gross_income_paid = $1,000.00` con `current_and_capital_subsidies = $1,500.00`:
`withholding_base = $1,000.00 − $1,500.00 − $0.00 = -$500.00` y
`-$500.00 × 0.02 = -$10.00`. La excepción del art. 95.4 no está limitada al importe de los ingresos
y ADR 023 §2 manda conservar el signo.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Exclusions_Exceed_Income:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Exclusions_Exceed_Income:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $1,000.00
  definition result.current_and_capital_subsidies equals $1,500.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Base: $1,000.00 - $1,500.00 - $0.00 = -$500.00 (conserva el signo, ADR 023 §2)
  assertion result.withholding_base = -$500.00
  assertion result.retention_required = true
  # -$500.00 * 0.02 = -$10.00
  assertion result.withholding_amount = -$10.00
```

### 6.4 Caso 22 — ingresos negativos en la clase del art. 95.6

Sin exclusión, la base es el ingreso negativo tal cual: `-$1,000.00 × 0.01 = -$10.00`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Negative_Gross_Income_Objective:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Negative_Gross_Income_Objective:
  definition result.activity_class equals BusinessActivityUnderObjectiveEstimation
  definition result.withholding_rate equals 0.01
  definition result.gross_income_paid equals -$1,000.00
  definition result.current_and_capital_subsidies equals $2,000.00
  definition result.compensation_payments equals $500.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  # Art. 95.6.1.º: la base son los ingresos íntegros, sin restar subvenciones ni indemnizaciones.
  assertion result.withholding_base = -$1,000.00
  assertion result.retention_required = true
  # -$1,000.00 * 0.01 = -$10.00
  assertion result.withholding_amount = -$10.00
```

## 7. Redondeo único al céntimo (ADR 003 §3.d)

### 7.1 Caso 23 — un solo producto que no da céntimos exactos

`withholding_base = $8,533.33` (ingresos íntegros, sin exclusiones) y 2 por ciento:
853.333 céntimos × 0.02 = 17.066,66 céntimos → `$170.67`. No hay dos productos ni dos divisiones
encadenados sobre `money`: la cadena es un único `money × decimal`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Single_Rounding_Two_Percent:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Single_Rounding_Two_Percent:
  definition result.activity_class equals AgriculturalOrLivestockActivity
  definition result.withholding_rate equals 0.02
  definition result.gross_income_paid equals $8,533.33
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $8,533.33
  assertion result.retention_required = true
  # 853.333 céntimos * 0.02 = 17.066,66 céntimos -> $170.67
  assertion result.withholding_amount = $170.67
```

### 7.2 Caso 24 — frontera inferior del 2 por ciento con un tipo de cuatro decimales

`$8,533.33 × 0.0199`: 853.333 × 0.0199 = 16.981,3267 céntimos → `$169.81`.

```catala
#[test]
declaration scope Test_Oracle_W4PF04_Single_Rounding_Rate_Below:
  output result scope Pf_farming_forestry_and_objective_withholding.PfFarmingForestryAndObjectiveWithholding

scope Test_Oracle_W4PF04_Single_Rounding_Rate_Below:
  definition result.activity_class equals ForestryActivity
  definition result.withholding_rate equals 0.0199
  definition result.gross_income_paid equals $8,533.33
  definition result.current_and_capital_subsidies equals $0.00
  definition result.compensation_payments equals $0.00
  definition result.taxpayer_communicated_direct_estimation_to_payer equals false
  assertion result.withholding_base = $8,533.33
  assertion result.retention_required = true
  # 853.333 céntimos * 0.0199 = 16.981,3267 céntimos -> $169.81
  assertion result.withholding_amount = $169.81
```
