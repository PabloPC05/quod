> Using Murcia_single_parent_family_deduction

# Tests (Oracle) — W2-MU-14 Deducción por familia monoparental (art. 1.Dieciséis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad Autónoma de la Región de Murcia
(`sources/ccaa/2026/murcia/BOE-A-2011-10542.md`, norma `BOE-A-2011-10542`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículo 1.Dieciséis, líneas 503-522, y desde la
`catala-metadata` congelada por el Planner (huella
`4560e72ca35d6aad7c7a9e6d44a609436b154f261777d36e9c93d1da401b5ba4`). No se ha leído ni ejecutado
el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es que la implementación (o la
spec congelada) no reproduce el BOE, y se escala con el cierre JSON.

## 1. Texto de partida (cita literal, líneas 503-522)

```text
Dieciséis. Deducción por familia monoparental.

1\. Podrá aplicar una deducción de 303 euros sobre la cuota autonómica del impuesto todo contribuyente que tenga a su cargo descendientes, siempre que no conviva con cualquier otra persona ajena a los citados descendientes, salvo que se trate de ascendientes que generen el derecho a la aplicación del mínimo por ascendientes establecido en el artículo 59 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

2\. Se considerarán descendientes a los efectos de la presente deducción:

a) Los hijos menores de edad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

b) Los hijos mayores de edad con discapacidad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

c) Los descendientes a que se refieren las letras a) y b) anteriores que, sin convivir con el contribuyente, dependan económicamente de él y estén internados en centros especializados.

3\. Se asimilarán a descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación aplicable.

4\. En caso de convivencia con descendientes que no den derecho a deducción, no se perderá el derecho a la misma siempre y cuando las rentas anuales del descendiente, excluidas las exentas, no sean superiores a 8.000 euros.

5\. No tendrán derecho a esta deducción los contribuyentes cuya suma de base imponible y anualidades por alimentos exentas excedan de 35.240 euros. Las anualidades por alimentos exentas que hay computar son las percibidas por los hijos que convivan y den derecho a aplicar la deducción al contribuyente.

6\. Cuando a lo largo del ejercicio se lleve a cabo una alteración de la situación familiar por cualquier causa, a efectos de aplicación de la deducción, se entenderá que ha existido convivencia cuando tal situación se haya producido durante al menos 183 días al año.
```

## 2. La interfaz congelada y qué es asertable

La `catala-metadata` congelada declara cinco entradas (`single_parent_family`,
`dependent_descendants_income_limit_met`, `general_tax_base`, `savings_tax_base`,
`exempt_food_annuities`), dos `internal` (`income_limit_met`, `maximum_deduction`) y una salida
(`single_parent_family_deduction`).

- **Los `internal` no son asertables**: `clerk typecheck` rechaza `result.income_limit_met` con
  «is not a declared output» (misma limitación documentada en los tests del Oracle de Aragón y de
  Andalucía). Por eso el umbral de 35.240,00 euros y la cuantía de 303,00 euros se prueban **solo
  por la salida**: 303,00 cuando el contribuyente cumple y 0,00 cuando no.
- **La deducción es una cuantía fija, no un producto.** No hay porcentaje, prorrateo ni división
  en este *scope*: el apartado 1 concede «una deducción de 303 euros» al contribuyente, sin
  multiplicar por el número de descendientes a cargo ni por días de convivencia. La nota de
  redondeo del fragmento congelado lo dice igual: «La deducción es una cuantía fija: no hay
  producto ni prorrateo que redondear (ADR 003 §3.d)». Consecuencia práctica: **todas las
  aserciones de este fichero son exactas en céntimos y ningún caso puede fallar por redondeo**; el
  único discriminador numérico es la comparación con el umbral del apartado 5.
- **El suelo de `$0`** (ADR 003 §4.1) no recorta nada aquí, porque la cuantía ya es positiva y el
  caso contrario devuelve 0,00: no existe una rama que pueda producir un importe negativo.

## 3. Cuentas a mano (regla única de cálculo)

| Magnitud | Origen en el BOE | Valor | Cadena |
| :--- | :--- | ---: | :--- |
| Cuantía de la deducción | 1.Dieciséis.1: «una deducción de 303 euros» | 303,00 | constante, sin operaciones |
| Umbral de renta | 1.Dieciséis.5: «excedan de 35.240 euros» | 35.240,00 | suma de las tres entradas ≤ 35.240,00 |
| Rentas del descendiente | 1.Dieciséis.2.a) y b): «no tengan rentas anuales […] superiores a 8.000 euros» | 8.000,00 | hecho booleano del llamador |
| Convivencia | 1.Dieciséis.6: «durante al menos 183 días al año» | 183 días | hecho booleano del llamador |

