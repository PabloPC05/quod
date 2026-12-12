> Using Galicia_isd_multiplier_coefficient
> Using Isd_state_tariff_and_tax

# Tests (Oracle) — W5-ISD-GA-06 Coeficiente multiplicador gallego del patrimonio preexistente y cuota tributaria de la donación

Oracle ciego del ticket `W5-ISD-GA-06` (art. 10 del Decreto Legislativo 1/2011, de Galicia, con los
grupos del art. 6.dos del mismo texto refundido y, como textos auxiliares, el art. 22.2 de la Ley
29/1987, el art. 11 del texto gallego y el art. 48 de la Ley 22/2009). Los valores esperados de este
fichero están deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso, y
**no** proceden de ninguna ejecución del módulo ni de su test (`AGENTS.md` §2 y §5.2). Si un caso
falla, el hallazgo es que el módulo o la spec están mal: se escala con el cierre JSON y el caso no se
ajusta.

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`) [CCAA_GALICIA]; textos auxiliares:
`sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`) [ISD_29_1987] y
`sources/aux/2026/BOE-A-2009-20375.md` (BOE-A-2009-20375, commit
`52f471acaaa29b4edb7a2f2d197186acfdeebf6e`) [LEY_22_2009_FINANCIACION_CCAA].

La interfaz que se prueba es la `catala-metadata` congelada en `docs/wave5_backlog/isd_donaciones.json`,
con huella `e7b8e7c37461d0003e969282795591c41dea8e74560adfe56c15ee69933934d0`: dos *scopes*.

| *Scope* | Entradas | Salidas |
| :--- | :--- | :--- |
| `GaliciaIsdMultiplierCoefficient` | `relationship_group`, `preexisting_wealth` | `multiplier_coefficient` (`decimal`) |
| `GaliciaIsdDonationTaxLiability` | `gross_tax`, `relationship_group`, `preexisting_wealth` | `multiplier_coefficient` (`decimal`), `tax_liability` (`money`) |

`GaliciaIsdDonationTaxLiability` declara además el subscope `coefficient_scope scope
GaliciaIsdMultiplierCoefficient`, cuyas entradas tienen el mismo nombre que las dos entradas
homónimas del *scope* de cierre. Los casos de este fichero definen **solo** las entradas del *scope*
que prueban: que `relationship_group` y `preexisting_wealth` lleguen al subscope es contrato del
módulo, y definirlas dos veces no probaría nada sobre ese enlace (mismo criterio que
`test_andalucia_tax_liability_oracle.catala_en.md` §0).

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- relationship_group`: el grupo del art. 6.dos del texto refundido gallego, ya calificado por
  quien llama («según el grado de parentesco señalado en el artículo 6.dos»). Se reutiliza el
  enumerado `IsdRelationshipGroup` del módulo estatal (ADR 012): los cuatro grupos tienen la misma
  composición en el art. 6.dos gallego y en el art. 20.2 del ISD.
- `-- preexisting_wealth`: el «patrimonio preexistente del contribuyente» del art. 10, valorado
  conforme al Impuesto sobre el Patrimonio y entregado ya resuelto (ADR 003 §4).
- `-- gross_tax`: la cuota íntegra del art. 9 gallego, tal como la publica `W5-ISD-GA-05`
  (`Galicia_isd_tariff.GaliciaIsdTariff.gross_tax`). Este *scope* no recalcula ni la base ni la
  tarifa.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 10 — `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1182-1192`

```text
###### Artículo 10. Cuota tributaria.

La cuota tributaria por el impuesto sobre sucesiones y donaciones se obtendrá aplicando a la cuota íntegra el coeficiente multiplicador que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco señalado en el artículo 6.dos del presente texto refundido:

|  |  |  |  |
| --- | --- | --- | --- |
| Patrimonio preexistente – Euros | I y II | III | IV |
| De 0 a 402.678,11 | 1 | 1,5882 | 2 |
| De más de 402.678,11 a 2.007.380,43 | 1 | 1,6676 | 2,1 |
| De más de 2.007.380,43 a 4.020.770,98 | 1 | 1,7471 | 2,2 |
| Más de 4.020.770,98 | 1 | 1,9059 | 2,4 |
```

### Artículo 11 — `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:1194-1196`

```text
###### Artículo 11. Deducciones en la cuota tributaria.

En las adquisiciones mortis causa por sujetos pasivos incluidos en el Grupo I del artículo 6.Dos del presente texto refundido, incluidas las cantidades percibidas por las personas beneficiarias de seguros sobre la vida, se practicará una deducción del 99 % del importe de la cuota.
```

### Artículo 6, apartado Dos — `sources/ccaa/2026/galicia/BOE-A-2011-18161.md:757-767`

