> Using Valencia_home_works_deduction

# Tests (Oracle) — W2-CV-17 Deducción por obras de conservación o mejora de la vivienda habitual (art. 4.Uno.w)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y
de la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso, y no procede de
ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si
un caso falla, el hallazgo es que la implementación o la especificación congelada no reproducen el
BOE, y se escala con el cierre JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra w)** (líneas 606-626).
Spec congelada por el Planner en `docs/wave2_backlog/comunitat_valenciana.json`, huella
`c1ac5922dd9980f0cd47e5bbf7064c7ed78fd78e611ce51bf80e1a62ce734f0f`.

La interfaz que se prueba es la del *scope* `ValenciaHomeWorksDeduction`, con siete entradas
(`works_amount`, `accessibility_works_for_disability_at_least_33`,
`renewable_energy_investment_under_letter_o`, `public_subsidy_amount`, `ownership_percentage`,
`general_income_limit_met`, `deduction_amount_coefficient`) y dos internas que no son accesibles
desde un subscope (`deduction_percentage` y `weighted_base_limit`, que se comprueban a través de la
salida). La salida es `home_works_deduction` (`money`).

## 0. Texto de partida (cita literal)

```text
w) Deducción por obras de conservación o mejora de la calidad, sostenibilidad y accesibilidad en la vivienda habitual, efectuadas en el período.

El importe de la deducción ascenderá al 20 por ciento de las cantidades satisfechas en el periodo impositivo por las obras realizadas. El importe de la deducción ascenderá hasta un 50 por ciento de las cantidades satisfechas en el mismo período impositivo por las obras realizadas dirigidas a mejorar la accesibilidad de personas con un grado de discapacidad igual o superior al 33 %.

No darán derecho a practicar esta deducción:

a) Las obras que se realicen en plazas de garaje, jardines, parques, piscinas e instalaciones deportivas y otros elementos análogos, excepto si se trata de obras dirigidas a mejorar la accesibilidad de personas con un grado de discapacidad igual o superior al 33 %.

b) Las inversiones para el aprovechamiento de fuentes de energía renovables en la vivienda habitual a las que resulte de aplicación la deducción prevista en la letra o del apartado uno del artículo cuarto de esta ley.

c) La parte de la inversión financiada con subvenciones públicas.

La base de esta deducción estará constituida por las cantidades satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que realicen tales obras. En ningún caso darán derecho a practicar estas deducciones las cantidades satisfechas mediante entregas de dinero de curso legal.

La base máxima anual de esta deducción será de 5.500 euros.

Cuando concurran varios contribuyentes declarantes con derecho a practicar la deducción respecto de una misma vivienda, la base máxima anual de deducción se ponderará para cada uno de ellos en función de su porcentaje de titularidad en el inmueble.
```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «el 20 por ciento de las cantidades satisfechas» (párrafo 3.º) | porcentaje `0.20` cuando no concurre la accesibilidad del 33 % | lectura literal; `20 %` = `0.20` en `decimal` |
| «hasta un 50 por ciento … dirigidas a mejorar la accesibilidad de personas con un grado de discapacidad igual o superior al 33 %» (párrafo 3.º) | `0.50` cuando `accessibility_works_for_disability_at_least_33` es cierto; «hasta» es el porcentaje aplicable, no un techo discrecional | ADR 005 §16 |
| «base máxima anual … 5.500 euros» | el tope recae sobre la **base**, no sobre la cuota: `min(base; 5.500,00) × porcentaje` | lectura literal; `$5,500.00` |
| «la base máxima … se ponderará … en función de su porcentaje de titularidad» | `weighted_base_limit = 5.500,00 × ownership_percentage`, con el porcentaje acotado en `[0, 1]` | ADR 003 §3.e.2 y notas de redondeo del ticket |
| letra b): inversiones renovables con derecho a la letra o) | si `renewable_energy_investment_under_letter_o` es cierto, la deducción es `$0.00` | lectura literal (exclusión) |
| letra c): «la parte … financiada con subvenciones públicas» | `base = works_amount − public_subsidy_amount`, con suelo `$0.00`, antes de aplicar el tope | lectura literal (la parte subvencionada no son cantidades satisfechas) |
| requisito de renta del párrafo 2.º | si `general_income_limit_met` es falso, no hay deducción | art. 4.Cuatro, consumido de W2-CV-03 |
| minoración proporcional del art. 4.Cinco | `deduction_amount_coefficient` multiplica el **importe** de la deducción (letra w incluida en la lista de cuantía fija) | ADR 005 §12 |
| toda deducción en cuota | el importe nunca es negativo: se acota en `$0.00` | ADR 003 §4.1 |
| producto porcentaje × base × coeficiente | se arrastra en `decimal` y se convierte a `money` una sola vez | ADR 003 §3.d.1 y `rounding_notes` |