**La lectura del «excedan de».** El apartado 5 no dice «supere»: dice «excedan de 35.240 euros», y
exceder es ser **estrictamente mayor**. Por tanto el límite se cumple hasta 35.240,00 **incluido**
(35.240,00 no excede de 35.240,00) y se pierde la deducción desde 35.240,01. El caso
`Test_Oracle_Murcia_W2MU14_Sum_At_Limit` es el que separa las dos lecturas: en él la suma es
exactamente 35.240,00 y el esperado es 303,00; un módulo que comparase con `<` devolvería 0,00.

**La suma del apartado 5.** «la suma de base imponible y anualidades por alimentos exentas»: la base
imponible es la general **más** la del ahorro (art. 48 y 49 LIRPF), y las anualidades exentas son un
tercer sumando, el que perciben los hijos que convivan y den derecho a la deducción (apartado 5,
párrafo segundo, y nota del fragmento congelado). Los tres sumandos entran, y los casos §5 están
construidos para que **cada uno de los tres** sea, por separado, el que lleva la suma por encima
del umbral: si el módulo se dejase cualquiera de ellos, esos casos fallarían.

**Signo de los sumandos.** La spec no acota las tres entradas a importes no negativos y el ticket
declara la clase `negative_money`. Los casos §6 comprueban que un sumando negativo **resta** de la
suma (baja el total y puede recuperar la deducción, p. ej. 40.000,00 − 4.760,00 = 35.240,00) y que
el suelo de `$0` no se aplica a la base ni a las anualidades sino solo a la deducción.

**Cómo se recorren los tres puntos de un umbral.** Para 35.240,00 euros: `u − 0,01` = 35.239,99 →
303,00; `u` = 35.240,00 → 303,00; `u + 0,01` = 35.240,01 → 0,00. El `0` se prueba en 0,00 y en
0,01 (la suma de las tres entradas a cero y con un céntimo), y el punto «por debajo de cero» en los
casos negativos de §6.

## 4. Los tres umbrales del backlog

| Umbral | Naturaleza en la spec congelada | Cómo se prueba |
| :--- | :--- | :--- |
| $35,240.00 (art. 1.Dieciséis.5) | **entrada de importe** (`general_tax_base`, `savings_tax_base`, `exempt_food_annuities`) | tres puntos reales: §4 y §5 |
| $8,000.00 (art. 1.Dieciséis.2.a y b) | **hecho booleano** `dependent_descendants_income_limit_met` | consecuencia jurídica del booleano: §7 |
| 183 días (art. 1.Dieciséis.6) | **hecho booleano** `single_parent_family` | consecuencia jurídica del booleano: §7 |

**Por qué 8.000,00 y 183 no tienen céntimos de frontera en este fichero.** La spec congelada no
declara ninguna entrada de importe para las rentas del descendiente ni ninguna entrada de días: los
reduce a los booleanos `dependent_descendants_income_limit_met` y `single_parent_family`
(`notes` del fragmento: «La condición de familia monoparental, la ausencia de rentas de los
descendientes por encima de 8.000 euros y la convivencia de al menos 183 días son hechos
acreditados del llamador»). Un test de Catala solo puede fijar entradas del *scope*, así que no
existe forma de alimentar 7.999,99, 8.000,00 u 8.000,01 euros, ni 182, 183 o 184 días: la frontera
de esos dos umbrales **no es observable desde este módulo** y lo único asertable es lo que el
contribuyente obtiene con el booleano en cada uno de sus dos valores. La especificación habría
necesitado `descendant_income` (money) y `cohabitation_days` (integer) para que la frontera fuese
una frontera de este *scope*, como sí ocurre en el módulo asturiano del art. 12.7, que recibe
`cohabitation_days_with_descendants`; se deja anotado en el cierre JSON como duda de severidad
`baja` (la spec es coherente con el BOE: no hay contradicción, solo una frontera delegada).

