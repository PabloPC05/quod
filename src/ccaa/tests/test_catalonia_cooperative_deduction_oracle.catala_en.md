> Using Catalonia_cooperative_deduction

# Tests (Oracle) — W2-CT-11 Deducción por inversión en sociedades cooperativas agrarias y de vivienda (art. 612-12)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §2,
fila 4, y §5.2). Si un caso falla, el hallazgo es que la implementación (o la especificación congelada)
no reproduce el BOE; se escala con el cierre JSON del ticket y no se ajusta la cifra del caso.

Texto fijado: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`), **artículo 612-12** completo (líneas 398-420). La interfaz
que se prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/cataluna.json`,
huella `a051452034ad8d7eb188a36f88feccb43e7853624fd7777f47fe020af5af952b`.

La puerta de este fichero es `clerk typecheck` sobre esa `catala-metadata`: el ticket corre en paralelo
al Coder sobre un esqueleto sin lógica, así que `clerk test` fallaría por construcción y no es criterio
de entrega. El cruce de estos escenarios contra la implementación lo hace la auditoría *streaming* al
juntar las dos ramas.

## 0. Texto de partida (cita literal)

```text
###### Artículo 612-12. Deducción por inversión en sociedades cooperativas agrarias y de vivienda.

1\. El contribuyente puede deducir el 20 % de las aportaciones de capital, tanto obligatorias como voluntarias, invertidas y efectivamente desembolsadas en sociedades cooperativas de nueva creación o existentes dentro de las categorías que se establecen en el punto 2 de este artículo, con el límite de 3.000 euros por ejercicio y susceptibles de ser aplicada la mencionada deducción en ejercicios futuros en caso de insuficiencia de cuota.

2\. La aplicación de esta deducción está condicionada al cumplimiento de los requisitos y condiciones siguientes:

2.1 El contribuyente tiene que cumplir los requisitos y condiciones siguientes:

a) Ser socio de cualquier tipo de los previstos en la Ley 12/2015, de 9 de julio, de cooperativas, excluido el socio temporal.

b) El total de voto de la persona socia no puede superar, en ningún caso, el 25 % del total de los votos sociales.

2.2 La cooperativa debe estar debidamente inscrita en el Registro de cooperativas de la Generalitat de Cataluña como cooperativa agraria o cooperativa de vivienda y cumplir las prescripciones de la Ley 12/2015, de 9 de julio, de cooperativas. No resulta de aplicación esta deducción en caso de que la aportación se haga a una cooperativa de vivienda para uso turístico o de corta duración.

2.3 Para la aplicación de la deducción es necesario disponer de la certificación emitida por la cooperativa que acredite que se cumplan los requisitos previstos en los apartados anteriores.

2.4 Las aportaciones deben mantenerse durante un período mínimo de cinco años, a contar desde la fecha de la aportación, plazo en el que también deben cumplirse los requisitos de los apartados 2.1 y 2.2.

3\. El incumplimiento de los requisitos y condiciones del apartado 2 dentro del plazo de los cinco años comporta la pérdida del beneficio fiscal; en este caso, el contribuyente tendrá que incluir en la declaración del impuesto correspondiente al ejercicio en el que se haya producido el incumplimiento la parte del impuesto que se ha dejado de pagar a consecuencia de la deducción practicada, más los intereses de demora que correspondan.

No se produce la pérdida del beneficio fiscal, si la persona contribuyente causa baja en la cooperativa y reinvierte la aportación en otra sociedad cooperativa que cumpla los requisitos previstos en este artículo. Tampoco se produce si, de acuerdo con los estatutos de la cooperativa, el contribuyente transmite la aportación al capital social.

> <small>Se añade, con efectos de 1 de enero de 2025, por el art. 3.5 del Decreto-ley 5/2025, de 25 de marzo. [Ref. BOE-A-2025-10270](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-10270)</small>
```

## 1. Contrato congelado: qué entrada sostiene cada precepto

La `catala-metadata` congelada tiene **dos entradas** y una salida. Este es el reparto completo del
artículo entre el llamador y el módulo, antes de mirar ninguna implementación:

