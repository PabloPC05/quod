> Using Valencia_household_employee_deduction

# Tests (Oracle) — W2-CV-08 Deducción por contratar personal del Sistema Especial de Empleados del Hogar (art. 4.Uno.i)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación no reproducen el BOE, y se escala con el cierre JSON del ticket sin
tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra i)** (líneas 388-406),
con los apartados **Cuatro** (línea 812) y **Cinco** (línea 816) como preceptos de la minoración por
renta. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`c5c1efae1fd9a47b286c375778999905d1d9e77bff0c54cb272251adcb4f68c3`.

## 0. Texto de partida (cita literal)

**i)** «Por contratar de manera indefinida a personas afiliadas en el Sistema Especial de Empleados de
Hogar del Régimen General de la Seguridad Social para el cuidado de personas: el 50 % de las cuotas
satisfechas por las cotizaciones efectuadas durante el periodo impositivo por los meses en cuyo
último día se cumplan los siguientes requisitos:

a) Que el contribuyente tenga a su cargo a:

– una o varias personas de edad menor de 5 años nacidas, adoptadas o acogidas que cumplan los
requisitos de convivencia y renta que den derecho a la aplicación del mínimo por descendentes
establecido en la normativa estatal reguladora del impuesto;

– una o varias personas ascendentes en línea directa, por consanguinidad, afinidad o adopción,
mayores de 75 años, o de 65 años si tienen una discapacidad igual o superior al 65 %, o un grado de
discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 % y cumplan
los requisitos de convivencia y renta que den derecho a la aplicación del mínimo por ascendientes
establecido en la normativa estatal reguladora del impuesto.

b) Que los contribuyentes desarrollen actividades por cuenta propia o ajena por las cuales perciban
rendimientos del trabajo o de actividades económicas.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá
ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

El límite de la deducción será de 660 euros en caso de que el contribuyente tenga a su cargo un
menor, y de 1.100 euros en el supuesto de que sean dos menores o más o se trate de familias
monoparentales, de acuerdo con lo que establece el Decreto 19/2018, de 9 de marzo, del Consell, por el
que se regula el reconocimiento de la condición de familia monoparental en la Comunitat Valenciana.

Cuando el contribuyente tenga a su cargo un ascendiente el límite será de 330 euros, aumentando a 550
euros en el supuesto de que sean dos o más.

Cuando dos contribuyentes tengan derecho a la aplicación de esta deducción, su límite se prorrateará
entre ellos por partes iguales.

Esta deducción resultará incompatible con las establecidas en las letras e, f y h de este apartado.»

**Cuatro, párrafo primero** (el que la letra i) invoca en su párrafo sexto), parte dispositiva: «la
suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a los
30.000 euros, en tributación individual, o a 47.000 euros, en tributación conjunta».

**Cinco.1**, primera parte: «los importes y límites de deducción se aplicarán a los contribuyentes
cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000
euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta»; segunda parte:
entre 27.000 y 30.000 euros (44.000 y 47.000 en conjunta) «los importes y límites de deducción serán»
el resultado de multiplicar «el importe o límite de deducción por un porcentaje obtenido de la
aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la
diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000)».

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| i), párrafo primero | «el 50 % de las cuotas satisfechas … por los meses en cuyo último día se cumplan los requisitos» | `household_employee_contributions` | cuotas de los meses que cumplen, ya sumadas por el llamador; el 50 % es el tipo, no un techo |
| i).a), guion 1.º | «una o varias personas de edad menor de 5 años» | `dependent_minors_under_five` | recuento; la edad se comprueba el último día de cada mes («menor de 5 años» = `completed_age < 5`, ADR 002 y ADR 003 §1.3) |
| i).a), guion 2.º | «una o varias personas ascendentes … mayores de 75 años, o de 65 años si tienen una discapacidad …» | `dependent_ascendants` | recuento; «mayores de 75» = `completed_age >= 75` (ADR 002) |
| i), párrafo cuarto | «660 euros en caso de que … un menor, y de 1.100 euros … dos menores o más o … familias monoparentales» | `dependent_minors_under_five`, `single_parent_family` | tramo de descendientes: 0 / 660 / 1.100 |
| i), párrafo quinto | «con un ascendiente el límite será de 330 euros, aumentando a 550 euros … dos o más» | `dependent_ascendants` | tramo de ascendientes: 0 / 330 / 550 |
| i), párrafo sexto | «la suma de la base liquidable general y de la base liquidable del ahorro … no deberá ser superior a los límites» del art. 4.Cuatro, con la minoración del art. 4.Cinco | `general_income_limit_met` | booleano ya resuelto por W2-CV-03 (`consumes` del backlog) |
| i).b) | «actividades por cuenta propia o ajena por las cuales perciban rendimientos del trabajo o de actividades económicas» | `taxpayer_works_for_third_parties` | requisito de hecho; si no se cumple no hay deducción |
| i), párrafo sexto | art. 4.Cinco: el coeficiente multiplica «el importe **o límite** de deducción» | `deduction_amount_coefficient` | minora el **límite**, no el resultado (ADR 005 §12) |
| i), párrafo séptimo | «Cuando dos contribuyentes tengan derecho … su límite se prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` | divide el **límite**; precondición `>= 1` (ADR 005 §13) |

La deducción es una minoración de la cuota íntegra autonómica (art. 3 de la Ley 13/1997) y nunca
puede ser negativa (ADR 003 §4.1, regla de las deducciones en cuota).

## 2. Fórmula que se contrasta, con el cálculo a la vista

Escrita como la describe el texto, sin mirar la implementación:

```
tramo_descendientes = 1.100 si (menores >= 2  o  familia_monoparental)
                      660   si menores == 1
                      0     en otro caso
