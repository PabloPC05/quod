> Using Andalucia_education_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-AN-06 Deducción autonómica por gastos educativos (Andalucía, art. 15)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre
JSON del ticket.

Texto fijado: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (`BOE-A-2021-17915`, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), **artículo 15** (líneas 339-356) y, por remisión del
art. 15.6, el art. 60 (obligaciones formales, líneas 1231-1236). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/andalucia.json`, con huella
`69dd1ecaa044a308ad124a38416851cd69d0eef14802f31c8416f0701b124587`.

## 0. Texto del artículo (cita literal)

**Artículo 15. Deducción autonómica por gastos educativos.**

1\. Los contribuyentes tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la
renta de las personas físicas una deducción del 15% de las cantidades satisfechas en el periodo
impositivo por los gastos de enseñanza escolar o extraescolar de idiomas, de informática o de ambas,
con un máximo de 150 euros anuales por cada descendiente.

2\. Se considerarán gastos de enseñanza escolar de idiomas, de informática, o de ambas, las
cantidades satisfechas a los centros docentes en concepto de gastos de escolaridad, en la proporción
correspondiente a dichas materias o asignaturas, así como a aquellas que sean impartidas en un idioma
extranjero. Dicha proporción se determinará en función del número total de horas lectivas que dichas
materias o asignaturas representen en el conjunto de horas lectivas del curso escolar.

2 bis. Se considerarán gastos de enseñanza extraescolar de idiomas, de informática, o de ambas, las
cantidades satisfechas en contraprestación por los servicios de enseñanza de dichas materias
prestados por otro tipo de centros no comprendidos en el apartado 2, ya sean privados o públicos,
oficiales o no, tales como las academias y las escuelas oficiales de idiomas. También tendrán dicha
consideración las cantidades abonadas a personas físicas, dadas de alta en el correspondiente
epígrafe del impuesto sobre actividades económicas (IAE), en contraprestación por clases
particulares que se impartan sobre dichas materias en domicilios particulares o en lugares no
destinados u organizados específicamente a tal fin.

3\. Esta deducción se aplicará respecto de aquellos descendientes por los que se tenga derecho al
mínimo por descendiente regulado en la normativa estatal del impuesto sobre la renta de las personas
físicas.

4\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases
imponibles general y del ahorro no sea superior a 80.000 euros en caso de tributación individual o a
100.000 euros en caso de tributación conjunta.

5\. Tendrá derecho a aplicar esta deducción quien satisfaga de forma efectiva los gastos. Cuando haya
más de un contribuyente con derecho a la aplicación de la deducción, la misma se aplicará sobre la
base de las cantidades que cada declarante hubiera satisfecho, con el límite máximo de deducción
previsto en el apartado 1.

6\. El derecho a disfrutar de la deducción se justificará de acuerdo con lo previsto en el artículo 60.

## 1. Reglas de traducción aplicadas (ADR 003, ADR 004 y ADR 005)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «una deducción del 15% de las cantidades satisfechas» (art. 15.1) | `15% × gasto` por cada importe de la lista | lectura literal; `15%` es `0.15` (`docs/CATALA_1X_SPEC.md` §2) |
| «con un máximo de 150 euros anuales **por cada descendiente**» (art. 15.1) | el tope se agota elemento a elemento: `Σ min(15% × gasto_i, 150)` | ADR 004 §8 y `global_caps` de `andalucia.json`, `scope: "descendiente"` |
| «con el límite máximo de deducción previsto en el apartado 1» (art. 15.5) | el tope es por descendiente **y por declarante**: no hay reparto dentro del scope | ADR 005 §3 |
| «no sea superior a 80.000 euros … o a 100.000 euros» (art. 15.4) | `suma <= $80,000` en individual y `<= $100,000` en conjunta | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| «la suma de las bases imponibles general y del ahorro» (art. 15.4) | se suma antes de comparar; una base negativa no quita derecho | lectura literal y ADR 003 §4.1 |
| toda deducción en cuota | el importe nunca es negativo: cada sumando se acota en `$0` | ADR 003 §4.1 y nota de redondeo de la spec congelada |
| el 15 % de un importe | un solo producto y un solo redondeo a céntimos, alejándose de cero | ADR 003 §3.d.1 y §3.e.1 |

Dos precisiones de la spec congelada que **no** se prueban aquí porque no llegan al scope (ADR 003
§4.2 y §4.4):

- **Art. 15.2 y 15.2 bis** (proporción por horas lectivas, academias, escuelas oficiales de idiomas y
  clases particulares de personas dadas de alta en el IAE) son calificaciones del gasto: el llamador
  entrega el importe que ya da derecho a la deducción.
- **Art. 15.3** (solo descendientes con derecho al mínimo por descendientes del art. 58 LIRPF, con su
  umbral de edad y su límite de rentas) y **art. 15.6** (justificación con el art. 60) son
  precondiciones del llamador: la lista llega depurada y documentada.

## 2. Las cuentas a mano

La deducción del scope es, para cada declarante, con `s = general_tax_base + savings_tax_base`:

```
                    ⎧ $0.00                              si s > 80.000,00  (individual)
                    ⎪                                    si s > 100.000,00 (conjunta)
  deducción =       ⎨
                    ⎪ Σ_i  min( max( redondeo_al_centimo(15 % × gasto_i), $0.00 ), $150.00 )
                    ⎩                                    en otro caso
