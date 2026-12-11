> Using Asturias_work_accident_descendants_deduction

# Tests (Oracle) — W2-AS-18 Deducción por descendientes en caso de fallecimiento de progenitor por accidente laboral (Asturias, art. 14 septendecies)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (`BOE-A-2015-945`, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), **artículo 14 septendecies** (líneas 793-799). La
interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/asturias.json`, con huella
`41068e051e4b87204bb293064ad61a2651cf4feb9c3d3af222249dc1a5fe192a`:

- entrada `entitled_descendants` (`integer`): descendientes que generan derecho al mínimo por
  descendientes del art. 58 LIRPF, ya filtrados por el llamador;
- entrada `other_parent_death_by_work_accident` (`boolean`): fallecimiento del otro progenitor
  como consecuencia de un accidente laboral;
- salida `work_accident_descendants_deduction` (`money`).

## 0. Texto del artículo (cita literal)

```text
###### Artículo 14 septendecies. Deducción por descendientes en caso de fallecimiento de progenitor como consecuencia de accidentes laborales.

1\. Los contribuyentes con descendientes que generen derecho a la aplicación del mínimo por descendientes regulado en el artículo 58 de la Ley del Impuesto, podrán aplicar una deducción de 1.000 euros por cada uno de los citados descendientes en los supuestos en que se haya producido el fallecimiento del otro progenitor como consecuencia de un accidente laboral.

2\. La deducción resultará de aplicación hasta la fecha en que el descendiente deje de generar el derecho a la aplicación del mínimo por descendientes.

> <small>Se añade por el 39.7 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>
```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «una deducción de 1.000 euros **por cada uno** de los citados descendientes» (art. 14 septendecies.1) | `1.000,00 × N`, producto exacto en céntimos: no hay redondeo que aplicar | lectura literal; `1.000,00` es `$1,000.00` |
| «en los supuestos en que se haya producido el fallecimiento del otro progenitor como consecuencia de un accidente laboral» (art. 14 septendecies.1) | sin ese hecho no nace el derecho: `$0.00` aunque haya descendientes | lectura literal; es una condición de hecho, no un umbral |
| «Los contribuyentes **con descendientes que generen derecho**» (art. 14 septendecies.1) | el conteo se toma del llamador, ya filtrado; `N = 0` da `$0.00` | spec congelada (`entitled_descendants`) y art. 14 septendecies.2 |
| «hasta la fecha en que el descendiente deje de generar el derecho» (art. 14 septendecies.2) | ámbito temporal, no un factor del importe: quien deja de generar el derecho no entra en `N` | ADR 003 §4.2 (hecho del llamador) |
| toda deducción en cuota | el importe nunca es negativo: se acota en `$0.00` | ADR 003 §4.1 |
| un conteo negativo | fuera de dominio: el suelo de `$0.00` lo absorbe sin resultado negativo | ADR 003 §4.1 |
| el producto `1.000,00 × N` | una sola conversión a `money` y sin resto: `1.000,00` es exacto en céntimos para todo `N` entero | ADR 003 §3.d |

Precisiones de la spec congelada que **no** se prueban aquí porque no llegan al scope (ADR 003
§4.2 y §4.4): que solo computen los descendientes comunes con el progenitor difunto, que el
nasciturus genere derecho desde su nacimiento y que la deducción se aplique aunque el
fallecimiento sea anterior al ejercicio son hechos que acredita el llamador y que ya vienen
resueltos en `entitled_descendants` y en `other_parent_death_by_work_accident`.

## 2. Las cuentas a mano

La deducción del scope es, con `N = entitled_descendants` y `D = other_parent_death_by_work_accident`:

```
  deducción =  ⎧ $0.00                                    si D = false
               ⎨
               ⎩ max( $1,000.00 × N , $0.00 )             si D = true