## 2. Las cuentas a mano

Con `W = works_amount`, `S = public_subsidy_amount`, `T = ownership_percentage` acotado en `[0, 1]`,
`G = general_income_limit_met`, `R = renewable_energy_investment_under_letter_o`,
`A = accessibility_works_for_disability_at_least_33` y `C = deduction_amount_coefficient`, el
resultado legal es:

```text
  base_bruta   = max( W − S , 0,00 )
  tope         = 5.500,00 × clamp(T, 0, 1)
  base         = min( base_bruta , tope )
  porcentaje   = 0,50 si A ; 0,20 si no A
  deducción    = 0,00 si (no G) o R
                 max( base × porcentaje × C , 0,00 ) si no
```

El redondeo a céntimos es **uno solo**, al final, alejándose de cero (ADR 003 §3.d). En los casos con
`C = 1.0` y porcentajes del 20 % o 50 % el producto cae en céntimos exactos salvo las fronteras
`x,xx5`, que se redondean hacia arriba (mitad hacia arriba en valor absoluto).

El porcentaje del **33 %** del párrafo 3.º no llega como número: llega ya resuelto en la entrada
booleana `accessibility_works_for_disability_at_least_33`. Por eso no se prueban `32,99 %`, `33 %` y
`33,01 %` como importes —no existe tal entrada—, sino los dos lados del booleano con importes que
hacen visible el 20 % frente al 50 %.

## 3. Escenarios

### 3.1 Caso base y los dos porcentajes (20 % y 50 %)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Baseline_20_Percent:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Baseline_20_Percent:
  # Sin accesibilidad, sin renovables, sin subvención, titularidad plena y límite de renta cumplido:
  # base = min(1.000,00 − 0,00; 5.500,00) = 1.000,00; 0,20 × 1.000,00 = 200,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Accessibility_50_Percent:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Accessibility_50_Percent:
  # Con accesibilidad para discapacidad ≥ 33 %: base = min(1.000,00; 5.500,00) = 1.000,00;
  # 0,50 × 1.000,00 = 500,00. «Hasta un 50 %» es el tipo aplicable, no un techo que el llamador elija.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_20_Percent_Exact_On_100:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_20_Percent_Exact_On_100:
  # El 20 % exacto: 0,20 × 100,00 = 20,00. Fija el tipo general sin la capa de la accesibilidad.
  definition result.works_amount equals $100.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_50_Percent_Exact_On_100:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_50_Percent_Exact_On_100:
  # El 50 % exacto: 0,50 × 100,00 = 50,00. El mismo importe al 20 % daría 20,00, así que este par
  # separa los dos tipos del párrafo 3.º.
  definition result.works_amount equals $100.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $50.00
