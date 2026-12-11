> Using LaRioja_deduction_limits
> Using Fiscal_types

# Tests (Oracle) — W2-LR-03 Límite de base liquidable común a las deducciones por hijos, jóvenes y vivienda (art. 32.3, 32.6 y 32.12)

Oracle ciego del ticket `W2-LR-03` (arts. 32.3, 32.6 y 32.12 de la Ley 10/2017 de La Rioja). El
párrafo que fija el límite es el mismo, palabra por palabra, en los apartados 32.3, 32.6, 32.9,
32.10, 32.11.4 y 32.12.5, así que se modela en un solo *scope* y este fichero no recalcula ninguna
deducción: solo prueba el límite.

Todos los valores esperados están **deducidos a mano del texto legal fijado y de la
`catala-metadata` congelada**; ninguno procede de una ejecución del módulo (`AGENTS.md` §5.2). El
módulo se entrega en paralelo sobre su esqueleto, así que la puerta de este fichero es
`clerk typecheck` —que prueba que los casos encajan con la spec congelada— y el cruce contra la
implementación lo hace la auditoría *streaming*. Si un caso falla, el hallazgo es que el módulo o
la spec no reproducen el BOE y se escala con el cierre JSON: **no se ajusta el caso**.

Norma fijada: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`). Spec congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, huella
`376a452400d7e0b98e3197eb28902d0d0713f3fd78c49d2d080cbc8f1c9fd750`.

## 0. Texto de partida (cita literal, con su línea)

Las tres líneas que declara el ticket para estos artículos son la misma frase con dos variantes de
redacción; las tres dicen lo mismo y fijan los mismos tres umbrales.

- Art. 32.3, párrafo del límite (`:483`): «Solo podrán aplicarse esta deducción los contribuyentes
  cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006,
  de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial
  de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el
  Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación
  conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el
  artículo 50 antes mencionado, no supere los 1.800 euros.»
- Art. 32.6, párrafo del límite (`:517`): idéntico al anterior, palabra por palabra.
- Art. 32.12.5 (`:663`): «5) Que la base liquidable general sometida a tributación del
  contribuyente, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto
  sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos
  sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030
  euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base
  liquidable del ahorro sometida a tributación, definida en dicho artículo 50, no supere los 1.800
  euros.»

El Planner comprobó que el mismo párrafo cierra también los apartados 32.9 (`:593`), 32.10 (`:621`)
y 32.11.4 (`:639`), con el mismo importe; por eso el *scope* es único y ningún ticket lo
recalcula. Este fichero cita solo las tres líneas de su ticket.

## 1. Contrato congelado: qué entrada sostiene cada magnitud

| Magnitud legal | Texto | Entrada / salida de `LaRiojaDeductionsIncomeLimits` | Operador (ADR 003 §1.1) |
| :--- | :--- | :--- | :--- |
| «base liquidable general sometida a tributación» | `:483`, `:517`, `:663` | `input general_taxable_base` (money) | — |
| «base liquidable del ahorro sometida a tributación» | `:483`, `:517`, `:663` | `input savings_taxable_base` (money) | — |
| «en tributación individual o … conjunta» | `:483`, `:517`, `:663` | `input filing_mode` (`Fiscal_types.FilingMode`) | — |
| «18.030 euros en tributación individual o … 30.050 euros en … conjunta» | `:483` | `internal general_base_limit` (money) | elige el umbral por modalidad |
| «no exceda de» | `:483` | `output income_limit_met` | `<=` |
| «siempre que … no supere los 1.800 euros» | `:483` | `output income_limit_met` | `<=`, conjunción `and` |

Consecuencia que fija esta tabla: **el límite del ahorro es uno solo y no depende de la modalidad**
(el texto enuncia un único «1.800 euros» después de la disyuntiva 18.030 / 30.050), mientras que el
límite de la base general sí depende de `filing_mode`. Y la condición es una **conjunción**: la
deducción solo se aplica si se cumplen los dos límites a la vez («siempre que», `and`), no
alternativamente.

`general_base_limit` es `internal` y no es accesible desde un subscope, así que el umbral se prueba
**a través de `income_limit_met`**: un error de un céntimo en el límite interno se ve en
`Individual_Above_By_One_Cent` (individual) y en `Joint_Above_By_One_Cent` (conjunta), y un
intercambio de los dos umbrales se ve en `Joint_Ignores_Individual_Limit` y en
`Joint_Threshold_In_Individual_Mode`.

## 2. Cuentas a mano

La aritmética de este ticket es **una comparación con un umbral**, sin producto, sin división y sin
porcentaje: no hay ninguna magnitud que redondear, así que el redondeo único de ADR 003 §3.d no se
ejerce aquí en absoluto y el resultado no depende de ninguna convención de redondeo. `money` tiene
dos decimales, de modo que entre `u − 0,01` y `u` no hay ningún importe intermedio y la frontera
del céntimo es exacta.

### 2.1 Frontera de los tres umbrales

| Umbral `u` | Dónde | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | ---: | ---: | ---: | :--- |
| 18.030,00 (base general, individual) | `:483` | $18,029.99 cumple | $18,030.00 cumple | $18,030.01 no cumple | `Individual_*` |
| 30.050,00 (base general, conjunta) | `:483` | $30,049.99 cumple | $30,050.00 cumple | $30,050.01 no cumple | `Joint_*` |
| 1.800,00 (base del ahorro, las dos modalidades) | `:483` | $1,799.99 cumple | $1,800.00 cumple | $1,800.01 no cumple | `Savings_*` |

«No exceda de» y «no supere» son `<=` (ADR 003 §1.1): el importe exacto del umbral **cumple** y el
céntimo siguiente no. El caso `u − 0,01` no es decorativo: con `<` en lugar de `<=` el esperado de
`Individual_Exact`, `Joint_Exact` y `Savings_Exact` pasaría a `false`.

### 2.2 Punto `0` de cada umbral

`$0` cumple los tres límites (`0 <= u` para cualquier umbral positivo) y `$0.01` —el céntimo
siguiente del suelo, que es el punto «0» de AGENTS.md §3— también. Se prueban en las dos
modalidades: casos `Zero_Individual`, `Zero_Joint`, `One_Cent_Individual` y `One_Cent_Joint`. El
extremo inferior del rango de una base liquidable no es un importe negativo (AGENTS.md §3), y los
importes negativos de verdad van en la sección 9 con la clase `negative_money`.

### 2.3 Resumen de las cuentas, caso por caso

| # | Caso | general_taxable_base | savings_taxable_base | Modalidad | Cuenta | Esperado |
| ---: | :--- | ---: | ---: | :--- | :--- | :--- |
| 01 | `Zero_Individual` | $0.00 | $0.00 | Individual | 0 ≤ 18.030 y 0 ≤ 1.800 | true |
| 02 | `Zero_Joint` | $0.00 | $0.00 | Joint | 0 ≤ 30.050 y 0 ≤ 1.800 | true |
| 03 | `One_Cent_Individual` | $0.01 | $0.01 | Individual | 0,01 ≤ 18.030 y 0,01 ≤ 1.800 | true |
| 04 | `One_Cent_Joint` | $0.01 | $0.01 | Joint | 0,01 ≤ 30.050 y 0,01 ≤ 1.800 | true |
| 05 | `Individual_Below_By_One_Cent` | $18,029.99 | $0.00 | Individual | 18.029,99 ≤ 18.030 | true |
| 06 | `Individual_Exact` | $18,030.00 | $0.00 | Individual | 18.030,00 = u, «no exceda» | true |
| 07 | `Individual_Above_By_One_Cent` | $18,030.01 | $0.00 | Individual | 18.030,01 > 18.030 | false |
| 08 | `Joint_Below_By_One_Cent` | $30,049.99 | $0.00 | Joint | 30.049,99 ≤ 30.050 | true |
| 09 | `Joint_Exact` | $30,050.00 | $0.00 | Joint | 30.050,00 = u | true |
| 10 | `Joint_Above_By_One_Cent` | $30,050.01 | $0.00 | Joint | 30.050,01 > 30.050 | false |
| 11 | `Savings_Below_By_One_Cent` | $18,030.00 | $1,799.99 | Individual | general justo y 1.799,99 ≤ 1.800 | true |
| 12 | `Savings_Exact` | $18,030.00 | $1,800.00 | Individual | los dos umbrales exactos | true |
| 13 | `Savings_Above_By_One_Cent` | $18,030.00 | $1,800.01 | Individual | 1.800,01 > 1.800 | false |
| 14 | `Savings_Exact_Joint` | $30,050.00 | $1,800.00 | Joint | los dos umbrales exactos | true |
| 15 | `Savings_Above_By_One_Cent_Joint` | $30,050.00 | $1,800.01 | Joint | 1.800,01 > 1.800 | false |
| 16 | `Joint_Ignores_Individual_Limit` | $18,030.01 | $0.00 | Joint | 18.030,01 ≤ 30.050 | true |
| 17 | `Joint_Threshold_In_Individual_Mode` | $30,050.00 | $0.00 | Individual | 30.050,00 > 18.030 | false |
| 18 | `Joint_Below_In_Individual_Mode` | $30,049.99 | $0.00 | Individual | 30.049,99 > 18.030 | false |
| 19 | `Individual_Threshold_In_Joint_Mode` | $18,030.00 | $0.00 | Joint | 18.030,00 ≤ 30.050 | true |
| 20 | `Both_Above_By_One_Cent` | $18,030.01 | $1,800.01 | Individual | los dos límites fallan | false |
| 21 | `General_Above_Savings_At_Limit` | $18,030.01 | $1,800.00 | Individual | falla solo el general | false |
| 22 | `Negative_General_Base` | −$1,234.56 | $0.00 | Individual | −1.234,56 ≤ 18.030 | true |
| 23 | `Negative_Savings_Base` | $18,030.00 | −$1,234.56 | Individual | −1.234,56 ≤ 1.800 | true |
| 24 | `Negative_Both_Bases` | −$18,030.01 | −$1,800.01 | Joint | las dos negativas | true |
| 25 | `Negative_General_Mixed_Savings_Above` | −$1,234.56 | $1,800.01 | Joint | falla solo el ahorro | false |
| 26 | `Negative_Large_Individual` | −$30,050.01 | $1,800.00 | Individual | −30.050,01 ≤ 18.030 | true |

## 3. Punto 0 y el céntimo siguiente

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Zero_Individual:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Zero_Individual:
  # Punto 0 de las dos magnitudes: 0 ≤ 18.030 (individual) y 0 ≤ 1.800 (ahorro, :483).
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Zero_Joint:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Zero_Joint:
  # El punto 0 también cumple en conjunta: 0 ≤ 30.050 y 0 ≤ 1.800.
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_One_Cent_Individual:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_One_Cent_Individual:
  # El céntimo siguiente del suelo: 0,01 ≤ 18.030 y 0,01 ≤ 1.800. Un módulo que recortara la base
  # a «> 0» o que tratara el 0,01 como ausencia de base daría el mismo true; lo que descarta es
  # que la comparación se hiciera con `<` sobre un umbral de $0, cosa que el texto no dice.
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_One_Cent_Joint:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_One_Cent_Joint:
  # El mismo céntimo en tributación conjunta: 0,01 ≤ 30.050 y 0,01 ≤ 1.800.
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0.01
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

## 4. Base general en tributación individual — 18.030,00 euros (art. 32.3, `:483`)

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Individual_Below_By_One_Cent:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Individual_Below_By_One_Cent:
  # 18.029,99 = u − 0,01 ≤ 18.030 y el ahorro en $0 ≤ 1.800.
  definition result.general_taxable_base equals $18,029.99
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Individual_Exact:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Individual_Exact:
  # 18.030,00 = u exacto: «no exceda de 18.030 euros» lo incluye (ADR 003 §1.1).
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Individual_Above_By_One_Cent:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Individual_Above_By_One_Cent:
  # 18.030,01 = u + 0,01 excede el límite individual: la deducción no se aplica.
  definition result.general_taxable_base equals $18,030.01
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

## 5. Base general en tributación conjunta — 30.050,00 euros (art. 32.3, `:483`)

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Joint_Below_By_One_Cent:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Joint_Below_By_One_Cent:
  # 30.049,99 = u − 0,01 ≤ 30.050 y el ahorro en $0 ≤ 1.800.
  definition result.general_taxable_base equals $30,049.99
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Joint_Exact:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Joint_Exact:
  # 30.050,00 = u exacto: el umbral pertenece al tramo que cumple.
  definition result.general_taxable_base equals $30,050.00
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Joint_Above_By_One_Cent:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Joint_Above_By_One_Cent:
  # 30.050,01 = u + 0,01 excede el límite de la declaración conjunta.
  definition result.general_taxable_base equals $30,050.01
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = false
```

