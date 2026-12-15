> Using BalearicIslands_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-12 Deducción por nacimiento (art. 6 ter) y deducción por adopción (art. 6 quater)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo 6 ter (líneas 660-715) y artículo 6 quater
(líneas 716-759). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/illes_balears.json`, con huella
`a3eb9ebb90ef4c896c2c74ad6efb48d1b7ed9536e916b046504c4762d8651676`.

## 0. Texto de los artículos (cita literal)

**Artículo 6 ter. Deducción por nacimiento.**

1\. Por cada nacimiento de un hijo o una hija en el periodo impositivo que dé derecho a la aplicación del mínimo por descendientes previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, los contribuyentes podrán deducir de la cuota íntegra autonómica las siguientes cantidades:

a) Por el primer hijo o hija: 900 euros.

b) Por el segundo hijo o hija: 1.200 euros.

c) Por el tercer hijo o hija: 1.500 euros.

d) Por el cuarto hijo o hija y siguientes: 1.800 euros.

La aplicación de estas deducciones no puede dar como resultado una cuota líquida negativa, sin perjuicio de lo que prevén los apartados 6, 7 y 9 de este artículo.

2\. A efectos de determinar el derecho a esta deducción y el número de orden del hijo nacido, se tendrán en cuenta los hijos que convivan con el contribuyente y para los cuales se pueda aplicar el mínimo por descendientes mencionado en el apartado anterior en la fecha de devengo del impuesto, y se computarán tanto los hijos naturales como los adoptivos.

3\. La aplicación de esta deducción requiere que se verifiquen los siguientes requisitos:

a) Que el contribuyente haya sido residente fiscal en las Illes Balears el ejercicio anterior al del nacimiento.

b) Que la base imponible total no supere el importe de 52.800 euros en el caso de tributación individual y de 84.480 euros en el de tributación conjunta.

Sin embargo, en el caso de familias numerosas, o de las familias monoparentales previstas en el artículo 7.7 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, los límites de renta a los que hace referencia la letra b) anterior se incrementarán un 20 %.

Asimismo, los contribuyentes que superen los límites de renta mencionados en esta letra b) tendrán derecho a aplicar el 50 % de la deducción correspondiente.

4\. Cuando concurran dos progenitores con derecho ambos o solo uno de ellos a la deducción, y no opten por la tributación conjunta entre ellos, el importe de la deducción que corresponda a cada uno de los que tienen derecho a la deducción será del 50% de este importe.

5\. De acuerdo con el apartado anterior, en caso de que el número de hijos de cada progenitor dé lugar a la aplicación de un importe diferente, cada uno se aplicará la mitad de la deducción que le corresponda en función del número de hijos preexistente.

Si se verifica la circunstancia prevista en el párrafo anterior de este apartado y la declaración es conjunta, la deducción será la suma de la que correspondería a cada progenitor si la declaración fuera individual.

6\. Los contribuyentes con derecho a la aplicación de esta deducción pueden solicitar a la consejería competente en materia de hacienda, en los términos que se establezcan mediante una orden de la persona titular de dicha consejería, el abono anticipado de esta deducción, que será, en su caso, objeto de regularización en el momento de presentar la declaración del impuesto.

7\. En el caso de que esta deducción concurra con otras deducciones autonómicas, esta se aplicará en primer lugar.

8\. Esta deducción será incompatible con la percepción de ayudas y prestaciones públicas concedidas u otorgadas por la Comunidad Autónoma de las Illes Balears por causa de nacimiento.

**Artículo 6 quater. Deducción por adopción.**

1\. Por cada adopción en el periodo impositivo de un hijo o una hija que dé derecho a la aplicación del mínimo por descendientes previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, los contribuyentes podrán deducir de la cuota íntegra autonómica las siguientes cantidades:

a) Por el primer hijo o hija: 900 euros.

b) Por el segundo hijo o hija: 1.200 euros.

c) Por el tercer hijo o hija: 1.500 euros.

d) Por el cuarto hijo o hija y siguientes: 1.800 euros.

La aplicación de estas deducciones no puede dar como resultado una cuota líquida negativa, sin perjuicio de lo que prevén los apartados 6 y 9 de este artículo.

2\. A efectos de determinar el derecho a esta deducción y el número de orden del hijo adoptado, se tendrán en cuenta los hijos que convivan con el contribuyente y para los cuales se pueda aplicar el mínimo por descendentes mencionado en el apartado anterior en la fecha de devengo del impuesto, y se computarán tanto los hijos naturales como los adoptivos.

3\. Cuando concurran dos contribuyentes con derecho a la deducción y no opten por la tributación conjunta, el importe se prorrateará entre estos a partes iguales.

4\. De acuerdo con el apartado anterior, en caso de que el número de hijos de cada contribuyente dé lugar a la aplicación de un importe diferente, cada uno se aplicará la mitad de la deducción que les corresponda en función del número de hijos preexistente.

Si se da esta circunstancia y la declaración es conjunta, la deducción será la suma de la que correspondería a cada uno si la declaración fuera individual.

5\. La aplicación de esta deducción exigirá que la base imponible total no supere el importe de 33.000 euros en el caso de tributación individual y de 52.800 euros en el caso de tributación conjunta.

No obstante, en el caso de las familias numerosas, o de las familias monoparentales previstas en el artículo 7.7 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, los límites de renta a que hace referencia el párrafo anterior tendrán que incrementarse en un 20 %.

6\. En caso de que esta deducción concurra con otras deducciones autonómicas, esta se aplicará en primer lugar.

7\. La deducción solo se aplicará en el periodo impositivo en que se haya inscrito la adopción en el Registro Civil.

8\. Esta deducción no es aplicable en el caso de la adopción del hijo del cónyuge o de la pareja de hecho.

Asimismo, esta deducción es incompatible con la percepción de ayudas y prestaciones públicas concedidas u otorgadas por la comunidad autónoma de las Illes Balears por causa de nacimiento.

## 1. Cómo se compone cada deducción

### 1.1 Art. 6 ter (nacimiento)

1. **Art. 6 ter.1 — cuantía por orden del hijo nacido:** 900,00 / 1.200,00 / 1.500,00 / 1.800,00 euros
   por el primero, segundo, tercero y cuarto y siguientes. El apartado 2 fija el número de orden con
   los hijos que convivan con el contribuyente y den derecho al mínimo por descendientes en la fecha de
   devengo, contando naturales y adoptivos: en este *scope* el orden llega ya calculado en
   `newborn_child_order`. La cuantía **depende del orden y no del número total de hijos**: un cuarto
   hijo son 1.800,00 aunque la familia tenga exactamente cuatro.
2. **Art. 6 ter.3.b) — límite de renta del derecho:** «la base imponible total no supere el importe de
   52.800 euros en el caso de tributación individual y de 84.480 euros en el de tributación conjunta».
   La magnitud que se compara es la **base imponible total**, es decir la suma de la general y la del
   ahorro, no cada una por separado. «No supere» es una desigualdad **no estricta**: el umbral exacto
   cumple y un céntimo más, no.
3. **Art. 6 ter.3.b), párrafo segundo — límites incrementados un 20 %** para familias numerosas y para
   las monoparentales del art. 7.7 de la Ley 8/2018: 52.800,00 × 1,2 = **63.360,00** y
   84.480,00 × 1,2 = **101.376,00**.
4. **Art. 6 ter.3.b), párrafo tercero — el exceso no anula la deducción, la reduce a la mitad:**
   «los contribuyentes que superen los límites de renta mencionados en esta letra b) tendrán derecho a
   aplicar el 50 % de la deducción correspondiente». Es la diferencia más importante con el art. 6
   quater, que por encima de su límite no da nada (§1.2).
5. **Art. 6 ter.4 — 50 % por progenitor.** Con dos progenitores con derecho (o uno solo) y sin
   tributación conjunta entre ellos, «el importe de la deducción que corresponda a cada uno de los que
   tienen derecho a la deducción será del 50% de este importe»: una **fracción legal fija del 50 %**, no
   un prorrateo por el número de declarantes (la `catala-metadata` lo dice expresamente).
6. **Art. 6 ter.8 — incompatibilidad con ayudas autonómicas por causa de nacimiento:** llega como el
   booleano `regional_birth_public_aid_received`; con `true` no hay deducción.

**Fórmula que se prueba** (todo en `decimal`, una sola conversión a `money`, suelo en `$0`):

```
limit        = 52.800 | 84.480      (× 1,2 si large_family_or_single_parent_category)
income_met   = (general_tax_base + savings_tax_base) <= limit
full         = 900 | 1.200 | 1.500 | 1.800  según newborn_child_order (0 si no hay hijo)
applicable   = full
               × (1/2 si supera el límite)          art. 6 ter.3.b), párrafo tercero
               × (1/2 si both_parents_entitled_and_separate_filing)   art. 6 ter.4
               (0 si regional_birth_public_aid_received)             art. 6 ter.8