```

### 3.2 Puerta del requisito de renta (art. 4.Cuatro, consumido de W2-CV-03)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Income_Limit_Not_Met_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Income_Limit_Not_Met_20:
  # Párrafo 2.º: «Los contribuyentes cuya suma de la base liquidable general y … del ahorro no sea
  # superior a los límites … podrán deducirse». Sin ese requisito no nace el derecho: 0,00 aunque la
  # base sea 1.000,00 y el tipo el 20 %.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Income_Limit_Not_Met_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Income_Limit_Not_Met_50:
  # El fallo del requisito de renta manda también sobre el tipo del 50 %: 0,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Income_Limit_Not_Met_Above_Cap:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Income_Limit_Not_Met_Above_Cap:
  # El requisito de renta domina incluso con base por encima del tope: 8.000,00 → 0,00, no 1.100,00.
  definition result.works_amount equals $8,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

### 3.3 Letra b): exclusión de las inversiones renovables de la letra o)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Renewable_Excluded_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Renewable_Excluded_20:
  # Letra b): la inversión renovable a la que se aplica la letra o) no da derecho a esta deducción.
  # Aunque la base sea 1.000,00 y el tipo el 20 %, la salida es 0,00 (exclusión, no minoración).
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals true
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Renewable_Excluded_Overrides_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Renewable_Excluded_Overrides_50:
  # La exclusión de la letra b) prevalece también sobre el tipo del 50 %: 0,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals true
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

### 3.4 Letra c): subvención pública que depura la base

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Public_Subsidy_Reduces_Base:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Public_Subsidy_Reduces_Base:
  # Letra c): la parte subvencionada no da derecho. base = 2.000,00 − 500,00 = 1.500,00;
  # 0,20 × 1.500,00 = 300,00.
  definition result.works_amount equals $2,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $500.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Public_Subsidy_Equals_Works:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Public_Subsidy_Equals_Works:
  # Si toda la inversión está subvencionada: base = 1.000,00 − 1.000,00 = 0,00 → 0,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $1,000.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Public_Subsidy_Exceeds_Works:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Public_Subsidy_Exceeds_Works:
  # Una subvención mayor que las obras no puede generar base negativa: 1.000,00 − 2.000,00 se acota
  # en 0,00 (ADR 003 §4.1), y la deducción es 0,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $2,000.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Subsidy_Subtracted_Before_Cap_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Subsidy_Subtracted_Before_Cap_20:
  # Orden literal: primero se depura la base por la subvención (6.000,00 − 1.000,00 = 5.000,00) y
  # después se aplica el tope de 5.500,00, que no recorta: 0,20 × 5.000,00 = 1.000,00. Si se topara
  # antes de restar daría 0,20 × 4.500,00 = 900,00; el BOE dice que la subvención se excluye de la base.
  definition result.works_amount equals $6,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $1,000.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Subsidy_Subtracted_Before_Cap_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Subsidy_Subtracted_Before_Cap_50:
  # El mismo orden con el tipo del 50 %: base = 6.000,00 − 1.000,00 = 5.000,00;
  # 0,50 × 5.000,00 = 2.500,00.
  definition result.works_amount equals $6,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $1,000.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $2,500.00
```

### 3.5 Base máxima de 5.500,00 y frontera `u − 0,01`, `u`, `u + 0,01`