tramo_ascendientes  = 550   si ascendientes >= 2
                      330   si ascendientes == 1
                      0     en otro caso
límite              = (tramo_descendientes + tramo_ascendientes) × coeficiente ÷ contribuyentes
resultado           = min(50 % × cotizaciones ; límite)   ← un solo redondeo a céntimos
```

Las dos decisiones que el fichero discrimina y que no son obvias:

1. **La minoración del art. 4.Cinco se aplica al límite, no al resultado** (ADR 005 §12). El caso que
   lo separa es `Coefficient_Half_Limit_Binding`: con coeficiente 0,5, dos menores y 1.200,00 euros de
   cotizaciones, la lectura correcta da 550,00 (el límite baja a 550 y las cotizaciones ya lo superan)
   y la lectura «minera el resultado» daría 300,00 (min(600, 1.100) × 0,5).
2. **Los dos tramos se suman, no se toma el mayor** (ADR 005 §13, con el ejemplo del Manual de Renta
   2025: «Límite máximo: 1.430 euros (1.100 por los dos hijos + 330 por ascendiente…)»). El caso que
   lo separa es `Sum_Not_The_Greater_Tramo`: un menor (660) y dos ascendientes (550) dan 1.210,00, y
   la lectura «el mayor» daría 660,00.

## 3. Cuentas a mano

### 3.1 El 50 % de las cotizaciones y su único redondeo

Las cotizaciones son un importe en euros con dos decimales, así que la mitad tiene como mucho **tres**
decimales y el único punto de redondeo posible es la **mitad exacta de céntimo** (0,005 y 0,015), que
`money` resuelve alejándose de cero (ADR 003 §3.d.1 y §3.e). No hay, por tanto, caso de «por debajo de
la mitad» en esta magnitud: `x / 2` termina en 0 o en 5.

| Cotizaciones | 50 % exacto | `money` esperado | Caso |
| ---: | ---: | ---: | :--- |
| $0,01 | 0,005 (mitad exacta) | $0.01 | `Contributions_One_Cent_Half_Cent_Up` |
| $0,02 | 0,01 | $0.01 | `Contributions_Two_Cents` |
| $10,01 | 5,005 (mitad exacta) | $5.01 | `Contributions_Ten_One_Half_Cent_Up` |
| $10,03 | 5,015 (mitad exacta) | $5.02 | `Contributions_Ten_Three_Half_Cent_Up` |
| $100,00 | 50,00 | $50.00 | `Contributions_Hundred_Half` |
| $2.541,42 | 1.270,71 | $1,270.71 | `Sum_Manual_Control_1270_71` (caso de control de ADR 005 §13) |

### 3.2 Fronteras de cada tramo: `0`, `u - 0,01`, `u`, `u + 0,01`

El tramo es un **techo**: por debajo del techo manda el 50 % de las cotizaciones, en el techo coinciden
las dos ramas y por encima se pierde el exceso. Se prueban las cuatro posiciones de cada techo y del
cero.

| Techo en juego (`u`) | `0` | `u - 0,01` | `u` | `u + 0,01` |
| ---: | ---: | ---: | ---: | ---: |
| 660 (un menor) | cotiz. $0.00 → $0.00 | cotiz. $1.319,98 → $659.99 | cotiz. $1.320,00 → $660.00 | cotiz. $1.320,02 → $660.00 (0,01 perdido) |
| 1.100 (dos menores o monoparental) | cotiz. $0.00 → $0.00 | cotiz. $2.199,98 → $1,099.99 | cotiz. $2.200,00 → $1,100.00 | cotiz. $2.200,02 → $1,100.00 (0,01 perdido) |
| 330 (un ascendiente) | cotiz. $0.00 → $0.00 | cotiz. $659,98 → $329.99 | cotiz. $660,00 → $330.00 | cotiz. $660,02 → $330.00 (0,01 perdido) |
| 550 (dos ascendientes o más) | — | cotiz. $1.099,98 → $549.99 | cotiz. $1.100,00 → $550.00 | cotiz. $1.100,02 → $550.00 (0,01 perdido) |
| 1.430 (dos menores + un ascendiente) | — | cotiz. $2.859,98 → $1.429.99 | cotiz. $2.860,00 → $1.430.00 | cotiz. $2.860,02 → $1.430.00 (0,01 perdido) |

Los umbrales de 5, 65 y 75 **años** no son importes del `scope`: la edad se aplica al contar los
dependientes (último día de cada mes, art. 4.Uno.i) párrafo primero), de modo que su evidencia es el
recuento (`0`, `1`, `2`, `3`), que sí está en la tabla anterior y en `Descendants_Three_Minors_Stay_At_1100`
y `Ascendants_Three_Stay_At_550`. El 50 % se prueba en su valor exacto (§3.1).

### 3.3 Coeficiente del art. 4.Cinco sobre el límite

| Casos | Tramo | Coeficiente | Contribuyentes | Límite | 50 % cotiz. | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Coefficient_Zero_Anulls_The_Limit` | 1.100 | 0,0 | 1 | 0,00 | 1.100,00 | **$0.00** |
| `Coefficient_Half_Limit_Not_Binding` | 1.100 | 0,5 | 1 | 550,00 | 350,00 | **$350.00** |
| `Coefficient_Half_Limit_Binding` | 1.100 | 0,5 | 1 | 550,00 | 600,00 | **$550.00** |
| `Coefficient_Quarter_One_Ascendant` | 330 | 0,25 | 1 | 82,50 | 250,00 | **$82.50** |
| `Coefficient_03333_Single_Rounding` | 330 | 0,3333 | 2 | 330 × 0,3333 = 109,989 ÷ 2 = 54,9945 | 250,00 | **$54.99** |

