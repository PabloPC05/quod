> Using Bizkaia_age_deduction

# Tests (Oracle) — W2-BI-20 Deducción por edad y deducción por viudedad (Bizkaia, arts. 83 y 83 quinquies)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la `catala-metadata` congelada no reproducen la norma foral, y se
escala con el cierre JSON del ticket (`docs/ticket_reports/W2-BI-20__oracle.json`).

Texto fijado: `sources/ccaa/2026/bizkaia/NF-13-2013.md` (texto derivado del PDF oficial
`sources/ccaa/2026/bizkaia/NF-13-2013_consolidada_2026-01-01.pdf`, SHA-256 `2b7cc6bf5473…`,
consolidado a 2026-01-01; ADR 008), **artículo 83** (líneas 2308-2320) y **artículo 83 quinquies**
(líneas 2396-2406). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/bizkaia.json`, con huella
`a79788afa419b75dde6c6009b05f110bac7fa74e4b51d967961b247d3e3cc548`.

## 0. Texto de los artículos (cita literal)

### 0.1 Artículo 83 de la Norma Foral 13/2013

**Artículo 83. Deducción por edad.**

1\. Por cada contribuyente de edad superior a 65 años se aplicará una deducción de 393 euros.

En el caso de que el contribuyente tenga una edad superior a 75 años, la deducción a que se refiere el párrafo anterior será de 714 euros. La aplicación de lo dispuesto en este apartado requerirá que el o la contribuyente tenga una base imponible igual o inferior a 20.000 euros.

2\. Los y las contribuyentes mayores de 65 años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 393 euros menos el resultado de multiplicar por 0,0393 la cuantía resultante de minorar la base imponible en 20.000 euros.

3\. Los y las contribuyentes mayores de 75 años con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 714 euros menos el resultado de multiplicar por 0,0714 la cuantía resultante de minorar la base imponible en 20.000 euros.

4\. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

No obstante, en el supuesto en que se practique en la base imponible general y, en su caso, en la base imponible del ahorro, la reducción por pensiones compensatorias y anualidades por alimentos a que se refiere el artículo 69 de esta Norma Foral, ésta minorará la base imponible calculada de acuerdo con lo dispuesto en el párrafo anterior.

### 0.2 Artículo 83 quinquies de la Norma Foral 13/2013

**Artículo 83 quinquies. Deducción por viudedad.**

1\. Por cada contribuyente que sea viuda o viudo se aplicará una deducción de 200 euros.

La aplicación de esta deducción requerirá que el o la contribuyente tenga una base imponible igual o inferior a 20.000 euros.

2\. Los y las contribuyentes con una base imponible superior a 20.000 euros e inferior a 30.000 euros aplicarán una deducción de 200 euros menos el resultado de multiplicar por 0,0200 la cuantía resultante de minorar la base imponible en 20.000 euros.

3\. A los efectos del presente artículo se considerará base imponible el importe resultante de sumar las bases imponibles general y del ahorro previstas en los artículos 65 y 66 de esta Norma Foral. Cuando la base imponible general arroje saldo negativo, se computará cero a efectos del sumatorio citado anteriormente.

4\. Esta deducción es incompatible con la deducción prevista en el artículo 83 de esta Norma Foral.

## 1. Reglas de traducción aplicadas (ADR 002 y ADR 003)

| Fórmula del texto foral | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «edad superior a 65 años» (art. 83.1) y «superior a 75 años» (art. 83.1, párrafo 2.º) | 65 y 75 años cumplidos **entran**: `taxpayer_age >= 65` y `>= 75` | ADR 002 y ADR 003 §1.3, fila «mayor de N años» |
| «mayores de 65 años» y «mayores de 75 años» (arts. 83.2 y 83.3) | la misma regla: `>= 65` y `>= 75` | ADR 002 y ADR 003 §1.3 |
| «una base imponible igual o inferior a 20.000 euros» (arts. 83.1 y 83 quinquies.1) | `tax_base <= $20,000.00`: el valor exacto entra | ADR 003 §1.1, fila «igual o inferior a U» |
| «superior a 20.000 euros e inferior a 30.000 euros» (arts. 83.2, 83.3 y 83 quinquies.2) | `$20,000.00 < tax_base < $30,000.00`: los dos extremos escritos quedan fuera del tramo por la literalidad de «superior» e «inferior» | ADR 003 §1.1, filas «superior a U» e «inferior a U» |
| «393 euros menos … multiplicar por 0,0393 la cuantía resultante de minorar la base imponible en 20.000 euros» (art. 83.2) | `393 − 0,0393 × (base − 20.000)` con la cadena en `decimal` y una sola conversión a `money` | ADR 003 §3.c.1 y §3.d |
| el mismo esquema con 714 y 0,0714 (art. 83.3) y con 200 y 0,0200 (art. 83 quinquies.2) | idem | ADR 003 §3.c.1 y §3.d |
| «Por cada contribuyente que sea viuda o viudo» (art. 83 quinquies.1) | el hecho subjetivo es la puerta: con `false` no hay deducción, sea cual sea la base | lectura literal |
| toda deducción en cuota | el importe nunca es negativo: suelo `$0` en la deducción, no en la base | ADR 003 §4.1 |

### 1.1 La función que se deduce del artículo

Con `base` = base imponible del art. 83.4 ya resuelta por el llamador (suma de la general y del
ahorro, con la general negativa computada cero, minorada en la reducción del art. 69) y `edad` en
años cumplidos a la fecha de devengo (art. 84.1):

```
                  ⎧ $0.00                                          si edad < 65
                  ⎪
                  ⎪ 393,00                                        si 65 ≤ edad ≤ 74 y base ≤ 20.000,00
  deducción =     ⎨ 393,00 − 0,0393 × (base − 20.000,00)          si 65 ≤ edad ≤ 74 y 20.000,00 < base < 30.000,00
                  ⎪ 714,00                                        si edad ≥ 75 y base ≤ 20.000,00
                  ⎪ 714,00 − 0,0714 × (base − 20.000,00)          si edad ≥ 75 y 20.000,00 < base < 30.000,00
                  ⎩ $0.00                                          si base ≥ 30.000,00
