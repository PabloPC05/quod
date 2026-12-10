> Using Madrid_deferred_housing_deductions

# Tests (Oracle) — W2-M-10 Deducción por adquisición de vivienda habitual en municipios en riesgo de despoblación y por adquisición de vivienda habitual por nacimiento o adopción de hijos (arts. 10 ter y 13)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 10 ter, 13 y
18.2. No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo
es que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el
cierre JSON.

## Texto de partida (cita literal)

- Art. 10 ter.1, párrafo primero: «Los contribuyentes menores de treinta y cinco años que adquieran
  un inmueble que vaya a constituir su vivienda habitual, siempre que dicho inmueble esté situado en
  un municipio de la Comunidad de Madrid que cuente con una población inferior a 2.500 habitantes a
  fecha 1 de enero del ejercicio anterior al del devengo de la deducción, de acuerdo con los datos
  publicados por el INE, podrán deducir en la cuota íntegra autonómica el 10 por ciento del precio
  de adquisición de la vivienda adquirida, siempre que el contribuyente mantenga la residencia
  habitual en dicho municipio y su vivienda durante el período impositivo en el que se produzca la
  adquisición y en los 3 períodos impositivos siguientes.»
- Art. 10 ter.1, párrafo segundo: «El importe de la deducción se prorrateará por décimas partes y se
  aplicará en el período impositivo en el que se produzca la adquisición y los nueve períodos
  impositivos siguientes, sin que la deducción anual aplicable pueda superar los 1.546,50 euros.»
- Art. 10 ter.2: «[…] se considerará como precio de adquisición de la vivienda el importe real por el
  que se efectúe tal adquisición más los gastos y tributos inherentes, excluidos los intereses, que
  hubieran sido satisfechos por el contribuyente.»
- Art. 13.1: «Los contribuyentes que adquieran, como consecuencia del nacimiento o adopción de
  hijos, una vivienda que constituye la vivienda habitual de su unidad familiar podrán deducirse el
  10 por ciento de su precio de adquisición de acuerdo con lo dispuesto en el apartado 2 de este
  artículo. El importe de la deducción se prorrateará por décimas partes y se aplicará en el período
  impositivo en que se produzca la adquisición los nueve siguientes, sin que la deducción anual
  aplicable pueda superar los 1.546,50 euros.»
- Art. 13.2: «A efectos de lo dispuesto en este artículo se considerará como precio de adquisición de
  la vivienda al importe real por el que se efectúe, más los gastos y tributos inherentes a dicha
  adquisición […]»
- Art. 18.2: «Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos
  10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible,
  entendiendo como tal la suma de la base imponible general y la del ahorro, junto con la
  correspondiente al resto de miembros de su unidad familiar, no supere la cantidad en euros
  resultante de multiplicar por 30.930 el número de miembros de dicha unidad familiar.»

## Cuentas a mano

Las dos deducciones son **la misma aritmética**: un 10 % del precio prorrateado por décimas partes,
con un tope anual de 1.546,50 euros. No hay escala, ni tipos progresivos, ni sumas de tramos, así que
el cálculo es una sola cadena en `decimal` con un único redondeo a `money` (ADR 003 §3.d.1, «al
céntimo más próximo»), seguido del tope con `Money.min`.

La spec congelada declara `deduction_tenths` como `internal` en los dos `scopes`, de modo que el
número de décimas lo pone el módulo y no el llamador. Con el número de décimas que el texto fija
—diez, «décimas partes […] el período impositivo en el que se produzca la adquisición y los nueve
períodos impositivos siguientes», es decir diez períodos— la cuota anual por cada año de la ventana
es

```
deducción anual = 10 % × precio ÷ 10 = precio ÷ 100 = 0,01 × precio
```

y todos los valores esperados de este fichero se deducen de ahí. Si el módulo usara un número de
décimas distinto de diez, el cociente cambiaría en la misma proporción y **todos** los casos
fallarían a la vez: es el único punto donde este fichero depende de una lectura del texto y no de una
constante, y por eso el primer caso del fichero es el más simple (100.000,00 → 1.000,00) y sirve de
centinela.

### Dónde se alcanza el tope

El tope de 1.546,50 euros no se alcanza con el 10 % del precio, sino con el **1 %** (el 10 %
prorrateado en diez décimas):

