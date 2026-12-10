> Using Madrid_vacant_and_depopulation_housing_deductions

# Tests (Oracle) — W2-M-09 Deducción por el arrendamiento de viviendas vacías y por cambio de residencia a un municipio en riesgo de despoblación (arts. 8 ter y 10 bis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 8 ter, 10 bis y
18. No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo
es que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el
cierre JSON.

## Texto de partida (cita literal)

- Art. 8 ter.1: «Los contribuyentes propietarios o usufructuarios de viviendas vacías, durante al
  menos un año anterior a la celebración de un contrato de arrendamiento de vivienda sujeto a la
  Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, podrán deducir en la cuota íntegra
  autonómica 1.000 euros por cada uno de los bienes inmuebles destinados al arrendamiento de una
  vivienda, en el ejercicio en que se formalice el correspondiente contrato de arrendamiento.»
- Art. 8 ter.3: «El importe de la deducción se prorrateará en función del porcentaje de
  participación en la propiedad del inmueble.»
- Art. 8 ter.4.a): «El contrato de arrendamiento deberá tener una duración efectiva de al menos
  tres años. No obstante, no se perderá el derecho a la deducción en caso de que el contrato de
  arrendamiento tenga una duración inferior a tres años cuando dicho inmueble pase a estar en
  situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento
  de vivienda dentro del plazo de seis meses desde la finalización del anterior contrato, siempre
  que la suma de los períodos de duración de los contratos de arrendamiento sea de, al menos, tres
  años.»
- Art. 8 ter.4.b): «El arrendatario de la vivienda no podrá ser el cónyuge ni un pariente, por
  consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.»
- Art. 8 ter.4.c): «Sólo podrán aplicar esta deducción los contribuyentes titulares de un máximo de
  cinco inmuebles destinados a vivienda (excluidos garajes y trasteros).»
- Art. 8 ter.6: «Esta deducción es compatible con la regulada en el artículo 8 bis.»
- Art. 10 bis.1: «Los contribuyentes menores de treinta y cinco años que trasladen su residencia
  habitual a un municipio de la Comunidad de Madrid que tenga una población inferior a 2.500
  habitantes a fecha 1 de enero del ejercicio anterior al del devengo de la deducción, de acuerdo
  con los datos publicados por el INE, mediante la adquisición onerosa de su vivienda habitual o
  mediante un contrato de arrendamiento de vivienda sujeto a la Ley 29/1994, de 24 de noviembre, de
  Arrendamientos Urbanos, siempre que el arrendador no sea cónyuge o un pariente, por
  consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente, se podrán
  practicar una deducción en la cuota íntegra autonómica por importe de 1.000 euros, tanto en el
  período impositivo en el que se produzca el cambio de residencia como en el siguiente, siempre y
  cuando el contribuyente mantenga su residencia en dicho municipio durante el período impositivo
  en el que se produce el traslado de residencia y en los tres períodos impositivos siguientes.»
- Art. 10 bis.3: «Esta deducción es compatible con la deducción regulada en el artículo 10 ter.»
- Art. 18.1, párrafo primero: «Solo tendrán derecho a la aplicación de las deducciones establecidas
  en los artículos 6, 7 y 8 aquellos contribuyentes cuya base imponible, entendiendo como tal la
  suma de la base imponible general y la del ahorro, no sea superior a 26.414,22 euros en
  tributación individual o a 37.322,20 euros en tributación conjunta.»
- Art. 18.2: «Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos
  10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible,
  entendiendo como tal la suma de la base imponible general y la del ahorro, junto con la
  correspondiente al resto de miembros de su unidad familiar, no supere la cantidad en euros
  resultante de multiplicar por 30.930 el número de miembros de dicha unidad familiar.»

## Cuentas a mano

Los dos *scopes* son un producto y una conjunción de condiciones: no hay escala, no hay tramos, no
hay cuota íntegra y no hay ningún tope expresado en euros. El art. 8 ter no tiene límite de base
imponible (el art. 18.1 nombra los artículos «6, 7 y 8», y ni 8 bis ni 8 ter están en esa lista;
tampoco en el párrafo tercero, que nombra los arts. 4 y 8), y el art. 10 bis sí (art. 18.2), que es
el booleano que la spec congelada recibe como `articles_10_to_13_bis_income_limit_met`.