Los puntos del umbral de 8.000,00 euros que el llamador debe resolver por su cuenta son, en rentas
anuales excluidas las exentas del descendiente, **$7,999.99**, **$8,000.00** y **$8,000.01**: los
dos primeros no son «superiores a 8.000 euros» (el apartado 4 lo repite para los descendientes que
no dan derecho a deducción: «no sean superiores a 8.000 euros»), y el tercero sí, de modo que el
llamador entrega `false` en `dependent_descendants_income_limit_met` solo en ese último punto. En
la frontera de la convivencia, los puntos son **182**, **183** y **184** días: «al menos 183 días al
año» admite 183 (182 no llega, 184 lo pasa sin cambio de resultado), de modo que
`single_parent_family` es `false` con 182 días y `true` desde 183. Una alteración de la situación
familiar a **31 de diciembre** (|2026-12-31|) que dure 184 días arrastra la convivencia al ejercicio
siguiente: el cómputo del día es del llamador, no de este *scope*.

## 5. Art. 1.Dieciséis.5 — la suma frente a 35.240,00 euros

### 5.1 Cuadro de casos

| Caso | General | Ahorro | Anualidades | Suma | ¿Excede? | Esperado |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| `Sum_Zero` | 0,00 | 0,00 | 0,00 | 0,00 | no | $303.00 |
| `Sum_One_Cent` | 0,01 | 0,00 | 0,00 | 0,01 | no | $303.00 |
| `Sum_35_239_99` | 35.239,99 | 0,00 | 0,00 | 35.239,99 | no | $303.00 |
| `Sum_At_Limit` | 35.240,00 | 0,00 | 0,00 | 35.240,00 | **no** | $303.00 |
| `Sum_One_Cent_Over` | 35.240,01 | 0,00 | 0,00 | 35.240,01 | sí | $0.00 |
| `Sum_Savings_At_Limit` | 0,00 | 35.240,00 | 0,00 | 35.240,00 | no | $303.00 |
| `Sum_Savings_One_Cent_Over` | 0,00 | 35.240,01 | 0,00 | 35.240,01 | sí | $0.00 |
| `Sum_Annuities_At_Limit` | 0,00 | 0,00 | 35.240,00 | 35.240,00 | no | $303.00 |
| `Sum_Annuities_One_Cent_Over` | 0,00 | 0,00 | 35.240,01 | 35.240,01 | sí | $0.00 |
| `Sum_Mixed_Under` | 20.000,00 | 10.000,00 | 5.239,99 | 35.239,99 | no | $303.00 |
| `Sum_Mixed_At_Limit` | 20.000,00 | 10.000,00 | 5.240,00 | 35.240,00 | no | $303.00 |
| `Sum_Mixed_Over` | 20.000,00 | 10.000,00 | 5.240,01 | 35.240,01 | sí | $0.00 |
| `Sum_Annuities_Tip_Over` | 30.000,00 | 5.239,99 | 0,01 | 35.240,00 | no | $303.00 |
| `Sum_Savings_Tip_Over` | 35.240,00 | 0,01 | 0,00 | 35.240,01 | sí | $0.00 |
| `Sum_Far_Over` | 35.240,01 | 10.000,00 | 1.000,00 | 46.240,01 | sí | $0.00 |

