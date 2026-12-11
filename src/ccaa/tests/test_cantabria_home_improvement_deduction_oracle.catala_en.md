> Using Cantabria_home_improvement_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CB-09 Deducción por obras de mejora en viviendas (Cantabria, art. 2.3)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre JSON
del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), **artículo 2, apartado 3** (líneas 146-165). La interfaz
que se prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/cantabria.json`,
con huella `d5ea1d1a9c684b14279b4ce0637c4e99629ea7ddeda236111e20c311d4294667`.

## 0. Texto del artículo (cita literal)

```text
3\. Por obras de mejora en viviendas.

El contribuyente se podrá deducir un 15 por ciento de las cantidades satisfechas en obras realizadas, durante el ejercicio fiscal, en cualquier vivienda o viviendas de su propiedad, siempre que esté situada en la Comunidad de Cantabria, o en el edificio en la que la vivienda se encuentre, y que tengan por objeto:

a) Una rehabilitación calificada como tal por la Dirección General de Vivienda del Gobierno de Cantabria.

b) La mejora de la eficiencia energética, la higiene, la salud y protección del medio ambiente y la accesibilidad a la vivienda o al edificio en que se encuentra.

c) La utilización de energías renovables, la seguridad y la estanqueidad y, en particular, la sustitución de instalaciones de electricidad, agua, gas o calefacción.

d) Obras de instalación de infraestructuras de telecomunicación que permitan el acceso a Internet y a servicios de televisión digital en la vivienda del contribuyente.

No darán derecho a practicar esta deducción las obras que se realicen en viviendas afectadas a una actividad económica, plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y otros elementos análogos.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que realicen tales obras. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

La deducción tendrá un límite anual de 1.000 euros en tributación individual y 1.500 en tributación conjunta. Estos límites se incrementarán en 500 euros en tributación individual cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta el incremento será de 500 euros por cada contribuyente con dicha discapacidad. Las cantidades satisfechas en el ejercicio y no deducidas por exceder del límite anual, podrán deducirse en los dos ejercicios siguientes.

En ningún caso darán derecho a la aplicación de esta deducción, las cantidades satisfechas por las que el contribuyente tenga derecho a practicarse alguna deducción estatal o que provengan de subvenciones no sujetas o exentas del impuesto sobre la renta de las personas físicas que, en su caso, se hubieran percibido o estuvieran asociadas a la realización de dichas obras.
```

## 1. Reglas de traducción aplicadas (ADR 001, 002, 003)

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «se podrá deducir un 15 por ciento de las cantidades satisfechas en obras» | `deducción_bruta = 15 % × qualifying_works_expenses_paid`, un solo producto en `decimal` y una sola conversión a `money` | ADR 003 §3.d y §3.d.1; `15 %` es `0.15` |
| «un límite anual de 1.000 euros en tributación individual y 1.500 en tributación conjunta» | tope de `$1,000.00` en `Individual` y `$1,500.00` en `Joint`; es un máximo sobre la deducción ya calculada | lectura literal; ADR 003 §1.1, fila «límite de U» (el valor exacto cabe) |
| «Estos límites se incrementarán en 500 euros en tributación individual cuando el contribuyente sea una persona con discapacidad» | en `Individual` el incremento es `$500.00` **una sola vez** si `declarants_with_disability_at_least_65 >= 1`; con dos o más el tope sigue siendo `$1,500.00`, porque el sujeto del incremento es «el contribuyente» y una declaración individual tiene uno | lectura literal del párrafo cuarto |
| «En el caso de tributación conjunta el incremento será de 500 euros por cada contribuyente con dicha discapacidad» | en `Joint` el tope es `$1,500.00 + 500 × declarants_with_disability_at_least_65`, acumulativo | lectura literal del párrafo cuarto |
| «un grado de discapacidad igual o superior al 65 %» | el umbral del 65 % es **no estricto** y viaja ya resuelto en el contador: la frontera se prueba con 0 y con 1 declarante que lo acredite | ADR 003 §1.1, fila «igual o superior a U» |
| «la base … cantidades justificadas con factura y satisfechas mediante tarjeta …, cheque nominativo … En ningún caso … entregas de dinero en efectivo»; «No darán derecho … viviendas afectadas a una actividad económica, plazas de garaje, jardines, parques, piscinas e instalaciones deportivas»; letras a) a d); «En ningún caso … cantidades por las que el contribuyente tenga derecho a practicarse alguna deducción estatal o que provengan de subvenciones no sujetas o exentas» | precondiciones del llamador: la entrada llega ya depurada (medio de pago, tipo de obra, uso de la vivienda, incompatibilidades) | ADR 003 §4.2 y §4.4 |
| «Las cantidades satisfechas en el ejercicio y no deducidas por exceder del límite anual, podrán deducirse en los dos ejercicios siguientes» | el arrastre no se acumula dentro del *scope*: se calcula la deducción del periodo y el llamador gestiona los dos ejercicios siguientes | nota del backlog (`rounding_notes`); ADR 003 §4.4 |
| toda deducción en cuota | el importe nunca es negativo: suelo `$0` sobre la deducción | ADR 003 §4.1 |
| el 15 % de un importe | un solo producto y un solo redondeo al céntimo, alejándose de cero | ADR 003 §3.d.1 y §3.e.1 |

El texto del apartado 3 **no** contiene ninguna escala de tipos, ningún `label` ni ninguna
`exception`: el 15 % es un tipo único, los límites son importes fijos y las condiciones del supuesto
(qué obras, en qué vivienda, con qué medio de pago, con qué incompatibilidades) no se ordenan entre
sí por prevalencia, de modo que no hay cadena de excepciones que probar ni tramos de escala que
comprobar. La escala autonómica y la columna «cuota íntegra» del cuadro del BOE son de otro ticket
(`Cantabria_scale`), no de este artículo.

## 2. Las cuentas a mano

El *scope* entrega una sola magnitud. Con `b = qualifying_works_expenses_paid`, `n =
declarants_with_disability_at_least_65` y `m = filing_mode`:

```
tope = $1,000.00                        si m = Individual y n <= 0
     = $1,000.00 + $500.00 = $1,500.00  si m = Individual y n >= 1
     = $1,500.00                        si m = Joint y n <= 0
     = $1,500.00 + 500 × n              si m = Joint y n >= 1

