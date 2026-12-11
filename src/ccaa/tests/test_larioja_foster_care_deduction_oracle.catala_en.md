> Using LaRioja_foster_care_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-LR-07 Deducción por menor en acogimiento familiar de urgencia, temporal o permanente o guarda con fines de adopción (art. 32.4)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), artículo 32.4, líneas 489-498. La interfaz que se prueba
es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/la_rioja.json`, con huella
`5cf06ea9966fb8b02cbdb4a00b71048f5444648f5e8d1fdbb888ac938efd7ec3`.

## 0. Texto fijado (cita literal)

###### 4\. Deducción de 300 euros por cada menor que haya convivido o conviva con el contribuyente dentro del periodo impositivo, en régimen de acogimiento familiar de urgencia, temporal o permanente, o guarda con fines de adopción, formalizado por el órgano judicial o administrativo competente en materia de menores de esta Comunidad Autónoma de La Rioja.

Los contribuyentes con residencia en la Comunidad Autónoma de La Rioja que tengan en su domicilio un menor en régimen de acogimiento familiar de urgencia, temporal o permanente, o guarda con fines de adopción, formalizado por el órgano judicial o administrativo competente de la Comunidad Autónoma de La Rioja, podrán deducir la cantidad de 300 euros por cada uno de dichos menores. Si se optase por declaraciones individuales, cada uno de los contribuyentes con derecho a la deducción se aplicará el 50 % de la misma.

Para tener derecho a esta deducción, los contribuyentes deberán convivir con el menor 183 o más días durante el periodo impositivo. Si el tiempo de convivencia durante el periodo impositivo fuese inferior a 183 días y superior a 90 días, la deducción será de 150 euros por cada menor acogido.

Podrá aplicarse la deducción correspondiente el contribuyente que haya acogido durante el ejercicio a distintos menores, sin que la estancia de ninguno de ellos supere los 90 días, siempre que la suma de los periodos de los distintos acogimientos sí supere, al menos, dicho plazo.

No procederá la deducción por acogimiento familiar cuando se hubiese producido la adopción del menor por la misma familia durante el periodo impositivo.

## 1. Interfaz congelada que se prueba

| *Scope* | Entrada | Tipo | Uso en el cálculo |
| :--- | :--- | :--- | :--- |
| `LaRiojaFosterCareDeduction` | `foster_placements` | `list of LaRiojaFosterPlacement` | art. 32.4: un sumando por menor; los de 90 días o menos se computan por la suma de sus estancias |
| | `filing_mode` | `Fiscal_types.FilingMode` | «Si se optase por declaraciones individuales … el 50 %» |
| | `taxpayers_sharing_deduction` | `integer` | «contribuyentes con derecho a la deducción sobre los mismos menores»: divisor del reparto |
| | salida `foster_care_deduction` | `money` | suma de los sumandos, repartida y redondeada una vez |

`LaRiojaFosterPlacement` lleva `cohabitation_days` (integer) y `adopted_by_same_family_in_period`
(boolean). El régimen de acogimiento o guarda «formalizado por el órgano judicial o administrativo
competente en materia de menores de esta Comunidad Autónoma de La Rioja» y la residencia en La Rioja
del párrafo segundo son hechos del llamador: no son campos de la estructura y el `scope` no puede
tantearlos desde este fichero.

## 2. Reglas de traducción aplicadas (ADR 003, ADR 006 §16 y convenciones del fragmento)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «convivir con el menor 183 o más días» | `cohabitation_days >= 183` → 300,00 | lectura literal |
| «inferior a 183 días y superior a 90 días» | `90 < cohabitation_days < 183` → 150,00 | lectura literal |
| «sin que la estancia de ninguno de ellos supere los 90 días» | `cohabitation_days <= 90` entra en la bolsa de estancias cortas | ADR 003 §1.1 («supere» es `>`) |
| «la suma de los periodos de los distintos acogimientos sí supere … dicho plazo» | `suma > 90` (no `>=`): 90 exactos no dan derecho | ADR 003 §1.1 |
| tramos de la bolsa de estancias cortas | `suma >= 183` → 300,00; `90 < suma < 183` → 150,00; `suma <= 90` → 0,00 | art. 32.4, párrafo cuarto, con los mismos tramos del párrafo tercero (nota del backlog y ejemplos del Manual de Renta 2025) |
| «se aplicará el 50 % de la misma» y «cada uno de los contribuyentes con derecho» | **una sola fracción**: `1 ÷ Integer.max of (taxpayers_sharing_deduction, 1)` en `decimal` si `filing_mode` es `Individual`; 1 si es `Joint` | ADR 006 §16: el 50 % es el reparto entre los contribuyentes con derecho, no una reducción que se apile a otro divisor |
| «No procederá la deducción … cuando se hubiese producido la adopción» | el menor adoptado no devenga sumando **ni computa días** en la bolsa | lectura literal, por menor (el campo es de la estructura) |
| deducción en cuota | suelo en `$0` en el total y en cada sumando | ADR 003 §4.1 |
| redondeo | la cadena entera (suma de sumandos y fracción única del reparto) se arrastra en `decimal` y se convierte a `money` **una sola vez** | ADR 003 §3.d.1 |

### 2.1 Cómo se compone la salida

1. **Sumando por menor.** Un menor con `adopted_by_same_family_in_period` aporta 0. Un menor con
   `cohabitation_days >= 183` aporta 300,00. Uno con `90 < cohabitation_days < 183` aporta 150,00. Uno
   con `0 < cohabitation_days <= 90` aporta 0 en su propio sumando: su estancia va a la bolsa del
   párrafo cuarto.
2. **Bolsa de estancias cortas.** Se suman los días de los menores no adoptados con
   `cohabitation_days <= 90`. Si la suma **supera** 90 días, la bolsa devenga 300,00 cuando la suma
   alcanza 183 y 150,00 cuando se queda por debajo de 183. Si la suma no supera 90, no devenga nada.
   Una estancia de 0 días o negativa no computa.
3. **Reparto y redondeo.** El total se multiplica por la **fracción única** del art. 32.4: en la
   declaración individual, `1 ÷ Integer.max of (taxpayers_sharing_deduction, 1)` —con dos
   contribuyentes con derecho es exactamente el 50 % del párrafo segundo, y con uno solo la
   deducción es íntegra, porque «cada uno de los contribuyentes con derecho» presupone que hay más
   de uno—; en la conjunta, 1, porque no hay reparto (ADR 006 §16). La conversión a `money` es única.

Los tres ejemplos del Manual de Renta 2025 que recoge la nota del backlog son la comprobación de la
bolsa: 3 × 40 = 120 días → 150,00; 3 × 70 = 210 días → 300,00; 200 días sueltos (300,00) + 2 × 60 =
120 (150,00) → 450,00. Los tres están en este fichero.

## 3. Fronteras y clases de entrada cubiertas

Los dos umbrales del ticket son enteros de días, así que la frontera `u ± 0,01` no es expresable: la
frontera equivalente en un dominio de enteros es `u ± 1`, que es la que se prueba (`AGENTS.md` §3).

| Frontera del ticket | `u − 1` | `u` | `u + 1` |
| :--- | :--- | :--- | :--- |
| 90 días (art. 32.4, párrafo tercero y cuarto) | 89 días → `$0.00` | 90 días → `$0.00` (ni sumando propio ni suma que «supere» 90) | 91 días → `$150.00` |
| 183 días (art. 32.4, párrafo tercero) | 182 días → `$150.00` | 183 días → `$300.00` | 184 días → `$300.00` |
| 183 días en la bolsa de estancias cortas | suma 182 (90 + 90 + 2) → `$150.00` | suma 183 (90 + 90 + 3) → `$300.00` | — |
| 90 días en la bolsa de estancias cortas | suma 89 (44 + 45) → `$0.00` | suma 90 (45 + 45) → `$0.00` | suma 91 (45 + 46) → `$150.00` |
| 0 días | — | 0 días → `$0.00` | 1 día → `$0.00` |
| importes fijos $300.00 y $150.00 | no son umbrales: son cuantías que no se comparan con nada; se fijan con los casos de 184, 365 y 400 días | | |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `zero_divisor` (declarada) | `taxpayers_sharing_deduction = 0` con un menor de 200 días y un solo contribuyente: el divisor se acota a 1 y la deducción es la íntegra en las dos modalidades ($300.00 en conjunta y $300.00 en individual, porque la fracción única es `1 ÷ 1`) |
| `empty_and_singleton_list` (declarada) | lista vacía → `$0.00`, y lista de un solo menor (183 días) → `$300.00` |
| `negative_money` (no declarada) | no aplica: la interfaz congelada no tiene ninguna entrada `money` |
| `boundary_dates` (no declarada) | no aplica: la interfaz congelada no tiene ninguna entrada de fecha; la convivencia llega ya contada en días por el llamador |

## 4. Casos

Los literales de la estructura se escriben cualificados con el módulo:
`LaRioja_foster_care_deduction.LaRiojaFosterPlacement` con sus dos campos (`cohabitation_days`,
`adopted_by_same_family_in_period`).

### 4.1 Art. 32.4, párrafo tercero — frontera de 90 días

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_89_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_89_Zero:
  # «inferior a 183 días y superior a 90 días»: 89 días no superan 90, así que el menor no devenga
  # sumando propio; y la bolsa de estancias cortas exige que la suma «supere» los 90 (ADR 003 §1.1),
  # luego 89 tampoco la activa. Resultado: 0,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 89 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_90_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_90_Zero:
  # Frontera exacta de 90: «sin que la estancia de ninguno de ellos supere los 90 días» la admite en
  # la bolsa, pero la bolsa exige que la suma «sí supere, al menos, dicho plazo»; 90 no supera 90.
  # Sin sumando propio ni bolsa: 0,00 (duda D-2 del informe).
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_91_150_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_91_150_00:
  # 91 días: «superior a 90 días» y «inferior a 183 días» → 150 euros por menor acogido. 150,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 91 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
```

