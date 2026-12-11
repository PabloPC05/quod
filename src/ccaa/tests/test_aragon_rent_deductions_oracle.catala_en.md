> Using Aragon_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AR-09 Deducciones por arrendamiento de vivienda habitual tras dación en pago (art. 110-12) y por arrendamiento de vivienda social (art. 110-13)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículo **110-12** (líneas 412-427), artículo **110-13**
(líneas 428-439) y, para la cuota íntegra autonómica de la base general, la escala del artículo
**110-1** (líneas 146-155). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/aragon.json`, con huella
`f73089641a6337417dcfa5ded5a582574e4a91906df20073bcad2b33d4d50e0c`.

## 0. Texto de los dos artículos (cita literal)

### Artículo 110-12 (líneas 412-427)

En los supuestos de arrendamiento vinculados a determinadas operaciones de dación en pago
contemplados en el artículo 121-10 de este Texto Refundido, los arrendatarios podrán deducirse el 10
por 100 de las cantidades satisfechas durante el ejercicio correspondiente, por el arrendamiento de
la vivienda habitual, con una base máxima de deducción de 4.800 euros anuales, siempre que se
cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y de la base imponible del ahorro no sea superior a la
cuantía de 15.000 euros en el supuesto de declaración individual o de 25.000 euros en el supuesto de
declaración conjunta.

b) Que se haya formalizado el depósito de la fianza correspondiente al arrendamiento ante el órgano
competente en materia de vivienda de la Comunidad Autónoma de Aragón, dentro del plazo establecido
por la Ley 10/1992, de 4 de noviembre, de fianza en los arrendamientos urbanos y en determinados
contratos de suministro, o norma vigente en cada momento.

### Artículo 110-13 (líneas 428-439)

1\. Cuando el contribuyente haya puesto una o más viviendas a disposición de la Administración de la
Comunidad Autónoma de Aragón, o de alguna de las entidades a las que se atribuya la gestión del Plan
de Vivienda Social de Aragón, podrá aplicarse una deducción del 30 por 100 en la cuota íntegra
autonómica del Impuesto sobre la Renta de las Personas Físicas.

2\. La base de la deducción será la cuota íntegra autonómica que corresponda a la base liquidable
general derivada de los rendimientos netos de capital inmobiliario, reducidos en los términos
previstos en los apartados 2 y 3 del artículo 23 de la ley reguladora del impuesto, correspondientes
a dichas viviendas.

### Escala del artículo 110-1 (líneas 148-155), para la «cuota íntegra autonómica» del art. 110-13.2

| Base liquidable hasta – Euros | Cuota íntegra – Euros | Resto base liquidable hasta – Euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 13.072,50 | 9,50 |
| 13.072,50 | 1.241,89 | 8.137,50 | 12,00 |
| 21.210,00 | 2.218,39 | 15.750,00 | 15,00 |
| 36.960,00 | 4.580,89 | 15.540,00 | 18,50 |
| 52.500,00 | 7.455,79 | 7.500,00 | 20,50 |
| 60.000,00 | 8.993,29 | 20.000,00 | 23,00 |
| 80.000,00 | 13.593,29 | 10.000,00 | 24,00 |
| 90.000,00 | 15.993,29 | 40.000,00 | 25,00 |
| 130.000,00 | 25.993,29 | en adelante | 25,50 |

## 1. Convenciones con las que se fijan los valores esperados

1. **«no sea superior a» el umbral** → `suma <= U` (ADR 003 §1.1, fila «no supere / no exceda»,
   que es la redacción equivalente). Así, **15.000,00 € cumple el requisito a) en individual** y
   15.000,01 € no; **25.000,00 € cumple en conjunta** y 25.000,01 € no.
2. **Los dos umbrales de renta son excluyentes por modo de declaración.** El art. 110-12.1.a) fija
   15.000 euros «en el supuesto de declaración individual» y 25.000 «en el supuesto de declaración
   conjunta»: el de conjunta **no** se extiende a la individual (§4.4) y el de individual **no**
   limita a la conjunta (§5.4).
3. **«con una base máxima de deducción de 4.800 euros anuales»** → la base de cálculo es
   `min(cantidades satisfechas, $4,800.00)` y el importe es 10 % de esa base (ADR 003 §3.b, topes
   con `Money.min`). El tope del importe es, por tanto, `$480.00`.
4. **Un solo producto y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1, y `rounding_notes` del
   ticket): en el art. 110-12 el 10 % se compone en `decimal` sobre la base acotada y se convierte
   a `money` una vez; en el art. 110-13 la proporción, el 30 % y la cuota se componen **los tres en
   `decimal`** y se convierten a `money` una sola vez al final (ADR 006 §2). Los casos de §13 y §14
   están elegidos además para que el redondeo único y el «redondeo de la base antes del 30 %»
   coincidan, de modo que ningún caso de este fichero depende de esa elección.
5. **Redondeo de `money`**: al céntimo más próximo, **mitad al alza** (ADR 003 §3.d.1 y
   `src/core/fiscal_types.catala_en.md` §4). Ejemplos usados aquí: `4799,99 × 10 % = 479,999` →
   `$480.00`; `1.234,55 × 10 % = 123,455` → `$123.46`; `1.234,51 × 10 % = 123,451` →
   `$123.45`; `806,5695` → `$806.57`.
6. **Suelo `$0` en la deducción** (ADR 003 §4.1, «regla de las deducciones»): una cantidad
   satisfecha o una cuota negativas (dato fuera de dominio) no pueden producir una deducción
   negativa que sume a la cuota. §8.3, §8.4, §15.6 y §15.7 lo fijan.
7. **Divisor cero** (ADR 003 §3.e.4 y ADR 006 §2): en el art. 110-13.2 la base liquidable general
   es el denominador de la proporción; si vale `$0.00` la proporción no existe y la parte de base es
   nula, luego la deducción es `$0.00` (§15.2 y §15.3). En el art. 110-12 la cantidad satisfecha es
   el multiplicando, no el divisor: `$0.00` y `$0.01` dan `$0.00` (§8.1 y §8.2).
8. **Hechos que acredita el llamador y que la *metadata* congelada no recibe como entrada.** El
   depósito de la fianza del art. 110-12.1.b), el supuesto de dación en pago del art. 121-10 y la
   puesta a disposición de las viviendas al Plan de Vivienda Social del art. 110-13.1 son hechos
   constitutivos: quien invoca el *scope* afirma que concurren (ADR 003 §4.4, precondiciones del
   llamador). Por eso este fichero **no** los prueba: no hay campo donde hacerlos fallar.
9. **Cadena de excepciones: no hay ninguna en estos dos artículos.** El art. 110-12.1 exige los
   requisitos a) y b) de forma **copulativa** y el art. 110-13 no tiene supuestos que prevalezcan
   unos sobre otros, así que cada requisito fallido baja el importe a `$0.00` (§4.3, §5.3, §6.3) y
   no hay `label`/`exception` que probar. La prueba de que el modelo no inventa una prelación es
   que cada caso de requisito fallido falla **en solitario**, con el resto cumplido.
10. **Sin fechas ni listas en estos dos *scopes*.** La *metadata* congelada no declara ninguna
    entrada de tipo fecha, lista o entero: el arrendatario concreto, la relación de viviendas y los
    meses del arrendamiento no entran en el cálculo (la base es la suma de la base liquidable
    general de todas las viviendas). Las clases `boundary_dates` y `empty_and_singleton_list` no
    tienen evidencia posible y no se declaran en el cierre.
11. **Reparto del art. 110-13.2** (ADR 006 §2, decisión congelada):
    `base = cuota íntegra autonómica de la base general × (base liquidable general de los
    arrendamientos ÷ base liquidable general total)` y `deducción = 30 % × base`, todo en `decimal`
    con un único redondeo final. Es el mismo reparto proporcional del art. 80.2 LIRPF.

## 2. Aritmética a mano de los dos artículos

| Artículo | Fórmula | Tope / suelo |
| :--- | :--- | ---: |
| 110-12.1 | `10 % × min(cantidades satisfechas, $4,800.00)` si `general + ahorro <= 15.000` (individual) o `<= 25.000` (conjunta); si no, `$0.00` | tope `$480.00`, suelo `$0.00` |
| 110-13.1 y .2 | `30 % × (cuota íntegra autonómica de la base general × base general de los arrendamientos ÷ base liquidable general total)` | suelo `$0.00` |

### 2.1 Base máxima de `$4,800.00` (art. 110-12.1)

La base acotada es `min(cantidades, 4.800,00)`; el importe tope es `4.800,00 × 10 % = 480,00`.

| Punto | Cantidades | Base acotada | Producto | Importe |
| :--- | ---: | ---: | ---: | ---: |
| u − 0,01 | `$4,799.99` | 4.799,99 | 479,999 → redondeo | `$480.00` |
| u | `$4,800.00` | 4.800,00 | 480,000 | `$480.00` |
| u + 0,01 | `$4,800.01` | 4.800,00 (tope) | 480,000 | `$480.00` |
| tope mordiendo | `$6,000.00` | 4.800,00 (tope) | 480,000 | `$480.00` |
| un céntimo por debajo del tope | `$4,799.90` | 4.799,90 | 479,990 | `$479.99` |
| bien por debajo | `$4,000.00` | 4.000,00 | 400,000 | `$400.00` |

`u − 0,01` ya da `$480.00` porque `479,999` redondea al alza (mitad al alza, §1.5): la frontera
que discrimina el producto es `$4,799.90 / $4,799.95`, y por eso los dos casos están. `$4,799.95`
da `479,995` → `$480.00` (redondeo exacto al alza).

### 2.2 Umbrales de renta del art. 110-12.1.a)

| Umbral | Modo | u − 0,01 | u | u + 0,01 |
| :--- | :--- | ---: | ---: | ---: |
| `$15,000.00` | Individual | 14.999,99 → aplica | 15.000,00 → aplica | 15.000,01 → no aplica |
| `$25,000.00` | Joint | 24.999,99 → aplica | 25.000,00 → aplica | 25.000,01 → no aplica |

La suma es la de **las dos** bases: los casos parten la suma entre `general_tax_base` y
`savings_tax_base` (10.000,00 + 4.999,99 = 14.999,99; 10.000,00 + 5.000,01 = 15.000,01; etc.), de
modo que el módulo tiene que sumar y no comparar una sola base.

### 2.3 Coherencia de la columna «Cuota íntegra» del art. 110-1 (ADR 003 §1.2)

Cada fila tiene que cerrar con el tipo del tramo aplicado al **resto** anterior:

| Hasta | Cuota del BOE | Comprobación | Cierra |
| ---: | ---: | :--- | :--- |
| 13.072,50 | 1.241,89 | 13.072,50 × 9,50 % = 1.241,8875 → redondeo | sí |
| 21.210,00 | 2.218,39 | 1.241,89 + 8.137,50 × 12,00 % = 1.241,89 + 976,50 | sí |
| 36.960,00 | 4.580,89 | 2.218,39 + 15.750,00 × 15,00 % = 2.218,39 + 2.362,50 | sí |
| 52.500,00 | 7.455,79 | 4.580,89 + 15.540,00 × 18,50 % = 4.580,89 + 2.874,90 | sí |
| 60.000,00 | 8.993,29 | 7.455,79 + 7.500,00 × 20,50 % = 7.455,79 + 1.537,50 | sí |
| 80.000,00 | 13.593,29 | 8.993,29 + 20.000,00 × 23,00 % = 8.993,29 + 4.600,00 | sí |
| 90.000,00 | 15.993,29 | 13.593,29 + 10.000,00 × 24,00 % = 13.593,29 + 2.400,00 | sí |
| 130.000,00 | 25.993,29 | 15.993,29 + 40.000,00 × 25,00 % = 15.993,29 + 10.000,00 | sí |

Las cuotas que este fichero usa como entrada `regional_general_gross_tax` son las que salen de esa
tabla, con el límite en el tramo inferior (21.210,00 exacto pertenece a la fila de 21.210,00; ADR 003
§1.2):

| Base liquidable general | Cálculo | Cuota íntegra | Uso |
| ---: | :--- | ---: | :--- |
| 21.210,00 | fila del BOE | 2.218,39 | §15.5 |
| 45.000,00 | 4.580,89 + 8.040,00 × 18,50 % = 4.580,89 + 1.487,40 | 6.068,29 | §15.4 |
| 60.000,00 | fila del BOE | 8.993,29 | §15.5 |
| 150.000,00 | 25.993,29 + 20.000,00 × 25,50 % = 25.993,29 + 5.100,00 | 31.093,29 | §15.8 |

### 2.4 Reparto del art. 110-13.2

| Caso | Cuota | Base total | Base arrendamientos | Proporción | Base exacta | 30 % exacto | Importe |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ADR 006 §2, control | `$5,377.13` | 45.000,00 | 15.000,00 | 1/3 | 1.792,376667 | 537,713 | `$537.71` |
| escala 45.000 | `$6,068.29` | 45.000,00 | 15.000,00 | 1/3 | 2.022,763333 | 606,829 | `$606.83` |
| escala 60.000 | `$8,993.29` | 60.000,00 | 20.000,00 | 1/3 | 2.997,763333 | 899,329 | `$899.33` |
| escala 21.210 | `$2,218.39` | 21.210,00 | 7.070,00 | 1/3 | 739,463333 | 221,839 | `$221.84` |
| escala 150.000 | `$31,093.29` | 150.000,00 | 30.000,00 | 1/5 | 6.218,658 | 1.865,5974 | `$1,865.60` |
| proporción 1 | `$5,377.13` | 15.000,00 | 15.000,00 | 1 | 5.377,13 | 1.613,139 | `$1,613.14` |
| proporción 1/2 exacta | `$5,377.13` | 2,00 | 1,00 | 1/2 | 2.688,565 | 806,5695 | `$806.57` |
| redondeo al alza | `$999.99` | 30.000,00 | 10.000,00 | 1/3 | 333,330 | 99,999 | `$100.00` |
| redondeo a la baja | `$1,000.01` | 30.000,00 | 10.000,00 | 1/3 | 333,336667 | 100,001 | `$100.00` |
| base total cero | `$5,377.13` | 0,00 | 15.000,00 | no existe | — | — | `$0.00` |
| cuota cero | `$0.00` | 45.000,00 | 15.000,00 | 1/3 | 0,00 | 0,000 | `$0.00` |
| base de arrendamientos cero | `$5,377.13` | 45.000,00 | 0,00 | 0 | 0,00 | 0,000 | `$0.00` |

## 3. División y clase `zero_divisor`

El único divisor de los dos *scopes* es `general_taxable_base` (art. 110-13.2). Se prueba en `$0.00`
con cuota y base de arrendamientos positivas (§15.2), y también con la base de los arrendamientos en
`$0.00` (§15.3) y con la cuota en `$0.00` (§15.2 bis, §15.7). La clase se declara con importes
literales sobre los campos cuyo nombre contiene «base» (`check_boundaries.py`), que aquí son los
tres denominadores posibles del cálculo.

## 4. Art. 110-12.1.a) — umbral de `$15,000.00` en declaración individual

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Individual_Limit_Under:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Individual_Limit_Under:
  # u - 0,01 del umbral de 15.000 en individual: 10.000,00 + 4.999,99 = 14.999,99
  # no es superior a 15.000,00, así que el requisito a) se cumple y la deducción
  # es 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Individual_Limit_At:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Individual_Limit_At:
  # u del umbral de 15.000: «no sea superior a» es <= (ADR 003 §1.1), así que
  # 10.000,00 + 5.000,00 = 15.000,00 exacto SÍ cumple. 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Individual_Limit_Over:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Individual_Limit_Over:
  # u + 0,01 del umbral de 15.000: 10.000,00 + 5.000,01 = 15.000,01 sí es
  # superior, el requisito a) no se cumple y no hay deducción aunque las
  # cantidades satisfechas sean las mismas que en los dos casos anteriores.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Individual_No_Joint_Extension:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Individual_No_Joint_Extension:
  # 20.000,00 + 5.000,00 = 25.000,00 en declaración INDIVIDUAL: el umbral de la
  # conjunta (25.000) no se extiende a la individual, así que no hay deducción.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

### 4.5 La suma entera en una sola base (misma frontera, sin repartir)

Los tres casos de §4 reparten la suma entre las dos bases para probar que el módulo suma. Estos
tres la concentran en la base general, con la base del ahorro a `$0.00`, para fijar el importe exacto
del umbral en un solo campo: 14.999,99 aplica, 15.000,00 aplica (es `<=`) y 15.000,01 no.

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Individual_Sum_Under_One_Cent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Individual_Sum_Under_One_Cent:
  # Suma en un solo campo: 14.999,99 + 0,00 = 14.999,99, un céntimo por debajo
  # del umbral de 15.000 en individual. 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $14,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Individual_Sum_Exact:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Individual_Sum_Exact:
  # Suma en un solo campo: 15.000,00 + 0,00 = 15.000,00 exacto. «No sea
  # superior a» incluye el valor exacto. 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Individual_Sum_Over_One_Cent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Individual_Sum_Over_One_Cent:
  # Suma en un solo campo: 15.000,01 + 0,00 = 15.000,01, un céntimo por encima
  # del umbral. Sin deducción.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $15,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

## 5. Art. 110-12.1.a) — umbral de `$25,000.00` en declaración conjunta

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Limit_Under:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Limit_Under:
  # u - 0,01 del umbral de 25.000 en conjunta: 20.000,00 + 4.999,99 = 24.999,99.
  # 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Limit_At:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Limit_At:
  # u del umbral de 25.000 en conjunta: 20.000,00 + 5.000,00 = 25.000,00 cumple
  # («no sea superior a»). 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Limit_Over:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Limit_Over:
  # u + 0,01 del umbral de 25.000: 20.000,00 + 5.000,01 = 25.000,01 no cumple.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Above_Individual_Limit:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Above_Individual_Limit:
  # 20.000,00 + 0,01 = 20.000,01: por encima del umbral individual y muy por
  # debajo del de la conjunta. Es el caso que prueba que la rama Joint usa el
  # umbral de 25.000. 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

### 5.5 La suma entera en una sola base (misma frontera, sin repartir)

La contrapartida de §4.5 para la declaración conjunta: 24.999,99 aplica, 25.000,00 aplica y
25.000,01 no.

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Sum_Under_One_Cent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Sum_Under_One_Cent:
  # Suma en un solo campo: 24.999,99 + 0,00 = 24.999,99, un céntimo por debajo
  # del umbral de 25.000 en conjunta. 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Sum_Exact:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Sum_Exact:
  # Suma en un solo campo: 25.000,00 + 0,00 = 25.000,00 exacto, que sí cumple
  # («no sea superior a»). 10 % de 1.000,00 = 100,00.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Sum_Over_One_Cent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Sum_Over_One_Cent:
  # Suma en un solo campo: 25.000,01 + 0,00 = 25.000,01, un céntimo por encima
  # del umbral de la conjunta. Sin deducción.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

## 6. Art. 110-12.1 — base máxima de `$4,800.00`

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Max_Base_Under_By_One_Cent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Max_Base_Under_By_One_Cent:
  # u - 0,01 de la base máxima: 4.799,99. El 10 % es 479,999 y redondea al alza
  # (mitad al alza) a 480,00, así que el importe coincide con el del tope por
  # redondeo, no por acotación: la frontera real del producto es 4.799,90.
  definition result.rent_paid_after_dacion_en_pago equals $4,799.99
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Max_Base_At:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Max_Base_At:
  # u de la base máxima: 4.800,00 × 10 % = 480,00 exacto, sin redondeo.
  definition result.rent_paid_after_dacion_en_pago equals $4,800.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Max_Base_Over_By_One_Cent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Max_Base_Over_By_One_Cent:
  # u + 0,01 de la base máxima: 4.800,01, ya acotado a 4.800,00 → 480,00. Sin
  # la acotación el 10 % sería 480,001 y el importe 480,00 tampoco cambiaría,
  # así que la prueba de que el tope muerde es el caso siguiente.
  definition result.rent_paid_after_dacion_en_pago equals $4,800.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Max_Base_Bites:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Max_Base_Bites:
  # Tope mordiendo: 6.000,00 de cantidades satisfechas. Sin la base máxima el
  # 10 % sería 600,00; con la base acotada en 4.800,00 el importe es 480,00.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Max_Base_Just_Below:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Max_Base_Just_Below:
  # Un céntimo de deducción por debajo del tope: 4.799,90 × 10 % = 479,99, que
  # no redondea al alza. Es el punto que discrimina de verdad la frontera.
  definition result.rent_paid_after_dacion_en_pago equals $4,799.90
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $479.99
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Max_Base_Rounding_Half_Up:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Max_Base_Rounding_Half_Up:
  # 4.799,95 × 10 % = 479,995 exacto: mitad al alza → 480,00, que es además el
  # tope. Un truncamiento daría 479,99 (ADR 003 §3.d.1: no se trunca).
  definition result.rent_paid_after_dacion_en_pago equals $4,799.95
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Max_Base_Well_Below:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Max_Base_Well_Below:
  # 4.000,00 × 10 % = 400,00: por debajo del tope, se aplica la cantidad
  # satisfecha íntegra como base.
  definition result.rent_paid_after_dacion_en_pago equals $4,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Max_Base_At_Limit:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Max_Base_At_Limit:
  # Conjunta en el umbral exacto (12.500,00 + 12.500,00 = 25.000,00) y base
  # máxima alcanzada: 4.800,00 × 10 % = 480,00. Los dos topes a la vez.
  definition result.rent_paid_after_dacion_en_pago equals $4,800.00
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $12,500.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Joint_Max_Base_Over_Limit:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Joint_Max_Base_Over_Limit:
  # La misma base máxima con la suma un céntimo por encima del umbral de la
  # conjunta (12.500,00 + 12.500,01 = 25.000,01): 0,00. Es el reverso del caso
  # anterior y prueba que los dos requisitos son independientes.
  definition result.rent_paid_after_dacion_en_pago equals $4,800.00
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $12,500.01
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

## 7. Art. 110-12.1 — redondeo del 10 %

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Rounding_Half_Up_Exact:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Rounding_Half_Up_Exact:
  # 1.234,55 × 10 % = 123,455 exacto: mitad al alza → 123,46. Un truncamiento
  # daría 123,45 (ADR 003 §3.d.1: la AEAT redondea, no trunca).
  definition result.rent_paid_after_dacion_en_pago equals $1,234.55
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Rounding_Up:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Rounding_Up:
  # 1.234,57 × 10 % = 123,457, que redondea a 123,46 (por encima de la mitad).
  definition result.rent_paid_after_dacion_en_pago equals $1,234.57
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Rounding_Down:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Rounding_Down:
  # 1.234,51 × 10 % = 123,451, que redondea a 123,45 (por debajo de la mitad).
  definition result.rent_paid_after_dacion_en_pago equals $1,234.51
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $123.45
```