```text
Dos. Reducción por parentesco.

En las adquisiciones por causa de muerte, incluidas las de los beneficiarios de pólizas de seguros de vida, por razón de parentesco con el causante, se aplicará la reducción que corresponda de las incluidas en los siguientes grupos:

a) Grupo I: adquisiciones por descendientes y adoptados menores de 21 años, 1.000.000 de euros, más 100.000 euros por cada año menos de 21 que tenga el causahabiente, con límite de 1.500.000 euros.

b) Grupo II: adquisiciones por descendientes y adoptados de 21 años o más, cónyuges, ascendientes y adoptantes, 1.000.000 euros.

c) Grupo III: adquisiciones por colaterales de segundo y tercero grado y ascendientes y descendientes por afinidad: 25.000 euros.

d) Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.
```

### Artículo 22.2 del ISD — `sources/isd_29_1987/2026/BOE-A-1987-28141.md:490-499`

```text
2\. Si la Comunidad Autónoma no hubiese aprobado el coeficiente o la cuantía de los tramos a que se refiere el apartado anterior, o no resultase aplicable a los sujetos pasivos la normativa propia de la Comunidad, se aplicará el que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco, señalado en el artículo 20:

|  |  |  |  |
| --- | --- | --- | --- |
| Patrimonio preexistente – Euros | Grupos del artículo 20 | Grupos del artículo 20 | Grupos del artículo 20 |
| Patrimonio preexistente – Euros | I y II | III | IV |
| De 0 a 402.678,11 .......................................... | 1,0000 | 1,5882 | 2,0000 |
| De más de 402.678,11 a 2.007.380,43...... | 1,0500 | 1,6676 | 2,1000 |
| De más de 2.007.380,43 a 4.020.770,98... | 1,1000 | 1,7471 | 2,2000 |
| Más de 4.020.770,98...................................... | 1,2000 | 1,9059 | 2,4000 |
```

### Artículo 48 de la Ley 22/2009 — `sources/aux/2026/BOE-A-2009-20375.md:1288-1294`

```text
b) Tarifa del impuesto.

c) Cuantías y coeficientes del patrimonio preexistente.

d) Deducciones y bonificaciones de la cuota.

Las deducciones y bonificaciones aprobadas por las Comunidades Autónomas resultarán, en todo caso, compatibles con las deducciones y bonificaciones establecidas en la normativa estatal reguladora del impuesto y no podrán suponer una modificación de las mismas. Estas deducciones y bonificaciones autonómicas se aplicarán con posterioridad a las reguladas por la normativa del Estado.
```

## 2. La tabla del art. 10, leída como cuatro tramos y doce coeficientes

Cada fila de la tabla tiene un límite inferior y uno superior, y las tres columnas de coeficiente
de los grupos. La lectura del intervalo no se decide por olfato: **cada fila posterior a la primera
escribe «De más de» su límite inferior**, de modo que el importe exactamente igual al límite queda
en la fila de arriba, que lo cierra con la conjunción «a» (ADR 003 §1.2, punto 1: la cláusula
contigua cierra el extremo y no hay nada que interpretar). La última fila («Más de 4.020.770,98») no
tiene techo.

| Fila del BOE | I y II | III | IV | Intervalo de `preexisting_wealth` |
| :--- | ---: | ---: | ---: | :--- |
| De 0 a 402.678,11 | 1 | 1,5882 | 2 | `$0.00 ≤ W ≤ $402,678.11` |
| De más de 402.678,11 a 2.007.380,43 | 1 | 1,6676 | 2,1 | `$402,678.11 < W ≤ $2,007,380.43` |
| De más de 2.007.380,43 a 4.020.770,98 | 1 | 1,7471 | 2,2 | `$2,007,380.43 < W ≤ $4,020,770.98` |
| Más de 4.020.770,98 | 1 | 1,9059 | 2,4 | `$4,020,770.98 < W` |

Consecuencia que usan los tests: los tres umbrales de patrimonio preexistentes son
`$402,678.11`, `$2,007,380.43` y `$4,020,770.98`, y en cada uno de ellos el coeficiente **no cambia**
al pasar de `u-0.01` a `u`, y **sí cambia** al pasar a `u+0.01`. La tripleta se prueba en los grupos
III y IV, que son los que discriminan; en los grupos I y II la tripleta da el mismo `1.0` a los dos
lados, y esa constancia es justamente la igualdad que el ticket manda fijar.

Los doce coeficientes del cuadro, y ninguna otra cifra, son los esperados: `1` (una vez por cada uno
de los cuatro tramos, compartido por los grupos I y II), `1,5882`, `1,6676`, `1,7471` y `1,9059`
(grupo III) y `2`, `2,1`, `2,2` y `2,4` (grupo IV).