```

El producto es exacto: `1.000,00` tiene dos decimales y `N` es entero, así que `1.000,00 × N` cae
siempre en céntimos y **no hay redondeo que decidir** (ADR 003 §3.d se cumple por construcción, no
por truncamiento).

### 2.1 La condición de hecho del art. 14 septendecies.1

La primera condición del precepto no es un umbral de importe ni de renta: es el fallecimiento del
otro progenitor por accidente laboral. Separa los dos mundos, y el conteo de descendientes no
puede sustituirla:

| `D` | `N` | `1.000,00 × N` | Esperado | Qué separa |
| :--- | ---: | ---: | ---: | :--- |
| false | 0 | 0,00 | $0.00 | ni hecho ni descendientes |
| false | 1 | 1.000,00 | $0.00 | **discrimina**: hay un descendiente con derecho, pero no el hecho del art. 1 |
| false | 3 | 3.000,00 | $0.00 | **discrimina** con varios descendientes |
| false | 10 | 10.000,00 | $0.00 | el olvido del booleano se ve a cualquier escala |
| true | 0 | 0,00 | $0.00 | **discrimina**: hay el hecho, pero no descendientes con derecho |
| true | 1 | 1.000,00 | $1,000.00 | los dos requisitos, un descendiente |
| true | 3 | 3.000,00 | $3,000.00 | los dos requisitos, tres descendientes |

### 2.2 La cuantía fija de 1.000,00 euros por descendiente

No hay escala, ni porcentaje, ni base imponible: el importe es lineal en el conteo y **sin techo**,
porque el precepto no fija un máximo por declarante (a diferencia del art. 14.3, que sí lo fija
para la certificación forestal).

| `N` | Producto | Esperado |
| ---: | ---: | ---: |
| 0 | 1.000,00 × 0 = 0,00 | $0.00 |
| 1 | 1.000,00 × 1 = 1.000,00 | $1,000.00 |
| 2 | 1.000,00 × 2 = 2.000,00 | $2,000.00 |
| 3 | 1.000,00 × 3 = 3.000,00 | $3,000.00 |
| 4 | 1.000,00 × 4 = 4.000,00 | $4,000.00 |
| 5 | 1.000,00 × 5 = 5.000,00 | $5,000.00 |
| 7 | 1.000,00 × 7 = 7.000,00 | $7,000.00 |
| 10 | 1.000,00 × 10 = 10.000,00 | $10,000.00 |
| 12 | 1.000,00 × 12 = 12.000,00 | $12,000.00 |

Que el importe sea **por descendiente** y no un importe único de la declaración es lo que separan
`N = 1` frente a `N = 2`, `N = 3` y `N = 12`: cualquier tope agregado imaginario se vería como una
deducción que deja de crecer.

### 2.3 Las fronteras del conteo

El único umbral del ticket es el importe fijo de 1.000,00 euros, que se agota **por unidad**; su
frontera no está en un importe de entrada (el scope no recibe ningún importe), sino en el conteo que
multiplica ese importe. La tripleta `AGENTS.md` §3 (`u - 0.01`, `u`, `u + 0.01`) se escribe por eso
como `0`, `1` y `2` descendientes, que es la misma frontera en el espacio discreto: el primer
descendiente que devenga la deducción y el segundo que la duplica.

| `N` | Lectura | Esperado |
| ---: | :--- | ---: |
| 0 | ningún descendiente con derecho: el «por cada uno» no tiene sumando | $0.00 |
| 1 | primera unidad exacta del importe fijo | $1,000.00 |
| 2 | segunda unidad: el importe se duplica, no se acota | $2,000.00 |

El importe exacto `$1,000.00` aparece en `N = 1` (la unidad del precepto) y en ningún otro `N`, y el
suelo `$0.00` aparece en `N = 0` y en todo conteo fuera de dominio: las dos fronteras del importe
quedan fijadas por el conteo.

### 2.4 Conteo negativo (clase `negative_money`) y suelo de cero

El scope no recibe ningún importe, así que la clase `negative_money` entra por el único camino
posible: un conteo negativo, que es un dato fuera de dominio que el módulo no debe convertir en una
deducción negativa que incremente la cuota. El suelo `$0.00` de ADR 003 §4.1 es obligatorio, y la
cota `> -$0.01` es exactamente «no es negativo» porque es el importe negativo más pequeño que admite
`money` con dos decimales.

| `D` | `N` | `1.000,00 × N` | Esperado | Cota |
| :--- | ---: | ---: | ---: | :--- |
| true | -1 | -1.000,00 | $0.00 | `> -$0.01` |
| true | -3 | -3.000,00 | $0.00 | `> -$0.01` |
| false | -2 | -2.000,00 | $0.00 | `> -$0.01` |

### 2.5 Lo que el artículo **no** tiene, y por qué no genera casos

- **Sin umbral de base imponible.** El art. 14 septendecies no menciona base imponible ni
  tributación individual o conjunta, así que el scope no recibe ninguna base y no hay frontera de
  renta que probar (`boundary_thresholds` vacío en el fragmento del Planner).
- **Sin prorrateo.** El derecho nace en el progenitor superviviente y la deducción es «por cada uno
  de los citados descendientes», no «la deducción se prorrateará» como en el art. 14.4; no hay
  divisor, así que `zero_divisor` no aplica y ningún caso puede dividir por cero.
- **Sin escala autonómica.** Este ticket no toca el art. 2 y sus tramos: la coherencia de la columna
  «cuota íntegra» y las fronteras de los tramos son del ticket de la escala (`W2-AS-01`), que este
  fichero no duplica.
- **Sin listas ni fechas.** El contrato congelado no tiene ningún campo de lista ni de fecha, así
  que `empty_and_singleton_list` y `boundary_dates` no son clases de entrada de este ticket (el
  fragmento declara solo `negative_money`, con `edge_classes_strict: true`).
- **Sin cadena de excepciones.** El artículo tiene un solo supuesto de hecho y una sola cuantía: no
  hay dos preceptos que puedan prevalecer el uno sobre el otro, así que no hay `label` que probar.
  Lo que sí se prueba es que las dos condiciones del supuesto son **acumulativas** (2.1): ni el
  fallecimiento accidental sin descendientes ni los descendientes sin fallecimiento accidental dan
  derecho, y esa es la única forma de que el modelo no gane un derecho que el texto no concede.

## 3. Casos

Todos los escenarios fijan las dos entradas del contrato congelado (`entitled_descendants` y
`other_parent_death_by_work_accident`) y aseveran la salida
`work_accident_descendants_deduction`.

### 3.1 Art. 14 septendecies.1 — la condición del fallecimiento por accidente laboral

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_No_Death_No_Descendants_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_No_Death_No_Descendants_0_00:
  # Ni el hecho del art. 14 septendecies.1 ni descendientes con derecho: 1.000,00 × 0 = 0,00.
  definition result.entitled_descendants equals 0
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_No_Death_One_Descendant_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_No_Death_One_Descendant_0_00:
  # Discrimina la condición de hecho: hay un descendiente que genera derecho al mínimo del art. 58
  # LIRPF, pero **no** se ha producido el fallecimiento del otro progenitor por accidente laboral,
  # así que el art. 14 septendecies.1 no concede nada: 1.000,00 × 1 = 1.000,00, acotado a 0,00.
  definition result.entitled_descendants equals 1
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_No_Death_Three_Descendants_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_No_Death_Three_Descendants_0_00:
  # Misma prueba con varios descendientes: 1.000,00 × 3 = 3.000,00 que el precepto no concede
  # porque falta el supuesto de hecho. Si el módulo devolviera $3,000.00, estaría aplicando el
  # art. 14 septendecies a un fallecimiento no accidental.
  definition result.entitled_descendants equals 3
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_No_Death_Ten_Descendants_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_No_Death_Ten_Descendants_0_00:
  # El olvido del booleano se ve a cualquier escala: 1.000,00 × 10 = 10.000,00 sin el hecho.
  definition result.entitled_descendants equals 10
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_No_Descendants_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_No_Descendants_0_00:
  # El otro lado de la conjunción: se ha producido el fallecimiento accidental, pero no hay ningún
  # descendiente que genere derecho al mínimo del art. 58 LIRPF (art. 14 septendecies.2: dejaron de
  # generarlo antes del devengo). «Por cada uno de los citados descendientes» no tiene sumando:
  # 1.000,00 × 0 = 0,00.
  definition result.entitled_descendants equals 0
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $0.00
```