El último caso es el que fija el **redondeo único** (ADR 003 §3.d.1): arrastrar 109,989 a céntimos
antes de dividir da 109,99 ÷ 2 = 54,995 → 55,00, y el esperado es 54,99, que es el cociente exacto
redondeado una sola vez. 0,3333 es un coeficiente posible del art. 4.Cinco (33,33 %, dos decimales de
porcentaje, ADR 003 §3.e.2).

### 3.4 Prorrateo del párrafo séptimo

| Caso | Tramo | Contribuyentes | Límite prorrateado | 50 % cotiz. | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Sharing_Two_Halves_The_Limit` | 1.100 | 2 | 550,00 | 550,00 | **$550.00** |
| `Sharing_Two_Limit_Not_Result` | 1.100 | 2 | 550,00 | 650,00 | **$550.00** |
| `Sharing_Two_Two_Ascendants` | 550 | 2 | 275,00 | 300,00 | **$275.00** |
| `Sharing_Zero_No_Prorate` | 660 | 0 | 660,00 (convención) | 660,00 | **$660.00** |

`Sharing_Two_Limit_Not_Result` separa el prorrateo **del límite** del prorrateo del resultado: repartir
al final daría min(650, 1.100) ÷ 2 = 325,00.

## 4. Clases de entrada declaradas

### 4.1 `negative_money`

Las cotizaciones son una cantidad satisfecha; un importe negativo no existe en el art. 4.Uno.i) y el
50 % de un negativo sería una minoración negativa de la cuota, que el art. 3 no permite: la salida se
acota en `$0` (ADR 003 §4.1, regla de las deducciones en cuota). `Negative_Contributions_Floor_At_Zero`
usa el literal `-$500.00` y espera `$0`; sin el suelo daría `-$250.00`.

### 4.2 `zero_divisor`

El único divisor del `scope` es `taxpayers_sharing_deduction`, que el Planner declara precondición
`>= 1`: «un reparto por cero contribuyentes no existe en la ley». `Sharing_Zero_No_Prorate` pasa `0` y
espera el límite **sin repartir** (660,00), que es la lectura coherente con «con un solo empleador vale
1» (ADR 005 §13) y con la convención ya fijada en W2-GA-05 y W2-M-17: un divisor nulo no reparte, no
anula. Queda como duda en el cierre JSON porque la ley no regula el supuesto.

### 4.3 `empty_and_singleton_list` y `boundary_dates`: no aplican

La `catala-metadata` congelada **no tiene ninguna entrada de tipo lista ni de tipo fecha, duración o
período**: sus ocho entradas son cuatro importes/recuentos de euros y de personas, dos booleanos, un
`decimal` y un entero. El ticket no declara esas dos clases. En su lugar se prueban los extremos de los
dos enteros: `0`, `1`, `2` y `3` en los dos recuentos, y `0`, `1` y `2` en el divisor.

## 5. Escala autonómica y cadena de excepciones

- **Escala autonómica:** el art. 4.Uno.i) **no aplica escala alguna**. La escala del art. 2 de la Ley
  13/1997 es el ticket W2-CV-01 y la deducción se resta de la cuota íntegra autonómica ya calculada;
  aquí no hay tramo de escala, ni columna «cuota íntegra» que contrastar, ni límite que pertenezca al
  tramo inferior (ADR 003 §1.2 no tiene objeto en este `scope`).
- **Cadena de excepciones:** el texto hace prevalecer dos requisitos sobre la cuantía —i).b) (trabajar
  por cuenta propia o ajena) y el párrafo sexto (límite de base liquidable del art. 4.Cuatro con la
  minoración del 4.Cinco)— y ambos devuelven `$0`. Los tres escenarios `Exception_*` fijan el `$0` de
  cada uno por separado y, sobre todo, `Exception_Both_Chained_No_Conflict` los pone a la vez: si el
  módulo modela las dos excepciones como hermanas del mismo `label` en vez de encadenarlas, el caso
  levanta `Conflict` (`AGENTS.md` §1.2 y ADR 003 §4.3) en lugar de devolver `$0`.
- **Lo que este fichero no puede probar:** el requisito de hecho del contrato indefinido y de la
  afiliación al Sistema Especial («Por contratar de manera indefinida a personas afiliadas…») y la
  incompatibilidad con las letras e), f) y h) no tienen entrada en la spec congelada: son del llamador
  (ADR 003 §4.2 y ADR 004 §2). Se documentan en el cierre JSON, no se prueban aquí.

## 6. Escenarios

### 6.1 Tramo de descendientes — 660 euros con un menor

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_Zero_Point_One_Minor:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_Zero_Point_One_Minor:
  # Punto 0 de la magnitud: sin cuotas satisfechas no hay 50 % que deducir (0,50 × 0,00 = 0,00).
  definition result.household_employee_contributions equals $0.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_One_Minor_Below_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_One_Minor_Below_By_One_Cent:
  # u - 0,01 del techo de 660: 50 % de 1.319,98 = 659,99 < 660,00 → manda el 50 % de las cuotas.
  definition result.household_employee_contributions equals $1,319.98
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $659.99
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_One_Minor_Exact_660:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_One_Minor_Exact_660:
  # u exacta: 50 % de 1.320,00 = 660,00, que es justo el límite del párrafo cuarto con un menor. Los
  # dos lados de la comparación coinciden.
  definition result.household_employee_contributions equals $1,320.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $660.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_One_Minor_Above_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_One_Minor_Above_By_One_Cent:
  # u + 0,01: 50 % de 1.320,02 = 660,01 y el centavo de exceso se pierde con el límite de 660,00.
  definition result.household_employee_contributions equals $1,320.02
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $660.00
```