birth_deduction = máx(0, applicable) convertido a money una sola vez
```

Las dos mitades del art. 6 ter.3.b) y del art. 6 ter.4 son **factores independientes** y se componen
multiplicativamente (900,00 × 1/2 × 1/2 = 225,00): la segunda no reparte «el importe», sino «la
deducción que corresponda» al progenitor, que ya viene reducida por el exceso de renta. Es la lectura
literal y queda anotada como duda abierta en el cierre JSON por si la auditoría prefiere la lectura
alternativa (máximo de las dos mitades = 450,00).

### 1.2 Art. 6 quater (adopción)

1. **Art. 6 quater.1 — mismas cuatro cuantías** (900,00 / 1.200,00 / 1.500,00 / 1.800,00) por cada
   adopción del periodo impositivo, con el orden del apartado 2 (`adopted_child_order`).
2. **Art. 6 quater.3 — «a partes iguales»**: el importe se prorratea entre los contribuyentes con
   derecho que no tributen conjuntamente. Aquí **sí hay divisor**, `taxpayers_sharing_deduction`, y se
   protege con `Integer.max of 1, …` (ADR 003 §4.4): con 0 no se divide por cero, se entrega el importe
   íntegro.
3. **Art. 6 quater.5 — límite de renta:** 33.000,00 en individual y 52.800,00 en conjunta, con el
   incremento del 20 % para familias numerosas y monoparentales del art. 7.7 de la Ley 8/2018:
   33.000,00 × 1,2 = **39.600,00** y 52.800,00 × 1,2 = **63.360,00**.
4. **Art. 6 quater.5 no tiene cláusula del 50 %.** El precepto dice que «la aplicación de esta deducción
   exigirá que la base imponible total no supere» el límite; a diferencia del art. 6 ter.3.b) no añade
   que el exceso dé derecho a la mitad. Por encima del umbral, la deducción es **$0.00**.
5. **Art. 6 quater.8 — incompatibilidad con ayudas autonómicas** (`regional_birth_public_aid_received`)
   y **art. 6 quater.7** (solo en el periodo en que se inscribe la adopción) y la exclusión del hijo del
   cónyuge o de la pareja de hecho: los tres son hechos del llamador; el único ejercitable en el
   contrato es el booleano de ayudas.

**Fórmula que se prueba:**

```
limit        = 33.000 | 52.800      (× 1,2 si large_family_or_single_parent_category)
full         = 900 | 1.200 | 1.500 | 1.800  según adopted_child_order (0 si no hay hijo)
n            = Integer.max of (taxpayers_sharing_deduction, 1)
applicable   = full / n   si la base imponible total NO supera el límite
               $0.00      si lo supera                                    art. 6 quater.5
               $0.00      si regional_birth_public_aid_received = true     art. 6 quater.8