La tabla estatal del art. 22.2 sirve de contraste y no se aplica: sus columnas III y IV coinciden
coeficiente a coeficiente con las gallegas (`1,5882/1,6676/1,7471/1,9059` y `2,0000/2,1000/2,2000/2,4000`),
y la única diferencia está en la columna de los grupos I y II, que en Galicia es `1` en los cuatro
tramos y en el Estado pasa de `1,0000` a `1,2000`. El módulo no elige entre las dos tablas —no recibe
la bandera de coeficientes autonómicos aprobados que el art. 22.2 necesita—: aplica siempre la
gallega, y eso es lo que fijan los casos de §5 y §6.

## 3. Convenciones con las que se calculan los valores esperados

- **El coeficiente no se redondea.** La tabla ya está expresada con cuatro decimales como máximo, y
  `money * decimal` redondea el importe, no el tipo (ADR 003 §3.e.3). `1` se espera como `1.0` y
  `2,1` como `2.1`, sin completar a cuatro decimales ni recortar.
- **Un solo redondeo hacia `money`** (ADR 003 §3.d, punto 4): `tax_liability` es **un** producto
  `gross_tax * multiplier_coefficient`; no hay dos productos ni dos divisiones encadenados sobre
  `money`, y el redondeo es el nativo de `money` en Catala 1.3.2 — al céntimo más próximo y, en el
  empate exacto, alejándose de cero (`src/core/fiscal_types.catala_en.md` §4). Los casos de §7
  incluyen cinco empates exactos en el tercer decimal (`X.XX5`), que es donde el redondeo bancario
  daría otro importe.
- **Sin suelo `$0` en este módulo.** El suelo de ADR 003 §4.1 protege las **deducciones en cuota** y
  cada sumando de una minoración; aquí no hay ninguna: el art. 10 gallego no reproduce la regla de
  reducción del exceso del párrafo segundo del art. 22.2 del ISD, de modo que `tax_liability` es el
  producto y nada más. El precedente fusionado dice lo mismo: en
  `Isd_state_tariff_and_tax.IsdMultiplierCoefficient` el suelo envuelve la **minoración**
  (`Money.max of $0, (tax_with_multiplier - excess_reduction)`) y no el producto
  (`tax_with_multiplier`). Por eso una `gross_tax` negativa conserva su signo (§8) en vez de
  acotarse, y no se inventa una regla que la ley no escribe (`AGENTS.md` §1.1).
- **Patrimonio preexistente negativo**: la primera fila de la tabla se cierra por arriba (`≤
  $402,678.11`) y no por abajo, así que un importe por debajo de `$0` resuelve a la primera fila. No
  es un supuesto regulado sino un dato fuera de dominio, que es precondición del llamador (ADR 003
  §4): el módulo no lo corrige ni inventa un resultado, y el caso documenta la clase de entrada, no
  una hipótesis legal. El mismo criterio sigue el *scope* estatal fusionado
  (`preexisting_wealth <= $402,678.11` para el primer tramo).
- **Los grupos son los del art. 6.dos** y se reutiliza `IsdRelationshipGroup` (ADR 012): la
  composición de los cuatro grupos es la del art. 20.2 del ISD y las cuantías de la reducción, que
  son lo único que cambia en Galicia, no entran en este *scope*.
- **La cuota íntegra es una entrada**, no se recalcula: llega de `Galicia_isd_tariff` (`W5-ISD-GA-05`).
  Todos los casos de §6 fijan una `gross_tax` redonda y comprueban el producto, no la tarifa.

## 4. Fronteras del patrimonio preexistente en el *scope* del coeficiente

Los importes de patrimonio preexistente que se prueban, con su coeficiente deducido de §2:

| Caso | `pre-existing_wealth` | Grupo III | Grupo IV |
| :--- | ---: | ---: | ---: |
| Primer tramo, suelo | `$0.00` | 1,5882 | 2,0 |
| Primer tramo, un céntimo | `$0.01` | 1,5882 | 2,0 |
| Primer tramo, techo − 0,01 | `$402,678.10` | 1,5882 | 2,0 |
| Primer tramo, techo exacto | `$402,678.11` | 1,5882 | 2,0 |
| Segundo tramo, suelo + 0,01 | `$402,678.12` | 1,6676 | 2,1 |
| Segundo tramo, techo − 0,01 | `$2,007,380.42` | 1,6676 | 2,1 |
| Segundo tramo, techo exacto | `$2,007,380.43` | 1,6676 | 2,1 |
| Tercer tramo, suelo + 0,01 | `$2,007,380.44` | 1,7471 | 2,2 |
| Tercer tramo, techo − 0,01 | `$4,020,770.97` | 1,7471 | 2,2 |
| Tercer tramo, techo exacto | `$4,020,770.98` | 1,7471 | 2,2 |
| Cuarto tramo, suelo + 0,01 | `$4,020,770.99` | 1,9059 | 2,4 |

