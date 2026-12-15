> Using BalearicIslands_education_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-IB-07 Deducciones por libros de texto, aprendizaje extraescolar de idiomas y estudios superiores fuera de la isla de residencia (arts. 4, 4 bis y 4 ter)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), artículo 4 (líneas 356-381), artículo 4 bis (líneas
382-397) y artículo 4 ter (líneas 398-423). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/illes_balears.json`, con huella
`1d0a6dadec617415793c6b6728555395d782ab1a36ff3d5d4a72c24d80add76d`.

## 0. Texto de los tres artículos (cita literal)

**Artículo 4. Deducción por gastos de adquisición de libros de texto.**

1\. Por el concepto de gastos en libros de texto editados para el desarrollo y la aplicación de los currículos correspondientes al segundo ciclo de educación infantil, a la educación primaria, a la educación secundaria obligatoria, al bachillerato y a los ciclos formativos de formación profesional específica, se deducirá el 100% de los importes destinados a estos gastos por cada hijo que curse estos estudios, hasta el límite máximo de 220 euros por hijo.

2\. A efectos de la aplicación de esta deducción, sólo podrán tenerse en cuenta los hijos que, a su vez, den derecho al mínimo por descendientes regulados en el artículo 58 de la Ley 35/2006.

Si los hijos conviven con ambos padres y éstos optan por la tributación individual, la deducción se prorrateará por partes iguales en la declaración de cada uno.

3\. En cualquier caso, la aplicación de esta deducción exige que la base imponible total no supere el importe de 52.800 euros en el caso de tributación conjunta y de 33.000 euros en el caso de tributación individual, así como la justificación documental, mediante las facturas o los documentos equivalentes correspondientes, los cuales deben mantenerse a disposición de la administración tributaria.

4\. Cuando el contribuyente sea menor de 30 años, tenga reconocido un grado de discapacidad igual o superior al 33%, tenga derecho al mínimo por discapacidad de ascendientes o descendientes en el impuesto sobre la renta de las personas físicas, o sea el padre, la madre o los padres que convivan con el hijo o los hijos sometidos a la patria potestad y que integren una familia numerosa, en los términos que establece el artículo 6 de la Ley 8/2018, de 31 de julio, de apoyo a las familias, o una familia monoparental de las previstas en el artículo 7.7 de la citada Ley 8/2018, o un trabajador autónomo que esté de alta en el régimen especial de trabajadores autónomos o por cuenta propia de la Seguridad Social que proceda un mínimo de 183 días a lo largo del periodo impositivo correspondiente, el límite máximo a que hace referencia el apartado 1 de este artículo será de 350 euros por hijo.

Además, en el supuesto de familias numerosas o monoparentales de las previstas en el artículo 7.7 de la citada Ley 8/2018, los límites de renta a que se refiere el apartado 3 de este artículo se incrementarán en un 20% y, en el caso particular de familias numerosas de categoría especial, en un 30%.

**Artículo 4 bis. Deducción autonómica por gastos de aprendizaje extraescolar de idiomas extranjeros.**

1\. Por el concepto de gastos en el aprendizaje extraescolar de idiomas extranjeros por los hijos que cursen los estudios a que se refiere el artículo 4 anterior, se deducirá el 15 % de los importes destinados a dicho aprendizaje, con el límite de 110 euros por hijo.

2\. A efectos de la aplicación de esta deducción, solo se podrán tener en cuenta los hijos que, a su vez, den derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006.

Si los hijos conviven con ambos padres y estos optan por la tributación individual, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

3\. En cualquier caso, la aplicación de esta deducción exige que la base imponible total no supere el importe de 52.800 euros en el caso de tributación conjunta y de 33.000 euros en el caso de tributación individual, así como la justificación documental, mediante las facturas o los documentos equivalentes correspondientes, los cuales deben mantenerse a disposición de la administración tributaria.

**Artículo 4 ter. Deducción autonómica para cursar estudios de educación superior fuera de la isla de residencia habitual.**

1\. Se establece una deducción de 1.800 euros por cada descendente que dependa económicamente del contribuyente y curse, fuera de la isla del archipiélago balear en que se encuentre la residencia habitual del contribuyente, estudios universitarios, enseñanzas artísticas superiores, formación profesional de grado superior, enseñanzas profesionales de artes plásticas y diseño de grado superior, enseñanzas deportivas de grado superior o cualquier otro estudio que, de acuerdo con la legislación orgánica estatal en materia de educación, se considere educación superior, con el límite del 50 % de la cuota íntegra autonómica. La deducción se aplica a la declaración del ejercicio en el que se empieza el curso académico.

2\. A efectos de aplicar esta deducción, solo se podrán tener en cuenta los descendientes que, a su vez, dan derecho al mínimo por descendientes que regula el artículo 58 de la Ley 35/2006.

Si los descendientes conviven con dos o más ascendientes y estos tributan de manera individual, la deducción se prorrateará por partes iguales en la declaración de cada uno.

3\. Esta deducción no será aplicable en los siguientes casos:

a) Cuando los estudios no completen un curso académico o un mínimo de treinta créditos.

b) Cuando la base imponible total del contribuyente sea superior a 33.000 euros en el caso de tributación individual o a 52.800 en el caso de tributación conjunta.

c) Cuando el descendiente que genera el derecho a la deducción obtenga durante el ejercicio rentas superiores a 8.000 euros.

## 1. Convenciones con las que se fijan los valores esperados

1. **Una sola conversión a `money` por magnitud legal** (ADR 003 §3.d y las `rounding_notes` del
   ticket): la cadena se compone en `decimal` y el redondeo a céntimos se hace una vez por sumando.
   Cada caso lleva su aritmética al lado.
2. **Tope por hijo, no tope de la deducción** (art. 4.1: «hasta el límite máximo de 220 euros por
   hijo»; ADR 004 §8 y `rounding_notes`): la salida del art. 4 es la suma de sumandos ya redondeados,
   y por eso tres hijos con 220,00 entre tres declarantes dan `$219.99` y no `$220.00`.
3. **Desigualdades** (ADR 003 §1.1):
   - «no supere», «no sea superior» → `<=`: el valor exacto cumple (`Textbooks_Income_Individual_At`,
     `Language_Income_Joint_At`, `Higher_Education_Income_Individual_At`).
   - «hasta el límite máximo de 220 euros», «con el límite de 110 euros», «con el límite del 50 %»:
     el importe exactamente igual al tope pertenece a la deducción
     (`Textbooks_Cap_220_At`, `Language_Cap_110_At`, `Higher_Education_Cap_At`).
   - «superior a 8.000 euros» (art. 4 ter.3.c) sería `>` estricto y «un mínimo de treinta créditos»
     (art. 4 ter.3.a) sería `>=`; los dos son hechos del llamador y no atraviesan la interfaz (§6).
4. **La base imponible total es general + ahorro** (arts. 48 y 49 LIRPF): los tres artículos dicen
   «la base imponible total» y la metadata recibe las dos bases por separado, de modo que el umbral
   se compara con la suma (`Textbooks_Income_Is_Total_Base_Above`,
   `Language_Income_Is_Total_Base`, `Higher_Education_Income_Is_Total_Base`).
5. **Prorrateo por partes iguales** (art. 4.2, 4 bis.2 y 4 ter.2): divide tanto la cantidad como el
   tope. El divisor se blinda con `Integer.max of (n, 1)` (ADR 003 §4.4 y `rounding_notes`), así que
   `0` se comporta como `1` (`Textbooks_Zero_Divisor`, `Language_Zero_Divisor`,
   `Higher_Education_Zero_Divisor`).
6. **El importe de una deducción en cuota nunca es negativo** (ADR 003 §4.1, regla de las deducciones
   de la Oleada 2): el resultado se acota en `$0` y, en el art. 4, el suelo se aplica a **cada
   sumando** por separado (`Textbooks_Negative_Expense`,
   `Textbooks_Mixed_Negative_And_Positive_Expenses`). El signo de la base imponible no se recorta:
   una base negativa simplemente no supera ningún límite (`Textbooks_Negative_Base`,
   `Higher_Education_Negative_Base`).
7. **Sin escala autonómica en este ticket.** Los tres artículos son porcentaje o importe fijo con
   tope, condición de renta y prorrateo: no hay tramos que probar ni columna «Cuota íntegra» que
   contrastar. Esa comprobación es del ticket `W2-IB-01`
   (`src/ccaa/tests/test_balearicislands_scale_oracle.catala_en.md`).
8. **Sin fechas en la interfaz.** Ninguno de los tres *scopes* recibe una fecha, así que la clase
   `boundary_dates` no la declara el ticket y aquí no hay 29 de febrero ni fin de mes que probar: el
   devengo no interviene en el importe de estas tres deducciones.
9. **Los `internal` congelados no se pueden aseverar.** Un scope de test de Catala solo expone los
   *outputs* del *scope* probado; los casos están montados para que el importe de la salida
   identifique la rama aplicada.

## 2. Evidencia de las clases de entrada del ticket

Las tres clases declaradas —`negative_money`, `zero_divisor` y `empty_and_singleton_list`— se prueban
como `#[test]` en §3.8, §3.9, §4 y §5. El divisor se fija además aquí, con el literal del cero escrito
una sola vez para que se vea exactamente qué valor recibe el módulo:

```catala
declaration scope W2IB07_Divisor_De_Reparto_Cero:
  output taxpayers_sharing_deduction content integer
```
```catala
scope W2IB07_Divisor_De_Reparto_Cero:
  # Art. 4.2, 4 bis.2 y 4 ter.2: el divisor es el número de declarantes entre los que se reparte
  # la deducción. Cero está fuera del dominio legal —el reparto es «por partes iguales» entre los
  # que conviven con el hijo— y el ticket lo blinda con `Integer.max of (n, 1)`: los tests
  # `Textbooks_Zero_Divisor`, `Language_Zero_Divisor` y `Higher_Education_Zero_Divisor` comprueban
  # que el módulo lo trata como 1.
  definition taxpayers_sharing_deduction equals 0
```

## 3. Artículo 4 — libros de texto

Salvo donde el caso diga otra cosa: un hijo con derecho al mínimo por descendientes, base imponible
general `$20,000.00`, base del ahorro `$0.00`, tributación individual, un declarante con derecho y
ninguna circunstancia del apartado 4.

### 3.1 El tope de 220 euros por hijo (art. 4.1)

| Gasto del hijo | Cálculo | Esperado |
| ---: | :--- | ---: |
| `$219.99` | 100 % × 219,99 = 219,99 < 220,00 | `$219.99` |
| `$220.00` | 100 % × 220,00 = 220,00 = tope | `$220.00` |
| `$220.01` | 100 % × 220,01 = 220,01, recortado | `$220.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_220_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_220_Below:
  # Art. 4.1: «hasta el límite máximo de 220 euros por hijo». u − 0,01 del tope: el 100 % del
  # gasto, 219,99, queda por debajo y el tope no recorta todavía.
  definition result.textbook_expenses equals [$219.99]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $219.99
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_220_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_220_At:
  # Art. 4.1: u del tope. 100 % × 220,00 = 220,00, exactamente el «límite máximo»; el importe
  # igual al tope pertenece a la deducción (ADR 003 §1.1).
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_220_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_220_Above:
  # Art. 4.1: u + 0,01 del tope. 100 % × 220,01 = 220,01, recortado a 220,00.
  definition result.textbook_expenses equals [$220.01]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

### 3.2 El tope reforzado de 350 euros (art. 4.4)

| Gasto | Circunstancia del apartado 4 | Cálculo | Esperado |
| ---: | :--- | :--- | ---: |
| `$349.99` | sí | 349,99 < 350,00 | `$349.99` |
| `$350.00` | sí | 350,00 = tope | `$350.00` |
| `$350.01` | sí | recortado | `$350.00` |
| `$350.00` | no | recortado al tope general de 220,00 | `$220.00` |
| `$220.01` | sí | 220,01 < 350,00 → gasto entero | `$220.01` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_350_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_350_Below:
  # Art. 4.4: con las circunstancias del apartado 4 el límite «será de 350 euros por hijo».
  # u − 0,01: 349,99 queda por debajo del tope reforzado.
  definition result.textbook_expenses equals [$349.99]
  definition result.enhanced_cap_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $349.99
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_350_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_350_At:
  # Art. 4.4: u del tope reforzado. 100 % × 350,00 = 350,00.
  definition result.textbook_expenses equals [$350.00]
  definition result.enhanced_cap_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $350.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_350_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_350_Above:
  # Art. 4.4: u + 0,01 del tope reforzado. 100 % × 350,01 recortado a 350,00.
  definition result.textbook_expenses equals [$350.01]
  definition result.enhanced_cap_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $350.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_350_Requires_Circumstances:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_350_Requires_Circumstances:
  # Art. 4.1 frente a art. 4.4: el mismo gasto de 350,00 sin ninguna circunstancia del
  # apartado 4 se queda en el tope general de 220,00 (350,00 − 220,00 = 130,00 de diferencia).
  definition result.textbook_expenses equals [$350.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Enhanced_Cap_Not_Binding:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Enhanced_Cap_Not_Binding:
  # Art. 4.4: el tope reforzado no altera el 100 % del art. 4.1. Con 220,01 y la circunstancia
  # cumplida la deducción es el gasto entero, porque 220,01 < 350,00.
  definition result.textbook_expenses equals [$220.01]
  definition result.enhanced_cap_circumstances_met equals true
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.01
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Cap_Is_Per_Child:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Cap_Is_Per_Child:
  # Art. 4.1: el tope es «por cada hijo», no un tope único de la deducción. Dos hijos con
  # 1.000,00 cada uno → 220,00 + 220,00 = 440,00, y no 220,00.
  definition result.textbook_expenses equals [$1,000.00; $1,000.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $440.00
```

