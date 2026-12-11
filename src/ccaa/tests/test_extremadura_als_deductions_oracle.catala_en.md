> Using Extremadura_als_deductions

# Tests (Oracle) — W2-EX-13 Deducciones por ayudas a enfermos de ELA y para los enfermos de ELA y sus familiares

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), art. 11 septies (líneas 621-634) y art. 11 octies
(líneas 635-660). Precepto estatal invocado: art. 74.2 LIRPF, del que procede el tipo medio de
gravamen general autonómico que entrega el ticket W2-EX-01. La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/extremadura.json`, con huella
`b08f99c10cf6da61b4b7b0a85a30f4f9322f5b4dcc9c3aa42fcfec72424cb9d7`.

## 0. Texto de los artículos (cita literal)

**Artículo 11 septies. Deducción por la obtención de ayudas o subvenciones otorgadas por la Comunidad Autónoma de Extremadura a las personas con enfermedad de Esclerosis Lateral Amiotrófica.**

Los contribuyentes que hubiesen integrado en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública otorgada por la Comunidad Autónoma de Extremadura a enfermos de Esclerosis Lateral Amiotrófica, podrán deducirse de la cuota íntegra el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

**Artículo 11 octies. Deducción destinada a los enfermos de Esclerosis Lateral Amiotrófica y sus familiares.**

1\. Los contribuyentes que hayan sido diagnosticados con esclerosis lateral amiotrófica podrán deducirse 4.000 euros de la cuota íntegra autonómica.

2\. También podrán aplicar esta misma deducción los contribuyentes:

a) cuyo cónyuge o pareja de hecho, siempre que convivan con él o estén a su cargo, haya sido diagnosticado con esta enfermedad;

b) cuyo descendiente o ascendiente, que dé derecho a la aplicación del mínimo por descendiente o ascendiente, haya sido diagnosticado con esta enfermedad.

3\. Cuando sean varios los contribuyentes con derecho a la deducción respecto de una misma persona, su importe se prorrateará entre ellos por partes iguales.

Notas de consolidación del BOE que acompañan a los dos artículos (se reproducen sangradas para que
ninguna línea empiece por el signo de cita, que Catala leería como directiva de módulo):

    Se añade por el art. único.1 de la Ley 1/2025, de 3 de abril. Ref. BOE-A-2025-7444
    Esta modificación surte efectos desde el 1 de enero de 2025.
    Téngase en cuenta que este artículo ya fue añadido por el Decreto-ley 1/2025, de 23 de enero.
    Se modifica el apartado 1 por la disposición final 2.13 de la Ley 2/2026, de 3 de agosto. Ref. BOE-A-2026-17839
    Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026.

La última nota es la que manda en el ejercicio 2026: el apartado 1 del art. 11 octies está en la
redacción de la Ley 2/2026 y su cuantía es de **4.000 euros**. El Manual práctico de Renta 2025
publica 2.000 euros porque describe la redacción anterior; no se prueba ese importe.

## 1. Reglas de traducción aplicadas (ADR 001, 003 y 007; convenciones del fragmento)

| Fórmula del BOE | Operador / composición | Fuente |
| :--- | :--- | :--- |
| «los tipos medios de gravamen» (art. 11 septies) | el tipo medio de gravamen general **autonómico** del art. 74.2 LIRPF, como fracción en `[0, 1]` | ADR 007 §1, decisión; `regional_general_average_tax_rate` |
| «aplicar los tipos medios de gravamen a la cuantía de la subvención» (art. 11 septies) | un único producto `base × tipo` en `decimal` y una sola conversión a `money` | ADR 003 §3.d y §3.c.1 |
| «la cuantía … que se integre en la base liquidable» nula o base liquidable general cero | el tipo llega `Absent` y la deducción es `$0.00` | ADR 003 §3.e.4 |
| «podrán deducirse de la cuota íntegra» y toda deducción en cuota | suelo en `$0.00` | ADR 003 §4.1 |
| «4.000 euros» (art. 11 octies.1) | `$4,000.00` por persona diagnosticada que genera el derecho | literal de la redacción vigente en 2026 |
| «podrán deducirse 4.000 euros» del propio diagnosticado | importe íntegro, **sin prorrateo** | Manual práctico de Renta 2025 («en todo caso, sin prorrateo»), tal como lo congela la `catala-metadata` |
| «También podrán aplicar esta misma deducción» (art. 11 octies.2) | los dos supuestos de familiares **suman** derecho con el del apartado 1, no lo sustituyen | literal: «también» y «esta misma deducción» |
| «su importe se prorrateará entre ellos por partes iguales» (art. 11 octies.3) | `$4,000.00 ÷ k` en `decimal`; los sumandos se arrastran en `decimal` y el importe publicado se convierte a `money` una sola vez | ADR 003 §3.c.1 y §3.d.1; `AGENTS.md` §5.4 |
| `taxpayers_sharing_spouse_deduction` = 0 o `taxpayers_sharing_relative_deduction` = 0 (fuera de dominio) | divisor blindado a 1 | regla dura de la tanda: `Integer.max of (n, 1)`; `zero_divisor_fields: []` del fragmento |

### 1.1 Cómo se compone el art. 11 septies

El precepto tiene un solo paso: se integra una ayuda en la base imponible general, se aplica a la
cuantía integrada en la base liquidable el tipo medio de gravamen general autonómico del art. 74.2
LIRPF y el resultado se resta de la cuota íntegra. La fórmula que se prueba es

```
als_subsidy_deduction = max($0.00, redondeo_a_céntimo(als_subsidy_in_taxable_base × tipo))
                      = $0.00   si el tipo es Absent