| Precepto | Magnitud del texto | Entrada / salida del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| 612-12.1 | «el 20 % de las aportaciones de capital, tanto obligatorias como voluntarias» | — (tipo fijo) | `0.20` en `decimal` sobre la aportación |
| 612-12.1 | «las aportaciones de capital […] invertidas y efectivamente desembolsadas» | `capital_contributions_to_cooperative` (`money`) | importe desembolsado **en el ejercicio** por este contribuyente |
| 612-12.1 | «con el límite de 3.000 euros por ejercicio» | `maximum_amount` (interno, `money`) | tope de `$3,000.00` **por ejercicio y por deducción**, sobre el producto del 20 % |
| 612-12.2.2 | «No resulta de aplicación esta deducción en caso de que la aportación se haga a una cooperativa de vivienda para uso turístico o de corta duración» | `contribution_to_touristic_housing_cooperative` (`boolean`) | `true` deja la deducción en `$0.00` |
| 612-12.1 | «susceptibles de ser aplicada la mencionada deducción en ejercicios futuros en caso de insuficiencia de cuota» | — (no se modela) | el arrastre y la prelación de cuotas son del llamador |
| 612-12.2.1.a) | «Ser socio de cualquier tipo de los previstos en la Ley 12/2015 […] excluido el socio temporal» | — (hecho acreditado) | el llamador no entrega la aportación si no es socio |
| 612-12.2.1.b) | «no puede superar, en ningún caso, el 25 % del total de los votos sociales» | — (**no llega al `scope`**) | hecho acreditado del llamador (§4.2) |
| 612-12.2.2 | «inscrita en el Registro de cooperativas de la Generalitat de Cataluña como cooperativa agraria o cooperativa de vivienda» | — (hecho acreditado) | requisito del supuesto, no del cálculo |
| 612-12.2.3 | «la certificación emitida por la cooperativa» | — (hecho acreditado) | requisito del supuesto, no del cálculo |
| 612-12.2.4 | «mantenerse durante un período mínimo de cinco años» | — (**no llega al `scope`**) | hecho acreditado del llamador (§4.2) |
| 612-12.3 | «pérdida del beneficio fiscal […] más los intereses de demora» y sus dos excepciones | — (no se modela) | regularización de ejercicios posteriores; fuera del devengo del módulo |

Los requisitos que el texto no convierte en campo —socio no temporal, voto no superior al 25 %, inscripción
registral, certificación y mantenimiento de cinco años— son hechos acreditados del llamador (ADR 003
§4.2) y el *scope* no los vuelve a decidir. Lo que sí es del *scope* es el **tipo**, el **tope** y la
**exclusión de la vivienda turística**, y eso es lo que se prueba aquí.

## 2. Fórmula que se contrasta, con el cálculo a la vista

Escrita como la describe el texto, sin mirar la implementación:

```
# CataloniaCooperativeDeduction (art. 612-12.1 y 612-12.2.2)

deduction_before_cap = 20 % × capital_contributions_to_cooperative      ← en `decimal`, exacto
maximum_amount       = $3,000.00                                        ← tope fijo del 612-12.1
capped               = min(deduction_before_cap ; maximum_amount)       ← el tope antes de redondear
resultado            = 0,00 si contribution_to_touristic_housing_cooperative
                       max(capped, 0) una sola vez a `money`
```

Cinco decisiones que este fichero discrimina y que no son obvias al leer el precepto:

1. **El 20 % se aplica sobre la aportación entera, sin tope previo en la base.** No hay umbral de renta
   ni de base en el artículo, así que una aportación de 100,00 deduce 20,00
   (`Rate_Hundred`) y una de 1.000,00 deduce 200,00 (`Rate_One_Thousand`); un 25 % —el otro porcentaje
   que el artículo nombra, el de los votos del 612-12.2.1.b)— daría 250,00 y no es el tipo de esta
   deducción.
2. **El tope de 3.000 euros es del resultado, no del producto redondeado.** La frontera del tope se escribe
   en el eje de la aportación: `20 % × A = 3.000,00` en `A = 15.000,00`. Por debajo, 14.999,95 da
   2.999,99 (`Cap_Just_Below_15k`); en el umbral exacto, 15.000,00 da 3.000,00 (`Cap_At_15k`); por
   encima, 15.000,05 da 3.000,01 exactos y el tope lo deja en 3.000,00 (`Cap_Just_Above_15k`); muy por
   encima, 150.000,00 da 30.000,00 exactos y el tope lo deja en 3.000,00 (`Cap_Ten_Times_Above`).