### 3.3 Límite de renta de la tributación individual (art. 4.3): 33.000,00

| Base general | Ahorro | Total | Esperado |
| ---: | ---: | ---: | ---: |
| `$32,999.99` | `$0.00` | 32.999,99 | `$220.00` |
| `$33,000.00` | `$0.00` | 33.000,00 | `$220.00` |
| `$33,000.01` | `$0.00` | 33.000,01 | `$0.00` |
| `$20,000.00` | `$13,000.00` | 33.000,00 | `$220.00` |
| `$20,000.00` | `$13,000.01` | 33.000,01 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Individual_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Individual_Below:
  # Art. 4.3: «la base imponible total no supere ... 33.000 euros en el caso de tributación
  # individual». u − 0,01: 32.999,99 cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Individual_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Individual_At:
  # Art. 4.3: u de la base imponible total individual. «no supere» es <= (ADR 003 §1.1):
  # 33.000,00 cumple y la deducción se mantiene.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Individual_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Individual_Above:
  # Art. 4.3: u + 0,01. 33.000,01 supera el límite y la deducción entera desaparece: el
  # apartado 3 condiciona «la aplicación de esta deducción», no su importe.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Is_Total_Base_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Is_Total_Base_At:
  # Art. 4.3 habla de «la base imponible total»: general 20.000,00 + ahorro 13.000,00 =
  # 33.000,00, que cumple exactamente el límite.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Is_Total_Base_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Is_Total_Base_Above:
  # Art. 4.3: general 20.000,00 + ahorro 13.000,01 = 33.000,01 supera el límite individual.
  # Una base general de 20.000,00 por sí sola no habría frenado nada: frena la suma.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

### 3.4 Límite de renta de la tributación conjunta (art. 4.3): 52.800,00

| Base general | Modo | Esperado |
| ---: | :--- | ---: |
| `$52,799.99` | conjunta | `$220.00` |
| `$52,800.00` | conjunta | `$220.00` |
| `$52,800.01` | conjunta | `$0.00` |
| `$33,000.01` | conjunta | `$220.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Joint_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Joint_Below:
  # Art. 4.3: «52.800 euros en el caso de tributación conjunta». u − 0,01: 52.799,99 cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Joint_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Joint_At:
  # Art. 4.3: u del límite de la tributación conjunta. 52.800,00 cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Joint_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Joint_Above:
  # Art. 4.3: u + 0,01 del límite conjunto. 52.800,01 supera y no hay deducción.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Joint_Mode_Differs:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Joint_Mode_Differs:
  # Art. 4.3: el umbral depende del modo de tributación. La misma base de 33.000,01 que anula
  # la deducción individual no llega al límite conjunto de 52.800,00.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

### 3.5 Incremento del 20 % (art. 4.4, párrafo segundo): 39.600,00 y 63.360,00

33.000,00 × 1,20 = 39.600,00 y 52.800,00 × 1,20 = 63.360,00.

| Base general | Modo | Esperado |
| ---: | :--- | ---: |
| `$39,599.99` | individual | `$220.00` |
| `$39,600.00` | individual | `$220.00` |
| `$39,600.01` | individual | `$0.00` |
| `$63,359.99` | conjunta | `$220.00` |
| `$63,360.00` | conjunta | `$220.00` |
| `$63,360.01` | conjunta | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Individual_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Individual_Below:
  # Art. 4.4, párrafo segundo: «los límites de renta ... se incrementarán en un 20%».
  # 33.000,00 × 1,20 = 39.600,00. u − 0,01: 39.599,99 cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,599.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Individual_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Individual_At:
  # Art. 4.4: u del límite incrementado en el 20 %: 39.600,00 cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Individual_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Individual_Above:
  # Art. 4.4: u + 0,01 del límite del 20 %: 39.600,01 supera y anula la deducción.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $39,600.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Joint_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Joint_Below:
  # Art. 4.4: 52.800,00 × 1,20 = 63.360,00. u − 0,01 en tributación conjunta: 63.359,99.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,359.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Joint_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Joint_At:
  # Art. 4.4: u de 63.360,00 en tributación conjunta: cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,360.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Joint_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_20_Joint_Above:
  # Art. 4.4: u + 0,01 de 63.360,00 en tributación conjunta: supera.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $63,360.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

### 3.6 Incremento del 30 % (art. 4.4, párrafo segundo): 42.900,00 y 68.640,00

33.000,00 × 1,30 = 42.900,00 y 52.800,00 × 1,30 = 68.640,00.

| Base general | Modo | Esperado |
| ---: | :--- | ---: |
| `$42,899.99` | individual | `$220.00` |
| `$42,900.00` | individual | `$220.00` |
| `$42,900.01` | individual | `$0.00` |
| `$68,639.99` | conjunta | `$220.00` |
| `$68,640.00` | conjunta | `$220.00` |
| `$68,640.01` | conjunta | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Individual_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Individual_Below:
  # Art. 4.4: «en el caso particular de familias numerosas de categoría especial, en un 30%».
  # 33.000,00 × 1,30 = 42.900,00. u − 0,01: 42.899,99 cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Individual_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Individual_At:
  # Art. 4.4: u del límite incrementado en el 30 %: 42.900,00 cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Individual_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Individual_Above:
  # Art. 4.4: u + 0,01 del límite del 30 %: 42.900,01 supera y no hay deducción.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Joint_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Joint_Below:
  # Art. 4.4: 52.800,00 × 1,30 = 68.640,00. u − 0,01 en tributación conjunta: 68.639,99.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,639.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Joint_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Joint_At:
  # Art. 4.4: u de 68.640,00 en tributación conjunta: cumple.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,640.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Joint_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Large_Family_30_Joint_Above:
  # Art. 4.4: u + 0,01 de 68.640,00 en tributación conjunta: supera.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $68,640.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

### 3.7 Prelación de los dos incrementos cuando concurren

La categoría especial es un supuesto de familia numerosa, de modo que los dos porcentajes recaen sobre
el mismo límite y prevalece el 30 %, que es el que el texto enuncia como supuesto «particular».

| Base general | Marca numerosa general | Marca especial | Límite aplicable | Esperado |
| ---: | :--- | :--- | ---: | ---: |
| `$42,899.99` | sí | sí | 42.900,00 | `$220.00` |
| `$42,900.01` | sí | sí | 42.900,00 | `$0.00` |
| `$42,899.99` | sí | no | 39.600,00 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Special_Category_Prevails_At_20_Limit:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Special_Category_Prevails_At_20_Limit:
  # Art. 4.4, párrafo segundo: la categoría especial es un supuesto de familia numerosa, así que
  # los dos incrementos concurren sobre el mismo límite y prevalece el 30 %. Con 42.899,99 y las
  # dos marcas activas la deducción existe: 42.899,99 <= 42.900,00 y > 39.600,00.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Special_Category_Prevails_Above_30_Limit:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Special_Category_Prevails_Above_30_Limit:
  # Art. 4.4: con las dos marcas activas el límite es 42.900,00, así que 42.900,01 supera.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals true
  definition result.general_tax_base equals $42,900.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_General_Category_Only_Above_20_Limit:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_General_Category_Only_Above_20_Limit:
  # Art. 4.4: el contraste con el caso anterior. La misma base de 42.899,99 con la única marca
  # de familia numerosa, sin categoría especial, choca con el límite del 20 %, 39.600,00:
  # 42.899,99 > 39.600,00 y no hay deducción.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals true
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $42,899.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

### 3.8 Borde de importe, suelo y recorrido de la lista

| Caso | Cálculo | Esperado |
| :--- | :--- | ---: |
| Base total 0,00 | 0,00 <= 33.000,00 → 100 % × 220,00 | `$220.00` |
| Gasto `$0.00` | 100 % × 0,00 | `$0.00` |
| Gasto `$0.01` | 100 % × 0,01 | `$0.01` |
| Gasto `-$100.00` | sumando acotado en 0 (ADR 003 §4.1) | `$0.00` |
| Base `-$1,000.00` | no supera el límite → 220,00 | `$220.00` |
| Gastos `[-$100.00; $500.00]` | 0,00 + min(500,00; 220,00) | `$220.00` |
| Lista vacía | no hay sumandos | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Income_Zero_Base:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Income_Zero_Base:
  # Art. 4.3: una base imponible total de 0,00 no supera ningún límite, de modo que el requisito
  # de renta se cumple y el 100 % del gasto se deduce.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Expense_Zero:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Expense_Zero:
  # Art. 4.1: el 100 % de 0,00 euros de gasto es 0,00; el suelo de $0 de ADR 003 §4.1 no cambia
  # nada y no hay deducción que aplicar.
  definition result.textbook_expenses equals [$0.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Expense_One_Cent:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Expense_One_Cent:
  # Art. 4.1: el punto de $0,01 del gasto; el 100 % de un céntimo es un céntimo.
  definition result.textbook_expenses equals [$0.01]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Negative_Expense:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Negative_Expense:
  # `negative_money`. Un gasto de −100,00 no es una cantidad satisfecha: el sumando se acota en
  # $0 (ADR 003 §4.1, regla de las deducciones en cuota) y la deducción es nula.
  definition result.textbook_expenses equals [-$100.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Negative_Base:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Negative_Base:
  # `negative_money` en la base. Una base imponible total de −1.000,00 no supera los 33.000,00
  # del art. 4.3, de modo que el requisito de renta se cumple y la deducción es el 100 % del
  # gasto. Lo que se acota en $0 es la deducción, no la base (ADR 003 §4.1).
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Mixed_Negative_And_Positive_Expenses:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Mixed_Negative_And_Positive_Expenses:
  # `negative_money` dentro de la lista: el suelo de ADR 003 §4.1 se aplica a cada sumando por
  # separado. Primer hijo −100,00 → 0,00; segundo hijo 500,00 → min(500,00; 220,00) = 220,00.
  # Si el suelo se aplicara al total, 400,00 se recortarían igualmente a 220,00; los casos que
  # separan las dos lecturas son los del prorrateo, donde el tope no queda agotado.
  definition result.textbook_expenses equals [-$100.00; $500.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Empty_List:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Empty_List:
  # `empty_and_singleton_list`: sin ningún hijo que curse los estudios del art. 4.1 no hay sumando
  # que recorrer y la deducción es 0,00. Los casos de un solo elemento son todos los demás.
  definition result.textbook_expenses equals []
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.textbooks_deduction = $0.00
```