Cada fila es un caso independiente (`#[test]`) y su valor esperado es la celda de la tabla del art.
10; no hay ninguna operación aritmética de por medio porque el coeficiente se copia de la tabla.

## 5. Grupos I y II: el coeficiente es `1` en los cuatro tramos

Las dos primeras columnas de la tabla gallega valen `1` en las cuatro filas. Es una igualdad que hay
que fijar, no un atajo: en los grupos I y II la cuota tributaria del art. 10 coincide con la cuota
íntegra del art. 9, y el caso de cierre lo comprueba con importes (`250.000,00 × 1 = 250.000,00`).
Se prueba en los dos grupos y en los cuatro tramos, con los dos lados de cada umbral.

## 6. El cierre: `tax_liability = gross_tax × multiplier_coefficient`

Matriz de coeficientes con `gross_tax = $100,000.00` — el producto es exacto en céntimos en los doce
casos, de modo que cualquier desviación señala una tabla mal transcrita y no un redondeo:

| Grupo | Tramo | Coeficiente | `gross_tax × coeficiente` | `tax_liability` |
| :--- | :--- | ---: | ---: | ---: |
| I | 1 (W = `$0.00`) | 1,0 | 100.000,00 × 1 | `$100,000.00` |
| II | 4 (W = `$4,020,770.99`) | 1,0 | 100.000,00 × 1 | `$100,000.00` |
| III | 1 (W = `$0.00`) | 1,5882 | 100.000,00 × 1,5882 | `$158,820.00` |
| III | 2 (W = `$402,678.12`) | 1,6676 | 100.000,00 × 1,6676 | `$166,760.00` |
| III | 3 (W = `$2,007,380.44`) | 1,7471 | 100.000,00 × 1,7471 | `$174,710.00` |
| III | 4 (W = `$4,020,770.99`) | 1,9059 | 100.000,00 × 1,9059 | `$190,590.00` |
| IV | 1 (W = `$402,678.11`) | 2,0 | 100.000,00 × 2 | `$200,000.00` |
| IV | 2 (W = `$402,678.12`) | 2,1 | 100.000,00 × 2,1 | `$210,000.00` |
| IV | 3 (W = `$2,007,380.44`) | 2,2 | 100.000,00 × 2,2 | `$220,000.00` |
| IV | 4 (W = `$4,020,770.99`) | 2,4 | 100.000,00 × 2,4 | `$240,000.00` |

El límite del tramo pertenece al tramo inferior también aquí: `$402,678.11` da `158.820,00` (tramo
1) y `$402,678.12` da `166.760,00` (tramo 2); `$4,020,770.98` da `174.710,00` y `$4,020,770.99` da
`190.590,00`.

Casos de `$0` y de un céntimo de cuota íntegra: `$0.00` de `gross_tax` da `$0.00` en cualquier grupo
y tramo; `$0.01` de `gross_tax` con coeficiente `2,0` da `$0.02` (0,02 exacto) y con coeficiente
`1,5882` da `0,015882`, que redondea a `$0.02`.

## 7. Redondeo: un solo producto, al céntimo y alejándose de cero

Cinco empates exactos en el tercer decimal, donde el redondeo bancario (al par) daría otro importe y
el redondeo alejándose de cero, que es el de `money`, da el esperado:

| Caso | Operación | Exacto | Esperado | Redondeo al par daría |
| :--- | :--- | ---: | ---: | ---: |
| III, tramo 1 | 25,00 × 1,5882 | 39,705 | `$39.71` | 39,70 |
| III, tramo 2 | 12,50 × 1,6676 | 20,845 | `$20.85` | 20,84 |
| III, tramo 3 | 150,00 × 1,7471 | 262,065 | `$262.07` | 262,06 |
| III, tramo 4 | 150,00 × 1,9059 | 285,885 | `$285.89` | 285,88 |
| IV, tramo 2 | 0,05 × 2,1 | 0,105 | `$0.11` | 0,10 |

Y cuatro redondeos que no son empate, para fijar que se redondea al céntimo más próximo y no se
trunca: `1.234,56 × 1,5882 = 1.960,728192 → $1,960.73`; `33.333,33 × 2,1 = 69.999,993 →
$69,999.99`; `3,33 × 1,7471 = 5,817843 → $5.82`; `0,53 × 1,9059 = 1,010127 → $1.01`; y
`49,99 × 2,2 = 109,978 → $109.98`.

