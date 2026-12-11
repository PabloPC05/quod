> Using Asturias_childcare_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-10 Gastos de descendientes en centros de cero a tres años y cuidado de descendientes hasta 25 años (arts. 14 bis y 14 duodecies)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del
ticket.

Norma fijada: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículo **14 bis** (líneas 435-457) y artículo
**14 duodecies** (líneas 715-735). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/asturias.json`, con huella
`481becbcf68389f7b518351bd3a01621c5069e48348be38bf50828bfaebc4b54`.

## 0. Texto de los artículos (cita literal)

### Artículo 14 bis

```text
###### Artículo 14 bis. Deducción por gastos de descendientes en centros de cero a tres años.

1\. Los contribuyentes podrán deducir el 15 por ciento de las cantidades satisfechas en el período impositivo en concepto de gastos de descendientes en centros de cero a tres años con el límite de 500 euros anuales por cada descendiente que no supere la citada edad.

2\. El porcentaje de deducción será del 30 por ciento con un límite de 1.000 euros anuales para contribuyentes con residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

3\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 26.000 euros en tributación individual ni a 37.000 euros en tributación conjunta. No obstante, para contribuyentes con residencia en concejos en riesgo de despoblación, los límites de base imponible serán de 35.000 en tributación individual y 45.000 euros en tributación conjunta.

4\. La deducción y el límite a la misma en el período impositivo en el que el menor cumpla los tres años se calcularán de forma proporcional al número de meses en que se cumplan los requisitos previstos en el presente artículo.

5\. La deducción establecida en el presente artículo deberá minorarse, por cada descendiente, en la cantidad correspondiente a las ayudas percibidas en el período impositivo procedentes del Principado de Asturias asociadas a los gastos generados por el cuidado de hijos de cero a tres años.

6\. La deducción únicamente resultará aplicable cuando los progenitores, adoptantes, o tutores convivan con el menor. Cuando exista más de un contribuyente con derecho a la aplicación del beneficio fiscal, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, aplicándose únicamente a aquellos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

7\. La presente deducción será incompatible con la prevista en el artículo 14 duodecies del presente texto refundido.

> <small>Se modifican los apartados 1 y 2 por el art. 39.4 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

> <small>Se modifica por el art. 38.9 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

> <small>Se modifica por el art. 39.3 de la Ley 3/2020, de 30 de diciembre. [Ref. BOE-A-2021-905](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-905)</small>

> <small>Se añade por el art. 13.2 de la Ley 11/2014, de 29 de diciembre. [Ref. BOE-A-2015-1764](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1764).</small>
```

### Artículo 14 duodecies

```text
###### Artículo 14 duodecies. Deducción por el cuidado de descendientes o adoptados de hasta 25 años de edad.

1\. Los contribuyentes podrán deducir 600 euros por cada descendiente que genere derecho a la aplicación del mínimo por descendientes regulado en el artículo 58 de la Ley del Impuesto.

La deducción será igualmente aplicable hasta que el descendiente cumpla los 26 años de edad, aun cuando no genere derecho a la aplicación del mínimo por descendientes, siempre que cumplan los restantes requisitos definidos en el citado artículo 58.

2\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35 000 euros en tributación individual ni a 45 000 euros en tributación conjunta.

3\. En el período impositivo en el que el descendiente cumpla veintiséis años el importe de la deducción se calculará de forma proporcional al número de meses en que se cumplan los requisitos previstos en el presente artículo.

4\. La deducción únicamente resultará aplicable cuando los progenitores, adoptantes, o tutores convivan con el descendiente. Cuando exista más de un contribuyente con derecho a la aplicación del beneficio fiscal, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, aplicándose únicamente a aquellos que cumplan las condiciones establecidas para ser beneficiarios de la misma.

5\. La presente deducción será incompatible con la prevista en el artículo 14 bis del presente texto refundido.

> <small>Se modifica el apartado 1 por el art. 39.16 de la Ley 5/2025, de 31 de diciembre. [Ref. BOE-A-2026-2888](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-2888)</small>

> <small>Se modifica el apartado 1 por el 39.4 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

> <small>Se modifica por el art. 39.10 de la Ley 4/2023, de 29 de diciembre. [Ref. BOE-A-2024-1776](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1776)</small>

