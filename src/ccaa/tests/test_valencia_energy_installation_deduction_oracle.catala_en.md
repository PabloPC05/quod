> Using Valencia_energy_installation_deduction

# Tests (Oracle) — W2-CV-12 Deducción por instalaciones de autoconsumo y de energía renovable en la vivienda (art. 4.Uno.o)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que la implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre
JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra o)** (líneas 482-506),
con el **artículo 4, apartado Dos** (línea 772) como requisito añadido de la letra o). La interfaz que
se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`0094a12e67843dc4f0f4619500d5f950a503aeb2d2e563cacf4486673489e70a`.

## 0. Texto de partida (cita literal)

**4.Uno.o), encabezamiento (línea 482):** «Los contribuyentes podrán deducirse un 40 % del importe de
las cantidades invertidas en instalaciones realizadas en la vivienda habitual del contribuyente o en
instalaciones colectivas del edificio donde este figure, si están destinadas a alguna de las
finalidades que se indican a continuación:».

**4.Uno.o), exclusiones y base (líneas 488-500):** «No darán derecho a practicar esta deducción
aquellas instalaciones que sean de carácter obligatorio en virtud de la aplicación del Real decreto
314/2006, de 17 de marzo, por el que se aprueba el Código técnico de la edificación (CTE). / Esta
deducción podrá aplicarse a las inversiones realizadas en las viviendas que constituyan segundas
residencias, siempre que estas no se encuentren relacionadas con el ejercicio de una actividad
económica, de conformidad con la normativa estatal reguladora del impuesto, si bien en este supuesto el
porcentaje de deducción será del 20 %. / […] / La base de esta deducción estará constituida por las
cantidades efectivamente satisfechas en el ejercicio por el contribuyente, mediante los medios de pago
relacionados en la disposición adicional dieciséis de esta ley. / La base máxima anual de esta
deducción se establece en 8.800 euros por vivienda y ejercicio. La parte de la inversión apoyada, en su
caso, con subvenciones públicas no dará derecho a deducción.»

**4.Dos (línea 772, primera oración):** «La aplicación de las deducciones recogidas en las letras j, k,
l, m y o del apartado uno precedente requerirá que el importe comprobado del patrimonio del
contribuyente al finalizar el periodo impositivo exceda del valor que arrojase su comprobación al
comienzo del mismo en, al menos, la cuantía de las inversiones realizadas.»

## 1. Convenciones con las que se fijan los valores esperados

1. **El 8.800 € es un tope sobre la BASE, no sobre la deducción.** El texto dice «la **base** máxima
   anual de esta deducción», igual que la letra j) (`test_valencia_rental_income_deduction_oracle`
   §1.1), de modo que el porcentaje se aplica después: la deducción máxima es 0,40 × 8.800,00 =
   **3.520,00** en vivienda habitual y 0,20 × 8.800,00 = **1.760,00** en segunda residencia, y no
   8.800,00 en ningún caso. La lectura contraria (tope sobre la deducción) se separa en el §3 con
   30.000,00 de inversión: 12.000,00 sin tope frente a los 3.520,00 del tope sobre la base.
2. **La base es la inversión menos la subvención, y el tope se aplica después:** `base =
   min(max(inversión − subvención; 0); 8.800,00)`. «La parte de la inversión apoyada […] con
   subvenciones públicas no dará derecho a deducción» excluye esas cantidades de la base, y «la base
   máxima» acota lo que queda. El orden alternativo (topar la inversión y restar después) se separa en
   el §5 con 10.000,00 de inversión y 2.000,00 de subvención: 3.200,00 frente a 2.720,00.
3. **Un solo producto y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1): el porcentaje es el `decimal`
   `0.40` o `0.20`, se multiplica por la base ya topada y se convierte a `money` una sola vez. No hay
   producto de porcentajes ni prorrateo en este *scope*.