El caso `Sum_Annuities_Tip_Over` es el que prueba que **las tres entradas se suman**: el céntimo de
anualidades exentas es el que lleva la suma de 35.239,99 a 35.240,00 exactos.

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Zero:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Zero:
  # Punto 0: familia monoparental acreditada, descendientes sin rentas por encima de 8.000 y las
  # tres entradas de renta a cero → suma 0,00, muy por debajo del umbral → 303,00 (apartado 1).
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_One_Cent:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_One_Cent:
  # $0,01: el céntimo de la base general no agota ningún umbral → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_35_239_99:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_35_239_99:
  # u - 0,01 = 35.239,99: no excede de 35.240 → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $35,239.99
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_At_Limit:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_At_Limit:
  # u = 35.240,00 exactos: «excedan de 35.240 euros» es ser estrictamente mayor, así que 35.240,00
  # NO excede y la deducción se aplica: 303,00. Este caso separa `<=` de `<`.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $35,240.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_One_Cent_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_One_Cent_Over:
  # u + 0,01 = 35.240,01: ya excede de 35.240 → «No tendrán derecho a esta deducción» → 0,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $35,240.01
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Savings_At_Limit:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Savings_At_Limit:
  # La base imponible es general + ahorro: con el ahorro solo, 35.240,00 exactos → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $35,240.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Savings_One_Cent_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Savings_One_Cent_Over:
  # El ahorro solo, en 35.240,01: excede → 0,00. Discrimina un módulo que olvide la base del ahorro.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $35,240.01
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Annuities_At_Limit:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Annuities_At_Limit:
  # Anualidades por alimentos exentas solas, 35.240,00 exactos → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $35,240.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Annuities_One_Cent_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Annuities_One_Cent_Over:
  # Anualidades solas en 35.240,01: excede → 0,00. Discrimina un módulo que olvide el tercer sumando.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $35,240.01
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Mixed_Under:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Mixed_Under:
  # 20.000,00 + 10.000,00 + 5.239,99 = 35.239,99 → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.exempt_food_annuities equals $5,239.99
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Mixed_At_Limit:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Mixed_At_Limit:
  # 20.000,00 + 10.000,00 + 5.240,00 = 35.240,00 exactos → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.exempt_food_annuities equals $5,240.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Mixed_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Mixed_Over:
  # 20.000,00 + 10.000,00 + 5.240,01 = 35.240,01 → excede → 0,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.exempt_food_annuities equals $5,240.01
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Annuities_Tip_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Annuities_Tip_Over:
  # 30.000,00 + 5.239,99 + 0,01 = 35.240,00 exactos: sin el céntimo de anualidades exentas la suma
  # sería 35.239,99, así que el caso prueba que los tres sumandos entran en la suma del apartado 5.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,239.99
  definition result.exempt_food_annuities equals $0.01
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Savings_Tip_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Savings_Tip_Over:
  # La base general en el umbral y un céntimo de ahorro: 35.240,01 excede → 0,00. Sin el ahorro en la
  # suma el resultado sería 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $35,240.00
  definition result.savings_tax_base equals $0.01
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Sum_Far_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Sum_Far_Over:
  # Muy por encima del umbral (46.240,01): 0,00 sin matices de céntimo.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $35,240.01
  definition result.savings_tax_base equals $10,000.00
  definition result.exempt_food_annuities equals $1,000.00
  assertion result.single_parent_family_deduction = $0.00