### 4.2 Art. 32.4, párrafo tercero — frontera de 183 días

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_182_150_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_182_150_00:
  # Un día por debajo del umbral: sigue siendo «inferior a 183 días y superior a 90 días» → 150,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 182 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_183_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_183_300_00:
  # «183 o más días»: el umbral se cumple en el valor exacto (ADR 003 §1.1) → 300 euros = 300,00.
  # Es además la lista de un solo elemento (empty_and_singleton_list) de la clase declarada.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 183 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_184_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_184_300_00:
  # Un día por encima del umbral: 184 >= 183 → 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 184 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

### 4.3 Estancias de cero y un día

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_0_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_0_Zero:
  # El precepto pide «convivido o conviva con el contribuyente»: sin ningún día de convivencia no hay
  # derecho. Ni sumando propio ni bolsa (una suma de 0 no supera 90) → 0,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 0 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_1_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_1_Zero:
  # Un solo día: entra en la bolsa de estancias cortas, pero 1 no supera 90 → 0,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 1 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

### 4.4 Periodo completo y varios menores con derecho

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Days_365_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Days_365_300_00:
  # El periodo impositivo completo son 365 días de convivencia en 2026: muy por encima de 183 → 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 365 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Five_Qualifying_1500_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Five_Qualifying_1500_00:
  # «300 euros por cada uno de dichos menores»: cinco menores de 183 días → 5 × 300,00 = 1.500,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 183 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 250 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 300 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 364 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Mixed_Long_And_Medium_450_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Mixed_Long_And_Medium_450_00:
  # Un menor de 200 días (>= 183 → 300,00) y otro de 120 días (182 > 120 > 90 → 150,00):
  # 300,00 + 150,00 = 450,00. Los tramos son por menor, no una escala sobre el total de días.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 120 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $450.00