4. **Redondeo del céntimo**: `money` redondea a dos decimales **alejándose de cero** (ADR 003 §3.d,
   fijado en `src/core/fiscal_types.catala_en.md` §4). De ahí 493,824 → **493,82**, 3.519,996 →
   **3.520,00** y 1.759,998 → **1.760,00**.
5. **El 40 % y el 20 % son umbrales de frontera sin grado de libertad**: no llegan como entrada, se
   deducen del hecho `second_residence`. Sus tres puntos se prueban sobre bases limpias
   (1.000,00 → 400,00 / 200,00) y sobre el tope (8.800,00 → 3.520,00 / 1.760,00).
6. **La exclusión del CTE y la de la subvención no son `label`/`exception` de la spec congelada.** La
   letra o) no encadena supuestos excluyentes (a diferencia de la letra j del mismo artículo): el CTE
   anula la deducción y la subvención solo reduce la base. Los casos del §6 fijan la prelación
   material: con `mandatory_by_building_code = true` la salida es 0,00 aunque el resto de la letra o)
   se cumpla, y la subvención **no** se convierte en una segunda causa de anulación (§5.29-§5.31).
7. **«por vivienda y ejercicio» y el coeficiente de participación de la propiedad horizontal**: la base
   llega ya atribuida al contribuyente (nota del ticket), así que el tope de 8.800,00 se aplica sobre
   la base atribuida y no se prorratea aquí; no hay entrada de cotitulares en la spec.
8. **Suelo en `$0`** (ADR 003 §4.1): la deducción es una minoración y nunca es negativa, ni con
   entradas negativas fuera de dominio ni con una base que la aritmética lleve bajo cero.
9. **Caso base del fichero**: `investment_amount = $1,000.00`, vivienda habitual
   (`second_residence = false`), instalación no obligatoria por el CTE
   (`mandatory_by_building_code = false`) y sin subvención (`public_subsidy_amount = $0.00`).
   Aritmética a mano: base = min(max(1.000,00 − 0,00; 0); 8.800,00) = 1.000,00; deducción =
   0,40 × 1.000,00 = **400,00**.

## 2. Caso base y suelo en cero

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Baseline_All_Requirements_Met:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Baseline_All_Requirements_Met:
  # Caso base del §1.9. Base = min(max(1.000,00 - 0,00; 0); 8.800,00) = 1.000,00.
  # Deducción = 0,40 x 1.000,00 = 400,00.
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Zero_Investment:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Zero_Investment:
  # Punto 0 del umbral en dinero: base = min(max(0,00; 0); 8.800,00) = 0,00.
  # Deducción = 0,40 x 0,00 = 0,00. El suelo en $0 se alcanza desde el producto exacto.
  definition result.investment_amount equals $0.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

## 3. Vivienda habitual — el 40 % (frontera u = 40 %)

El tipo se deduce del hecho `second_residence = false`. Los tres puntos del umbral en porcentaje se
prueban sobre una base limpia (1.000,00) y sobre bases que separan el 0,40 del 0,20 por el céntimo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_One_Thousand:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_One_Thousand:
  # Umbral del 40 % en su valor exacto: 0,40 x 1.000,00 = 400,00. El 20 % daría 200,00.
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Ten_Thousand_Base_Capped:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Ten_Thousand_Base_Capped:
  # Base = min(max(10.000,00; 0); 8.800,00) = 8.800,00 (tope de la base).
  # Deducción = 0,40 x 8.800,00 = 3.520,00. Sin tope sería 4.000,00.
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Twenty_Two_Thousand:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Twenty_Two_Thousand:
  # Punto donde las dos lecturas del 8.800 coinciden: 0,40 x 22.000,00 = 8.800,00 sin tope y
  # 0,40 x 8.800,00 = 3.520,00 con el tope sobre la base. La salida fija que el tope es de la base.
  definition result.investment_amount equals $22,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Thirty_Thousand_Cap_On_Base:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Thirty_Thousand_Cap_On_Base:
  # Caso que separa el tope sobre la BASE del tope sobre la DEDUCCIÓN (§1.1): 30.000,00 dan
  # 0,40 x 8.800,00 = 3.520,00; un tope sobre la deducción daría min(12.000,00; 8.800,00) = 8.800,00.
  definition result.investment_amount equals $30,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Huge_Investment:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Huge_Investment:
  # Una inversión de un millón no escala la deducción: base topada en 8.800,00 y 3.520,00 de salida
  # (sin tope serían 400.000,00).
  definition result.investment_amount equals $1,000,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