### 3.9 Prorrateo entre declarantes (art. 4.2, párrafo segundo) y divisor cero

| Gastos | Declarantes | Cálculo | Esperado |
| :--- | ---: | :--- | ---: |
| `[$440.00]` | 2 | min(440,00; 220,00) = 220,00 → / 2 | `$110.00` |
| `[$440.00; $300.00]` | 2 | 220,00 / 2 + 220,00 / 2 | `$220.00` |
| `[$220.00; $220.00; $220.00]` | 3 | 73,33 × 3 (redondeo por sumando) | `$219.99` |
| `[$220.00]` | 0 | divisor blindado a 1 → 220,00 / 1 | `$220.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Prorate_Two_Taxpayers:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Prorate_Two_Taxpayers:
  # Art. 4.2, párrafo segundo: si los hijos conviven con ambos padres y tributan individualmente,
  # la deducción se prorratea por partes iguales, y el Manual de la AEAT precisa que se
  # prorratean «tanto las cantidades satisfechas como el límite máximo». Un hijo con 440,00 →
  # min(440,00; 220,00) = 220,00, entre 2 = 110,00.
  definition result.textbook_expenses equals [$440.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.textbooks_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Prorate_Two_Children_Two_Taxpayers:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Prorate_Two_Children_Two_Taxpayers:
  # Art. 4.2: tope por hijo y prorrateo por declarante. 220,00 / 2 + 220,00 / 2 = 110,00 + 110,00.
  definition result.textbook_expenses equals [$440.00; $300.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.textbooks_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Prorate_Three_Taxpayers_Per_Summand_Rounding:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Prorate_Three_Taxpayers_Per_Summand_Rounding:
  # Art. 4.2 con tres declarantes y tres hijos: 220,00 / 3 = 73,333… y la salida es la suma de
  # sumandos ya redondeados (ADR 004 §8 y `rounding_notes` del ticket): 73,33 × 3 = 219,99, no
  # 220,00. Es el caso que discrimina el redondeo por sumando del redondeo sobre el total.
  definition result.textbook_expenses equals [$220.00; $220.00; $220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.textbooks_deduction = $219.99
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Textbooks_Zero_Divisor:
  output result scope BalearicIslands_education_deductions.BalearicIslandsTextbooksDeduction
scope Test_Oracle_W2IB07_Textbooks_Zero_Divisor:
  # `zero_divisor` sobre `taxpayers_sharing_deduction`. El divisor se blinda con
  # `Integer.max of (n, 1)` (ADR 003 §4.4 y `rounding_notes` del ticket), así que un 0 se
  # comporta como un 1: 220,00 / 1 = 220,00, sin prorrateo ni cociente indefinido.
  definition result.textbook_expenses equals [$220.00]
  definition result.enhanced_cap_circumstances_met equals false
  definition result.large_family_general_or_single_parent_category equals false
  definition result.large_family_special_category equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.textbooks_deduction = $220.00
```