3. **El tope actúa sobre el producto exacto y el redondeo es único y posterior** (ADR 003 §3.c.1 y
   §3.d.1, `rounding_notes` del ticket). El caso que separa las lecturas en un céntimo es
   `Cap_Rounding_Reaches_Cap`: 14.999,99 × 20 % = 2.999,998 exactos, que redondeado al céntimo más
   próximo es 3.000,00; truncar en `money` daría 2.999,99.
4. **La exclusión de la vivienda turística anula la deducción, no la minora** (612-12.2.2: «no resulta de
   aplicación esta deducción»). Con la misma aportación de 10.000,00, `contribution_to_touristic_housing_cooperative
   = true` da `$0.00` y `false` da `$2,000.00` (`Touristic_Excluded` y `Touristic_False_Same_Amount`); no
   hay reducción proporcional ni tipo distinto.
5. **La deducción nunca es negativa** (ADR 003 §4.1, regla de las deducciones en cuota). La aportación
   negativa es un dato fuera de dominio del llamador (ADR 003 §4.4) y el módulo se limita a no devolver
   una minoración negativa: `-$1,000.00` da `$0.00`, no -200,00 (`Negative_Thousand`).

Convenciones aplicadas, todas de ADR aceptados:

- **Redondeo al céntimo más próximo con la mitad al alza** (ADR 003 §3.d). El árbol de casos está
  calculado a mano con esa regla: 3.333,33 × 20 % = 666,666 → 666,67 (`Rounding_Half_Up_Cents`) y
  1.000,03 × 20 % = 200,006 → 200,01 (`Rounding_Half_Up`).
- **Un solo redondeo por resultado legal**: la única conversión a `money` es la del final. Aquí no hay
  suma de sumandos ni división de reparto, así que el riesgo de doble redondeo está en redondear el
  producto antes de aplicar el tope, que es lo que fija `Cap_Rounding_Reaches_Cap`.
- **Suelo `$0` en la deducción** (ADR 003 §4.1), no en cada sumando: hay un solo término.

## 3. Fronteras y clases de entrada del ticket

El ticket declara tres umbrales en `boundary_thresholds`: **20 %**, **25 %** y **cinco años**. Dos de
ellos **no son entradas de la interfaz congelada** y este fichero lo acredita en vez de inventar casos:

| Umbral declarado | Precepto | ¿Llega al `scope`? | Cómo se prueba |
| :--- | :--- | :--- | :--- |
| **20 %** | 612-12.1, «puede deducir el 20 %» | sí, como tipo fijo del cálculo | eje de la aportación: 100,00 → 20,00; 1.000,00 → 200,00; 5.000,00 → 1.000,00 (§5.B) |
| **25 %** | 612-12.2.1.b), «el total de voto […] no puede superar […] el 25 %» | **no**: la metadata congelada no recibe la cuota de voto | duda abierta del cierre JSON, no un caso |
| **cinco años** | 612-12.2.4, «un período mínimo de cinco años» | **no**: la metadata congelada no recibe fechas | duda abierta del cierre JSON, no un caso |

El **20 %** no es un umbral sobre una entrada sino el tipo de la deducción, así que su «frontera» legible
en dinero es la del tope que lo intercepta: `A = 3.000,00 ÷ 0,20 = 15.000,00`. Sobre ese eje se prueban
los tres puntos, con el escalón de un céntimo del producto llevado a cinco céntimos de la aportación
(0,20 × 0,05 = 0,01 exacto):

| Punto | Aportación | 20 % exacto | Salida |
| :--- | ---: | ---: | ---: |
| `u − 0,01` (céntimo inmediatamente inferior del producto) | 14.999,95 | 2.999,99 | `$2,999.99` |
| `u` | 15.000,00 | 3.000,00 | `$3,000.00` |
| `u + 0,01` | 15.000,05 | 3.000,01 | `$3,000.00` (topado) |
| holgado por encima | 150.000,00 | 30.000,00 | `$3,000.00` (topado) |

El **suelo `$0`** se prueba en `$0.00` y en `$0.01` como pide `AGENTS.md` §3, y además en los primeros
céntimos de la escala, porque el 20 % de 0,01 es 0,002 y el primer céntimo de deducción no aparece hasta
0,03:

| Aportación | 20 % exacto | Salida |
| ---: | ---: | ---: |
| 0,00 | 0,00 | `$0.00` |
| 0,01 | 0,002 | `$0.00` |
| 0,02 | 0,004 | `$0.00` |
| 0,03 | 0,006 | `$0.01` |
| 0,05 | 0,010 | `$0.01` |

### 3.1 Clase de entrada `negative_money` (`edge_classes_strict: true`)

Es la **única** clase declarada. Una aportación negativa no existe en el texto —«aportaciones de capital
[…] invertidas y efectivamente desembolsadas»—, pero la regla de las deducciones en cuota exige que la
salida no sea negativa (ADR 003 §4.1). Se prueba con un importe negativo literal grande (`-$1,000.00`),
con el céntimo negativo (`-$0.01`) y con el negativo que coincidiría con el tope del derecho
(`-$15,000.00`), en §5.D.

Las otras tres clases **no las declara el ticket** y aquí queda dicho por qué: no hay `zero_divisor`
porque la fórmula no divide por ninguna entrada y el único tope es una constante (`$3,000.00`); no hay
`empty_and_singleton_list` porque la interfaz congelada no tiene listas; y no hay `boundary_dates` porque
ninguna entrada es una fecha —el plazo de cinco años del 612-12.2.4 no llega al *scope*, y el «a contar
desde la fecha de la aportación» es cómputo del llamador—.

## 4. Lo que este artículo no tiene, y por qué no se inventa

### 4.1 No hay escala autonómica

El art. 612-12 es una deducción en la cuota íntegra autonómica, no un tramo de escala. No hay tabla de
tramos, ni columna «Cuota íntegra» del cuadro del BOE que cerrar, ni límite de tramo inferior: el tope de
3.000 euros es absoluto y no depende de ninguna base liquidable. Los puntos del encargo sobre los tramos
de la escala y la coherencia de la columna de cuota **no tienen objeto en este ticket**; los cubre el
módulo de escala de la comunidad.

### 4.2 No hay cadena de excepciones que probar

El único supuesto excluyente del cálculo es el 612-12.2.2 («no resulta de aplicación esta deducción en
caso de que la aportación se haga a una cooperativa de vivienda para uso turístico o de corta duración»),
y en la interfaz congelada es una entrada booleana de la que depende el resultado, no una excepción con
`label` sobre otra definición: el artículo no tiene dos supuestos que puedan concurrir y haya que
ordenar. Las dos excepciones del apartado 3 —baja con reinversión en otra cooperativa que cumpla los
requisitos y transmisión de la aportación según los estatutos— son causas de **no pérdida** del beneficio
en ejercicios posteriores, no ramas de la deducción del ejercicio, y el módulo no las recibe: quedan en
la regularización del llamador.

Consecuencia para la auditoría: cualquier `label`/`exception` que la implementación añada sobre el 20 %,
el tope o la exclusión turística no tiene respaldo en el texto, y cualquier `not (...)` que silencie un
`Conflict` entre ellos incumple `AGENTS.md` §1.2.

## 5. Escenarios

Todas las entradas del `scope` se fijan en cada caso, aunque repitan el valor por defecto, para que el
escenario se lea solo. Las dos entradas son `capital_contributions_to_cooperative` y
`contribution_to_touristic_housing_cooperative`; los dos internos (`deduction_before_cap` y
`maximum_amount`) no son definibles desde un test y solo se contrastan por la salida.