> <small>Se añade por el art. 38.17 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>
```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no resulte superior a U»** (art. 14 bis.3 y art. 14 duodecies.2) → `<= U` (ADR 003 §1.1, fila
   «no supere / no exceda»): el valor exacto del umbral **cumple** y `u + 0,01` **no cumple**.
2. **«la base imponible» es la suma de las bases general y del ahorro**, no cada base por separado:
   «la suma de las bases imponibles general y del ahorro, casillas [0435] y [0460]» es como el Manual
   práctico de Renta 2025 mide la base imponible de las deducciones autonómicas asturianas. Las dos
   bases entran como entradas separadas y se suman algebraicamente (§8 y §12 prueban una suma
   negativa).
3. **Dos escalones del art. 14 bis**: sin residencia en concejo en riesgo de despoblamiento,
   `15 %` de las cantidades satisfechas con el límite de `$500.00` por descendiente y umbrales de
   base `$26,000.00` (individual) y `$37,000.00` (conjunta). Con residencia en esos concejos,
   `30 %`, límite `$1,000.00` y umbrales `$35,000.00` (individual) y `$45,000.00` (conjunta). El
   apartado 3 dice «los límites de base imponible **serán** de 35.000 … y 45.000», así que en el
   escalón del 30 % los umbrales quedan **sustituidos**, no sumados: una base de `$30,000.00` en
   individual no tiene derecho sin residencia en concejo (supera 26.000) y sí lo tiene con ella
   (§3).
4. **Art. 14 bis.4 — prorrateo por meses de la deducción y de su límite.** El texto escala a la vez
   «la deducción **y el límite a la misma**», y como `min(a, tope) × m/12 = min(a × m/12, tope ×
   m/12)`, el caso mensual se calcula como `min(porcentaje × gasto; límite) × meses ÷ 12`. `12`
   meses es el año completo y `0` meses no genera derecho. El Manual práctico de Renta 2025 precisa
   que el mes en que el menor cumple los tres años **computa**; ese hecho llega ya contado en
   `qualifying_months`.
5. **Orden de la cadena del art. 14 bis** (nota del ticket en el backlog y ADR 004 §8): porcentaje →
   límite por descendiente → prorrateo por meses del apartado 4 → **minoración** por las ayudas del
   apartado 5 → suelo en `$0` → suma → prorrateo entre contribuyentes. El Manual práctico de Renta
   2025 confirma que la minoración por ayudas se aplica «una vez aplicado el límite máximo de la
   deducción»; §6 lo prueba con un gasto que agota el límite (si la ayuda se restara antes del
   límite, el resultado sería otro).
6. **La minoración del art. 14 bis.5 va «por cada descendiente»** y no sobre el total: el suelo en
   `$0` es **por sumando** (ADR 003 §4.1). §6 incluye un descendiente cuya ayuda supera su propia
   deducción y otro sin ayuda: el exceso del primero no puede comerse la deducción del segundo.
7. **Art. 14 bis.6 — prorrateo por partes iguales entre contribuyentes**: la suma de la cadena se
   divide por `taxpayers_sharing_deduction`, con el reparto acotado en `[0, 1]` (ADR 003 §3.e.2) y
   el divisor a salvo de cero con `Integer.max of (n, 1)` (ADR 003 §3.e.2 y regla dura del
   contrato): `0` y un negativo se comportan como `1` (§7 y §11).
8. **Redondeo único** (ADR 003 §3.d.1): toda la cadena se arrastra en `decimal` y se convierte a
   `money` una sola vez, al final. §7 incluye dos descendientes de `$1,234.57` cuyo 15 % da
   `185,1855` cada uno: `2 × 185,1855 = 370,371` → `370.37`, y no `185,19 × 2 = 370.38`.
9. **Art. 14 duodecies.1 — `$600.00` por descendiente**, prorrateado por meses cuando el descendiente
   cumple veintiséis años (apartado 3): `600,00 × meses ÷ 12`. El Manual práctico de Renta 2025
   precisa que solo computan los meses **hasta el anterior** al del vigésimo sexto cumpleaños; ese
   conteo llega hecho en `descendant_qualifying_months` (§10).
10. **Art. 14 duodecies no distingue concejos**: los umbrales son `$35,000.00` (individual) y
    `$45,000.00` (conjunta) para todos los contribuyentes (§9).
11. **Suelo en `$0` en toda deducción y en cada sumando** (ADR 003 §4.1): un gasto negativo, una base
    que compensa, una lista vacía, meses `0` o unos meses negativos devuelven `$0.00`, nunca un
    importe negativo (§8 y §12).
12. **Incompatibilidades de los apartados 14 bis.7 y 14 duodecies.5.** Son incompatibilidades **entre
    los dos scopes**: ninguno recibe la deducción del otro, así que la exclusión la resuelve el
    llamador (`incompatibilities` del backlog, `chooser: contribuyente`). §13 fija que los dos scopes
    devuelven a la vez su importe legal completo, sin `Conflict` y sin ningún `label` que silencie
    nada: el cierre del art. 77.1.b) LIRPF las suma y ninguna de las dos puede elegir por la otra.
13. **Escala autonómica.** Este módulo no contiene escala: la del Principado (art. 2) es del ticket
    `W2-AS-01` (`Asturias_scale`) y la cubre su oráculo propio. Por eso aquí no hay tramos ni
    comprobación de la columna «Cuota íntegra»; el control numérico del ADR 007 §5
    (`general_taxable_base = $70,000.00` → `$11,377.61`) pertenece a ese ticket. Queda anotado en
    `open_doubts` del cierre.
14. **Los hechos de persona** del art. 14 bis.6 y del art. 14 duodecies.4 («progenitores, adoptantes
    o tutores convivan con el menor», edad del descendiente, «restantes requisitos» del art. 58
    LIRPF) no son entradas del scope: el llamador entrega en `childcare_expenses` y
    `descendant_qualifying_months` solamente los descendientes que los cumplen y los meses en que se
    cumplen (ADR 003 §4.2). El número de elementos de cada lista es el hecho.

## 2. Aritmética a mano de los dos scopes

| Scope | Deducción | Condiciones (todas copulativas) |
| :--- | :--- | :--- |
| `AsturiasChildcareDeduction` (art. 14 bis) | `redondeo( Σ max(0 ; min(pct × gasto_i ; tope) × meses_i ÷ 12 − ayuda_i) ÷ max(contribuyentes, 1) )` | `general_tax_base + savings_tax_base <= U(filing_mode, concejo)`; `pct = 15 %`, `tope = $500.00`, `U = $26,000.00 / $37,000.00` sin concejo; `pct = 30 %`, `tope = $1,000.00`, `U = $35,000.00 / $45,000.00` con concejo |
| `AsturiasDescendantCareDeduction` (art. 14 duodecies) | `redondeo( Σ (600,00 × meses_i ÷ 12) ÷ max(contribuyentes, 1) )` | `general_tax_base + savings_tax_base <= $35,000.00` (individual) o `<= $45,000.00` (conjunta) |

En cualquier otro caso la deducción es `$0.00`.

## 3. Art. 14 bis.3 — umbrales de base imponible

### Sin residencia en concejo: `$26,000.00` individual y `$37,000.00` conjunta

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Individual_Base_Under:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Individual_Base_Under:
  # u - 0,01 del umbral individual: 20.000,00 + 5.999,99 = 25.999,99 <= 26.000,00 -> tiene
  # derecho. 15 % x 1.000,00 = 150,00, por debajo del límite de 500,00; 12 meses y sin ayudas:
  # 150,00 x 12 / 12 = 150,00; 1 contribuyente -> 150,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Individual_Base_At_Threshold:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Individual_Base_At_Threshold:
  # u exacta: 20.000,00 + 6.000,00 = 26.000,00. «no resulte superior a 26.000» -> el umbral
  # incluido cumple (ADR 003 §1.1): 15 % x 1.000,00 = 150,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Individual_Base_Over:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Individual_Base_Over:
  # u + 0,01: 20.000,00 + 6.000,01 = 26.000,01 > 26.000,00 -> art. 14 bis.3, «sólo tendrá
  # derecho» el contribuyente que no supere el umbral: 0,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $6,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Joint_Base_Under:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Joint_Base_Under:
  # u - 0,01 del umbral conjunto: 30.000,00 + 6.999,99 = 36.999,99 <= 37.000,00 ->
  # 15 % x 1.000,00 = 150,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $6,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Joint_Base_At_Threshold:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Joint_Base_At_Threshold:
  # u exacta del umbral conjunto: 30.000,00 + 7.000,00 = 37.000,00 -> cumple -> 150,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Joint_Base_Over:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Joint_Base_Over:
  # u + 0,01: 30.000,00 + 7.000,01 = 37.000,01 > 37.000,00 -> 0,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $7,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

### Con residencia en concejo en riesgo de despoblamiento: `$35,000.00` y `$45,000.00`

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Depopulation_Income_Limit_Raised:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Depopulation_Income_Limit_Raised:
  # Discrimina los dos escalones del art. 14 bis.3: una base de 30.000,00 en individual supera
  # el umbral general de 26.000,00 (caso de §3, 0,00) pero no el de 35.000,00 de los concejos en
  # riesgo de despoblación, así que aquí hay derecho. Con residencia en concejo el tipo es el
  # 30 % del apartado 2: 30 % x 1.000,00 = 300,00 < 1.000,00 -> 300,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Depopulation_Individual_Under:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Depopulation_Individual_Under:
  # u - 0,01 del umbral individual con concejo: 20.000,00 + 14.999,99 = 34.999,99 <= 35.000,00
  # -> 30 % x 1.000,00 = 300,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $14,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Depopulation_Individual_At_Threshold:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Depopulation_Individual_At_Threshold:
  # u exacta: 20.000,00 + 15.000,00 = 35.000,00 -> cumple -> 300,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Depopulation_Individual_Over:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Depopulation_Individual_Over:
  # u + 0,01: 20.000,00 + 15.000,01 = 35.000,01 > 35.000,00 -> 0,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Depopulation_Joint_Under:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Depopulation_Joint_Under:
  # u - 0,01 del umbral conjunto con concejo: 40.000,00 + 4.999,99 = 44.999,99 <= 45.000,00 ->
  # 30 % x 1.000,00 = 300,00. Con 45.000 de techo esta base pasa también el umbral general de
  # 37.000,00 de la conjunta: el caso fija el techo elevado del apartado 3.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Depopulation_Joint_At_Threshold:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Depopulation_Joint_At_Threshold:
  # u exacta: 40.000,00 + 5.000,00 = 45.000,00 -> cumple -> 300,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Depopulation_Joint_Over:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Depopulation_Joint_Over:
  # u + 0,01: 40.000,00 + 5.000,01 = 45.000,01 > 45.000,00 -> 0,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

## 4. Art. 14 bis.1 y 14 bis.2 — porcentaje y límite por descendiente

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Percentage_Fifteen:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Percentage_Fifteen:
  # 15 % exacto de 2.000,00 = 300,00, por debajo del límite de 500,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Percentage_Thirty:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Percentage_Thirty:
  # 30 % del apartado 2 sobre el mismo gasto de 2.000,00 = 600,00, por debajo del límite de
  # 1.000,00: el escalón del concejo cambia el tipo y el límite, no la base del gasto.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Percentage_Fifteen_Cents:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Percentage_Fifteen_Cents:
  # El 15 % no siempre da céntimos exactos: 15 % x 1.000,01 = 150,0015 -> 150,00 con un único
  # redondeo al final de la cadena (ADR 003 §3.d.1).
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.01 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Cap_Under:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Cap_Under:
  # Por debajo del límite de 500,00: el mayor gasto cuyo 15 % aún no lo alcanza en céntimos
  # exactos es 3.333,20 (el 15 % exacto de 500,00 exigiría 3.333,3333..., que no es un importe
  # en céntimos). 15 % x 3.333,20 = 499,98 -> no toca el tope -> 499,98.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $3,333.20 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $499.98
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Cap_Over:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Cap_Over:
  # u + 0,01 del límite: 15 % x 3.333,40 = 500,01 -> el tope de 500,00 del apartado 1 lo corta
  # -> 500,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $3,333.40 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Cap_Wide_Margin:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Cap_Wide_Margin:
  # Un gasto muy por encima del tope sigue topado: 15 % x 9.999,99 = 1.499,9985 -> 500,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $9,999.99 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Cap_Depopulation_Under:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Cap_Depopulation_Under:
  # u - 0,01 del límite de 1.000,00 del apartado 2: 30 % x 3.333,30 = 999,99 -> 999,99.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $3,333.30 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $999.99
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Cap_Depopulation_Over:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Cap_Depopulation_Over:
  # u + 0,02 del límite: 30 % x 3.333,40 = 1.000,02 -> tope de 1.000,00 -> 1.000,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $3,333.40 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Cap_Is_Per_Descendant:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Cap_Is_Per_Descendant:
  # «con el límite de 500 euros anuales **por cada descendiente**»: tres descendientes con
  # gasto suficiente para agotarlo suman 3 x 500,00 = 1.500,00; el tope no es único por
  # declaración. 15 % x 4.000,00 = 600,00, 15 % x 5.000,00 = 750,00 y 15 % x 6.000,00 = 900,00
  # -> 500,00 cada uno.
  definition result.childcare_expenses equals [
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 };
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $5,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 };
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $6,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,500.00
```