```

### 4.5 Art. 32.4, párrafo cuarto — bolsa de estancias cortas

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Three_Of_40_150_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Three_Of_40_150_00:
  # Ninguna estancia supera 90 días y la suma sí los supera: 40 + 40 + 40 = 120 > 90 y 120 < 183 →
  # 150 euros por la bolsa (Manual de Renta 2025, primer ejemplo) = 150,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Three_Of_70_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Three_Of_70_300_00:
  # 70 + 70 + 70 = 210 días: la suma alcanza los 183 → 300 euros (Manual de Renta 2025, segundo
  # ejemplo) = 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 70 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 70 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 70 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Sum_89_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Sum_89_Zero:
  # Frontera inferior de la bolsa por abajo: 44 + 45 = 89 días, que no superan 90 → 0,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 44 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 45 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Sum_90_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Sum_90_Zero:
  # Frontera exacta de la bolsa: 45 + 45 = 90 días. La ley pide que la suma «sí supere, al menos,
  # dicho plazo»; 90 no supera 90 → 0,00. Lectura literal de ADR 003 §1.1 (duda D-2 del informe).
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 45 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 45 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Sum_91_150_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Sum_91_150_00:
  # Un día por encima del plazo: 45 + 46 = 91 > 90 y < 183 → 150,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 45 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 46 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Sum_182_150_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Sum_182_150_00:
  # 90 + 90 + 2 = 182 días en la bolsa: supera 90 y se queda por debajo de 183 → 150,00. Cada una de
  # las estancias respeta el tope de 90 días del párrafo cuarto.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 2 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Sum_183_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Sum_183_300_00:
  # Frontera superior de la bolsa en su valor exacto: 90 + 90 + 3 = 183 días, que «alcanza» los 183
  # de los mismos tramos del párrafo tercero → 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 3 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Short_Sum_270_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Short_Sum_270_300_00:
  # 90 + 90 + 90 = 270 días en la bolsa: por encima de 183, la bolsa devenga 300,00, no 300 por cada
  # estancia: el párrafo cuarto es un solo derecho agregado = 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Long_Plus_Short_Exact_90_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Long_Plus_Short_Exact_90_300_00:
  # Un menor de 200 días (300,00) y otro de 90 días, que por sí solo no activa la bolsa (90 no supera
  # 90 ni tiene sumando propio): 300,00 + 0,00 = 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 90 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Long_Plus_Short_Bag_450_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Long_Plus_Short_Bag_450_00:
  # Tercer ejemplo del Manual de Renta 2025: un acogimiento de 200 días (300,00) y dos de 60
  # (bolsa 120 → 150,00) → 300,00 + 150,00 = 450,00. Confirma que el párrafo cuarto convive con los
  # sumandos individuales.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 60 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 60 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $450.00
```