### 3.2 Art. 14 septendecies.1 — la cuantía de 1.000,00 euros por descendiente

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_One_Descendant_1000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_One_Descendant_1000_00:
  # Un descendiente con derecho y fallecimiento accidental del otro progenitor: 1.000,00 × 1 =
  # 1.000,00, que es el importe fijo exacto del precepto.
  definition result.entitled_descendants equals 1
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_Two_Descendants_2000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_Two_Descendants_2000_00:
  # Segundo descendiente: el importe se duplica y no se acota, 1.000,00 × 2 = 2.000,00.
  definition result.entitled_descendants equals 2
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_Three_Descendants_3000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_Three_Descendants_3000_00:
  # 1.000,00 × 3 = 3.000,00: la deducción es por descendiente, no un importe único de la
  # declaración (no hay tope agregado en el art. 14 septendecies).
  definition result.entitled_descendants equals 3
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_Four_Descendants_4000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_Four_Descendants_4000_00:
  # 1.000,00 × 4 = 4.000,00, lineal y sin techo.
  definition result.entitled_descendants equals 4
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_Five_Descendants_5000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_Five_Descendants_5000_00:
  # 1.000,00 × 5 = 5.000,00.
  definition result.entitled_descendants equals 5
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_Seven_Descendants_7000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_Seven_Descendants_7000_00:
  # 1.000,00 × 7 = 7.000,00: un conteo impar descarta cualquier redondeo o simetría accidental.
  definition result.entitled_descendants equals 7
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $7,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_Ten_Descendants_10000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_Ten_Descendants_10000_00:
  # 1.000,00 × 10 = 10.000,00: el multiplicador de diez no está acotado por ningún tope porque el
  # precepto no fija importe máximo por declarante.
  definition result.entitled_descendants equals 10
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Death_Twelve_Descendants_12000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Death_Twelve_Descendants_12000_00:
  # Un conteo alto: 1.000,00 × 12 = 12.000,00, sin desbordamiento ni recorte a un máximo inventado.
  definition result.entitled_descendants equals 12
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $12,000.00
```

### 3.3 Fronteras del conteo (0, 1 y 2) y suelo de cero

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Count_Zero_Boundary_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Count_Zero_Boundary_0_00:
  # Frontera inferior del conteo, el `0` de `AGENTS.md` §3 y el `$0`/`$0.01` de su §3: cero
  # descendientes con derecho, con el hecho del art. 1 presente → la deducción es exactamente 0,00.
  definition result.entitled_descendants equals 0
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $0.00
  assertion result.work_accident_descendants_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Count_One_Boundary_1000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Count_One_Boundary_1000_00:
  # `u` del importe fijo: el primer descendiente entra y devenga ya la unidad completa de 1.000,00,
  # porque el precepto no prorratea el importe por días ni por meses de generación del derecho.
  definition result.entitled_descendants equals 1
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Count_Two_Boundary_2000_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Count_Two_Boundary_2000_00:
  # `u + 1` en el espacio del conteo: el segundo descendiente suma otra unidad entera, 2.000,00,
  # sin recorte ni tope.
  definition result.entitled_descendants equals 2
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $2,000.00
```

