> Using Valencia_electric_vehicle_deduction

# Tests (Oracle) — W2-CV-19 Deducción por adquisición de vehículos eléctricos nuevos (art. 4.Uno.y)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución (`AGENTS.md` §2, fila 4, y
§5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que la implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre
JSON del ticket sin tocar la cifra del caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra y)** (líneas 632-636),
con el **artículo 4.Cuatro, párrafo primero** (línea 812) y el **artículo 4.Cinco.1** (líneas 816-822)
como límites de renta y coeficiente de la deducción. La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/comunitat_valenciana.json`, huella
`007435b3387abc12f6b674ad788a71e840d63bfb55572fd617425ba3a278c608`.

La puerta de este fichero es `clerk typecheck` sobre esa `catala-metadata`: el ticket corre en paralelo
al Coder sobre un esqueleto sin lógica, así que `clerk test` fallaría por construcción y no es criterio
de entrega. El cruce de estos escenarios contra la implementación lo hace la auditoría *streaming* al
juntar las dos ramas.

## 0. Texto de partida (cita literal)

**4.Uno.y), párrafo primero (línea 632):** «y) El 10 % de las cantidades destinadas por el contribuyente
durante el periodo impositivo a la adquisición de vehículos nuevos pertenecientes a las categorías
incluidas en la Orden 5/2020, de 8 de junio, de la Conselleria de Política Territorial, Obras Públicas y
Movilidad, por la cual se aprueban las bases reguladoras para el otorgamiento de subvenciones para la
adquisición o electrificación de bicicletas urbanas y vehículos eléctricos de movilidad personal siempre
que la suma de su base liquidable general y de su base liquidable del ahorro no sea superior a los
límites establecidos en el párrafo primero del apartado cuatro de este artículo.»

**4.Uno.y), párrafo segundo (línea 634):** «La base máxima de la deducción estará constituida por el
importe máximo subvencionable para cada tipo de vehículo, de acuerdo con la mencionada Orden 5/2020, de
8 de junio, incrementado en un 10 %, del que se excluirá la parte de la adquisición financiada con
subvenciones o ayudas públicas.»

**4.Uno.y), párrafo tercero (línea 636):** «Por periodo impositivo cada contribuyente podrá deducirse las
cantidades destinadas a la adquisición de un único vehículo.»

**4.Cuatro, párrafo primero (línea 812), parte que afecta a la letra y):** «[…] en el párrafo primero de
la letra y) […] la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser
superior a los 30.000 euros, en tributación individual, o a 47.000 euros, en tributación conjunta.»

**4.Cinco.1, párrafos primero y segundo, letra a) (líneas 816-822):** «En los supuestos a los que se
refiere el párrafo primero del apartado cuatro de este artículo, los importes y límites de deducción se
aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro
sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en tributación
conjunta. Cuando la suma […] esté comprendida entre 27.000 y 30.000 euros, en tributación individual, o
entre 44.000 y 47.000 euros, en tributación conjunta, los importes y límites de deducción serán los
siguientes: a) En tributación individual, el resultado de multiplicar el importe o límite de deducción
por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente
resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro
del contribuyente y 27.000).»

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| 4.Uno.y) ¶1 | «las cantidades destinadas […] a la adquisición de vehículos nuevos» | `vehicle_amount` | importe destinado por **este** contribuyente en el período, en `money` |
| 4.Uno.y) ¶1 | «El 10 %» | — (tipo fijo) | `0,10`, aplicado sobre la base acotada, en `decimal` |
| 4.Uno.y) ¶2 | «el importe máximo subvencionable para cada tipo de vehículo, de acuerdo con la mencionada Orden 5/2020» | `maximum_subsidised_amount` | importe de la Orden 5/2020 para la categoría del vehículo; no lo fija el fragmento |
| 4.Uno.y) ¶2 | «incrementado en un 10 %» | — (incremento fijo) | `× 1,10` sobre `maximum_subsidised_amount` |
| 4.Uno.y) ¶2 | «del que se excluirá la parte de la adquisición financiada con subvenciones o ayudas públicas» | `public_subsidy_amount` | se **resta** de la base máxima, con suelo `$0.00` |
| 4.Uno.y) ¶1 | «siempre que la suma de su base liquidable general y de su base liquidable del ahorro no sea superior a los límites […] del apartado cuatro» | `general_income_limit_met` | booleano ya resuelto por W2-CV-03 (30.000,00 / 47.000,00) |
| 4.Cinco.1 | «el resultado de multiplicar el importe o límite de deducción por un porcentaje» | `deduction_amount_coefficient` | coeficiente ya calculado por W2-CV-03 (1,00 → 0,00) |
| 4.Uno.y) ¶3 | «podrá deducirse las cantidades destinadas a la adquisición de un único vehículo» | — (sin campo) | contrato del llamador (ADR 003 §4.2): el `scope` recibe **un** vehículo |

Los requisitos de hecho que el texto no convierte en campo —que el vehículo sea **nuevo** y pertenezca a
las categorías de la Orden 5/2020, y que sea la única adquisición del período (¶3)— llegan ya resueltos
del llamador: el `scope` no puede rechazarlos y este fichero no los prueba (ADR 003 §4.2). La
consecuencia se anota como duda en §6.

## 2. Fórmula que se contrasta, con el cálculo a la vista

Escrita como la describe el texto, sin mirar la implementación:

```
# ValenciaElectricVehicleDeduction (art. 4.Uno.y)