```

El redondeo al céntimo de `money` es **alejándose de cero** (ADR 003 §3.d.1 y §3.e.1), y el tope y el
suelo se aplican al importe ya redondeado: el redondeo es la conversión del producto legal a `money`
y los dos acotados son mínimos y máximos entre importes legales en `money`.

### 2.1 El 15 % y el redondeo al céntimo

| Gasto | 15 % exacto | Redondeo alejándose de cero | Qué separa |
| ---: | ---: | ---: | :--- |
| 0,01 | 0,0015 | $0.00 | por debajo del medio céntimo |
| 0,02 | 0,003 | $0.00 | por debajo del medio céntimo |
| 0,30 | 0,045 | $0.05 | **medio céntimo exacto**: truncar daría $0.04 |
| 0,34 | 0,051 | $0.05 | un pelo por encima del medio céntimo |
| 1,00 | 0,15 | $0.15 | sin fracción |
| 3,33 | 0,4995 | $0.50 | a un céntimo del salto |
| 100,00 | 15,00 | $15.00 | sin fracción |
| 100,05 | 15,0075 | $15.01 | tres cuartos de céntimo |
| 100,10 | 15,015 | $15.02 | **medio céntimo exacto**: truncar daría $15.01 |
| 500,00 | 75,00 | $75.00 | sin fracción |

### 2.2 El tope de 150,00 € (art. 15.1)

El tope se alcanza cuando `15 % × gasto = 150,00`, es decir con **1.000,00 euros exactos de gasto**
(`150 ÷ 0,15 = 1.000,00`). La frontera se escribe en los dos espacios, porque el redondeo al céntimo
mueve el punto en que el tope empieza a recortar algo:

| Gasto | 15 % exacto | Redondeo | El tope corta | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 999,90 (`u − 0,01` **en deducción**, mitad exacta) | 149,985 | $149.99 | no | $149.99 |
| 999,96 (último gasto que da 149,99) | 149,994 | $149.99 | no | $149.99 |
| 999,97 (primero que llega al tope redondeando) | 149,9955 | $150.00 | no | $150.00 |
| 999,99 (`u − 0,01` **en gasto**) | 149,9985 | $150.00 | no: ya redondea al tope | $150.00 |
| 1.000,00 (`u` exacto) | 150,000 | $150.00 | no: tope exacto | $150.00 |
| 1.000,01 (`u + 0,01` en gasto) | 150,0015 | $150.00 | no: menos de un céntimo | $150.00 |
| 1.000,03 | 150,0045 | $150.00 | no | $150.00 |
| 1.000,04 (primer céntimo que recorta) | 150,006 | $150.01 | **sí, 0,01** | $150.00 |
| 1.000,10 | 150,015 | $150.02 | sí, 0,02 | $150.00 |
| 20.000,00 (muy por encima) | 3.000,000 | $3,000.00 | sí, 2.850,00 | $150.00 |

Que 999,99 dé exactamente el tope es la razón de que el `u − 0,01` del umbral se pruebe **también** en
999,90 y 999,96: en el espacio del gasto, `999,99 = 1.000,00 − 0,01` ya está pegado al tope por el
redondeo, de modo que el último céntimo de gasto que deja la deducción en 149,99 es 999,96 y el
primero que la lleva a 150,00 es 999,97. Ninguno de los dos se deduce del vecino: cada uno tiene su
propio producto escrito al lado.

### 2.3 El tope es por descendiente, no del agregado (art. 15.1, ADR 004 §8)

La diferencia entre «tope por descendiente» y «tope único del total» solo se ve cuando un descendiente
agota su tope y otro no:

| Gastos | Por descendiente (la ley) | Tope del agregado (lectura descartada) |
| :--- | ---: | ---: |
| 2.000,00 + 100,00 | 150,00 + 15,00 = **165,00** | mínimo(15 % × 2.100,00; 300,00) = 300,00 |
| 20.000,00 × 3 | 150,00 × 3 = **450,00** | 150,00 (tope único de la declaración) |
| 1.000,00 + 999,96 | 150,00 + 149,99 = **299,99** | 300,00 (redondear el agregado) |

### 2.4 El límite de renta del art. 15.4

«No sea superior a» es `<=` (ADR 003 §1.1): 80.000,00 y 100.000,00 exactos **sí** dan derecho. La
frontera se mide sobre la **suma** de las dos bases (con las dos repartidas y con una sola) y se cruzan
las dos modalidades, porque aplicar el umbral individual en conjunta —o el conjunto en individual— es
el error que este artículo admite:

| Modalidad | Suma de bases | ¿Derecho? | Con gasto 1.000,00 |
| :--- | ---: | :--- | ---: |
| Individual | 79.999,99 | sí | $150.00 |
| Individual | 80.000,00 | sí (exacto) | $150.00 |
| Individual | 80.000,01 | no | $0.00 |
| Individual | 40.000,00 + 40.000,00 = 80.000,00 | sí | $150.00 |
| Individual | 40.000,00 + 40.000,01 = 80.000,01 | no | $0.00 |
| Individual | 0,00 + 80.000,00 = 80.000,00 (solo ahorro) | sí | $150.00 |
| Individual | 79.999,99 + 0,02 = 80.000,01 | no | $0.00 |
| Individual | 100.000,00 | no: el umbral conjunto no aplica aquí | $0.00 |
| Individual | 90.000,00 | no | $0.00 |
| Conjunta | 99.999,99 | sí | $150.00 |
| Conjunta | 100.000,00 | sí (exacto) | $150.00 |
| Conjunta | 100.000,01 | no | $0.00 |
| Conjunta | 95.000,00 + 5.000,00 = 100.000,00 | sí | $150.00 |
| Conjunta | 95.000,00 + 5.000,01 = 100.000,01 | no | $0.00 |
| Conjunta | 80.000,01 | sí: el umbral individual no aplica aquí | $150.00 |
| Conjunta | 90.000,00 | sí | $150.00 |

## 3. Casos

Todos los escenarios fijan las cuatro entradas del contrato congelado (`descendant_education_expenses`,
`general_tax_base`, `savings_tax_base` y `filing_mode`) y aseveran la salida
`education_expenses_deduction`.

### 3.1 Art. 15.4 — frontera de 80.000,00 € en tributación individual

La base de gasto es siempre una sola de 1.000,00 euros —la deducción plena del art. 15.1, 150,00— y
lo único que cambia es la suma de las bases: así el caso aísla la puerta de renta del cálculo del
importe.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Below_79999_99_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Below_79999_99_150_00:
  # u − 0,01 del umbral individual: 79.999,99 no es superior a 80.000, así que el art. 15.4 se
  # cumple y la deducción es la del art. 15.1: 15 % × 1.000,00 = 150,00, que es el tope exacto.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_At_80000_00_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_At_80000_00_150_00:
  # u del umbral individual: «no sea superior a 80.000 euros» incluye el valor exacto (ADR 003
  # §1.1). 15 % × 1.000,00 = 150,00 = tope → 150,00 y no 0,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Above_80000_01_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Above_80000_01_0_00:
  # u + 0,01 del umbral individual: 80.000,01 sí supera 80.000 y el art. 15.4 deja sin derecho.
  # La deducción es 0,00 aunque el gasto dé 150,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Split_Bases_At_Limit_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Split_Bases_At_Limit_150_00:
  # El umbral se mide sobre la suma: 40.000,00 + 40.000,00 = 80.000,00 = u → derecho.
  # 15 % × 1.000,00 = 150,00 → 150,00. Comparar solo una base (40.000) también cumpliría; el
  # caso siguiente es el que discrimina.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Split_Bases_Above_Limit_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Split_Bases_Above_Limit_0_00:
  # Suma 40.000,00 + 40.000,01 = 80.000,01: cada base por separado está muy por debajo del
  # umbral, pero la suma lo supera un céntimo → 0,00 (art. 15.4).
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Savings_Only_At_Limit_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Savings_Only_At_Limit_150_00:
  # Suma con la base del ahorro sola: 0,00 + 80.000,00 = 80.000,00 = u → derecho → 150,00.
  # Una implementación que mirase solo la base general daría derecho aquí y también en el caso
  # de 79.999,99 + 0,02, donde la respuesta es 0,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $80,000.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Last_Cent_From_Savings_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_Last_Cent_From_Savings_0_00:
  # Último céntimo que rompe el umbral: 79.999,99 + 0,02 = 80.000,01 → sin derecho → 0,00.
  # Es el mismo par que el caso de 79.999,99 + 0,00, con el 0,02 de la base del ahorro.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.02
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_At_Joint_Threshold_100000_00_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_At_Joint_Threshold_100000_00_0_00:
  # 100.000,00 es el umbral de la tributación conjunta y aquí la modalidad es individual: la
  # suma supera 80.000 y no hay derecho → 0,00. Es el caso que separa los dos umbrales del
  # art. 15.4 en la modalidad individual.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Individual_90000_00_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Individual_90000_00_0_00:
  # 90.000,00 en individual: por encima de 80.000 y por debajo de 100.000 → 0,00. Su pareja en
  # conjunta (misma suma, otra modalidad) da 150,00 en §3.2.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $90,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

### 3.2 Art. 15.4 — frontera de 100.000,00 € en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Below_99999_99_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Below_99999_99_150_00:
  # u − 0,01 del umbral conjunto: 99.999,99 cumple el art. 15.4 → 15 % × 1.000,00 = 150,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Joint_At_100000_00_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Joint_At_100000_00_150_00:
  # u del umbral conjunto: 100.000,00 exactos cumplen («no sea superior») → 150,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Above_100000_01_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Above_100000_01_0_00:
  # u + 0,01 del umbral conjunto: 100.000,01 no da derecho → 0,00 y no 150,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Split_Bases_At_Limit_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Split_Bases_At_Limit_150_00:
  # Suma repartida en el límite: 95.000,00 + 5.000,00 = 100.000,00 = u → 150,00. Ninguna base
  # llega sola al umbral, así que el caso exige la suma.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Split_Bases_Above_Limit_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Split_Bases_Above_Limit_0_00:
  # Misma suma un céntimo por encima: 95.000,00 + 5.000,01 = 100.000,01 → 0,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Above_Individual_Threshold_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Joint_Above_Individual_Threshold_150_00:
  # 80.000,01 en conjunta: supera el umbral individual pero no el conjunto, así que el art. 15.4
  # se cumple → 150,00. Es el caso que descarta aplicar 80.000 también en conjunta.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Income_Joint_90000_00_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Income_Joint_90000_00_150_00:
  # 90.000,00 en conjunta: por debajo de 100.000 → 150,00 (en individual el mismo importe da
  # 0,00, §3.1).
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $90,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

### 3.3 La cadena de excepciones: la puerta del art. 15.4 prevalece sobre el tope y sobre el 15 %

El artículo no tiene dos `label` en prelación, pero sí un orden que se prueba: el apartado 4 concede
o niega el derecho y los apartados 1 y 5 solo lo cuantifican. Un solo céntimo por encima del umbral
deja la deducción en `$0` aunque el gasto sea enorme; el suelo del `$0` de cada sumando y su tope, en
cambio, no pueden sacar el resultado de la puerta.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Gate_Prevails_Over_The_Cap_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Gate_Prevails_Over_The_Cap_0_00:
  # El art. 15.4 prevalece sobre el tope del art. 15.1: el gasto de 20.000,00 daría 3.000,00
  # recortados a 150,00, pero la renta supera el umbral un céntimo → 0,00.
  definition result.descendant_education_expenses equals [$20,000.00]
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Gate_Prevails_Over_Two_Descendants_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Gate_Prevails_Over_Two_Descendants_0_00:
  # Conjunta con suma 60.000,00 + 40.000,01 = 100.000,01 y dos descendientes que darían
  # 150,00 + 150,00 = 300,00: la puerta los anula → 0,00 y no 300,00 ni 150,00.
  definition result.descendant_education_expenses equals [$1,000.00; $1,000.00]
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $40,000.01
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Gate_With_Empty_List_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Gate_With_Empty_List_0_00:
  # La puerta cerrada con la lista vacía: sin descendientes no hay sumandos y sin derecho no hay
  # deducción → 0,00, sin conflicto entre las dos causas.
  definition result.descendant_education_expenses equals []
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Bases_Zero_Are_Not_Over_The_Limit_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Bases_Zero_Are_Not_Over_The_Limit_150_00:
  # Dos bases a cero: la suma 0,00 no supera 80.000 → derecho → 15 % × 1.000,00 = 150,00. El
  # cero de una base no es la ausencia de dato.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

### 3.4 Bases imponibles negativas (art. 15.4)

La base imponible general puede ser negativa (arts. 48 y 50 LIRPF, ADR 003 §4.1) y el art. 15.4 solo
niega el derecho cuando la suma **es superior** a los umbrales: una suma negativa no lo es.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_Bases_Do_Not_Remove_The_Right_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_Bases_Do_Not_Remove_The_Right_150_00:
  # Las dos bases negativas: -5.000,00 + -1.000,00 = -6.000,00, que no es superior a 80.000 →
  # derecho → 15 % × 1.000,00 = 150,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_General_Base_With_Savings_At_Limit_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_General_Base_With_Savings_At_Limit_150_00:
  # Base general negativa y base del ahorro alta: -10.000,00 + 90.000,00 = 80.000,00 = u →
  # derecho → 150,00. Con la base del ahorro sola (90.000) no habría derecho: el caso exige
  # sumar la negativa.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $90,000.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_Bases_Joint_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_Bases_Joint_150_00:
  # Lo mismo en conjunta: -10.000,00 + 0,00 = -10.000,00 ≤ 100.000 → 150,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.education_expenses_deduction = $150.00
```