## 5. Art. 14 bis.4 — el período en que el menor cumple los tres años (meses)

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Months_Eleven:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Months_Eleven:
  # 15 % x 2.000,00 = 300,00, prorrateado a 11 meses: 300,00 x 11 / 12 = 275,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 11 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $275.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Months_One:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Months_One:
  # 300,00 x 1 / 12 = 25,00: el mes del tercer cumpleaños computa (Manual práctico de Renta
  # 2025) y basta para generar un mes de derecho.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 1 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Months_Zero:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Months_Zero:
  # Frontera inferior del prorrateo: 0 meses en que se cumplan los requisitos ->
  # 300,00 x 0 / 12 = 0,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 0 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Months_Prorate_The_Cap_Too:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Months_Prorate_The_Cap_Too:
  # El apartado 4 escala «la deducción **y el límite a la misma**»: 15 % x 4.000,00 = 600,00,
  # topado a 500,00 y prorrateado a 11 meses -> 500,00 x 11 / 12 = 458,3333... -> 458,33. Si
  # solo se prorrateara la deducción (600,00 x 11 / 12 = 550,00) el tope dejaría 500,00: el
  # caso discrimina las dos lecturas y fija la del apartado 4.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 11 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $458.33
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Months_Depopulation:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Months_Depopulation:
  # 30 % x 2.000,00 = 600,00 a 11 meses: 600,00 x 11 / 12 = 550,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 11 }]
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $550.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Months_Two_Descendants:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Months_Two_Descendants:
  # Cada descendiente lleva sus propios meses: 15 % x 1.000,00 = 150,00 a 12 meses = 150,00;
  # 15 % x 2.000,00 = 300,00 a 6 meses = 150,00. Suma 300,00 con un contribuyente -> 300,00.
  definition result.childcare_expenses equals [
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 };
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 6 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