```

Con `base` idéntica, la deducción por viudedad es la misma escala con 200,00 y 0,0200, y con la
puerta `widow_or_widower = false` devuelve `$0.00`.

```
                  ⎧ $0.00                                          si no es viuda o viudo
  viudedad =      ⎨ 200,00                                        si base ≤ 20.000,00
                  ⎪ 200,00 − 0,0200 × (base − 20.000,00)          si 20.000,00 < base < 30.000,00
                  ⎩ $0.00                                          si base ≥ 30.000,00
```

La última rama no la escribe la ley como tal: sale de que los apartados 2 y 3 solo alcanzan hasta
«inferior a 30.000 euros» y de que la fórmula del tramo se anula exactamente en 30.000,00 (§1.3),
de modo que el resultado negativo que daría por encima se acota en `$0` (ADR 003 §4.1).

### 1.2 La cadena de excepciones: el apartado del 75 prevalece sobre el del 65

Los apartados 2 y 3 del art. 83 se solapan sobre el mismo contribuyente (quien tiene 80 años es
«mayor de 65» y «mayor de 75»). El párrafo segundo del apartado 1 marca la prelación con la
fórmula «la deducción a que se refiere el párrafo anterior **será de 714 euros**», y el apartado 3
la repite para el tramo con minoración. El módulo tiene que modelarlo como `label` del 65 y
`exception` del 75, no como dos reglas hermanas ni con un `not (taxpayer_age >= 75)` en la regla
general (`AGENTS.md` §1.2 y ADR 003 §4.3). Los casos de §3.2 con la misma base y edades 66, 75,
76 y 80 son los que separan las dos ramas: 196,50 frente a 357,00.

No hay ninguna otra excepción que encadenar: el art. 83 quinquies.4 declara la **incompatibilidad**
con el art. 83, pero los dos apartados viven en scopes distintos del contrato congelado y la
elección entre deducciones incompatibles la hace el contribuyente, que entra como dato del
llamador (ADR 004 §2). Este fichero no puede probar esa elección y no la prueba: los dos scopes se
prueban por separado, que es todo lo que la `catala-metadata` congelada permite.

### 1.3 Los tres coeficientes son la cuantía dividida por 10.000: el tramo se cierra solo

| Artículo | Cuantía | Coeficiente | Coeficiente × 10.000,00 | Anulación |
| :--- | ---: | ---: | ---: | :--- |
| 83.2 | 393,00 | 0,0393 | 393,00 | en base 30.000,00 la deducción es exactamente 0,00 |
| 83.3 | 714,00 | 0,0714 | 714,00 | idem |
| 83 quinquies.2 | 200,00 | 0,0200 | 200,00 | idem |

Es la comprobación interna del cuadro del artículo: como el exceso máximo del tramo es
10.000,00 euros, la minoración máxima es exactamente la cuantía y la escala es continua con el
corte de 30.000,00. Los casos `*_Base_29999_99`, `*_Base_30000_00` y `*_Base_30000_01` de §3.5
prueban que no aparece ningún salto entre «tramo agotado» y «sin derecho».

Los tres coeficientes son tipos, no importes: no se prueban con literales de dinero sino en el
punto donde empiezan a aplicarse (base 20.000,01, §3.3) y donde se agotan (§3.5).

### 1.4 La escala autonómica y la columna «cuota íntegra»

Estos dos artículos **no traen escala de gravamen ni cuadro de cuota íntegra**: son deducciones
que se restan de una cuota que calcula otro módulo (`Bizkaia_tax_liability`), y los únicos
«tramos» del precepto son los dos escalones de base imponible (20.000,00 y 30.000,00), que se
prueban en sus tres literales en §3.3 y §3.5. El límite pertenece al tramo inferior (ADR 003
§1.2): 20.000,00 cobra la cuantía íntegra del párrafo del apartado 1 y 30.000,00 es el último
valor sin minoración positiva. La coherencia de la columna «cuota íntegra» del cuadro de la norma
foral y su control de cierre son del ticket de la escala y de `Fiscal_math`, y no se replican aquí,
donde no hay ninguna cuota que contrastar.

### 1.5 Las dos entradas del contrato y lo que queda fuera del scope

La `catala-metadata` congelada pide dos entradas por scope y nada más:

- `taxpayer_age` (art. 83): años cumplidos a la fecha de devengo (art. 84.1), que el llamador
  aporta ya calculados.
- `tax_base` (arts. 83.4 y 83 quinquies.3): la suma de las bases imponibles general y del ahorro
  (arts. 65 y 66), con la general negativa computada cero y minorada en la reducción del art. 69.
  No es la base liquidable y el módulo no la recompone: la recibe resuelta (ADR 003 §4.2).
- `widow_or_widower` (art. 83 quinquies.1): el hecho subjetivo, que tampoco se deduce de otro dato.

Queda fuera del scope, y por tanto no se prueba aquí, la incompatibilidad del art. 83 quinquies.4
(§1.2) y la determinación de la edad y de las bases, que son de otros módulos.

## 2. Fronteras de cada umbral declarado en el ticket

| Umbral `u` | Precepto | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- | :--- |
| 20.000,00 | arts. 83.1, 83.2, 83 quinquies.1 y .2 | cuantía íntegra | cuantía íntegra | abre la minoración lineal |
| 30.000,00 | arts. 83.2, 83.3 y 83 quinquies.2 | 0,00 | 0,00 | 0,00 (suelo `$0`) |
| 393,00 | art. 83.1 y .2, cuantía | 393,00 | 393,00 | 393,00 (§3.6: no es umbral) |
| 714,00 | art. 83.1 y .3, cuantía | 714,00 | 714,00 | 714,00 (§3.6: no es umbral) |
| 200,00 | art. 83 quinquies.1 y .2, cuantía | 200,00 | 200,00 | 200,00 (§3.6: no es umbral) |
| 65 años | arts. 83.1 y 83.2 | 64 años → 0,00 | 65 años → cuantía | 66 años → cuantía |
| 75 años | arts. 83.1 y 83.3 | 74 años → 393,00 | 75 años → 714,00 | 76 años → 714,00 |
| 0,0393 | art. 83.2 | no se aplica (base ≤ 20.000) | se aplica desde 20.000,01 | agota la cuantía en 30.000,00 |
| 0,0714 | art. 83.3 | no se aplica (base ≤ 20.000) | se aplica desde 20.000,01 | agota la cuantía en 30.000,00 |
| 0,0200 | art. 83 quinquies.2 | no se aplica (base ≤ 20.000) | se aplica desde 20.000,01 | agota la cuantía en 30.000,00 |
| $0,00 | suelo de la deducción (ADR 003 §4.1) | — | 0,00 con base negativa o fuera de tramo | 0,00 y $0,01 de base con cuantía íntegra |

## 3. Casos

Cada caso es un `#[test]` independiente sobre un scope propio, con las dos entradas del contrato
siempre presentes y la aritmética a mano en el comentario. Los nombres siguen el patrón
`Test_Oracle_Bizkaia_W2BI20_<sujeto>_<Base o Age>_<valor>`.


