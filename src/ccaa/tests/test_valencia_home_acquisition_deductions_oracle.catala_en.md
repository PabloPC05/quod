> Using Valencia_home_acquisition_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CV-10 Deducciones por adquisición de vivienda habitual: jóvenes, personas con discapacidad y ayudas públicas (art. 4.Uno.k, l, m)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). Ninguna cifra se ha ajustado a una salida: la ejecución del cruce ciego (`clerk test`) sirve
solo para medir la divergencia y se declara en el cierre JSON. Si un caso falla, el hallazgo es que la
implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre JSON del
ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letras k) (líneas 420-424),
l) (líneas 426-430) y m) (líneas 432-438)**, con el apartado **Dos** (línea 772) como requisito de
patrimonio y el párrafo primero del apartado **Cuatro** (línea 812) como límite de base liquidable,
que llegan resueltos al *scope*. La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/comunitat_valenciana.json`, con huella
`5ba92699b898130720ab3006e8d39c5631fda88f0c22bb419a68d3858e4c86e6`.

## 0. Texto de partida (cita literal)

**4.Uno.k)** (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:420-424`):

k) Por cantidades destinadas a la primera adquisición de su vivienda habitual por contribuyentes de edad igual o inferior a 35 años a la fecha de devengo del impuesto: el 5 % de las cantidades satisfechas durante el período impositivo por la primera adquisición de vivienda que constituya o vaya a constituir la residencia habitual del contribuyente, excepción hecha de la parte de las mismas correspondiente a intereses. A estos efectos, se estará al concepto de vivienda habitual y de adquisición de la misma recogidos en la normativa estatal reguladora del impuesto.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras j) y l) de este apartado Uno.

**4.Uno.l)** (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:426-430`):

l) Por cantidades destinadas a la adquisición de vivienda habitual por personas con un grado de discapacidad igual o superior al 65 %; o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %: el 5 % de las cantidades satisfechas, durante el período impositivo, por la adquisición de la vivienda que constituya o vaya a constituir la residencia habitual del contribuyente, excepción hecha de la parte de las mismas correspondiente a intereses. A estos efectos, se estará al concepto de vivienda habitual y de adquisición de la misma recogidos en la normativa estatal reguladora del impuesto.

La suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no deberá ser superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras j y k de este apartado Uno.

**4.Uno.m)** (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:432-438`):

m) Por cantidades destinadas a la adquisición o rehabilitación de vivienda habitual, procedentes de ayudas públicas, la cantidad que proceda de entre las siguientes:

– 112 euros por cada contribuyente, siempre que este haya efectivamente destinado, durante el período impositivo, a la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, cantidades procedentes de una subvención a tal fin concedida por la Generalitat, con cargo a su propio presupuesto o al del Estado. En el caso de que, por aplicación de las reglas de imputación temporal de ingresos de la normativa estatal reguladora del impuesto, dichas ayudas se imputen como ingreso por el contribuyente en varios ejercicios, el importe de la deducción se prorrateará entre los ejercicios en que se produzca tal imputación.

– La cantidad que resulte de aplicar el tipo medio de gravamen general autonómico sobre la cuantía de la ayuda pública, siempre que el contribuyente haya efectivamente destinado, durante el período impositivo, a la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir su residencia habitual, las cantidades procedentes de la ayuda pública a tal fin concedida por la Generalitat, con cargo a su propio presupuesto o al del Estado, en el ámbito de la rehabilitación edificatoria y regeneración y renovación urbana en aquellos barrios o conjuntos de edificios y viviendas que precisen la demolición y sustitución de sus edificios, la reurbanización de sus espacios libres o la revisión de sus equipamientos y dotaciones, incluyendo en su caso el realojo temporal de los residentes. A estos efectos, se estará al concepto de vivienda habitual y de adquisición y rehabilitación de la misma recogido en la normativa estatal reguladora del impuesto.

En ningún caso podrán ser beneficiarios de esta deducción los contribuyentes que se hubieran aplicado por dichas cantidades procedentes de ayudas públicas alguna de las deducciones contempladas en las letras k y l de este mismo apartado.

**4.Dos** (`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:772`), requisito de patrimonio que
la spec entrega resuelto en `wealth_increase_covers_investment` para k) y l):

Dos. La aplicación de las deducciones recogidas en las letras j, k, l, m y o del apartado uno precedente requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo impositivo exceda del valor que arrojase su comprobación al comienzo del mismo en, al menos, la cuantía de las inversiones realizadas. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el citado periodo impositivo por los bienes que al final del mismo sigan formando parte del patrimonio del contribuyente.

