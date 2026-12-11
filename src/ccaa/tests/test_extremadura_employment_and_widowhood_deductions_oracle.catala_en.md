> Using Extremadura_employment_and_widowhood_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-EX-02 Deducciones por trabajo dependiente (art. 2) y para contribuyentes viudos (art. 7)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), artículo 2 (líneas 159-161), artículo 7 (líneas
247-261) y artículo 12 bis (líneas 705-721). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/extremadura.json`, con huella
`6eb94dc5cca06cdaa099fd4d9dae7bd2fc7d9a0d1fc7e38dc7a1c642d7eb9d46`.

Las dos deducciones son cuantías fijas: no hay porcentajes ni prorrateos que arrastrar en
`decimal`, y el suelo convencional en `$0` (ADR 003 §4.1) coincide con la ausencia de derecho. Los
únicos umbrales son los importes de comparación del texto.

## 0. Texto de los artículos (cita literal)

```text
###### Artículo 2. Deducción autonómica por trabajo dependiente.

Los contribuyentes que perciban rendimientos del trabajo cuyo importe íntegro no supere la cantidad de 12.000 euros anuales tendrán derecho a una deducción de 75 euros sobre la cuota íntegra autonómica, siempre que la suma del resto de los rendimientos netos, ganancias y pérdidas patrimoniales e imputaciones de renta no exceda de 300 euros.
```

```text
###### Artículo 7. Deducción autonómica para los contribuyentes viudos.

1\. Los contribuyentes viudos tendrán derecho a aplicar una deducción de 100 euros en la cuota íntegra autonómica, siempre que la suma de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual y a 55.000 euros en caso de tributación conjunta.

2\. El importe de la deducción se eleva a 200 euros si el contribuyente viudo tiene a su cargo uno o más descendientes que, de conformidad con el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, computan a efectos de aplicar el mínimo por descendientes.

La deducción de 200 euros podrá aplicarse siempre y cuando los descendientes mantengan los requisitos para computar a efectos de aplicar dicho mínimo y siempre que estos no perciban ningún tipo de renta.

3\. No tendrán derecho a la aplicación de esta deducción los contribuyentes que hubieren sido condenados, en virtud de sentencia firme, por delitos de violencia de género contra el cónyuge fallecido.

4\. La deducción prevista en este artículo será incompatible para el contribuyente en estado de viudedad con la aplicación de la deducción por trabajo dependiente regulada en el artículo 2 de esta Ley.
```

```text
###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.
```

Las dos notas «<small>» de los apartados 1 del art. 7 y del art. 12 bis son notas de modificación
del BOE (Ley 2/2026, efectos 1 de enero de 2026) y se transcriben aquí solo como referencia; el
apartado 1 del art. 7 se lee en su redacción vigente en 2026 (30.000 / 55.000 euros).

## 1. Reglas de traducción aplicadas (ADR 003 y ADR 004)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «no supere la cantidad de 12.000 euros» (art. 2) | `gross_employment_income <= 12,000.00` | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| «no exceda de 300 euros» (art. 2) | `other_net_income_and_imputed_income <= 300.00` | ADR 003 §1.1: el valor exacto queda dentro |
| «no sea superior a 30.000 euros / a 55.000 euros» (art. 7.1) | `general_tax_base + savings_tax_base <= 30,000.00` en individual, `<= 55,000.00` en conjunta | ADR 003 §1.1: el valor exacto queda dentro; la comparación es sobre la **suma** de las dos bases |
| «población inferior a 3.000 habitantes» (art. 12 bis) | `municipality_population < 3000` | ADR 003 §1.1, fila «inferior a U»: el valor exacto queda fuera |
| «El importe de la deducción se eleva a 200 euros» (art. 7.2) | sustituye los 100,00, no se suma | lectura literal del apartado 2 |
| incompatibilidad del art. 7.4 | fuera de los scopes: el llamador entrega `$0` en la deducción que no aplique | ADR 004 §2 |
| cuantía fija sin derecho | `$0.00` (suelo, ADR 003 §4.1) | convención del fragmento |

El umbral del art. 2 se mide sobre el **importe íntegro** de los rendimientos del trabajo (así se
llama la entrada, `gross_employment_income`), mientras que el segundo límite se mide sobre la suma
del resto de rentas netas, ganancias y pérdidas patrimoniales e imputaciones, que ya entrega
agregada el llamador (`other_net_income_and_imputed_income`). La deducción del art. 2 no está
sujeta al art. 12 bis: ese precepto enumera los arts. 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater, y
no el art. 2.

## 2. Cobertura de umbrales y clases de entrada

Los cuatro umbrales en dinero del ticket se prueban en `u-0.01`, `u` y `u+0.01`:

- `$12,000.00`: `$11,999.99` / `$12,000.00` / `$12,000.01`.
- `$300.00`: `$299.99` / `$300.00` / `$300.01`.
- `$30,000.00`: `$29,999.99` / `$30,000.00` / `$30,000.01`.
- `$55,000.00`: `$54,999.99` / `$55,000.00` / `$55,000.01`.

El umbral en habitantes (`3.000`) es un entero: se prueba en `2999` / `3000` / `3001`, porque
«inferior a 3.000» deja fuera el valor exacto (ADR 003 §1.1). Los `$0` y `$0.01` de base se prueban
en el art. 7, donde el límite es una comparación de importes.

La única clase de entrada declarada por el ticket es `negative_money`. Se cubre con una pérdida
patrimonial literal del art. 2 (`-$2,500.00`, que reduce la suma del «resto de los rendimientos
netos, ganancias y pérdidas patrimoniales e imputaciones de renta» y deja el límite de 300,00
holgado) y con una base imponible general negativa del art. 7 (`-$5,000.00`, suma negativa que no
es superior a 30.000,00 y da derecho a los 100,00 euros). El ticket no declara listas ni fechas,
así que `empty_and_singleton_list` y `boundary_dates` no tienen evidencia que aportar en estos dos
scopes.

## 3. Artículo 2 — deducción por trabajo dependiente

La cadena del art. 2 es una conjunción de dos condiciones y una cuantía fija:

```
75,00 si (importe íntegro del trabajo <= 12.000,00) y (resto de rentas e imputaciones <= 300,00)
 0,00 en otro caso