El caso del primer empate (`25,00 × 1,5882 = 39,705`) también descarta el doble redondeo: redondear
antes el coeficiente a dos decimales daría `25,00 × 1,59 = $39.75`, tres céntimos más.

## 8. Clases de borde declaradas: `negative_money`

El ticket declara `edge_classes: ["negative_money"]` con `edge_classes_strict: true`. La evidencia es
un importe negativo literal en las dos entradas monetarias del contrato:

- `preexisting_wealth = -$1,000.00`: fuera de dominio, resuelve a la primera fila de la tabla por su
  techo (`≤ $402,678.11`), luego el coeficiente es `1,5882` en el grupo III y `2,0` en el grupo IV.
- `gross_tax = -$1,000.00`: el producto conserva el signo, `1.000,00 × 1,5882 = 1.588,20`, es decir
  `-$1,588.20`. La razón está en §3: no hay minoración en este módulo y el suelo de ADR 003 §4.1 no
  alcanza al producto; acotarlo a `$0` sería inventar una regla (`AGENTS.md` §1.1) y además marcaría
  la cuota de una donación imposible, que no es un dato que la ley regule.

El ticket no declara divisores (`zero_divisor_fields: []`), ni listas, ni fechas: el módulo no
divide, no recorre ninguna lista y no recibe ninguna fecha, así que las clases `zero_divisor`,
`empty_and_singleton_list` y `boundary_dates` no tienen entrada sobre la que acreditarse.

## 9. Lo que el texto no manda y este módulo, por tanto, no hace

- **No hay cadena de excepciones que probar.** La `catala-metadata` congelada no declara ningún
  `label` ni ningún `exception` en los dos *scopes*, y el art. 10 no la necesita: las cuatro filas de
  la tabla son disjuntas por construcción (cada una escribe «más de» su límite inferior) y no hay
  ningún supuesto que prevalezca sobre otro. La única prelación que los textos auxiliares traen es la
  del art. 48 de la Ley 22/2009 —las deducciones y bonificaciones autonómicas se aplican «con
  posterioridad» a las estatales—, que ordena **deducciones**, y este *scope* no calcula ninguna.
- **No se aplica el art. 11.** Su deducción del 99 % de la cuota alcanza solo a «las adquisiciones
  mortis causa por sujetos pasivos incluidos en el Grupo I», y este *scope* calcula la cuota de la
  donación: no recibe ningún dato de tipo de adquisición ni del causante, y el fragmento del Planner
  declara el art. 11 en `out_of_scope`. Los casos del grupo I lo fijan por contraste: con coeficiente
  `1`, `tax_liability` es **igual** a `gross_tax` (`$250,000.00` de cuota íntegra dan
  `$250,000.00`), no el 1 % de ella.
- **No se aplica la reducción del exceso del art. 22.2 del ISD.** Esa regla («la cuota tributaria así
  obtenida no podrá ser inferior a la que resultaría de aplicar a la misma cuota íntegra el
  coeficiente multiplicador inmediato inferior») es del texto estatal y la tabla gallega no la
  reproduce. El caso que la discrimina: grupo III, `gross_tax = $10,000,000.00` y
  `preexisting_wealth = $2,100,000.00`. Con el art. 10 gallego, `10.000.000,00 × 1,7471 =
  $17,471,000.00`. Con la regla estatal, la diferencia de coeficientes contra el tramo inferior
  (`1,7471 − 1,6676 = 0,0795`) por la cuota íntegra da `795.000,00`, el exceso de patrimonio sobre
  el techo inferior es `2.100.000,00 − 2.007.380,43 = 92.619,57`, y la reducción resultante
  `795.000,00 − 92.619,57 = 702.380,43` dejaría `16.768.619,57`. El esperado es el primero.

## 10. Trazabilidad de los umbrales del backlog