## 1. Convenciones con las que se fijan los valores esperados

1. **Las tres letras son un producto con un solo redondeo** (`rounding_notes` del ticket y ADR 003
   §3.d.1): el porcentaje del 5 % y el coeficiente de minoración del art. 4.Cinco viajan en `decimal`
   y la conversión a `money` es única y final. Por eso `5 % × 1.234,56 € = 61,728 €` se redondea
   **después** de multiplicar por el coeficiente: `61,728 × 0,5 = 30,864 → $30.86`, y no
   `61,73 × 0,5 = 30,865 → 30,87` como daría el encadenado de dos redondeos.
2. **El redondeo del paso único es al céntimo más próximo, mitad al alza** (ADR 003 §3.d.1 y §3.e.1).
   Los casos de frontera de `$0.09 / $0.10 / $0.11` separan «redondear» de «truncar» con el primer
   céntimo de deducción: `0,10 × 5 % = 0,005` exacto.
3. **El coeficiente del art. 4.Cinco es una fracción en `[0, 1]`** (ADR 003 §3.e.2 y ADR 005 §12, que
   lo clasifica como multiplicador del importe de la deducción): el 4.Cinco.1.a) lo define como
   `100 × (1 − (BL − 27.000) ÷ 3.000)` por ciento, que vale 1 para toda base liquidable inferior a
   27.000 y baja a 0 en 30.000. Ese 1 es el tope del dominio legal y es el que se prueba
   (`…_Coefficient_One_Legal_Maximum`). Un coeficiente mayor que 1 no es un supuesto regulado —la
   fórmula no lo produce— y el `scope` no lo corrige (ADR 003 §4.4: las precondiciones son del
   llamador y no se enmascaran), así que no hay cifra que deducir del BOE para él. El suelo del lado
   negativo sí tiene norma escrita (ADR 003 §4.1: la deducción nunca es negativa) y se prueba en
   `…_Coefficient_Negative_Floor`. El `scope` recibe el coeficiente ya resuelto de `W2-CV-03` y este
   fichero comprueba el producto, no la fórmula del coeficiente.
4. **El tipo medio de gravamen general autonómico es una fracción en `[0, 1]` de cuatro decimales**
   (ADR 003 §3.e.2 y divergencia D-4): `0.1050` es el 10,50 %, no el 105 %, y su extremo legal es
   `1.0` (la ayuda entera), que es el que se prueba en `M_Rate_One_Legal_Maximum`. Llega ya redondeado
   de `Valencia_scale` (`W2-CV-01`) y se aplica tal cual, sin reconstruirlo (ADR 003 §4.2). `Absent`
   significa que no hay base liquidable general y por tanto no hay tipo: la rama del tipo medio no
   produce cantidad (ADR 003 §3.e.4, divergencia D-5). Un tipo mayor que `1` no es un tipo medio de
   gravamen posible y tampoco se corrige (ADR 003 §4.4).
5. **Suelo en `$0.00` de toda deducción en cuota** (ADR 003 §4.1, «regla de las deducciones» de la
   Oleada 2): una deducción es una minoración y nunca es negativa. Con una entrada fuera de dominio
   —cantidad satisfecha negativa, coeficiente negativo, ayuda pública negativa— el resultado se acota
   en `$0.00`, y el contrato del módulo lo dice al lado del `scope` (ADR 003 §4.4).
6. **Umbral de edad del 4.Uno.k): `<= 35`.** «de edad igual o inferior a 35 años» es `<=` en la tabla
   de ADR 003 §1.1, de modo que 35 años cumplidos deducen y 36 no. La edad llega del llamador como
   años cumplidos a la fecha de devengo (ADR 002), así que las tres fronteras son enteras: 34, 35 y
   36; no hay `u ± 0,01` posible en un entero.
7. **Divisores a salvo de cero**: el número de ejercicios de imputación del 4.Uno.m) es un divisor y
   se blinda con `Integer.max of (n, 1)`; con `0` el reparto es el de un solo ejercicio (ADR 003
   §4.4: el cero es un dato fuera de dominio del llamador, no un supuesto regulado).
8. **Sin escala que transcribir.** Las letras k), l) y m) no traen tabla: el 5 % y los 112 € son
   importes de la ley y el tipo medio del 4.Uno.m) es un `input` que publica la escala del art. 2
   (`W2-CV-01`). La comprobación de la columna «cuota íntegra» del BOE no tiene objeto en este
   fichero; lo que sí se fija aquí es que el tipo se aplica como fracción, sin volver a dividir por
   100 (casos `M_Rate_Twenty_Percent` y `M_Rate_Ten_And_Half`: `$1,000.00` al 20 % son `$200.00`, no
   `$20.00`).