deducción = máx( mín( redondeo_al_céntimo(0,15 × b) , tope ) , $0.00 )
```

El redondeo al céntimo de `money` es **alejándose de cero** (ADR 003 §3.e.1) y se aplica **una sola
vez**, al convertir el producto legal a `money`; el tope y el suelo se aplican después, ya sobre
importes en `money` (ADR 003 §3.d.1 y nota de redondeo del backlog). Un `b` negativo produce una
deducción bruta negativa que el suelo `$0` anula (ADR 003 §4.1); un `n` negativo se lee como cero
declarantes con el grado, porque no hay incremento legal que aplicar.

### 2.1 El 15 % y el redondeo al céntimo

| Base `b` | 15 % exacto | Redondeo al céntimo | Qué separa |
| ---: | ---: | ---: | :--- |
| 0,00 | 0,000 | $0.00 | base nula |
| 0,01 | 0,0015 | $0.00 | por debajo del medio céntimo |
| 0,30 | 0,045 | $0.05 | **medio céntimo exacto**: truncar daría $0.04 |
| 1,00 | 0,15 | $0.15 | el 15 % de 100 es 15: comprobación del tipo |
| 1,10 | 0,165 | $0.17 | **medio céntimo exacto**: truncar daría $0.16 |
| 33,33 | 4,9995 | $5.00 | **medio céntimo exacto**: truncar daría $4.99 |
| 100,00 | 15,00 | $15.00 | sin fracción |
| 100,10 | 15,015 | $15.02 | **medio céntimo exacto**: truncar daría $15.01 |
| 123,45 | 18,5175 | $18.52 | tres cuartos de céntimo |
| 1.000,00 | 150,000 | $150.00 | sin fracción, muy por debajo de los dos topes |

### 2.2 Frontera del tope de 1.000,00 (tributación individual sin discapacidad)

El tope se alcanza cuando `0,15 × b = 1.000,00`, es decir con `b = 1.000 ÷ 0,15 = 6.666,666…`, que no
tiene representación exacta en céntimos: por eso la frontera se escribe en el espacio de la
**deducción** (`u − 0,01 = 999,99`, `u = 1.000,00`, `u + 0,01 = 1.000,01`) y se busca la base que la
produce.

| Base `b` | 15 % exacto | Redondeo | El tope corta | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 6.666,60 | 999,99 | $999.99 | no | $999.99 |
| 6.666,66 | 999,999 | $1,000.00 | no: redondea al tope exacto | $1,000.00 |
| 6.666,67 | 1.000,0005 | $1,000.00 | no: menos de un céntimo | $1,000.00 |
| 6.666,70 | 1.000,005 | $1,000.01 | **sí, 0,01** | $1,000.00 |
| 66.666,66 | 9.999,999 | $10,000.00 | sí, 9.000,00 | $1,000.00 |

### 2.3 Frontera del tope de 1.500,00 (individual con discapacidad y conjunta sin discapacidad)

Los dos topes coinciden en `$1,500.00`, así que los mismos importes sirven para las dos modalidades;
lo que los casos separan es que el tope de 1.500 se alcanza por el incremento en `Individual` y por
la modalidad en `Joint`.

| Base `b` | 15 % exacto | Redondeo | El tope corta | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 9.999,90 | 1.499,985 | $1,499.99 | no | $1,499.99 |
| 9.999,93 | 1.499,9895 | $1,499.99 | no | $1,499.99 |
| 9.999,99 | 1.499,9985 | $1,500.00 | no: redondea al tope | $1,500.00 |
| 10.000,00 | 1.500,000 | $1,500.00 | no: tope exacto | $1,500.00 |
| 10.000,07 | 1.500,0105 | $1,500.01 | **sí, 0,01** | $1,500.00 |
| 10.000,10 | 1.500,015 | $1,500.02 | sí, 0,02 | $1,500.00 |
| 20.000,00 | 3.000,000 | $3,000.00 | sí, 1.500,00 | $1,500.00 |

### 2.4 Topes incrementados en tributación conjunta

| `n` | Tope | Base `b` | 15 % exacto | Redondeo | El tope corta | Esperado |
| ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| 1 | 2.000,00 | 13.333,27 | 1.999,9905 | $1,999.99 | no | $1,999.99 |
| 1 | 2.000,00 | 13.333,33 | 1.999,9995 | $2,000.00 | no: redondea al tope | $2,000.00 |
| 1 | 2.000,00 | 13.333,34 | 2.000,001 | $2,000.00 | no: menos de un céntimo | $2,000.00 |
| 1 | 2.000,00 | 13.333,40 | 2.000,010 | $2,000.01 | **sí, 0,01** | $2,000.00 |
| 2 | 2.500,00 | 16.666,60 | 2.499,99 | $2,499.99 | no | $2,499.99 |
| 2 | 2.500,00 | 16.666,66 | 2.499,999 | $2,500.00 | no: redondea al tope | $2,500.00 |
| 2 | 2.500,00 | 16.666,74 | 2.500,011 | $2,500.01 | **sí, 0,01** | $2,500.00 |
| 3 | 3.000,00 | 19.999,93 | 2.999,9895 | $2,999.99 | no | $2,999.99 |
| 3 | 3.000,00 | 20.000,00 | 3.000,000 | $3,000.00 | no: tope exacto | $3,000.00 |
| 3 | 3.000,00 | 20.000,07 | 3.000,0105 | $3,000.01 | **sí, 0,01** | $3,000.00 |
| 5 | 4.000,00 | 26.666,66 | 3.999,999 | $4,000.00 | no: redondea al tope | $4,000.00 |

### 2.5 La pareja discriminante del incremento individual

Con la misma base de `10.000,00` (15 % = 1.500,00 exactos) el resultado cambia solo con el contador
de discapacidad, y **no** cambia con el segundo declarante: en `Individual` el incremento es de 500
euros «cuando el contribuyente sea una persona con discapacidad», así que `n = 1`, `n = 2` y `n = 3`
dan todos `$1,500.00`. Ese es el punto donde una lectura acumulativa del incremento individual se
rompe.

| Modalidad | `n` | Tope | Esperado con `b = 10.000,00` |
| :--- | ---: | ---: | ---: |
| Individual | 0 | 1.000,00 | $1,000.00 |
| Individual | 1 | 1.500,00 | $1,500.00 |
| Individual | 2 | 1.500,00 | $1,500.00 |
| Individual | 3 | 1.500,00 | $1,500.00 |
| Individual | −1 | 1.000,00 | $1,000.00 |
| Conjunta | 0 | 1.500,00 | $1,500.00 |
| Conjunta | −2 | 1.500,00 | $1,500.00 |

## 3. Casos

### 3.1 El tipo del 15 % y el redondeo al céntimo (individual, sin discapacidad)

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Fifteen_Percent_Of_Zero_Is_Zero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Fifteen_Percent_Of_Zero_Is_Zero:
  # Base nula: 0,15 × 0,00 = 0,000 → $0.00. Art. 2.3, párrafo primero. El suelo de $0 tampoco
  # tiene nada que recortar (ADR 003 §4.1).
  definition result.qualifying_works_expenses_paid equals $0.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_One_Cent_Of_Works_Rounds_To_Zero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_One_Cent_Of_Works_Rounds_To_Zero:
  # El céntimo más pequeño con representación en `money`: 0,15 × 0,01 = 0,0015, por debajo del
  # medio céntimo → $0.00. Art. 2.3, párrafo primero.
  definition result.qualifying_works_expenses_paid equals $0.01
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Thirty_Cents_Half_Cent_Rounds_Up:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Thirty_Cents_Half_Cent_Rounds_Up:
  # 0,15 × 0,30 = 0,045 exacto: medio céntimo, redondeo alejándose de cero → $0.05 (truncar daría
  # $0.04). Art. 2.3 y ADR 003 §3.e.1.
  definition result.qualifying_works_expenses_paid equals $0.30
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.05
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Fifteen_Percent_Of_One_00:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Fifteen_Percent_Of_One_00:
  # Comprobación del tipo: 0,15 × 1,00 = 0,15 exacto. Art. 2.3, «un 15 por ciento».
  definition result.qualifying_works_expenses_paid equals $1.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.15
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_One_Ten_Half_Cent_Rounds_Up:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_One_Ten_Half_Cent_Rounds_Up:
  # 0,15 × 1,10 = 0,165 exacto: medio céntimo → $0.17. Truncar daría $0.16 y el redondeo bancario
  # daría $0.16 (16 es par); el fichero fija la lectura del ADR 003 §3.e.1.
  definition result.qualifying_works_expenses_paid equals $1.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.17
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Thirty_Three_33_Half_Cent_Rounds_Up:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Thirty_Three_33_Half_Cent_Rounds_Up:
  # 0,15 × 33,33 = 4,9995 exacto: medio céntimo → $5.00. Truncar daría $4.99.
  definition result.qualifying_works_expenses_paid equals $33.33
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $5.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_One_Hundred_15_00:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_One_Hundred_15_00:
  # 0,15 × 100,00 = 15,00 exacto: el 15 % sin fracción, muy lejos de los dos topes.
  definition result.qualifying_works_expenses_paid equals $100.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $15.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_One_Hundred_Ten_Half_Cent_Rounds_Up:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_One_Hundred_Ten_Half_Cent_Rounds_Up:
  # 0,15 × 100,10 = 15,015 exacto: medio céntimo → $15.02 (truncar daría $15.01).
  definition result.qualifying_works_expenses_paid equals $100.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $15.02
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_One_Twenty_Three_45_Three_Quarters:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_One_Twenty_Three_45_Three_Quarters:
  # 0,15 × 123,45 = 18,5175 → $18.52 (tres cuartos de céntimo, sin ambigüedad de mitad).
  definition result.qualifying_works_expenses_paid equals $123.45
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $18.52
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_One_Thousand_150_00:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_One_Thousand_150_00:
  # 0,15 × 1.000,00 = 150,00 exacto, por debajo del tope de 1.000,00 de la tributación individual
  # (art. 2.3, párrafo cuarto): el tope no muerde.
  definition result.qualifying_works_expenses_paid equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $150.00
```