base_máxima      = max( 1,10 × maximum_subsidised_amount − public_subsidy_amount ; 0,00 )   # ¶2
cantidades       = max( vehicle_amount ; 0,00 )                                            # ¶1
base_deducción   = min( cantidades ; base_máxima )                                         # ¶1 + ¶2
deducción        = 0,00                                                                    # sin límite de renta
                 = max( 0,10 × base_deducción × deduction_amount_coefficient ; 0,00 )      # con límite
```

Las cuatro decisiones que este fichero discrimina:

1. **El 10 % del párrafo segundo se aplica al importe de la Orden, no a la base.** El participio
   «incrementado» y el relativo «del que» son masculinos singulares y concuerdan con «el importe máximo
   subvencionable», no con «la base máxima» (femenino): la base es `1,10 × maximum_subsidised_amount`
   menos la parte subvencionada. Con `maximum_subsidised_amount = $1,400.00` la base máxima es
   `$1,540.00` y el techo de la deducción `0,10 × 1.540,00 = $154.00`. Si se leyera sin el incremento, el
   techo sería `$140.00` y los casos §5.C y §5.D lo detectan.
2. **La parte subvencionada se resta de la base máxima, no de las cantidades destinadas.** «Del que se
   excluirá» cuelga del importe incrementado (¶2), no de «las cantidades destinadas» (¶1). La diferencia
   solo se manifiesta cuando el tope ata (§5.D).
3. **La base y el techo se acotan en `$0.00`** (ADR 003 §4.1): ni un importe negativo ni una subvención
   mayor que la base máxima producen una deducción negativa (§5.B, §5.D).
4. **Un solo redondeo, al final, en la conversión a `money`** (ADR 003 §3.d.1): la cadena
   `0,10 × base × coeficiente` se arrastra en `decimal` y se convierte una única vez a céntimos (§5.A,
   §5.E).

El coeficiente se aplica con las dos lecturas equivalentes —`0,10 × min(cantidades; tope) × coeficiente`
y `min(0,10 × cantidades × coeficiente; 0,10 × tope × coeficiente)` dan el mismo número—, así que su
posición respecto del mínimo no se distingue y no se prueba como decisión separada.

## 3. Fronteras de los umbrales del ticket

Umbral declarado en el backlog: **`10 %`**. Es un tipo fijo, no un umbral con dos regímenes, así que sus
fronteras se prueban sobre los dos ejes donde el 10 % deja de ser lo que era:

| Eje | `u − 0.01` | `u` | `u + 0.01` | Caso |
| :--- | :--- | :--- | :--- | :--- |
| tipo 10 % sobre céntimos (`$0.00` es el punto donde el 10 % deja de redondear a cero) | `$0.00` | `$0.01` | `$0.02`… (se usa `$0.04` y `$0.09`) | `Amount_Zero`, `Amount_One_Cent`, `Amount_Four_Cents`, `Amount_Nine_Cents` |
| tope de la base (`$1,540.00` con `maximum_subsidised_amount = $1,400.00`) | `$1,539.99` | `$1,540.00` | `$1,540.01` | `Cap_Just_Below_1540`, `Cap_At_1540`, `Cap_Just_Above_1540` |

Umbrales de renta que el contrato recibe ya resueltos (art. 4.Cuatro ¶1 y 4.Cinco.1). «No podrá ser
superior a» y «no sea superior a» son `<=` (ADR 003 §1.1); «inferior a» es `<`.

| Umbral | `u − 0.01` | `u` | `u + 0.01` | Lectura y caso |
| :--- | :--- | :--- | :--- | :--- |
| `$27,000.00` (suelo del coeficiente individual) | 26.999,99 → coeficiente 1 | 27.000,00 → coeficiente 1 | 27.000,01 → 0,9999966… | 4.Cinco.1.a, «inferior a»; `Individual_Just_Below_27000`, `Individual_At_27000` |
| `$30,000.00` (techo del límite individual) | 29.999,99 → límite cumplido, coeficiente 0,0000033… | 30.000,00 → **límite cumplido con coeficiente 0** | 30.000,01 → límite incumplido | 4.Cuatro ¶1, «no podrá ser superior»; `Individual_At_30000`, `Individual_At_30000_Plus_Cent` |
| `$44,000.00` (suelo del coeficiente conjunto) | 43.999,99 → coeficiente 1 | 44.000,00 → coeficiente 1 | 44.000,01 → 0,9999966… | 4.Cinco.1.b; `Joint_Just_Below_44000`, `Joint_At_44000` |
| `$47,000.00` (techo del límite conjunto) | 46.999,99 → límite cumplido, coeficiente 0,0000033… | 47.000,00 → **límite cumplido con coeficiente 0** | 47.000,01 → límite incumplido | 4.Cuatro ¶1; `Joint_At_47000`, `Joint_At_47000_Plus_Cent` |

Las filas `u` de los dos techos dan `$0.00` por dos caminos independientes —límite incumplido y
coeficiente 0— y por eso el céntimo exacto del techo no cambia el resultado: es la misma asimetría que
congela W2-CV-03 (allí se asevera el par «límite cumplido, coeficiente 0»).

## 4. Clases de entrada obligatorias (`edge_classes_strict: true`)

### 4.1 `negative_money`

El ticket declara solo esta clase. Un importe negativo no existe en el texto —«cantidades destinadas»,
«importe máximo subvencionable» y «parte financiada con subvenciones» son todos positivos—, pero el
suelo `$0.00` de ADR 003 §4.1 se prueba con tres literales negativos: `-$1,000.00` y `-$0.01` en
`vehicle_amount`, y `-$1,400.00` en `maximum_subsidised_amount` (que hace negativa la base máxima
incrementada y obliga al suelo del tope). Los tres dan `$0.00`.

### 4.2 `zero_divisor`

El ticket **no** declara esta clase y el precepto no tiene divisor: el 10 % se multiplica, no se divide,
y no hay cotitulares ni prorrateo en ninguna de las tres letras del artículo. Se añade igualmente la
evidencia del cero en la base (`maximum_subsidised_amount = $0.00`, caso `Maximum_Subsidised_Zero`), que
anula el tope sin dividir nada.

### 4.3 `empty_and_singleton_list`

No aplica: el contrato congelado no tiene ninguna lista. La regla del ¶3 —«un único vehículo»— es
justamente la que impide modelarla como lista, porque el tope es la existencia misma del campo y no un
recorrido.

### 4.4 `boundary_dates`

No aplica: el contrato congelado no tiene entradas de tipo `date`. El período impositivo entra ya
resuelto en el llamador («durante el periodo impositivo») y el devengo no condiciona ningún importe de
esta letra.

## 5. Escenarios

Todas las entradas del `scope` se fijan en cada caso, aunque repitan el valor, para que el escenario se
lea aislado. Son cinco: `vehicle_amount`, `maximum_subsidised_amount`, `public_subsidy_amount`,
`general_income_limit_met` y `deduction_amount_coefficient`. El `internal maximum_deductible_base` **no**
se asevera: no es una salida declarada y `clerk typecheck` rechaza `result.maximum_deductible_base`.

### 5.A El 10 % sobre las cantidades, con el tope sin atar

`maximum_subsidised_amount = $1,400.00`, `public_subsidy_amount = $0.00` (base máxima `$1,540.00`),
`general_income_limit_met = true`, coeficiente `1.0`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_Zero:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_Zero:
  # Nada destinado a la adquisición: 0,10 × 0,00 = 0,00.
  definition result.vehicle_amount equals $0.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_One_Cent:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_One_Cent:
  # 0,10 × 0,01 = 0,001 → el primer céntimo destinado todavía no devenga nada: 0,00.
  definition result.vehicle_amount equals $0.01
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_Four_Cents:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_Four_Cents:
  # 0,10 × 0,04 = 0,004 → por debajo del medio céntimo: 0,00.
  definition result.vehicle_amount equals $0.04
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_Nine_Cents:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_Nine_Cents:
  # 0,10 × 0,09 = 0,009 → primer importe destinado que devenga un céntimo: 0,01.
  definition result.vehicle_amount equals $0.09
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_Ten_Cents:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_Ten_Cents:
  # 0,10 × 0,10 = 0,010 → exacto en céntimos: 0,01.
  definition result.vehicle_amount equals $0.10
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_One_Thousand:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_One_Thousand:
  # Caso base: base acotada = min(1.000,00; 1.540,00) = 1.000,00; 0,10 × 1.000,00 = 100,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_666_66:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_666_66:
  # 0,10 × 666,66 = 66,666 → un solo redondeo a céntimos: 66,67.
  definition result.vehicle_amount equals $666.66
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $66.67
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_1111_11:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_1111_11:
  # 0,10 × 1.111,11 = 111,111 → trunca el tercer decimal a la baja: 111,11.
  definition result.vehicle_amount equals $1,111.11
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $111.11
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_1111_19:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_1111_19:
  # 0,10 × 1.111,19 = 111,119 → el tercer decimal sube a céntimos: 111,12.
  definition result.vehicle_amount equals $1,111.19
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $111.12
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Maximum_Subsidised_Zero:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Maximum_Subsidised_Zero:
  # Sin importe subvencionable no hay base: 1,10 × 0,00 = 0,00; min(1.000,00; 0,00) = 0,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $0.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

### 5.B Cantidades negativas (suelo `$0.00`, ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_Negative_Thousand:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_Negative_Thousand:
  # Cantidades destinadas negativas: max(-1.000,00; 0,00) = 0,00 → deducción 0,00.
  definition result.vehicle_amount equals -$1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Amount_Negative_One_Cent:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Amount_Negative_One_Cent:
  # El menor importe negativo posible: -0,01 → 0,00. Un céntimo de gasto no resta a la deducción.
  definition result.vehicle_amount equals -$0.01
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Maximum_Subsidised_Negative:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Maximum_Subsidised_Negative:
  # Importe subvencionable negativo: 1,10 × (-1.400,00) = -1.540,00 → base máxima acotada a 0,00.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals -$1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

### 5.C Frontera del tope de la base (`$1,540.00` = 1,10 × `$1,400.00`)

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Cap_Just_Below_1540:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Cap_Just_Below_1540:
  # u − 0,01 del tope: min(1.539,99; 1.540,00) = 1.539,99; 0,10 × 1.539,99 = 153,999 → 154,00.
  definition result.vehicle_amount equals $1,539.99
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $154.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Cap_At_1540:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Cap_At_1540:
  # u del tope: min(1.540,00; 1.540,00) = 1.540,00; 0,10 × 1.540,00 = 154,00 exacto.
  definition result.vehicle_amount equals $1,540.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $154.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Cap_Just_Above_1540:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Cap_Just_Above_1540:
  # u + 0,01 del tope: min(1.540,01; 1.540,00) = 1.540,00; 0,10 × 1.540,00 = 154,00.
  definition result.vehicle_amount equals $1,540.01
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $154.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Cap_Binds_3000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Cap_Binds_3000:
  # El tope ata: min(3.000,00; 1.540,00) = 1.540,00; 0,10 × 1.540,00 = 154,00
  # (sin el tope serían 300,00, y sin el 10 % del ¶2 serían 140,00).
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $154.00
```