### 3.1 Art. 83.1 — las fronteras de edad (65 y 75) con base por debajo de 20.000,00

Base imponible de 10.000,00 euros, muy por debajo del umbral de 20.000,00, para que lo que se
mida sea la edad y no el tramo. «Edad superior a 65 años» y «superior a 75 años» se modelan
`completed_age >= 65` y `>= 75` (ADR 002 y ADR 003 §1.3, fila «mayor de N años»): el valor
exacto de la edad **entra**.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_64_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_64_Base_10000:
  # Art. 83.1: 64 años no supera los 65 (ADR 002: `>= 65`), así que no hay
  # derecho a ninguna de las dos cuantías. Deducción 0,00.
  definition result.taxpayer_age equals 64
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_65_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_65_Base_10000:
  # u de la edad: 65 años cumplidos sí supera los 65 (ADR 002 y ADR 003 §1.3)
  # → art. 83.1 párrafo 1: 393,00. La base (10.000,00) es ≤ 20.000,00, así que
  # no se aplica la minoración del apartado 2.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_10000:
  # u + 1 año: la lectura estricta («más de 65» = 66) y la del ADR 002 dan lo
  # mismo por encima de 65 → 393,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_74_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_74_Base_10000:
  # Último año que cobra la cuantía de 393,00: 74 < 75 → sigue la del art. 83.1
  # párrafo 1. Tampoco se aplica el apartado 3 (exige más de 75 años).
  definition result.taxpayer_age equals 74
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_75_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_75_Base_10000:
  # u de la segunda edad: 75 años cumplidos superan los 75 (ADR 002) → art. 83.1
  # párrafo 2, 714,00. Es el caso que discrimina `>= 75` de `> 75`.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_10000:
  # u + 1 año: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_65_Base_0:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_65_Base_0:
  # $0 es el extremo inferior de la base imponible: 0,00 ≤ 20.000,00 → cuantía
  # íntegra 393,00. El suelo de $0 es de la deducción, no de la base (ADR 003 §4.1).
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $0.00
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_75_Base_0:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_75_Base_0:
  # El mismo $0 con la cuantía de 714,00.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $0.00
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_64_Base_0:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_64_Base_0:
  # Sin edad no hay deducción ni con base 0,00: la edad es la puerta, no la base.
  definition result.taxpayer_age equals 64
  definition result.tax_base equals $0.00
  assertion result.age_deduction = $0.00