```
1.546,50 ÷ 0,01 = 154.650,00 euros de precio de adquisición
```

Comprobación en los dos sentidos: 154.650,00 × 0,10 = 15.465,00; 15.465,00 ÷ 10 = 1.546,50. Y
1.546,50 × 10 ÷ 0,10 = 154.650,00. El punto `u` del umbral en la magnitud de entrada es, por tanto,
**154.650,00 euros**, y en la magnitud de salida es **1.546,50 euros**.

Un céntimo por debajo del precio crítico (154.649,99) el cociente exacto es 1.546,4999 y el redondeo
ya lo lleva a 1.546,50 sin que el tope recorte nada: es el caso que separa el redondeo del tope y por
eso está en el fichero. El primer precio que da 1.546,49 es 154.649,00 (cociente exacto 1.546,4900).
El punto `u+0,01` del tope **no existe como deducción** —el tope no se puede rebasar y `$1,546.51`
no es nunca una salida posible—, así que ese extremo se prueba en el espacio de la entrada: el precio
154.651,00 (cociente 1.546,5100) devuelve `$1,546.50` con el tope recortando exactamente un céntimo,
y el precio 154.649,00 (cociente 1.546,4900) devuelve `$1,546.49`. Los tres importes del conjunto de
frontera —`$1,546.49`, `$1,546.50` y `$1,546.51`— aparecen en el fichero, aunque el tercero solo como
cota documentada del umbral.

### Céntimos y medias que se prueban

El 1 % de un precio con céntimos da cuatro decimales, así que hay tres posiciones de redondeo
posibles y las tres están en el fichero:

| Precio | Cociente exacto | Tercera y cuarta cifra | `money` |
| ---: | ---: | :--- | ---: |
| 1.234,44 | 12,3444 | 44 → por debajo de la mitad | $12.34 |
| 1.234,49 | 12,3449 | 49 → por debajo de la mitad | $12.34 |
| 1.234,50 | 12,3450 | 50 → **mitad exacta, al alza** | $12.35 |
| 1.234,51 | 12,3451 | 51 → por encima de la mitad | $12.35 |
| 12.345,49 | 123,4549 | 49 → por debajo | $123.45 |
| 12.345,50 | 123,4550 | 50 → **mitad exacta, al alza** | $123.46 |
| 123.456,78 | 1.234,5678 | 78 → por encima | $1.234.57 |

Los dos puntos «$0» del precio son 0,00 (cociente 0,0000 → $0.00) y 0,01 (cociente 0,0001 → $0.00),
que es el par que pide `AGENTS.md` §3 para el punto inferior de un importe.

## Fronteras de los umbrales del backlog

| Umbral | `u−0,01` | `u` | `u+0,01` | Dónde se prueba |
| :--- | :--- | :--- | :--- | :--- |
| $1,546.50 (tope anual) | precio 154.649,00 → $1,546.49 | precio 154.650,00 → $1,546.50 | precio 154.651,00 → $1,546.50 | `Art10ter_Cap_*` y `Art13_Cap_*` |
| 10 % | precio 1.234,49 → $12.34 | precio 1.234,50 → $12.35 (mitad al alza) | precio 1.234,51 → $12.35 | `*_Round_*` |
| 35 (años) | 34 → deducción | 34 → deducción; 35 → **no** | 36 → no | `Art10ter_Age_*` |
| 2,500 habitantes | 2.499 → deducción | 2.499 → deducción; 2.500 → **no** | 2.501 → no | `Art10ter_Population_*` |
| 10 (décimas) | — | cociente ÷ 10 = precio ÷ 100 | — | todos los casos (`internal`, ver más abajo) |
| 12 (meses) | — | plazo del llamador, no calculable | — | ver «Umbrales que el contrato congelado no expone» |

El umbral de 35 años es de números enteros: el rango «menores de treinta y cinco años» es 0, 1, …,
34, y se prueba en 0 (extremo inferior incluido), 34, 35 y 36 (ADR 003 §1.1, fila «menor de N años»:
`completed_age < 35`). El de población también es entero y «inferior a 2.500 habitantes» es `< 2.500`
(ADR 003 §1.1, fila «inferior a U»), así que 2.499 entra y 2.500 no; se prueban además 0 (extremo
inferior) y 2.501.