9. **La naturaleza y la permanencia del grado del 4.Uno.l) son precondición del llamador.** La
   segunda rama de la letra l) pide tres hechos —grado `>= 33 %`, «intelectual o mental» y
   «reconocido de manera permanente»— y `Fiscal_types.DisabilityLevel` solo lleva el primero. Los
   otros dos no son deducibles de ninguna entrada y no se pueden suponer en contra del
   contribuyente: el scope recibe el tramo `Between33And65` ya acreditado como intelectual o
   mental permanente (ADR 003 §4.4, que manda documentar las precondiciones y no enmascararlas,
   igual que la convención 3 hace con el coeficiente del 4.Cinco fuera de `[0, 1]`). Por eso el caso
   `L_Between33And65_Threshold` fija `$500.00` y la exclusión del grado físico del 33 % al 65 %
   queda como hueco de la interfaz, no como cifra deducible (§7.1).

## 2. Aritmética a mano de las tres letras

| Letra | Fórmula deducida del texto | Requisitos que la spec entrega resueltos |
| :--- | :--- | :--- |
| 4.Uno.k) | `suelo0(5 % × cantidades_sin_intereses × coef)` si `edad <= 35` | `general_income_limit_met` (4.Cuatro), `wealth_increase_covers_investment` (4.Dos) |
| 4.Uno.l) | `suelo0(5 % × cantidades_sin_intereses × coef)` si el grado es `>= 65 %`, o si consta un «grado de discapacidad intelectual o mental reconocido de manera permanente» `>= 33 %` (el tramo del grado es lo único que llega; la naturaleza y la permanencia son precondición del llamador, §7.1) | `general_income_limit_met` (4.Cuatro), `wealth_increase_covers_investment` (4.Dos) |
| 4.Uno.m) | `suelo0(112 / ejercicios)` fuera del ámbito urbano; `suelo0(tipo × ayuda / ejercicios)` dentro | ninguno: el 4.Uno.m) no está en la lista de límites del apartado cuatro, y el 4.Dos no tiene entrada en la spec (duda del cierre) |

Comprobaciones aritméticas de referencia, todas a mano:

- `5 % × 10.000,00 = 500,00`; `5 % × 1.000,00 = 50,00`; `5 % × 1.234,56 = 61,7280`.
- `5 % × 0,10 = 0,005` → `$0.01`; `5 % × 0,09 = 0,0045` → `$0.00`; `5 % × 0,11 = 0,0055` → `$0.01`.
- `61,7280 × 0,50 = 30,8640` → `$30.86`; `61,7280 × 1,00 = 61,7280` → `$61.73`.
- `112 / 1 = 112,00`; `112 / 2 = 56,00`; `112 / 3 = 37,3333…` → `$37.33`.
- `0,20 × 1.000,00 = 200,00`; `0,1050 × 1.234,56 = 129,6288` → `$129.63`; `0,20 × 1.000,00 / 4 = 50,00`.

## 3. Fronteras cubiertas

| Umbral del backlog | Lectura | `0` / inferior | valor exacto | superior |
| :--- | :--- | :--- | :--- | :--- |
| **35 años** (4.Uno.k) | `edad <= 35` | 34 → deduce | 35 → deduce | 36 → `$0.00` |
| **5 %** (4.Uno.k y l) | producto en `decimal` | `$0.09` → `$0.00` | `$0.10` → `$0.01` | `$0.11` → `$0.01` |
| **65 %** (4.Uno.l) | `AtLeast65` | `None` → `$0.00` | `AtLeast65` → `$500.00` | — (el enum no tiene más grados) |
| **33 %** (4.Uno.l) | `Between33And65` con el grado «intelectual o mental permanente» acreditado | `None` → `$0.00` | `Between33And65` → `$500.00` | `AtLeast65` → `$500.00` |
| **$112.00** (4.Uno.m) | cuantía fija, no depende de la ayuda | `$111.99` → `$112.00` | `$112.00` → `$112.00` | `$112.01` → `$112.00` |
| **$0** (suelo de la deducción) | ADR 003 §4.1 | `$0.00` → `$0.00` | `$0.01` → `$0.00` (5 %) | `$0.10` → `$0.01` |
| **1 ejercicio** (4.Uno.m, prorrateo) | divisor blindado | 0 → como 1 ejercicio | 1 → importe íntegro | 2 → mitad |
| **coeficiente** (4.Cinco.1.a) | fracción `[0, 1]`; el tope legal es 1 | `0.0` → `$0.00` | `0.5` → mitad | `1.0` → 5 % íntegro (`$61.73`) |