```

## 6. Negativos: los tres sumandos restan (`negative_money`)

La spec no acota las entradas a importes no negativos y el ticket declara la clase
`negative_money`. Un sumando negativo **baja** la suma del apartado 5, así que puede devolver la
deducción a quien la había perdido. Los casos de esta sección son los únicos del fichero con un
importe negativo literal.

| Caso | General | Ahorro | Anualidades | Suma | ¿Excede? | Esperado |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| `Neg_General_Base` | −1.000,00 | 0,00 | 0,00 | −1.000,00 | no | $303.00 |
| `Neg_General_And_Savings` | −10.000,00 | −5.000,00 | 0,00 | −15.000,00 | no | $303.00 |
| `Neg_All_Three` | −1.000,00 | −2.000,00 | −500,00 | −3.500,00 | no | $303.00 |
| `Neg_Annuities_Pull_Under` | 40.000,00 | 0,00 | −4.760,00 | 35.240,00 | no | $303.00 |
| `Neg_Annuities_Still_Over` | 40.000,00 | 0,00 | −4.759,99 | 35.240,01 | sí | $0.00 |
| `Neg_Savings_Pull_Under` | 36.000,00 | −760,00 | 0,00 | 35.240,00 | no | $303.00 |
| `Neg_Savings_Still_Over` | 36.000,00 | −759,99 | 0,00 | 35.240,01 | sí | $0.00 |
| `Neg_General_With_Gate_Closed` | −1.000,00 | 0,00 | 0,00 | −1.000,00 | no | $0.00 |

El par `Neg_Annuities_Pull_Under` / `Neg_Annuities_Still_Over` es la frontera del umbral vista desde
una anualidad negativa: −4.760,00 deja la suma exactamente en 35.240,00 (deducción) y −4.759,99 la
deja en 35.240,01 (sin deducción). El par `Neg_Savings_Pull_Under` / `Neg_Savings_Still_Over` hace
lo mismo con la base del ahorro.

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_General_Base:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_General_Base:
  # Base general negativa: la suma queda en -1.000,00, no excede el umbral y la deducción es plena.
  # El suelo de $0 (ADR 003 §4.1) actúa sobre la deducción, no sobre la base.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_General_And_Savings:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_General_And_Savings:
  # -10.000,00 + (-5.000,00) = -15.000,00 → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_All_Three:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_All_Three:
  # Los tres sumandos negativos: -1.000,00 - 2.000,00 - 500,00 = -3.500,00 → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals -$2,000.00
  definition result.exempt_food_annuities equals -$500.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_Annuities_Pull_Under:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_Annuities_Pull_Under:
  # 40.000,00 - 4.760,00 = 35.240,00 exactos → no excede → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals -$4,760.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_Annuities_Still_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_Annuities_Still_Over:
  # 40.000,00 - 4.759,99 = 35.240,01 → excede por un céntimo → 0,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals -$4,759.99
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_Savings_Pull_Under:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_Savings_Pull_Under:
  # 36.000,00 - 760,00 = 35.240,00 exactos → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals -$760.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_Savings_Still_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_Savings_Still_Over:
  # 36.000,00 - 759,99 = 35.240,01 → 0,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals -$759.99
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Neg_General_With_Gate_Closed:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Neg_General_With_Gate_Closed:
  # La suma más favorable posible (-1.000,00) no salva la deducción si no hay familia monoparental:
  # las puertas del apartado 1 y del apartado 2 mandan sobre el importe → 0,00.
  definition result.single_parent_family equals false
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

## 7. Las puertas de los apartados 1, 2 y 6: los booleanos

Las tres condiciones que no son importes llegan como hechos acreditados del llamador. El test solo
puede probar su consecuencia jurídica: con cualquiera de los dos booleanos en `false`, la deducción
es 0,00 aunque la suma de renta esté muy por debajo del umbral; con los dos en `true` y la suma en
orden, 303,00.

| Caso | `single_parent_family` | `…_income_limit_met` | Suma | Esperado | Qué prueba |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `Gate_No_Single_Parent_Family` | false | true | 0,00 | $0.00 | sin familia monoparental no hay deducción (apartado 1) |
| `Gate_Descendants_Income_Over_8000` | true | false | 0,00 | $0.00 | rentas del descendiente por encima de 8.000,00 (apartados 2 y 4) |
| `Gate_Both_Closed` | false | false | 35.240,00 | $0.00 | las dos puertas cerradas con la suma en el umbral |
| `Gate_Both_Open_Far_Over` | true | true | 50.000,00 | $0.00 | las dos puertas abiertas no salvan el umbral del apartado 5 |
| `Gate_Both_Open_At_Limit` | true | true | 35.240,00 | $303.00 | las tres condiciones juntas, con la suma en el umbral |

**El umbral de 8.000,00 euros en su frontera.** El booleano `dependent_descendants_income_limit_met`
resume los apartados 2.a), 2.b) y 4: «no tengan rentas anuales, excluidas las exentas, superiores a
8.000 euros» y «no sean superiores a 8.000 euros». Los tres puntos que el llamador debe resolver
son 7.999,99 (no superior → `true`), 8.000,00 (no superior → `true`, porque el texto dice
«superiores a 8.000» y 8.000,00 no es superior a 8.000,00) y 8.000,01 (superior → `false`). El
caso `Gate_Descendants_Income_Over_8000` fija la consecuencia del `false`; el `true` se fija en
`Gate_Both_Open_At_Limit`.

**El umbral de 183 días en su frontera.** El booleano `single_parent_family` resume los apartados
1 y 6: convivencia sin persona ajena (salvo ascendientes con derecho al mínimo por ascendientes) y,
si hay alteración de la situación familiar en el ejercicio, al menos 183 días de convivencia. Los
tres puntos que el llamador debe resolver son 182 días (`false`), 183 días (`true`: «al menos 183
días al año» lo admite) y 184 días (`true`). Los dos valores del booleano se prueban en
`Gate_No_Single_Parent_Family` (false) y `Gate_Both_Open_At_Limit` (true).

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Gate_No_Single_Parent_Family:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Gate_No_Single_Parent_Family:
  # Convive con otra persona ajena (o no alcanza los 183 días del apartado 6): la deducción del
  # apartado 1 no nace aunque la renta sea cero → 0,00.
  definition result.single_parent_family equals false
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Gate_Descendants_Income_Over_8000:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Gate_Descendants_Income_Over_8000:
  # Descendiente con rentas anuales no exentas superiores a 8.000 euros (8.000,01): no es
  # descendiente del apartado 2 y, por el apartado 4, se pierde el derecho → 0,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Gate_Both_Closed:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Gate_Both_Closed:
  # Las dos puertas cerradas con la suma justo en el umbral → 0,00 por cualquiera de las dos.
  definition result.single_parent_family equals false
  definition result.dependent_descendants_income_limit_met equals false
  definition result.general_tax_base equals $35,240.00
  definition result.savings_tax_base equals $0.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Gate_Both_Open_Far_Over:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Gate_Both_Open_Far_Over:
  # Familia monoparental acreditada y descendientes sin rentas altas, pero la suma (50.000,00) excede
  # de 35.240 → apartado 5: «No tendrán derecho a esta deducción» → 0,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU14_Gate_Both_Open_At_Limit:
  output result scope Murcia_single_parent_family_deduction.MurciaSingleParentFamilyDeduction
scope Test_Oracle_Murcia_W2MU14_Gate_Both_Open_At_Limit:
  # Las tres condiciones del artículo a la vez, con la suma en 35.240,00 exactos → 303,00.
  definition result.single_parent_family equals true
  definition result.dependent_descendants_income_limit_met equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,240.00
  definition result.exempt_food_annuities equals $0.00
  assertion result.single_parent_family_deduction = $303.00
```