### 3.2 Frontera del tope de 1.000,00 (individual, sin discapacidad)

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Cap_1000_One_Cent_Below_999_99:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Cap_1000_One_Cent_Below_999_99:
  # u − 0,01 en el espacio de la deducción: 0,15 × 6.666,60 = 999,99 exacto (6.666,60 × 15 =
  # 99.999,00; ÷ 100 = 999,99) → $999.99, el tope todavía no corta nada.
  definition result.qualifying_works_expenses_paid equals $6,666.60
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $999.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Cap_1000_Exact_6666_66:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Cap_1000_Exact_6666_66:
  # 0,15 × 6.666,66 = 999,999 → redondeo al céntimo $1,000.00, que es el tope exacto: «límite
  # anual de 1.000 euros» es un máximo no estricto (ADR 003 §1.1), así que el valor cabe entero.
  definition result.qualifying_works_expenses_paid equals $6,666.66
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Cap_1000_At_6666_67:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Cap_1000_At_6666_67:
  # 0,15 × 6.666,67 = 1.000,0005 → redondeo $1,000.00: se pasa del límite en medio céntimo y el
  # tope lo devuelve a 1.000,00. Es el u + 0,01 del umbral en el espacio del gasto.
  definition result.qualifying_works_expenses_paid equals $6,666.67
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Cap_1000_First_Cent_Cut:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Cap_1000_First_Cent_Cut:
  # Primer céntimo que el tope recorta de verdad: 0,15 × 6.666,70 = 1.000,005 → $1,000.01, que el
  # límite de 1.000 euros devuelve a $1,000.00. u + 0,01 en el espacio de la deducción.
  definition result.qualifying_works_expenses_paid equals $6,666.70
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Cap_1000_Far_Above_66666_66:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Cap_1000_Far_Above_66666_66:
  # Muy por encima del tope: 0,15 × 66.666,66 = 9.999,999 → $10,000.00, recortado a $1,000.00.
  # El exceso es lo que el párrafo cuarto manda arrastrar a los dos ejercicios siguientes; el
  # *scope* no lo acumula, solo entrega la deducción del periodo.
  definition result.qualifying_works_expenses_paid equals $66,666.66
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,000.00
```

### 3.3 El incremento de 500 en tributación individual (umbral del 65 %)

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_No_Disability_Cap_1000:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_No_Disability_Cap_1000:
  # Sin declarante con el 65 % acreditado no hay incremento: tope 1.000,00 frente a los 1.500,00
  # de la deducción bruta (0,15 × 10.000,00 = 1.500,00) → $1,000.00. Art. 2.3, párrafo cuarto.
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_One_Disabled_Cap_1500:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_One_Disabled_Cap_1500:
  # Un declarante con grado >= 65 %: el límite se incrementa en 500 euros, 1.000,00 + 500,00 =
  # 1.500,00, y la deducción bruta (1.500,00) entra exacta → $1,500.00.
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Two_Disabled_Cap_Still_1500:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Two_Disabled_Cap_Still_1500:
  # En tributación individual el incremento es «de 500 euros» cuando «el contribuyente sea una
  # persona con discapacidad»: una sola vez por declaración. Con dos contadores el tope sigue en
  # 1.500,00 (no 2.000,00) y 0,15 × 12.000,00 = 1.800,00 queda en $1,500.00. El incremento por
  # cada persona discapacitada es solo de la tributación conjunta.
  definition result.qualifying_works_expenses_paid equals $12,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 2
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Three_Disabled_Cap_Still_1500:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Three_Disabled_Cap_Still_1500:
  # El mismo punto con tres contadores: 0,15 × 20.000,00 = 3.000,00 y el tope individual
  # incrementado (1.500,00) lo deja en $1,500.00, no en 2.500,00.
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 3
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Negative_Count_Cap_1000:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Negative_Count_Cap_1000:
  # Un contador fuera de dominio (−1) no inventa derecho: no hay incremento que aplicar y el tope
  # es el de 1.000,00 → $1,000.00 sobre 0,15 × 10.000,00 = 1.500,00. ADR 003 §4.4.
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals -1
  assertion result.home_improvement_deduction = $1,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_One_Cent_Below:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_One_Cent_Below:
  # Tope individual incrementado (1.500,00), u − 0,01 en el espacio de la deducción:
  # 0,15 × 9.999,93 = 1.499,9895 → $1,499.99. No corta.
  definition result.qualifying_works_expenses_paid equals $9,999.93
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,499.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Half_Cent_Below:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Half_Cent_Below:
  # 0,15 × 9.999,90 = 1.499,985 exacto: medio céntimo → $1,499.99 por el redondeo, no por el tope.
  definition result.qualifying_works_expenses_paid equals $9,999.90
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,499.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Exact:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Exact:
  # u exacto: 0,15 × 10.000,00 = 1.500,00 = 1.000,00 + 500,00 → $1,500.00 sin recorte.
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_One_Cent_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_One_Cent_Above:
  # u + 0,01 en el espacio de la deducción: 0,15 × 10.000,07 = 1.500,0105 → $1,500.01, que el tope
  # incrementado devuelve a $1,500.00.
  definition result.qualifying_works_expenses_paid equals $10,000.07
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Quarter_Cent_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Quarter_Cent_Above:
  # 0,15 × 10.000,10 = 1.500,015 → $1,500.02, recortado a $1,500.00 por el tope.
  definition result.qualifying_works_expenses_paid equals $10,000.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Far_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Individual_Cap_1500_Far_Above:
  # 0,15 × 20.000,00 = 3.000,00 con el tope individual incrementado en 500 (1.500,00) → $1,500.00.
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,500.00
```