adoption_deduction = money de applicable, una sola conversión
```

## 2. Cuentas a mano — art. 6 ter (nacimiento)

### 2.1 Cuantía íntegra por orden del hijo nacido

| `newborn_child_order` | Cadena exacta | Esperado |
| ---: | :--- | ---: |
| 0 (sin nacimiento) | apartado 1 no da cuantía; suelo `$0` (ADR 003 §4.1) | $0.00 |
| 1 | 900 (art. 6 ter.1.a) | $900.00 |
| 2 | 1.200 (art. 6 ter.1.b) | $1,200.00 |
| 3 | 1.500 (art. 6 ter.1.c) | $1,500.00 |
| 4 | 1.800 (art. 6 ter.1.d) | $1,800.00 |
| 5 | 1.800 (art. 6 ter.1.d, «y siguientes») | $1,800.00 |

### 2.2 Límite de renta y la mitad del párrafo tercero

| Modalidad | Familia numerosa o monoparental | Límite | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | ---: | :--- | :--- | :--- |
| Individual | no | 52.800,00 | 52.799,99 → íntegra | 52.800,00 → íntegra | 52.800,01 → **mitad** |
| Conjunta | no | 84.480,00 | 84.479,99 → íntegra | 84.480,00 → íntegra | 84.480,01 → **mitad** |
| Individual | sí | 63.360,00 | 63.359,99 → íntegra | 63.360,00 → íntegra | 63.360,01 → **mitad** |
| Conjunta | sí | 101.376,00 | 101.375,99 → íntegra | 101.376,00 → íntegra | 101.376,01 → **mitad** |

Mitad de cada orden (art. 6 ter.3.b, párrafo tercero): 900,00 × 1/2 = **450,00**; 1.200,00 × 1/2 =
**600,00**; 1.500,00 × 1/2 = **750,00**; 1.800,00 × 1/2 = **900,00**.

### 2.3 Composición con la mitad del art. 6 ter.4

| Orden | Renta | ¿Cumple? | Cadena exacta | Esperado |
| ---: | :--- | :--- | :--- | ---: |
| 1 | 30.000,00 | sí | 900,00 × 1/2 | $450.00 |
| 2 | 30.000,00 | sí | 1.200,00 × 1/2 | $600.00 |
| 3 | 30.000,00 | sí | 1.500,00 × 1/2 | $750.00 |
| 4 | 30.000,00 | sí | 1.800,00 × 1/2 | $900.00 |
| 1 | **52.800,01** | no | 900,00 × 1/2 × 1/2 | **$225.00** |
| 4 | **52.800,01** | no | 1.800,00 × 1/2 × 1/2 | **$450.00** |

Las dos últimas filas son las que discriminan: quien aplique solo una de las dos mitades obtiene 450,00
y 900,00 en lugar de 225,00 y 450,00.

### 2.4 La base se mide sobre la suma de las dos bases (art. 6 ter.3.b)

| Base general | Base del ahorro | Suma | Límite ind. | ¿Cumple? | Esperado (orden 1) |
| ---: | ---: | ---: | ---: | :--- | ---: |
| 52.800,01 | −0,02 | 52.799,99 | 52.800,00 | sí | $900.00 |
| 52.800,01 | −500,00 | 52.300,01 | 52.800,00 | sí | $900.00 |
| 0,00 | 84.480,00 (conjunta) | 84.480,00 | 84.480,00 | sí | $900.00 |
| 0,00 | 84.480,01 (conjunta) | 84.480,01 | 84.480,00 | no | $450.00 |
| 52.800,01 (conjunta) | 0,00 | 52.800,01 | 84.480,00 | sí | $900.00 |

La primera fila es la clave: la base general sola supera el límite y la suma no. Quien compare la base
general devuelve 450,00 en lugar de 900,00. La negativa de la base del ahorro es la evidencia de
`negative_money`.

## 3. Cuentas a mano — art. 6 quater (adopción)

### 3.1 Límite de renta: cumplir da todo, incumplir da cero

| Modalidad | Familiar numerosa o monoparental | Límite | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | ---: | :--- | :--- | :--- |
| Individual | no | 33.000,00 | 32.999,99 → $900.00 | 33.000,00 → $900.00 | 33.000,01 → **$0.00** |
| Conjunta | no | 52.800,00 | 52.799,99 → $900.00 | 52.800,00 → $900.00 | 52.800,01 → **$0.00** |
| Individual | sí | 39.600,00 | 39.599,99 → $900.00 | 39.600,00 → $900.00 | 39.600,01 → **$0.00** |
| Conjunta | sí | 63.360,00 | 63.359,99 → $900.00 | 63.360,00 → $900.00 | 63.360,01 → **$0.00** |

### 3.2 Prorrateo «a partes iguales» (art. 6 quater.3) — un solo redondeo

| Orden | Total | `n` | Cadena exacta | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 1 | 900,00 | 2 | 900,00 ÷ 2 = 450,00 | $450.00 |
| 2 | 1.200,00 | 2 | 1.200,00 ÷ 2 = 600,00 | $600.00 |
| 3 | 1.500,00 | 3 | 1.500,00 ÷ 3 = 500,00 | $500.00 |
| 2 | 1.200,00 | 7 | 1.200,00 ÷ 7 = 171,428571… | **$171.43** |
| 3 | 1.500,00 | 7 | 1.500,00 ÷ 7 = 214,285714… | **$214.29** |
| 4 | 1.800,00 | 7 | 1.800,00 ÷ 7 = 257,142857… | **$257.14** |
| 1 | 900,00 | 2 (conjunta) | sin reparto: art. 6 quater.3 no prorratea en conjunta | **$900.00** |
| 3 | 1.500,00 | 3 (conjunta) | sin reparto: 3 × 500,00 = 1.500,00 | **$1,500.00** |
| 1 | 900,00 | **0** | divisor protegido a 1 → 900,00 ÷ 1 | **$900.00** |
| 4 | 1.800,00 | **0** | divisor protegido a 1 → 1.800,00 ÷ 1 | **$1,800.00** |

Las filas de siete separan el redondeo único al céntimo más próximo (ADR 003 §3.d: 171,43 y no 171,42)
del truncamiento. Las de `n = 0` son la evidencia de `zero_divisor`. Las filas «conjunta» existen
porque el reparto no depende solo del número de contribuyentes: el art. 6 quater.3 lo limita a la
declaración individual («y no opten por la tributación conjunta») y el art. 6 quater.4, párrafo
segundo, manda sumar en conjunta lo que cada uno tendría en individual, que con el mismo orden de
hijo es el importe íntegro.

## 4. Cadena de excepciones que el texto hace prevalecer

1. **Art. 6 ter.1 → art. 6 ter.3.b), párrafo tercero.** Superar el límite de renta no anula la
   deducción: la deja en la mitad. Con orden 1 y una base total de 52.800,01 en individual, la
   deducción es $450.00 y no $0.00 ni $900.00.
2. **Art. 6 ter.3.b), párrafo segundo → párrafo tercero.** El 20 % de la familia numerosa (o
   monoparental del art. 7.7 de la Ley 8/2018) desplaza el límite, no la cuantía: con 60.000,00 de base
   total en individual, la familia numerosa cobra íntegra ($900.00, porque 60.000,00 ≤ 63.360,00) y la
   no numerosa cobra la mitad ($450.00, porque 60.000,00 > 52.800,00).
3. **Art. 6 ter.3.b), párrafo tercero → art. 6 ter.4.** Las dos mitades se componen: 900,00 × 1/2 × 1/2
   = $225.00.
4. **Art. 6 ter.8 / art. 6 quater.8 sobre todo lo anterior.** La percepción de ayudas autonómicas por
   causa de nacimiento deja la deducción en $0.00 aunque la renta cumpla y el orden dé 1.800,00.
5. **Art. 6 quater.5 sobre el prorrateo.** El límite se comprueba antes de repartir: con orden 1,
   33.000,01 de base y `n = 3`, el resultado es $0.00 y no 300,00.
6. **Art. 6 quater.5 frente al art. 6 ter.3.b), párrafo tercero.** El silencio del art. 6 quater es
   deliberado: el mismo exceso de renta que en el nacimiento deja la mitad, en la adopción deja $0.00.

## 5. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| $33,000.00 (art. 6 quater.5, individual) | 32.999,99 → $900.00 | 33.000,00 → $900.00 | 33.000,01 → $0.00 |
| $39,600.00 (33.000 × 1,2, individual) | 39.599,99 → $900.00 | 39.600,00 → $900.00 | 39.600,01 → $0.00 |
| $52,800.00 (art. 6 ter.3.b ind. y art. 6 quater.5 conjunta) | 52.799,99 → íntegra en los dos | 52.800,00 → íntegra en los dos | 52.800,01 → mitad en el nacimiento, $0.00 en la adopción |
| $63,360.00 (52.800 × 1,2) | 63.359,99 → íntegra en los dos | 63.360,00 → íntegra en los dos | 63.360,01 → mitad / $0.00 |
| $84,480.00 (art. 6 ter.3.b, conjunta) | 84.479,99 → $900.00 | 84.480,00 → $900.00 | 84.480,01 → $450.00 |
| $101,376.00 (84.480 × 1,2, conjunta) | 101.375,99 → $900.00 | 101.376,00 → $900.00 | 101.376,01 → $450.00 |
| 50 % (art. 6 ter.3.b párrafo 3 y art. 6 ter.4) | — | 1/2 exacta: $450.00, $600.00, $750.00, $900.00 | composición: $225.00 y $450.00 |
| Órdenes 1 a 4 y «siguientes» (arts. 6 ter.1 y 6 quater.1) | 0 → $0.00 | 1, 2, 3, 4 → 900,00 / 1.200,00 / 1.500,00 / 1.800,00 | 5 → $1,800.00 |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (declarada) | `savings_tax_base = -$0.02`, `-$500.00` y `-$1.00` en los dos *scope*: la suma baja y el límite se cumple ($900.00, $600.00) |
| `zero_divisor` (declarada) | `taxpayers_sharing_deduction = 0` (art. 6 quater.3): el divisor se protege a 1 y el importe es el íntegro ($900.00 y $1,800.00) |
| `empty_and_singleton_list` (no declarada) | no aplica: ningún *input* del ticket es una lista |
| `boundary_dates` (no declarada) | no aplica: ningún *input* del ticket es una fecha; la inscripción en el Registro Civil del art. 6 quater.7 y la residencia del ejercicio anterior del art. 6 ter.3.a) llegan resueltas |

**Escala autonómica y columna «Cuota íntegra»:** no aplican a este ticket. Los arts. 6 ter y 6 quater son
deducciones de cuota con importe fijo, no tipos de gravamen ni tramos; la escala de la Comunidad y el
contraste de la columna «Cuota íntegra» del cuadro del BOE son de `W2-IB-01` (`BalearicIslands_scale`).
No hay límite de tramo que asignar al inferior en este fichero (ADR 003 §1.2 no se ejercita aquí).

## 6. Casos

### 6.1 Art. 6 ter — cuantía por orden del hijo nacido

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Order_Zero_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Order_Zero_0_00:
  # El apartado 1 da cuantía «por cada nacimiento»: sin hijo nacido no hay deducción, y toda deducción
  # en cuota se acota en $0 (ADR 003 §4.1).
  definition result.newborn_child_order equals 0
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_First_Child_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_First_Child_900_00:
  # Art. 6 ter.1.a): 900 euros por el primer hijo o hija. Renta 0,00 y familia sin categoría especial:
  # el límite de 52.800,00 se cumple con holgura.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Second_Child_1200_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Second_Child_1200_00:
  # Art. 6 ter.1.b): 1.200 euros por el segundo hijo o hija.
  definition result.newborn_child_order equals 2
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Third_Child_1500_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Third_Child_1500_00:
  # Art. 6 ter.1.c): 1.500 euros por el tercer hijo o hija.
  definition result.newborn_child_order equals 3
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Fourth_Child_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Fourth_Child_1800_00:
  # Art. 6 ter.1.d): 1.800 euros por el cuarto hijo o hija.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Fifth_Child_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Fifth_Child_1800_00:
  # Art. 6 ter.1.d): «por el cuarto hijo o hija y siguientes»: el quinto repite los 1.800,00 del cuarto.
  definition result.newborn_child_order equals 5
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Tenth_Child_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Tenth_Child_1800_00:
  # «Y siguientes» no se agota: el décimo hijo sigue dando 1.800,00 y no una cuantía acumulada.
  definition result.newborn_child_order equals 10
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $1,800.00
```