### Art. 8 ter — 1.000 euros por inmueble, prorrateados por la cuota de propiedad

La magnitud legal es **un solo producto**: 1.000 × número de inmuebles arrendados × fracción de
participación en la propiedad. Todo se compone en `decimal` y se convierte a `money` **una sola
vez** (ADR 003 §3.d.1: al céntimo más próximo, mitad al alza). El prorrateo del apartado 3 es una
fracción en `[0, 1]` —la nota del Planner que acompaña a la `catala-metadata` congelada lo fija así
y descarta la escala 0–100—, de modo que el 100 % de un inmueble son $1,000.00 y el 50 % son
$500.00.

| Inmuebles | Cuota | Producto exacto en `decimal` | `money` | Qué fija el caso |
| ---: | ---: | ---: | ---: | :--- |
| 1 | 1 | 1.000,000 | $1,000.00 | `u` del umbral de 1.000 euros |
| 1 | 0,99999 | 999,990 | $999.99 | `u − 0,01` |
| 2 | 0,500005 | 1.000,010 | $1,000.01 | `u + 0,01` y un solo redondeo (por inmueble daría $1,000.02) |
| 1 | 0,5 | 500,000 | $500.00 | prorrateo puro del apartado 3 |
| 2 | 0,25 | 500,000 | $500.00 | el prorrateo se combina con el número de inmuebles |
| 1 | 0,333333 | 333,333 | $333.33 | tercera cifra 3, baja |
| 3 | 0,123456 | 370,368 | $370.37 | tercera cifra 8, sube |
| 3 | 0,333333 | 999,999 | $1,000.00 | el redondeo final llega al umbral (por inmueble daría $999.99) |
| 1 | 0,000005 | 0,005 | $0.01 | mitad exacta de céntimo, al alza |
| 1 | 0,000004 | 0,004 | $0.00 | por debajo de la mitad |
| 1 | 0 | 0,000 | $0.00 | factor nulo: cuota de propiedad cero |
| 0 | 0,5 | 0,000 | $0.00 | factor nulo: ningún inmueble arrendado |
| 3 | 1 | 3.000,000 | $3,000.00 | el texto no pone tope global |
| 5 | 1 | 5.000,000 | $5,000.00 | cinco inmuebles, justo el máximo del art. 8 ter.4.c |

Del apartado 4 sólo dos hechos son numéricos y por tanto comprobables desde el contrato congelado:

- **4.c «un máximo de cinco inmuebles»**: «un máximo de cinco» es `<= 5` (ADR 003 §1.1, fila «no
  supere U»). Se prueba 0 (extremo inferior), 4 (`u − 1`), 5 (`u`) y 6 (`u + 1`), con el resto de
  entradas idénticas, de modo que la única variable es la cartera de inmuebles. La lectura es que el
  módulo aplica el umbral sobre `owned_dwelling_count`, la entrada que existe para eso.
- **4.a y 4.b (tres años de duración efectiva y arrendatario no cónyuge ni pariente hasta el tercer
  grado)**: el contrato congelado no tiene campo de duración ni de parentesco, así que los dos
  hechos llegan plegados en `lease_requirements_met`. El umbral «3» del backlog sólo es alcanzable
  como booleano; ver la duda abierta del cierre.

### Art. 10 bis — 1.000 euros por el cambio de residencia

El importe es fijo: 1.000 euros por el período impositivo del traslado y otros 1.000 por el
siguiente, sin prorrateo y sin ningún dato de importe en el contrato, que devuelve un solo `money`
por período. La salida es por tanto **exactamente $1,000.00** cuando se cumplen las cuatro
condiciones y **$0** en cuanto falla una:

1. `taxpayer_age < 35` — «menores de treinta y cinco años» (ADR 003 §1.1, fila «menor de N años»).
2. `municipality_population < 2500` — «población inferior a 2.500 habitantes». La fecha del dato (1
   de enero del ejercicio anterior al devengo, padrón del INE) es del llamador: no hay ninguna fecha
   en el contrato.