### 3.4 Tope y frontera de la tributación conjunta (1.500,00)

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_One_Cent_Below:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_One_Cent_Below:
  # u − 0,01 en la deducción: 0,15 × 9.999,93 = 1.499,9895 → $1,499.99. Tributación conjunta sin
  # declarantes con el 65 %: tope de 1.500 euros.
  definition result.qualifying_works_expenses_paid equals $9,999.93
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,499.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_Exact:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_Exact:
  # u exacto en conjunta: 0,15 × 10.000,00 = 1.500,00 → $1,500.00.
  definition result.qualifying_works_expenses_paid equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_Round_To_Cap:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_Round_To_Cap:
  # 0,15 × 9.999,99 = 1.499,9985 → $1,500.00 por redondeo: llega al tope sin que el tope corte.
  definition result.qualifying_works_expenses_paid equals $9,999.99
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_One_Cent_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_One_Cent_Above:
  # u + 0,01: 0,15 × 10.000,07 = 1.500,0105 → $1,500.01, recortado a $1,500.00.
  definition result.qualifying_works_expenses_paid equals $10,000.07
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_Far_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Cap_1500_Far_Above:
  # 0,15 × 30.000,00 = 4.500,00 recortado al límite conjunto de 1.500,00 → $1,500.00.
  definition result.qualifying_works_expenses_paid equals $30,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $1,500.00