## 6. Base liquidable del ahorro — 1.800,00 euros (un solo límite, las dos modalidades)

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Savings_Below_By_One_Cent:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Savings_Below_By_One_Cent:
  # General en el umbral exacto individual (18.030,00) y ahorro 1.799,99 = u − 0,01.
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $1,799.99
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Savings_Exact:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Savings_Exact:
  # Los dos umbrales exactos a la vez: 18.030,00 ≤ 18.030 y 1.800,00 ≤ 1.800. «No supere los
  # 1.800 euros» incluye el importe exacto y la condición es una conjunción.
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $1,800.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Savings_Above_By_One_Cent:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Savings_Above_By_One_Cent:
  # 1.800,01 = u + 0,01: falla el límite del ahorro aunque el general esté en el umbral exacto.
  # Es el caso que separa la conjunción del texto («siempre que … no supere») de una disyunción.
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $1,800.01
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Savings_Exact_Joint:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Savings_Exact_Joint:
  # En conjunta el límite del ahorro es el mismo 1.800,00: 30.050,00 ≤ 30.050 y 1.800,00 ≤ 1.800.
  definition result.general_taxable_base equals $30,050.00
  definition result.savings_taxable_base equals $1,800.00
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Savings_Above_By_One_Cent_Joint:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Savings_Above_By_One_Cent_Joint:
  # 1.800,01 en conjunta: el texto no eleva el límite del ahorro con la modalidad (un solo
  # «1.800 euros» después de la disyuntiva 18.030 / 30.050), así que también falla.
  definition result.general_taxable_base equals $30,050.00
  definition result.savings_taxable_base equals $1,800.01
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = false
```

## 7. El umbral depende de `filing_mode` y solo del de la base general

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Joint_Ignores_Individual_Limit:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Joint_Ignores_Individual_Limit:
  # 18.030,01 excede el umbral individual pero no el de la conjunta: en conjunta cumple. Es el
  # gemelo exacto de `Individual_Above_By_One_Cent` y prueba que `general_base_limit` se elige por
  # la modalidad.
  definition result.general_taxable_base equals $18,030.01
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Joint_Threshold_In_Individual_Mode:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Joint_Threshold_In_Individual_Mode:
  # El umbral de 30.050,00 es exclusivo de la conjunta: en individual, 30.050,00 > 18.030 y la
  # deducción no se aplica. Un módulo que usara el máximo de los dos umbrales fallaría aquí.
  definition result.general_taxable_base equals $30,050.00
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Joint_Below_In_Individual_Mode:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Joint_Below_In_Individual_Mode:
  # 30.049,99 = u − 0,01 de la conjunta, en individual: sigue por encima de 18.030. Junto al caso
  # anterior fija que ni el umbral ni su céntimo anterior sirven en la modalidad individual.
  definition result.general_taxable_base equals $30,049.99
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Individual_Threshold_In_Joint_Mode:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Individual_Threshold_In_Joint_Mode:
  # 18.030,00 = u de la individual, en conjunta: cumple porque 18.030,00 ≤ 30.050. El límite de la
  # conjunta no baja al de la individual.
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

## 8. La conjunción de los dos límites

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Both_Above_By_One_Cent:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Both_Above_By_One_Cent:
  # Los dos límites fallados por un céntimo: 18.030,01 > 18.030 y 1.800,01 > 1.800.
  definition result.general_taxable_base equals $18,030.01
  definition result.savings_taxable_base equals $1,800.01
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_General_Above_Savings_At_Limit:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_General_Above_Savings_At_Limit:
  # Falla solo el general (18.030,01) con el ahorro en el umbral exacto (1.800,00): el resultado
  # sigue siendo false porque «siempre que» encadena las dos condiciones (and), y el caso simétrico
  # es `Savings_Above_By_One_Cent`.
  definition result.general_taxable_base equals $18,030.01
  definition result.savings_taxable_base equals $1,800.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = false
```

