> Using Asturias_forest_certification_deduction

# Tests (Oracle) — W2-AS-17 Certificación de la gestión forestal sostenible (art. 14)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (`BOE-A-2015-945`, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), **artículo 14** completo (líneas 425-433). La interfaz que
se prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/asturias.json`, con
huella `907d5afd65829c0e055996c9f58c3fa8b242d436341c8b3ad3b9e5fd072efe89`, y la lectura de las dos
reglas que el texto no concilia sola la fija el ADR 007 §6.

## 0. Texto del artículo (cita literal)

###### Artículo 14. Deducción por certificación de la gestión forestal sostenible.

1\. Los contribuyentes que sean propietarios de montes ubicados en el territorio de la Comunidad Autónoma y que hayan obtenido certificación de la gestión forestal sostenible otorgada por la Entidad Solicitante de la Certificación Forestal Regional del Principado de Asturias o entidad equivalente, podrán aplicar una deducción del 30 por ciento de las cantidades invertidas durante el ejercicio para la obtención de la citada certificación.

2\. La base de la deducción la constituyen las cantidades invertidas durante el ejercicio en la obtención de la certificación de la gestión forestal sostenible, incluyendo todos los costes asociados al logro de la propia certificación y excluyendo las subvenciones que, en su caso, hubiese recibido el propietario de la finca para ese fin.

3\. La deducción se aplicará en el ejercicio en que se obtenga la certificación de la gestión forestal sostenible y el importe máximo será de 1.000 euros por contribuyente.

4\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción en relación con los mismos bienes y aquéllos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

## 1. Reglas de traducción aplicadas (ADR 003 y ADR 007 §6)

| Fórmula del BOE | Operador / composición | Fuente |
| :--- | :--- | :--- |
| «la base de la deducción la constituyen las cantidades invertidas … excluyendo las subvenciones» (art. 14.2) | `investment_amount - public_subsidies_for_certification`, en `decimal` y sin acotar (la base admite signo) | literal del art. 14.2; ADR 003 §4.1 (una base admite signo) |
| «una deducción del 30 por ciento» (art. 14.1) | `0.30 × base`, en `decimal` | ADR 003 §3.d.1: la cadena se arrastra en `decimal` |
| «el importe máximo será de 1.000 euros por contribuyente» (art. 14.3) | `min(30 % × base; 1.000,00)`, **antes** de repartir | ADR 007 §6 (acotar primero, prorratear después) |
| «la deducción se prorrateará por partes iguales» (art. 14.4) | `tope ÷ max(taxpayers_sharing_deduction, 1)`, en `decimal` | ADR 007 §6; ADR 003 §3.e.2 y §3.d.1 |
| conversión a `money` | **una sola** al final; `money` redondea a céntimos alejándose de cero | ADR 003 §3.d y §3.d.1 |
| toda deducción en cuota | se acota en `$0` | ADR 003 §4.1 |
| `taxpayers_sharing_deduction` = 0 (fuera de dominio) | divisor protegido a 1 con `Integer.max of (n, 1)` | convención del fragmento (`zero_divisor_fields: []`) |

La fórmula que se prueba es, por tanto:

```
base                 = investment_amount - public_subsidies_for_certification      (decimal, con signo)
deducción del 30 %   = 0.30 × base                                                  (decimal)
tope                 = min(deducción del 30 % ; 1.000,00)                           (decimal, art. 14.3)
parte por cabeza     = tope ÷ max(taxpayers_sharing_deduction, 1)                   (decimal, art. 14.4)
forest_certification_deduction = max(money(parte por cabeza) ; $0.00)               (una sola conversión)
```

### 1.1 Por qué se acota antes de repartir (ADR 007 §6)

El art. 14.3 limita el importe en 1.000 euros «por contribuyente» y el art. 14.4 prorratea «la
deducción» entre los contribuyentes con derecho **en relación con los mismos bienes**. Lo que se
reparte es una deducción referida a una certificación y a una inversión comunes, no una inversión por
cabeza: se acota en 1.000,00 el total y se divide. La lectura contraria —cada copropietario aplica su
propio tope sobre su parte de inversión— no deja nada que repartir en el art. 14.4. El caso
`Test_Oracle_Asturias_W2AS17_Share_Control_5000_Three` discrimina las dos: 1.000,00 ÷ 3 = **333,33**
frente a `min(30 % × 1.666,66…; 1.000) = 500,00` por cabeza (suma 1.500,00, por encima del máximo).

## 2. Cuentas a mano (una línea por caso)

| Caso | Inversión | Subvenciones | Base | 30 % | Tope 1.000,00 | ÷ n | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Base_Zero_Investment | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | ÷ 1 | $0.00 |
| Base_One_Cent_Investment | 0,01 | 0,00 | 0,01 | 0,003 | 0,003 | ÷ 1 | $0.00 |
| Base_One_Euro | 1,00 | 0,00 | 1,00 | 0,30 | 0,30 | ÷ 1 | $0.30 |
| Base_Half_Cent_Rounding | 0,05 | 0,00 | 0,05 | 0,015 | 0,015 | ÷ 1 | $0.02 |
| Base_45_Mills_Rounding | 0,15 | 0,00 | 0,15 | 0,045 | 0,045 | ÷ 1 | $0.05 |
| Thirty_Percent_Of_100 | 100,00 | 0,00 | 100,00 | 30,00 | 30,00 | ÷ 1 | $30.00 |
| Thirty_Percent_Of_1000 | 1.000,00 | 0,00 | 1.000,00 | 300,00 | 300,00 | ÷ 1 | $300.00 |
| Subsidy_Excluded_450 | 2.000,00 | 500,00 | 1.500,00 | 450,00 | 450,00 | ÷ 1 | $450.00 |
| Subsidy_Equals_Investment_Zero | 2.000,00 | 2.000,00 | 0,00 | 0,00 | 0,00 | ÷ 1 | $0.00 |
| Subsidy_Above_Investment_Zero | 2.000,00 | 2.000,01 | −0,01 | −0,003 | −0,003 | ÷ 1 | $0.00 |
| Negative_Investment_Zero | −1.000,00 | 0,00 | −1.000,00 | −300,00 | −300,00 | ÷ 1 | $0.00 |
| Negative_Subsidy_Raises_Base | 1.000,00 | −500,00 | 1.500,00 | 450,00 | 450,00 | ÷ 1 | $450.00 |
| Cap_Control_5000 | 5.000,00 | 0,00 | 5.000,00 | 1.500,00 | **1.000,00** | ÷ 1 | $1,000.00 |
| Cap_5000_Subsidy_1000 | 5.000,00 | 1.000,00 | 4.000,00 | 1.200,00 | **1.000,00** | ÷ 1 | $1,000.00 |
| Cap_Below_3333_30 | 3.333,30 | 0,00 | 3.333,30 | 999,99 | 999,99 | ÷ 1 | $999.99 |
| Cap_Below_Rounding_3333_31 | 3.333,31 | 0,00 | 3.333,31 | 999,993 | 999,993 | ÷ 1 | $999.99 |
| Cap_Rounding_3333_33 | 3.333,33 | 0,00 | 3.333,33 | 999,999 | 999,999 | ÷ 1 | $1,000.00 |
| Cap_Bites_3333_34 | 3.333,34 | 0,00 | 3.333,34 | 1.000,002 | **1.000,00** | ÷ 1 | $1,000.00 |
| Cap_Above_3333_35 | 3.333,35 | 0,00 | 3.333,35 | 1.000,005 | **1.000,00** | ÷ 1 | $1,000.00 |
| Share_Control_2000_Two | 2.000,00 | 0,00 | 2.000,00 | 600,00 | 600,00 | ÷ 2 | $300.00 |
| Share_Control_5000_Three | 5.000,00 | 0,00 | 5.000,00 | 1.500,00 | **1.000,00** | ÷ 3 | $333.33 |
| Share_2000_One | 2.000,00 | 0,00 | 2.000,00 | 600,00 | 600,00 | ÷ 1 | $600.00 |
| Share_2000_Four | 2.000,00 | 0,00 | 2.000,00 | 600,00 | 600,00 | ÷ 4 | $150.00 |
| Share_2000_Seven | 2.000,00 | 0,00 | 2.000,00 | 600,00 | 600,00 | ÷ 7 | $85.71 |
| Share_Cap_5000_Seven | 5.000,00 | 0,00 | 5.000,00 | 1.500,00 | **1.000,00** | ÷ 7 | $142.86 |
| Share_Cap_5000_Six | 5.000,00 | 0,00 | 5.000,00 | 1.500,00 | **1.000,00** | ÷ 6 | $166.67 |
| Share_Cap_5000_Three_WithSubsidy | 5.000,00 | 1.000,00 | 4.000,00 | 1.200,00 | **1.000,00** | ÷ 3 | $333.33 |
| Share_Zero_Divisor_2000 | 2.000,00 | 0,00 | 2.000,00 | 600,00 | 600,00 | ÷ 1 | $600.00 |
| Share_Zero_Divisor_5000 | 5.000,00 | 0,00 | 5.000,00 | 1.500,00 | **1.000,00** | ÷ 1 | $1,000.00 |

Los cocientes con cola infinita y su redondeo único: `1.000,00 ÷ 3 = 333,3333…` → **333,33**;
`1.000,00 ÷ 7 = 142,857142…` → **142,86**; `1.000,00 ÷ 6 = 166,6666…` → **166,67**;
`600,00 ÷ 7 = 85,714285…` → **85,71**; `999,999` → **1.000,00**; `0,015` → **0,02**; `0,045` → **0,05**.
En todos, la conversión a `money` es una sola y posterior a la comparación con el tope (ADR 003 §3.d).

## 3. Cadena de prelación que el texto impone

El art. 14 no usa `label` ni `exception`: no hay conflicto de condiciones que resolver, sino una cadena
aritmética con cuatro pasos que se aplican en el orden del precepto. Lo que el texto hace prevalecer es:

1. **El art. 14.2 prevalece sobre la magnitud bruta de la inversión.** «Excluyendo las subvenciones que,
   en su caso, hubiese recibido el propietario de la finca para ese fin»: la subvención se resta de la
   base y no de la deducción, así que reduce el 30 % en la misma proporción. Inversión 2.000,00 con
   500,00 de subvención son 450,00 y no 600,00 − 500,00 = 100,00 (§5.2).
2. **El art. 14.1 fija el tipo y no admite otro.** «Una deducción del 30 por ciento»: no hay tramos ni
   escalas en el art. 14, y el 30 % se aplica a la base ya neta de subvenciones, nunca dos veces.
3. **El art. 14.3 prevalece sobre el art. 14.1.** El tope de 1.000,00 no es proporcional: por encima de
   él la deducción es 1.000,00 exactos, no 1.000,00 más un exceso. Inversión 5.000,00 sin subvención
   daría 1.500,00 y publica 1.000,00 (§5.3).
4. **El art. 14.4 opera sobre el importe ya acotado.** El reparto por partes iguales alcanza a la
   deducción del art. 14.3, no a la inversión: 1.000,00 ÷ 3 y no `min(30 % × 5.000,00 ÷ 3; 1.000,00)`
   (§5.4 y ADR 007 §6). El tope «por contribuyente» se cumple por construcción, porque cada parte es
   menor o igual que el total acotado.
5. **El suelo en `$0` prevalece sobre todo lo anterior** cuando la base es negativa: si las subvenciones
   superan la inversión, la base del art. 14.2 es negativa y la deducción se publica como `$0.00` y no
   como un importe negativo (ADR 003 §4.1). El caso `Subsidy_Above_Investment_Zero` lo fija.

## 4. Fronteras y clases de entrada cubiertas

El art. 14 no tiene escala autonómica —es una deducción única con un tipo y un tope—, así que el papel
del «límite del tramo inferior» (ADR 003 §1.2) lo hace aquí el tope de 1.000,00: es un máximo, el
importe exacto cumple y el céntimo siguiente no cambia nada porque el tope lo absorbe.

| Frontera del ticket | `u − 0,01` | `u` | `u + 0,01` | `0` |
| :--- | :--- | :--- | :--- | :--- |
| $1.000,00 (art. 14.3), medida sobre la deducción | 999,99 → $999.99 (inversión 3.333,30) | 1.000,00 → $1.000.00 (la inversión de 3.333,34 da 1.000,002 y el tope lo lleva al máximo; 3.333,33 da 999,999 y el redondeo único también) | 1.000,01 → $1.000.00 (inversión 3.333,35 da 1.000,005, acotado) | 0,00 → $0.00 (inversión 0,00 y 0,01) |
| 30 % (art. 14.1) | 30 % de 1,00 = 0,30 → $0.30 | 30 % de 100,00 = 30,00 → $30.00; 30 % de 1.000,00 = 300,00 → $300.00 | 30 % de 3.333,30 = 999,99 → $999.99 (ya en el tope) | 30 % de 0,00 = 0,00 → $0.00 |

El porcentaje se prueba además con colas que obligan a redondear y no a truncar (0,015 → 0,02 y
0,045 → 0,05) y con importes donde el 30 % es exacto (1,00; 100,00; 1.000,00; 2.000,00 con y sin
subvención). El tope se prueba por los dos lados del punto en que muerde (inversión 3.333,33 frente a
3.333,34) y con el reparto ya aplicado.

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (declarada por el ticket) | `investment_amount = -$1,000.00` con `public_subsidies_for_certification = $0.00` → base negativa → suelo `$0.00`; y `public_subsidies_for_certification = -$500.00` con inversión 1.000,00 → base 1.500,00 → `$450.00` |
| `zero_divisor` (declarada por el ticket) | `taxpayers_sharing_deduction = 0` con inversión 2.000,00 → `$600.00` y con 5.000,00 → `$1,000.00`: el divisor se blinda a 1 y el importe publicado es el íntegro |
| `empty_and_singleton_list` (no declarada) | no aplica: ningún `input` del ticket es una lista; el «número de contribuyentes» ya entra resuelto como `integer` |
| `boundary_dates` (no declarada) | no aplica: ningún `input` del ticket es una fecha; «se aplicará en el ejercicio en que se obtenga la certificación» (art. 14.3) es un hecho del llamador (§6.3) |

## 5. Casos

### 5.1 Base e importes por debajo del tope (arts. 14.1 y 14.2)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Base_Zero_Investment:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Base_Zero_Investment:
  # Art. 14.2: base = 0,00 - 0,00 = 0,00. Art. 14.1: 30 % de 0,00 = 0,00. Suelo en $0.00 (ADR 003 §4.1).
  definition result.investment_amount equals $0.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Base_One_Cent_Investment:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Base_One_Cent_Investment:
  # Art. 14.1 en el céntimo inferior: base = 0,01; 30 % de 0,01 = 0,003 -> una sola conversión a `money`
  # -> 0,00 (medio céntimo no llega a céntimo). Esperado $0.00.
  definition result.investment_amount equals $0.01
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Base_One_Euro:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Base_One_Euro:
  # Art. 14.1: 30 % de 1,00 = 0,30 exacto, muy por debajo del tope del art. 14.3 -> $0.30.
  definition result.investment_amount equals $1.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.30
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Base_Half_Cent_Rounding:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Base_Half_Cent_Rounding:
  # Art. 14.1 con cola de medio céntimo: 30 % de 0,05 = 0,015 en `decimal`; la conversión única a `money`
  # redondea alejándose de cero -> $0.02. Truncar daría 0,01 y sería un redondeo distinto (ADR 003 §3.d).
  definition result.investment_amount equals $0.05
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.02
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Base_45_Mills_Rounding:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Base_45_Mills_Rounding:
  # 30 % de 0,15 = 0,045 -> $0.05 con la misma regla de redondeo único; truncar daría 0,04.
  definition result.investment_amount equals $0.15
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.05
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Thirty_Percent_Of_100:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Thirty_Percent_Of_100:
  # 30 % de 100,00 = 30,00 exacto: fija el tipo del art. 14.1 sin tocar el tope.
  definition result.investment_amount equals $100.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Thirty_Percent_Of_1000:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Thirty_Percent_Of_1000:
  # 30 % de 1.000,00 = 300,00 exacto. Ojo: el «1.000 euros» del art. 14.3 es el tope de la DEDUCCIÓN,
  # no la inversión; aquí la inversión vale justamente 1.000,00 y la deducción es 300,00.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $300.00
```