## 8. Art. 110-12.1 — `$0`, importes negativos y bases negativas

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Zero_Rent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Zero_Rent:
  # Cantidades satisfechas a $0.00 con los requisitos cumplidos: 10 % de 0 = 0.
  definition result.rent_paid_after_dacion_en_pago equals $0.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_One_Cent_Rent:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_One_Cent_Rent:
  # Un céntimo de cantidades satisfechas: 0,01 × 10 % = 0,001, que redondea a
  # 0,00. Es la frontera inferior de $0 del umbral (AGENTS.md: $0 y $0.01).
  definition result.rent_paid_after_dacion_en_pago equals $0.01
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Negative_Rent_Floored:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Negative_Rent_Floored:
  # negative_money: una cantidad satisfecha negativa es un dato fuera de
  # dominio y la deducción, que es una minoración de cuota, no puede ser
  # negativa (ADR 003 §4.1): se acota en $0.00 y no suma a la cuota.
  definition result.rent_paid_after_dacion_en_pago equals -$1,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_12_Negative_Tax_Bases:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction
scope Test_Oracle_Aragon_110_12_Negative_Tax_Bases:
  # negative_money en las bases: -5.000,00 + 4.999,99 = -0,01, que no es
  # superior a 15.000,00, así que el requisito a) se cumple (la base general
  # negativa equivale a no tener base, ADR 003 §4.1) y la deducción es 10 % de
  # 1.000,00 = 100,00. El signo de la base no puede anular la deducción.
  definition result.rent_paid_after_dacion_en_pago equals $1,000.00
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $100.00
```

## 9. Art. 110-13.2 — reparto del ADR 006 §2 (caso de control)

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Control_Case:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Control_Case:
  # Caso de control del ADR 006 §2: proporción = 15.000,00 ÷ 45.000,00 =
  # 0,333333…; base = 5.377,13 × 0,333333… = 1.792,376667; deducción = 30 % ×
  # 1.792,376667 = 537,713 → 537,71.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $537.71
```