Clases de entrada del ticket (`edge_classes_strict`): `negative_money` en
`K_Amount_Negative`, `L_Amount_Negative` y `M_Aid_Negative` (importes negativos literales) y
`zero_divisor` en `M_Fixed_112_Zero_Years_Guard` y `M_Rate_Zero_Years_Guard`
(`imputation_years` a `0`, el divisor propio del ticket). El ticket no declara listas ni fechas, así
que `empty_and_singleton_list` y `boundary_dates` no aplican a esta interfaz.

## 4. Escenarios — ValenciaYoungFirstHomeDeduction (art. 4.Uno.k)

### 4.1 Frontera de edad: 34, 35 y 36 años

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Age_34_Below_Threshold:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Age_34_Below_Threshold:
  # u - 1 del umbral «35 años» (`edad <= 35`, ADR 003 §1.1). 34 años, $10,000.00 sin
  # intereses, coeficiente 1: 10.000 x 0,05 x 1 = 500,00.
  definition result.taxpayer_age equals 34
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Age_35_Threshold:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Age_35_Threshold:
  # u del umbral: «edad igual o inferior a 35 años» incluye los 35 cumplidos. 500,00.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Age_36_Above_Threshold:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Age_36_Above_Threshold:
  # u + 1: con 36 años ya no es «de edad igual o inferior a 35» -> 0,00 aunque todo lo
  # demás se cumpla.
  definition result.taxpayer_age equals 36
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

### 4.2 Frontera del 5 %: el primer céntimo de deducción

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Amount_Zero:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Amount_Zero:
  # Suelo del importe: cantidades satisfechas $0,00. 0,00 x 0,05 = 0,00 -> $0.00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Amount_One_Cent:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Amount_One_Cent:
  # Importe positivo mínimo en `money`: 0,01 x 0,05 = 0,0005, que no llega al medio
  # céntimo -> $0.00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $0.01
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_First_Cent_Below:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_First_Cent_Below:
  # u - 0,01 del primer céntimo de deducción, con el 5 % del texto: u = 0,10 porque
  # 0,005 / 0,05 = 0,10 y el importe menor en céntimos es 0,09.
  # 0,09 x 0,05 = 0,0045 -> $0.00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $0.09
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_First_Cent_Exact:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_First_Cent_Exact:
  # u del primer céntimo: 0,10 x 0,05 = 0,005 exacto, mitad al alza (ADR 003 §3.d.1) ->
  # $0.01. Un módulo que truncara daría $0.00 y perdería la deducción mínima.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $0.10
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_First_Cent_Above:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_First_Cent_Above:
  # u + 0,01: 0,11 x 0,05 = 0,0055 -> $0.01.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $0.11
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Amount_One_Thousand:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Amount_One_Thousand:
  # Caso de control del 5 %: 1.000,00 x 0,05 = 50,00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $50.00