## 4. Frontera del tope de la base en vivienda habitual — 8.799,99 / 8.800,00 / 8.800,01

El tope de 8.800,00 es del backlog y se prueba en sus tres puntos. Con el 40 % el céntimo de la base
no es observable en la salida —0,40 × 8.799,99 = 3.519,996 y 0,40 × 8.800,01 = 3.520,004 redondean
los dos a 3.520,00—, así que el §4.4 añade un caso donde el tope sí mueve el céntimo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Minus_Cent:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Minus_Cent:
  # u - 0,01 de la base: 8.799,99. Deducción = 0,40 x 8.799,99 = 3.519,996 -> 3.520,00.
  definition result.investment_amount equals $8,799.99
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Exact:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Exact:
  # u de la base: 8.800,00. Deducción = 0,40 x 8.800,00 = 3.520,00 (producto exacto, sin redondeo).
  definition result.investment_amount equals $8,800.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Plus_Cent:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Plus_Cent:
  # u + 0,01 de la base: 8.800,01, ya por encima del tope, así que la base vuelve a 8.800,00
  # (si no se topara, 0,40 x 8.800,01 = 3.520,004 también daría 3.520,00: de ahí el caso siguiente).
  definition result.investment_amount equals $8,800.01
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Observable_Two_Fifty:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Habitual_Base_Cap_Observable_Two_Fifty:
  # El tope muerde de forma observable a partir de 8.802,50: con tope la base es 8.800,00 y la
  # deducción 3.520,00; sin tope sería 0,40 x 8.802,50 = 3.521,00.
  definition result.investment_amount equals $8,802.50
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

## 5. Segunda residencia — el 20 % (frontera u = 20 %)

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_One_Thousand:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_One_Thousand:
  # Umbral del 20 % en su valor exacto: 0,20 x 1.000,00 = 200,00. El 40 % daría 400,00 (§3).
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Zero_Investment:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Zero_Investment:
  # Punto 0 en segunda residencia: 0,20 x 0,00 = 0,00.
  definition result.investment_amount equals $0.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Minus_Cent:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Minus_Cent:
  # u - 0,01 de la base con el 20 %: 0,20 x 8.799,99 = 1.759,998 -> 1.760,00.
  definition result.investment_amount equals $8,799.99
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $1,760.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Exact:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Exact:
  # u de la base con el 20 %: 0,20 x 8.800,00 = 1.760,00 (producto exacto).
  definition result.investment_amount equals $8,800.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $1,760.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Plus_Cent:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Plus_Cent:
  # u + 0,01 de la base con el 20 %: la base se topa en 8.800,00 y la deducción es 1.760,00.
  definition result.investment_amount equals $8,800.01
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $1,760.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Observable_Five:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Base_Cap_Observable_Five:
  # Frontera observable del tope con el 20 %: con tope 0,20 x 8.800,00 = 1.760,00; sin tope
  # 0,20 x 8.805,00 = 1.761,00.
  definition result.investment_amount equals $8,805.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $1,760.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Fifty_Thousand:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Second_Residence_Fifty_Thousand:
  # Un tope sobre la deducción daría min(0,20 x 50.000,00; 8.800,00) = 8.800,00; sobre la base es
  # 0,20 x 8.800,00 = 1.760,00.
  definition result.investment_amount equals $50,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $1,760.00