### 5.A Frontera del tope de `$3,000.00` en el eje de la aportación (art. 612-12.1)

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Cap_Just_Below_15k:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Cap_Just_Below_15k:
  # Frontera inferior del tope. A = 14.999,95; 20 % × 14.999,95 = 2.999,99 exactos, por debajo de
  # 3.000,00, así que el tope no ata y la deducción es $2,999.99. Cooperativa agraria (no turística).
  definition result.capital_contributions_to_cooperative equals $14,999.95
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $2,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Cap_At_15k:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Cap_At_15k:
  # El umbral exacto del tope: 20 % × 15.000,00 = 3.000,00, que es «el límite de 3.000 euros por
  # ejercicio» del 612-12.1 justo en su valor. El mínimo de los dos da $3,000.00.
  definition result.capital_contributions_to_cooperative equals $15,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Cap_Just_Above_15k:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Cap_Just_Above_15k:
  # Frontera superior del tope. A = 15.000,05; 20 % × 15.000,05 = 3.000,01 exactos, un céntimo por
  # encima del límite, y el tope lo deja en $3,000.00.
  definition result.capital_contributions_to_cooperative equals $15,000.05
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Cap_Rounding_Reaches_Cap:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Cap_Rounding_Reaches_Cap:
  # El tope se aplica sobre el producto exacto y el redondeo es único (ADR 003 §3.c.1 y §3.d.1):
  # 20 % × 14.999,99 = 2.999,998 exactos, que al céntimo más próximo con la mitad al alza son
  # 3.000,00, es decir, el propio límite. Un módulo que trunque el producto en `money` daría
  # $2,999.99 y no lo que dice la regla de redondeo.
  definition result.capital_contributions_to_cooperative equals $14,999.99
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Cap_Ten_Times_Above:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Cap_Ten_Times_Above:
  # Muy por encima del umbral: 20 % × 150.000,00 = 30.000,00 exactos; el tope devuelve $3,000.00,
  # no el 20 % de la aportación. Prueba que el límite es del resultado y no una base exenta.
  definition result.capital_contributions_to_cooperative equals $150,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $3,000.00
```

### 5.B El tipo del 20 % (art. 612-12.1)

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rate_Hundred:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rate_Hundred:
  # A = 100,00; 20 % × 100,00 = 20,00. El tipo es el 20 % del 612-12.1 y no el 25 % del 612-12.2.1.b)
  # (que daría 25,00) ni ningún otro porcentaje del artículo.
  definition result.capital_contributions_to_cooperative equals $100.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rate_One_Thousand:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rate_One_Thousand:
  # A = 1.000,00; 20 % × 1.000,00 = 200,00, con el tope muy lejos.
  definition result.capital_contributions_to_cooperative equals $1,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rate_Five_Thousand:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rate_Five_Thousand:
  # A = 5.000,00; 20 % × 5.000,00 = 1.000,00 exactos, todavía por debajo del tope de 3.000,00.
  definition result.capital_contributions_to_cooperative equals $5,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $1,000.00
```

### 5.C Suelo `$0` y primeros céntimos de la deducción

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Zero_Contribution:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Zero_Contribution:
  # Sin aportación no hay base de la deducción: 20 % × 0,00 = 0,00 → $0.00.
  definition result.capital_contributions_to_cooperative equals $0.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_One_Cent_Contribution:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_One_Cent_Contribution:
  # El céntimo del suelo: 20 % × 0,01 = 0,002, que al céntimo más próximo es 0,00 → $0.00. El primer
  # céntimo de aportación no da deducción.
  definition result.capital_contributions_to_cooperative equals $0.01
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Two_Cents_Contribution:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Two_Cents_Contribution:
  # 20 % × 0,02 = 0,004 → 0,00 al céntimo → $0.00. Fija que 0,004 no sube.
  definition result.capital_contributions_to_cooperative equals $0.02
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Three_Cents_Contribution:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Three_Cents_Contribution:
  # El primer céntimo de deducción: 20 % × 0,03 = 0,006 → 0,01 al céntimo más próximo (mitad al
  # alza, ADR 003 §3.d) → $0.01. Truncar daría $0.00.
  definition result.capital_contributions_to_cooperative equals $0.03
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Five_Cents_Contribution:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Five_Cents_Contribution:
  # Cruce exacto del céntimo: 20 % × 0,05 = 0,01 exactos → $0.01.
  definition result.capital_contributions_to_cooperative equals $0.05
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.01
```

### 5.D Clase `negative_money` (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Negative_Thousand:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Negative_Thousand:
  # Importe negativo literal: -$1.000,00 × 20 % = -200,00, que la deducción no puede ser; el suelo
  # de ADR 003 §4.1 lo deja en $0.00 y no en -200,00.
  definition result.capital_contributions_to_cooperative equals -$1,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Negative_One_Cent:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Negative_One_Cent:
  # El céntimo negativo: -$0,01 × 20 % = -0,002 → $0.00, no -0,00 ni -0,01.
  definition result.capital_contributions_to_cooperative equals -$0.01
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Negative_Fifteen_Thousand:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Negative_Fifteen_Thousand:
  # El negativo que en valor absoluto coincide con el umbral del tope: -$15.000,00 × 20 % = -3.000,00
  # exactos. El suelo manda sobre el tope y la salida es $0.00, no -3.000,00.
  definition result.capital_contributions_to_cooperative equals -$15,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $0.00
```