```

### 4.3 Un solo redondeo y coeficiente en `[0, 1]`

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Single_Rounding_Coefficient_Half:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Single_Rounding_Coefficient_Half:
  # ADR 003 §3.d.1: la cadena va en decimal y se convierte una sola vez.
  # 1.234,56 x 0,05 = 61,7280; 61,7280 x 0,5 = 30,8640 -> $30.86.
  # Encadenar dos redondeos de money daría 61,73 x 0,5 = 30,865 -> $30.87.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $30.86
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Coefficient_Half:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Coefficient_Half:
  # El coeficiente del 4.Cinco multiplica el importe de la deducción (ADR 005 §12):
  # 10.000,00 x 0,05 = 500,00; 500,00 x 0,5 = 250,00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Coefficient_One_Legal_Maximum:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Coefficient_One_Legal_Maximum:
  # u del coeficiente del 4.Cinco.1.a): 100 x (1 - (27.000 - 27.000) / 3.000) = 100 % = 1, que es
  # también el coeficiente de toda base liquidable inferior a 27.000. Es el tope del dominio legal
  # de la fracción, y con él la deducción es el 5 % íntegro del 4.Uno.k):
  # 1.234,56 x 0,05 = 61,7280; x 1 = 61,7280 -> $61.73. Un coeficiente mayor que 1 no es un
  # supuesto de la ley —la fórmula del 4.Cinco.1.a) solo produce fracciones de 0 a 1— y el scope
  # no lo corrige (ADR 003 §4.4), así que no hay cifra que deducir del BOE para él.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $61.73
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Coefficient_Negative_Floor:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Coefficient_Negative_Floor:
  # Coeficiente negativo: acotado en 0 por abajo (ADR 003 §3.e.2) y la deducción es una
  # minoración que nunca es negativa (ADR 003 §4.1). 500,00 x (-0,5) = -250,00 -> $0.00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Coefficient_Zero:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Coefficient_Zero:
  # Suelo del escalón de minoración: coeficiente 0 (base liquidable en el umbral del
  # 4.Cinco y sin exceso) -> 500,00 x 0 = $0.00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

### 4.4 Requisitos resueltos: límite de base liquidable y patrimonio

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Age_And_Coefficient_Combined:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Age_And_Coefficient_Combined:
  # Un solo redondeo también con la frontera de edad en su valor exacto y un coeficiente
  # de reparto: 35 años, 1.234,56 x 0,05 = 61,7280; x 0,75 = 46,2960 -> $46.30.
  definition result.taxpayer_age equals 35
  definition result.acquisition_amount_excluding_interest equals $1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.75
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $46.30
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Income_Limit_Not_Met:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Income_Limit_Not_Met:
  # «La suma de la base liquidable general y de la base liquidable del ahorro ... no deberá
  # ser superior a los límites establecidos en el párrafo primero del apartado cuatro»:
  # incumplido el límite no hay deducción -> $0.00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Wealth_Increase_Not_Covered:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Wealth_Increase_Not_Covered:
  # 4.Dos: «requerirá que el importe comprobado del patrimonio ... exceda ... en, al menos,
  # la cuantía de las inversiones realizadas». Sin ese incremento la letra k) no se aplica
  # -> $0.00.
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals false
  assertion result.young_first_home_deduction = $0.00
```

### 4.5 Importe negativo (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_K_Amount_Negative:
  output result scope Valencia_home_acquisition_deductions.ValenciaYoungFirstHomeDeduction
scope Test_Oracle_Valencia_W2CV10_K_Amount_Negative:
  # negative_money: cantidades satisfechas negativas, dato fuera de dominio del llamador
  # (ADR 003 §4.4). -1.000,00 x 0,05 = -50,00 y la deducción se acota en $0.00
  # (ADR 003 §4.1, regla de las deducciones).
  definition result.taxpayer_age equals 30
  definition result.acquisition_amount_excluding_interest equals -$1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.young_first_home_deduction = $0.00
```

## 5. Escenarios — ValenciaDisabledHomeAcquisitionDeduction (art. 4.Uno.l)

### 5.1 Frontera del 65 % y del 33 %

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_AtLeast65:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_AtLeast65:
  # u del umbral «grado de discapacidad igual o superior al 65 %»: `AtLeast65` lo cumple.
  # 10.000,00 x 0,05 x 1 = 500,00.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_None_Grade:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_None_Grade:
  # Por debajo del 33 % no hay grado reconocido: la letra l) no se aplica -> $0.00, aunque
  # la cantidad y los demás requisitos sean los del caso anterior.
  definition result.disability_level equals None
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Between33And65_Threshold:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Between33And65_Threshold:
  # u del umbral «33 %» de la letra l): la segunda rama pide «un grado de discapacidad
  # intelectual o mental reconocido de manera permanente igual o superior al 33 %», y con el
  # grado en su valor exacto —33 %, no más— el precepto concede el 5 %:
  # 10.000,00 x 0,05 = 500,00; x 1,0 = 500,00.
  # De los tres hechos que exige esa rama (cuantía del grado, naturaleza intelectual o mental
  # y permanencia), la interfaz congelada solo recibe el tramo: los otros dos son hechos del
  # contribuyente y por tanto precondición del llamador, que pasa `Between33And65` cuando
  # constan (ADR 003 §4.4: las precondiciones se documentan, no se enmascaran). Afirmar $0.00
  # para este tramo obligaría al scope a inventar que el grado no es intelectual ni permanente,
  # que es justo lo que §4.4 prohíbe. `None` (abajo) y `AtLeast65` (arriba) cierran las tres
  # fronteras del umbral.
  # Lo que la interfaz no puede probar es la exclusión: un grado del 33 % meramente físico
  # cobra la deducción igual, y el recongelado con el booleano de la naturaleza del grado que
  # ADR 005 §19 hizo en la letra h) no llegó a este ticket (§7.1, duda `needs_adr: true`).
  definition result.disability_level equals Between33And65
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $500.00
```