```

## 6. Subvenciones públicas — la base es la inversión no subvencionada

«La parte de la inversión apoyada, en su caso, con subvenciones públicas no dará derecho a
deducción». La subvención resta de la base antes del tope (§1.2) y no es una segunda causa de
anulación: si la base resultante es positiva, la deducción se practica con normalidad.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Two_Thousand_Order_Of_Operations:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Two_Thousand_Order_Of_Operations:
  # Caso que separa el orden de las operaciones (§1.2): base = 10.000,00 - 2.000,00 = 8.000,00 y
  # deducción = 0,40 x 8.000,00 = 3.200,00. Topar primero la inversión daría
  # 0,40 x (8.800,00 - 2.000,00) = 2.720,00.
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $2,000.00
  assertion result.energy_installation_deduction = $3,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Brings_Base_To_Cap_Exact:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Brings_Base_To_Cap_Exact:
  # u del tope alcanzado por la subvención: 10.000,00 - 1.200,00 = 8.800,00 de base.
  # Deducción = 0,40 x 8.800,00 = 3.520,00.
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,200.00
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Base_Just_Below_Cap:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Base_Just_Below_Cap:
  # u - 0,01 del tope por la vía de la subvención: 10.000,00 - 1.200,01 = 8.799,99 de base.
  # Deducción = 0,40 x 8.799,99 = 3.519,996 -> 3.520,00.
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,200.01
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Base_Just_Above_Cap:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Base_Just_Above_Cap:
  # u + 0,01 del tope por la vía de la subvención: 10.000,00 - 1.199,99 = 8.800,01, topada a
  # 8.800,00. Deducción = 3.520,00.
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,199.99
  assertion result.energy_installation_deduction = $3,520.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Equals_Investment:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Equals_Investment:
  # La subvención agota la inversión: base = 1.000,00 - 1.000,00 = 0,00. Deducción 0,00 aunque
  # los demás hechos de la letra o) se cumplan (la subvención no es una causa de anulación, la
  # base es cero).
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,000.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Exceeds_Investment:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Exceeds_Investment:
  # La subvención supera la inversión en 500,00: la base sería -500,00 y se acota en 0,00
  # (ADR 003 §4.1). Deducción 0,00, nunca negativa.
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,500.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Exhausts_Twenty_Thousand:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Exhausts_Twenty_Thousand:
  # Inversión de 20.000,00 íntegramente subvencionada: base = 0,00, deducción 0,00 (sin la
  # subvención serían 3.520,00 con el tope).
  definition result.investment_amount equals $20,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $20,000.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_In_Second_Residence:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_In_Second_Residence:
  # La subvención y el 20 % se combinan: base = 5.000,00 - 3.000,00 = 2.000,00.
  # Deducción = 0,20 x 2.000,00 = 400,00.
  definition result.investment_amount equals $5,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $3,000.00
  assertion result.energy_installation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Leaves_Cap_Observable:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Subsidy_Leaves_Cap_Observable:
  # La subvención deja la base en 8.802,50, por encima del tope, y el tope muerde de forma
  # observable: 0,40 x 8.800,00 = 3.520,00 (sin tope, 0,40 x 8.802,50 = 3.521,00).
  definition result.investment_amount equals $22,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $13,197.50
  assertion result.energy_installation_deduction = $3,520.00
```

## 7. Instalaciones obligatorias por el CTE — prelación de la exclusión