### 5.2 Exclusión de las subvenciones (art. 14.2)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Subsidy_Excluded_450:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Subsidy_Excluded_450:
  # Art. 14.2: base = 2.000,00 - 500,00 = 1.500,00. Art. 14.1: 30 % de 1.500,00 = 450,00.
  # La subvención sale de la BASE y no de la deducción: restarla del 30 % daría 600,00 - 500,00 = 100,00.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $500.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Subsidy_Equals_Investment_Zero:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Subsidy_Equals_Investment_Zero:
  # Art. 14.2 en el límite: base = 2.000,00 - 2.000,00 = 0,00; 30 % de 0,00 = 0,00 -> $0.00.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $2,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Subsidy_Above_Investment_Zero:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Subsidy_Above_Investment_Zero:
  # Un céntimo por encima: base = 2.000,00 - 2.000,01 = -0,01; 30 % = -0,003. El suelo en $0.00 de
  # ADR 003 §4.1 impide publicar un importe negativo -> $0.00.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $2,000.01
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Negative_Investment_Zero:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Negative_Investment_Zero:
  # negative_money: inversión literal -1.000,00 (base -1.000,00; 30 % = -300,00): el suelo en $0.00
  # deja la deducción en $0.00 y nunca en -$300.00.
  definition result.investment_amount equals -$1,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Negative_Subsidy_Raises_Base:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Negative_Subsidy_Raises_Base:
  # negative_money sobre las subvenciones: base = 1.000,00 - (-500,00) = 1.500,00; 30 % = 450,00.
  # El art. 14.2 resta la subvención tal como llega, sin acotarla a cero antes de restar -> $450.00.
  definition result.investment_amount equals $1,000.00
  definition result.public_subsidies_for_certification equals -$500.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $450.00