```

### 3.5 Incremento acumulativo de 500 por declarante en tributación conjunta

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Below:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Below:
  # Un declarante con grado >= 65 % en conjunta: tope 1.500,00 + 500,00 = 2.000,00.
  # 0,15 × 13.333,27 = 1.999,9905 → $1,999.99; u − 0,01 y el tope no corta.
  definition result.qualifying_works_expenses_paid equals $13,333.27
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $1,999.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Exact:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Exact:
  # 0,15 × 13.333,33 = 1.999,9995 → $2,000.00: el tope incrementado en un solo declarante, exacto.
  definition result.qualifying_works_expenses_paid equals $13,333.33
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $2,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Above:
  # 0,15 × 13.333,34 = 2.000,001 → $2,000.00: supera el tope en una milésima de euro y vuelve al
  # tope, sin que el redondeo lo lleve a 2.000,01.
  definition result.qualifying_works_expenses_paid equals $13,333.34
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $2,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_First_Cent_Cut:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_First_Cent_Cut:
  # Primer céntimo recortado por el tope de 2.000,00: 0,15 × 13.333,40 = 2.000,010 → $2,000.01 →
  # $2,000.00.
  definition result.qualifying_works_expenses_paid equals $13,333.40
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $2,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Far_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_One_Disabled_Cap_2000_Far_Above:
  # 0,15 × 20.000,00 = 3.000,00 recortado a 2.000,00 (1.500,00 + 500,00 × 1) → $2,000.00.
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $2,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_Below:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_Below:
  # Dos declarantes con el grado: tope 1.500,00 + 500,00 × 2 = 2.500,00.
  # 0,15 × 16.666,60 = 2.499,99 exacto → $2,499.99, el tope no corta.
  definition result.qualifying_works_expenses_paid equals $16,666.60
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  assertion result.home_improvement_deduction = $2,499.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_Exact:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_Exact:
  # 0,15 × 16.666,66 = 2.499,999 → $2,500.00: el tope acumulado de dos declarantes, exacto.
  definition result.qualifying_works_expenses_paid equals $16,666.66
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  assertion result.home_improvement_deduction = $2,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_First_Cent_Cut:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_First_Cent_Cut:
  # 0,15 × 16.666,74 = 2.500,011 → $2,500.01, recortado al tope de 2.500,00.
  definition result.qualifying_works_expenses_paid equals $16,666.74
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  assertion result.home_improvement_deduction = $2,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_Far_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Two_Disabled_Cap_2500_Far_Above:
  # 0,15 × 40.000,00 = 6.000,00 recortado a 2.500,00 → $2,500.00.
  definition result.qualifying_works_expenses_paid equals $40,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  assertion result.home_improvement_deduction = $2,500.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Three_Disabled_Cap_3000_Below:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Three_Disabled_Cap_3000_Below:
  # Tres declarantes con el grado: tope 1.500,00 + 1.500,00 = 3.000,00.
  # 0,15 × 19.999,93 = 2.999,9895 → $2,999.99 (u − 0,01): no corta.
  definition result.qualifying_works_expenses_paid equals $19,999.93
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 3
  assertion result.home_improvement_deduction = $2,999.99
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Three_Disabled_Cap_3000_Exact:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Three_Disabled_Cap_3000_Exact:
  # u exacto: 0,15 × 20.000,00 = 3.000,00 = 1.500,00 + 500,00 × 3 → $3,000.00.
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 3
  assertion result.home_improvement_deduction = $3,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Three_Disabled_Cap_3000_One_Cent_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Three_Disabled_Cap_3000_One_Cent_Above:
  # u + 0,01: 0,15 × 20.000,07 = 3.000,0105 → $3,000.01, recortado a $3,000.00.
  definition result.qualifying_works_expenses_paid equals $20,000.07
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 3
  assertion result.home_improvement_deduction = $3,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Five_Disabled_Cap_4000_Exact:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Five_Disabled_Cap_4000_Exact:
  # «500 euros por cada contribuyente con dicha discapacidad»: con cinco declarantes el tope es
  # 1.500,00 + 2.500,00 = 4.000,00 y 0,15 × 26.666,66 = 3.999,999 → $4,000.00.
  definition result.qualifying_works_expenses_paid equals $26,666.66
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 5
  assertion result.home_improvement_deduction = $4,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Five_Disabled_Cap_4000_Far_Above:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Five_Disabled_Cap_4000_Far_Above:
  # 0,15 × 30.000,00 = 4.500,00 recortado al tope de 4.000,00 → $4,000.00.
  definition result.qualifying_works_expenses_paid equals $30,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 5
  assertion result.home_improvement_deduction = $4,000.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Joint_Negative_Count_Cap_1500:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Joint_Negative_Count_Cap_1500:
  # Contador fuera de dominio en conjunta (−2): no hay incremento y el tope es 1.500,00, no 500,00
  # ni un tope negativo. 0,15 × 20.000,00 = 3.000,00 → $1,500.00. ADR 003 §4.4.
  definition result.qualifying_works_expenses_paid equals $20,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals -2
  assertion result.home_improvement_deduction = $1,500.00
```