«No darán derecho a practicar esta deducción aquellas instalaciones que sean de carácter obligatorio
en virtud de la aplicación del Real decreto 314/2006». Es la excepción que prevalece sobre el 40 %, el
20 % y el tope: no hay caso en que una instalación obligatoria devengue importe.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_Habitual:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_Habitual:
  # Instalación obligatoria por el CTE en vivienda habitual: 0,00 aunque la base sea 30.000,00 y
  # con el 40 % diera 3.520,00. La exclusión prevalece sobre el porcentaje y sobre el tope.
  definition result.investment_amount equals $30,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals true
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_Second_Residence:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_Second_Residence:
  # La exclusión del CTE también manda sobre el 20 % de las segundas residencias: 0,00 donde
  # 0,20 x 5.000,00 daría 1.000,00.
  definition result.investment_amount equals $5,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals true
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_At_Base_Cap:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_At_Base_Cap:
  # Justo en el tope de la base (8.800,00) y con la instalación obligatoria: 0,00 donde el 40 %
  # del tope daría 3.520,00.
  definition result.investment_amount equals $8,800.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals true
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_With_Subsidy:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_With_Subsidy:
  # Las dos exclusiones de la letra o) concurren: instalación obligatoria y 2.000,00 subvencionados
  # de 10.000,00. La base sería 8.000,00 (3.200,00 de deducción) pero el CTE la anula: 0,00.
  definition result.investment_amount equals $10,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals true
  definition result.public_subsidy_amount equals $2,000.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_With_Subsidy_Exceeding:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Mandatory_By_CTE_With_Subsidy_Exceeding:
  # Concurren la anulación por CTE y una subvención que agota la inversión: 0,00 por las dos vías,
  # sin importe negativo ni `Conflict` (la deducción es una sola magnitud, no dos excepciones
  # hermanas, así que no hay prelación que romper).
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals true
  definition result.public_subsidy_amount equals $1,500.00
  assertion result.energy_installation_deduction = $0.00
```

## 8. Céntimos, redondeo y truncamiento descartado

Un solo redondeo, alejándose de cero (ADR 003 §3.d). Los casos separan el redondeo del truncamiento y
comprueban que no se redondea dos veces una cadena de productos.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Cent_Round_Up_Habitual:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Cent_Round_Up_Habitual:
  # 0,40 x 1.234,56 = 493,824: tercer decimal 4, no sube. Deducción 493,82.
  definition result.investment_amount equals $1,234.56
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $493.82
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Cent_Round_Up_Discriminates_Truncation:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Cent_Round_Up_Discriminates_Truncation:
  # 0,40 x 1.234,64 = 493,856: tercer decimal 6, sube. Deducción 493,86 por redondeo; truncar a
  # dos decimales daría 493,85, así que el caso separa el redondeo del truncamiento.
  definition result.investment_amount equals $1,234.64
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $493.86
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Cent_Round_Up_Twenty_Percent:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Cent_Round_Up_Twenty_Percent:
  # 0,20 x 1.234,53 = 246,906: tercer decimal 6, sube. Deducción 246,91 por redondeo; truncar a
  # dos decimales daría 246,90.
  definition result.investment_amount equals $1,234.53
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_One_Cent_In_Habitual:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_One_Cent_In_Habitual:
  # Suelo en $0,01 de la base: 0,40 x 0,01 = 0,004 -> 0,00 (por debajo del medio céntimo).
  definition result.investment_amount equals $0.01
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Two_Cents_In_Habitual:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Two_Cents_In_Habitual:
  # 0,40 x 0,02 = 0,008 -> 0,01: primer importe que devenga deducción con el 40 %.
  definition result.investment_amount equals $0.02
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Three_Cents_In_Habitual:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Three_Cents_In_Habitual:
  # 0,40 x 0,03 = 0,012 -> 0,01 (por encima del medio céntimo y por debajo del céntimo siguiente).
  definition result.investment_amount equals $0.03
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_One_Cent_In_Second_Residence:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_One_Cent_In_Second_Residence:
  # 0,20 x 0,01 = 0,002 -> 0,00.
  definition result.investment_amount equals $0.01
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Three_Cents_In_Second_Residence:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Three_Cents_In_Second_Residence:
  # 0,20 x 0,03 = 0,006 -> 0,01: primer importe que devenga deducción con el 20 %.
  definition result.investment_amount equals $0.03
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_No_Double_Rounding:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_No_Double_Rounding:
  # Un solo producto y un solo redondeo (ADR 003 §3.d.1): 0,40 x 8.799,99 = 3.519,996 -> 3.520,00.
  # Truncar el producto a céntimos daría 3.519,99 y truncar la base no cambia nada: el valor
  # esperado separa el redondeo final del truncamiento de la cadena.
  definition result.investment_amount equals $8,799.99
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $3,520.00
```