### 5.2 Frontera del 5 %: el primer céntimo de deducción

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Amount_Zero:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Amount_Zero:
  # Suelo del importe: 0,00 x 0,05 = 0,00 -> $0.00.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_First_Cent_Below:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_First_Cent_Below:
  # u - 0,01 del primer céntimo de deducción: 0,09 x 0,05 = 0,0045 -> $0.00.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $0.09
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_First_Cent_Exact:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_First_Cent_Exact:
  # u del primer céntimo: 0,10 x 0,05 = 0,005, mitad al alza -> $0.01.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $0.10
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_First_Cent_Above:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_First_Cent_Above:
  # u + 0,01: 0,11 x 0,05 = 0,0055 -> $0.01.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $0.11
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.01
```

### 5.3 Un solo redondeo, coeficiente y requisitos resueltos

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Single_Rounding_Coefficient_Half:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Single_Rounding_Coefficient_Half:
  # Un solo redondeo (ADR 003 §3.d.1): 1.234,56 x 0,05 = 61,7280; x 0,5 = 30,8640 -> $30.86.
  # El encadenado daría 61,73 x 0,5 = 30,865 -> $30.87.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $30.86
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Coefficient_One_Legal_Maximum:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Coefficient_One_Legal_Maximum:
  # Tope del dominio legal del coeficiente del 4.Cinco.1.a) (100 % = 1, base liquidable inferior
  # a 27.000): 1.234,56 x 0,05 = 61,7280; x 1 = 61,7280 -> $61.73. Un coeficiente mayor que 1 no
  # es un supuesto de la ley y el scope no lo corrige (ADR 003 §4.4).
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $1,234.56
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $61.73
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Coefficient_Negative_Floor:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Coefficient_Negative_Floor:
  # Coeficiente acotado en 0 por abajo (ADR 003 §3.e.2) y suelo de la deducción
  # (ADR 003 §4.1): 500,00 x (-0,5) = -250,00 -> $0.00.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Coefficient_Zero:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Coefficient_Zero:
  # Suelo del escalón de minoración: 500,00 x 0 = $0.00.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Income_Limit_Not_Met:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Income_Limit_Not_Met:
  # Segundo párrafo de la letra l): sobrepasado el límite del 4.Cuatro no hay deducción.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Wealth_Increase_Not_Covered:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Wealth_Increase_Not_Covered:
  # 4.Dos: sin el incremento de patrimonio que cubre la inversión, la letra l) no se
  # aplica -> $0.00.
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals $10,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals false
  assertion result.disabled_home_acquisition_deduction = $0.00
```

### 5.4 Importe negativo (clase `negative_money`)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_L_Amount_Negative:
  output result scope Valencia_home_acquisition_deductions.ValenciaDisabledHomeAcquisitionDeduction
scope Test_Oracle_Valencia_W2CV10_L_Amount_Negative:
  # negative_money: -2.000,00 x 0,05 = -100,00 -> suelo $0.00 (ADR 003 §4.1).
  definition result.disability_level equals AtLeast65
  definition result.acquisition_amount_excluding_interest equals -$2,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.wealth_increase_covers_investment equals true
  assertion result.disabled_home_acquisition_deduction = $0.00
```

## 6. Escenarios — ValenciaPublicAidHomeDeduction (art. 4.Uno.m)

### 6.1 La cuantía fija de 112 euros y su prorrateo por ejercicios

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112:
  # Fuera del ámbito de la rehabilitación edificatoria y regeneración urbana la cantidad que
  # procede es la del primer guion: «112 euros por cada contribuyente». Un solo ejercicio de
  # imputación: 112 / 1 = 112,00. El tipo medio ni se consulta (va `Absent`).
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Aid_111_99:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Aid_111_99:
  # u - 0,01 de la cuantía fija: los 112 euros no dependen de la cuantía de la ayuda (el
  # texto dice «112 euros por cada contribuyente», no un porcentaje), así que con 111,99 de
  # ayuda la deducción sigue siendo 112,00.
  definition result.public_aid_amount equals $111.99
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Aid_112_00:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Aid_112_00:
  # u de la cuantía fija: ayuda de 112,00 -> deducción 112,00 (coinciden, y el caso fija que
  # el importe es legal y no un tope sobre la ayuda).
  definition result.public_aid_amount equals $112.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Aid_112_01:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Aid_112_01:
  # u + 0,01: con 112,01 de ayuda la deducción no se eleva -> 112,00.
  definition result.public_aid_amount equals $112.01
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Two_Years:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Two_Years:
  # Prorrateo literal del primer guion: «el importe de la deducción se prorrateará entre los
  # ejercicios en que se produzca tal imputación». Dos ejercicios: 112 / 2 = 56,00.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 2
  assertion result.public_aid_home_deduction = $56.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Three_Years:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Three_Years:
  # Tres ejercicios de imputación: 112 / 3 = 37,3333... -> $37.33 (una sola conversión a
  # money, ADR 003 §3.d.2).
  definition result.public_aid_amount equals $900.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 3
  assertion result.public_aid_home_deduction = $37.33
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Zero_Years_Guard:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Zero_Years_Guard:
  # zero_divisor: cero ejercicios de imputación. La precondición congelada es >= 1, así que
  # el 0 es un dato fuera de dominio del llamador (ADR 003 §4.4) y el divisor se blinda con
  # Integer.max of (n, 1): el reparto es el de un ejercicio -> 112 / 1 = 112,00.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 0
  assertion result.public_aid_home_deduction = $112.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Ignores_Rate:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Fixed_112_Ignores_Rate:
  # La elección entre las dos cantidades la decide el hecho del ámbito urbano
  # (`urban_rehabilitation_area_aid`), no la disponibilidad del tipo: fuera de ese ámbito y
  # con tipo medio presente, la deducción sigue siendo 112,00 y no 0,20 x 1.000,00 = 200,00.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals false
  definition result.regional_general_average_tax_rate equals Present content 0.2
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $112.00
```