### 6.2 Art. 6 ter.3.b) — frontera de 52.800,00 en individual

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Base_Zero_Savings_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Base_Zero_Savings_Cent_900_00:
  # Frontera inferior del importe: base general 0,00 y base del ahorro 0,01; la suma cumple el límite.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_At_Limit_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_At_Limit_Minus_Cent_900_00:
  # 52.799,99 = u - 0,01 < 52.800,00: cumple y la deducción es íntegra.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_At_Limit_52800_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_At_Limit_52800_00_900_00:
  # «No supere» es no estricta: 52.800,00 exactos cumplen y la deducción es íntegra (900,00).
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Cent_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Cent_450_00:
  # 52.800,01 = u + 0,01: se supera el límite y el párrafo tercero del art. 6 ter.3.b deja la mitad.
  # 900,00 x 1/2 = 450,00. Quien anule la deducción devuelve 0,00 y quien ignore el límite, 900,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Second_Child_600_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Second_Child_600_00:
  # La mitad del párrafo tercero opera sobre la cuantía del orden: 1.200,00 x 1/2 = 600,00.
  definition result.newborn_child_order equals 2
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Third_Child_750_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Third_Child_750_00:
  # 1.500,00 x 1/2 = 750,00, por encima del límite individual.
  definition result.newborn_child_order equals 3
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Fourth_Child_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Over_Limit_Fourth_Child_900_00:
  # 1.800,00 x 1/2 = 900,00: la mitad de la cuantía del cuarto hijo coincide con la cuantía íntegra del
  # primero, así que el caso solo pasa si la reducción se aplicó.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