### 3.4 Clase `negative_money` — conteos fuera de dominio y suelo de cero

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Negative_Count_Minus_One_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Negative_Count_Minus_One_0_00:
  # Clase `negative_money`: un conteo de descendientes negativo es un dato fuera de dominio. Una
  # deducción en cuota es una minoración y su importe nunca es negativo (ADR 003 §4.1), así que
  # 1.000,00 × (−1) = −1.000,00 se acota en 0,00 y no resta de la cuota. `-$0.01` es el importe
  # negativo más próximo a cero que admite `money` con dos decimales.
  definition result.entitled_descendants equals -1
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $0.00
  assertion result.work_accident_descendants_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Negative_Count_Minus_Three_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Negative_Count_Minus_Three_0_00:
  # El mismo fuera de dominio con un conteo menor: 1.000,00 × (−3) = −3.000,00 acotado en 0,00.
  definition result.entitled_descendants equals -3
  definition result.other_parent_death_by_work_accident equals true
  assertion result.work_accident_descendants_deduction = $0.00
  assertion result.work_accident_descendants_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS18_Negative_Count_No_Death_0_00:
  output result scope Asturias_work_accident_descendants_deduction.AsturiasWorkAccidentDescendantsDeduction

scope Test_Oracle_Asturias_W2AS18_Negative_Count_No_Death_0_00:
  # Los dos motivos de cero a la vez —conteo fuera de dominio y ausencia del hecho del art. 1—:
  # el importe es 0,00 y sigue sin ser negativo.
  definition result.entitled_descendants equals -2
  definition result.other_parent_death_by_work_accident equals false
  assertion result.work_accident_descendants_deduction = $0.00
  assertion result.work_accident_descendants_deduction > -$0.01
```

## 4. Cobertura y trazabilidad

| Requisito | Casos |
| :--- | :--- |
| Condición de hecho del art. 14 septendecies.1 (fallecimiento por accidente laboral) | 3.1 completa: `false` con 0, 1, 3 y 10 descendientes; `true` con 0 |
| Descendientes con derecho al mínimo del art. 58 LIRPF (entrada del llamador) | 3.1 (`N = 0`) y 3.2 (`N = 1` … `N = 12`) |
| Importe fijo de 1.000,00 euros por descendiente (art. 14 septendecies.1) | 3.2 completa: 1, 2, 3, 4, 5, 7, 10 y 12 descendientes |
| Fronteras del umbral `0`, `u`, `u + 1` en el conteo | 3.3: 0, 1 y 2 descendientes |
| Ámbito temporal del art. 14 septendecies.2 | 3.1 (`N = 0` con el hecho presente) |
| Clase `negative_money` y suelo de `$0.00` de ADR 003 §4.1 | 3.4 completa, con la cota `> -$0.01` |
| Sin umbral de base imponible, sin prorrateo, sin escala y sin lista o fecha en el contrato | 2.5: se documenta y no hay caso que escribir |