## 6. Art. 14 bis.5 — minoración por las ayudas del Principado

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Aid_Simple:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Aid_Simple:
  # 15 % x 2.000,00 = 300,00; menos 100,00 de ayudas = 200,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $100.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Aid_Equals_Deduction:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Aid_Equals_Deduction:
  # 300,00 - 300,00 = 0,00: la ayuda iguala la deducción.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $300.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Aid_Over_Deduction:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Aid_Over_Deduction:
  # 300,00 - 350,00 = -50,00 -> suelo en $0 (ADR 003 §4.1): la deducción no devuelve un
  # importe negativo.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $350.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Aid_After_Cap:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Aid_After_Cap:
  # Orden obligatorio: porcentaje -> límite -> minoración. 15 % x 4.000,00 = 600,00, topado a
  # 500,00, menos 200,00 de ayudas = 300,00. Si la ayuda se restara antes del límite,
  # 600,00 - 200,00 = 400,00 y el tope no llegaría a actuar (Manual práctico de Renta 2025 y
  # ADR 004 §8).
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $200.00 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Aid_One_Cent:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Aid_One_Cent:
  # 15 % x 1.000,00 = 150,00; menos 0,01 = 149,99: el céntimo también minora.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0.01 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Aid_Floor_Is_Per_Descendant:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Aid_Floor_Is_Per_Descendant:
  # «deberá minorarse, **por cada descendiente**» con suelo en $0 por sumando (ADR 003 §4.1).
  # Descendiente 1: 15 % x 500,00 = 75,00; ayuda 100,00 -> -25,00 -> 0,00 (su exceso no se
  # arrastra). Descendiente 2: 15 % x 1.000,00 = 150,00 sin ayuda -> 150,00. Suma 150,00 con un
  # contribuyente -> 150,00. Si la minoración se hiciera sobre el total, 225,00 - 100,00 =
  # 125,00: el caso discrimina.
  definition result.childcare_expenses equals [
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $500.00 -- regional_aid_for_same_care: $100.00 -- qualifying_months: 12 };
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Months_And_Aid:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Months_And_Aid:
  # Orden entre el apartado 4 y el apartado 5, que el texto no explicita (duda del cierre). La
  # lectura literal es que el apartado 4 prorratea «la deducción y el límite» y el apartado 5
  # resta la ayuda efectivamente percibida en el período, sin prorratearla:
  # 15 % x 2.000,00 = 300,00, 12 meses no, 11 meses -> 300,00 x 11 / 12 = 275,00; menos 100,00
  # de ayudas = 175,00. Si la ayuda se prorrateara con los meses daría (300,00 - 100,00) x
  # 11 / 12 = 183,3333... -> 183,33: el caso discrimina las dos lecturas.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $100.00 -- qualifying_months: 11 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $175.00