3. `residence_maintained` — «durante el período impositivo en el que se produce el traslado de
   residencia y en los tres períodos impositivos siguientes».
4. `articles_10_to_13_bis_income_limit_met` — art. 18.2, que nombra expresamente el art. 10 bis
   («30.930 × número de miembros de la unidad familiar»).

## Fronteras de los umbrales del backlog

| Umbral | `u − 0,01` / `u − 1` | `u` | `u + 0,01` / `u + 1` | Dónde se prueba |
| :--- | :--- | :--- | :--- | :--- |
| $1,000.00 | 1 × 0,99999 → $999.99 | 1 × 1 → $1,000.00 | 2 × 0,500005 → $1,000.01 | salida de 8 ter y salida de 10 bis |
| 35 años | 34 → $1,000.00 | 35 → $0 | 36 → $0 | `taxpayer_age` del art. 10 bis |
| 2.500 habitantes | 2.499 → $1,000.00 | 2.500 → $0 | 2.501 → $0 | `municipality_population` del art. 10 bis |
| 5 inmuebles | 4 → $1,000.00 | 5 → $1,000.00 | 6 → $0 | `owned_dwelling_count` del art. 8 ter |
| 3 años | 2 años → no modelable | 3 años → `lease_requirements_met` | 4 años → `lease_requirements_met` | art. 8 ter.4.a, plegado en el booleano |

El punto inferior de cada umbral se prueba además en su extremo absoluto: `leased_dwellings_count`
0 y `property_ownership_share` 0 dan $0.00, y `taxpayer_age` 0 y `municipality_population` 0 dan
$1,000.00 porque en los dos umbrales de edad y población el 0 está **dentro** del supuesto (el texto
sólo exige «menor de» e «inferior a»). Los umbrales de edad y población son de números enteros y se
prueban en `u − 1`, `u` y `u + 1`; un céntimo de habitante o de año no existe (ADR 003 §1.2, punto
4).

## Clase de entrada `zero_divisor`

El contrato congelado no tiene ningún cociente: el prorrateo del art. 8 ter.3 es un **producto** por
la cuota de propiedad, no una división. La clase se cubre igualmente por el lado que importa —
blindar el valor cero del denominador— con dos escenarios que fallan si el módulo divide por la
cuota: `Vacant_Zero_Ownership_Share` (`property_ownership_share equals 0.0`, que es el campo
`…share` que `check_boundaries.py` reconoce como divisor) y `Vacant_Zero_Leased_Dwellings`
(`leased_dwellings_count equals 0`). En los dos el resultado legal es $0.00: quien no tiene cuota o
no arrienda ningún inmueble no deduce nada, y un cociente por cero en esos casos sería un error de
modelado, no un supuesto del texto.

## Clases de entrada que no aplican

- **`negative_money`**: ninguno de los dos *scopes* recibe un importe en `money` — las cuatro
  entradas del art. 8 ter son `integer`, `decimal`, `integer` y `boolean`, y las del art. 10 bis son
  dos `integer` y dos `boolean` —, así que no existe un importe negativo literal que probar. Sí se
  prueban las dos entradas numéricas negativas del art. 8 ter, con el suelo que fija ADR 003 §4.1
  («toda deducción en cuota es una minoración y su importe nunca es negativo»):
  `property_ownership_share` −0,5 → 1.000 × 1 × −0,5 = −500,00 → **$0** y `leased_dwellings_count`
  −1 → 1.000 × −1 × 1 = −1.000,00 → **$0**. En el art. 10 bis una edad o una población negativas no
  son datos de dominio y no se inventan.
- **`empty_and_singleton_list`**: el contrato no tiene listas. El recorrido vacío y el de un solo
  elemento se prueban en su equivalente numérico: 0 inmuebles arrendados y 1 inmueble.
- **`boundary_dates`**: el contrato no tiene fechas. La fecha del padrón del art. 10 bis («a fecha 1
  de enero del ejercicio anterior al del devengo») y los tres períodos de residencia los resuelve el
  llamador; no se inventan fechas ni se modelan plazos (ADR 003 §2.3).

## Escala autonómica y columna «cuota íntegra»