## Umbrales que el contrato congelado no expone

El backlog declara seis umbrales y tres de ellos no llegan al *scope* como magnitud calculable:

- **10 (décimas partes).** `deduction_tenths` es `internal` en los dos `scopes`: el llamador no puede
  fijarlo y un test de Catala no puede definir un `internal` del subscope («Invalid assignment to a
  subscope variable that is not tagged as input or context», comprobado con `clerk typecheck`). Se
  prueba **por la salida**: todos los valores esperados de este fichero son el cociente por diez, de
  modo que un módulo que no dividiera por diez fallaría en los cuarenta casos a la vez.
- **12 (meses).** El art. 13.2.a) exige habitar la vivienda «en el plazo de doce meses desde su
  adquisición», pero el plazo se aporta **ya resuelto** por el llamador: la `catala-metadata`
  congelada de `MadridBirthOrAdoptionHousingDeduction` solo tiene `acquisition_price` y el booleano
  del art. 18.2. El plazo no es, por tanto, observable aquí (ver dudas abiertas).
- **3 (años desde el nacimiento o adopción y períodos de mantenimiento).** Igual que el anterior: es
  una precondición del llamador y tampoco tiene entrada en la spec congelada.

## Los dos `internal` de la spec se prueban por la salida, no por aserción directa

La `catala-metadata` congelada declara `internal deduction_tenths` e `internal deduction_amount` en
los dos `scopes`. Un test de Catala solo puede definir las entradas del subscope y aseverar sus
**salidas declaradas**: al intentar aseverar un `internal` el `clerk typecheck` rechaza la asignación.
Por eso aquí se asevera siempre `depopulation_housing_acquisition_deduction` y
`birth_or_adoption_housing_deduction`, y la frontera de las décimas y la del redondeo se fijan a
través de la salida.

## Clase de entrada `zero_divisor`: no es evidenciable con esta spec

El backlog declara `edge_classes: ["zero_divisor"]` con `zero_divisor_fields: ["tenth"]`, es decir el
divisor `deduction_tenths`. Ese campo es `internal` en la `catala-metadata` congelada, así que **no
hay forma de ponerlo a cero desde un test**: la asignación se rechaza en el typecheck. Un escenario
que declarase `definition result.deduction_tenths equals 0` no compilaría, y un `scope` auxiliar con
su propio `deduction_tenths` a cero no probaría nada del módulo (sería una evidencia inventada, que
`AGENTS.md` §1.2 prohíbe). El caso queda, por tanto, **sin cubrir y documentado**: la salida correcta
para el divisor cero se deduce del texto —la ley supone diez décimas y no contempla un reparto entre
cero períodos, de modo que el suelo razonable es no dividir (`Integer.max of 1, …`, ADR 003 §4.4)—
pero no es observable desde el contrato congelado. Se escala en el cierre JSON.

## Clase de entrada `negative_money` en el precio

El precio de adquisición es el único importe del contrato. Un precio negativo no existe en el texto
(art. 10 ter.2 y 13.2 hablan del «importe real por el que se efectúe tal adquisición más los gastos y
tributos inherentes»), y el art. 3 llama a estas figuras «deducciones sobre la cuota íntegra
autonómica»: una deducción que aumente la cuota no está en la ley. El suelo es $0, con la convención
que el repositorio ya aplica a las magnitudes que no habilitan deducción (`Money.max of $0, …`,
`src/lirpf/2026/state_deductions.catala_en.md:269`). Los escenarios `Art10ter_Negative_Price` y
`Art13_Negative_Price` fijan ese $0; si la lectura preferida fuera devolver el producto negativo, el
cambio es de dos escenarios y está anotado en el cierre.

## Escala autonómica y columna «cuota íntegra»

El prompt del rol pide además los tramos de la escala autonómica en sus límites y la coherencia de la
columna «cuota íntegra» del cuadro del BOE, pero los arts. 10 ter y 13 de este ticket no contienen
escala ni cuota íntegra: la escala es el art. 1 y su ticket es W2-M-01 (`Madrid_regional_gross_tax`),
ya cubierto en `src/ccaa/tests/test_madrid_regional_gross_tax_oracle.catala_en.md`. Aquí no se
duplica ni se inventa.