El tope recae sobre la **base**: al 50 % la deducción máxima es 2.750,00, no 5.500,00. Se prueba con
titularidad plena (`ownership_percentage = 1.0`), de modo que el tope ponderado coincide con el legal.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Cap_Below_By_2_Cents_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Cap_Below_By_2_Cents_50:
  # 5.499,98 está por debajo del tope y aún se distingue al céntimo: 0,50 × 5.499,98 = 2.749,99.
  definition result.works_amount equals $5,499.98
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $2,749.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Cap_u_Minus_0_01_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Cap_u_Minus_0_01_50:
  # u − 0,01 = 5.499,99: 0,50 × 5.499,99 = 2.749,995, que al céntimo más próximo es 2.750,00.
  # El céntimo que falta no se recupera, pero el redondeo del producto lo iguala al del tope.
  definition result.works_amount equals $5,499.99
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $2,750.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Cap_u_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Cap_u_50:
  # u = 5.500,00: 0,50 × 5.500,00 = 2.750,00. El límite pertenece al tramo que lo alcanza
  # (ADR 003 §1.2): en el tope la base es la de la ley, no un céntimo menos.
  definition result.works_amount equals $5,500.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $2,750.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Cap_u_Plus_0_01_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Cap_u_Plus_0_01_50:
  # u + 0,01 = 5.500,01 se acota a 5.500,00 antes de multiplicar: 0,50 × 5.500,00 = 2.750,00.
  definition result.works_amount equals $5,500.01
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $2,750.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Cap_Far_Above_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Cap_Far_Above_50:
  # Muy por encima del tope: 10.000,00 se acota a 5.500,00; 0,50 × 5.500,00 = 2.750,00. Un tope
  # aplicado a la cuota habría dado 5.500,00 y el olvido del tope, 5.000,00.
  definition result.works_amount equals $10,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $2,750.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Cap_u_Plus_0_01_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Cap_u_Plus_0_01_20:
  # El tope con el tipo general: 5.500,01 se acota a 5.500,00; 0,20 × 5.500,00 = 1.100,00.
  definition result.works_amount equals $5,500.01
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $1,100.00
```

### 3.6 Ponderación por el porcentaje de titularidad (ADR 003 §3.e.2)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Ownership_Half_Caps_Base:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Ownership_Half_Caps_Base:
  # Titularidad 0,5: tope ponderado = 5.500,00 × 0,5 = 2.750,00; base = min(4.000,00; 2.750,00) =
  # 2.750,00; 0,20 × 2.750,00 = 550,00.
  definition result.works_amount equals $4,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 0.5
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Ownership_Quarter_Caps_Base:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Ownership_Quarter_Caps_Base:
  # Titularidad 0,25: tope ponderado = 1.375,00; base = min(4.000,00; 1.375,00) = 1.375,00;
  # 0,20 × 1.375,00 = 275,00.
  definition result.works_amount equals $4,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 0.25
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $275.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Ownership_Half_Base_Below_Weighted_Cap:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Ownership_Half_Base_Below_Weighted_Cap:
  # Con titularidad 0,5 pero base 2.000,00, el tope ponderado (2.750,00) no recorta: 0,20 × 2.000,00
  # = 400,00. La ponderación solo actúa cuando la base supera el tope ponderado.
  definition result.works_amount equals $2,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 0.5
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Ownership_Over_One_Clamped:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Ownership_Over_One_Clamped:
  # Fuera de dominio por arriba: 1,5 se acota en 1,0 (ADR 003 §3.e.2); el tope es 5.500,00 y
  # 0,20 × min(6.000,00; 5.500,00) = 0,20 × 5.500,00 = 1.100,00.
  definition result.works_amount equals $6,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.5
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Ownership_Negative_Clamped_To_Zero:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Ownership_Negative_Clamped_To_Zero:
  # Fuera de dominio por abajo: −0,5 se acota en 0,0 (ADR 003 §3.e.2); el tope ponderado es 0,00 y
  # la base se anula: 0,00. No puede encogerse la base por debajo de cero.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals -0.5
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

### 3.7 Clase `zero_divisor`: titularidad cero

`ownership_percentage` es divisor de la ponderación (`zero_divisor_fields: ["ownership"]`). El módulo
no divide por él, pero el valor cero debe quedar blindado y no romper el cálculo: el tope ponderado es
0,00 y la deducción se anula, sin error ni importe indeterminado.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Zero_Ownership_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Zero_Ownership_20:
  # zero_divisor: ownership_percentage = 0.0 → tope ponderado 5.500,00 × 0 = 0,00; base 0,00;
  # 0,20 × 0,00 = 0,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 0.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Zero_Ownership_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Zero_Ownership_50:
  # El mismo divisor cero con el tipo del 50 % y sin obras: sigue siendo 0,00, no una división por
  # cero ni un importe distinto de cero.
  definition result.works_amount equals $0.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 0.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

### 3.8 Coeficiente de minoración (ADR 005 §12)

La letra w) está en la lista de deducciones de cuantía fija del ADR 005 §12: el coeficiente
multiplica el **importe** de la deducción, no el límite. Los casos con base por encima del tope lo
separan de la lectura «coeficiente × límite».

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Coefficient_Half:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Coefficient_Half:
  # Coeficiente 0,5: 0,20 × 1.000,00 × 0,5 = 100,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.home_works_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Coefficient_Zero:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Coefficient_Zero:
  # Coeficiente 0: 0,20 × 1.000,00 × 0 = 0,00 (el art. 4.Cinco suprime la deducción).
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Coefficient_Multiplies_Amount_Not_Cap_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Coefficient_Multiplies_Amount_Not_Cap_20:
  # Discrimina las dos lecturas del ADR 005 §12 con base por encima del tope y coeficiente 0,5:
  #   importe: 0,20 × min(6.000,00; 5.500,00) × 0,5 = 0,20 × 5.500,00 × 0,5 = 550,00  (ADR §12: w).
  #   límite:  min(0,20 × 6.000,00; 5.500,00 × 0,5) = min(1.200,00; 2.750,00) = 1.200,00.
  # La letra w) figura entre las de cuantía fija: se espera 550,00.
  definition result.works_amount equals $6,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.home_works_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Coefficient_Multiplies_Amount_Not_Cap_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Coefficient_Multiplies_Amount_Not_Cap_50:
  # La misma discriminación con el tipo del 50 %: 0,50 × 5.500,00 × 0,5 = 1.375,00.
  definition result.works_amount equals $6,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.home_works_deduction = $1,375.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Coefficient_Quarter_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Coefficient_Quarter_50:
  # Coeficiente 0,25 con el 50 %: 0,50 × 1.000,00 × 0,25 = 125,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.25
  assertion result.home_works_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Negative_Coefficient_Floor_At_Zero:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Negative_Coefficient_Floor_At_Zero:
  # Clase negative_money por el coeficiente: 0,20 × 1.000,00 × (−0,5) = −100,00. Una deducción es
  # una minoración de cuota y no puede ser negativa (ADR 003 §4.1, regla de las deducciones de la
  # Oleada 2): se acota en 0,00.
  definition result.works_amount equals $1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.home_works_deduction = $0.00
```