```

### 5.3 Tope de 1.000,00 euros por contribuyente (art. 14.3)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Cap_Control_5000:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Cap_Control_5000:
  # Caso de control del ADR 007 §6: 30 % de 5.000,00 = 1.500,00 > 1.000,00 -> el tope muerde -> $1,000.00.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Cap_5000_Subsidy_1000:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Cap_5000_Subsidy_1000:
  # Base = 5.000,00 - 1.000,00 = 4.000,00; 30 % = 1.200,00 -> tope del art. 14.3: $1,000.00.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Cap_Below_3333_30:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Cap_Below_3333_30:
  # Frontera u - 0,01 del tope, medida sobre la deducción: 30 % de 3.333,30 = 999,99 exacto, todavía
  # por debajo de los 1.000,00 del art. 14.3 -> $999.99 (el tope NO se aplica).
  definition result.investment_amount equals $3,333.30
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Cap_Below_Rounding_3333_31:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Cap_Below_Rounding_3333_31:
  # 30 % de 3.333,31 = 999,993 < 1.000,00: el tope no muerde y la ÚNICA conversión a `money` da $999.99.
  # Si el módulo convirtiera a `money` antes de comparar con el tope (999,993 -> 1.000,00) publicaría
  # 1.000,00, que es doble paso prohibido por ADR 003 §3.d.1.
  definition result.investment_amount equals $3,333.31
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $999.99
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Cap_Rounding_3333_33:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Cap_Rounding_3333_33:
  # 30 % de 3.333,33 = 999,999 en `decimal`: sigue por debajo del tope y es el redondeo final el que
  # lleva el importe a $1,000.00 (truncar daría 999,99). Fija que el tope se compara en `decimal`.
  definition result.investment_amount equals $3,333.33
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Cap_Bites_3333_34:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Cap_Bites_3333_34:
  # Primer céntimo de inversión cuyo 30 % supera el tope: 30 % de 3.333,34 = 1.000,002 -> art. 14.3
  # acota en $1,000.00 exactos (frontera u del máximo, que es un máximo y no un mínimo).
  definition result.investment_amount equals $3,333.34
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Cap_Above_3333_35:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Cap_Above_3333_35:
  # Frontera u + 0,01 del tope: 30 % de 3.333,35 = 1.000,005 -> acotado en $1,000.00; el exceso no se
  # acumula ni se traslada.
  definition result.investment_amount equals $3,333.35
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $1,000.00
```