```

No hay umbral de renta, ni tope absoluto, ni escalado progresivo en el artículo: la única frontera
declarada por el ticket es la del dominio del tipo (`[0, 1]`), que se prueba en sus dos extremos
(`0` y `1`) porque el contrato de la `catala-metadata` lo fija ahí, y la de la base en `$0` y `$0.01`.

### 1.2 Cómo se compone el art. 11 octies

1. **Art. 11 octies.1 — 4.000 euros del propio diagnosticado.** Es un derecho personal del
   contribuyente diagnosticado y se aplica «en todo caso, sin prorrateo» (Manual práctico de Renta
   2025). Por eso el importe no depende de ninguno de los dos contadores de contribuyentes: el caso
   §6.2 con `taxpayers_sharing_spouse_deduction = 3` y `taxpayers_sharing_relative_deduction = 7`
   sigue dando `$4,000.00`.
2. **Art. 11 octies.2.a) — cónyuge o pareja de hecho diagnosticado.** «También podrán aplicar esta
   misma deducción los contribuyentes cuyo cónyuge o pareja de hecho, siempre que convivan con él o
   estén a su cargo, haya sido diagnosticado». La convivencia o el cargo son hechos acreditados del
   llamador y entran ya resueltos en `spouse_or_partner_diagnosed_with_als` (ADR 003 §4.2).
3. **Art. 11 octies.2.b) — descendiente o ascendiente diagnosticado.** La condición de que «dé
   derecho a la aplicación del mínimo por descendiente o ascendiente» la resuelve el llamador y llega
   en `descendant_or_ascendant_diagnosed_with_als`; este *scope* no reconstruye el mínimo estatal.
4. **Art. 11 octies.3 — partes iguales entre los contribuyentes con derecho respecto de una misma
   persona.** El reparto se hace por concepto: lo que se divide entre `k` es la deducción de 4.000
   euros que genera esa persona. El cociente se arrastra en `decimal` y la conversión a `money` se
   hace una sola vez sobre la suma de los conceptos (§1, nota de redondeo congelada): sumar dos
   cocientes ya convertidos serían dos conversiones y una suma, que es lo que prohíbe `AGENTS.md`
   §5.4 (ADR 003 §3.d.1).

La fórmula que se prueba es, por tanto:

```
als_patient_and_family_deduction = $0.00
                                 + ($4,000.00                     si el contribuyente está diagnosticado)
                                 + ($4,000.00 ÷ k_cónyuge         si el cónyuge está diagnosticado)
                                 + ($4,000.00 ÷ k_descendiente    si el familiar está diagnosticado)