| Umbral | Naturaleza | Casos de este fichero |
| :--- | :--- | :--- |
| `$0` | importe (suelo de la tabla) | primer tramo de los cuatro grupos en `$0.00` y `$0.01`; `gross_tax` de `$0.00` en los dos grupos de cierre |
| `$402,678.11` | importe (techo del primer tramo) | `$402,678.10`, `$402,678.11` y `$402,678.12` en III y IV, y `$402,678.11`/`$402,678.12` en I y II; en el cierre, `$158,820.00` y `$166,760.00` |
| `$2,007,380.43` | importe (techo del segundo tramo) | `$2,007,380.42`, `$2,007,380.43` y `$2,007,380.44` en III y IV, y el par de I y II; en el cierre, `$166,760.00` y `$174,710.00` |
| `$4,020,770.98` | importe (techo del tercer tramo) | `$4,020,770.97`, `$4,020,770.98` y `$4,020,770.99` en III y IV, y el par de I y II; en el cierre, `$174,710.00` y `$190,590.00` |
| `1` | coeficiente (grupos I y II) | los ocho casos de §5 en cada grupo, más las dos igualdades de cierre (`$250,000.00`) |
| `1,5882` | coeficiente (III, tramo 1) | `$0.00`, `$0.01`, `$402,678.10` y `$402,678.11`; cierre `$158,820.00`; empate `$39.71` |
| `1,6676` | coeficiente (III, tramo 2) | `$402,678.12`, `$2,007,380.42` y `$2,007,380.43`; cierre `$166,760.00`; empate `$20.85` |
| `1,7471` | coeficiente (III, tramo 3) | `$2,007,380.44`, `$4,020,770.97` y `$4,020,770.98`; cierre `$174,710.00` y `$17,471,000.00`; empate `$262.07` |
| `1,9059` | coeficiente (III, tramo 4) | `$4,020,770.99`; cierre `$190,590.00`; empate `$285.89` |
| `2` | coeficiente (IV, tramo 1) | `$0.00`, `$0.01`, `$402,678.10` y `$402,678.11`; cierre `$200,000.00` |
| `2,1` | coeficiente (IV, tramo 2) | `$402,678.12`, `$2,007,380.42` y `$2,007,380.43`; cierre `$210,000.00`; empate `$0.11` |
| `2,2` | coeficiente (IV, tramo 3) | `$2,007,380.44`, `$4,020,770.97` y `$4,020,770.98`; cierre `$220,000.00`; redondeo `$109.98` |
| `2,4` | coeficiente (IV, tramo 4) | `$4,020,770.99`; cierre `$240,000.00` |

## 11. Los casos

### 11.1 Coeficiente del grupo III en las tres fronteras

```catala
#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_402678_10:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_402678_10:
  # Primer tramo, techo menos un céntimo: «De 0 a 402.678,11» → 1,5882.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.10
  assertion result.multiplier_coefficient = 1.5882

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_402678_11:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_402678_11:
  # Techo exacto del primer tramo: la fila siguiente dice «De más de 402.678,11», luego el
  # importe exacto pertenece a la fila de arriba → 1,5882 (ADR 003 §1.2).
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 1.5882

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_402678_12:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_402678_12:
  # Un céntimo por encima del techo: «De más de 402.678,11 a 2.007.380,43» → 1,6676.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 1.6676

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_2007380_42:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_2007380_42:
  # Segundo tramo, techo menos un céntimo → 1,6676.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.42
  assertion result.multiplier_coefficient = 1.6676

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_2007380_43:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_2007380_43:
  # Techo exacto del segundo tramo, que la fila siguiente abre con «De más de» → 1,6676.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 1.6676

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_2007380_44:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_2007380_44:
  # Tercer tramo («De más de 2.007.380,43 a 4.020.770,98») → 1,7471.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 1.7471

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_4020770_97:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_4020770_97:
  # Tercer tramo, techo menos un céntimo → 1,7471.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.97
  assertion result.multiplier_coefficient = 1.7471

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_4020770_98:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_4020770_98:
  # Techo exacto del tercer tramo: «Más de 4.020.770,98» abre el cuarto → 1,7471.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 1.7471

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_4020770_99:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_At_4020770_99:
  # Cuarto tramo, sin techo → 1,9059.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.9059
```

### 11.2 Coeficiente del grupo IV en las tres fronteras

```catala
#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_402678_10:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_402678_10:
  # Primer tramo: «De 0 a 402.678,11» → 2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.10
  assertion result.multiplier_coefficient = 2.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_402678_11:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_402678_11:
  # Techo exacto del primer tramo → 2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 2.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_402678_12:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_402678_12:
  # Segundo tramo → 2,1.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 2.1

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_2007380_42:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_2007380_42:
  # Segundo tramo, techo menos un céntimo → 2,1.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.42
  assertion result.multiplier_coefficient = 2.1

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_2007380_43:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_2007380_43:
  # Techo exacto del segundo tramo → 2,1.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 2.1

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_2007380_44:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_2007380_44:
  # Tercer tramo → 2,2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 2.2

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_4020770_97:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_4020770_97:
  # Tercer tramo, techo menos un céntimo → 2,2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.97
  assertion result.multiplier_coefficient = 2.2

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_4020770_98:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_4020770_98:
  # Techo exacto del tercer tramo → 2,2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 2.2

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_4020770_99:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_At_4020770_99:
  # Cuarto tramo, sin techo → 2,4.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 2.4
```