### 6.2 La rama del tipo medio de gravamen general autonómico

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Rate_Twenty_Percent:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Rate_Twenty_Percent:
  # Dentro del ámbito urbano: «La cantidad que resulte de aplicar el tipo medio de gravamen
  # general autonómico sobre la cuantía de la ayuda pública». El tipo es una fracción en
  # [0, 1] (ADR 003 §3.e.2): 0,20 x 1.000,00 = 200,00 (no 0,20 % -> 2,00).
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.2
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Rate_Ten_And_Half:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Rate_Ten_And_Half:
  # Tipo del 10,50 % con dos decimales de porcentaje: 0,1050 x 1.234,56 = 129,6288 ->
  # $129.63 (un solo redondeo, mitad al alza).
  definition result.public_aid_amount equals $1,234.56
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.1050
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $129.63
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Aid_Zero:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Aid_Zero:
  # Suelo del importe en la rama del tipo: 0,20 x 0,00 = 0,00 -> $0.00.
  definition result.public_aid_amount equals $0.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.2
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Aid_One_Cent:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Aid_One_Cent:
  # Importe positivo mínimo: 0,20 x 0,01 = 0,002 -> $0.00, porque no llega al medio céntimo.
  definition result.public_aid_amount equals $0.01
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.2
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Rate_Zero:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Rate_Zero:
  # Tipo cero (base liquidable general entera cubierta por el mínimo): 0,0000 x 1.000,00 =
  # 0,00 -> $0.00. Es distinto de `Absent`: aquí hay tipo y vale cero.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.0
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Rate_Absent:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Rate_Absent:
  # Tipo `Absent`: sin base liquidable general no hay tipo medio que aplicar (ADR 003
  # §3.e.4, divergencia D-5) y la rama del tipo no produce cantidad -> $0.00. Es el único
  # resultado compatible con el suelo de ADR 003 §4.1.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Absent
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Rate_One_Legal_Maximum:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Rate_One_Legal_Maximum:
  # Tope del dominio legal del tipo medio: la fracción 1 (100 %) aplica la ayuda entera,
  # 1,0 x 100,00 = 100,00 -> $100.00. Un tipo mayor que 1 no es un tipo medio de gravamen posible
  # (ADR 003 §3.e.2: la fracción vive en [0, 1]) y el scope no lo corrige (ADR 003 §4.4), de modo
  # que para él no hay cifra que deducir del BOE.
  definition result.public_aid_amount equals $100.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 1.0
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Rate_Prorate_Four_Years:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Rate_Prorate_Four_Years:
  # Prorrateo en la rama del tipo: la spec congelada da un único `imputation_years` al scope
  # y un intermedio en `decimal` (`deductible_aid_amount`), y su nota de redondeo pide el
  # reparto en esa misma cadena (ADR 003 §3.d.2): 0,20 x 1.000,00 / 4 = 50,00.
  # El texto literal coloca la frase del prorrateo dentro del primer guion (los 112 euros),
  # así que la lectura estrictamente literal daría 200,00; duda abierta del cierre (§7.2).
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.2
  definition result.imputation_years equals 4
  assertion result.public_aid_home_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Rate_Zero_Years_Guard:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Rate_Zero_Years_Guard:
  # zero_divisor también en la rama del tipo: con 0 ejercicios el divisor blindado
  # Integer.max of (n, 1) deja 0,20 x 1.000,00 / 1 = 200,00.
  definition result.public_aid_amount equals $1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.2
  definition result.imputation_years equals 0
  assertion result.public_aid_home_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV10_M_Aid_Negative:
  output result scope Valencia_home_acquisition_deductions.ValenciaPublicAidHomeDeduction