### 6.3 Art. 6 ter.3.b) — frontera de 84.480,00 en conjunta

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_At_Limit_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_At_Limit_Minus_Cent_900_00:
  # 84.479,99 = u - 0,01 del límite de la tributación conjunta.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $84,479.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_At_Limit_84480_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_At_Limit_84480_00_900_00:
  # 84.480,00 exactos cumplen en conjunta.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $84,480.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_Over_Limit_Cent_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_Over_Limit_Cent_450_00:
  # 84.480,01 = u + 0,01 en conjunta: la mitad de 900,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $84,480.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Threshold_Not_Applied_Joint_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Ind_Threshold_Not_Applied_Joint_900_00:
  # El umbral lo elige la modalidad y no el importe: 52.800,01 supera el límite individual y cumple el
  # de la conjunta, así que en conjunta la deducción es íntegra.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_Threshold_Not_Applied_Ind_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Joint_Threshold_Not_Applied_Ind_450_00:
  # La simétrica de la anterior: 84.480,00 es el umbral de la conjunta y no el de la individual, de modo
  # que en individual se supera el límite y la deducción queda en 450,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $84,480.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```

### 6.4 Art. 6 ter.3.b), párrafo segundo — el 20 % de familia numerosa o monoparental

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Ind_63360_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Ind_63360_Minus_Cent_900_00:
  # Límite incrementado: 52.800,00 x 1,2 = 63.360,00. Con 63.359,99 se cumple.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Ind_63360_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Ind_63360_00_900_00:
  # 63.360,00 exactos cumplen el límite incrementado.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Ind_Over_63360_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Ind_Over_63360_450_00:
  # 63.360,01 supera el límite incrementado: 900,00 x 1/2 = 450,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Between_Limits_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Between_Limits_1800_00:
  # 60.000,00 está por encima de 52.800,00 y por debajo de 63.360,00: la familia numerosa cobra los
  # 1.800,00 íntegros del cuarto hijo. Sin la categoría, el mismo caso daría 900,00.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_No_Category_Between_Limits_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_No_Category_Between_Limits_900_00:
  # El control de la fila anterior sin la categoría especial: 60.000,00 > 52.800,00 → 1.800,00 x 1/2.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Joint_101376_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Joint_101376_Minus_Cent_900_00:
  # Límite incrementado de la conjunta: 84.480,00 x 1,2 = 101.376,00. Con 101.375,99 se cumple.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $101,375.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Joint_101376_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Joint_101376_00_900_00:
  # 101.376,00 exactos cumplen el límite incrementado de la conjunta.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $101,376.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Joint_Over_101376_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Large_Joint_Over_101376_450_00:
  # 101.376,01 supera el límite incrementado de la conjunta: 900,00 x 1/2 = 450,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $101,376.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```