### 6.2 Tramo de descendientes — 1.100 euros con dos menores

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_Two_Minors_Below_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_Two_Minors_Below_By_One_Cent:
  # u - 0,01 del techo de 1.100: 50 % de 2.199,98 = 1.099,99.
  definition result.household_employee_contributions equals $2,199.98
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,099.99
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_Two_Minors_Exact_1100:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_Two_Minors_Exact_1100:
  # u exacta: 50 % de 2.200,00 = 1.100,00 = límite «dos menores o más».
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_Two_Minors_Above_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_Two_Minors_Above_By_One_Cent:
  # u + 0,01: 50 % de 2.200,02 = 1.100,01 → tope de 1.100,00.
  definition result.household_employee_contributions equals $2,200.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_Two_Minors_Cap_Not_Per_Minor:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_Two_Minors_Cap_Not_Per_Minor:
  # «o se trate de familias monoparentales» y «dos menores o más» son un TRAMO de 1.100, no 660 por
  # cada menor: 50 % de 2.600,00 = 1.300,00 se topa en 1.100,00 (660 × 2 = 1.320,00 daría 1.300,00).
  definition result.household_employee_contributions equals $2,600.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_Three_Minors_Stay_At_1100:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_Three_Minors_Stay_At_1100:
  # «dos menores o más» no crece con el tercero: el límite sigue en 1.100,00.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 3
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Descendants_No_Dependants_Zero:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Descendants_No_Dependants_Zero:
  # Sin persona a cargo no se cumple el requisito a) del art. 4.Uno.i) y no hay deducción: el 50 % de
  # las cuotas no puede superar un límite nulo (0 + 0 euros de tramo).
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