### 3.6 Clase de entrada `negative_money`: el suelo de `$0`

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Negative_One_Cent_Floor_Zero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Negative_One_Cent_Floor_Zero:
  # Importe negativo mínimo: 0,15 × (−0,01) = −0,0015 → −0,00 por redondeo y $0.00 por el suelo
  # de la deducción (ADR 003 §4.1). La deducción nunca resta cuota.
  definition result.qualifying_works_expenses_paid equals -$0.01
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Negative_One_Thousand_Floor_Zero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Negative_One_Thousand_Floor_Zero:
  # 0,15 × (−1.000,00) = −150,00 → suelo $0.00 en tributación individual.
  definition result.qualifying_works_expenses_paid equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Negative_Base_With_Disability_Floor_Zero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Negative_Base_With_Disability_Floor_Zero:
  # Base negativa con el tope incrementado: 0,15 × (−1.000,00) = −150,00; el tope de 1.500,00 no
  # cambia nada y el suelo deja $0.00. El incremento no rescata un importe negativo.
  definition result.qualifying_works_expenses_paid equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  assertion result.home_improvement_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Negative_Base_Joint_Floor_Zero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Negative_Base_Joint_Floor_Zero:
  # 0,15 × (−5.000,00) = −750,00 → $0.00 en tributación conjunta sin discapacidad.
  definition result.qualifying_works_expenses_paid equals -$5,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  assertion result.home_improvement_deduction = $0.00