## 10. Art. 110-13.2 — divisor cero

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Zero_General_Base:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Zero_General_Base:
  # zero_divisor: base liquidable general $0.00 con base de los arrendamientos
  # positiva. La proporción no existe y la parte de base es nula (ADR 003
  # §3.e.4 y ADR 006 §2), así que la deducción es $0.00 y no se divide por cero.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $0.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Zero_General_And_Rental_Base:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Zero_General_And_Rental_Base:
  # zero_divisor con los dos importes de base a $0.00: 0 ÷ 0 no se calcula y el
  # resultado es $0.00.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $0.00
  definition result.rental_general_taxable_base equals $0.00
  assertion result.social_housing_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Zero_Rental_Base:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Zero_Rental_Base:
  # zero_divisor en el numerador: sin base liquidable general de los
  # arrendamientos no hay parte de cuota que corresponda (proporción 0), aunque
  # la cuota sea de 5.377,13 y la base total de 45.000,00.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $0.00
  assertion result.social_housing_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Zero_Gross_Tax:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Zero_Gross_Tax:
  # Cuota íntegra autonómica de la base general $0.00 (base por debajo del
  # primer tramo de la escala, art. 110-1): la parte que corresponde es 0.
  definition result.regional_general_gross_tax equals $0.00
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Tiny_Rental_Base:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Tiny_Rental_Base:
  # Un céntimo de base de los arrendamientos: 5.377,13 × (0,01 ÷ 45.000,00) =
  # 0,0011949…; 30 % = 0,000358 → 0,00. Frontera inferior de $0.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $0.01
  assertion result.social_housing_rent_deduction = $0.00