```

### 3.1 Frontera de 12.000,00 euros (con el resto de rentas a 0,00)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_11999_99_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_11999_99_75_00:
  # u − 0,01 del umbral del art. 2: 11.999,99 no supera 12.000,00 y el resto de rentas es 0,00
  # (no excede 300,00) → 75,00.
  definition result.gross_employment_income equals $11,999.99
  definition result.other_net_income_and_imputed_income equals $0.00
  assertion result.employment_income_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_12000_00_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_12000_00_75_00:
  # u del umbral del art. 2: «cuyo importe íntegro no supere la cantidad de 12.000 euros» incluye
  # el valor exacto (ADR 003 §1.1) → 75,00.
  definition result.gross_employment_income equals $12,000.00
  definition result.other_net_income_and_imputed_income equals $0.00
  assertion result.employment_income_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_12000_01_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_12000_01_0_00:
  # u + 0,01 del umbral del art. 2: 12.000,01 supera la cantidad de 12.000 euros → sin derecho,
  # 0,00.
  definition result.gross_employment_income equals $12,000.01
  definition result.other_net_income_and_imputed_income equals $0.00
  assertion result.employment_income_deduction = $0.00
```

### 3.2 Frontera de 300,00 euros (con el importe íntegro del trabajo a 10.000,00)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Other_299_99_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Other_299_99_75_00:
  # u − 0,01 del umbral del art. 2: 10.000,00 de trabajo (≤ 12.000,00) y 299,99 de resto de
  # rentas e imputaciones, que no excede 300,00 → 75,00.
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals $299.99
  assertion result.employment_income_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Other_300_00_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Other_300_00_75_00:
  # u del umbral del art. 2: «no exceda de 300 euros» incluye el valor exacto (ADR 003 §1.1) →
  # 75,00.
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals $300.00
  assertion result.employment_income_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Other_300_01_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Other_300_01_0_00:
  # u + 0,01 del umbral del art. 2: 300,01 excede de 300 euros → sin derecho, 0,00.
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals $300.01
  assertion result.employment_income_deduction = $0.00