### 4.6 Lista vacía (empty_and_singleton_list)

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Empty_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Empty_Zero:
  # empty_and_singleton_list: «300 euros por cada uno de dichos menores». Sin menores acogidos no hay
  # sumando ni bolsa: 0,00. Prueba también que la suma de una lista vacía no dispara excepciones.
  definition result.foster_placements equals []
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

### 4.7 Art. 32.4, último párrafo — adopción por la misma familia

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Adopted_Only_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Adopted_Only_Zero:
  # «No procederá la deducción por acogimiento familiar cuando se hubiese producido la adopción del
  # menor por la misma familia durante el periodo impositivo»: 300 días de convivencia no devengan
  # nada → 0,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 300 -- adopted_by_same_family_in_period: true }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Adopted_And_Kept_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Adopted_And_Kept_300_00:
  # La exclusión es por menor (el campo es de la estructura, no del scope): el adoptado no devenga y
  # el otro menor, con 200 días, sí → 0,00 + 300,00 = 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: true };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Both_Adopted_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Both_Adopted_Zero:
  # Dos menores adoptados en el período, uno de ellos con 183 días justos: ninguno devenga → 0,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 183 -- adopted_by_same_family_in_period: true };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 365 -- adopted_by_same_family_in_period: true }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Adopted_Days_Not_In_Bag_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Adopted_Days_Not_In_Bag_Zero:
  # El menor adoptado tampoco computa días en la bolsa del párrafo cuarto: 60 + 60 = 120 días si
  # computara el adoptado (daría 150,00), pero solo computa el no adoptado → 60 <= 90 → 0,00. Es el
  # caso que discrimina la lectura (decisión D-3 del informe).
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 60 -- adopted_by_same_family_in_period: true };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 60 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

### 4.8 Declaración individual — «el 50 % de la misma» es el reparto (ADR 006 §16)

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Individual_Single_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Individual_Single_300_00:
  # «Si se optase por declaraciones individuales, cada uno de los contribuyentes con derecho a la
  # deducción se aplicará el 50 % de la misma» habla de «cada uno de los contribuyentes», que
  # presupone más de uno: con un solo contribuyente con derecho no hay reparto que hacer y la
  # deducción es íntegra (ADR 006 §16, tercer caso de control: 300,00). Menor de 200 días: 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Individual_Bag_150_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Individual_Bag_150_00:
  # La fracción única alcanza también a la bolsa de estancias cortas, y con un solo contribuyente con
  # derecho es 1: 40 + 40 + 40 = 120 días dan 150,00 en conjunta y 150,00 × (1 ÷ 1) = 150,00 en
  # individual (ADR 006 §16).
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Individual_Two_Taxpayers_150_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Individual_Two_Taxpayers_150_00:
  # Primer caso de control del ADR 006 §16: dos progenitores en declaraciones individuales, un menor
  # de 200 días. El 50 % del párrafo segundo es el reparto entre los dos contribuyentes con derecho y
  # no se apila a un segundo divisor: 300,00 × (1 ÷ 2) = 150,00 para cada uno.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Individual_Two_Taxpayers_120_75_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Individual_Two_Taxpayers_120_75_00:
  # Cuarto caso de control del ADR 006 §16: menor con 120 días de convivencia («inferior a 183 días y
  # superior a 90 días» → 150,00) y dos progenitores en declaraciones individuales → 150,00 × (1 ÷ 2)
  # = 75,00 cada uno.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 120 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $75.00