## 4. Artículo 4 bis — aprendizaje extraescolar de idiomas extranjeros

Salvo donde el caso diga otra cosa: un hijo, base imponible general `$20,000.00`, ahorro `$0.00`,
tributación individual y un declarante con derecho.

| Caso | Cálculo | Esperado |
| :--- | :--- | ---: |
| `[$700.00]` | 15 % × 700,00 = 105,00 | `$105.00` |
| `[$730.00]` | 15 % × 730,00 = 109,50 | `$109.50` |
| `[$733.29]` | 15 % × 733,29 = 109,9935 → 109,99, un céntimo por debajo del tope (no muerde) | `$109.99` |
| `[$733.33]` | 15 % × 733,33 = 109,9995 → 110,00 | `$110.00` |
| `[$733.34]` | 15 % × 733,34 = 110,001 → tope | `$110.00` |
| `[$733.40]` | 15 % × 733,40 = 110,010 → 110,01 antes del tope, recortado a 110,00 | `$110.00` |
| `[$740.00]` | 15 % × 740,00 = 111,00 → tope | `$110.00` |
| `[$0.00]` | 0,00 | `$0.00` |
| `[$0.01]` | 15 % × 0,01 = 0,0015 → 0,00 | `$0.00` |
| `[]` | sin hijos, sin base | `$0.00` |
| `[$700.00; $700.00]` | 15 % × 1.400,00 = 210,00 < 220,00 | `$210.00` |
| `[$733.33; $733.33]` | 15 % × 1.466,66 = 219,999 → 220,00 = 2 × 110,00 | `$220.00` |
| `[$750.00; $750.00]` | 15 % × 1.500,00 = 225,00 → tope 220,00 | `$220.00` |
| `[$2,000.00; $100.00]` | 15 % × 2.100,00 = 315,00 → tope 220,00 | `$220.00` |
| `[$2,000.00; $100.00]`, 2 declarantes | 220,00 / 2 | `$110.00` |
| `[$1,200.00]`, 3 declarantes | min(180,00; 110,00) / 3 = 36,666… | `$36.67` |
| `[$800.00]`, divisor 0 | 110,00 / 1 | `$110.00` |
| `[-$100.00]` | −15,00 acotado en 0 | `$0.00` |
| `[-$100.00; $800.00]` | 15 % × 700,00 = 105,00 | `$105.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Below_Cap:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Below_Cap:
  # Art. 4 bis.1: «se deducirá el 15 % de los importes destinados a dicho aprendizaje».
  # 15 % × 700,00 = 105,00, por debajo del límite de 110,00.
  definition result.language_expenses equals [$700.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $105.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Below_Cap_Mid:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Below_Cap_Mid:
  # Art. 4 bis.1: 15 % × 730,00 = 109,50, justo un céntimo por debajo del límite.
  definition result.language_expenses equals [$730.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $109.50
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Cap_110_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Cap_110_At:
  # Art. 4 bis.1: u del límite. El gasto cuyo 15 % es exactamente el tope es 110,00 / 0,15 =
  # 733,333…; se usa 733,33 → 15 % = 109,9995 → 110,00 tras el redondeo único a céntimos, de
  # modo que el tope y el producto coinciden en el límite.
  definition result.language_expenses equals [$733.33]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Cap_110_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Cap_110_Above:
  # Art. 4 bis.1: u + 0,01 del gasto. 15 % × 733,34 = 110,001, recortado al límite de 110,00.
  definition result.language_expenses equals [$733.34]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Cap_110_PreCap_109_99:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Cap_110_PreCap_109_99:
  # Art. 4 bis.1: «se deducirá el 15 % de los importes destinados a dicho aprendizaje, con el
  # límite de 110 euros por hijo». Punto u − 0,01 del tope, escrito como el importe PREVIO al
  # límite: el gasto de un número entero de céntimos cuyo 15 % redondeado a céntimos (una sola
  # conversión a `money`, ADR 003 §3.d) es exactamente un céntimo menos que el tope.
  # El 15 % exacto de 109,99 exigiría 109,99 / 0,15 = 733,2666…, que no es un importe en
  # céntimos; el mayor gasto en céntimos cuyo 15 % queda por debajo de 109,995 es 733,29:
  # 733,29 × 0,15 = 109,9935 → $109.99. Un céntimo más de gasto (733,30 × 0,15 = 109,9950) ya
  # redondea a 110,00, de modo que este caso es el último que no toca el tope.
  # Como el importe previo queda por debajo del límite, el límite no muerde y la deducción es
  # el propio $109.99: con el tope aplicado a un importe fijo de 110,00 saldría $110.00.
  definition result.language_expenses equals [$733.29]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $109.99
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Cap_110_PreCap_110_01:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Cap_110_PreCap_110_01:
  # Art. 4 bis.1: mismo precepto, «con el límite de 110 euros por hijo». Punto u + 0,01 del tope,
  # escrito como el importe PREVIO al límite: 733,40 × 0,15 = 110,010 → una sola conversión a
  # `money` (ADR 003 §3.d) → $110.01, exactamente un céntimo por encima del límite. Sin el tope
  # la deducción sería $110.01 y con el tope es el importe aseverado, $110.00: el céntimo que
  # separa los dos resultados es el que este caso discrimina.
  definition result.language_expenses equals [$733.40]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Cap_110_High_Expense:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Cap_110_High_Expense:
  # Art. 4 bis.1: 15 % × 740,00 = 111,00 > 110,00; la deducción se queda en el límite.
  definition result.language_expenses equals [$740.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Expense_Zero:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Expense_Zero:
  # Art. 4 bis.1: el 15 % de 0,00 es 0,00.
  definition result.language_expenses equals [$0.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Expense_One_Cent:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Expense_One_Cent:
  # Art. 4 bis.1: 15 % × 0,01 = 0,0015, que redondeado a céntimos es 0,00. El punto de $0,01 del
  # gasto no genera deducción.
  definition result.language_expenses equals [$0.01]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Empty_List:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Empty_List:
  # `empty_and_singleton_list`: sin hijos que aprendan idiomas no hay base de la deducción.
  definition result.language_expenses equals []
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Two_Children_Below_Cap:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Two_Children_Below_Cap:
  # Art. 4 bis.1 con dos hijos y el límite global congelado: 15 % × (700,00 + 700,00) = 210,00,
  # por debajo de 110,00 × 2 = 220,00.
  definition result.language_expenses equals [$700.00; $700.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $210.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Two_Children_At_Cap:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Two_Children_At_Cap:
  # Art. 4 bis.1: 15 % × (733,33 + 733,33) = 15 % × 1.466,66 = 219,999 → 220,00, que es el
  # límite global 110,00 × 2.
  definition result.language_expenses equals [$733.33; $733.33]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Two_Children_Above_Cap:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Two_Children_Above_Cap:
  # Art. 4 bis.1: 15 % × (750,00 + 750,00) = 225,00, recortado a 110,00 × 2 = 220,00.
  definition result.language_expenses equals [$750.00; $750.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Global_Cap_Reading:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Global_Cap_Reading:
  # Lectura global del límite que congela la `catala-metadata` (D-IB-05; Manual de la AEAT: «el
  # límite puede aplicarse de forma global para el conjunto de hijos»). 15 % × (2.000,00 +
  # 100,00) = 315,00, recortado a 110,00 × 2 = 220,00. La lectura estrictamente individual daría
  # min(300,00; 110,00) + min(15,00; 110,00) = 125,00: es el caso que separa las dos lecturas.
  definition result.language_expenses equals [$2,000.00; $100.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $220.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Prorate_Two_Taxpayers:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Prorate_Two_Taxpayers:
  # Art. 4 bis.2: «la deducción se prorrateará por partes iguales en la declaración de cada uno
  # de ellos». 110,00 × 2 / 2 = 110,00, el mismo importe que el caso global con dos hijos.
  definition result.language_expenses equals [$2,000.00; $100.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Prorate_Three_Taxpayers:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Prorate_Three_Taxpayers:
  # Art. 4 bis.2: un hijo con 1.200,00 → min(15 % × 1.200,00 = 180,00; 110,00 × 1) = 110,00,
  # entre 3 = 36,666… → 36,67.
  definition result.language_expenses equals [$1,200.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.foreign_language_learning_deduction = $36.67
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Zero_Divisor:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Zero_Divisor:
  # `zero_divisor`: con el divisor blindado a `Integer.max of (n, 1)` un 0 se comporta como 1 y la
  # deducción es el tope entero, 110,00.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Negative_Expense:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Negative_Expense:
  # `negative_money`: 15 % × (−100,00) = −15,00, que se acota en $0 porque la deducción en cuota
  # nunca es negativa (ADR 003 §4.1).
  definition result.language_expenses equals [-$100.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Mixed_Signs:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Mixed_Signs:
  # `negative_money` dentro de la lista: el porcentaje se aplica al agregado del art. 4 bis.1
  # (`deductible_expenses` es un único `decimal` en la metadata congelada), 15 % × (800,00 −
  # 100,00) = 105,00, por debajo del tope de 110,00. El suelo de $0 solo hace falta cuando el
  # agregado es negativo, como en el caso anterior.
  definition result.language_expenses equals [-$100.00; $800.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $105.00
```