```

## 11. Art. 110-13.2 — proporción completa y proporciones exactas

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Full_Share:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Full_Share:
  # Toda la base liquidable general procede de los arrendamientos al Plan de
  # Vivienda Social: proporción = 1 y la base es la cuota íntegra entera.
  # 5.377,13 × 30 % = 1.613,139 → 1.613,14.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $15,000.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $1,613.14
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Half_Share_Exact_Half_Cent:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Half_Share_Exact_Half_Cent:
  # Proporción exacta 1/2 con base total $2.00 y base de los arrendamientos
  # $1.00: base = 5.377,13 ÷ 2 = 2.688,565; 30 % = 806,5695 → 806,57 (mitad al
  # alza). Prueba que la proporción no se redondea antes de multiplicar.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $2.00
  definition result.rental_general_taxable_base equals $1.00
  assertion result.social_housing_rent_deduction = $806.57
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Third_Share_Rounds_Up:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Third_Share_Rounds_Up:
  # Proporción 1/3 con cuota 999,99: base = 333,330; 30 % = 99,999 → 100,00.
  # Un truncamiento daría 99,99.
  definition result.regional_general_gross_tax equals $999.99
  definition result.general_taxable_base equals $30,000.00
  definition result.rental_general_taxable_base equals $10,000.00
  assertion result.social_housing_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Third_Share_Rounds_Down:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Third_Share_Rounds_Down:
  # Proporción 1/3 con cuota 1.000,01: base = 333,336667; 30 % = 100,001 →
  # 100,00. El redondeo a la baja y al alza del céntimo se prueba con los dos
  # casos de este apartado.
  definition result.regional_general_gross_tax equals $1,000.01
  definition result.general_taxable_base equals $30,000.00
  definition result.rental_general_taxable_base equals $10,000.00
  assertion result.social_housing_rent_deduction = $100.00
```