### 3.9 Clase `negative_money`: importes negativos y fronteras de cero

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Negative_Works_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Negative_Works_20:
  # negative_money: un importe de obras negativo es un dato fuera de dominio. La base se acota en
  # 0,00 (ADR 003 §4.1) y la deducción es 0,00, nunca un importe que sume a la cuota.
  definition result.works_amount equals -$1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Negative_Works_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Negative_Works_50:
  # El mismo importe negativo con el tipo del 50 %: la base sigue en 0,00 → 0,00.
  definition result.works_amount equals -$1,000.00
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Zero_Base:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Zero_Base:
  # Frontera $0.00 del §3 de AGENTS.md: sin cantidades satisfechas, 0,20 × 0,00 = 0,00.
  definition result.works_amount equals $0.00
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
  assertion result.home_works_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_One_Cent_Base_20:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_One_Cent_Base_20:
  # Frontera $0.01 del §3: 0,20 × 0,01 = 0,002, que al céntimo más próximo es 0,00. La deducción
  # mínima positiva exige una base mayor, pero el importe nunca es negativo.
  definition result.works_amount equals $0.01
  definition result.accessibility_works_for_disability_at_least_33 equals false
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.00
  assertion result.home_works_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_One_Cent_Base_50:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_One_Cent_Base_50:
  # Frontera $0.01 con el 50 %: 0,50 × 0,01 = 0,005, que se redondea a 0,01 (mitad hacia arriba,
  # ADR 003 §3.d). Es el importe positivo más pequeño observable con esta base.
  definition result.works_amount equals $0.01
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV17_Zero_Works_Twenty_Cents_At_Half:
  output result scope Valencia_home_works_deduction.ValenciaHomeWorksDeduction