El prompt del rol pide además los tramos de la escala autonómica en sus límites y la coherencia de la
columna «cuota íntegra» del cuadro del BOE, pero los arts. 8 ter y 10 bis de este ticket no contienen
escala ni cuota íntegra: la escala es el art. 1 y su ticket es W2-M-01
(`Madrid_regional_gross_tax`), ya cubierto en `test_madrid_regional_gross_tax_oracle.catala_en.md`.
Aquí no se duplica ni se inventa.

## Cadena de excepciones

Ninguno de los dos artículos rotula una excepción: los requisitos del art. 8 ter.4 son
**acumulativos** y su incumplimiento conjunto remite a la regularización del apartado 5, y las
únicas relaciones que el texto declara son de **compatibilidad** con otros artículos (8 ter.6 con el
8 bis y 10 bis.3 con el 10 ter), que se resuelven fuera de estos *scopes*. Por tanto no hay ningún
`label` que haga prevalecer a otro y los escenarios sólo comprueban que incumplir una condición
anula la deducción con independencia de las demás: `Vacant_Requirements_Not_Met_*` con una y con dos
viviendas, `Vacant_Owned_Six_Dwellings_Above_Limit` frente a
`Vacant_Owned_Five_Dwellings_At_Limit`, y `Depopulation_Residence_Not_Maintained` /
`Depopulation_Income_Limit_Not_Met` frente al caso que cumple las cuatro condiciones.

## Artículo 8 ter — clase `zero_divisor` y recorrido vacío

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Zero_Ownership_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Zero_Ownership_Share:
  # Cuota de propiedad cero: 1.000 × 1 × 0 = 0. No hay nada que prorratear y el texto no
  # permite deducir por una vivienda en la que no se participa.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Zero_Leased_Dwellings:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Zero_Leased_Dwellings:
  # Ningún inmueble arrendado: 1.000 × 0 × 0,5 = 0 → $0.
  definition result.leased_dwellings_count equals 0
  definition result.property_ownership_share equals 0.5
  definition result.owned_dwelling_count equals 2
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Singleton_One_Dwelling:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Singleton_One_Dwelling:
  # Un solo inmueble al 100 %: 1.000 × 1 × 1 = 1.000,000 → $1,000.00 (umbral u exacto).
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00
```

## Artículo 8 ter — frontera del umbral de 1.000 euros

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Threshold_Below_One_Cent:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Threshold_Below_One_Cent:
  # u − 0,01: 1.000 × 1 × 0,99999 = 999,990 → $999.99, un céntimo por debajo de 1.000.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.99999
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Threshold_Above_One_Cent:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Threshold_Above_One_Cent:
  # u + 0,01: 1.000 × 2 × 0,500005 = 1.000,010 → $1,000.01. Un céntimo por encima del importe
  # de un inmueble: el texto no pone tope global, y un módulo que redondease por inmueble daría
  # (1.000 × 0,500005 = 500,005 → $500.01) × 2 = $1,000.02, medio céntimo de más.
  definition result.leased_dwellings_count equals 2
  definition result.property_ownership_share equals 0.500005
  definition result.owned_dwelling_count equals 2
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_No_Global_Cap_Three_Dwellings:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_No_Global_Cap_Three_Dwellings:
  # Tres inmuebles al 100 %: 1.000 × 3 × 1 = 3.000,000 → $3,000.00. El art. 8 ter.1 dice
  # «1.000 euros por cada uno de los bienes inmuebles»: no hay tope de 1.000 euros por declaración.
  definition result.leased_dwellings_count equals 3
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 3
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Five_Dwellings_Full_Ownership:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Five_Dwellings_Full_Ownership:
  # Cinco inmuebles al 100 %: 1.000 × 5 × 1 = 5.000,000 → $5,000.00. Coincide con el máximo de
  # cinco inmuebles del art. 8 ter.4.c, que es un requisito del titular, no un tope de importe.
  definition result.leased_dwellings_count equals 5
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 5
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $5,000.00
```