## 9. `negative_money` — importes negativos literales

Única clase de entrada declarada por el ticket (`edge_classes: ["negative_money"]`). Una cantidad
invertida o una subvención negativas están fuera de dominio del llamador (ADR 003 §4.4), pero la
deducción nunca puede ser negativa (ADR 003 §4.1): la salida se acota en `$0`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_Literal:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_Literal:
  # Inversión negativa literal: base = min(max(-5.000,00; 0); 8.800,00) = 0,00.
  # Deducción 0,00, nunca -2.000,00.
  definition result.investment_amount equals -$5,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_With_Subsidy:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_With_Subsidy:
  # Inversión negativa y subvención positiva: base = -100,00 - 1.000,00 = -1.100,00, acotada a 0,00
  # (el mínimo es el importe negativo, así que el tope de 8.800,00 no actúa). Deducción 0,00.
  definition result.investment_amount equals -$100.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $1,000.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_Beyond_Cap:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_Beyond_Cap:
  # Inversión negativa de magnitud mayor que el tope: -8.800,01. Base = 0,00 (el suelo manda antes
  # que el tope). Deducción 0,00.
  definition result.investment_amount equals -$8,800.01
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Negative_Amounts_In_Second_Residence:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Negative_Amounts_In_Second_Residence:
  # La clase negativa también con el 20 %: base 0,00 y deducción 0,00, no -400,00.
  definition result.investment_amount equals -$2,000.00
  definition result.second_residence equals true
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_Both_Negative:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_Both_Negative:
  # Las dos entradas monetarias negativas: base = -9.000,00 + 1.000,00 = -8.000,00, acotada a 0,00
  # (ADR 003 §4.1, «en cada sumando por separado» y en la base). Deducción 0,00.
  definition result.investment_amount equals -$9,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals -$1,000.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_With_CTE:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Negative_Investment_With_CTE:
  # La anulación por el CTE convive con una inversión negativa: 0,00 por las dos vías, sin
  # importe negativo.
  definition result.investment_amount equals -$5,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals true
  definition result.public_subsidy_amount equals $0.00
  assertion result.energy_installation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoO_Negative_Subsidy_Literal:
  output result scope Valencia_energy_installation_deduction.ValenciaEnergyInstallationDeduction
scope Test_Oracle_Valencia_Art4UnoO_Negative_Subsidy_Literal:
  # Subvención negativa literal, caso fuera de dominio (ADR 003 §4.4): la spec no acota la entrada,
  # de modo que la aritmética literal de la base es 1.000,00 - (-1.000,00) = 2.000,00 y la
  # deducción 0,40 x 2.000,00 = 800,00. El §10.1 documenta la duda: otra lectura acotaría la
  # subvención en [0, inversión] y daría 0,00. Ninguna de las dos es un supuesto regulado por el BOE.
  definition result.investment_amount equals $1,000.00
  definition result.second_residence equals false
  definition result.mandatory_by_building_code equals false
  definition result.public_subsidy_amount equals -$1,000.00
  assertion result.energy_installation_deduction = $800.00