### 5.D Exclusión de la parte financiada con subvenciones (¶2)

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Subsidy_400:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Subsidy_400:
  # Base máxima = 1,10 × 1.400,00 − 400,00 = 1.100,00; min(3.000,00; 1.100,00) = 1.100,00;
  # 0,10 × 1.100,00 = 114,00.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $400.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $114.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Subsidy_1000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Subsidy_1000:
  # Base máxima = 1.540,00 − 1.000,00 = 540,00; min(3.000,00; 540,00) = 540,00;
  # 0,10 × 540,00 = 54,00.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $54.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Subsidy_Equals_Increased_Maximum:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Subsidy_Equals_Increased_Maximum:
  # La subvención consume toda la base máxima incrementada: 1.540,00 − 1.540,00 = 0,00 → 0,00.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $1,540.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Subsidy_Just_Below_Increased_Maximum:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Subsidy_Just_Below_Increased_Maximum:
  # Base máxima = 1.540,00 − 1.539,99 = 0,01; min(3.000,00; 0,01) = 0,01;
  # 0,10 × 0,01 = 0,001 → 0,00. El último céntimo de base no devenga un céntimo de deducción.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $1,539.99
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Subsidy_Exceeds_Increased_Maximum:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Subsidy_Exceeds_Increased_Maximum:
  # La resta da negativo: 1.540,00 − 2.000,00 = -460,00 → base máxima acotada a 0,00 → 0,00.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $2,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