```

### 3.3 Ambos umbrales a la vez y casos extremos

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Both_At_Limit_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Both_At_Limit_75_00:
  # Los dos umbrales en su valor exacto: 12.000,00 y 300,00. Las dos condiciones se cumplen con
  # igualdad (ADR 003 §1.1) → 75,00.
  definition result.gross_employment_income equals $12,000.00
  definition result.other_net_income_and_imputed_income equals $300.00
  assertion result.employment_income_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Both_Just_Over_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Both_Just_Over_0_00:
  # Los dos umbrales un céntimo por encima: 12.000,01 y 300,01. Falla cada condición por
  # separado → 0,00.
  definition result.gross_employment_income equals $12,000.01
  definition result.other_net_income_and_imputed_income equals $300.01
  assertion result.employment_income_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_Over_Other_Under_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_Over_Other_Under_0_00:
  # El resto de rentas cumple (0,00) pero el importe íntegro del trabajo no: 40.000,00. Basta que
  # falle una condición para perder los 75,00.
  definition result.gross_employment_income equals $40,000.00
  definition result.other_net_income_and_imputed_income equals $0.00
  assertion result.employment_income_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_One_Cent_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_One_Cent_75_00:
  # Un céntimo de rendimiento íntegro del trabajo y un céntimo de resto de rentas: ambos muy por
  # debajo de sus umbrales → 75,00. El mínimo positivo de cada magnitud no altera la cuantía fija.
  definition result.gross_employment_income equals $0.01
  definition result.other_net_income_and_imputed_income equals $0.01
  assertion result.employment_income_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Negative_Other_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Negative_Other_75_00:
  # negative_money: una pérdida patrimonial neta de 2.500,00 euros. El art. 2 suma «ganancias y
  # pérdidas patrimoniales» al resto de rentas, de modo que la suma es -2.500,00 y no excede de
  # 300,00; el importe íntegro del trabajo (10.000,00) cumple → 75,00.
  definition result.gross_employment_income equals $10,000.00
  definition result.other_net_income_and_imputed_income equals -$2,500.00
  assertion result.employment_income_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_At_Limit_Negative_Other_75_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraEmploymentIncomeDeduction
scope Test_Oracle_Extremadura_W2EX02_Emp_Gross_At_Limit_Negative_Other_75_00:
  # Importe íntegro del trabajo en el umbral exacto (12.000,00) y resto de rentas con pérdidas
  # (-800,00): -800,00 no excede 300,00 → 75,00.
  definition result.gross_employment_income equals $12,000.00
  definition result.other_net_income_and_imputed_income equals -$800.00
  assertion result.employment_income_deduction = $75.00
```

## 4. Artículo 7 — deducción para contribuyentes viudos

La cadena del art. 7, apartados 1 a 3, es:

```
si no es viudo, o hay condena firme por violencia de género contra el cónyuge fallecido → 0,00
en otro caso, si (base general + base del ahorro) supera el límite (30.000,00 individual /
55.000,00 conjunta) y no se aplica el art. 12 bis → 0,00
en otro caso → 100,00; o 200,00 si tiene a cargo descendientes que computan para el mínimo por
descendientes y no perciben renta alguna
```

El art. 7.4 (incompatibilidad con la deducción del art. 2 para el contribuyente en estado de
viudedad) no vive en ninguno de los dos scopes: cada scope publica su importe y la elección la
resuelve el llamador, que entrega `$0` en la deducción que el contribuyente no aplique (ADR 004
§2). Por eso este fichero no la prueba como una conjunción de salidas: prueba que cada scope
publica su cuantía íntegra sin anularse por la existencia del otro.

### 4.1 Frontera de 30.000,00 euros en tributación individual (100,00 euros)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_29999_99_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_29999_99_100_00:
  # u − 0,01 del umbral individual: 29.999,99 + 0,00 = 29.999,99 no es superior a 30.000,00 →
  # viudo sin descendientes a cargo: 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_30000_00_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_30000_00_100_00:
  # u del umbral individual: «no sea superior a 30.000 euros» incluye el valor exacto (ADR 003
  # §1.1) → 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_30000_01_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_30000_01_0_00:
  # u + 0,01 del umbral individual: 30.000,01 sí es superior a 30.000,00, sin art. 12 bis →
  # 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```