## 8. Clases de entrada del ticket

- **`negative_money` (declarada):** cubierta en §6 con ocho casos y los literales
  `-$1,000.00`, `-$10,000.00`, `-$5,000.00`, `-$2,000.00`, `-$500.00`, `-$4,760.00`,
  `-$4,759.99`, `-$760.00` y `-$759.99`. Un sumando negativo resta de la suma del apartado 5 y el
  suelo de `$0` actúa solo sobre la deducción.
- **`zero_divisor`, `empty_and_singleton_list` y `boundary_dates`: no declaradas**, y este *scope*
  no tiene divisores, listas ni fechas entre sus entradas (cinco campos: tres `money` y dos
  `boolean`), así que no hay evidencia que aportar. El cómputo de los 183 días y de la fecha de
  alteración de la situación familiar es del llamador: el apartado 6 solo le pide el booleano
  `single_parent_family`.
- **Sin cadenas de excepciones.** El artículo no hace prevalecer un supuesto sobre otro con la
  técnica de `label` / `exception`: el apartado 5 no es una excepción que silencie un conflicto,
  sino una condición de acceso más, y el apartado 4 aclara que la convivencia con descendientes que
  no dan derecho a deducción **no** la hace perder si sus rentas no superan 8.000 euros (lo que la
  spec resume en `dependent_descendants_income_limit_met`). No hay ningún caso que deba devolver un
  `Conflict` y el fichero no lo espera.

## 9. Lo que este fichero no puede probar

- **Los `internal`** `income_limit_met` y `maximum_deduction`: no son asertables desde un test
  (ver §2). Se prueban por la salida.
- **La frontera de los 8.000 euros y de los 183 días como importes o días**: la spec congelada no
  declara esas entradas (ver §4).
- **El tope de la cuota autonómica**: el apartado 1 dice «sobre la cuota autonómica del impuesto»,
  pero el *scope* no recibe la cuota íntegra autonómica, así que no puede recortar la deducción a
  esa cuota. Se anota en el cierre JSON como duda de severidad `baja`: la deducción publicada es
  303,00 y el recorte, si la cuota fuese menor, queda en el llamador.
- **La acumulación de la deducción** con el resto de deducciones autonómicas murcianas: el artículo
  no la condiciona y cada *scope* publica su importe íntegro; el llamador es quien suma.