### 5.E Exclusión de la vivienda turística o de corta duración (art. 612-12.2.2)

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Touristic_Excluded:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Touristic_Excluded:
  # 612-12.2.2: «No resulta de aplicación esta deducción en caso de que la aportación se haga a una
  # cooperativa de vivienda para uso turístico o de corta duración». Con A = 10.000,00 la deducción
  # sería 2.000,00; con la exclusión es $0.00. No hay minoración proporcional.
  definition result.capital_contributions_to_cooperative equals $10,000.00
  definition result.contribution_to_touristic_housing_cooperative equals true
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Touristic_Excluded_At_Cap:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Touristic_Excluded_At_Cap:
  # La exclusión manda también en el umbral del tope: A = 15.000,00 daría 3.000,00 sin exclusión y
  # da $0.00 con ella. Orden de prelación: 612-12.2.2 antes que el 20 % y el tope del 612-12.1.
  definition result.capital_contributions_to_cooperative equals $15,000.00
  definition result.contribution_to_touristic_housing_cooperative equals true
  assertion result.cooperative_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Touristic_False_Same_Amount:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Touristic_False_Same_Amount:
  # El otro lado del booleano con la misma aportación: cooperativa agraria o de vivienda no turística
  # (contribution_to_touristic_housing_cooperative = false) → 20 % × 10.000,00 = $2,000.00.
  definition result.capital_contributions_to_cooperative equals $10,000.00
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Touristic_Excluded_Negative:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Touristic_Excluded_Negative:
  # Las dos causas de nulidad a la vez: aportación negativa (-$1.000,00) y exclusión turística. La
  # salida es $0.00 por las dos vías y no distingue cuál actuó, que es lo que el texto exige (ambas
  # dejan «no […] aplicación» la deducción).
  definition result.capital_contributions_to_cooperative equals -$1,000.00
  definition result.contribution_to_touristic_housing_cooperative equals true
  assertion result.cooperative_deduction = $0.00
```

### 5.F Redondeo único al céntimo (ADR 003 §3.d)

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rounding_Down:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rounding_Down:
  # A = 12.345,67; 20 % = 2.469,134 exactos → 2.469,13 al céntimo (la cuarta decimal es 4, no sube).
  definition result.capital_contributions_to_cooperative equals $12,345.67
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $2,469.13
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rounding_Down_Cents:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rounding_Down_Cents:
  # A = 1.234,57; 20 % = 246,914 exactos → 246,91 (el 4 de la milésima no sube el céntimo).
  definition result.capital_contributions_to_cooperative equals $1,234.57
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rounding_Up:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rounding_Up:
  # A = 12.345,69; 20 % = 2.469,138 exactos → 2.469,14 (la milésima 8 sube el céntimo).
  definition result.capital_contributions_to_cooperative equals $12,345.69
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $2,469.14
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rounding_Half_Up_Cents:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rounding_Half_Up_Cents:
  # Mitad exacta al alza: A = 3.333,33; 20 % = 666,666 exactos → 666,67 (no 666,66 por truncamiento
  # ni por redondeo al par).
  definition result.capital_contributions_to_cooperative equals $3,333.33
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $666.67
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rounding_Half_Up:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rounding_Half_Up:
  # A = 1.000,03; 20 % = 200,006 exactos → 200,01 (la milésima 6 sube el céntimo).
  definition result.capital_contributions_to_cooperative equals $1,000.03
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $200.01
```

```catala
#[test]
declaration scope Test_Oracle_Catalonia_W2CT11_Rounding_Just_Below_Half:
  output result scope Catalonia_cooperative_deduction.CataloniaCooperativeDeduction
scope Test_Oracle_Catalonia_W2CT11_Rounding_Just_Below_Half:
  # El otro lado del céntimo, un paso por debajo: A = 1.000,02; 20 % = 200,004 exactos → 200,00.
  definition result.capital_contributions_to_cooperative equals $1,000.02
  definition result.contribution_to_touristic_housing_cooperative equals false
  assertion result.cooperative_deduction = $200.00
```