## Artículo 8 ter — prorrateo del apartado 3 y redondeo único

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Half_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Half_Share:
  # 1.000 × 1 × 0,5 = 500,000 → $500.00: el prorrateo por participación en la propiedad.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.5
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Two_Dwellings_Quarter_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Two_Dwellings_Quarter_Share:
  # Dos inmuebles al 25 %: 1.000 × 2 × 0,25 = 500,000 → $500.00. El mismo importe que un inmueble
  # al 50 %: número de inmuebles y cuota son dos factores del mismo producto.
  definition result.leased_dwellings_count equals 2
  definition result.property_ownership_share equals 0.25
  definition result.owned_dwelling_count equals 2
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Third_Share_Rounds_Down:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Third_Share_Rounds_Down:
  # 1.000 × 1 × 0,333333 = 333,333: la tercera cifra decimal es 3 y baja → $333.33.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.333333
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $333.33
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Three_Dwellings_Third_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Three_Dwellings_Third_Share:
  # 1.000 × 3 × 0,333333 = 999,999: la tercera cifra es 9 y sube hasta el umbral → $1,000.00.
  # Redondear por inmueble daría 333,333 → $333.33 y el triple $999.99, un céntimo de menos:
  # el caso distingue la cadena en `decimal` con un solo redondeo final (ADR 003 §3.d.1).
  definition result.leased_dwellings_count equals 3
  definition result.property_ownership_share equals 0.333333
  definition result.owned_dwelling_count equals 3
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Three_Dwellings_Other_Cents:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Three_Dwellings_Other_Cents:
  # 1.000 × 3 × 0,123456 = 370,368 → $370.37 (tercera cifra 8, sube).
  definition result.leased_dwellings_count equals 3
  definition result.property_ownership_share equals 0.123456
  definition result.owned_dwelling_count equals 3
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $370.37
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Fraction_Half_Cent_Up:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Fraction_Half_Cent_Up:
  # 1.000 × 1 × 0,000005 = 0,005: mitad exacta de céntimo, al alza → $0.01.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.000005
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Fraction_Below_Half_Cent:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Fraction_Below_Half_Cent:
  # 1.000 × 1 × 0,000004 = 0,004: por debajo de la mitad de céntimo → $0.00.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 0.000004
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0
```

## Artículo 8 ter — umbral de cinco inmuebles (apartado 4.c)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Zero_Dwellings:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Zero_Dwellings:
  # Extremo inferior del requisito: ningún inmueble en cartera cumple «un máximo de cinco».
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 0
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Four_Dwellings_Below_Limit:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Four_Dwellings_Below_Limit:
  # u − 1: cuatro inmuebles están por debajo del máximo de cinco y la deducción se aplica.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 4
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Five_Dwellings_At_Limit:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Five_Dwellings_At_Limit:
  # u exacto: «un máximo de cinco» es `<= 5` (ADR 003 §1.1, fila «no supere U»), luego cinco
  # inmuebles siguen dando derecho a la deducción.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 5
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Six_Dwellings_Above_Limit:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Owned_Six_Dwellings_Above_Limit:
  # u + 1: seis inmuebles exceden el máximo del art. 8 ter.4.c y la deducción es $0, con los
  # mismos valores que el caso del límite exacto.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 6
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0
```

## Artículo 8 ter — requisitos del contrato (apartados 4.a, 4.b) y entradas negativas

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Requirements_Not_Met:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Requirements_Not_Met:
  # Contrato de menos de tres años sin nuevo contrato en seis meses, o arrendatario cónyuge o
  # pariente hasta el tercer grado: incumplido el apartado 4, no hay deducción (§5).
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Requirements_Not_Met_Two_Dwellings:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Requirements_Not_Met_Two_Dwellings:
  # El requisito incumplido anula el producto entero: 1.000 × 2 × 0,5 = 1.000,00 pero → $0.
  definition result.leased_dwellings_count equals 2
  definition result.property_ownership_share equals 0.5
  definition result.owned_dwelling_count equals 2
  definition result.lease_requirements_met equals false
  assertion result.vacant_housing_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Negative_Ownership_Share:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Negative_Ownership_Share:
  # Cuota negativa literal (−0,5): 1.000 × 1 × −0,5 = −500,00. Una cuota de propiedad negativa
  # no existe y una deducción en cuota no puede aumentar la cuota (ADR 003 §4.1), luego el
  # resultado se acota en $0.
  definition result.leased_dwellings_count equals 1
  definition result.property_ownership_share equals -0.5
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Vacant_Negative_Leased_Dwellings:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridVacantHousingLeaseDeduction
scope Test_Oracle_Madrid_W2M09_Vacant_Negative_Leased_Dwellings:
  # Recuento negativo literal: 1.000 × −1 × 1 = −1.000,00, acotado en $0 por ADR 003 §4.1.
  definition result.leased_dwellings_count equals -1
  definition result.property_ownership_share equals 1.0
  definition result.owned_dwelling_count equals 1
  definition result.lease_requirements_met equals true
  assertion result.vacant_housing_lease_deduction = $0