### 6.3 Familias monoparentales

```catala
#[test]
declaration scope Test_Valencia_Household_Single_Parent_Family_One_Minor_1100:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Single_Parent_Family_One_Minor_1100:
  # «de 1.100 euros … o se trate de familias monoparentales»: con un solo menor, la familia
  # monoparental sube el tramo de 660 a 1.100. 50 % de 2.200,00 = 1.100,00.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Single_Parent_Family_Two_Minors_Not_Doubled:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Single_Parent_Family_Two_Minors_Not_Doubled:
  # Los dos supuestos del párrafo cuarto son alternativos y comparten el importe de 1.100: un
  # monoparental con dos menores no suma 660 + 1.100 ni 2.200.
  definition result.household_employee_contributions equals $2,600.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Single_Parent_Family_No_Dependants_Zero:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Single_Parent_Family_No_Dependants_Zero:
  # El requisito a) del art. 4.Uno.i) es presupuesto de la deducción, no solo del tramo: una familia
  # monoparental sin menor de 5 años ni ascendiente a cargo no deduce nada, por mucho que el párrafo
  # cuarto nombre a las familias monoparentales al fijar el techo.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Single_Parent_No_Minors_With_Ascendant_330:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Single_Parent_No_Minors_With_Ascendant_330:
  # Requisito a) cumplido por el ascendiente. El tramo de 1.100 euros de las familias
  # monoparentales pertenece al párrafo de los menores a cargo: sin menor de 5 años no hay tramo
  # de descendientes (ADR 005 §13 bis, cruce del Integrador). Límite 330,00; 50 % de 2.860,00 =
  # 1.430,00, topado en 330,00.
  definition result.household_employee_contributions equals $2,860.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Single_Parent_One_Minor_One_Ascendant_1430:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Single_Parent_One_Minor_One_Ascendant_1430:
  # 1.100 (monoparental con un menor) + 330 (un ascendiente) = 1.430,00, el «límite máximo» del
  # Manual de Renta 2025 citado en ADR 005 §13.
  definition result.household_employee_contributions equals $2,860.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals true
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,430.00
```