```

## 7. Art. 14 bis.6 — prorrateo entre contribuyentes, divisor a cero y listas

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Share_Two_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Share_Two_Taxpayers:
  # Una deducción de 300,00 entre dos contribuyentes con derecho: 300,00 / 2 = 150,00. El
  # Manual práctico de Renta 2025 añade que el prorrateo se hace aunque solo uno de los
  # progenitores tenga derecho por base imponible; el número de contribuyentes es el hecho.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Share_Three_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Share_Three_Taxpayers:
  # 300,00 / 3 = 100,00 exacto.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.childcare_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Share_Seven_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Share_Seven_Taxpayers:
  # 300,00 / 7 = 42,857142... -> 42,86 con un solo redondeo al céntimo (ADR 003 §3.d.1).
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.childcare_deduction = $42.86
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Share_Zero_Divisor:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Share_Zero_Divisor:
  # Clase de entrada `zero_divisor`: `taxpayers_sharing_deduction = 0` se comporta como 1
  # (`Integer.max of (n, 1)`, ADR 003 §3.e.2) -> la deducción íntegra, 300,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Share_Negative_Divisor:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Share_Negative_Divisor:
  # Un número negativo de contribuyentes cae al mismo suelo: `Integer.max of (-2, 1) = 1`
  # (ADR 003 §3.e.2) -> 300,00, nunca -150,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Empty_List:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Empty_List:
  # Clase de entrada `empty_and_singleton_list`, lado vacío: sin descendientes de cero a tres
  # años no hay cantidades satisfechas ni límite que aplicar -> 0,00, sin dividir por cero.
  definition result.childcare_expenses equals []
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Singleton_List:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Singleton_List:
  # Lado unitario de la misma clase: un único descendiente. 15 % x 800,00 = 120,00 -> 120,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $800.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Two_Descendants_Single_Rounding:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Two_Descendants_Single_Rounding:
  # Redondeo único de toda la cadena (ADR 003 §3.d.1): 15 % x 1.234,57 = 185,1855 por cada uno
  # de los dos descendientes; 185,1855 x 2 = 370,371 -> 370,37. Redondear cada descendiente y
  # sumar daría 185,19 x 2 = 370,38.
  definition result.childcare_expenses equals [
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,234.57 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 };
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,234.57 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $370.37
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Two_Descendants_Two_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Two_Descendants_Two_Taxpayers:
  # Dos descendientes y prorrateo: 15 % x 4.000,00 = 600,00 -> tope 500,00;
  # 15 % x 2.000,00 = 300,00 -> 300,00. Suma 800,00 / 2 contribuyentes = 400,00.
  definition result.childcare_expenses equals [
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $4,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 };
              Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $2,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $400.00
```