### 6.5 Art. 6 ter.4 — la mitad por progenitor

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_First_Child_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_First_Child_450_00:
  # Art. 6 ter.4: dos progenitores con derecho y sin conjunta → 900,00 x 1/2 = 450,00 para cada uno.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_Second_Child_600_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_Second_Child_600_00:
  # 1.200,00 x 1/2 = 600,00. Es la mitad, no un prorrateo por número de declarantes: con dos
  # declarantes el tanto sigue siendo el 50 % legal.
  definition result.newborn_child_order equals 2
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_Third_Child_750_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_Third_Child_750_00:
  # 1.500,00 x 1/2 = 750,00.
  definition result.newborn_child_order equals 3
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_Fourth_Child_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Parents_Fourth_Child_900_00:
  # 1.800,00 x 1/2 = 900,00.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Halves_Compose_225_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Halves_Compose_225_00:
  # Art. 6 ter.4 sobre el art. 6 ter.3.b), párrafo tercero: la segunda mitad reparte «la deducción que
  # corresponda», que ya viene reducida por el exceso de renta → 900,00 x 1/2 x 1/2 = 225,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Halves_Compose_Fourth_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Halves_Compose_Fourth_450_00:
  # 1.800,00 x 1/2 x 1/2 = 450,00. Si el módulo aplicara solo una de las dos mitades daría 900,00, y si
  # ignorara las dos, 1.800,00.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Halves_At_Limit_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Both_Halves_At_Limit_450_00:
  # El control en el umbral exacto: 52.800,00 cumple y solo opera la mitad del art. 6 ter.4 → 450,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```


### 6.6 Art. 6 ter.3.b) — la base imponible total y la clase `negative_money`

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Sum_Of_Bases_At_Limit_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Sum_Of_Bases_At_Limit_900_00:
  # La base general sola (52.800,01) supera el límite; la suma 52.800,01 + (-0,02) = 52.799,99 cumple,
  # y el «total» del art. 6 ter.3.b) es la suma de las dos bases → 900,00 íntegros.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals -$0.02
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Negative_Savings_500_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Negative_Savings_500_900_00:
  # Evidencia de `negative_money`: una base del ahorro de -500,00 baja la base imponible total a
  # 52.300,01 y el límite se cumple; la deducción no se anula por el signo de una base.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_All_In_Savings_At_Limit_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_All_In_Savings_At_Limit_900_00:
  # Todo en la base del ahorro: 0,00 + 84.480,00 = 84.480,00 en conjunta, el límite exacto.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $84,480.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_All_In_Savings_Over_Limit_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_All_In_Savings_Over_Limit_450_00:
  # 0,00 + 84.480,01 = 84.480,01 supera el límite de la conjunta por un céntimo → 900,00 x 1/2.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $84,480.01
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $450.00
```


### 6.7 Art. 6 ter.8 — incompatibilidad con ayudas autonómicas por nacimiento

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_0_00:
  # Art. 6 ter.8: la deducción «será incompatible con la percepción de ayudas y prestaciones públicas»
  # de la Comunidad por causa de nacimiento; con renta de sobra para el límite, la deducción es 0,00.
  definition result.newborn_child_order equals 1
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_Fourth_Child_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_Fourth_Child_0_00:
  # La incompatibilidad prevalece sobre la cuantía máxima del art. 6 ter.1.d): 1.800,00 → 0,00.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_Over_Limit_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_Over_Limit_0_00:
  # Ayuda recibida y renta por encima del límite a la vez: la incompatibilidad del apartado 8 lleva la
  # deducción a 0,00 y no a la mitad del párrafo tercero del apartado 3.b).
  definition result.newborn_child_order equals 3
  definition result.both_parents_entitled_and_separate_filing equals true
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.birth_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Not_Received_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Not_Received_1800_00:
  # El control del apartado 8: sin ayuda autonómica, el cuarto hijo cobra los 1.800,00 íntegros.
  definition result.newborn_child_order equals 4
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.birth_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_At_Limit_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsBirthDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Birth_Aid_Received_At_Limit_0_00:
  # Ayuda autonómica con la renta exactamente en el umbral: nada que deducir, 0,00.
  definition result.newborn_child_order equals 2
  definition result.both_parents_entitled_and_separate_filing equals false
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.birth_deduction = $0.00
```


### 6.8 Art. 6 quater — cuantía por orden del hijo adoptado

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Order_Zero_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Order_Zero_0_00:
  # Sin adopción en el periodo no hay orden que valorar: el apartado 1 no da cuantía y la deducción se
  # acota en $0 (ADR 003 §4.1).
  definition result.adopted_child_order equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_First_Child_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_First_Child_900_00:
  # Art. 6 quater.1.a): 900 euros por el primer hijo o hija adoptado, con un solo contribuyente.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Second_Child_1200_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Second_Child_1200_00:
  # Art. 6 quater.1.b): 1.200 euros por el segundo hijo o hija.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Third_Child_1500_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Third_Child_1500_00:
  # Art. 6 quater.1.c): 1.500 euros por el tercer hijo o hija.
  definition result.adopted_child_order equals 3
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Fourth_Child_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Fourth_Child_1800_00:
  # Art. 6 quater.1.d): 1.800 euros por el cuarto hijo o hija.
  definition result.adopted_child_order equals 4
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Sixth_Child_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Sixth_Child_1800_00:
  # «Y siguientes» (art. 6 quater.1.d): el sexto hijo adoptado sigue dando 1.800,00.
  definition result.adopted_child_order equals 6
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,800.00
```


### 6.9 Art. 6 quater.5 — frontera de 33.000,00 en individual (sin cláusula del 50 %)

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Base_Zero_Savings_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Base_Zero_Savings_Cent_900_00:
  # Frontera inferior del importe: 0,00 + 0,01 = 0,01 cumple el límite de 33.000,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_At_Limit_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_At_Limit_Minus_Cent_900_00:
  # 32.999,99 = u - 0,01: cumple el límite del art. 6 quater.5.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_At_Limit_33000_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_At_Limit_33000_00_900_00:
  # «No supere» es no estricta: 33.000,00 exactos cumplen.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Over_Limit_Cent_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Over_Limit_Cent_0_00:
  # 33.000,01 = u + 0,01. El art. 6 quater.5 no tiene el párrafo del 50 % del art. 6 ter.3.b): por
  # encima del límite la deducción es 0,00 y no 450,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Over_Limit_Fourth_Child_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Over_Limit_Fourth_Child_0_00:
  # El límite prevalece sobre la cuantía máxima: 33.000,01 con orden 4 da 0,00 y no 1.800,00 ni 900,00.
  definition result.adopted_child_order equals 4
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```


