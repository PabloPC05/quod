> Using Galicia_heritage_and_village_deductions

# Tests (Oracle) — W2-GA-11 Deducción por rehabilitación en centros históricos y por viviendas en aldeas modelo

Oracle ciego: todos los valores esperados de este fichero están deducidos a mano del texto fijado de
la Comunidad Autónoma de Galicia (`sources/ccaa/2026/galicia/BOE-A-2011-18161.md`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`), sin ejecutar el módulo. No se ha leído el código del
Coder ni sus tests. La spec que se prueba es la `catala-metadata` congelada por el Planner (huella
`c5136097953c856d2d31b262b5aabdb0df27ae99487e077a8bb786d9bce3f973`).

## Texto de partida (cita literal)

Art. 5.Catorce, párrafo primero (`BOE-A-2011-18161.md:519`): «Los contribuyentes podrán deducir de
la cuota íntegra autonómica el 15 % de las cantidades invertidas en el ejercicio en la rehabilitación
de inmuebles situados en los centros históricos que mediante orden se determinen, con un límite de
9.000 euros».

Art. 5.Catorce, letras a) y b) (`:523-525`):

- a) «Que dispongan de los permisos y autorizaciones administrativas correspondientes».
- b) «Que tengan por objeto principal la reconstrucción del inmueble mediante la consolidación y el
  tratamiento de las estructuras, fachadas o cubiertas y otras obras análogas, siempre que el coste
  global de las operaciones de rehabilitación exceda del 25 % ciento del precio de adquisición, si se
  efectuó esta durante los dos años inmediatamente anteriores al comienzo de las obras de
  rehabilitación, o, en otro caso, del valor de mercado que tenga el inmueble en el momento de dicho
  inicio».

Art. 5.Veinte.1 (`:605-615`):

- «Los contribuyentes podrán deducir en la cuota íntegra autonómica el 15 % de las cantidades
  satisfechas en el ejercicio para la adquisición o rehabilitación de viviendas, siempre que: a) Las
  viviendas se sitúen en terrenos que se integren en proyectos de aldeas modelo […]; b) Las viviendas
  estén destinadas a residencia de los contribuyentes que las adquieran o rehabiliten, ya sea con
  carácter habitual o esporádico».
- «La base de esta deducción no podrá exceder de 9.000 euros anuales para el caso de construcciones
  destinadas a constituir la vivienda habitual de los contribuyentes. En otro caso, la base de la
  deducción no podrá exceder de 4.500 euros anuales».

Art. 5.Veinte.2 (`:617-621`) reproduce los requisitos de las letras a) y b) del art. 5.Catorce para
las obras de rehabilitación (permisos y coste global superior al 25 % del precio de adquisición o del
valor de mercado).

## Las dos magnitudes de 9.000 euros no son la misma

El artículo usa dos redacciones distintas para el mismo importe y hay que respetarlas:

- **Art. 5.Catorce: el tope de 9.000 euros es de la deducción.** El verbo es «deducir […] el 15 % de
  las cantidades invertidas […] **con un límite de 9.000 euros**»: el límite se predica del importe
  deducido, no de la base. El Manual práctico de Renta 2025 de la AEAT (Parte 2, Deducciones
  autonómicas, Galicia, «Por rehabilitación de bienes inmuebles situados en centros históricos»)
  lo dice con esas palabras: «El límite máximo de la deducción es de 9.000 euros». En consecuencia la
  fórmula es `min(0,15 × B, 9.000,00)` y **ninguna base se recorta**: una base de 20.000,00 euros da
  3.000,00 euros de deducción, y no 1.350,00.
- **Art. 5.Veinte: el tope de 9.000 euros es de la base**, porque el texto cambia de sujeto: «**La
  base de esta deducción** no podrá exceder de 9.000 euros anuales». El Manual de la AEAT (misma
  Parte 2, «Por adquisición y rehabilitación de viviendas en los proyectos de aldeas modelo»)
  reproduce la misma frase. La fórmula es `0,15 × min(B, 9.000,00 o 4.500,00)`.

La asimetría no es una licencia de este fichero: es la que el Planner dejó congelada, que declara
`internal maximum_deduction_base` **solo** en `GaliciaModelVillageHousingDeduction` y ninguno en
`GaliciaHistoricCentreRehabilitationDeduction`, y la que el backlog registra en
`threshold_articles["$9,000.00"]` («límite de la deducción y […] base máxima de la vivienda
habitual»). Las dos lecturas se prueban de forma discriminante en cada scope, porque confundirlas es
el error de moldeado más probable de este ticket.

## Fronteras de los umbrales del backlog

`boundary_thresholds` declara `$9,000.00`, `$4,500.00`, `25 %` y `dos años`.

| Umbral | Naturaleza | Frontera en la entrada | u − 0,01 | u | u + 0,01 |
| ---: | :--- | :--- | :--- | :--- | :--- |
| $9,000.00 (5.Catorce) | tope de la **deducción** | B tal que 0,15 × B = 9.000,00 → **B = 60.000,00** | B = 59.999,99 → 8.999,9985 → $9,000.00 | B = 60.000,00 → 9.000,00 exacto → $9,000.00 | B = 60.000,01 → 9.000,0015 → $9,000.00 |
| $9,000.00 (5.Veinte, vivienda habitual) | tope de la **base** | B = 9.000,00 | B = 8.999,99 → 1.349,9985 → $1,350.00 | B = 9.000,00 → $1,350.00 | B = 9.000,01 → base 9.000,00 → $1,350.00 |
| $4,500.00 (5.Veinte, otro caso) | tope de la **base** | B = 4.500,00 | B = 4.499,99 → 674,9985 → $675.00 | B = 4.500,00 → $675.00 | B = 4.500,01 → base 4.500,00 → $675.00 |
| 25 % (5.Catorce.b y 5.Veinte.2.b) | requisito de cualificación | coste global > 25 % del precio (sin suelo) | ver «El 25 %» | ver «El 25 %» | ver «El 25 %» |
| dos años (5.Catorce.b) | plazo de referencia de la adquisición | adquisición ≥ inicio de obras − dos años | ver «Los dos años» | ver «Los dos años» | ver «Los dos años» |

En el tope del art. 5.Catorce la frontera en céntimos del **importe deducido** no es alcanzable con
una base en céntimos, porque 9.000 ÷ 0,15 = 60.000 es exacto pero el paso de un céntimo de deducción
exige 0,0666… de base: 60.000,01 ya produce 9.000,0015 → $9,000.00 con el tope mordiendo, y
60.000,07 produce 9.000,0105 → 9.000,01, que el tope vuelve a dejar en $9,000.00. Los tres casos se
prueban para que el recorte sea inequívoco.

## Redondeo

Un solo producto y una sola conversión a `money` (ADR 003 §3.c.1 y §3.d.1), redondeo al céntimo más
próximo con la mitad alejándose de cero. En el art. 5.Veinte la acotación de la base se hace en
`money` antes del producto, porque el importe acotado es él mismo un importe legal (ADR 003 §3.c.2).
Casos que discriminan: 0,15 × 3.333,33 = 499,9995 → $500.00 (sube), 0,15 × 10.000,01 = 1.500,0015 →
$1,500.00 (baja), 0,15 × 0,01 = 0,0015 → $0.00.

## Deducciones que nunca son negativas

ADR 003 §4.1, regla de las deducciones (Oleada 2): «toda deducción en cuota […] es una minoración y
su importe nunca es negativo». Un importe invertido o satisfecho negativo es un dato fuera de dominio
que la ley no regula y que el repositorio acota en `$0`. Los escenarios `*_Base_Negativa` lo fijan en
los dos scopes.

## Clases de entrada

`edge_classes` del ticket: `zero_divisor` (con `zero_divisor_fields` vacío). Se cubre en los dos
scopes con las bases a `$0.00`: la lista por defecto de `scripts/check_boundaries.py` reconoce el
nombre `…base` como divisor a blindar, y los cuatro escenarios `*_Base_Cero*` fijan que 0,00 de base
da 0,00 de deducción con y sin requisitos. **No hay ningún cociente en el contrato congelado**: el
15 % se multiplica, no divide, así que la clase se satisface por la evidencia exigida y no porque
exista un denominador que pueda valer cero.

`empty_and_singleton_list` y `boundary_dates` **no aplican**: el contrato congelado no declara
ninguna lista ni ninguna fecha, y no se inventan casos.

`negative_money` **no es clase declarada** por este ticket, y se incluye igualmente un importe
negativo literal en cada scope como sonda de robustez, con el resultado que fija el ADR 003 §4.1.

## Escala autonómica y columna «cuota íntegra»

Este ticket no toca ninguna escala autonómica: la `catala-metadata` congelada declara dos scopes de
deducción y ninguno de tramos. Los límites de la escala y la coherencia de la columna «cuota íntegra»
del cuadro del BOE pertenecen al ticket de la escala (W2-GA-01) y no se duplican aquí. La regla del
ADR 003 §1.2 que dice «el límite pertenece al tramo inferior» se aplica donde este fichero sí tiene
frontera: el importe exactamente igual a cada tope cabe entero, porque el texto dice «con un límite
de 9.000 euros» y «no podrá exceder de», ambos inclusivos, y solo «exceda del 25 %» es estricto.

## Cadena de excepciones

- Dentro del art. 5.Catorce, las letras a) y b) son **acumulativas** («las obras que cumplan los
  siguientes requisitos»), no alternativas: no hay prelación entre ellas y la spec las recibe como
  una sola condición (`requirements_met`), así que ningún caso espera `Conflict`.
- En el art. 5.Veinte, el «en otro caso» del párrafo de bases máximas **no es una excepción a la
  deducción** sino una segunda base máxima: la letra b) del número 1 admite expresamente el destino
  «con carácter habitual o esporádico», de modo que la vivienda no habitual sí deduce, con base
  máxima de 4.500,00. La frontera entre los dos tramos es el booleano
  `housing_is_habitual_residence`, no un importe; se prueba con la misma base de 6.000,00 en los dos
  lados (900,00 frente a 675,00).
- La incompatibilidad del último párrafo del art. 5.Veinte («resultará incompatible, para las mismas
  inversiones, con las previstas en los números trece y dieciocho») es una elección del llamador entre
  deducciones de números distintos, no una cadena de `label`/`exception` dentro de un scope: el
  módulo calcula su importe sin mirar a los otros y ningún caso de este fichero espera `Conflict`.

## El 25 % y los dos años: por qué no tienen escenario

Los dos umbrales viajan dentro del booleano `requirements_met` (nota congelada: «permisos y
autorizaciones y coste global de las operaciones superior al 25 % del precio de adquisición o del
valor de mercado»), y el contrato no recibe ni el coste global ni el precio de adquisición ni fechas.
El cálculo a mano queda documentado para que el Coder y la auditoría lo contrasten en el llamador:

- **25 %.** «Exceda del 25 %» es estricto (ADR 003 §1.2, regla 1: la cláusula que cierra el extremo
  decide). Con un precio de adquisición de 120.000,00 euros y un suelo de 40.000,00 (que se descuenta
  del precio, art. 5.Catorce.b, párrafo segundo), la referencia es 80.000,00 y su 25 % = 20.000,00:
  un coste global de **20.000,00 no habilita** la deducción y uno de **20.000,01 sí**. Los escenarios
  `*_Sin_Requisitos` fijan el efecto del lado que el contrato sí expone (0,00 de deducción) y los
  `*_Requisitos_Cumplidos` el del lado contrario; el céntimo del 25 % queda fuera del alcance del
  módulo, y así se registra en el cierre.
- **Dos años.** La adquisición cuenta si se efectuó «durante los dos años inmediatamente anteriores
  al comienzo de las obras»: con inicio de obras el 2026-03-15, una adquisición del 2024-03-15 está
  dentro (el día inicial se computa completo, ADR 003 §2.1) y una del 2024-03-14 queda fuera. Sin
  entradas de fecha en el contrato, la frontera no es representable; el llamador la resuelve.

## GaliciaHistoricCentreRehabilitationDeduction — art. 5.Catorce

`D = max(0, min(0,15 × B, 9.000,00))`, y `D = 0` si no se cumplen las letras a) y b).

| Caso | B | a) y b) | 0,15 × B | Tope 9.000,00 | Suelo 0 | Esperado |
| :--- | ---: | :---: | ---: | :---: | :---: | ---: |
| Base cero, con requisitos | $0.00 | sí | 0,00 | — | — | $0.00 |
| Base cero, sin requisitos | $0.00 | no | 0,00 | — | — | $0.00 |
| Base negativa | -$1,000.00 | sí | -150,00 | — | aplica | $0.00 |
| Un céntimo de base | $0.01 | sí | 0,0015 → 0,00 | — | — | $0.00 |
| Mil euros | $1,000.00 | sí | 150,00 | — | — | $150.00 |
| Mitad al alza | $3,333.33 | sí | 499,9995 → 500,00 | — | — | $500.00 |
| Céntimo de base al alza | $10,000.01 | sí | 1.500,0015 → 1.500,00 | — | — | $1,500.00 |
| Base igual al importe del límite | $9,000.00 | sí | 1.350,00 | no muerde | — | $1,350.00 |
| Sin requisitos | $20,000.00 | no | 3.000,00 | — | — | $0.00 |
| Base que supera 9.000 sin tocar el tope | $20,000.00 | sí | 3.000,00 | no muerde | — | $3,000.00 |
| u − 0,01 de la frontera | $59,999.00 | sí | 8.999,85 | no muerde | — | $8,999.85 |
| u − 0,01 (céntimos) | $59,999.99 | sí | 8.999,9985 → 9.000,00 | igual | — | $9,000.00 |
| u de la frontera | $60,000.00 | sí | 9.000,00 | igual | — | $9,000.00 |
| u + 0,01 de la frontera | $60,000.01 | sí | 9.000,0015 → 9.000,00 | muerde | — | $9,000.00 |
| Tope mordiendo tras redondeo | $60,000.07 | sí | 9.000,0105 → 9.000,01 | muerde | — | $9,000.00 |
| Tope muy superado | $100,000.00 | sí | 15.000,00 | muerde | — | $9,000.00 |

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Base_Cero_Requisitos_Cumplidos:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Base_Cero_Requisitos_Cumplidos:
  # Clase `zero_divisor`: la base de la deducción a $0 con los requisitos del art. 5.Catorce a) y b)
  # cumplidos da 0,00 (0,15 × 0,00 = 0,00).
  definition result.rehabilitation_deduction_base equals $0.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Base_Cero_Sin_Requisitos:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Base_Cero_Sin_Requisitos:
  # Clase `zero_divisor`: base $0 y requisitos incumplidos, 0,00 por los dos lados.
  definition result.rehabilitation_deduction_base equals $0.00
  definition result.requirements_met equals false
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Base_Negativa:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Base_Negativa:
  # Importe negativo literal: 0,15 × (−1.000,00) = −150,00, y una deducción en la cuota íntegra
  # autonómica nunca es negativa (ADR 003 §4.1, regla de las deducciones de la Oleada 2): el suelo
  # es $0.
  definition result.rehabilitation_deduction_base equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Base_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Base_Un_Centimo:
  # 0,15 × 0,01 = 0,0015, que redondeado al céntimo es 0,00: el punto inferior del umbral no genera
  # céntimo de deducción.
  definition result.rehabilitation_deduction_base equals $0.01
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Mil_Euros:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Mil_Euros:
  # 0,15 × 1.000,00 = 150,00, muy por debajo del límite de 9.000 euros del art. 5.Catorce.
  definition result.rehabilitation_deduction_base equals $1,000.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Redondeo_Mitad_Al_Alza:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Redondeo_Mitad_Al_Alza:
  # 0,15 × 3.333,33 = 499,9995: la mitad se aleja de cero y sube a 500,00 (ADR 003 §3.c.1 y §3.d.1).
  definition result.rehabilitation_deduction_base equals $3,333.33
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Centimo_De_Base_Al_Alza:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Centimo_De_Base_Al_Alza:
  # 0,15 × 10.000,01 = 1.500,0015 → 1.500,00: el céntimo de base no se convierte en céntimo de
  # deducción.
  definition result.rehabilitation_deduction_base equals $10,000.01
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Base_Igual_Al_Importe_Del_Limite:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Base_Igual_Al_Importe_Del_Limite:
  # El punto `u` del umbral leído sobre la base: 0,15 × 9.000,00 = 1.350,00.
  definition result.rehabilitation_deduction_base equals $9,000.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Sin_Requisitos:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Sin_Requisitos:
  # Sin los permisos o sin superar el 25 % del precio de adquisición (art. 5.Catorce a y b) las obras
  # no son rehabilitación y la deducción es 0,00 aunque haya 20.000,00 invertidos.
  definition result.rehabilitation_deduction_base equals $20,000.00
  definition result.requirements_met equals false
  assertion result.historic_centre_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Base_Supera_El_Limite_Sin_Morder:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Base_Supera_El_Limite_Sin_Morder:
  # Caso discriminante de la naturaleza del tope: 0,15 × 20.000,00 = 3.000,00. Si el límite de
  # 9.000 euros fuera de la base (lectura del art. 5.Veinte aplicada por error al 5.Catorce), el
  # resultado sería 0,15 × 9.000,00 = 1.350,00; aquí se espera $3,000.00.
  definition result.rehabilitation_deduction_base equals $20,000.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Menos_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Menos_Un_Centimo:
  # u − 0,01 de la frontera del tope de la deducción (9.000 ÷ 0,15 = 60.000,00): B = 59.999,00 da
  # 8.999,85, un euro y quince céntimos por debajo del límite.
  definition result.rehabilitation_deduction_base equals $59,999.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $8,999.85
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Centimos_Menos_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Centimos_Menos_Un_Centimo:
  # B = 59.999,99 → 0,15 × B = 8.999,9985 → 9.000,00 por redondeo, todavía sin recorte: el límite
  # cabe entero («con un límite de 9.000 euros», inclusivo).
  definition result.rehabilitation_deduction_base equals $59,999.99
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Exacta:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Exacta:
  # `u`: B = 60.000,00 → 0,15 × 60.000,00 = 9.000,00 exacto, que el límite admite sin recorte
  # (ADR 003 §1.2: «con un límite de» incluye el importe igual).
  definition result.rehabilitation_deduction_base equals $60,000.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Mas_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Frontera_Mas_Un_Centimo:
  # `u` + 0,01: B = 60.000,01 → 9.000,0015 → 9.000,00 al céntimo, y el límite lo deja igual. El
  # primer céntimo de base en que el producto supera el tope antes de redondear.
  definition result.rehabilitation_deduction_base equals $60,000.01
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Tope_Muerde_Tras_Redondeo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Tope_Muerde_Tras_Redondeo:
  # B = 60.000,07 → 0,15 × B = 9.000,0105 → 9.000,01 en `money`, que el límite recorta a 9.000,00:
  # el recorte es inequívoco y no depende del redondeo.
  definition result.rehabilitation_deduction_base equals $60,000.07
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Centros_Tope_Muy_Superado:
  output result scope Galicia_heritage_and_village_deductions.GaliciaHistoricCentreRehabilitationDeduction
scope Test_Oracle_Galicia_W2GA11_Centros_Tope_Muy_Superado:
  # 0,15 × 100.000,00 = 15.000,00, que el límite deja en 9.000,00 sin ambigüedad de redondeo.
  definition result.rehabilitation_deduction_base equals $100,000.00
  definition result.requirements_met equals true
  assertion result.historic_centre_rehabilitation_deduction = $9,000.00
```

## GaliciaModelVillageHousingDeduction — art. 5.Veinte

`D = max(0, 0,15 × min(B, 9.000,00 si la vivienda es la habitual del contribuyente; 4.500,00 en otro
caso))`, y `D = 0` si no se cumplen el número 1.a) y b) ni el número 2.