```

### 3.2 Art. 83.2 frente a art. 83.3 — la cadena de excepciones del mayor de 75

Los apartados 2 y 3 se solapan: quien tiene 80 años es «mayor de 65» y «mayor de 75». El texto
encadena el del 75 como **excepción** del del 65 («la deducción a que se refiere el párrafo
anterior será de 714 euros» para el de más de 75), no como una hermana: `AGENTS.md` §1.2 exige
`label`/`exception` y prohíbe el `not` que silencie el `Conflict`. Los tres casos con la misma
base separan las dos ramas.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_25000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_25000:
  # Art. 83.2, rama de 65: 393,00 − 0,0393 × (25.000,00 − 20.000,00)
  # = 393,00 − 0,0393 × 5.000,00 = 393,00 − 196,50 = 196,50.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $196.50
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_75_Base_25000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_75_Base_25000:
  # Art. 83.3 prevalece con 75 años: 714,00 − 0,0714 × 5.000,00
  # = 714,00 − 357,00 = 357,00. Con la rama del 65 daría 196,50.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $357.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_80_Base_25000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_80_Base_25000:
  # Mismo caso con 80 años: el apartado 3 es el que manda, 357,00, y no una
  # suma de las dos cuantías.
  definition result.taxpayer_age equals 80
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $357.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_25000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_25000:
  # u + 1 de la segunda edad en el tramo con minoración: 357,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $357.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_64_Base_25000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_64_Base_25000:
  # La base está en el tramo con minoración, pero sin la edad no hay derecho:
  # 0,00. El tramo no crea derecho propio.
  definition result.taxpayer_age equals 64
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_80_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_80_Base_10000:
  # El párrafo segundo del art. 83.1 prevalece sobre el primero también con la
  # base por debajo del umbral: 714,00 y no 393,00.
  definition result.taxpayer_age equals 80
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $714.00
```