### 3.5 Art. 15.1 — el 15 % y el redondeo al céntimo

Cada caso aísla un punto de la tabla §2.1. El redondeo de `money` es al céntimo más próximo y
alejándose de cero (ADR 003 §3.e.1), de modo que el medio céntimo sube; truncar o redondear al par
fallan en los casos marcados.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_100_00_15_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_100_00_15_00:
  # 15 % × 100,00 = 15,00 exacto, sin fracción de céntimo.
  definition result.descendant_education_expenses equals [$100.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Rounding_Half_Cent_Away_From_Zero_15_02:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Rounding_Half_Cent_Away_From_Zero_15_02:
  # 15 % × 100,10 = 15,015: medio céntimo exacto, que se redondea alejándose de cero → 15,02.
  # Truncar daría 15,01 y redondear al par daría 15,02 por casualidad, así que el caso que
  # descarta el truncamiento es este.
  definition result.descendant_education_expenses equals [$100.10]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $15.02
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Rounding_Three_Quarters_Of_Cent_15_01:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Rounding_Three_Quarters_Of_Cent_15_01:
  # 15 % × 100,05 = 15,0075: por encima del medio céntimo → 15,01.
  definition result.descendant_education_expenses equals [$100.05]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $15.01
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Rounding_Exact_Half_Cent_Of_Five_Cents_0_05:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Rounding_Exact_Half_Cent_Of_Five_Cents_0_05:
  # 15 % × 0,30 = 0,045: medio céntimo exacto entre 0,04 y 0,05 → 0,05 alejándose de cero.
  # Redondear al par daría 0,04.
  definition result.descendant_education_expenses equals [$0.30]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.05
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Rounding_Below_Half_Cent_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Rounding_Below_Half_Cent_0_00:
  # 15 % × 0,02 = 0,003, por debajo del medio céntimo → 0,00. Un importe legal puede redondear
  # a cero sin ser negativo.
  definition result.descendant_education_expenses equals [$0.02]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Rounding_Of_One_Cent_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Rounding_Of_One_Cent_0_00:
  # 15 % × 0,01 = 0,0015 → 0,00. Es el gasto mínimo con representación en `money`.
  definition result.descendant_education_expenses equals [$0.01]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_3_33_0_50:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_3_33_0_50:
  # 15 % × 3,33 = 0,4995: justo por debajo del medio céntimo → 0,50.
  definition result.descendant_education_expenses equals [$3.33]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.50
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_1_00_0_15:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_1_00_0_15:
  # 15 % × 1,00 = 0,15 exacto.
  definition result.descendant_education_expenses equals [$1.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.15
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_500_00_75_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Fifteen_Percent_Of_500_00_75_00:
  # 15 % × 500,00 = 75,00, la mitad del tope.
  definition result.descendant_education_expenses equals [$500.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $75.00
```

### 3.6 Art. 15.1 — frontera del tope de 150,00 €

Los diez puntos de la tabla §2.2, cada uno con su propio producto. La frontera en el espacio de la
deducción (149,99 / 150,00) y en el espacio del gasto (999,99 / 1.000,00 / 1.000,01) no coinciden
por el redondeo, y por eso se prueban las dos.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Below_Last_Cent_Of_149_99_999_90:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Below_Last_Cent_Of_149_99_999_90:
  # u − 0,01 del tope en el espacio de la deducción: 15 % × 999,90 = 149,985, medio céntimo
  # exacto que sube a 149,99. El tope de 150,00 no llega a aplicarse.
  definition result.descendant_education_expenses equals [$999.90]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $149.99
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Below_999_96_149_99:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Below_999_96_149_99:
  # Último céntimo de gasto cuya deducción queda por debajo del tope: 15 % × 999,96 =
  # 149,994 → 149,99. Con 1.000,00 exactos el producto ya vale el tope.
  definition result.descendant_education_expenses equals [$999.96]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $149.99
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_First_Cent_Reached_By_Rounding_999_97_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_First_Cent_Reached_By_Rounding_999_97_150_00:
  # Primer gasto que alcanza el tope por redondeo: 15 % × 999,97 = 149,9955 → 150,00. El tope
  # no recorta nada, pero la deducción ya es la máxima.
  definition result.descendant_education_expenses equals [$999.97]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Below_One_Cent_Of_Expense_999_99_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Below_One_Cent_Of_Expense_999_99_150_00:
  # u − 0,01 del tope en el espacio del gasto: 15 % × 999,99 = 149,9985 → 150,00. El céntimo de
  # gasto que falta no se ve porque el redondeo ya llega al tope.
  definition result.descendant_education_expenses equals [$999.99]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Exact_1000_00_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Exact_1000_00_150_00:
  # u exacto del tope: 15 % × 1.000,00 = 150,000 = 150,00, porque 150 ÷ 0,15 = 1.000,00. Es el
  # único gasto que da el tope sin ayuda del redondeo.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Above_First_Cent_Of_Expense_1000_01_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Above_First_Cent_Of_Expense_1000_01_150_00:
  # u + 0,01 del tope en el espacio del gasto: 15 % × 1.000,01 = 150,0015 → 150,00. El tope
  # recorta 0,0015, menos de un céntimo, así que el importe no cambia: el recorte no es visible.
  definition result.descendant_education_expenses equals [$1,000.01]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Above_1000_03_Not_Yet_Visible_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Above_1000_03_Not_Yet_Visible_150_00:
  # 15 % × 1.000,03 = 150,0045 → 150,00: sigue sin recorte visible.
  definition result.descendant_education_expenses equals [$1,000.03]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Above_First_Cutting_Cent_1000_04_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Above_First_Cutting_Cent_1000_04_150_00:
  # Primer céntimo de gasto en que el tope recorta un céntimo visible: 15 % × 1.000,04 =
  # 150,006 → 150,01, acotado a 150,00. Un módulo que aplicara el tope antes de redondear daría
  # lo mismo aquí, y por eso el caso anterior (1.000,03) lo acompaña.
  definition result.descendant_education_expenses equals [$1,000.04]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Above_1000_10_Cuts_Two_Cents_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Above_1000_10_Cuts_Two_Cents_150_00:
  # 15 % × 1.000,10 = 150,015 → 150,02, acotado a 150,00: el tope recorta 0,02.
  definition result.descendant_education_expenses equals [$1,000.10]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Cap_Many_Times_Above_20000_00_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Cap_Many_Times_Above_20000_00_150_00:
  # Muy por encima del tope: 15 % × 20.000,00 = 3.000,00, recortado a 150,00; el tope quita
  # 2.850,00.
  definition result.descendant_education_expenses equals [$20,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

### 3.7 Art. 15.1 — el tope se agota por descendiente (ADR 004 §8)

El caso de control del ADR 004 §8 es el primero: un descendiente que agota su tope y otro que no.
Con el tope mal aplicado al agregado, `2.000,00 + 100,00` daría 300,00 y no 165,00.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_2000_And_100_165_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_2000_And_100_165_00:
  # Caso de control del tope por descendiente: 15 % × 2.000,00 = 300,00 → tope 150,00;
  # 15 % × 100,00 = 15,00 → sin tope. Suma 150,00 + 15,00 = 165,00.
  # Lectura del agregado: 15 % × 2.100,00 = 315,00, con tope de 300,00 daría 300,00.
  definition result.descendant_education_expenses equals [$2,000.00; $100.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $165.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_Order_Reversed_165_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_Order_Reversed_165_00:
  # El mismo par en el orden inverso: 15,00 + 150,00 = 165,00. La deducción no depende del
  # orden de la lista, y el tope se aplica a cada elemento, no al primero.
  definition result.descendant_education_expenses equals [$100.00; $2,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $165.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_Two_Capped_300_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_Two_Capped_300_00:
  # Dos descendientes que agotan el tope: 150,00 + 150,00 = 300,00. Un tope único de la
  # declaración daría 150,00.
  definition result.descendant_education_expenses equals [$1,000.00; $1,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_1000_And_999_96_299_99:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Cap_1000_And_999_96_299_99:
  # Un tope y un céntimo por debajo: 15 % × 1.000,00 = 150,00 y 15 % × 999,96 = 149,994 →
  # 149,99. Suma 150,00 + 149,99 = 299,99, no 300,00: el redondeo se hace por elemento antes de
  # sumar.
  definition result.descendant_education_expenses equals [$1,000.00; $999.96]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $299.99
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Three_Under_Cap_90_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Three_Under_Cap_90_00:
  # Tres descendientes por debajo del tope: 15,00 + 30,00 + 45,00 = 90,00.
  # El 15 % del agregado (600,00) daría lo mismo aquí, así que el caso fija la linealidad y el
  # número de elementos.
  definition result.descendant_education_expenses equals [$100.00; $200.00; $300.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $90.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Three_Order_Reversed_60_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Three_Order_Reversed_60_00:
  # Lista de dos elementos en orden descendente de importe: 45,00 + 15,00 = 60,00.
  definition result.descendant_education_expenses equals [$300.00; $100.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Three_Capped_450_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Three_Capped_450_00:
  # Tres descendientes muy por encima del tope: 150,00 × 3 = 450,00 (y no 150,00, que es el
  # tope único de la declaración, ni 3.000,00, que es el 15 % del agregado sin tope).
  definition result.descendant_education_expenses equals [$20,000.00; $20,000.00; $20,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Two_At_Income_Limit_180_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Per_Descendant_Two_At_Income_Limit_180_00:
  # Tope por descendiente con la renta en el umbral exacto: 15 % × 1.000,00 = 150,00 y
  # 15 % × 200,00 = 30,00. Suma 180,00, que supera 150,00 porque el tope es de cada
  # descendiente y la renta solo condiciona el derecho (art. 15.4).
  definition result.descendant_education_expenses equals [$1,000.00; $200.00]
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $180.00
```

### 3.8 Art. 15.5 — el tope es por descendiente y por declarante (ADR 005 §3)

«Se aplicará sobre la base de las cantidades que cada declarante hubiera satisfecho, con el límite
máximo de deducción previsto en el apartado 1». Cada declarante recibe la lista con **lo que ha
pagado él** y agota el tope entero sobre cada descendiente, de modo que dos declarantes del mismo
hijo pueden sumar más de 150 euros; el reparto con dinero ganancial lo hace el llamador.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Declarant_A_Paid_1000_00_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Declarant_A_Paid_1000_00_150_00:
  # Declarante A del mismo descendiente: ha satisfecho 1.000,00 y agota su tope → 150,00.
  definition result.descendant_education_expenses equals [$1,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Declarant_B_Paid_200_00_30_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Declarant_B_Paid_200_00_30_00:
  # Declarante B del mismo descendiente: ha satisfecho 200,00 → 15 % × 200,00 = 30,00.
  # A + B = 150,00 + 30,00 = 180,00 sobre el mismo descendiente: el art. 15.5 no impone un tope
  # de 150 por hijo entre los dos declarantes, sino por declarante.
  definition result.descendant_education_expenses equals [$200.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Declarant_Two_Each_600_00_90_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Declarant_Two_Each_600_00_90_00:
  # Dos declarantes que han pagado 600,00 cada uno por mitades del mismo gasto de curso:
  # 15 % × 600,00 = 90,00 en cada declaración, 180,00 entre las dos. Si el scope repartiera
  # dentro (÷ 2) daría 45,00, que es la lectura que el ADR 005 §3 descarta.
  definition result.descendant_education_expenses equals [$600.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $90.00
```

### 3.9 Lista vacía y lista de un solo elemento (`empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Empty_List_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Empty_List_0_00:
  # Sin descendientes con derecho al mínimo no hay sumandos: la deducción es 0,00 y no una
  # lista vacía sin definir ni un fallo de suma.
  definition result.descendant_education_expenses equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Singleton_Zero_Amount_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Singleton_Zero_Amount_0_00:
  # Un solo descendiente con gasto cero: 15 % × 0,00 = 0,00 → 0,00. La lista de un elemento es
  # el caso mínimo con sumando.
  definition result.descendant_education_expenses equals [$0.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Singleton_Thirty_Four_Cents_0_05:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Singleton_Thirty_Four_Cents_0_05:
  # Un solo descendiente con 0,34 de gasto: 15 % × 0,34 = 0,051 → 0,05.
  definition result.descendant_education_expenses equals [$0.34]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.05
```

### 3.10 Importes negativos (`negative_money`, ADR 003 §4.1)

Un gasto negativo es un dato fuera de dominio del llamador (ADR 003 §4.4), pero la regla de
deducciones de ADR 003 §4.1 obliga a que el resultado no sea negativo: cada sumando se acota en `$0`
y no resta al resto de descendientes.

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_Floors_At_Zero_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_Floors_At_Zero_0_00:
  # Gasto negativo literal: 15 % × -100,00 = -15,00, acotado en 0,00 → 0,00 y no -15,00.
  definition result.descendant_education_expenses equals [-$100.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_Does_Not_Reduce_The_Other_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_Does_Not_Reduce_The_Other_150_00:
  # Un negativo y un positivo: -75,00 acotado a 0,00 más 150,00 = 150,00. Acotar al final en
  # lugar de por sumando daría 75,00, que es el error que este caso separa.
  definition result.descendant_education_expenses equals [-$500.00; $1,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_After_The_Capped_One_150_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_After_The_Capped_One_150_00:
  # El negativo en la segunda posición con el tope agotado en la primera: 150,00 + 0,00 =
  # 150,00. El orden no cambia el resultado.
  definition result.descendant_education_expenses equals [$1,000.00; -$1,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_One_Cent_Expense_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_One_Cent_Expense_0_00:
  # Gasto negativo mínimo: 15 % × -0,01 = -0,0015 → 0,00 (el redondeo alejándose de cero no
  # llega a -0,01) y el suelo lo deja en 0,00.
  definition result.descendant_education_expenses equals [-$0.01]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_Many_Times_The_Cap_0_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_Expense_Many_Times_The_Cap_0_00:
  # Gasto negativo muy por encima del tope en magnitud: -3.000,00, acotado a 0,00. Ni el suelo
  # ni el tope pueden dar un importe negativo.
  definition result.descendant_education_expenses equals [-$20,000.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN06_Negative_And_Positive_Below_Cap_45_00:
  output result scope Andalucia_education_deduction.AndaluciaEducationExpensesDeduction

scope Test_Oracle_Andalucia_W2AN06_Negative_And_Positive_Below_Cap_45_00:
  # Negativo acotado a 0,00 más 15 % × 300,00 = 45,00 → 45,00, por debajo del tope.
  definition result.descendant_education_expenses equals [-$100.00; $300.00]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.education_expenses_deduction = $45.00
```

## 4. Umbrales que este ticket no tiene (y por qué no se inventan)

- **Escala autonómica y columna «cuota íntegra».** El encargo pide los tramos de la escala en sus
  límites y la coherencia de la columna «Cuota íntegra», pero el art. 15 no contiene escala ni cuota
  íntegra: la escala de Andalucía es el art. 23, su ticket es `W2-AN-01` y ya está cubierta en
  `test_andalucia_scale_oracle.catala_en.md`. Aquí no se duplica ni se inventa.
- **Umbrales de edad.** El art. 15 no tiene ninguno. La edad del descendiente que el art. 15.3
  arrastra desde el art. 58 LIRPF es una precondición del llamador: la lista llega ya depurada.
- **Fechas (`boundary_dates`).** El contrato congelado no recibe ninguna fecha: ni el devengo ni un
  plazo. Los conceptos del art. 15.2 y 15.2 bis son calificaciones del gasto, no ventanas temporales,
  así que no hay fin de mes ni 29 de febrero que probar.
- **Divisores (`zero_divisor`).** El scope no divide: no hay prorrateo entre declarantes porque el
  art. 15.5 aplica el tope a lo que cada declarante pagó (ADR 005 §3) y el reparto del dinero
  ganancial es del llamador. `zero_divisor_fields` está vacío en el fragmento de la oleada.
- **El 15 % no es un umbral de frontera** sino un coeficiente de la norma: ninguna entrada del
  contrato es un porcentaje y la ley no condiciona nada a superar un porcentaje. Su precisión se
  prueba donde sí se observa, en el céntimo del producto (§3.5).

## 5. Por qué no se aseveran los `internal`

La spec congelada declara cuatro `internal` (`income_limit_met`, `coefficient`,
`maximum_deduction_per_descendant` y `deduction_per_descendant`). No son aseverables desde un scope de
test: `clerk typecheck` los rechaza porque no son salidas declaradas del scope (así lo dejó escrito el
Oracle de `W2-M-11` en `test_madrid_education_deductions_oracle.catala_en.md`, con la misma
estructura). Por eso la puerta de renta, el porcentaje, el tope por descendiente y el suelo en `$0` se
fijan **por la salida** de cada escenario, con el cálculo a la vista en el comentario, y no por el
valor de un intermedio.

## 6. Resumen de las fronteras probadas

| Umbral | Texto | `u − 0,01` | `u` | `u + 0,01` | Escenarios |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $150.00 | art. 15.1, «máximo de 150 euros anuales por cada descendiente» | $149.99 (gasto 999,90 y 999,96) | $150.00 (gasto 1.000,00) | $150.00 (gasto 1.000,01; recorte visible desde 1.000,04) | §3.6, 10 casos |
| $80,000.00 | art. 15.4, «no sea superior a 80.000 euros» en individual | $79,999.99 → $150.00 | $80,000.00 → $150.00 | $80,000.01 → $0.00 | §3.1, 9 casos |
| $100,000.00 | art. 15.4, «o a 100.000 euros» en conjunta | $99,999.99 → $150.00 | $100,000.00 → $150.00 | $100,000.01 → $0.00 | §3.2, 7 casos |
| 15 % (coeficiente, no umbral) | art. 15.1, «deducción del 15%» | por debajo del medio céntimo: 0,02 → 0,003 → $0.00 | medio céntimo exacto, al alza: 0,30 → 0,045 → $0.05 y 100,10 → 15,015 → $15.02 | tres cuartos de céntimo: 100,05 → 15,0075 → $15.01 | §3.5, 9 casos |

Total: 62 escenarios. Clases de entrada declaradas por el ticket y su evidencia:

| Clase | Evidencia |
| :--- | :--- |
| `empty_and_singleton_list` | `[]` (§3.3 y §3.9), `[$0.00]`, `[$0.34]`, `[$1,000.00]` y las listas de dos y tres elementos de §3.7 |
| `negative_money` | `[-$100.00]`, `[-$500.00; $1,000.00]`, `[$1,000.00; -$1,000.00]`, `[-$0.01]`, `[-$20,000.00]`, `[-$100.00; $300.00]` y las bases negativas de §3.4 |