Límite de renta del art. 4 bis.3, con `[$800.00]`, que daría 110,00 si el límite se cumpliera:

| Base general | Ahorro | Modo | Total | Esperado |
| ---: | ---: | :--- | ---: | ---: |
| `$32,999.99` | `$0.00` | individual | 32.999,99 | `$110.00` |
| `$33,000.00` | `$0.00` | individual | 33.000,00 | `$110.00` |
| `$33,000.01` | `$0.00` | individual | 33.000,01 | `$0.00` |
| `$52,799.99` | `$0.00` | conjunta | 52.799,99 | `$110.00` |
| `$52,800.00` | `$0.00` | conjunta | 52.800,00 | `$110.00` |
| `$52,800.01` | `$0.00` | conjunta | 52.800,01 | `$0.00` |
| `$20,000.00` | `$13,000.01` | individual | 33.000,01 | `$0.00` |
| `$39,600.00` | `$0.00` | individual | 39.600,00 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_Individual_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_Individual_Below:
  # Art. 4 bis.3: el límite de renta es el mismo del art. 4.3. u − 0,01: 32.999,99 cumple.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_Individual_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_Individual_At:
  # Art. 4 bis.3: u del límite individual; 33.000,00 cumple («no supere»).
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_Individual_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_Individual_Above:
  # Art. 4 bis.3: u + 0,01. 33.000,01 supera el límite y la deducción desaparece entera.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_Joint_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_Joint_Below:
  # Art. 4 bis.3: límite de 52.800,00 en conjunta. u − 0,01: 52.799,99 cumple.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_Joint_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_Joint_At:
  # Art. 4 bis.3: u del límite conjunto; 52.800,00 cumple.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $110.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_Joint_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_Joint_Above:
  # Art. 4 bis.3: u + 0,01 del límite conjunto; 52.800,01 supera.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_Is_Total_Base:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_Is_Total_Base:
  # Art. 4 bis.3 exige que «la base imponible total» no supere el límite: general 20.000,00 +
  # ahorro 13.000,01 = 33.000,01, que supera el umbral individual aunque la base general sola esté
  # muy por debajo.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Language_Income_No_Large_Family_Increment:
  output result scope BalearicIslands_education_deductions.BalearicIslandsForeignLanguageLearningDeduction