## 8. Casos degenerados del art. 14 bis (importes negativos, `$0` y `$0.01`)

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Expense_Zero:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Expense_Zero:
  # Frontera del importe en `$0`: 15 % x 0,00 = 0,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $0.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Expense_One_Cent:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Expense_One_Cent:
  # Frontera en `$0.01`: 15 % x 0,01 = 0,0015 -> 0,00 al céntimo. El primer importe no nulo
  # exige un gasto de 0,04 (15 % x 0,04 = 0,006 -> 0,01).
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $0.01 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Expense_Four_Cents:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Expense_Four_Cents:
  # Techo del caso anterior: 15 % x 0,04 = 0,006 -> 0,01. Primer céntimo de deducción.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $0.04 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Negative_Expense:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Negative_Expense:
  # Clase de entrada `negative_money`: 15 % x (-1.000,00) = -150,00 -> suelo en $0 (ADR 003
  # §4.1): una cantidad negativa satisfecha no genera deducción.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: -$1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14bis_Negative_Savings_Base:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Art14bis_Negative_Savings_Base:
  # Clase de entrada `negative_money` en las bases: la base imponible es la suma algebraica,
  # -2.000,00 + 0,00 = -2.000,00, muy por debajo de 26.000,00 -> tiene derecho:
  # 15 % x 1.000,00 = 150,00.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