## 12. Art. 110-13.2 — coherencia con la escala del art. 110-1

La cuota íntegra autonómica de la base general llega como entrada de W2-AR-01, pero este fichero la
alimenta con los valores de la tabla del art. 110-1 (§2.3), de modo que la comprobación de coherencia
de la columna «Cuota íntegra» viaja en el mismo caso: si W2-AR-01 devolviera otra cuota para esa
base, la entrada de estos casos sería la del BOE y el contraste saltaría en su módulo.

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Scale_Bracket_Limit_21210:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Scale_Bracket_Limit_21210:
  # Base liquidable general 21.210,00 exacta: el límite pertenece al tramo
  # inferior (ADR 003 §1.2) y la cuota del BOE es 2.218,39 (fila «hasta
  # 21.210,00»). Proporción = 7.070,00 ÷ 21.210,00 = 1/3; base = 739,463333;
  # deducción = 30 % × 739,463333 = 221,839 → 221,84.
  definition result.regional_general_gross_tax equals $2,218.39
  definition result.general_taxable_base equals $21,210.00
  definition result.rental_general_taxable_base equals $7,070.00
  assertion result.social_housing_rent_deduction = $221.84
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Scale_Inside_Bracket_45000:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Scale_Inside_Bracket_45000:
  # Base 45.000,00 en el tramo 36.960,00-52.500,00 al 18,50 %: cuota =
  # 4.580,89 + 8.040,00 × 18,50 % = 4.580,89 + 1.487,40 = 6.068,29.
  # Proporción 1/3; base = 2.022,763333; 30 % = 606,829 → 606,83.
  definition result.regional_general_gross_tax equals $6,068.29
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $606.83
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Scale_Bracket_Limit_60000:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Scale_Bracket_Limit_60000:
  # Base 60.000,00 exacta: cuota del BOE 8.993,29 (7.455,79 + 7.500,00 ×
  # 20,50 %). Proporción = 20.000,00 ÷ 60.000,00 = 1/3; base = 2.997,763333;
  # 30 % = 899,329 → 899,33.
  definition result.regional_general_gross_tax equals $8,993.29
  definition result.general_taxable_base equals $60,000.00
  definition result.rental_general_taxable_base equals $20,000.00
  assertion result.social_housing_rent_deduction = $899.33
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Scale_Top_Bracket_150000:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Scale_Top_Bracket_150000:
  # Base 150.000,00 en el último tramo (25,50 %): cuota = 25.993,29 +
  # 20.000,00 × 25,50 % = 25.993,29 + 5.100,00 = 31.093,29. Proporción =
  # 30.000,00 ÷ 150.000,00 = 1/5; base = 6.218,658; 30 % = 1.865,5974 →
  # 1.865,60.
  definition result.regional_general_gross_tax equals $31,093.29
  definition result.general_taxable_base equals $150,000.00
  definition result.rental_general_taxable_base equals $30,000.00
  assertion result.social_housing_rent_deduction = $1,865.60