scope Test_Oracle_W2IB07_Language_Income_No_Large_Family_Increment:
  # Art. 4 bis.3 no contiene el incremento del 20 % del art. 4.4: una base de 39.600,00, que en
  # libros de texto quedaría dentro con familia numerosa, aquí supera los 33.000,00 y anula la
  # deducción.
  definition result.language_expenses equals [$800.00]
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foreign_language_learning_deduction = $0.00
```

## 5. Artículo 4 ter — estudios superiores fuera de la isla de residencia

Salvo donde el caso diga otra cosa: un descendiente, base imponible general `$20,000.00`, ahorro
`$0.00`, tributación individual, un declarante y cuota íntegra autonómica `$100,000.00`.

### 5.1 Importe fijo por descendiente (art. 4 ter.1)

| Caso | Cálculo | Esperado |
| :--- | :--- | ---: |
| 1 descendiente | 1.800,00 × 1 | `$1,800.00` |
| 0 descendientes | 1.800,00 × 0 | `$0.00` |
| 2 descendientes | 1.800,00 × 2 | `$3,600.00` |
| 3 descendientes | 1.800,00 × 3 | `$5,400.00` |

### 5.2 Tope del 50 % de la cuota íntegra autonómica (art. 4 ter.1)

Con un descendiente, la cuota que iguala la deducción es 1.800,00 / 0,5 = 3.600,00; con dos, 7.200,00.

| Cuota íntegra | Descendientes | 50 % de la cuota | Esperado |
| ---: | ---: | ---: | ---: |
| `$3,599.98` | 1 | 1.799,99 | `$1,799.99` |
| `$3,600.00` | 1 | 1.800,00 | `$1,800.00` |
| `$3,600.02` | 1 | 1.800,01 | `$1,800.00` |
| `$7,199.98` | 2 | 3.599,99 | `$3,599.99` |
| `$7,200.00` | 2 | 3.600,00 | `$3,600.00` |
| `$7,200.02` | 2 | 3.600,01 | `$3,600.00` |
| `$0.00` | 1 | 0,00 | `$0.00` |
| `$0.02` | 1 | 0,01 | `$0.01` |
| `-$1,000.00` | 1 | −500,00 | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_One_Descendant:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_One_Descendant:
  # Art. 4 ter.1: «una deducción de 1.800 euros por cada descendente». Un descendiente y cuota
  # íntegra autonómica de 100.000,00 → tope del 50 % = 50.000,00, que no aprieta.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_No_Descendant:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_No_Descendant:
  # Art. 4 ter.1: sin descendientes que cursen los estudios no hay deducción; 1.800,00 × 0 = 0,00.
  definition result.qualifying_descendants_count equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Two_Descendants:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Two_Descendants:
  # Art. 4 ter.1: 1.800,00 × 2 = 3.600,00, y el tope del 50 % de 100.000,00 = 50.000,00 no aprieta.
  definition result.qualifying_descendants_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $3,600.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Three_Descendants:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Three_Descendants:
  # Art. 4 ter.1: 1.800,00 × 3 = 5.400,00.
  definition result.qualifying_descendants_count equals 3
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $5,400.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Cap_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Cap_Below:
  # Art. 4 ter.1: «con el límite del 50 % de la cuota íntegra autonómica». u − 0,01 de la cuota
  # que iguala el tope (1.800,00 / 0,5 = 3.600,00): 3.599,98 → tope 1.799,99, que recorta los
  # 1.800,00.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $3,599.98
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,799.99
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Cap_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Cap_At:
  # Art. 4 ter.1: u de la cuota, 3.600,00 → 50 % = 1.800,00, exactamente la deducción; el tope se
  # cumple con el valor exacto.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $3,600.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Cap_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Cap_Above:
  # Art. 4 ter.1: u + 0,01 de la cuota, 3.600,02 → tope 1.800,01, que no recorta 1.800,00.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $3,600.02
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Cap_Two_Descendants_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Cap_Two_Descendants_Below:
  # Art. 4 ter.1 con dos descendientes: la cuota que iguala los 3.600,00 es 7.200,00. u − 0,01:
  # 7.199,98 → tope 3.599,99.
  definition result.qualifying_descendants_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,199.98
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $3,599.99
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Cap_Two_Descendants_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Cap_Two_Descendants_At:
  # Art. 4 ter.1: u de la cuota con dos descendientes, 7.200,00 → tope 3.600,00.
  definition result.qualifying_descendants_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,200.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $3,600.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Cap_Two_Descendants_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Cap_Two_Descendants_Above:
  # Art. 4 ter.1: u + 0,01, 7.200,02 → tope 3.600,01, que no recorta.
  definition result.qualifying_descendants_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $7,200.02
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $3,600.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Zero_Gross_Tax:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Zero_Gross_Tax:
  # Art. 4 ter.1: con cuota íntegra autonómica de 0,00 el 50 % es 0,00 y la deducción queda en 0,00.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Tiny_Gross_Tax:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Tiny_Gross_Tax:
  # Art. 4 ter.1: cuota de 0,02 → 50 % = 0,01, que es la deducción: el punto de $0,01 de la cadena.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $0.02
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Negative_Gross_Tax:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Negative_Gross_Tax:
  # `negative_money`: una cuota íntegra de −1.000,00 da un tope de −500,00; la deducción en cuota se
  # acota en $0 (ADR 003 §4.1).
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals -$1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.00
```

### 5.3 Prorrateo (art. 4 ter.2), límite de renta (art. 4 ter.3.b) y divisor cero

| Caso | Cálculo | Esperado |
| :--- | :--- | ---: |
| 1 descendiente, 2 declarantes, cuota 100.000,00 | 1.800,00 / 2 = 900,00 | `$900.00` |
| 1 descendiente, 3 declarantes | 1.800,00 / 3 = 600,00 | `$600.00` |
| 2 descendientes, 2 declarantes | 3.600,00 / 2 = 1.800,00 | `$1,800.00` |
| 1 descendiente, 2 declarantes, cuota 1.000,00 | min(900,00; 500,00) = 500,00 | `$500.00` |
| 1 descendiente, divisor 0 | 1.800,00 / 1 | `$1,800.00` |
| 0 descendientes, divisor 0 | 0,00 / 1 | `$0.00` |
| base `$32,999.99` | no es superior a 33.000,00 | `$1,800.00` |
| base `$33,000.00` | no es superior a 33.000,00 | `$1,800.00` |
| base `$33,000.01` | superior | `$0.00` |
| base `$52,799.99`, conjunta | no es superior a 52.800,00 | `$1,800.00` |
| base `$52,800.00`, conjunta | no es superior a 52.800,00 | `$1,800.00` |
| base `$52,800.01`, conjunta | superior | `$0.00` |
| general `$20,000.00` + ahorro `$13,000.01` | total 33.000,01, superior | `$0.00` |
| base `$39,600.00` | sin incrementos del art. 4.4 → superior | `$0.00` |
| base `-$5,000.00` | no es superior a 33.000,00 | `$1,800.00` |

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Prorate_Two_Taxpayers:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Prorate_Two_Taxpayers:
  # Art. 4 ter.2: «la deducción se prorrateará por partes iguales en la declaración de cada uno».
  # 1.800,00 × 1 / 2 = 900,00, con tope de 50.000,00 que no aprieta.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.higher_education_away_from_island_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Prorate_Three_Taxpayers:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Prorate_Three_Taxpayers:
  # Art. 4 ter.2: 1.800,00 / 3 = 600,00.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.higher_education_away_from_island_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Prorate_Two_Descendants_Two_Taxpayers:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Prorate_Two_Descendants_Two_Taxpayers:
  # Art. 4 ter.2: 1.800,00 × 2 / 2 = 1.800,00.
  definition result.qualifying_descendants_count equals 2
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Prorate_Then_Cap:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Prorate_Then_Cap:
  # Art. 4 ter.1 y 2: el tope es de la declaración del contribuyente, que es quien aplica su parte
  # de la deducción («con el límite del 50 % de la cuota íntegra autonómica» de su propia
  # declaración, y `rounding_notes` del ticket ordena prorratear y después acotar). 1.800,00 / 2 =
  # 900,00 contra un tope de 50 % × 1.000,00 = 500,00 → 500,00. Acotar antes de prorratear daría
  # 500,00 / 2 = 250,00: el caso separa los dos órdenes.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.higher_education_away_from_island_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Zero_Divisor:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Zero_Divisor:
  # `zero_divisor`: con el divisor blindado a `Integer.max of (n, 1)` un 0 se comporta como 1 y la
  # deducción es el importe completo, 1.800,00.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Zero_Descendants_Zero_Divisor:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Zero_Descendants_Zero_Divisor:
  # `zero_divisor` con el recuento a cero: 1.800,00 × 0 / 1 = 0,00.
  definition result.qualifying_descendants_count equals 0
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_Individual_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_Individual_Below:
  # Art. 4 ter.3.b): u − 0,01 del límite individual, 32.999,99 no es superior a 33.000,00 y la
  # deducción procede.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_Individual_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_Individual_At:
  # Art. 4 ter.3.b): la deducción no se aplica cuando la base «sea superior a 33.000 euros»;
  # 33.000,00 no es superior, de modo que la deducción procede.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $33,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_Individual_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_Individual_Above:
  # Art. 4 ter.3.b): 33.000,01 sí es superior y la deducción no se aplica.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_Joint_Below:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_Joint_Below:
  # Art. 4 ter.3.b): u − 0,01 del límite conjunto, 52.799,99 no es superior y la deducción procede.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_Joint_At:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_Joint_At:
  # Art. 4 ter.3.b): «o a 52.800 en el caso de tributación conjunta». 52.800,00 no es superior.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $52,800.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_Joint_Above:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_Joint_Above:
  # Art. 4 ter.3.b): 52.800,01 es superior al límite conjunto.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_Is_Total_Base:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_Is_Total_Base:
  # Art. 4 ter.3.b) habla de «la base imponible total»: general 20.000,00 + ahorro 13.000,01 =
  # 33.000,01, superior al umbral individual.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,000.01
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Income_No_Increment:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Income_No_Increment:
  # Art. 4 ter.3.b) no recoge los incrementos del 20 % y del 30 % del art. 4.4: 39.600,00 supera
  # los 33.000,00 y la deducción no se aplica.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals $39,600.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2IB07_Higher_Education_Negative_Base:
  output result scope BalearicIslands_education_deductions.BalearicIslandsHigherEducationAwayFromIslandDeduction