### 5.E Límite de renta y coeficiente del art. 4.Cinco.1

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Income_Limit_Not_Met:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Income_Limit_Not_Met:
  # Suma de bases por encima del techo (art. 4.Cuatro ¶1): «siempre que […] no sea superior» deja
  # de cumplirse y la deducción es 0,00 aunque la base acotada sea 1.000,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Income_Limit_Not_Met_Cap_Binds:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Income_Limit_Not_Met_Cap_Binds:
  # El límite de renta manda sobre el tope: con 3.000,00 la base sería 1.540,00 (154,00), pero
  # sin límite cumplido la deducción es 0,00.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Individual_Just_Below_27000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Individual_Just_Below_27000:
  # Suma 26.999,99 < 27.000,00 (individual): «inferior a», coeficiente 1. Límite cumplido.
  # 0,10 × 1.000,00 × 1,0 = 100,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Individual_At_27000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Individual_At_27000:
  # Suelo exacto del art. 4.Cinco.1.a: 27.000,00 no es «inferior a 27.000», pero la fórmula da
  # 100 × (1 − 0/3.000) = 100 %, coeficiente 1,00 → 100,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Individual_At_30000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Individual_At_30000:
  # Techo exacto del art. 4.Cuatro ¶1: 30.000,00 no es «superior a 30.000» (ADR 003 §1.1), el
  # límite sigue cumplido y el coeficiente es 100 × (1 − 3.000/3.000) = 0 → deducción 0,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Individual_At_30000_Plus_Cent:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Individual_At_30000_Plus_Cent:
  # 30.000,01 supera el techo individual: la letra y) no se aplica → 0,00 (coeficiente 0).
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Joint_Just_Below_44000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Joint_Just_Below_44000:
  # Conjunta: 43.999,99 < 44.000,00 → coeficiente 1; límite conjunto (47.000,00) cumplido.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Joint_At_44000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Joint_At_44000:
  # Suelo exacto del art. 4.Cinco.1.b: 100 × (1 − 0/3.000) = 100 % → coeficiente 1,00 → 100,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.electric_vehicle_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Joint_At_47000:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Joint_At_47000:
  # Techo conjunto exacto: límite cumplido (no es «superior a 47.000») con coeficiente
  # 100 × (1 − 3.000/3.000) = 0 → 0,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Joint_At_47000_Plus_Cent:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Joint_At_47000_Plus_Cent:
  # 47.000,01 supera el techo conjunto de la letra y): no hay deducción → 0,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.electric_vehicle_deduction = $0.00