```

con `k` blindado a 1 cuando el contador llega a 0, los sumandos arrastrados en `decimal` y
redondeados una sola vez como total al céntimo (mitad al alza, ADR 003 §3.d.1), y el total acotado
en `$0.00` (ADR 003 §4.1).

## 2. Cuentas a mano — art. 11 septies

Tipo de control del art. 74.2 que publica el ticket W2-EX-01 y que fija el ADR 007 §1: **0,1046**.

| Base integrada en la base liquidable | Tipo | Producto exacto | Deducción esperada |
| :--- | :--- | :--- | :--- |
| $6,000.00 | 0,1046 | 6.000,00 × 0,1046 = 627,600000 | **$627.60** |
| $4,738.55 | 0,1046 | 4.738,55 × 0,1046 = 495,652330 | **$495.65** |
| $1,234.57 | 0,1046 | 1.234,57 × 0,1046 = 129,136022 | **$129.14** |
| $1,234.56 | 0,1046 | 1.234,56 × 0,1046 = 129,134976 | **$129.13** |
| $999.99 | 0,1046 | 999,99 × 0,1046 = 104,598954 | **$104.60** |
| $100,000.00 | 0,1046 | 100.000,00 × 0,1046 = 10.460,000000 | **$10,460.00** |
| $5,000.00 | 0,5 | 5.000,00 × 0,5 = 2.500,000000 | **$2,500.00** |
| $100,000.00 | 1 | 100.000,00 × 1 = 100.000,000000 | **$100,000.00** |
| $0.01 | 1 | 0,01 × 1 = 0,01 | **$0.01** |
| $0.01 | 0,1046 | 0,01 × 0,1046 = 0,001046 | **$0.00** |
| $0.00 | 0,1046 | 0,00 × 0,1046 = 0,000000 | **$0.00** |
| $6,000.00 | 0 | 6.000,00 × 0 = 0,000000 | **$0.00** |
| -$1,000.00 | 0,1046 | −1.000,00 × 0,1046 = −104,600000 | **$0.00** (suelo) |
| -$0.01 | 0,1046 | −0,01 × 0,1046 = −0,001046 | **$0.00** (suelo) |
| $6,000.00 | `Absent` | sin tipo medio no hay cuota que la ayuda soporte | **$0.00** |
| $0.00 | `Absent` | base liquidable general cero y ayuda nula | **$0.00** |

Los dos casos de $1.234,57 y $1.234,56 discriminan el criterio de redondeo: el tercer decimal
(6 y 4) hace que la conversión a `money` suba el primero a 129,14 y deje el segundo en 129,13. Los
dos casos de $999,99 y $4.738,55 discriminan redondeo contra truncamiento (104,598954 → 104,60 y
495,652330 → 495,65; truncar daría 104,59 y el mismo 495,65, así que el que discrimina es 999,99).

El caso de control del ADR 007 §1 queda reproducido: bajo la lectura «estado + autonomía»
(0,1046 + 0,1490 = 0,2508) la deducción de $6,000.00 sería 1.504,80 y no 627,60, de modo que el caso
discrimina entre las dos lecturas.

## 3. Cuentas a mano — art. 11 octies

Cociente de 4.000,00 euros por partes iguales. La columna de la derecha es el valor del concepto
cuando es el único derecho del caso (un solo concepto publicado = una sola conversión a `money`):

| k | Cociente exacto | Parte por contribuyente |
| :--- | :--- | :--- |
| 1 | 4.000,000000 | **$4,000.00** |
| 2 | 2.000,000000 | **$2,000.00** |
| 3 | 1.333,333333 | **$1,333.33** |
| 4 | 1.000,000000 | **$1,000.00** |
| 6 | 666,666667 | **$666.67** |
| 7 | 571,428571 | **$571.43** |
| 9 | 444,444444 | **$444.44** |

Sumas probadas (los sumandos se arrastran en `decimal` y el total se convierte a `money` una sola
vez, `AGENTS.md` §5.4):

- Contribuyente, cónyuge y familiar diagnosticados con los dos contadores a 2: 4.000,00 + 2.000,00 +
  2.000,00 = **8.000,00**.
- Contribuyente y cónyuge diagnosticados con el contador del cónyuge a 4: 4.000,00 + 1.000,00 =
  **5.000,00**.
- Cónyuge y familiar diagnosticados con los dos contadores a 2: 2.000,00 + 2.000,00 = **4.000,00**.
- Cónyuge y familiar diagnosticados con los dos contadores a 3: 4.000,00 / 3 = 1.333,333333 en cada
  concepto, 2 × 1.333,333333 = 8.000,00 / 3 = 2.666,666667 → **2.666,67** al céntimo más próximo.
  Redondear cada concepto por separado daría 1.333,33 + 1.333,33 = 2.666,66: son dos conversiones y
  una suma sobre `money`, prohibidas por `AGENTS.md` §5.4.
- Ningún diagnosticado: **0,00**, que es el suelo del art. 11 octies cuando no hay derecho.

## 4. Cadena de excepciones y prelación que el texto impone

Los dos artículos **no contienen ninguna excepción legal** con `label` ni con `exception`: el art. 11
septies no tiene umbral de renta, ni límite de base, ni excluyentes, y el art. 11 octies no tiene
incompatibilidades entre sus apartados 1 y 2 (el texto dice «También podrán aplicar esta misma
deducción», que es suma de derechos y no alternativa). La prelación que se prueba es la del propio
texto:

1. **Art. 11 octies.1 prevalece sobre los dos contadores del art. 11 octies.3.** El derecho del
   diagnosticado es personal y no se reparte: con los contadores a 3 y a 7 el importe sigue siendo
   4.000,00 (§6.2, `Family_Taxpayer_No_Proration_4000_00`). Si el módulo prorrateara el importe del
   apartado 1, ese caso daría 1.333,33 y el hallazgo sería del módulo, no del caso.
2. **Art. 11 octies.2 suma derecho al art. 11 octies.1, no lo sustituye.** El caso con los tres
   diagnosticados da 8.000,00 y no 4.000,00 (§6.2, `Family_All_Three_8000_00`).
3. **Art. 11 octies.3 solo alcanza a la persona respecto de la que hay varios contribuyentes con
   derecho.** No anula el importe: lo divide por partes iguales. El caso con un solo contribuyente
   con derecho (k = 1) da el importe íntegro, y los casos con k = 2, 3, 6, 7 y 9 dan los cocientes
   de §3.
4. **El suelo en `$0.00` del ADR 003 §4.1 no puede alterar el art. 11 octies**, porque ninguno de
   sus sumandos puede ser negativo; se prueba que la suma de sumandos nulos es 0,00
   (§6.2, `Family_Nothing_0_00`) y que el art. 11 septies sí lo necesita con base negativa
   (§6.1, `Subsidy_Negative_Base_Floored_0_00`).
5. **Art. 11 septies y art. 11 octies viven en *scopes* distintos y no se excluyen entre sí.** La
   ayuda percibida y el diagnóstico son hechos distintos; la `catala-metadata` congelada los separa
   y este fichero prueba que cada *scope* publica su importe íntegro sin anularse por el otro.

## 5. Fronteras y clases de entrada cubiertas

El ticket declara `boundary_thresholds: []` y `threshold_articles: {}`: los dos artículos no tienen
umbrales en dinero, ni edades, ni porcentajes de límite. Las fronteras que sí existen son las del
dominio declarado de las entradas y las de las cuantías fijas:

| Frontera | Punto inferior | Valor exacto | Punto superior |
| :--- | :--- | :--- | :--- |
| Base de la subvención (art. 11 septies) | $0.00 → $0.00 | — | $0.01 → $0.00 |
| Tipo medio en `[0, 1]` (ADR 003 §3.e.2) | 0 → $0.00 | 0,1046 → los importes de §2 | 1 → 100.000,00 con base $100,000.00 |
| Cuantía fija de 4.000,00 (art. 11 octies.1) | k = 9 → 444,44 | k = 1 → 4.000,00 | suma de los tres derechos → 8.000,00 |
| Divisores del art. 11 octies.3 | 0 → blindado a 1 → 4.000,00 | 1 → 4.000,00 | 9 → 444,44 |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (declarada por el ticket) | `als_subsidy_in_taxable_base = -$1,000.00` y `-$0.01` en el art. 11 septies: el producto es negativo y la deducción se acota en $0.00 (ADR 003 §4.1) |
| `zero_divisor` (declarada por el ticket) | `taxpayers_sharing_spouse_deduction = 0` y `taxpayers_sharing_relative_deduction = 0`, por separado y a la vez, en el art. 11 octies.3: el divisor se blinda a 1 y el importe es el íntegro ($4,000.00 por cada derecho) |
| `empty_and_singleton_list` (no declarada) | no aplica: ningún *input* de los dos *scopes* es una lista |
| `boundary_dates` (no declarada) | no aplica: ningún *input* de los dos *scopes* es una fecha (el devengo y la convivencia llegan resueltos en hechos del llamador) |

## 6. Casos

### 6.1 Art. 11 septies — deducción de la ayuda a enfermos de ELA

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Control_6000_627_60:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Control_6000_627_60:
  # Caso de control del ADR 007 §1: base $6,000.00 y tipo del art. 74.2 0,1046.
  # 6.000,00 x 0,1046 = 627,600000 -> $627.60 (la lectura estatal + autonómica daría 1.504,80).
  definition result.als_subsidy_in_taxable_base equals $6,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $627.60
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Fraction_Of_Cent_4738_55_495_65:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Fraction_Of_Cent_4738_55_495_65:
  # Fracción de céntimo con redondeo único: 4.738,55 x 0,1046 = 495,652330 -> $495.65.
  definition result.als_subsidy_in_taxable_base equals $4,738.55
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $495.65
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Round_Up_1234_57_129_14:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Round_Up_1234_57_129_14:
  # Redondeo al céntimo más próximo y no truncamiento: 1.234,57 x 0,1046 = 129,136022 -> $129.14.
  definition result.als_subsidy_in_taxable_base equals $1,234.57
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $129.14
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Round_Down_1234_56_129_13:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Round_Down_1234_56_129_13:
  # Un céntimo menos de base no cambia el tercer decimal de forma decisiva: 1.234,56 x 0,1046 =
  # 129,134976 -> $129.13 (baja porque el tercer decimal es 4).
  definition result.als_subsidy_in_taxable_base equals $1,234.56
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $129.13
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Round_Up_999_99_104_60:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Round_Up_999_99_104_60:
  # Discrimina redondeo contra truncamiento: 999,99 x 0,1046 = 104,598954 -> $104.60
  # (truncar daría 104,59).
  definition result.als_subsidy_in_taxable_base equals $999.99
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $104.60
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_100000_10460_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_100000_10460_00:
  # Base alta sin tope absoluto en el artículo: 100.000,00 x 0,1046 = 10.460,000000 -> $10,460.00.
  definition result.als_subsidy_in_taxable_base equals $100,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $10,460.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Half_5000_2500_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Half_5000_2500_00:
  # Tipo intermedio del dominio [0, 1]: 5.000,00 x 0,5 = 2.500,000000 -> $2,500.00.
  definition result.als_subsidy_in_taxable_base equals $5,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.5
  assertion result.als_subsidy_deduction = $2,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Upper_End_100000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Upper_End_100000_00:
  # Extremo superior del dominio del tipo (ADR 003 §3.e.2): 100.000,00 x 1 = 100.000,000000.
  definition result.als_subsidy_in_taxable_base equals $100,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.0
  assertion result.als_subsidy_deduction = $100,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Lower_End_6000_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Lower_End_6000_0_00:
  # Extremo inferior del dominio del tipo: 6.000,00 x 0 = 0,000000 -> $0.00.
  definition result.als_subsidy_in_taxable_base equals $6,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_Zero_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_Zero_0_00:
  # Base de la ayuda nula: 0,00 x 0,1046 = 0,000000 -> $0.00.
  definition result.als_subsidy_in_taxable_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_One_Cent_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_One_Cent_0_00:
  # Punto superior de la frontera de $0: 0,01 x 0,1046 = 0,001046 -> $0.00 (no llega al céntimo).
  definition result.als_subsidy_in_taxable_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_One_Cent_Rate_One_0_01:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Base_One_Cent_Rate_One_0_01:
  # El céntimo más pequeño con el tipo máximo: 0,01 x 1 = 0,01 -> $0.01.
  definition result.als_subsidy_in_taxable_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 1.0
  assertion result.als_subsidy_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Negative_Base_Floored_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Negative_Base_Floored_0_00:
  # Clase negative_money: base negativa. -1.000,00 x 0,1046 = -104,600000 y el suelo del ADR 003
  # §4.1 la deja en $0.00 (una deducción no suma a la cuota).
  definition result.als_subsidy_in_taxable_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Negative_Cent_Floored_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Negative_Cent_Floored_0_00:
  # Frontera inferior con signo: -0,01 x 0,1046 = -0,001046 -> $0.00 por el suelo.
  definition result.als_subsidy_in_taxable_base equals -$0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Absent_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Rate_Absent_0_00:
  # ADR 003 §3.e.4: base liquidable general cero, el tipo llega Absent y sin tipo medio no hay
  # cuota autonómica que la ayuda soporte -> $0.00.
  definition result.als_subsidy_in_taxable_base equals $6,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Subsidy_Zero_Base_Absent_Rate_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction
scope Test_Oracle_Extremadura_W2EX13_Subsidy_Zero_Base_Absent_Rate_0_00:
  # Los dos ceros a la vez: ayuda nula y base liquidable general cero -> $0.00.
  definition result.als_subsidy_in_taxable_base equals $0.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00
```