### 4.2 Frontera de 55.000,00 euros en tributación conjunta (100,00 euros)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_54999_99_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_54999_99_100_00:
  # u − 0,01 del umbral conjunto: 54.999,99 + 0,00 = 54.999,99 no es superior a 55.000,00 →
  # 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $54,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_55000_00_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_55000_00_100_00:
  # u del umbral conjunto: el valor exacto queda dentro (ADR 003 §1.1) → 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_55000_01_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_55000_01_0_00:
  # u + 0,01 del umbral conjunto: 55.000,01 → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```

### 4.3 El límite se mide sobre la suma de las dos bases y depende del modo de tributación

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Sum_Exact_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Sum_Exact_100_00:
  # 20.000,00 de base general + 10.000,00 de base del ahorro = 30.000,00, exactamente el límite
  # individual → 100,00. Prueba que se compara la suma, no cada base por separado.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Sum_Over_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Sum_Over_0_00:
  # 20.000,00 + 10.000,01 = 30.000,01, un céntimo por encima del límite individual → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_40000_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Joint_40000_100_00:
  # 40.000,00 en tributación conjunta: supera los 30.000,00 individuales pero no los 55.000,00
  # conjuntos → 100,00. El modo de tributación elige el umbral.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_40000_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Ind_40000_0_00:
  # Los mismos 40.000,00 en tributación individual superan el umbral de 30.000,00 → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```

### 4.4 Base cero y base negativa

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Base_Zero_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Base_Zero_100_00:
  # Las dos bases en $0,00: la suma 0,00 no es superior a 30.000,00 → 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Base_One_Cent_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Base_One_Cent_100_00:
  # Un céntimo en la base del ahorro: 0,01 ≤ 30.000,00 → 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Negative_Base_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Negative_Base_100_00:
  # negative_money: base imponible general negativa de 5.000,00 euros (pérdidas que superan las
  # rentas). La suma -5.000,00 no es superior a 30.000,00 y el art. 7 no exige base positiva →
  # 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

### 4.5 Artículo 7.2 — 200,00 euros con descendientes a cargo

La condición del art. 7.2 llega agregada en `dependent_descendants_computing_for_allowance`
(descendientes que computan para el mínimo por descendientes **y** no perciben renta alguna). El
apartado 2 eleva la cuantía, no la añade: 200,00, no 300,00. El límite de bases del apartado 1
sigue siendo condicionante del derecho, salvo exclusión del art. 12 bis.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_10000_200_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_10000_200_00:
  # Viudo con descendientes a cargo y bases muy por debajo del límite: el art. 7.2 eleva la
  # deducción a 200,00 (sustituye los 100,00 del apartado 1).
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Ind_30000_200_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Ind_30000_200_00:
  # Con descendientes a cargo, el umbral individual en su valor exacto: 30.000,00 ≤ 30.000,00 →
  # 200,00 (no 100,00).
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Ind_30000_01_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Ind_30000_01_0_00:
  # Con descendientes a cargo pero un céntimo por encima del límite individual (30.000,01), sin
  # art. 12 bis: el apartado 1 condiciona el derecho y la deducción es 0,00, no 200,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Joint_55000_200_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Joint_55000_200_00:
  # Con descendientes a cargo y tributación conjunta en el umbral exacto de 55.000,00 → 200,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $55,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Joint_55000_01_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Desc_Joint_55000_01_0_00:
  # Con descendientes a cargo y 55.000,01 en conjunta, sin art. 12 bis → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $55,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```