## Cadena de condiciones: no hay `label` ni `exception` que resolver

Ninguno de los dos artículos contiene una regla de prevalencia del tipo «no se aplicará cuando», y la
`catala-metadata` congelada no declara ninguna salida opcional ni ningún `label`. Las condiciones del
art. 10 ter.1 son **acumulativas** —«siempre que» aparece dos veces, más la edad, la residencia y el
límite del art. 18.2— y cada una anula la deducción por separado. Los escenarios `Art10ter_Age_*`,
`Art10ter_Population_*`, `Art10ter_Residence_Not_Maintained`,
`Art10ter_Income_Limit_Not_Met` y `Art10ter_All_Requirements_Fail` prueban cada condición sola y
todas juntas. Lo que sí hay en el texto, y no es cálculo, es la pérdida del derecho con
regularización (art. 10 ter.3 y art. 13.3 y 13.4) y las compatibilidades del art. 10 ter.4 (con los
arts. 10 bis y 12): son requisitos del llamador y no generan ningún caso de este fichero.

## Artículo 10 ter — cálculo, frontera del tope y condiciones

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Age_Zero_Basic:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Age_Zero_Basic:
  # Caso centinela del fichero. Extremo inferior de la edad (0 cumple «menores de treinta y cinco
  # años»), población 1.000 < 2.500, residencia mantenida y límite del art. 18.2 cumplido.
  # 100.000,00 × 10 % = 10.000,00; ÷ 10 décimas = 1.000,00, por debajo del tope de 1.546,50.
  definition result.taxpayer_age equals 0
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Age_ThirtyFour:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Age_ThirtyFour:
  # 34 < 35: la deducción se aplica. 50.000,00 × 10 % = 5.000,00; ÷ 10 = 500,00.
  definition result.taxpayer_age equals 34
  definition result.acquisition_price equals $50,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Age_ThirtyFive_Not_Under:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Age_ThirtyFive_Not_Under:
  # 35 no es «menor de treinta y cinco años» (ADR 003 §1.1, fila «menor de N años»: `< 35`). Mismo
  # precio que el caso de 34 años: la única diferencia es la edad y el resultado cae a cero.
  definition result.taxpayer_age equals 35
  definition result.acquisition_price equals $50,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Age_ThirtySix_Not_Under:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Age_ThirtySix_Not_Under:
  # 36 tampoco: el umbral es 35, no 36.
  definition result.taxpayer_age equals 36
  definition result.acquisition_price equals $50,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Population_Zero:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Population_Zero:
  # Extremo inferior de la población: 0 habitantes es «inferior a 2.500». 100.000,00 × 1 % = 1.000,00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 0
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Population_2499:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Population_2499:
  # u−1 habitante: 2.499 < 2.500, la deducción se aplica.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2499
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Population_2500_Not_Below:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Population_2500_Not_Below:
  # u exacto: «población inferior a 2.500 habitantes» no incluye los 2.500 (ADR 003 §1.1, `< 2.500`).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2500
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Population_2501_Not_Below:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Population_2501_Not_Below:
  # u+1 habitante: 2.501 > 2.500, fuera del supuesto.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 2501
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Residence_Not_Maintained:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Residence_Not_Maintained:
  # «siempre que el contribuyente mantenga la residencia habitual en dicho municipio y su vivienda
  # durante el período impositivo en el que se produzca la adquisición y en los 3 siguientes»: si no
  # se mantiene, no hay derecho, aunque edad, población y precio lo permitan.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals false
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Income_Limit_Not_Met:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Income_Limit_Not_Met:
  # Art. 18.2: el art. 10 ter está en la lista de deducciones limitadas por la base imponible de la
  # unidad familiar (30.930 × número de miembros, «no supere» → `<=`, ADR 003 §1.1). Si el límite no
  # se cumple, la deducción es cero.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_All_Requirements_Fail:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_All_Requirements_Fail:
  # Las cuatro condiciones incumplidas a la vez: edad 40, población 3.000, residencia perdida y
  # límite del art. 18.2 superado. La deducción es cero y no hay ningún `label` que haga prevalecer
  # una condición sobre otra.
  definition result.taxpayer_age equals 40
  definition result.acquisition_price equals $100,000.00
  definition result.municipality_population equals 3000
  definition result.residence_maintained equals false
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Price_Zero:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Price_Zero:
  # Punto $0 del precio: 0,00 × 1 % = 0,0000 → $0.00, no un importe nulo por condición incumplida.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $0
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Price_One_Cent:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Price_One_Cent:
  # $0.01 es el segundo punto del umbral inferior: 0,01 × 1 % = 0,0001 → $0.00, por debajo de medio
  # céntimo.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $0.01
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Price_Ten:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Price_Ten:
  # Primer precio que supera el céntimo: 10,00 × 10 % = 1,00; ÷ 10 = 0,10 → $0.10.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $10.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0.10
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Price_One_Thousand:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Price_One_Thousand:
  # 1.000,00 × 10 % = 100,00; ÷ 10 = 10,00 → $10.00 (el 1 % del precio, exacto al céntimo).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $1,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $10.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Below_Half:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Below_Half:
  # 1.234,44 × 10 % = 123,444; ÷ 10 = 12,3444 → $12.34 (la cuarta cifra es 4, por debajo de la mitad).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $1,234.44
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $12.34
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Just_Below_Half:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Just_Below_Half:
  # 1.234,49 → cociente 12,3449 → $12.34. Marca que la mitad no se alcanza por un diezmilésimo.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $1,234.49
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $12.34
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Exact_Half_Up:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Exact_Half_Up:
  # 1.234,50 → cociente 12,3450: mitad exacta de céntimo, al alza → $12.35 (ADR 003 §3.d.1).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $1,234.50
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $12.35
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Above_Half:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Above_Half:
  # 1.234,51 → cociente 12,3451 → $12.35 (por encima de la mitad).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $1,234.51
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $12.35
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Higher_Magnitude_Below_Half:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Higher_Magnitude_Below_Half:
  # 12.345,49 → cociente 123,4549 → $123.45.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $12,345.49
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $123.45
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Higher_Magnitude_Half_Up:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Higher_Magnitude_Half_Up:
  # 12.345,50 → cociente 123,4550: mitad exacta, al alza → $123.46.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $12,345.50
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Large_Price:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Round_Large_Price:
  # 123.456,78 → cociente 1.234,5678 → $1.234.57, todavía por debajo del tope de 1.546,50.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $123,456.78
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,234.57
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Below_One_Cent:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Below_One_Cent:
  # u−0,01 del tope en la magnitud de entrada: 154.649,00 × 10 % = 15.464,90; ÷ 10 = 1.546,4900 →
  # $1.546.49, un céntimo por debajo del máximo anual y sin que el tope recorte nada.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $154,649.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.49
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Rounds_To_Limit:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Rounds_To_Limit:
  # 154.649,99 → cociente 1.546,4999 → $1.546.50 por el redondeo, sin que el tope recorte: el punto
  # en que el céntimo lo decide el redondeo y no el límite.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $154,649.99
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Exact:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Exact:
  # u exacto: 154.650,00 × 10 % = 15.465,00; ÷ 10 = 1.546,50, idéntico al tope anual del art. 10
  # ter.1, párrafo segundo.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $154,650.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Above_One_Cent:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Above_One_Cent:
  # u+0,01 del tope en la magnitud de entrada: 154.651,00 → cociente 1.546,5100 y el tope recorta
  # exactamente un céntimo → $1.546.50.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $154,651.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Far_Above:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Cap_Far_Above:
  # 300.000,00 × 10 % = 30.000,00; ÷ 10 = 3.000,00: el tope recorta 1.453,50 y la deducción anual
  # es el máximo.
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals $300,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art10ter_Negative_Price:
  output result scope Madrid_deferred_housing_deductions.MadridDepopulationHousingAcquisitionDeduction