### 3.3 Art. 83.1 («igual o inferior a 20.000 euros») — la frontera de 20.000,00

«Base imponible igual o inferior a 20.000 euros» (art. 83.1, párrafo segundo) es `<= 20.000,00`
(ADR 003 §1.1, fila «igual o inferior a U») y el apartado 2 exige «superior a 20.000 euros», que
es `> 20.000,00`. El primer céntimo del tramo con minoración mueve la deducción tan poco que,
con el redondeo único del ADR 003 §3.d, el resultado sigue siendo la cuantía íntegra: la
truncación daría 392,99, 713,99 y 199,99, de modo que estos tres casos son los que separan el
redondeo del truncamiento en el céntimo.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_19999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_19999_99:
  # u − 0,01 de la base: 19.999,99 ≤ 20.000,00 → art. 83.1, cuantía íntegra 393,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $19,999.99
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_20000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_20000_00:
  # u exacta: «igual o inferior a 20.000 euros» incluye el valor exacto (ADR 003
  # §1.1) → 393,00 y no la minoración, que valdría 393,00 igualmente pero por otra rama.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $20,000.00
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_20000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_20000_01:
  # u + 0,01 abre el art. 83.2: 393,00 − 0,0393 × 0,01 = 392,999607 → redondeo
  # único al céntimo más próximo (ADR 003 §3.d) → 393,00. Truncar daría 392,99.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $20,000.01
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_19999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_19999_99:
  # u − 0,01 con la cuantía de 75 años: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $19,999.99
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_20000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_20000_00:
  # u exacta con la cuantía de 75 años: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $20,000.00
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_20000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_20000_01:
  # u + 0,01: 714,00 − 0,0714 × 0,01 = 713,999286 → 714,00. Truncar daría 713,99.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $20,000.01
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_19999_99:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_19999_99:
  # Art. 83 quinquies.1: 19.999,99 ≤ 20.000,00 → 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $19,999.99
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_20000_00:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_20000_00:
  # Art. 83 quinquies.1, «igual o inferior a 20.000 euros»: el valor exacto entra →
  # 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.00
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_20000_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_20000_01:
  # Art. 83 quinquies.2: 200,00 − 0,0200 × 0,01 = 199,9998 → 200,00 con el redondeo
  # único. Truncar daría 199,99.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.01
  assertion result.widowhood_deduction = $200.00