### 6.4 Tramo de ascendientes — 330 y 550 euros

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_Zero_Point_One_Ascendant:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_Zero_Point_One_Ascendant:
  # Punto 0 de la magnitud: sin cuotas no hay deducción aunque el ascendiente esté a cargo.
  definition result.household_employee_contributions equals $0.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_One_Below_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_One_Below_By_One_Cent:
  # u - 0,01 del techo de 330: 50 % de 659,98 = 329,99.
  definition result.household_employee_contributions equals $659.98
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $329.99
```

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_One_Exact_330:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_One_Exact_330:
  # u exacta: 50 % de 660,00 = 330,00 = «con un ascendiente el límite será de 330 euros».
  definition result.household_employee_contributions equals $660.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_One_Above_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_One_Above_By_One_Cent:
  # u + 0,01: 50 % de 660,02 = 330,01 → tope de 330,00.
  definition result.household_employee_contributions equals $660.02
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_Two_Below_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_Two_Below_By_One_Cent:
  # u - 0,01 del techo de 550: 50 % de 1.099,98 = 549,99.
  definition result.household_employee_contributions equals $1,099.98
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $549.99
```

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_Two_Exact_550:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_Two_Exact_550:
  # u exacta: 50 % de 1.100,00 = 550,00 = «aumentando a 550 euros … dos o más».
  definition result.household_employee_contributions equals $1,100.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_Two_Above_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_Two_Above_By_One_Cent:
  # u + 0,01: 50 % de 1.100,02 = 550,01 → tope de 550,00.
  definition result.household_employee_contributions equals $1,100.02
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Ascendants_Three_Stay_At_550:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Ascendants_Three_Stay_At_550:
  # «dos o más» no crece con el tercer ascendiente: 550,00.
  definition result.household_employee_contributions equals $1,100.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 3
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

### 6.5 Suma de los dos tramos (ADR 005 §13)

```catala
#[test]
declaration scope Test_Valencia_Household_Sum_Manual_Control_1270_71:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sum_Manual_Control_1270_71:
  # Caso de control obligatorio de ADR 005 §13 (Manual de Renta 2025): dos hijos y un ascendiente
  # dan un límite de 1.100 + 330 = 1.430,00; con 2.541,42 euros de cuotas el 50 % es 1.270,71, que
  # queda por debajo del límite y es la deducción.
  definition result.household_employee_contributions equals $2,541.42
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,270.71
```

```catala
#[test]
declaration scope Test_Valencia_Household_Sum_Below_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sum_Below_By_One_Cent:
  # u - 0,01 del límite sumado de 1.430: 50 % de 2.859,98 = 1.429,99.
  definition result.household_employee_contributions equals $2,859.98
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,429.99
```

```catala
#[test]
declaration scope Test_Valencia_Household_Sum_Exact_1430:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sum_Exact_1430:
  # u exacta: 50 % de 2.860,00 = 1.430,00, el «límite máximo» de 1.100 + 330.
  definition result.household_employee_contributions equals $2,860.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,430.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Sum_Above_By_One_Cent:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sum_Above_By_One_Cent:
  # u + 0,01: 50 % de 2.860,02 = 1.430,01 → tope de 1.430,00.
  definition result.household_employee_contributions equals $2,860.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,430.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Sum_Not_The_Greater_Tramo:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sum_Not_The_Greater_Tramo:
  # Un menor (660) y dos ascendientes (550) suman 1.210,00 y no se quedan en el mayor de los dos
  # tramos: 50 % de 2.500,00 = 1.250,00 > 1.210,00 → manda el límite.
  definition result.household_employee_contributions equals $2,500.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $1,210.00
```

### 6.6 Coeficiente del art. 4.Cinco, que minora el límite (ADR 005 §12)

```catala
#[test]
declaration scope Test_Valencia_Household_Coefficient_Zero_Anulls_The_Limit:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Coefficient_Zero_Anulls_The_Limit:
  # Coeficiente 0 (el art. 4.Cinco lo lleva a cero en el extremo superior de la escala de renta):
  # el límite se anula y no hay deducción por muchas cuotas que haya.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Coefficient_Half_Limit_Not_Binding:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Coefficient_Half_Limit_Not_Binding:
  # Coeficiente 0,5 con dos menores: límite 1.100 × 0,5 = 550,00. Las cuotas (50 % de 700,00 =
  # 350,00) están por debajo, así que manda el 50 %. Si el coeficiente minorara el resultado ya
  # minorado daría 175,00; si no minorara nada, 350,00 es el mismo número: el caso siguiente es el
  # que decide entre las dos lecturas.
  definition result.household_employee_contributions equals $700.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $350.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Coefficient_Half_Limit_Binding:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Coefficient_Half_Limit_Binding:
  # Coeficiente 0,5 con dos menores: límite 550,00 y 50 % de 1.200,00 = 600,00 > 550,00 → 550,00.
  # La lectura «min(600; 1.100) × 0,5 = 300,00» es el defecto que ADR 005 §12 prohíbe.
  definition result.household_employee_contributions equals $1,200.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Coefficient_Quarter_One_Ascendant:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Coefficient_Quarter_One_Ascendant:
  # Coeficiente 0,25 con un ascendiente: límite 330 × 0,25 = 82,50 exacto; 50 % de 500,00 = 250,00.
  definition result.household_employee_contributions equals $500.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.25
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $82.50
```