```

## Artículo 10 bis — umbral de edad: menores de treinta y cinco años

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Zero:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Zero:
  # Extremo inferior de la edad: 0 años cumple «menores de treinta y cinco años» y el importe
  # legal es exactamente 1.000 euros.
  definition result.taxpayer_age equals 0
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Thirtyfour_Below_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Thirtyfour_Below_Threshold:
  # u − 1: 34 < 35 y la deducción se aplica.
  definition result.taxpayer_age equals 34
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Thirtyfive_At_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Thirtyfive_At_Threshold:
  # u exacto: 35 años no es «menor de treinta y cinco» (ADR 003 §1.1) y la deducción es $0.
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Thirtysix_Above_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Age_Thirtysix_Above_Threshold:
  # u + 1: 36 años, fuera del supuesto → $0.
  definition result.taxpayer_age equals 36
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0
```

## Artículo 10 bis — umbral de población: inferior a 2.500 habitantes

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Population_Zero:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Population_Zero:
  # Extremo inferior de la población: 0 habitantes es «inferior a 2.500» y la deducción se
  # aplica con una edad de 30 años.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 0
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Population_2499_Below_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Population_2499_Below_Threshold:
  # u − 1: 2.499 habitantes cumplen «población inferior a 2.500 habitantes».
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Population_2500_At_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Population_2500_At_Threshold:
  # u exacto: 2.500 habitantes no es una población «inferior a 2.500» (ADR 003 §1.1, fila
  # «inferior a U») y la deducción es $0 con la misma edad que el caso de 2.499.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2500
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Population_2501_Above_Threshold:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Population_2501_Above_Threshold:
  # u + 1: 2.501 habitantes, fuera del supuesto → $0.
  definition result.taxpayer_age equals 30
  definition result.municipality_population equals 2501
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0
```

## Artículo 10 bis — residencia y límite de base imponible (art. 18.2)

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Residence_Not_Maintained:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Residence_Not_Maintained:
  # No mantener la residencia en el municipio durante el período del traslado y los tres
  # siguientes anula la deducción aunque edad y población estén dentro del supuesto.
  definition result.taxpayer_age equals 20
  definition result.municipality_population equals 100
  definition result.residence_maintained equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Income_Limit_Not_Met:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Income_Limit_Not_Met:
  # El art. 18.2 nombra expresamente el art. 10 bis: superar «30.930 × miembros de la unidad
  # familiar» deja la deducción en $0 con los demás requisitos cumplidos.
  definition result.taxpayer_age equals 20
  definition result.municipality_population equals 100
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.depopulation_residence_change_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_All_Conditions_Interior:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_All_Conditions_Interior:
  # Los dos umbrales en su punto interior (34 años y 2.499 habitantes) con residencia mantenida
  # y límite del art. 18.2 cumplido: la deducción es exactamente 1.000 euros.
  definition result.taxpayer_age equals 34
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M09_Depopulation_Both_Thresholds_Exceeded:
  output result scope Madrid_vacant_and_depopulation_housing_deductions.MadridDepopulationResidenceChangeDeduction
scope Test_Oracle_Madrid_W2M09_Depopulation_Both_Thresholds_Exceeded:
  # Los dos umbrales fuera a la vez: 35 años y 2.500 habitantes → $0, sin que el segundo
  # requisito rescate al primero ni al contrario.
  definition result.taxpayer_age equals 35
  definition result.municipality_population equals 2500
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_residence_change_deduction = $0
```