### 6.2 Art. 11 octies — deducción de los enfermos de ELA y sus familiares

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Nothing_0_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Nothing_0_00:
  # Ninguna persona diagnosticada: no nace ninguno de los derechos de los arts. 11 octies.1 y 2.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Taxpayer_Alone_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Taxpayer_Alone_4000_00:
  # Art. 11 octies.1: contribuyente diagnosticado, un solo contribuyente con derecho -> $4,000.00.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Taxpayer_No_Proration_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Taxpayer_No_Proration_4000_00:
  # El derecho del propio diagnosticado no se prorratea (Manual de Renta 2025: «en todo caso, sin
  # prorrateo»): con los contadores a 3 y a 7 sigue siendo $4,000.00, no 4.000,00 / 3.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 3
  definition result.taxpayers_sharing_relative_deduction equals 7
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Alone_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Alone_4000_00:
  # Art. 11 octies.2.a): cónyuge diagnosticado y un solo contribuyente con derecho -> 4.000,00 / 1.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Half_2000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Half_2000_00:
  # Art. 11 octies.3 con k = 2: 4.000,00 / 2 = 2.000,000000 -> $2,000.00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 2
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Third_1333_33:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Third_1333_33:
  # Art. 11 octies.3 con k = 3: 4.000,00 / 3 = 1.333,333333 -> $1,333.33.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 3
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $1,333.33
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Sixth_666_67:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Sixth_666_67:
  # Art. 11 octies.3 con k = 6: 4.000,00 / 6 = 666,666667 -> $666.67 (mitad al alza).
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 6
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $666.67
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Seventh_571_43:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Spouse_Seventh_571_43:
  # Art. 11 octies.3 con k = 7: 4.000,00 / 7 = 571,428571 -> $571.43.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 7
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $571.43
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Relative_Alone_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Relative_Alone_4000_00:
  # Art. 11 octies.2.b): descendiente diagnosticado que da derecho al mínimo, k = 1 -> 4.000,00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Relative_Ninth_444_44:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Relative_Ninth_444_44:
  # Art. 11 octies.3 con k = 9: 4.000,00 / 9 = 444,444444 -> $444.44.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 9
  assertion result.als_patient_and_family_deduction = $444.44
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Both_Relations_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Both_Relations_4000_00:
  # Cónyuge y descendiente diagnosticados, dos contribuyentes con derecho en cada caso:
  # 2.000,00 + 2.000,00 = $4,000.00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 2
  definition result.taxpayers_sharing_relative_deduction equals 2
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_All_Three_8000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_All_Three_8000_00:
  # Art. 11 octies.2 suma derecho al art. 11 octies.1 («También podrán aplicar esta misma
  # deducción»): 4.000,00 + 2.000,00 + 2.000,00 = $8,000.00.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 2
  definition result.taxpayers_sharing_relative_deduction equals 2
  assertion result.als_patient_and_family_deduction = $8,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Taxpayer_And_Spouse_5000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Taxpayer_And_Spouse_5000_00:
  # Contribuyente diagnosticado (4.000,00 íntegros) y cónyuge diagnosticado con k = 4
  # (4.000,00 / 4 = 1.000,00): 4.000,00 + 1.000,00 = $5,000.00.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 4
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Mixed_Thirds_2666_67:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Mixed_Thirds_2666_67:
  # Cónyuge y descendiente diagnosticados con k = 3 en los dos casos. La suma se arrastra en
  # `decimal` y se convierte a `money` una sola vez (AGENTS.md §5.4, ADR 003 §3.d.1):
  # 4.000,00 / 3 = 1.333,333333 -> 2 x 1.333,333333 = 8.000,00 / 3 = 2.666,666667 -> $2,666.67.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 3
  definition result.taxpayers_sharing_relative_deduction equals 3
  assertion result.als_patient_and_family_deduction = $2,666.67
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisor_Spouse_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisor_Spouse_4000_00:
  # Clase zero_divisor: `taxpayers_sharing_spouse_deduction` a 0, fuera de dominio. El divisor se
  # blinda a 1 (`Integer.max of (n, 1)`) y el cónyuge diagnosticado percibe $4,000.00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 0
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisor_Relative_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisor_Relative_4000_00:
  # Clase zero_divisor: `taxpayers_sharing_relative_deduction` a 0. División blindada a 1 ->
  # $4,000.00 por el descendiente diagnosticado.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 0
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisor_Unused_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisor_Unused_4000_00:
  # El contador del familiar está a 0 sin que haya familiar diagnosticado: no hay derecho que
  # dividir y el cónyuge con k = 1 percibe $4,000.00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 0
  assertion result.als_patient_and_family_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisors_Both_8000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisors_Both_8000_00:
  # Los dos divisores a 0 con los dos derechos de familiares: cada uno se blinda a 1 ->
  # 4.000,00 + 4.000,00 = $8,000.00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 0
  definition result.taxpayers_sharing_relative_deduction equals 0
  assertion result.als_patient_and_family_deduction = $8,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisors_Taxpayer_4000_00:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction
scope Test_Oracle_Extremadura_W2EX13_Family_Zero_Divisors_Taxpayer_4000_00:
  # Los dos divisores a 0 y solo el propio contribuyente diagnosticado, que no se prorratea:
  # $4,000.00.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 0
  definition result.taxpayers_sharing_relative_deduction equals 0
  assertion result.als_patient_and_family_deduction = $4,000.00
```

## 7. Dudas abiertas que este fichero deja al cierre JSON

1. **D-1 (plural «los tipos medios de gravamen», art. 11 septies).** La resuelve el ADR 007 §1 a
   favor del tipo medio general autonómico del art. 74.2 LIRPF. Los casos de §6.1 se calculan con
   ese tipo y el de control discrimina contra la lectura «estado + autonomía» (627,60 frente a
   1.504,80). No queda duda abierta, pero la decisión se documenta en el cierre.
2. **D-2 (cuantía del art. 11 octies.1 en 2026).** La redacción vigente es la de la Ley 2/2026
   (4.000 euros, efectos 1 de enero de 2026) y el Manual de Renta 2025 publica 2.000 euros porque
   describe la anterior. Se prueban 4.000 euros: es el texto fijado y la nota de efectos del propio
   `sources/`.
3. **D-3 (redondeo de la suma de dos prorrateos), resuelta en esta revisión.** Con el cónyuge y el
   descendiente repartidos entre tres contribuyentes, el texto no dice cómo se alcanzan los céntimos
   de 8.000,00 / 3 = 2.666,666667. Este fichero prueba **2.666,67**: la suma se arrastra en `decimal`
   y se convierte a `money` una sola vez, que es la regla obligatoria de `AGENTS.md` §5.4 y ADR 003
   §3.d.1. La primera versión del fichero probaba 2.666,66 convirtiendo cada concepto por separado;
   esa lectura choca con §5.4 (dos conversiones y una suma) y era un error del Oracle, no del
   módulo. La nota de redondeo congelada del fragmento («una sola vez por concepto») se lee como una
   sola conversión por importe publicado, no por sumando, y conviene que el Integrador la reescriba
   así para que no induzca al siguiente Oracle.
4. **D-4 (alcance del prorrateo del art. 11 octies.3 entre parentescos distintos).** El texto dice
   «cuando sean varios los contribuyentes con derecho a la deducción respecto de una misma persona,
   su importe se prorrateará entre ellos por partes iguales», sin distinguir el parentesco. La
   `catala-metadata` congelada trae dos contadores separados (cónyuge y descendiente o ascendiente),
   de modo que este fichero prueba el reparto por grupos de parentesco y no la suma cruzada de todos
   los contribuyentes que tengan derecho respecto de la misma persona diagnosticada. Si esa persona
   fuese a la vez cónyuge de un contribuyente y ascendiente de otro, la lectura literal repartiría
   4.000 euros entre los dos (2.000,00 cada uno) y no 4.000,00 íntegros a cada uno. La interfaz
   congelada no permite probar ese supuesto; queda anotado para el ADR del Integrador.