```catala
#[test]
declaration scope Test_Valencia_Household_Coefficient_03333_Single_Rounding:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Coefficient_03333_Single_Rounding:
  # Coeficiente 0,3333 (33,33 %, el porcentaje de dos decimales del art. 4.Cinco) con un
  # ascendiente y dos contribuyentes: 330 × 0,3333 = 109,989; ÷ 2 = 54,9945 → $54.99 con un solo
  # redondeo (ADR 003 §3.d.1). Redondear el límite antes de dividir daría 109,99 ÷ 2 = 54,995 →
  # $55.00, que es el doble redondeo que el ticket no admite.
  definition result.household_employee_contributions equals $500.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 1
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.3333
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_deduction = $54.99
```

### 6.7 Prorrateo del límite entre contribuyentes (ADR 005 §13)

```catala
#[test]
declaration scope Test_Valencia_Household_Sharing_Two_Halves_The_Limit:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sharing_Two_Halves_The_Limit:
  # «su límite se prorrateará entre ellos por partes iguales»: 1.100 ÷ 2 = 550,00, y las cuotas
  # (50 % de 1.100,00 = 550,00) coinciden con el límite prorrateado.
  definition result.household_employee_contributions equals $1,100.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Sharing_Two_Limit_Not_Result:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sharing_Two_Limit_Not_Result:
  # El texto prorratea el LÍMITE: 1.100 ÷ 2 = 550,00, y 50 % de 1.300,00 = 650,00 se topa en
  # 550,00. Repartir la deducción al final daría min(650; 1.100) ÷ 2 = 325,00.
  definition result.household_employee_contributions equals $1,300.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Sharing_Two_Two_Ascendants:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sharing_Two_Two_Ascendants:
  # 550 ÷ 2 = 275,00 de límite; 50 % de 600,00 = 300,00 → 275,00.
  definition result.household_employee_contributions equals $600.00
  definition result.dependent_minors_under_five equals 0
  definition result.dependent_ascendants equals 2
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.household_employee_deduction = $275.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Sharing_Zero_No_Prorate:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Sharing_Zero_No_Prorate:
  # Clase de entrada zero_divisor. El Planner declara el divisor como precondición `>= 1` y ADR 005
  # §13 fija que «con un solo empleador vale 1»: un 0 no reparte el límite, no lo anula ni divide
  # por cero. Límite 660,00; 50 % de 1.320,00 = 660,00.
  definition result.household_employee_contributions equals $1,320.00
  definition result.dependent_minors_under_five equals 1
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.household_employee_deduction = $660.00
```

### 6.8 El 50 % de las cuotas y el redondeo de la mitad de céntimo

```catala
#[test]
declaration scope Test_Valencia_Household_Contributions_Hundred_Half:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Contributions_Hundred_Half:
  # Identidad del tipo: el 50 % de 100,00 es 50,00 (con el 60 % serían 60,00 y la deducción no
  # existiría como tal: el texto no fija otro porcentaje).
  definition result.household_employee_contributions equals $100.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Contributions_One_Cent_Half_Cent_Up:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Contributions_One_Cent_Half_Cent_Up:
  # 50 % de 0,01 = 0,005: mitad exacta de céntimo, que se redondea alejándose de cero → $0.01
  # (ADR 003 §3.d.1 y §3.e).
  definition result.household_employee_contributions equals $0.01
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Valencia_Household_Contributions_Two_Cents:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Contributions_Two_Cents:
  # 50 % de 0,02 = 0,01 exacto: no hay fracción que redondear.
  definition result.household_employee_contributions equals $0.02
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Valencia_Household_Contributions_Ten_One_Half_Cent_Up:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Contributions_Ten_One_Half_Cent_Up:
  # 50 % de 10,01 = 5,005 → $5.01 (mitad exacta al alza; truncar daría $5.00).
  definition result.household_employee_contributions equals $10.01
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $5.01
```