| Caso | B | Habitual | a), b) y 2 | Base acotada | 0,15 × base | Esperado |
| :--- | ---: | :---: | :---: | ---: | ---: | ---: |
| Base cero, habitual | $0.00 | sí | sí | 0,00 | 0,00 | $0.00 |
| Base cero, no habitual | $0.00 | no | sí | 0,00 | 0,00 | $0.00 |
| Base cero, sin requisitos | $0.00 | sí | no | 0,00 | 0,00 | $0.00 |
| Base negativa | -$1,000.00 | sí | sí | -1.000,00 | -150,00 → suelo | $0.00 |
| Un céntimo de base | $0.01 | sí | sí | 0,01 | 0,0015 → 0,00 | $0.00 |
| Sin requisitos | $20,000.00 | sí | no | 9.000,00 | 1.350,00 | $0.00 |
| Sin requisitos, no habitual | $20,000.00 | no | no | 4.500,00 | 675,00 | $0.00 |
| Mitad al alza | $3,333.33 | sí | sí | 3.333,33 | 499,9995 → 500,00 | $500.00 |
| Importe pequeño, no habitual | $1,000.00 | no | sí | 1.000,00 | 150,00 | $150.00 |
| Habitual, u − 0,01 | $8,999.99 | sí | sí | 8.999,99 | 1.349,9985 → 1.350,00 | $1,350.00 |
| Habitual, u − 0,01 en euros | $8,999.00 | sí | sí | 8.999,00 | 1.349,85 | $1,349.85 |
| Habitual, u | $9,000.00 | sí | sí | 9.000,00 | 1.350,00 | $1,350.00 |
| Habitual, u + 0,01 | $9,000.01 | sí | sí | 9.000,00 | 1.350,00 | $1,350.00 |
| Habitual, muy por encima | $30,000.00 | sí | sí | 9.000,00 | 1.350,00 | $1,350.00 |
| Discriminador de destino, habitual | $6,000.00 | sí | sí | 6.000,00 | 900,00 | $900.00 |
| Discriminador de destino, no habitual | $6,000.00 | no | sí | 4.500,00 | 675,00 | $675.00 |
| No habitual, u − 0,01 | $4,499.99 | no | sí | 4.499,99 | 674,9985 → 675,00 | $675.00 |
| No habitual, u − 0,01 en euros | $4,499.00 | no | sí | 4.499,00 | 674,85 | $674.85 |
| No habitual, u | $4,500.00 | no | sí | 4.500,00 | 675,00 | $675.00 |
| No habitual, u + 0,01 | $4,500.01 | no | sí | 4.500,00 | 675,00 | $675.00 |
| No habitual, muy por encima | $20,000.00 | no | sí | 4.500,00 | 675,00 | $675.00 |

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Cero_Habitual:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Cero_Habitual:
  # Clase `zero_divisor`: base de la deducción a $0.00 con la vivienda habitual y los requisitos del
  # art. 5.Veinte cumplidos; 0,15 × 0,00 = 0,00.
  definition result.acquisition_deduction_base equals $0.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Cero_No_Habitual:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Cero_No_Habitual:
  # Clase `zero_divisor` en el otro tramo de base máxima: vivienda no habitual con base $0.00, la
  # base acotada es 0,00 y la deducción 0,00 (el tope de 4.500,00 no se alcanza).
  definition result.acquisition_deduction_base equals $0.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Cero_Sin_Requisitos:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Cero_Sin_Requisitos:
  # Base $0.00 y requisitos incumplidos: 0,00 por los dos lados.
  definition result.acquisition_deduction_base equals $0.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals false
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Negativa:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Negativa:
  # Importe negativo literal: 0,15 × (−1.000,00) = −150,00 y una deducción no es nunca negativa
  # (ADR 003 §4.1, regla de las deducciones): el suelo es $0.
  definition result.acquisition_deduction_base equals -$1,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Base_Un_Centimo:
  # 0,15 × 0,01 = 0,0015 → 0,00 al céntimo.
  definition result.acquisition_deduction_base equals $0.01
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Sin_Requisitos:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Sin_Requisitos:
  # Sin terreno integrado en el proyecto de aldea modelo, sin destino a residencia o sin los
  # requisitos de obras del número 2, no hay deducción aunque se hayan satisfecho 20.000,00.
  definition result.acquisition_deduction_base equals $20,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals false
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Sin_Requisitos_No_Habitual:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Sin_Requisitos_No_Habitual:
  # Lo mismo en el tramo de 4.500,00: los requisitos mandan sobre el importe y sobre el destino.
  definition result.acquisition_deduction_base equals $20,000.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals false
  assertion result.model_village_housing_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Redondeo_Mitad_Al_Alza:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Redondeo_Mitad_Al_Alza:
  # 0,15 × 3.333,33 = 499,9995 → 500,00 (mitad alejándose de cero, ADR 003 §3.d.1); la base acotada
  # es 3.333,33 porque no llega al máximo de 9.000,00.
  definition result.acquisition_deduction_base equals $3,333.33
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Pequena:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Pequena:
  # Vivienda no habitual con 1.000,00 satisfechos: 0,15 × 1.000,00 = 150,00, sin llegar al tope de
  # 4.500,00 de base.
  definition result.acquisition_deduction_base equals $1,000.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Menos_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Menos_Un_Centimo:
  # `u` − 0,01 de la base máxima de la vivienda habitual: B = 8.999,99 → 0,15 × B = 1.349,9985 →
  # 1.350,00 al céntimo. El céntimo de base no llega a producir un céntimo de deducción.
  definition result.acquisition_deduction_base equals $8,999.99
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Menos_Un_Euro:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Menos_Un_Euro:
  # El mismo lado de la frontera con un importe en euros: B = 8.999,00 → 1.349,85, un euro y quince
  # céntimos por debajo del máximo de 1.350,00.
  definition result.acquisition_deduction_base equals $8,999.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,349.85
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Exacto:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Exacto:
  # `u` de la base máxima: B = 9.000,00, «la base de esta deducción no podrá exceder de 9.000 euros
  # anuales para el caso de construcciones destinadas a constituir la vivienda habitual»; el importe
  # igual cabe entero (ADR 003 §1.2) y la deducción es 0,15 × 9.000,00 = 1.350,00.
  definition result.acquisition_deduction_base equals $9,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Mas_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Mas_Un_Centimo:
  # `u` + 0,01: B = 9.000,01, la base se acota en 9.000,00 y la deducción se queda en 1.350,00; el
  # céntimo de más no aporta nada.
  definition result.acquisition_deduction_base equals $9,000.01
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Muy_Por_Encima:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Habitual_Muy_Por_Encima:
  # Vivienda habitual con 30.000,00 satisfechos: la base se acota en 9.000,00 y la deducción en
  # 1.350,00, sin ambigüedad de redondeo.
  definition result.acquisition_deduction_base equals $30,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Discriminador_Habitual:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Discriminador_Habitual:
  # El mismo importe que el escenario siguiente, con la vivienda habitual: la base no se acota
  # (6.000,00 < 9.000,00) y 0,15 × 6.000,00 = 900,00. La vivienda habitual dedica 225,00 más que la
  # no habitual, que es exactamente el 15 % del tramo entre 4.500,00 y 6.000,00.
  definition result.acquisition_deduction_base equals $6,000.00
  definition result.housing_is_habitual_residence equals true
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_Discriminador_No_Habitual:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_Discriminador_No_Habitual:
  # Misma base de 6.000,00 con la vivienda no habitual: «en otro caso, la base de la deducción no
  # podrá exceder de 4.500 euros anuales», así que la base acotada es 4.500,00 y la deducción
  # 0,15 × 4.500,00 = 675,00. Si el módulo ignorara el destino daría 900,00.
  definition result.acquisition_deduction_base equals $6,000.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Menos_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Menos_Un_Centimo:
  # `u` − 0,01 de la base máxima del otro caso: B = 4.499,99 → 0,15 × B = 674,9985 → 675,00.
  definition result.acquisition_deduction_base equals $4,499.99
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Menos_Un_Euro:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Menos_Un_Euro:
  # El mismo lado de la frontera en euros: B = 4.499,00 → 674,85.
  definition result.acquisition_deduction_base equals $4,499.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $674.85
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Exacto:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Exacto:
  # `u` de la base máxima del otro caso: B = 4.500,00, que cabe entero, y 0,15 × 4.500,00 = 675,00.
  definition result.acquisition_deduction_base equals $4,500.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Mas_Un_Centimo:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Mas_Un_Centimo:
  # `u` + 0,01: B = 4.500,01, la base se acota en 4.500,00 y la deducción se queda en 675,00.
  definition result.acquisition_deduction_base equals $4,500.01
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```

```catala
#[test]
declaration scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Muy_Por_Encima:
  output result scope Galicia_heritage_and_village_deductions.GaliciaModelVillageHousingDeduction
scope Test_Oracle_Galicia_W2GA11_Aldeas_No_Habitual_Muy_Por_Encima:
  # Vivienda no habitual con 20.000,00 satisfechos: base acotada en 4.500,00 y deducción en 675,00,
  # la mitad exacta del máximo de la vivienda habitual (1.350,00).
  definition result.acquisition_deduction_base equals $20,000.00
  definition result.housing_is_habitual_residence equals false
  definition result.requirements_met equals true
  assertion result.model_village_housing_deduction = $675.00
```