### 6.10 Art. 6 quater.5 — frontera de 52.800,00 en conjunta

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Joint_At_Limit_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Joint_At_Limit_Minus_Cent_900_00:
  # 52.799,99 = u - 0,01 del límite de la conjunta.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Joint_At_Limit_52800_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Joint_At_Limit_52800_00_900_00:
  # 52.800,00 exactos cumplen el límite de la conjunta.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Joint_Over_Limit_Cent_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Joint_Over_Limit_Cent_0_00:
  # 52.800,01 supera el límite de la conjunta: 0,00 (el art. 6 quater.5 no da la mitad).
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Threshold_Not_Applied_Joint_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Ind_Threshold_Not_Applied_Joint_900_00:
  # 33.000,01 supera el límite individual y cumple el de la conjunta (52.800,00): el umbral lo elige
  # filing_mode, no el importe → 900,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```


### 6.11 Art. 6 quater.5, párrafo segundo — el 20 % de familia numerosa o monoparental

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Ind_39600_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Ind_39600_Minus_Cent_900_00:
  # 33.000,00 x 1,2 = 39.600,00: con 39.599,99 se cumple.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Ind_39600_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Ind_39600_00_900_00:
  # 39.600,00 exactos cumplen el límite incrementado.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Ind_Over_39600_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Ind_Over_39600_0_00:
  # 39.600,01 supera el límite incrementado: 0,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Between_Limits_1200_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Between_Limits_1200_00:
  # 36.000,00 está por encima de 33.000,00 y por debajo de 39.600,00: la familia numerosa conserva los
  # 1.200,00 íntegros del segundo hijo. Sin la categoría, el mismo caso daría 0,00.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_No_Category_Between_Limits_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_No_Category_Between_Limits_0_00:
  # El control de la fila anterior sin la categoría especial: 36.000,00 > 33.000,00 → 0,00.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Joint_63360_Minus_Cent_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Joint_63360_Minus_Cent_900_00:
  # 52.800,00 x 1,2 = 63.360,00: con 63.359,99 se cumple.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Joint_63360_00_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Joint_63360_00_900_00:
  # 63.360,00 exactos cumplen el límite incrementado de la conjunta.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Joint_Over_63360_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Large_Joint_Over_63360_0_00:
  # 63.360,01 supera el límite incrementado de la conjunta: 0,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```


### 6.12 Art. 6 quater.3 — prorrateo «a partes iguales»

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Two_Taxpayers_First_450_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Two_Taxpayers_First_450_00:
  # Art. 6 quater.3: 900,00 ÷ 2 = 450,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 2
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $450.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Two_Taxpayers_Joint_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Two_Taxpayers_Joint_900_00:
  # Art. 6 quater.3 prorratea solo «cuando concurran dos contribuyentes con derecho a la deducción
  # **y no opten por la tributación conjunta**»: los mismos datos que el caso anterior con
  # `filing_mode = Joint` no se reparten. Art. 6 quater.4, párrafo segundo: la deducción conjunta es
  # «la suma de la que correspondería a cada uno si la declaración fuera individual», y con el mismo
  # orden de hijo son 450,00 + 450,00 = 900,00. Discrimina el par con el caso anterior: si el módulo
  # dividiera por el número de contribuyentes sin mirar la modalidad, aquí saldría $450.00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 2
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Three_Taxpayers_Joint_1500_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Three_Taxpayers_Joint_1500_00:
  # El mismo supuesto con tres contribuyentes con derecho y tercer hijo: en conjunta no se divide
  # 1.500,00 entre tres; 3 × 500,00 = 1.500,00 (art. 6 quater.3 y 6 quater.4, párrafo segundo).
  definition result.adopted_child_order equals 3
  definition result.taxpayers_sharing_deduction equals 3
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Two_Taxpayers_Second_600_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Two_Taxpayers_Second_600_00:
  # 1.200,00 ÷ 2 = 600,00.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 2
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Three_Taxpayers_Third_500_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Three_Taxpayers_Third_500_00:
  # 1.500,00 ÷ 3 = 500,00 exactos: el «a partes iguales» no depende del número de hijos preexistentes.
  definition result.adopted_child_order equals 3
  definition result.taxpayers_sharing_deduction equals 3
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Seven_Taxpayers_Second_171_43:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Seven_Taxpayers_Second_171_43:
  # 1.200,00 ÷ 7 = 171,428571… → redondeo único al céntimo más próximo = 171,43 (ADR 003 §3.d). Truncar
  # daría 171,42.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 7
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $171.43
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Seven_Taxpayers_Third_214_29:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Seven_Taxpayers_Third_214_29:
  # 1.500,00 ÷ 7 = 214,285714… → 214,29 (al céntimo más próximo; truncar daría 214,28).
  definition result.adopted_child_order equals 3
  definition result.taxpayers_sharing_deduction equals 7
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $214.29
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Seven_Taxpayers_Fourth_257_14:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Seven_Taxpayers_Fourth_257_14:
  # 1.800,00 ÷ 7 = 257,142857… → 257,14. Es la fila que discrimina el redondeo único: repartir en
  # money y volver a redondear da 257,13.
  definition result.adopted_child_order equals 4
  definition result.taxpayers_sharing_deduction equals 7
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $257.14
```


### 6.13 `zero_divisor` — `taxpayers_sharing_deduction = 0`

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_First_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_First_900_00:
  # El art. 6 quater.3 habla de «dos contribuyentes»: el 0 está fuera de dominio. El divisor se protege
  # con Integer.max of 1 y el importe es el íntegro (900,00 ÷ 1), nunca una división por cero (ADR 003
  # §4.4).
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 0
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_Fourth_1800_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_Fourth_1800_00:
  # La protección del divisor con la cuantía máxima: 1.800,00 ÷ 1.
  definition result.adopted_child_order equals 4
  definition result.taxpayers_sharing_deduction equals 0
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_Over_Limit_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_Over_Limit_0_00:
  # Las dos barreras juntas: divisor a 0 (protegido a 1) y base por encima del límite → 0,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 0
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_Aid_Received_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Zero_Divisor_Aid_Received_0_00:
  # La incompatibilidad del art. 6 quater.8 con el divisor a 0: 1.800,00 ÷ 1 = 1.800,00, que la ayuda
  # deja en 0,00.
  definition result.adopted_child_order equals 4
  definition result.taxpayers_sharing_deduction equals 0
  definition result.large_family_or_single_parent_category equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.adoption_deduction = $0.00
```