```

## 10. Lo que este ticket no cubre, y por qué

- **Escala autonómica y columna «cuota íntegra» del cuadro del BOE**: la letra o) no tiene tramos y el
  *scope* congelado `ValenciaEnergyInstallationDeduction` no recibe base liquidable ni devuelve cuota
  íntegra. La frontera «el límite pertenece al tramo inferior» (ADR 003 §1.2) y la coherencia de la
  columna «Cuota íntegra» se prueban en `test_valencia_scale_oracle.catala_en.md`, no aquí.
- **La cadena `label`/`exception`**: la letra o) no encadena supuestos excluyentes con prelación
  (no hay dos `label` hermanos que puedan concurrir). Sus dos exclusiones son de naturalezas
  distintas —el CTE anula la deducción, la subvención reduce la base— y la spec congelada no declara
  ninguna excepción. Los casos §7 fijan que la anulación por CTE prevalece sobre todo lo demás y el
  §7.4 que la concurrencia de las dos exclusiones da 0,00 sin importe negativo.
- **`zero_divisor`, `empty_and_singleton_list` y `boundary_dates`**: la interfaz congelada no tiene
  divisores, ni listas, ni fechas (cuatro entradas: dos importes y dos booleanos), así que esas
  clases no son aplicables. El backlog solo declara `negative_money`, cubierta en el §9.
- **Art. 4.Dos (incremento del patrimonio comprobado)**: es un requisito de la letra o) y la spec
  congelada no lo recibe ni como booleano, de modo que el *scope* no puede exigirlo. Se documenta como
  duda abierta §10.2; no se inventa un caso porque no hay superficie donde aseverarlo.
- **Las finalidades de las letras a), b) y c)**: la spec no recibe el tipo de instalación ni la
  inscripción en el registro de autoconsumo o el certificado de baja tensión. Se documenta en §10.3.
- **Arrastre a los cuatro ejercicios siguientes y prorrateo en propiedad horizontal**: son reglas del
  llamador (notas del ticket); el *scope* recibe la base ya atribuida y no arrastra saldos.

## 11. Dudas abiertas que este fichero deja vivas

1. **Subvención negativa (fuera de dominio).** El §9 fija la aritmética literal de la base
   (`inversión − subvención`) porque el ADR 003 §4.4 prohíbe que el *scope* corrija un dato fuera de
   dominio y `public_subsidy_amount` llega como `money` sin acotar. Una implementación que acote la
   subvención en `[0, inversión]` daría 0,00 en el mismo caso. La consecuencia es de céntimos a euros
   y solo alcanza a un dato que el llamador no debería entregar.
2. **Art. 4.Dos no se recibe.** «La aplicación de las deducciones recogidas en las letras j, k, l, m y
   o […] requerirá que el importe comprobado del patrimonio del contribuyente […] exceda […] en, al
   menos, la cuantía de las inversiones realizadas». El ticket lo reconoce en sus notas y el hermano
   W2-CV-09 lo recongeló como `wealth_increase_covers_investment content boolean`; aquí la
   `catala-metadata` no lo tiene, así que el módulo practica la deducción a quien no acredita el
   incremento patrimonial. Es la duda de mayor severidad del ticket.
3. **Segunda residencia afecta a actividad económica.** El texto admite el 20 % «siempre que estas no
   se encuentren relacionadas con el ejercicio de una actividad económica»; `second_residence` es un
   booleano sin ese matiz, de modo que una segunda residencia afecta a actividad económica recibe el
   20 % en lugar de 0,00. Falta una entrada `second_residence_related_to_economic_activity`.
4. **Finalidades de las letras a), b) y c) y requisitos de registro.** La deducción exige que la
   instalación esté destinada a las finalidades tipadas y, según la letra, inscrita en el Registro
   administrativo de autoconsumo, con certificado de baja tensión o dada de alta en el registro del
   certificado de la instalación. Ninguna de esas condiciones llega a la interfaz: el *scope* concede
   el 40 % a cualquier instalación. Queda como precondición del llamador, sin superficie de prueba.
5. **Territorio y concepto de vivienda.** «Las viviendas tendrán que estar situadas en el territorio de
   la Comunitat Valenciana» y «se estará al concepto de vivienda contenido en la normativa autonómica
   reguladora de la vivienda» no tienen entrada; se asumen acreditados por el llamador.
6. **«por vivienda y ejercicio» y el coeficiente de participación.** En propiedad horizontal cada
   contribuyente aplica «el coeficiente de participación que corresponda a la vivienda»; la base llega
   ya atribuida (nota del ticket) y el tope se aplica sobre ella. Si el llamador entregara la inversión
   conjunta del edificio, el tope de 8.800,00 por vivienda se aplicaría mal: la precondición no está
   escrita en el contrato del módulo.