### 11.3 Grupo I: coeficiente `1` en los cuatro tramos

```catala
#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_Zero:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_Zero:
  # Suelo de la tabla: «De 0 a 402.678,11», columna I y II → 1.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_One_Cent:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_One_Cent:
  # Un céntimo de patrimonio preexistente sigue en el primer tramo → 1.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.01
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_402678_11:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_402678_11:
  # Techo del primer tramo → 1.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_402678_12:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_402678_12:
  # Segundo tramo: la columna I y II sigue en 1 (a diferencia del art. 22.2 estatal, 1,0500).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_2007380_43:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_2007380_43:
  # Techo del segundo tramo: 1 (el art. 22.2 estatal diría 1,0500).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_2007380_44:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_2007380_44:
  # Tercer tramo: 1 (el art. 22.2 estatal diría 1,1000).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_4020770_98:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_4020770_98:
  # Techo del tercer tramo: 1.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_4020770_99:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_I_At_4020770_99:
  # Cuarto tramo: 1 (el art. 22.2 estatal diría 1,2000).
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.0
```

### 11.4 Grupo II: coeficiente `1` en los cuatro tramos

```catala
#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_Zero:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_Zero:
  # Suelo de la tabla, columna I y II → 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_One_Cent:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_One_Cent:
  # Un céntimo sigue en el primer tramo → 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.01
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_402678_11:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_402678_11:
  # Techo del primer tramo → 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_402678_12:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_402678_12:
  # Segundo tramo: 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_2007380_43:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_2007380_43:
  # Techo del segundo tramo: 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_2007380_44:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_2007380_44:
  # Tercer tramo: 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_4020770_98:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_4020770_98:
  # Techo del tercer tramo: 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 1.0

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_4020770_99:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_II_At_4020770_99:
  # Cuarto tramo: 1.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.0
```

### 11.5 Patrimonio preexistente negativo (clase `negative_money`)

```catala
#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_Negative_Wealth:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_III_Negative_Wealth:
  # Fuera de dominio (ADR 003 §4): la primera fila se cierra por su techo, así que un importe
  # negativo resuelve a «De 0 a 402.678,11» → 1,5882 en el grupo III.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals -$1,000.00
  assertion result.multiplier_coefficient = 1.5882

#[test]
declaration scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_Negative_Wealth:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_Galicia_Isd_Multiplier_Coefficient_Group_IV_Negative_Wealth:
  # Misma lectura por techo para el grupo IV → 2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals -$1,000.00
  assertion result.multiplier_coefficient = 2.0
```

### 11.6 Cierre: grupos I y II, la cuota tributaria iguala a la íntegra

```catala
#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_I_Equals_Gross_Tax:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_I_Equals_Gross_Tax:
  # Art. 10: coeficiente 1 en el grupo I → cuota tributaria = cuota íntegra.
  # 250.000,00 × 1 = 250.000,00. No se aplica el 99 % del art. 11 (§9).
  definition result.gross_tax equals $250,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,000,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $250,000.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_II_Equals_Gross_Tax:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_II_Equals_Gross_Tax:
  # Grupo II en el último tramo: la columna I y II sigue en 1 → 250.000,00 × 1 = 250.000,00.
  definition result.gross_tax equals $250,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $250,000.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_I_Zero_Gross_Tax:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_I_Zero_Gross_Tax:
  # Cuota íntegra nula en el suelo de la tabla: 0,00 × 1 = 0,00.
  definition result.gross_tax equals $0.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00
```

### 11.7 Cierre: la matriz de coeficientes con una cuota íntegra de `$100,000.00`

```catala
#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_1:
  # Grupo III, primer tramo: 100.000,00 × 1,5882 = 158.820,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $158,820.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_At_402678_11:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_At_402678_11:
  # El techo exacto del primer tramo pertenece al tramo inferior: 100.000,00 × 1,5882 =
  # 158.820,00 (y no 166.760,00).
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $158,820.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_2:
  # Grupo III, segundo tramo: 100.000,00 × 1,6676 = 166.760,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $166,760.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_At_2007380_43:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_At_2007380_43:
  # Techo exacto del segundo tramo → 100.000,00 × 1,6676 = 166.760,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $166,760.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_3:
  # Grupo III, tercer tramo: 100.000,00 × 1,7471 = 174.710,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $174,710.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_At_4020770_98:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_At_4020770_98:
  # Techo exacto del tercer tramo → 100.000,00 × 1,7471 = 174.710,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $174,710.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_Tier_4:
  # Grupo III, cuarto tramo: 100.000,00 × 1,9059 = 190.590,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_liability = $190,590.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_1:
  # Grupo IV, primer tramo: 100.000,00 × 2 = 200.000,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $200,000.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_2:
  # Grupo IV, segundo tramo: 100.000,00 × 2,1 = 210.000,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_liability = $210,000.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_3:
  # Grupo IV, tercer tramo: 100.000,00 × 2,2 = 220.000,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_liability = $220,000.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Tier_4:
  # Grupo IV, cuarto tramo: 100.000,00 × 2,4 = 240.000,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_liability = $240,000.00
```