scope Test_Oracle_Valencia_W2CV10_M_Aid_Negative:
  # negative_money: 0,20 x (-1.000,00) = -200,00 -> suelo $0.00 (ADR 003 §4.1).
  definition result.public_aid_amount equals -$1,000.00
  definition result.urban_rehabilitation_area_aid equals true
  definition result.regional_general_average_tax_rate equals Present content 0.2
  definition result.imputation_years equals 1
  assertion result.public_aid_home_deduction = $0.00
```

## 7. Lo que este fichero no puede probar y lo que se escala

1. **La exclusión del grado físico del 33 % de la letra l) no es expresable con la interfaz
   congelada** (duda de severidad alta). El texto solo admite, entre el 33 % y el 65 %, «un grado
   de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %»,
   y `Fiscal_types.DisabilityLevel` lleva la cuantía del grado pero no su naturaleza ni su
   permanencia. ADR 005 §19 cerró el mismo defecto en la letra h) recongelando su *scope* con
   `permanent_intellectual_or_mental_disability`; aquí no se recongeló. El caso
   `L_Between33And65_Threshold` fija lo que sí es deducible del BOE con el tramo acreditado
   ($500.00, convención 9) y deja sin poder probarse la exclusión: un grado del 33 % meramente
   físico cobra la deducción igual, y ningún test de este fichero puede detectarlo mientras el
   Planner no añada el booleano.
2. **El 4.Dos no tiene entrada en `ValenciaPublicAidHomeDeduction`** (duda de severidad alta). El
   apartado Dos enumera «las letras j, k, l, m y o» como sujetas al requisito de incremento del
   patrimonio comprobado, pero la interfaz congelada solo recibe
   `wealth_increase_covers_investment` en k) y en l). El `scope` de m) no puede, por tanto,
   negar la deducción cuando el patrimonio no cubre la inversión, y este fichero no lo prueba.
3. **El prorrateo del segundo guion de m)** (duda de severidad media): la frase «el importe de la
   deducción se prorrateará entre los ejercicios en que se produzca tal imputación» está dentro del
   guion de los 112 euros. El caso `M_Rate_Prorate_Four_Years` fija la lectura de la spec (un solo
   `imputation_years` y una única cadena en `decimal`); la lectura estrictamente literal, que no
   prorratea la rama del tipo medio, no se prueba.
4. **La ayuda pública de importe cero en la rama de 112 euros** no se prueba: el texto exige que el
   contribuyente «haya efectivamente destinado ... cantidades procedentes de una subvención» y la
   interfaz no tiene el booleano que lo declare, así que ni `$112.00` ni `$0.00` se deducen solo del
   importe. Los casos de frontera de la cuantía fija usan una ayuda positiva.
5. **Los hechos que la letra remite al llamador** —que la vivienda sea la habitual y que la
   adquisición sea la primera (k), o que la subvención la conceda la Generalitat con cargo a su
   presupuesto o al del Estado (m)— no tienen entrada en la spec congelada (ADR 003 §4.2). Se
   documentan en el cierre JSON, no se prueban aquí. La incompatibilidad de m) con k) y l) tampoco
   es de este `scope`: la declara el fragmento del backlog en `incompatibilities`.
6. **La escala del art. 2** no se transcribe aquí: el tipo medio llega resuelto de
   `Valencia_scale` (`W2-CV-01`). Lo que se prueba es que se aplica como fracción, sin dividir por
   100 ni volver a redondear.
7. **Un coeficiente del 4.Cinco mayor que 1 y un tipo medio mayor que 1 no se prueban** porque no
   son supuestos de la ley —la fórmula del 4.Cinco.1.a) solo produce fracciones de 0 a 1 y un tipo
   medio de gravamen no supera el 100 %— y ADR 003 §4.4 manda no enmascarar los datos fuera de
   dominio: el *scope* no los corrige ni inventa un resultado. El fichero prueba el tope del dominio
   legal (`1.0` en los tres casos: `…_Coefficient_One_Legal_Maximum` en k) y l) y
   `M_Rate_One_Legal_Maximum`) y el suelo del producto negativo (§4.1), que sí tienen cifra
   deducible. Si alguien espera un recorte del dato por encima de 1, es una regla que no está en el
   BOE ni en los ADR y tendría que venir de un ADR nuevo.