```

### 3.4 Art. 83.2, 83.3 y 83 quinquies.2 — la minoración lineal dentro de (20.000, 30.000)

Las tres fórmulas son la cuantía íntegra menos el coeficiente por el exceso de base sobre
20.000,00. La cadena se calcula en `decimal` y se convierte a `money` una sola vez, al final
(ADR 003 §3.c.1 y §3.d): un `money` intermedio redondearía dos veces y los casos
`*_Base_23456_78`, `*_Base_26666_67` y `*_Base_27777_77` son los que separan las dos lecturas.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_21000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_21000:
  # 393,00 − 0,0393 × 1.000,00 = 393,00 − 39,30 = 353,70.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $21,000.00
  assertion result.age_deduction = $353.70
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_21000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_21000:
  # 714,00 − 0,0714 × 1.000,00 = 714,00 − 71,40 = 642,60.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $21,000.00
  assertion result.age_deduction = $642.60
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_21000:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_21000:
  # 200,00 − 0,0200 × 1.000,00 = 200,00 − 20,00 = 180,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $21,000.00
  assertion result.widowhood_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_22500:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_22500:
  # 0,0393 × 2.500,00 = 98,25 → 393,00 − 98,25 = 294,75.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $22,500.00
  assertion result.age_deduction = $294.75
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_22500:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_22500:
  # 0,0714 × 2.500,00 = 178,50 → 714,00 − 178,50 = 535,50.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $22,500.00
  assertion result.age_deduction = $535.50
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_22500:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_22500:
  # 0,0200 × 2.500,00 = 50,00 → 200,00 − 50,00 = 150,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $22,500.00
  assertion result.widowhood_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_23456_78:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_23456_78:
  # Exceso 3.456,78; 0,0393 × 3.456,78 = 135,851454 → 393,00 − 135,851454 =
  # 257,148546 → 257,15 en el único redondeo final.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $23,456.78
  assertion result.age_deduction = $257.15
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_23456_78:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_23456_78:
  # 0,0714 × 3.456,78 = 246,814092 → 714,00 − 246,814092 = 467,185908 → 467,19.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $23,456.78
  assertion result.age_deduction = $467.19
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_23456_78:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_23456_78:
  # 0,0200 × 3.456,78 = 69,1356 → 200,00 − 69,1356 = 130,8644 → 130,86.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $23,456.78
  assertion result.widowhood_deduction = $130.86
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_26666_67:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_26666_67:
  # 0,0393 × 6.666,67 = 262,000131 → 393,00 − 262,000131 = 130,999869 → 131,00.
  # Truncar daría 130,99: caso de control del redondeo único.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $26,666.67
  assertion result.age_deduction = $131.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_26666_67:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_26666_67:
  # 0,0714 × 6.666,67 = 476,000238 → 714,00 − 476,000238 = 237,999762 → 238,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $26,666.67
  assertion result.age_deduction = $238.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_26666_67:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_26666_67:
  # 0,0200 × 6.666,67 = 133,3334 → 200,00 − 133,3334 = 66,6666 → 66,67.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $26,666.67
  assertion result.widowhood_deduction = $66.67
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_27777_77:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_27777_77:
  # 0,0393 × 7.777,77 = 305,666361 → 393,00 − 305,666361 = 87,333639 → 87,33.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $27,777.77
  assertion result.age_deduction = $87.33
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_27777_77:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_27777_77:
  # 0,0714 × 7.777,77 = 555,332778 → 714,00 − 555,332778 = 158,667222 → 158,67.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $27,777.77
  assertion result.age_deduction = $158.67
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_27777_77:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_27777_77:
  # 0,0200 × 7.777,77 = 155,5554 → 200,00 − 155,5554 = 44,4446 → 44,44.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $27,777.77
  assertion result.widowhood_deduction = $44.44
```

### 3.5 Art. 83.2 y 83.3 («inferior a 30.000 euros») — la frontera de 30.000,00 y el suelo $0