### 4.6 Requisitos subjetivos: no ser viudo y condena firme (art. 7.3)

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Not_Widowed_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Not_Widowed_0_00:
  # El art. 7.1 exige ser «contribuyente viudo». Sin ese estado, aunque las bases estén muy por
  # debajo del límite, no hay deducción → 0,00.
  definition result.widowed_taxpayer equals false
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Not_Widowed_Desc_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Not_Widowed_Desc_0_00:
  # Un contribuyente no viudo con descendientes a cargo: el art. 7.2 no crea un derecho
  # autónomo, eleva el importe del apartado 1 → 0,00.
  definition result.widowed_taxpayer equals false
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Convicted_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Convicted_0_00:
  # Art. 7.3: condena firme por violencia de género contra el cónyuge fallecido → «No tendrán
  # derecho», aunque sea viudo y cumpla el límite → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Convicted_Desc_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Convicted_Desc_0_00:
  # La condena del art. 7.3 excluye también la cuantía elevada del art. 7.2: 0,00, no 200,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 5000
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_Convicted_12bis_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_Convicted_12bis_0_00:
  # El art. 12 bis solo excluye «los límites de renta»; no reabre el derecho que el art. 7.3
  # niega. Condenado, municipio de 2.999 habitantes y familia numerosa, base de 100.000,00 →
  # 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals true
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```

### 4.7 Artículo 12 bis — exclusión de los límites de renta

El art. 12 bis enumera el art. 7 entre las deducciones cuyos límites de bases imponibles se
suprimen para los residentes en municipios y entidades locales menores de menos de 3.000
habitantes que, además, sean familia numerosa (letra a) o ascendiente separado legalmente o sin
vínculo matrimonial con dos hijos (letra b). La exclusión afecta al límite de 30.000 / 55.000
euros, no a la condición de los descendientes del art. 7.2 ni a la condena del art. 7.3.

```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_2999_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_2999_100_00:
  # u − 0,01 del umbral de habitantes (enteros): 2.999 < 3.000, familia numerosa, base de
  # 100.000,00 muy por encima del límite individual. El art. 12 bis suprime el límite → 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Above_Limit_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Above_Limit_100_00:
  # El caso que discrimina: base de 30.000,01, un céntimo por encima del límite individual, en
  # municipio de 2.999 habitantes y familia numerosa. Sin el art. 12 bis serían 0,00 (§4.1); con
  # la exclusión, 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_3000_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_3000_0_00:
  # u del umbral de habitantes: «población inferior a 3.000» excluye el valor exacto (ADR 003
  # §1.1). 3.000 habitantes y familia numerosa, base de 100.000,00 → límite vigente → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3000
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_3001_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_3001_0_00:
  # u + 0,01 del umbral de habitantes: 3.001 habitantes, familia numerosa, base de 100.000,00 →
  # sin exclusión → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 3001
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Single_Parent_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Single_Parent_100_00:
  # La letra b) del art. 12 bis es una alternativa a la familia numerosa: 2.999 habitantes,
  # ascendiente separado con dos hijos, sin familia numerosa, base de 100.000,00 → 100,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals true
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_No_Title_0_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_No_Title_0_00:
  # Municipio de 2.999 habitantes pero sin familia numerosa ni la condición de ascendiente de la
  # letra b): el art. 12 bis exige «además» uno de los dos títulos → límite vigente → 0,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals false
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_Zero_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Pop_Zero_100_00:
  # Población 0 (entidad local menor sin población de derecho): 0 < 3.000 y familia numerosa, así
  # que la exclusión del art. 12 bis opera → 100,00 con base de 100.000,00.
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 0
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Desc_200_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Desc_200_00:
  # El art. 12 bis suprime el límite de bases, no la condición del art. 7.2: viudo con
  # descendientes a cargo, 2.999 habitantes, familia numerosa y base de 100.000,00 → 200,00 (no
  # 100,00 ni 300,00).
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals true
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Joint_100_00:
  output result scope Extremadura_employment_and_widowhood_deductions.ExtremaduraWidowhoodDeduction
scope Test_Oracle_Extremadura_W2EX02_Wid_12bis_Joint_100_00:
  # Con la exclusión del art. 12 bis el modo de tributación deja de importar: 2.999 habitantes,
  # familia numerosa, base de 100.000,00 en conjunta → 100,00 (el límite conjunto de 55.000,00
  # también está suprimido).
  definition result.widowed_taxpayer equals true
  definition result.dependent_descendants_computing_for_allowance equals false
  definition result.convicted_of_gender_violence_against_deceased_spouse equals false
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.municipality_population equals 2999
  definition result.large_family_title equals true
  definition result.single_parent_with_two_children equals false
  assertion result.widowhood_deduction = $100.00
```

## 5. Nota sobre el art. 7.4 y el art. 2

El art. 7.4 declara incompatible la deducción de viudedad con la del art. 2 «para el contribuyente
en estado de viudedad». Ninguno de los dos scopes recibe una entrada que exprese esa elección y la
`catala-metadata` congelada no la declara; conforme al ADR 004 §2, la incompatibilidad la resuelve
el llamador entregando `$0` en la deducción que el contribuyente no aplique. Este fichero no puede
probar una conjunción que no existe en la interfaz; los casos 3.x y 4.x fijan por separado el
importe íntegro de cada deducción, que es lo que cada scope publica.