## 9. Clase `negative_money`: bases liquidables negativas

Los arts. 48.a) y 50.3 de la LIRPF permiten bases liquidables negativas (ADR 003 §4.1) y el texto
riojano no las recorta: «no exceda de 18.030 euros» se cumple con cualquier importe negativo, de
modo que la deducción es aplicable. La nota del Planner lo declara: «una base liquidable negativa
cumple siempre el límite, de ahí la clase `negative_money`». Los importes negativos son literales
en `general_taxable_base` y en `savings_taxable_base`.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Negative_General_Base:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Negative_General_Base:
  # Base general negativa literal: −1.234,56 ≤ 18.030 y el ahorro en $0 ≤ 1.800.
  definition result.general_taxable_base equals -$1,234.56
  definition result.savings_taxable_base equals $0
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Negative_Savings_Base:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Negative_Savings_Base:
  # Base del ahorro negativa literal: −1.234,56 ≤ 1.800, con el general en el umbral exacto.
  definition result.general_taxable_base equals $18,030.00
  definition result.savings_taxable_base equals -$1,234.56
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Negative_Both_Bases:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Negative_Both_Bases:
  # Las dos bases negativas y, en valor absoluto, por encima de los dos umbrales (−18.030,01 y
  # −1.800,01): el signo decide la comparación y el límite se cumple en conjunta.
  definition result.general_taxable_base equals -$18,030.01
  definition result.savings_taxable_base equals -$1,800.01
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = true
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Negative_General_Mixed_Savings_Above:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Negative_General_Mixed_Savings_Above:
  # Signos mezclados: un general negativo no rescata un ahorro de 1.800,01 (u + 0,01), que excede
  # su propio umbral. La conjunción se evalúa límite a límite.
  definition result.general_taxable_base equals -$1,234.56
  definition result.savings_taxable_base equals $1,800.01
  definition result.filing_mode equals Joint
  assertion result.income_limit_met = false
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_Limits_Negative_Large_Individual:
  output result scope LaRioja_deduction_limits.LaRiojaDeductionsIncomeLimits