### 11.8 Cierre: cuota íntegra nula y de un céntimo

```catala
#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Zero_Gross_Tax:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_Zero_Gross_Tax:
  # Cuota íntegra nula con el coeficiente más alto: 0,00 × 2 = 0,00.
  definition result.gross_tax equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_One_Cent_Gross_Tax:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_IV_One_Cent_Gross_Tax:
  # Un céntimo de cuota íntegra: 0,01 × 2 = 0,02 exacto.
  definition result.gross_tax equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.02

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_One_Cent_Gross_Tax:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Group_III_One_Cent_Gross_Tax:
  # Un céntimo por el coeficiente de cuatro decimales del primer tramo: 0,01 × 1,5882 =
  # 0,015882 → 0,02 al céntimo.
  definition result.gross_tax equals $0.01
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.02
```

### 11.9 Cierre: empates exactos en el tercer decimal (redondeo alejándose de cero)

```catala
#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_1:
  # 25,00 × 1,5882 = 39,705 exacto → 39,71. El redondeo al par daría 39,70 y redondear antes el
  # coeficiente a 1,59 daría 39,75.
  definition result.gross_tax equals $25.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $39.71

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_2:
  # 12,50 × 1,6676 = 20,845 exacto → 20,85 (al par habría dado 20,84).
  definition result.gross_tax equals $12.50
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $20.85

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_3:
  # 150,00 × 1,7471 = 262,065 exacto → 262,07 (al par habría dado 262,06).
  definition result.gross_tax equals $150.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $262.07

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_III_Tier_4:
  # 150,00 × 1,9059 = 285,885 exacto → 285,89 (al par habría dado 285,88).
  definition result.gross_tax equals $150.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_liability = $285.89

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_IV_Tier_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Tie_Group_IV_Tier_2:
  # 0,05 × 2,1 = 0,105 exacto → 0,11 (al par habría dado 0,10).
  definition result.gross_tax equals $0.05
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_liability = $0.11
```

### 11.10 Cierre: redondeos que no son empate

```catala
#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_III_Tier_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_III_Tier_1:
  # 1.234,56 × 1,5882 = 1.960,728192 → 1.960,73 (al céntimo más próximo, sin truncar).
  definition result.gross_tax equals $1,234.56
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $1,960.73

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_IV_Tier_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_IV_Tier_2:
  # 33.333,33 × 2,1 = 69.999,993 → 69.999,99.
  definition result.gross_tax equals $33,333.33
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_liability = $69,999.99

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_III_Tier_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_III_Tier_3:
  # 3,33 × 1,7471 = 5,817843 → 5,82.
  definition result.gross_tax equals $3.33
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $5.82

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_III_Tier_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_III_Tier_4:
  # 0,53 × 1,9059 = 1,010127 → 1,01.
  definition result.gross_tax equals $0.53
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_liability = $1.01

#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_IV_Tier_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Rounding_Group_IV_Tier_3:
  # 49,99 × 2,2 = 109,978 → 109,98.
  definition result.gross_tax equals $49.99
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_liability = $109.98
```

### 11.11 La regla del exceso del art. 22.2 estatal no se aplica

```catala
#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_No_State_Excess_Reduction:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_No_State_Excess_Reduction:
  # Grupo III, tercer tramo, con el patrimonio preexistente 92.619,57 por encima del techo del
  # tramo inferior: 10.000.000,00 × 1,7471 = 17.471.000,00. La reducción del exceso del art. 22.2
  # del ISD dejaría 16.768.619,57; el art. 10 gallego no la reproduce (§9).
  definition result.gross_tax equals $10,000,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,100,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $17,471,000.00
```

### 11.12 Cuota íntegra negativa: el producto conserva el signo (clase `negative_money`)

```catala
#[test]
declaration scope Test_Galicia_Isd_Donation_Tax_Liability_Negative_Gross_Tax:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_Galicia_Isd_Donation_Tax_Liability_Negative_Gross_Tax:
  # Sin minoración no hay suelo del ADR 003 §4.1: 1.000,00 × 1,5882 = 1.588,20, con el signo de
  # la entrada → -1.588,20 (§8).
  definition result.gross_tax equals -$1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = -$1,588.20
```