```

### 5.F El coeficiente sobre el importe (ADR 005 §12)

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Half_At_28500:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Half_At_28500:
  # Suma 28.500,00 en individual: 100 × (1 − 1.500/3.000) = 50 % → coeficiente 0,5.
  # 0,10 × 1.000,00 × 0,5 = 50,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.electric_vehicle_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Half_Cap_Binds:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Half_Cap_Binds:
  # El coeficiente minora el importe ya topado: 0,10 × 1.540,00 × 0,5 = 77,00.
  definition result.vehicle_amount equals $3,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.electric_vehicle_deduction = $77.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Quarter:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Quarter:
  # 100 × (1 − 2.250/3.000) = 25 % sobre 28.250,00 → 0,10 × 1.000,00 × 0,25 = 25,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.25
  assertion result.electric_vehicle_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Negative:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Negative:
  # Coeficiente fuera de dominio por abajo: -0,2. No se acota el coeficiente (ADR 003 §4.4: el dato
  # fuera de dominio no se enmascara); lo que acota es la deducción, que nunca es negativa
  # (ADR 003 §4.1, regla de las deducciones en cuota): 0,10 × 1.000,00 × (-0,2) = -20,00 → 0,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.2
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Above_One:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Coefficient_Above_One:
  # Coeficiente fuera de dominio por arriba (1,5): el art. 4.Cinco.1 solo lo produce en (0, 1] —con
  # suma en (27.000, 30.000] la fórmula 100 × (1 − d/3.000) no pasa del 100 %—, así que 1,5 es un dato
  # del llamador que el texto no contempla y el `scope` no corrige (ADR 003 §4.4: «las precondiciones
  # son del llamador y se documentan, no se enmascaran»). Se aplica, por tanto, la fórmula del §2 tal
  # cual, con el único suelo del §4.1: 0,10 × min(1.000,00; 1.540,00) × 1,5 = 150,00.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.5
  assertion result.electric_vehicle_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Coefficient_0_333:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Coefficient_0_333:
  # Suma 29.001,00 en individual: 100 × (1 − 2.001/3.000) = 33,3 % → coeficiente 0,333.
  # 0,10 × 1.000,00 × 0,333 = 33,30.
  definition result.vehicle_amount equals $1,000.00
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.333
  assertion result.electric_vehicle_deduction = $33.30
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoY_Coefficient_0_333_On_1111_11:
  output result scope Valencia_electric_vehicle_deduction.ValenciaElectricVehicleDeduction

scope Test_Oracle_Valencia_Art4UnoY_Coefficient_0_333_On_1111_11:
  # Cadena en decimal con un solo redondeo (ADR 003 §3.d.1): 0,10 × 1.111,11 = 111,111;
  # 111,111 × 0,333 = 36,999963 → 37,00.
  definition result.vehicle_amount equals $1,111.11
  definition result.maximum_subsidised_amount equals $1,400.00
  definition result.public_subsidy_amount equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.333
  assertion result.electric_vehicle_deduction = $37.00
```