### 6.14 Art. 6 quater.5 — la base imponible total y la clase `negative_money`

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Sum_Of_Bases_At_Limit_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Sum_Of_Bases_At_Limit_900_00:
  # La base general sola (33.000,01) supera el límite; la suma 33.000,01 + (-0,02) = 32.999,99 cumple.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals -$0.02
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Negative_Savings_Prorated_600_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Negative_Savings_Prorated_600_00:
  # Evidencia de `negative_money` con el prorrateo: 33.000,01 + (-1,00) = 32.999,01 cumple el límite y
  # el segundo hijo se reparte entre dos contribuyentes → 1.200,00 ÷ 2 = 600,00.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 2
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals -$1.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_All_In_Savings_At_Limit_900_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_All_In_Savings_At_Limit_900_00:
  # Todo en la base del ahorro: 0,00 + 33.000,00 = 33.000,00, el límite exacto en individual.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $33,000.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_All_In_Savings_Over_Limit_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_All_In_Savings_Over_Limit_0_00:
  # 0,00 + 33.000,01 = 33.000,01 supera el límite por un céntimo → 0,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $33,000.01
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $0.00
```


### 6.15 Art. 6 quater.8 — incompatibilidad con ayudas autonómicas

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Received_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Received_0_00:
  # Art. 6 quater.8, párrafo segundo: la deducción «es incompatible con la percepción de ayudas y
  # prestaciones públicas» de la Comunidad por causa de nacimiento → 0,00.
  definition result.adopted_child_order equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Received_Fourth_Child_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Received_Fourth_Child_0_00:
  # La incompatibilidad prevalece sobre la cuantía máxima: 1.800,00 → 0,00.
  definition result.adopted_child_order equals 4
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Received_Prorated_0_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Received_Prorated_0_00:
  # Con ayuda autonómica no hay nada que prorratear: 1.200,00 ÷ 2 daría 600,00 y el resultado es 0,00.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 2
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals true
  assertion result.adoption_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Not_Received_1200_00:
  output result scope BalearicIslands_birth_and_adoption_deductions.BalearicIslandsAdoptionDeduction
scope Test_Oracle_BalearicIslands_W2IB12_Adoption_Aid_Not_Received_1200_00:
  # El control del apartado 8: sin ayuda autonómica, el segundo hijo adoptado da 1.200,00 íntegros.
  definition result.adopted_child_order equals 2
  definition result.taxpayers_sharing_deduction equals 1
  definition result.large_family_or_single_parent_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_birth_public_aid_received equals false
  assertion result.adoption_deduction = $1,200.00
```

## 7. Contraste entre los dos artículos y cobertura no aplicable

**El mismo exceso de renta no se trata igual.** Con una base imponible total de 52.800,01 en tributación
individual, el art. 6 ter (nacimiento, orden 1) devuelve **$450.00** y el art. 6 quater (adopción, orden
1) devuelve **$0.00**, porque solo el art. 6 ter.3.b), párrafo tercero, convierte el exceso en una
reducción a la mitad. Los dos casos están en §§6.2 y 6.9 y son el contraste principal de este fichero.

- **`empty_and_singleton_list`:** no aplica (`edge_classes_strict: true` en el backlog). Ningún *input*
  del ticket es una lista.
- **`boundary_dates`:** no aplica. Ningún *input* del ticket es una fecha; la residencia en las Illes
  Balears del ejercicio anterior (art. 6 ter.3.a), la inscripción en el Registro Civil (art. 6 quater.7)
  y el orden del hijo según la convivencia y el mínimo por descendientes en la fecha de devengo (arts. 6
  ter.2 y 6 quater.2) llegan resueltos por el llamador.
- **Escala autonómica:** no aplica (§5); los dos artículos son deducciones de cuota con importe fijo.
- **Art. 6 ter.5, párrafo segundo, y art. 6 quater.4, párrafo segundo:** la declaración conjunta que suma
  la deducción de dos progenitores con órdenes distintos no es expresable con la `catala-metadata`
  congelada, que solo recibe un orden y un booleano. Queda como duda en el cierre JSON.
- **Arts. 6 ter.6 y 7 y 6 quater.6:** el abono anticipado, la insuficiencia de cuota y el orden de
  prelación frente a otras deducciones autonómicas se resuelven fuera de estos *scope* (en
  `BalearicIslands_tax_liability`, W2-IB-15); aquí solo se prueba la deducción íntegra que se entrega.