### 5.4 Prorrateo por partes iguales sobre el importe ya acotado (art. 14.4)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_Control_2000_Two:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_Control_2000_Two:
  # Caso de control del ADR 007 §6: 30 % de 2.000,00 = 600,00, sin llegar al tope; ÷ 2 = 300,00 -> $300.00.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.forest_certification_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_Control_5000_Three:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_Control_5000_Three:
  # Caso de control del ADR 007 §6 y el que discrimina las dos lecturas del art. 14.4:
  # 30 % de 5.000,00 = 1.500,00 -> tope 1.000,00 -> ÷ 3 = 333,3333… -> $333.33.
  # «Cada uno sobre su parte de inversión» daría min(30 % x 1.666,66…; 1.000,00) = 500,00 por cabeza.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.forest_certification_deduction = $333.33
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_2000_One:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_2000_One:
  # Sin concurrencia («1 si no hay concurrencia», nota del backlog): 600,00 ÷ 1 = $600.00.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.forest_certification_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_2000_Four:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_2000_Four:
  # Art. 14.4 con cuatro copropietarios: 600,00 ÷ 4 = 150,00 exacto -> $150.00.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.forest_certification_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_2000_Seven:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_2000_Seven:
  # 600,00 ÷ 7 = 85,714285… -> un solo redondeo sobre el total -> $85.71.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.forest_certification_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_Cap_5000_Seven:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_Cap_5000_Seven:
  # Acotar primero y repartir después: tope 1.000,00 ÷ 7 = 142,857142… -> $142.86.
  # Repartir la inversión antes daría min(30 % x 714,2857…; 1.000,00) = 214,29 por cabeza.
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.forest_certification_deduction = $142.86
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_Cap_5000_Six:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_Cap_5000_Six:
  # Tope 1.000,00 ÷ 6 = 166,6666… -> $166.67 (el céntimo cuarenta y siete por la regla de redondeo).
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 6
  assertion result.forest_certification_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_Cap_5000_Three_WithSubsidy:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_Cap_5000_Three_WithSubsidy:
  # Los cuatro pasos del art. 14 encadenados: base 5.000,00 - 1.000,00 = 4.000,00; 30 % = 1.200,00;
  # tope 1.000,00; ÷ 3 = 333,3333… -> $333.33 (los tres copropietarios suman 999,99 <= 1.000,00).
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.forest_certification_deduction = $333.33
```

### 5.5 Divisor a cero (clase `zero_divisor`)

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_Zero_Divisor_2000:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_Zero_Divisor_2000:
  # zero_divisor: 0 contribuyentes está fuera del dominio del art. 14.4 («más de un contribuyente»
  # como mínimo dos, y uno si no hay concurrencia), pero el divisor se protege con
  # `Integer.max of (n, 1)` y el importe publicado es el íntegro: 600,00 ÷ 1 -> $600.00.
  definition result.investment_amount equals $2,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.forest_certification_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS17_Share_Zero_Divisor_5000:
  output result scope Asturias_forest_certification_deduction.AsturiasForestCertificationDeduction
scope Test_Oracle_Asturias_W2AS17_Share_Zero_Divisor_5000:
  # zero_divisor con el tope mordiendo: 1.000,00 ÷ 1 -> $1,000.00 (ni división por cero ni importe 0).
  definition result.investment_amount equals $5,000.00
  definition result.public_subsidies_for_certification equals $0.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.forest_certification_deduction = $1,000.00
```