scope Test_Oracle_Madrid_W2M10_Art10ter_Negative_Price:
  # Importe negativo literal: −10.000,00 × 10 % = −1.000,00; ÷ 10 = −100,00. Un precio de
  # adquisición negativo no existe en el art. 10 ter.2 y una deducción sobre la cuota íntegra
  # autonómica (art. 3) no puede aumentarla: el suelo es $0 (`Money.max of $0, …`,
  # src/lirpf/2026/state_deductions.catala_en.md:269).
  definition result.taxpayer_age equals 30
  definition result.acquisition_price equals -$10,000.00
  definition result.municipality_population equals 1000
  definition result.residence_maintained equals true
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.depopulation_housing_acquisition_deduction = $0
```

## Artículo 13 — misma aritmética, sin edad ni población

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Income_Limit_Met_Basic:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Income_Limit_Met_Basic:
  # Caso centinela del art. 13: 100.000,00 × 10 % = 10.000,00; ÷ 10 décimas = 1.000,00, por debajo
  # del tope. El art. 13 no tiene umbral de edad ni de población: solo el límite del art. 18.2 (que
  # nombra el art. 13 en su apartado 2).
  definition result.acquisition_price equals $100,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Price_Zero:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Price_Zero:
  # Punto $0 del precio: cociente 0,0000 → $0.00.
  definition result.acquisition_price equals $0
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Price_One_Cent:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Price_One_Cent:
  # $0.01 → cociente 0,0001 → $0.00 (por debajo del medio céntimo).
  definition result.acquisition_price equals $0.01
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Price_Ten:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Price_Ten:
  # 10,00 × 10 % = 1,00; ÷ 10 = 0,10 → $0.10.
  definition result.acquisition_price equals $10.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $0.10
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Round_Below_Half:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Round_Below_Half:
  # 1.234,44 → cociente 12,3444 → $12.34.
  definition result.acquisition_price equals $1,234.44
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $12.34
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Round_Exact_Half_Up:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Round_Exact_Half_Up:
  # 1.234,50 → cociente 12,3450: mitad exacta, al alza → $12.35.
  definition result.acquisition_price equals $1,234.50
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $12.35
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Round_Above_Half:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Round_Above_Half:
  # 1.234,51 → cociente 12,3451 → $12.35.
  definition result.acquisition_price equals $1,234.51
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $12.35
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Round_Higher_Magnitude_Half_Up:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Round_Higher_Magnitude_Half_Up:
  # 12.345,50 → cociente 123,4550: mitad exacta, al alza → $123.46.
  definition result.acquisition_price equals $12,345.50
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Cap_Below_One_Cent:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Cap_Below_One_Cent:
  # u−0,01 del tope: 154.649,00 → cociente 1.546,4900 → $1.546.49.
  definition result.acquisition_price equals $154,649.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.49
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Cap_Rounds_To_Limit:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Cap_Rounds_To_Limit:
  # 154.649,99 → cociente 1.546,4999 → $1.546.50 por el redondeo, sin recorte del tope.
  definition result.acquisition_price equals $154,649.99
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Cap_Exact:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Cap_Exact:
  # u exacto: 154.650,00 → cociente 1.546,50, el tope del art. 13.1.
  definition result.acquisition_price equals $154,650.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Cap_Above_One_Cent:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Cap_Above_One_Cent:
  # u+0,01: 154.651,00 → cociente 1.546,5100 y el tope recorta un céntimo → $1.546.50.
  definition result.acquisition_price equals $154,651.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Cap_Far_Above:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Cap_Far_Above:
  # 250.000,00 × 10 % = 25.000,00; ÷ 10 = 2.500,00: el tope recorta 953,50 → $1.546.50.
  definition result.acquisition_price equals $250,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $1,546.50
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Income_Limit_Not_Met:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Income_Limit_Not_Met:
  # Art. 18.2, que nombra expresamente el art. 13: si la base imponible de la unidad familiar supera
  # 30.930 × número de miembros, no hay derecho a la deducción.
  definition result.acquisition_price equals $100,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals false
  assertion result.birth_or_adoption_housing_deduction = $0
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M10_Art13_Negative_Price:
  output result scope Madrid_deferred_housing_deductions.MadridBirthOrAdoptionHousingDeduction
scope Test_Oracle_Madrid_W2M10_Art13_Negative_Price:
  # Importe negativo literal: −10.000,00 → cociente −100,00. El art. 13.2 define el precio como el
  # «importe real» más gastos y tributos, y una deducción no puede aumentar la cuota: suelo $0.
  definition result.acquisition_price equals -$10,000.00
  definition result.articles_10_to_13_bis_income_limit_met equals true
  assertion result.birth_or_adoption_housing_deduction = $0
```