## 9. Art. 14 duodecies.2 — umbrales de `$35,000.00` y `$45,000.00`

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Individual_Under:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Individual_Under:
  # u - 0,01 del umbral individual: 30.000,00 + 4.999,99 = 34.999,99 <= 35.000,00. Un
  # descendiente con derecho todo el año: 600,00 x 12 / 12 = 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Individual_At_Threshold:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Individual_At_Threshold:
  # u exacta: 30.000,00 + 5.000,00 = 35.000,00 -> «no resulte superior» incluye el umbral ->
  # 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Individual_Over:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Individual_Over:
  # u + 0,01: 30.000,00 + 5.000,01 = 35.000,01 > 35.000,00 -> 0,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Joint_Under:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Joint_Under:
  # u - 0,01 del umbral conjunto: 40.000,00 + 4.999,99 = 44.999,99 <= 45.000,00 -> 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Joint_At_Threshold:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Joint_At_Threshold:
  # u exacta: 40.000,00 + 5.000,00 = 45.000,00 -> cumple -> 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Joint_Over:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Joint_Over:
  # u + 0,01: 40.000,00 + 5.000,01 = 45.000,01 > 45.000,00 -> 0,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Mode_Individual_Over_Joint_Under:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Mode_Individual_Over_Joint_Under:
  # La modalidad decide el umbral: con 40.000,00 de base imponible la tributación individual
  # supera los 35.000,00 (0,00) y la conjunta no llega a los 45.000,00 (600,00). Este caso es
  # el individual de esa pareja de casos.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Mode_Joint_At_Forty_Thousand:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Mode_Joint_At_Forty_Thousand:
  # La otra mitad del par anterior: la misma base de 40.000,00 en conjunta -> 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