```catala
#[test]
declaration scope Test_Valencia_Household_Contributions_Ten_Three_Half_Cent_Up:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Contributions_Ten_Three_Half_Cent_Up:
  # 50 % de 10,03 = 5,015 → $5.02 (mitad exacta al alza; truncar daría $5.01).
  definition result.household_employee_contributions equals $10.03
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $5.02
```

### 6.9 Cadena de excepciones

```catala
#[test]
declaration scope Test_Valencia_Household_Exception_Not_Working_For_Third_Parties:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Exception_Not_Working_For_Third_Parties:
  # Requisito b) del art. 4.Uno.i): sin actividades por cuenta propia o ajena con rendimientos del
  # trabajo o de actividades económicas no hay deducción, por mucho tramo que tenga a su cargo.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Exception_Income_Limit_Not_Met:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Exception_Income_Limit_Not_Met:
  # Párrafo sexto del art. 4.Uno.i) con los arts. 4.Cuatro y 4.Cinco: por encima del umbral de base
  # liquidable (o con el coeficiente a cero) no hay deducción. El dato lo resuelve W2-CV-03.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Valencia_Household_Exception_Both_Chained_No_Conflict:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Exception_Both_Chained_No_Conflict:
  # Las dos excepciones a la vez. Si se modelan como hermanas del mismo `label` en lugar de
  # encadenarlas, este caso levanta `Conflict` en vez de devolver $0 (AGENTS.md §1.2 y ADR 003 §4.3):
  # el texto hace prevalecer las dos sobre la cuantía y ninguna sobre la otra.
  definition result.household_employee_contributions equals $2,200.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals false
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

### 6.10 Clase `negative_money`

```catala
#[test]
declaration scope Test_Valencia_Household_Negative_Contributions_Floor_At_Zero:
  output result scope Valencia_household_employee_deduction.ValenciaHouseholdEmployeeDeduction
scope Test_Valencia_Household_Negative_Contributions_Floor_At_Zero:
  # Importe negativo literal: 50 % de −500,00 = −250,00. Una deducción es una minoración de la cuota
  # íntegra autonómica y no puede aumentarla: suelo en $0 (ADR 003 §4.1). Sin el suelo, −$250.00.
  definition result.household_employee_contributions equals -$500.00
  definition result.dependent_minors_under_five equals 2
  definition result.dependent_ascendants equals 0
  definition result.single_parent_family equals false
  definition result.taxpayer_works_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.household_employee_deduction = $0.00
```

## 7. Resumen de cobertura

| Elemento exigido por el ticket | Escenarios |
| :--- | :--- |
| Frontera `0` de la magnitud | `Descendants_Zero_Point_One_Minor` y `Ascendants_Zero_Point_One_Ascendant` (sin cuotas), `Coefficient_Zero_Anulls_The_Limit` (coeficiente a cero) |
| 660,00 (`u - 0,01`, `u`, `u + 0,01`) | `Descendants_One_Minor_Below_By_One_Cent`, `…_Exact_660`, `…_Above_By_One_Cent` |
| 1.100,00 (`u - 0,01`, `u`, `u + 0,01`) | `Descendants_Two_Minors_Below_By_One_Cent`, `…_Exact_1100`, `…_Above_By_One_Cent` |
| 330,00 (`u - 0,01`, `u`, `u + 0,01`) | `Ascendants_One_Below_By_One_Cent`, `…_Exact_330`, `…_Above_By_One_Cent` |
| 550,00 (`u - 0,01`, `u`, `u + 0,01`) | `Ascendants_Two_Below_By_One_Cent`, `…_Exact_550`, `…_Above_By_One_Cent` |
| Suma 1.430,00 (`u - 0,01`, `u`, `u + 0,01`) y caso de control 1.270,71 | `Sum_Below_By_One_Cent`, `Sum_Exact_1430`, `Sum_Above_By_One_Cent`, `Sum_Manual_Control_1270_71` |
| 50 % exacto | `Contributions_Hundred_Half` y los cuatro casos de mitad de céntimo |
| 5 / 65 / 75 años | recuentos `0`, `1`, `2`, `3` (la edad se aplica al contar; §3.2) |
| `negative_money` | `Negative_Contributions_Floor_At_Zero` |
| `zero_divisor` | `Sharing_Zero_No_Prorate` |
| Escala autonómica | no aplica: el art. 4.Uno.i) no usa escala (§5) |
| Cadena de excepciones | los tres `Exception_*` y `Negative_Contributions_Floor_At_Zero` |