```

## 13. Art. 110-13 — `negative_money` y suelo en `$0`

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Negative_Gross_Tax_Floored:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Negative_Gross_Tax_Floored:
  # negative_money en la cuota: una cuota íntegra autonómica negativa es un
  # dato fuera de dominio; la parte que corresponde sería -333,333333 × 30 % =
  # -100,00, y la deducción, que minora la cuota, se acota en $0.00 (ADR 003
  # §4.1).
  definition result.regional_general_gross_tax equals -$1,000.00
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_110_13_Negative_Rental_Base_Floored:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction
scope Test_Oracle_Aragon_110_13_Negative_Rental_Base_Floored:
  # negative_money en la base de los arrendamientos: la base liquidable general
  # derivada de esos rendimientos netos no puede ser negativa a estos efectos
  # (es una parte de la base general), y en cualquier caso la deducción se acota
  # en $0.00: -1.000,00 ÷ 45.000,00 = -0,0222…; × 5.377,13 = -119,4918; × 30 %
  # = -35,85 → $0.00.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals -$1,000.00
  assertion result.social_housing_rent_deduction = $0.00
```

## 14. Resumen de cobertura

| Umbral del backlog | Artículo | u − 0,01 | u | u + 0,01 | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `$4,800.00` | 110-12.1, base máxima | `$4,799.99` → `$480.00` | `$4,800.00` → `$480.00` | `$4,800.01` → `$480.00` | §6 |
| `$15,000.00` | 110-12.1.a), individual | `$14,999.99` → aplica | `$15,000.00` → aplica | `$15,000.01` → no aplica | §4 y §4.5 |
| `$25,000.00` | 110-12.1.a), conjunta | `$24,999.99` → aplica | `$25,000.00` → aplica | `$25,000.01` → no aplica | §5 y §5.5 |

| Clase de entrada | Evidencia | Casos |
| :--- | :--- | :--- |
| `negative_money` | `rent_paid_after_dacion_en_pago = -$1,000.00`, `general_tax_base = -$5,000.00`, `regional_general_gross_tax = -$1,000.00`, `rental_general_taxable_base = -$1,000.00` | §8.3, §8.4, §13.1, §13.2 |
| `zero_divisor` | `general_taxable_base = $0.00` (divisor de la proporción), `rental_general_taxable_base = $0.00`, `rent_paid_after_dacion_en_pago = $0.00` y `$0.01` | §8.1, §8.2, §10, §11 |