```

### 4.9 Declaración conjunta, divisor cero y cadena de redondeo

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Joint_Two_Taxpayers_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Joint_Two_Taxpayers_300_00:
  # Segundo caso de control del ADR 006 §16: en la declaración conjunta no hay reparto —el 50 % del
  # párrafo segundo solo actúa «si se optase por declaraciones individuales»—, así que la fracción es
  # 1 aunque `taxpayers_sharing_deduction` valga 2: 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Zero_Divisor_Joint_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Zero_Divisor_Joint_300_00:
  # zero_divisor: un dato de reparto a 0 es una precondición incumplida del llamador y no puede llegar
  # al denominador; con el divisor acotado a 1 el importe es el íntegro → 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Zero_Divisor_Individual_300_00:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Zero_Divisor_Individual_300_00:
  # zero_divisor en individual: el divisor se acota a 1 y la fracción única es `1 ÷ 1` = 1, de modo
  # que la deducción es la íntegra → 300,00.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Individual_Seven_Taxpayers_85_71:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Individual_Seven_Taxpayers_85_71:
  # Redondeo único (ADR 003 §3.d.1) sobre la cadena completa: dos menores de 200 días → 600,00;
  # fracción única de la individual 1 ÷ 7 → 600,00 ÷ 7 = 85,714285714… → 85,71.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $85.71
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Individual_Mixed_Reparto_112_50:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Individual_Mixed_Reparto_112_50:
  # Sumandos heterogéneos y reparto: 200 días (300,00) + bolsa de 40 + 40 + 40 = 120 (150,00) →
  # 450,00; fracción única 1 ÷ 4 → 450,00 ÷ 4 = 112,50.
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 200 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 40 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.foster_care_deduction = $112.50
```

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Individual_Bag_Reparto_21_43:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Individual_Bag_Reparto_21_43:
  # Un menor de 91 días (150,00) en individual y 7 contribuyentes con derecho: fracción única 1 ÷ 7 →
  # 150,00 ÷ 7 = 21,428571428… → 21,43. Redondeo único de la cadena (ADR 003 §3.d.1).
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 91 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.foster_care_deduction = $21.43
```

### 4.10 Datos fuera de dominio

```catala
#[test]
declaration scope Test_W2LR07_Oracle_Negative_Days_Zero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction
scope Test_W2LR07_Oracle_Negative_Days_Zero:
  # Un número de días negativo es un dato fuera de dominio del llamador: no hay convivencia y una
  # deducción en cuota no puede nacer de él (ADR 003 §4.1) → 0,00. Tampoco puede restar días de la
  # bolsa: −5 no computa y la suma queda en 50 (0,00).
  definition result.foster_placements equals
      [LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: -5 -- adopted_by_same_family_in_period: false };
       LaRioja_foster_care_deduction.LaRiojaFosterPlacement { -- cohabitation_days: 50 -- adopted_by_same_family_in_period: false }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
```

## 5. Qué **no** se puede probar con esta interfaz (y por qué)

1. **Que el régimen sea «acogimiento familiar de urgencia, temporal o permanente, o guarda con fines
   de adopción» formalizado por el órgano competente.** No hay campo para la modalidad ni para la
   resolución: es un hecho del llamador y el `scope` lo da por cierto.
2. **La residencia en La Rioja del contribuyente.** Tampoco es un campo de la estructura ni del
   `scope`; se supone acreditada.
3. **Que «no proceda la deducción» sea de todo el `scope` y no solo del menor adoptado.** El campo
   `adopted_by_same_family_in_period` vive en la estructura del menor, así que la exclusión se prueba
   por menor (`Test_W2LR07_Oracle_Adopted_And_Kept_300_00`); el texto dice «la deducción por acogimiento
   familiar» sin precisar sujeto, y la lectura por menor es la única compatible con la interfaz
   congelada (decisión D-3 del informe).
4. **Fronteras en céntimos.** No hay ninguna entrada `money` en esta interfaz, de modo que las
   fronteras `u ± 0,01` del protocolo no existen aquí: los dos umbrales son días enteros y su frontera
   es `u ± 1`. La contrapartida de `$0` en `$0.01` tampoco es expresable (el importe mínimo de una
   deducción con derecho son `$150.00`); se sustituye por los días que la generan (`0` y `1`).
5. **Una fecha de fin de mes o un 29 de febrero.** No hay entradas de fecha: los días llegan contados
   por el llamador, y el cómputo del plazo (art. 32.4, «durante el periodo impositivo») no se modela.
6. **El límite de base liquidable de la letra común de La Rioja.** El art. 32.4 **no** lo tiene (a
   diferencia de los arts. 32.3, 32.5, 32.6 y 32.11): la interfaz congelada no recibe ninguna base y
   ningún caso de este fichero la necesita.