Los apartados 2 y 3 solo alcanzan hasta «inferior a 30.000 euros», de modo que 30.000,00 y
30.000,01 quedan fuera del tramo. Los tres coeficientes son exactamente cuantía ÷ 10.000
(0,0393 × 10.000 = 393; 0,0714 × 10.000 = 714; 0,0200 × 10.000 = 200), así que la fórmula se
anula sola en 30.000,00 y por encima daría un importe negativo que la deducción no admite: el
suelo `$0` de ADR 003 §4.1. Los tres literales dan 0,00 por las dos vías, y por eso no hay
salto entre «tramo agotado» y «sin derecho».

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_29999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_29999_99:
  # u − 0,01: 393,00 − 0,0393 × 9.999,99 = 393,00 − 392,999607 = 0,000393 → 0,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $29,999.99
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_30000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_30000_00:
  # u exacta: fuera del apartado 2 («inferior a 30.000») y la fórmula da
  # 393,00 − 0,0393 × 10.000,00 = 0,00 exacto.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $30,000.00
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_30000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_30000_01:
  # u + 0,01: la fórmula daría −0,000393 y la deducción nunca es negativa
  # (ADR 003 §4.1) → 0,00. El suelo tiene que estar en la deducción.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $30,000.01
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_29999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_29999_99:
  # 714,00 − 0,0714 × 9.999,99 = 714,00 − 713,999286 = 0,000714 → 0,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $29,999.99
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_30000_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_30000_00:
  # 714,00 − 0,0714 × 10.000,00 = 0,00 exacto, y el apartado 3 ya no alcanza.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $30,000.00
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_30000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_30000_01:
  # Importe negativo de la fórmula acotado en 0,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $30,000.01
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_29999_99:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_29999_99:
  # Art. 83 quinquies.2: 200,00 − 0,0200 × 9.999,99 = 200,00 − 199,9998 = 0,0002 → 0,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $29,999.99
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_30000_00:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_30000_00:
  # 200,00 − 0,0200 × 10.000,00 = 0,00 exacto, y el apartado 2 no llega a 30.000.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_30000_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_30000_01:
  # Importe negativo de la fórmula acotado en 0,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.01
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_31000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_31000:
  # Bien dentro del tramo por encima del límite: 0,0393 × 11.000,00 = 432,30 y
  # 393,00 − 432,30 = −39,30, que la deducción acota en 0,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $31,000.00
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_45000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_45000:
  # Base muy superior al tramo: 0,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $45,000.00
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_45000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_45000:
  # Base muy superior al tramo con la cuantía de 75 años: 0,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $45,000.00
  assertion result.age_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_45000:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_45000:
  # Base muy superior al tramo en viudedad: 0,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $45,000.00
  assertion result.widowhood_deduction = $0.00
```

### 3.6 Las cuantías fijas (393,00 / 714,00 / 200,00) no son umbrales

El texto no compara la base con las cuantías: mientras la base no pase de 20.000,00 la deducción
es la cuantía íntegra, valga la base lo que valga por debajo. Estos nueve casos la sitúan en el
céntimo anterior, en el exacto y en el siguiente de cada cuantía y confirman que no hay recorte
ni umbral escondido ahí.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_392_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_392_99:
  # Base un céntimo por debajo de la cuantía: no hay recorte, 393,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $392.99
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_393_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_393_00:
  # Base igual a la cuantía: 393,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $393.00
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_393_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_393_01:
  # Base un céntimo por encima: 393,00; la cuantía no se minora con la base.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $393.01
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_713_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_713_99:
  # Cuantía de 75 años, un céntimo por debajo: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $713.99
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_714_00:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_714_00:
  # Cuantía de 75 años, base igual: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $714.00
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_714_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_714_01:
  # Cuantía de 75 años, un céntimo por encima: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $714.01
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_199_99:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_199_99:
  # Art. 83 quinquies.1, un céntimo por debajo de la cuantía: 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $199.99
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_200_00:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_200_00:
  # Base igual a la cuantía: 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $200.00
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_200_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_200_01:
  # Un céntimo por encima: 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $200.01
  assertion result.widowhood_deduction = $200.00
```