## 10. Art. 14 duodecies.1 y 14 duodecies.3 — 600 euros por descendiente y meses

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Two_Descendants:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Two_Descendants:
  # La cuantía es por descendiente: 2 x 600,00 = 1.200,00 (el artículo no fija límite de
  # importe, solo el de base imponible).
  definition result.descendant_qualifying_months equals [12; 12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Three_Descendants:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Three_Descendants:
  # 3 x 600,00 = 1.800,00.
  definition result.descendant_qualifying_months equals [12; 12; 12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Months_Eleven:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Months_Eleven:
  # Art. 14 duodecies.3, año en que cumple veintiséis: 600,00 x 11 / 12 = 550,00 (el Manual
  # práctico de Renta 2025 excluye el mes del vigésimo sexto cumpleaños, así que 11 es el
  # máximo de ese período).
  definition result.descendant_qualifying_months equals [11]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $550.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Months_Six:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Months_Six:
  # 600,00 x 6 / 12 = 300,00.
  definition result.descendant_qualifying_months equals [6]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Months_One:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Months_One:
  # 600,00 x 1 / 12 = 50,00: un solo mes de derecho en el año del vigésimo sexto cumpleaños.
  definition result.descendant_qualifying_months equals [1]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Months_Zero:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Months_Zero:
  # Frontera inferior de los meses: 600,00 x 0 / 12 = 0,00.
  definition result.descendant_qualifying_months equals [0]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Months_Mixed:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Months_Mixed:
  # Un descendiente de año completo (600,00) y otro en el año de los veintiséis
  # (600,00 x 11 / 12 = 550,00): suma 1.150,00 -> 1.150,00.
  definition result.descendant_qualifying_months equals [12; 11]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $1,150.00
```

## 11. Art. 14 duodecies.4 — prorrateo entre contribuyentes

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Share_Two_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Share_Two_Taxpayers:
  # 600,00 / 2 contribuyentes con derecho = 300,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.descendant_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Share_Three_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Share_Three_Taxpayers:
  # 600,00 / 3 = 200,00 exacto.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.descendant_care_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Share_Seven_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Share_Seven_Taxpayers:
  # 600,00 / 7 = 85,714285... -> 85,71 con un solo redondeo al final (ADR 003 §3.d.1).
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.descendant_care_deduction = $85.71
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Share_Months_Eleven_Three_Taxpayers:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Share_Months_Eleven_Three_Taxpayers:
  # Meses y prorrateo juntos: 600,00 x 11 / 12 = 550,00; 550,00 / 3 = 183,3333... -> 183,33
  # con una sola conversión a money (ADR 003 §3.d.1).
  definition result.descendant_qualifying_months equals [11]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.descendant_care_deduction = $183.33
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Share_Single_Rounding:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Share_Single_Rounding:
  # Tres descendientes con un mes cada uno: 3 x 50,00 = 150,00 / 7 = 21,428571... -> 21,43. Si
  # se prorrateara cada descendiente por separado, 50,00 / 7 = 7,142857 -> 7,14 y
  # 3 x 7,14 = 21,42: el caso fija el redondeo único de la cadena (ADR 003 §3.d.1).
  definition result.descendant_qualifying_months equals [1; 1; 1]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.descendant_care_deduction = $21.43
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Share_Zero_Divisor:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Share_Zero_Divisor:
  # Clase de entrada `zero_divisor`: 0 contribuyentes se comporta como 1 -> 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Share_Negative_Divisor:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Share_Negative_Divisor:
  # Un número negativo cae al suelo del divisor (`Integer.max of (-1, 1) = 1`) -> 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals -1
  assertion result.descendant_care_deduction = $600.00
```

## 12. Casos degenerados del art. 14 duodecies

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Empty_List:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Empty_List:
  # Clase de entrada `empty_and_singleton_list`, lado vacío: ningún descendiente con derecho
  # -> 0,00.
  definition result.descendant_qualifying_months equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Singleton_List:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Singleton_List:
  # Lado unitario: un solo descendiente con derecho todo el año -> 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Negative_Savings_Base:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Negative_Savings_Base:
  # Clase de entrada `negative_money`: 20.000,00 + (-5.000,00) = 15.000,00 <= 35.000,00 ->
  # tiene derecho -> 600,00.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Negative_Months:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Negative_Months:
  # Un recuento de meses negativo es un hecho imposible del llamador, pero la deducción no
  # puede devolver un importe negativo (ADR 003 §4.1, suelo en $0 en cada sumando):
  # 600,00 x (-3) / 12 = -150,00 -> 0,00.
  definition result.descendant_qualifying_months equals [-3]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Art14duodecies_Base_Exactly_Zero:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Art14duodecies_Base_Exactly_Zero:
  # Frontera inferior de la base imponible: 0,00 + 0,00 = 0,00 <= 35.000,00 -> 600,00. El
  # umbral es un techo, no un mínimo.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```

## 13. Art. 14 bis.7 y art. 14 duodecies.5 — incompatibilidad entre los dos scopes

La incompatibilidad es **entre** las dos deducciones: ningún scope recibe la del otro, y la
exclusión la resuelve el llamador (`incompatibilities` del backlog, `chooser: contribuyente`; el
Manual práctico de Renta 2025 precisa que la incompatibilidad «habrá de determinarse por
contribuyente, y será efectiva respecto de los mismos descendientes»). Los dos casos siguientes
usan los mismos hechos: cada scope devuelve su importe legal completo, sin `Conflict` y sin que
ninguno anule al otro.

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Incompatibility_Childcare_Side:
  output result scope Asturias_childcare_deductions.AsturiasChildcareDeduction
scope Test_W2AS10_Oracle_Incompatibility_Childcare_Side:
  # Mismos hechos que el caso siguiente: un descendiente con un gasto de 1.000,00 en el centro,
  # base imponible de 20.000,00, individual y un contribuyente. Art. 14 bis:
  # 15 % x 1.000,00 = 150,00. El scope del art. 14 bis no conoce la deducción del art. 14
  # duodecies (apartado 7): devuelve 150,00 sin conflicto.
  definition result.childcare_expenses equals [Asturias_childcare_deductions.AsturiasChildcareExpense { -- deductible_expense: $1,000.00 -- regional_aid_for_same_care: $0 -- qualifying_months: 12 }]
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS10_Oracle_Incompatibility_Descendant_Care_Side:
  output result scope Asturias_childcare_deductions.AsturiasDescendantCareDeduction
scope Test_W2AS10_Oracle_Incompatibility_Descendant_Care_Side:
  # Los mismos hechos por el otro lado: art. 14 duodecies.1, un descendiente con derecho todo
  # el año (600,00 x 12 / 12). El scope no conoce la deducción del art. 14 bis (apartado 5):
  # devuelve 600,00. Que el contribuyente no pueda cobrar las dos a la vez lo resuelve el
  # llamador, no un `label` dentro de los scopes.
  definition result.descendant_qualifying_months equals [12]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.descendant_care_deduction = $600.00
```