```

```catala
##[test]
declaration scope Test_Oracle_Cantabria_CB09_Negative_Base_Joint_With_Disability_Floor_Zero:
  output result scope Cantabria_home_improvement_deduction.CantabriaHomeImprovementDeduction
scope Test_Oracle_Cantabria_CB09_Negative_Base_Joint_With_Disability_Floor_Zero:
  # Con dos contadores y base negativa: 0,15 × (−20.000,00) = −3.000,00; el tope de 2.500,00 no
  # actúa y el suelo deja $0.00.
  definition result.qualifying_works_expenses_paid equals -$20,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  assertion result.home_improvement_deduction = $0.00
```

## 4. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Dónde se prueba |
| --- | --- |
| 15 % (tipo del art. 2.3) | §2.1 y §3.1: 1,00 → 0,15; 100,00 → 15,00; 100,10 → 15,02; 123,45 → 18,52; 0,30 → 0,05; 1,10 → 0,17; 33,33 → 5,00 |
| 1.000 euros (límite individual) | §3.2: 999,99 / 1.000,00 / 1.000,01 en el espacio de la deducción a través de las bases 6.666,60 / 6.666,66 y 6.666,67 / 6.666,70, más 66.666,66 |
| 1.500 euros (límite conjunto) | §3.4: 1.499,99 / 1.500,00 / 1.500,01 (bases 9.999,93 / 10.000,00 / 10.000,07) y 30.000,00 |
| 1.500 euros (límite individual incrementado) | §3.3: 1.499,99 / 1.500,00 / 1.500,01 con `n = 1` y 20.000,00 |
| 500 euros (incremento por declarante) | §3.3 (no acumula en individual: `n = 1`, `2`, `3`) y §3.5 (acumula en conjunta: 2.000,00 / 2.500,00 / 3.000,00 / 4.000,00) |
| 65 % de discapacidad | §3.3 y §3.5: contador 0 frente a 1, 2, 3 y 5; y contadores fuera de dominio (−1, −2) |

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | §3.6: −$0.01, −$1,000.00, −$5,000.00 y −$20,000.00, con y sin incremento del tope; todos con suelo `$0.00`; y el contador negativo de §3.3 y §3.5 |

No hay `zero_divisor` que probar: `zero_divisor_fields` está vacío en el backlog y el *scope* no
divide por ninguna entrada (el 15 % es un producto por `0.15`, no una división). No hay
`empty_and_singleton_list`: la metadata congelada no declara ninguna entrada de tipo lista. No hay
`boundary_dates`: este ticket no declara ninguna entrada de fecha. Tampoco hay escala autonómica ni
columna «cuota íntegra» del cuadro del BOE en el art. 2.3 —eso pertenece a `Cantabria_scale`— ni
`label`/`exception` que encadenar.

### 4.1 Una limitación del formato, no del modelo

Un `scope` de test de Catala solo expone los **outputs** del scope que prueba: los `internal` de la
metadata congelada (`applicable_cap`, `deduction_before_cap`) no se pueden aseverar desde aquí y el
typecheck lo rechaza con «is not a declared output of scope». Por eso todas las aserciones de este
fichero son sobre `home_improvement_deduction`, y cada caso elige las entradas de modo que el valor
del output identifique unívocamente qué rama legal se ha aplicado: por encima del tope todas las
bases dan el mismo importe y es la base la que discrimina el tope vigente (§3.3 y §3.5).