### 3.7 El suelo $0, el primer céntimo y el sujeto que no da derecho

La deducción por viudedad exige «contribuyente que sea viuda o viudo»: sin ese hecho no hay
deducción aunque la base sea mínima, y el booleano del contrato es la puerta. El primer céntimo
de base, con la base por debajo del umbral, no cambia nada.

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_False_Base_10000:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_False_Base_10000:
  # Art. 83 quinquies.1 exige ser viuda o viudo: con `false` no hay deducción, 0,00.
  definition result.widow_or_widower equals false
  definition result.tax_base equals $10,000.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_False_Base_0:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_False_Base_0:
  # Ni con base 0,00: el hecho subjetivo es la puerta, no la base.
  definition result.widow_or_widower equals false
  definition result.tax_base equals $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_True_Base_0:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_True_Base_0:
  # Con el hecho y base 0,00 → 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $0.00
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_True_Base_0_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_True_Base_0_01:
  # El primer céntimo de base: sigue en el tramo de la cuantía íntegra, 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $0.01
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_0_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_0_01:
  # El primer céntimo de base en la deducción por edad: 393,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $0.01
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_0_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_0_01:
  # El primer céntimo de base con la cuantía de 75 años: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $0.01
  assertion result.age_deduction = $714.00
```

### 3.8 `negative_money` — importes fuera de dominio

Una base imponible negativa no existe en el art. 83.4 (la general negativa se computa cero y el
ahorro no puede ser negativo), pero el contrato la admite como `money` y el módulo no puede
inventar un resultado. La lectura que se prueba es la literal: por debajo de 20.000,00 la
deducción es la cuantía íntegra, y el suelo `$0` es de la deducción, no de la base (ADR 003
§4.1: se acota la deducción y no se recorta la base, que es lo que haría un `Money.max of $0`
sobre `tax_base`).

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_65_Base_Neg_1234_56:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_65_Base_Neg_1234_56:
  # Base negativa literal −1.234,56 ≤ 20.000,00 → cuantía íntegra 393,00.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals -$1,234.56
  assertion result.age_deduction = $393.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_Neg_1234_56:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_76_Base_Neg_1234_56:
  # La misma base negativa con la cuantía de 75 años: 714,00.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals -$1,234.56
  assertion result.age_deduction = $714.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_Neg_1234_56:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_Oracle_Bizkaia_W2BI20_Widow_Base_Neg_1234_56:
  # Base negativa literal en viudedad: 200,00.
  definition result.widow_or_widower equals true
  definition result.tax_base equals -$1,234.56
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_Neg_0_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_Oracle_Bizkaia_W2BI20_Age_66_Base_Neg_0_01:
  # El negativo más pequeño: −0,01 ≤ 20.000,00 → 393,00.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals -$0.01
  assertion result.age_deduction = $393.00
```


## 4. Recuento y qué discrimina cada bloque

- **Fronteras de importe:** 20.000,00 y 30.000,00 en sus tres literales, con los tres sujetos
  (65+, 75+ y viudedad) → §3.3 y §3.5.
- **Fronteras de edad:** 64/65/66 y 74/75/76 → §3.1, y la prelación del 75 sobre el 65 → §3.2.
- **Redondeo único frente a truncamiento:** 20.000,01 (392,999607), 26.666,67 (130,999869) y
  2 × 23.456,78 con los tres coeficientes → §3.3 y §3.4.
- **Suelo `$0`:** fórmula negativa por encima de 30.000,00 y deducción de viudedad sin el hecho
  subjetivo → §3.5 y §3.7.
- **`negative_money`:** base negativa literal en los tres sujetos → §3.8.
- **Las cuantías fijas no son umbrales:** céntimo anterior, exacto y siguiente de 393,00, 714,00
  y 200,00 → §3.6.