scope Test_Oracle_LaRioja_Limits_Negative_Large_Individual:
  # −30.050,01 (u + 0,01 de la conjunta cambiado de signo) en modalidad individual, con el ahorro
  # en el umbral exacto: cumple. Ninguna cota en valor absoluto entra en la comparación.
  definition result.general_taxable_base equals -$30,050.01
  definition result.savings_taxable_base equals $1,800.00
  definition result.filing_mode equals Individual
  assertion result.income_limit_met = true
```

## 10. Clases de entrada del ticket

- **`negative_money` — cubierta.** Casos 22 a 26: base general negativa aislada, base del ahorro
  negativa, las dos negativas en conjunta, signos mezclados con un ahorro que excede su umbral, y
  un general negativo grande en individual. El signo no se recorta a `$0` antes de comparar y una
  base negativa cumple siempre el límite (ADR 003 §4.1).
- **`zero_divisor` — no aplicable.** El *scope* no divide: sus tres entradas son dos importes y la
  modalidad de tributación, y el único `internal` es una constante legal elegida por modalidad
  (`general_base_limit`). No hay cociente, ni reparto, ni prorrateo en el párrafo del límite, así
  que no hay denominador que pueda valer cero y el ticket no lo declara.
- **`empty_and_singleton_list` — no aplicable.** No hay ninguna entrada de tipo lista: el límite se
  aplica a las bases del contribuyente, no a un censo de hijos o de inmuebles. Los apartados
  vecinos que sí recorren hijos (art. 32.3 y 32.6 en su parte de gastos) son otros *scopes*.
- **`boundary_dates` — no aplicable.** El *scope* no recibe ni calcula fechas ni duraciones: el
  devengo no entra en la comparación de bases y no hay plazo que computar. Las fechas del art.
  32.12 (contrato de arrendamiento, residencia a fecha de devengo) son requisitos del llamador,
  ajenos a este *scope*.

## 11. Escala autonómica y cadena de excepciones: por qué no se prueban aquí

- **Escala autonómica.** El párrafo del límite (arts. 32.3, 32.6 y 32.12.5) no contiene ninguna
  escala ni cuota íntegra: compara bases liquidables con umbrales y no toca la cuota. La escala de
  La Rioja es el art. 31 de la misma norma, su ticket es `W2-LR-01` (`LaRioja_scale`) y su tabla se
  comprueba tramo a tramo, con la columna «Cuota íntegra» del cuadro del BOE, en
  `test_larioja_scale_oracle.catala_en.md`. Duplicar aquí esos tramos mezclaría dos tickets y no
  probaría nada de los arts. 32.3, 32.6 y 32.12: los tres umbrales de este fichero son cotas de
  una base, no de una cuota, y son independientes de la escala.
- **Cadena de excepciones.** La spec congelada **no publica ningún `label` ni ninguna `exception`**:
  el *scope* expone un único booleano y son los módulos consumidores (deducciones de los arts. 32.3,
  32.6, 32.9, 32.10, 32.11 y 32.12) los que encadenan la consecuencia de que el límite no se cumpla
  —la deducción no se aplica—. En el texto del límite no hay prelación que modelar: no hay dos
  magnitudes que compitan, sino una conjunción de dos cotas, y por eso el fichero no tiene `label`
  que probar. La única prelación posible sería un caso en que la base general cumpliera y la del
  ahorro no (y al revés); el resultado es el mismo en los dos —`false`— y los casos 13, 20 y 21 lo
  dejan fijado en el booleano publicado.

## 12. Contraste con el Manual práctico de Renta 2025 (ADR 004 §6)

El Planner deja constancia de que el Manual reproduce el párrafo en las seis fichas de las
deducciones afectadas (arts. 32.3, 32.6, 32.9, 32.10, 32.11.4 y 32.12.5) y de que identifica las
dos magnitudes con las casillas de la declaración: base liquidable general, casilla [0500], y base
liquidable del ahorro, casilla [0510]. Esa identificación sostiene que las entradas de este *scope*
son las bases **liquidables** (art. 50 de la Ley 35/2006) y no las bases imponibles, y que el módulo
no las calcula: las recibe de la Oleada 1 (`TaxableBases`, ticket `W1-14`).

El Manual no añade ningún tope ni requisito adicional a este párrafo, y las tres cifras del BOE
—18.030, 30.050 y 1.800— se aplican tal cual, sin escalado por número de hijos ni por modalidad
distinta de la individual / conjunta.

## 13. Cobertura de este fichero

- Tres umbrales con sus tres puntos de frontera (`u − 0,01`, `u`, `u + 0,01`): 18.030,00 individual,
  30.050,00 conjunta y 1.800,00 del ahorro, este último en las dos modalidades (casos 05 a 15).
- Punto `0` y su céntimo siguiente en las dos modalidades (casos 01 a 04).
- Selección del umbral por `filing_mode`: los dos sentidos (casos 16 a 19), que es la única forma de
  probar el `internal general_base_limit` desde fuera del *scope*.
- Conjunción de los dos límites con fallo de uno solo en cada dirección (casos 13, 20 y 21).
- Clase `negative_money` con importes negativos literales en las dos entradas de base (casos 22 a
  26).
- Umbrales en años y en porcentajes: este ticket **no tiene ninguno** —las tres cotas son importes
  y no hay edad ni tipo de gravamen en el párrafo del límite—, así que no hay valor exacto de año o
  porcentaje que fijar aquí.