scope Test_Oracle_W2IB07_Higher_Education_Negative_Base:
  # `negative_money` en la base: −5.000,00 no es superior a 33.000,00, el requisito de renta se
  # cumple y la deducción es 1.800,00.
  definition result.qualifying_descendants_count equals 1
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.regional_gross_tax equals $100,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.higher_education_away_from_island_deduction = $1,800.00
```

## 6. Umbrales del backlog que no atraviesan la interfaz

El backlog declara quince umbrales. Doce están probados arriba: `$220.00`, `$350.00`, `$110.00`,
`$33,000.00`, `$39,600.00`, `$42,900.00`, `$52,800.00`, `$63,360.00`, `$68,640.00`, y el 100 %, el
15 % y el 50 % como tipos de la deducción con su tope. Los tres restantes son hechos del llamador y no
tienen caso posible desde la interfaz congelada:
1. **«30 años»** (art. 4.4) y las demás circunstancias del apartado 4 —el 33 % de discapacidad, el
   mínimo por discapacidad de ascendientes o descendientes, la familia monoparental del art. 7.7 de
   la Ley 8/2018 y los 183 días de alta como autónomo— llegan resueltas en la única entrada booleana
   `enhanced_cap_circumstances_met`. La frontera de edad no se puede sondear a través de un booleano:
   lo que el *scope* decide es cuál de los dos topes aplica, y eso sí está probado en §3.2.
2. **«30 créditos»** (art. 4 ter.3.a) y **«rentas superiores a 8.000 euros»** del descendiente
   (art. 4 ter.3.c): la metadata congelada dice expresamente que son hechos del llamador, que entrega
   solo los descendientes que cumplen. No hay entrada sobre la que escribir la frontera de 8.000,00
   euros (7.999,99 / 8.000,00 / 8.000,01) ni la de 30 créditos (29 / 30 / 31).
3. El **art. 4.2, el 4 bis.2 y el 4 ter.2** exigen además que los hijos den derecho al mínimo por
   descendientes del art. 58 de la Ley 35/2006: también es un hecho del llamador, que entrega la lista
   ya depurada.

Los tres puntos de cada umbral en dinero que sí atraviesan la interfaz están en este fichero como
importe literal del `definition` que mueve la entrada, no solo como cifra de la prosa:

| Umbral | u − 0,01 | u | u + 0,01 |
| ---: | :--- | :--- | :--- |
| `$220.00` (art. 4.1) | `Textbooks_Cap_220_Below` | `Textbooks_Cap_220_At` | `Textbooks_Cap_220_Above` |
| `$350.00` (art. 4.4) | `Textbooks_Cap_350_Below` | `Textbooks_Cap_350_At` | `Textbooks_Cap_350_Above` |
| `$110.00` (art. 4 bis.1) | `Language_Cap_110_PreCap_109_99` (previo al tope, 109,99) | `Language_Cap_110_At` (previo 110,00) | `Language_Cap_110_PreCap_110_01` (previo 110,01) y `Language_Cap_110_Above` (previo 110,001) |
| `$33,000.00` (art. 4.3, 4 bis.3 y 4 ter.3.b) | `Textbooks_Income_Individual_Below`, `Language_Income_Individual_Below`, `Higher_Education_Income_Individual_Below` | `…_Individual_At` (los tres) | `…_Individual_Above` (los tres) |
| `$39,600.00` (art. 4.4, +20 % individual) | `Textbooks_Large_Family_20_Individual_Below` | `Textbooks_Large_Family_20_Individual_At` | `Textbooks_Large_Family_20_Individual_Above` |
| `$42,900.00` (art. 4.4, +30 % individual) | `Textbooks_Large_Family_30_Individual_Below` | `Textbooks_Large_Family_30_Individual_At` | `Textbooks_Large_Family_30_Individual_Above` |
| `$52,800.00` (art. 4.3, 4 bis.3 y 4 ter.3.b) | `Textbooks_Income_Joint_Below`, `Language_Income_Joint_Below`, `Higher_Education_Income_Joint_Below` | `…_Joint_At` (los tres) | `…_Joint_Above` (los tres) |
| `$63,360.00` (art. 4.4, +20 % conjunta) | `Textbooks_Large_Family_20_Joint_Below` | `Textbooks_Large_Family_20_Joint_At` | `Textbooks_Large_Family_20_Joint_Above` |
| `$68,640.00` (art. 4.4, +30 % conjunta) | `Textbooks_Large_Family_30_Joint_Below` | `Textbooks_Large_Family_30_Joint_At` | `Textbooks_Large_Family_30_Joint_Above` |

El tope del 50 % de la cuota íntegra autonómica del art. 4 ter.1 no es un umbral en dinero del backlog
(el importe lo fija la cuota), y sus tres puntos —cuota 3.599,98 / 3.600,00 / 3.600,02 con un
descendiente y 7.199,98 / 7.200,00 / 7.200,02 con dos— están probados en §5.2.