## 6. Dudas que este fichero abre (van al cierre JSON, no se corrigen aquí)

1. **El 10 % del párrafo segundo.** Se lee como incremento del importe de la Orden 5/2020
   (`1,10 × maximum_subsidised_amount`), por la concordancia masculina de «incrementado» y «del que». Si
   la implementación u otra lectura de la spec lo omitieran, el techo sería `$140.00` en vez de
   `$154.00`: los casos §5.C y §5.D son los que lo detectan.
2. **Orden de la exclusión.** Se resta la parte subvencionada **de la base máxima** (¶2), no de las
   cantidades destinadas (¶1). Ambas lecturas coinciden mientras el tope no ata y difieren cuando ata
   (`Subsidy_400`: 114,00 frente a 0,10 × min(3.000,00 − 400,00; 1.540,00) = 154,00).
3. **El vehículo único del párrafo tercero** no tiene campo en la `catala-metadata` congelada: el límite
   es por contribuyente y período, y el `scope` solo recibe un importe. Queda como contrato del llamador
   (ADR 003 §4.2); si el Planner quisiera que el fragmento lo rechazara, haría falta un campo de
   adquisiciones y una recongelación.
4. **Coeficiente fuera de `(0, 1]`.** El art. 4.Cinco.1 no puede producirlo: con la suma en
   `(27.000, 30.000]` la fórmula `100 × (1 − d/3.000)` da entre 0 y 100 %. Es, por tanto, un dato del
   llamador fuera de dominio, y ADR 003 §4.4 manda documentarlo y no corregirlo; el único recorte es el
   suelo `$0.00` de la deducción (§4.1). Los dos casos aseveran eso: `Above_One` da
   `0,10 × 1.000,00 × 1,5 = 150,00` y `Negative` cae en el suelo `0,00`. Lo que **no** se hace es acotar
   el coeficiente en `[0, 1]` —ADR 003 §3.e.2 fija la unidad del tipo, no su dominio—: si el Planner
   quisiera que el fragmento rechazara esos datos, haría falta un `optional`/precondición explícita y una
   recongelación.
5. **`public_subsidy_amount` negativo.** No hay convención declarada; este fichero **no** lo prueba
   porque el texto no lo contempla y la respuesta no es deducible («parte financiada con subvenciones»
   no puede ser negativa). El suelo de la base, en cambio, sí se prueba con `maximum_subsidised_amount`
   negativo, que sí es aritmética forzada.
6. **ADR 005 §12 clasifica la letra y) entre las de cuantía fija** («a, b, c, d, g, h, k, l, v, w, y,
   ab»), y el BOE la define como porcentaje del 10 % con base acotada. El resultado no cambia —el
   coeficiente multiplica el importe en las dos lecturas, porque `0,10 × min(·; ·) × c` y
   `min(0,10 × · × c; 0,10 × · × c)` son el mismo número—, pero la clasificación del ADR no describe la
   letra y).