scope Test_Oracle_Valencia_W2CV17_Zero_Works_Twenty_Cents_At_Half:
  # Un segundo punto de la frontera del céntimo: 0,50 × 0,03 = 0,015 → 0,02; sirve de control de
  # que el redondeo no trunca (0,01) ni se queda en 0,00.
  definition result.works_amount equals $0.03
  definition result.accessibility_works_for_disability_at_least_33 equals true
  definition result.renewable_energy_investment_under_letter_o equals false
  definition result.public_subsidy_amount equals $0.00
  definition result.ownership_percentage equals 1.0
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.home_works_deduction = $0.02
```

## 4. Lo que el artículo **no** tiene, y por qué no genera casos

- **Sin escala autonómica propia.** Este ticket no toca el art. 2 ni sus tramos: la coherencia de la
  columna «cuota íntegra» y las fronteras de los tramos son de `W2-CV-01`, y este fichero no las
  duplica. El único «tramo» aquí es el tope único de base de 5.500,00 (3.5).
- **Sin listas ni fechas en el contrato.** La `catala-metadata` congelada no tiene ningún campo de
  lista ni de fecha, así que `empty_and_singleton_list` y `boundary_dates` no son clases de entrada de
  este ticket: el fragmento declara solo `negative_money` y `zero_divisor` con
  `edge_classes_strict: true`.
- **Sin cadena de `label`/`exception`.** Las exclusiones de las letras b) y c) y el requisito de renta
  no son excepciones que prevalezcan entre sí: son condiciones de hecho que el contrato recibe como
  booleano o como importe y que anulan la deducción. No hay dos preceptos en conflicto que resolver con
  `label`; lo que se prueba es que cada una de esas condiciones deja la deducción a `$0.00` (3.2, 3.3 y
  3.4), incluidas cuando concurren con el tipo del 50 %.
- **Sin prorrateo entre declarantes.** El artículo solo pondera el **tope** por la titularidad; no
  reparte la deducción entre cotitulares ni divide por su número. Por eso no hay `zero_divisor` por
  «número de declarantes»: el único divisor conceptual es el porcentaje de titularidad, que se prueba
  a cero en 3.7.

## 5. Cobertura y trazabilidad

| Requisito | Casos |
| :--- | :--- |
| Tipo general del 20 % (párrafo 3.º) | 3.1: 100,00 → 20,00; 1.000,00 → 200,00 |
| Tipo del 50 % por accesibilidad ≥ 33 % (párrafo 3.º, ADR 005 §16) | 3.1: 100,00 → 50,00; 1.000,00 → 500,00 |
| Umbral del 33 % como booleano (no hay entrada numérica) | 3.1 y todo el fichero: `accessibility_works_for_disability_at_least_33` a `true`/`false` |
| Requisito de renta (art. 4.Cuatro) | 3.2: `false` con 1.000,00 (20 % y 50 %) y con 8.000,00 |
| Exclusión de renovables de la letra o) (letra b) | 3.3: `true` con 20 % y con 50 % |
| Subvención pública (letra c) | 3.4: 500,00 sobre 2.000,00; subvención igual; subvención mayor; orden antes del tope |
| Base máxima 5.500,00 y frontera `u − 0,01`, `u`, `u + 0,01` | 3.5: 5.499,98; 5.499,99; 5.500,00; 5.500,01; 10.000,00 |
| Ponderación del tope por titularidad y acotación en `[0, 1]` | 3.6: 0,5; 0,25; 0,5 con base menor; 1,5 → 1; −0,5 → 0 |
| Clase `zero_divisor` (`ownership_percentage = 0.0`) | 3.7 completa |
| Coeficiente de minoración (ADR 005 §12) | 3.8: 0,5; 0,0; discriminación importe frente a límite con 20 % y 50 %; 0,25; −0,5 |
| Clase `negative_money` y suelo de `$0.00` | 3.8 (`−0,5`) y 3.9 (`−$1,000.00`) |
| Fronteras de `$0.00` y `$0.01` | 3.9: base 0,00 (20 %), base 0,01 (20 % y 50 %) |
| Un solo redondeo y mitad hacia arriba | 3.5 (2.749,995 → 2.750,00) y 3.9 (0,005 → 0,01; 0,015 → 0,02) |

## 6. Decisiones y dudas que este fichero hace visibles

1. **D1 — orden entre la exclusión de la subvención y el tope de base (decisión literal, severidad
   baja).** El texto excluye de la base «la parte de la inversión financiada con subvenciones
   públicas» y después fija la «base máxima anual». La lectura aplicada resta la subvención **antes**
   de topar (3.4), porque la subvención no es una cantidad satisfecha por el contribuyente. Los casos
   `Subsidy_Subtracted_Before_Cap_20/50` hacen visible la diferencia: si el módulo topa antes de
   restar, dará 900,00/2.250,00 en vez de 1.000,00/2.500,00.
2. **D2 — la letra w) como «cuantía fija» en ADR 005 §12 (decisión, severidad baja).** Aunque el
   artículo expresa un porcentaje, el ADR incluye la letra w) en la lista de deducciones de cuantía
   fija, de modo que el coeficiente del art. 4.Cinco multiplica el **importe** de la deducción. Los
   casos con base por encima del tope y coeficiente 0,5 (3.8) separan esa lectura de la de «coeficiente
   sobre el límite»; se siguen los ADR, que mandan sobre la interpretación libre.
3. **D3 — los siete casos con datos fuera de dominio (duda abierta, `needs_adr: true`).** El cruce da
   7 fallos de 39 en `c`, `ocaml` y `python` y, por el recuento (siete) y porque la línea 697 es la única
   aserción citada, coinciden con estos siete casos fuera de dominio: 3.9 `Negative_Works_20/50`
   (obras por −$1.000,00), 3.8 `Negative_Coefficient_Floor_At_Zero` (coeficiente −0,5; es el único que
   falla como aserción y no como error de evaluación) y 3.6/3.7 `Ownership_Over_One_Clamped` (1,5),
   `Ownership_Negative_Clamped_To_Zero` (−0,5) y `Zero_Ownership_20/50` (0,0). El artículo no regula
   ninguno de esos datos —solo habla de «cantidades satisfechas» y de un «porcentaje de titularidad en
   el inmueble»—, así que los siete valores no se deducen del BOE sino de las convenciones que lo
   completan: ADR 003 §4.1 (una deducción en cuota nunca es negativa: se acota en `$0,00`) y las
   `rounding_notes` congeladas del ticket (titularidad acotada en `[0, 1]`). Recalculados a mano desde
   el texto y esas dos reglas: 0,00 / 0,00 / 0,00 / 1.100,00 / 0,00 / 0,00 / 0,00. No se ha adaptado
   ningún caso a lo que devuelve el módulo (§5.2); la divergencia se escala en
   `docs/ticket_reports/W2-CV-17__oracle.json`, porque el ADR 003 §4.4 sostiene lo contrario —«las
   precondiciones son del llamador y se documentan, no se enmascaran»: un dato fuera de dominio no se
   corrige ni se inventa un resultado— y mientras no se escriba cuál de los dos preceptos manda sobre
   estas entradas, módulo y Oracle no pueden coincidir en esos siete casos. Una segunda pasada ciega
   reproduce lo mismo sobre el commit `458e614` (siete fallos y la misma aserción, que ahora es la línea
   698 solo porque el arreglo de una cita añadió un renglón). La pregunta que queda es acotada: en seis
   de los siete el importe es 0,00 bajo cualquier lectura que conteste, y lo único en juego es si el
   scope debe contestar o declarar la entrada precondición del llamador; en `Ownership_Over_One_Clamped`
   el importe sí depende de la lectura (1.100,00 con el tope acotado en `[0, 1]` frente a 1.200,00 sin
   acotar) y solo las `rounding_notes` congeladas lo fijan. Si el ADR se pronuncia por §4.4 estos casos
   no pueden seguir siendo tests —un `#[test]` afirma valores de salida y no puede afirmar que una
   entrada se rechaza— y la frontera tendría que ser una precondición declarada en el módulo.