## 6. Dudas abiertas (van al cierre JSON del ticket)

### 6.1 ¿La base del art. 14.2 puede ser negativa, o se acota en cero antes del 30 %?

El art. 14.2 define la base como «las cantidades invertidas … excluyendo las subvenciones»; si la
subvención supera la inversión la resta da un número negativo. La `catala-metadata` congelada declara
`maximum_deduction_base` y `deduction_base` como `decimal` sin acotar, y el suelo en `$0` de ADR 003
§4.1 cae sobre la salida. Las dos lecturas publican el mismo `$0.00` en todos los casos de §5.2, así
que no hay discrepancia de resultado; queda como duda documental (`severity: baja`, `needs_adr: false`).

### 6.2 El art. 14.4 solo prorratea en declaración individual

«… y aquéllos realicen declaración individual del impuesto»: en tributación conjunta la unidad familiar
no reparte la deducción, la aplica una vez. La `catala-metadata` congelada no tiene entrada de
modalidad de declaración, así que el contrato del llamador debe entregar
`taxpayers_sharing_deduction = 1` en conjunta; el `scope` no puede comprobarlo
(`severity: baja`, `needs_adr: false`).

### 6.3 Los hechos de derecho del art. 14 llegan ya resueltos

Ser propietario de montes en Asturias, que la certificación la otorgue la Entidad Solicitante de la
Certificación Forestal Regional del Principado o entidad equivalente (art. 14.1), que la certificación
se haya obtenido **en el ejercicio** (art. 14.3) y que los «mismos bienes» sean una finca o parcela
independiente con referencia catastral propia (art. 14.4) son condiciones de derecho que la interfaz
congelada no recibe: no hay entrada de fecha ni de titularidad. Este fichero prueba solo la
consecuencia económica del artículo, y la acreditación documental queda entera en el llamador
(`severity: baja`, `needs_adr: false`).
