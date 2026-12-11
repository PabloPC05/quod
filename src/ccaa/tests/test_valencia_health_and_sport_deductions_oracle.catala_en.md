> Using Valencia_health_and_sport_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CV-22 Deducciones por gastos sanitarios y por deporte y actividades saludables (art. 4.Uno.ac, 4.Uno.ad)

Oracle ciego del ticket `W2-CV-22` (art. 4.Uno, letras ac y ad, de la Ley 13/1997 de la
Comunitat Valenciana). Todos los valores esperados de este fichero están **deducidos a mano del
texto legal y de la spec congelada**, con la aritmética escrita junto a cada caso; ninguno procede
de una ejecución del módulo (`AGENTS.md` §5.2). El módulo se entrega en paralelo, así que la
puerta de este fichero es `clerk typecheck` —que prueba que los casos encajan con la
`catala-metadata` congelada— y el cruce contra la implementación lo hace la auditoría *streaming*.
Si un caso falla, el hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON:
**no se ajusta el caso**.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202,
commit `fe91e63d31181f172770bac1a8323c7060837d8b`), líneas 680-712 (letra ac) y 714-744 (letra
ad). Spec congelada en `docs/wave2_backlog/comunitat_valenciana.json`, huella
`2565d3abade482584c94ed39a2c12e4e63b448a75dce538d7ce473290e4b6eab`.

## Convenciones que fijan los valores esperados

- **Suelo en `$0` por sumando y en el total** (ADR 003 §4.1): un gasto negativo no resta de los
  demás conceptos, cada uno se acota en `$0` y la deducción nunca es negativa.
- **Redondeo único** (`rounding_notes` de la spec y ADR 003 §3.d): los cinco conceptos de la
  letra ac) se calculan por separado en `decimal`, se suman en `decimal` y se convierten a `money`
  una sola vez. Se eligen gastos múltiplos de diez para que el 30 % tenga céntimos exactos y el
  único redondeo sea el del total, ya exacto.
- **Minoración por renta (art. 4.Uno.ac)/ad), requisito a))** (ADR 005 §12): el coeficiente
  multiplica el importe en las cuantías fijas y el límite en los porcentajes con tope. Los casos
  con coeficiente menor que 1 eligen gastos tan altos que **todos los topes están agotados**, de
  modo que el resultado es el mismo con cualquier orden de operaciones (`suma de topes × coef`):
  así el caso aísla el coeficiente sin depender de la lectura fina del orden.
- **Prorrateo entre declarantes** (letras ac y ad): «la base de la deducción se prorrateará entre
  ellos por partes iguales» se lee al pie de la letra: se reparte **la base**, no el importe ya
  calculado, y cada declarante aplica después su porcentaje y su propio límite («El límite de
  deducción se establecerá por contribuyente»), minorado por el coeficiente del art. 4.Cinco
  (ADR 005 §12). Casos 18, 19 y 46 a 48. La división se blinda con `Integer.max(n, 1)` (ADR 003
  §3.e.4). La nota de redondeo de la spec congelada invierte este orden («el porcentaje y el tope
  de 150 euros se aplican antes de la minoración del art. 4.Cinco y del prorrateo»); este fichero
  sigue el texto legal y la divergencia queda abierta en el cierre JSON con `needs_adr`.
- **Edad** (ADR 002): «mayor de sesenta y cinco años» y «mayor de setenta y cinco años» se leen
  como `taxpayer_age >= 65` y `>= 75`.
- **Discapacidad** (ADR 002 y enum `Fiscal_types.DisabilityLevel`): «igual o superior al 33 %» es
  `Between33And65` o `AtLeast65`; «igual o superior al 65 %» es `AtLeast65`. No hay un «32,99 %»
  que probar: la frontera del 33 % y la del 65 % son los dos escalones del enumerado.
- **Precedencia de los tramos de la letra ad)**: primero se comprueba el tramo del 100 % (75 años
  o discapacidad del 65 %), después el del 50 % (65 años o discapacidad del 33 %) y, si no, el
  30 %. Una persona de 76 años con discapacidad del 33 % cae en el 100 %, no en el 50 %.

## 1. Letra ac) — fronteras del tope fijo de 100 euros (números 1 y 2, sin familia numerosa)

El texto: «hasta 100 euros» para enfermedades crónicas de alta complejidad o raras (número 1) y
para daño cerebral adquirido o alzhéimer (número 2). El tope es una cuantía fija: la deducción es
el gasto, acotado en 100,00.

### 01. Base cero

Los cinco gastos en `$0.00` y el resto de entradas en su valor neutro. Deducción `$0.00`. Es la
frontera inferior de `$0` (no se prueba un importe negativo como «base»: la clase
`negative_money` se cubre aparte, en §5).

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Cero:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Cero:
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

### 02. Un céntimo

Sólo gasto crónico de `$0.01` (bajo el tope de 100,00): deducción `$0.01`. Segundo punto de la
frontera de `$0`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Un_Centimo:
  definition result.chronic_or_rare_disease_expense equals $0.01
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.01
```

### 03. Crónica un céntimo por debajo de 100,00

Gasto `$99.99` bajo el tope de 100,00: deducción `$99.99` (`u - $0.01`).

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Cronica_Bajo_Cien:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Cronica_Bajo_Cien:
  definition result.chronic_or_rare_disease_expense equals $99.99
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $99.99
```

### 04. Crónica en el tope exacto de 100,00

Gasto `$100.00`: deducción `$100.00` (`u`).

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Cronica_Cien:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Cronica_Cien:
  definition result.chronic_or_rare_disease_expense equals $100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $100.00
```

### 05. Crónica un céntimo por encima de 100,00

Gasto `$100.01`: el tope deja la deducción en `$100.00` (`u + $0.01`).

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Cronica_Sobre_Cien:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Cronica_Sobre_Cien:
  definition result.chronic_or_rare_disease_expense equals $100.01
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $100.00
```

## 2. Letra ac) — fronteras del tope de 150 euros en familia numerosa o monoparental

«En el supuesto de que se trate de una familia numerosa o monoparental, la deducción será de hasta
150 euros» (números 1 y 2). La familia no altera los porcentajes de los números 3 a 5.

### 06. Familia numerosa un céntimo por debajo de 150,00

Gasto crónico `$149.99` con `large_or_single_parent_family = true`: deducción `$149.99`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Cronica_Familia_Bajo_Ciento_Cincuenta:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Cronica_Familia_Bajo_Ciento_Cincuenta:
  definition result.chronic_or_rare_disease_expense equals $149.99
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $149.99
```

### 07. Familia numerosa en el tope exacto de 150,00

Gasto crónico `$150.00`: deducción `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Cronica_Familia_Ciento_Cincuenta:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Cronica_Familia_Ciento_Cincuenta:
  definition result.chronic_or_rare_disease_expense equals $150.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

### 08. Familia numerosa un céntimo por encima de 150,00

Gasto crónico `$150.01` con familia: el tope deja la deducción en `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Cronica_Familia_Sobre_Ciento_Cincuenta:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Cronica_Familia_Sobre_Ciento_Cincuenta:
  definition result.chronic_or_rare_disease_expense equals $150.01
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

### 09. Daño cerebral o alzhéimer un céntimo por encima de 100,00 (sin familia)

Número 2, gasto `$100.01` sin familia: tope de `$100.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Dano_Cerebral_Sobre_Cien:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Dano_Cerebral_Sobre_Cien:
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $100.01
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $100.00
```

### 10. Daño cerebral o alzhéimer un céntimo por encima de 150,00 (con familia)

Número 2, gasto `$150.01` con familia: tope de `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Dano_Cerebral_Familia_Sobre_Ciento_Cincuenta:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Dano_Cerebral_Familia_Sobre_Ciento_Cincuenta:
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $150.01
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

## 3. Letra ac) — porcentajes del 30 % y sus topes (números 3 a 5)

- Número 3, salud bucodental: 30 % con máximo 150,00.
- Número 4, salud mental: 30 % con máximo 150,00.
- Número 5, lentes graduadas y de contacto: 30 % con máximo 100,00.

### 11. Bucodental: el 30 % sin alcanzar el tope

Gasto `$200.00`: 0,30 × 200,00 = `$60.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Bucodental_Tipo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Bucodental_Tipo:
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $200.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $60.00
```

### 12. Bucodental: el tope de 150,00

Gasto `$500.01`: 0,30 × 500,01 = 150,003 > 150,00, deducción `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Bucodental_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Bucodental_Tope:
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $500.01
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

### 13. Salud mental: el tope de 150,00

Gasto `$500.01`: deducción `$150.00` (el tope no cambia por ser familia numerosa).

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Salud_Mental_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Salud_Mental_Tope:
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $500.01
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $150.00
```

### 14. Lentes graduadas y de contacto: el tope de 100,00

Gasto `$333.34`: 0,30 × 333,34 = 100,002 > 100,00, deducción `$100.00`. Sin familia, el gasto
en lentes también está topado en 100,00 (el 150 es sólo de los números 1 y 2).

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Lentes_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Lentes_Tope:
  definition result.chronic_or_rare_disease_expense equals $0.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $333.34
  definition result.large_or_single_parent_family equals true
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $100.00
```

## 4. Letra ac) — compatibilidad de los cinco conceptos, minoración y prorrateo

«Los anteriores conceptos serán compatibles entre sí» y «El límite de deducción se establecerá por
contribuyente».

### 15. Los cinco conceptos se suman

Crónica 100,00 (sin familia, tope) + daño cerebral 100,00 (sin familia, tope) + bucodental
0,30 × 200,00 = 60,00 + salud mental 0,30 × 200,00 = 60,00 + lentes 0,30 × 300,00 = 90,00.
Suma en `decimal`: 100 + 100 + 60 + 60 + 90 = `$410.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Compatibles:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Compatibles:
  definition result.chronic_or_rare_disease_expense equals $100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $100.00
  definition result.oral_health_expense equals $200.00
  definition result.mental_health_expense equals $200.00
  definition result.graduated_lenses_expense equals $300.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $410.00
```

### 16. Límite de renta no cumplido

Con `high_income_limit_met = false` (suma de bases superior a 60.000,00 individual o 78.000,00
conjunta) no hay deducción: `$0.00`, aunque los gastos sean altos.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Limite_Renta_No_Cumplido:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Limite_Renta_No_Cumplido:
  definition result.chronic_or_rare_disease_expense equals $1,000.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $1,000.00
  definition result.oral_health_expense equals $1,000.00
  definition result.mental_health_expense equals $1,000.00
  definition result.graduated_lenses_expense equals $1,000.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals false
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

### 17. Coeficiente de minoración 0,5 con todos los topes agotados

Gastos de 1.000,00 en los cinco conceptos: topes 100 + 100 + 150 + 150 + 100 = 600,00; la
minoración del art. 4.Cinco multiplica el límite: 600,00 × 0,5 = `$300.00`. Con todos los topes
agotados, el resultado es el mismo se aplique el coeficiente al tope de cada concepto o a la suma
(ADR 005 §12).

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Coeficiente_Medio:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Coeficiente_Medio:
  definition result.chronic_or_rare_disease_expense equals $1,000.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $1,000.00
  definition result.oral_health_expense equals $1,000.00
  definition result.mental_health_expense equals $1,000.00
  definition result.graduated_lenses_expense equals $1,000.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $300.00
```

### 18. Prorrateo entre dos declarantes

Mismos importes que el caso 15 con `taxpayers_sharing_deduction = 2`: se reparte la base de cada
concepto y cada declarante aplica su porcentaje y su tope sobre su mitad — crónica 100,00 ÷ 2 =
50,00 (tope de 100,00 sin agotar); daño cerebral 50,00; bucodental 0,30 × 100,00 = 30,00; salud
mental 30,00; lentes 0,30 × 150,00 = 45,00. Suma en `decimal`: 50 + 50 + 30 + 30 + 45 = `$205.00`.
Coincide con 410,00 ÷ 2 porque ningún tope se agota tras el reparto, pero lo que se reparte es la
base: sin prorrateo el caso daría 410,00 y repartiendo el importe ya topado, los mismos 205,00.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Prorrateo_Dos:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Prorrateo_Dos:
  definition result.chronic_or_rare_disease_expense equals $100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $100.00
  definition result.oral_health_expense equals $200.00
  definition result.mental_health_expense equals $200.00
  definition result.graduated_lenses_expense equals $300.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.health_expenses_deduction = $205.00
```

## 5. Clases de entrada de la letra ac): divisor cero e importes negativos

### 19. Divisor cero se blinda a uno

`taxpayers_sharing_deduction = 0` (precondición de la spec «>= 1»): la división se protege con
`Integer.max(n, 1)` y el reparto es como con un solo declarante. Crónica 100,00 (tope) ÷ 1 =
`$100.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Divisor_Cero:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Divisor_Cero:
  definition result.chronic_or_rare_disease_expense equals $100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $0.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.health_expenses_deduction = $100.00
```

### 20. Todos los gastos negativos

Cinco gastos de `-$100.00`: cada concepto se acota en `$0` (ADR 003 §4.1) y la deducción es
`$0.00`, nunca negativa.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Importe_Negativo:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Importe_Negativo:
  definition result.chronic_or_rare_disease_expense equals -$100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals -$100.00
  definition result.oral_health_expense equals -$100.00
  definition result.mental_health_expense equals -$100.00
  definition result.graduated_lenses_expense equals -$100.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

### 21. Negativo mezclado con positivo: el suelo es por sumando

Crónica `-$100.00` (se acota en 0, no resta) y bucodental 0,30 × 200,00 = 60,00: deducción
`$60.00`. Si se sumara antes de acotar, el resultado sería negativo y se perdería el gasto
positivo.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Negativo_Mezclado:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Negativo_Mezclado:
  definition result.chronic_or_rare_disease_expense equals -$100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $0.00
  definition result.oral_health_expense equals $200.00
  definition result.mental_health_expense equals $0.00
  definition result.graduated_lenses_expense equals $0.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $60.00
```

## 6. Fronteras de la minoración por renta (art. 4.Uno.ac) y ad), requisito a))

Estos cuatro escalones (54.000 / 60.000 en individual y 72.000 / 78.000 en conjunta) los calcula
`W2-CV-03` (`Valencia_deduction_limits`) y llegan aquí como `high_income_limit_met` y
`high_income_deduction_coefficient`. Los tests de esta sección fijan la **deducción** con el
coeficiente que corresponde a cada frontera; el coeficiente en sí lo cruza el Oracle de
`W2-CV-03`.

| Umbral | `u - $0.01` | `u` | `u + $0.01` | Lectura |
| --- | --- | --- | --- | --- |
| 54.000,00 individual (suelo de la minoración) | `$53,999.99` | `$54,000.00` | `$54,000.01` | por debajo y en el suelo el coeficiente es 1 |
| 60.000,00 individual (techo) | `$59,999.99` | `$60,000.00` | `$60,000.01` | en el techo el límite aún se cumple con coeficiente 0 |
| 72.000,00 conjunta (suelo) | `$71,999.99` | `$72,000.00` | `$72,000.01` | por debajo y en el suelo el coeficiente es 1 |
| 78.000,00 conjunta (techo) | `$77,999.99` | `$78,000.00` | `$78,000.01` | en el techo el límite aún se cumple con coeficiente 0 |

### 22. Coeficiente 1 en el suelo de 54.000,00

En `$54,000.00` la fórmula 100 × (1 − (54.000 − 54.000) / 6.000) da 100 %: coeficiente 1. Mismos
gastos que el caso 15 → `$410.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Coeficiente_Uno_Cincuenta_y_Cuatro_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Coeficiente_Uno_Cincuenta_y_Cuatro_Mil:
  definition result.chronic_or_rare_disease_expense equals $100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $100.00
  definition result.oral_health_expense equals $200.00
  definition result.mental_health_expense equals $200.00
  definition result.graduated_lenses_expense equals $300.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $410.00
```

### 23. Coeficiente 0 en el techo de 60.000,00 (límite aún cumplido)

En `$60,000.00` la suma «no es superior a 60.000», el límite se cumple (`high_income_limit_met =
true`), pero la fórmula da 100 × (1 − (60.000 − 54.000) / 6.000) = 0: deducción `$0.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Coeficiente_Cero_Sesenta_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Coeficiente_Cero_Sesenta_Mil:
  definition result.chronic_or_rare_disease_expense equals $1,000.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $1,000.00
  definition result.oral_health_expense equals $1,000.00
  definition result.mental_health_expense equals $1,000.00
  definition result.graduated_lenses_expense equals $1,000.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

### 24. Coeficiente 1 en el suelo de 72.000,00 en conjunta

En `$72,000.00` conjunta la fórmula da 100 %: mismos gastos que el caso 15 → `$410.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Coeficiente_Uno_Setenta_y_Dos_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Coeficiente_Uno_Setenta_y_Dos_Mil:
  definition result.chronic_or_rare_disease_expense equals $100.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $100.00
  definition result.oral_health_expense equals $200.00
  definition result.mental_health_expense equals $200.00
  definition result.graduated_lenses_expense equals $300.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $410.00
```

### 25. Coeficiente 0 en el techo de 78.000,00 en conjunta (límite aún cumplido)

En `$78,000.00` conjunta el límite se cumple con coeficiente 0: deducción `$0.00`.

```catala
#[test]
declaration scope Test_Valencia_Sanidad_Coeficiente_Cero_Setenta_y_Ocho_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaHealthExpensesDeduction

scope Test_Valencia_Sanidad_Coeficiente_Cero_Setenta_y_Ocho_Mil:
  definition result.chronic_or_rare_disease_expense equals $1,000.00
  definition result.acquired_brain_damage_or_alzheimer_expense equals $1,000.00
  definition result.oral_health_expense equals $1,000.00
  definition result.mental_health_expense equals $1,000.00
  definition result.graduated_lenses_expense equals $1,000.00
  definition result.large_or_single_parent_family equals false
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.health_expenses_deduction = $0.00
```

## 7. Letra ad) — fronteras de edad (65 y 75 años) y del porcentaje

«el 30 % con el límite de 150 euros»; con 65 años o discapacidad del 33 %, el 50 %; con 75 años o
discapacidad del 65 %, el 100 %; el límite de 150 euros no cambia en ningún tramo. El porcentaje
se aplica al gasto, se topa en 150,00 y después se minora y se prorratea.

### 26. Deporte: base cero

Gasto `$0.00`, 40 años, sin discapacidad: deducción `$0.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Cero:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Cero:
  definition result.sport_expenses_amount equals $0.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

### 27. Deporte: un céntimo al 100 %

Gasto `$0.01` con 80 años (100 %): deducción `$0.01`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Un_Centimo:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Un_Centimo:
  definition result.sport_expenses_amount equals $0.01
  definition result.taxpayer_age equals 80
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.01
```

### 28. Deporte: 64 años mantiene el 30 %

Gasto `$200.00`, 64 años, sin discapacidad: 0,30 × 200,00 = `$60.00` (`65 - 1`).

```catala
#[test]
declaration scope Test_Valencia_Deporte_Edad_Sesenta_y_Cuatro:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Edad_Sesenta_y_Cuatro:
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 64
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $60.00
```

### 29. Deporte: 65 años ya aplica el 50 %

Gasto `$200.00`, 65 años, sin discapacidad: 0,50 × 200,00 = `$100.00` (ADR 002: «mayor de 65»
es `>= 65`).

```catala
#[test]
declaration scope Test_Valencia_Deporte_Edad_Sesenta_y_Cinco:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Edad_Sesenta_y_Cinco:
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 65
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

### 30. Deporte: 66 años sigue en el 50 %

Gasto `$200.00`, 66 años: 0,50 × 200,00 = `$100.00` (`65 + 1`).

```catala
#[test]
declaration scope Test_Valencia_Deporte_Edad_Sesenta_y_Seis:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Edad_Sesenta_y_Seis:
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 66
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

### 31. Deporte: 74 años se queda en el 50 %

Gasto `$100.00`, 74 años: 0,50 × 100,00 = `$50.00` (`75 - 1`).

```catala
#[test]
declaration scope Test_Valencia_Deporte_Edad_Setenta_y_Cuatro:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Edad_Setenta_y_Cuatro:
  definition result.sport_expenses_amount equals $100.00
  definition result.taxpayer_age equals 74
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $50.00
```

### 32. Deporte: 75 años ya aplica el 100 %

Gasto `$100.00`, 75 años: 1,00 × 100,00 = `$100.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Edad_Setenta_y_Cinco:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Edad_Setenta_y_Cinco:
  definition result.sport_expenses_amount equals $100.00
  definition result.taxpayer_age equals 75
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

### 33. Deporte: 76 años sigue en el 100 %

Gasto `$100.00`, 76 años: `$100.00` (`75 + 1`).

```catala
#[test]
declaration scope Test_Valencia_Deporte_Edad_Setenta_y_Seis:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Edad_Setenta_y_Seis:
  definition result.sport_expenses_amount equals $100.00
  definition result.taxpayer_age equals 76
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

## 8. Letra ad) — fronteras del tope de 150,00 con el 100 %

Con 80 años el porcentaje es 100 %, así que el tope de 150,00 se prueba directamente sobre el
gasto.

### 34. Un céntimo por debajo de 150,00

Gasto `$149.99`, 80 años: deducción `$149.99`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Cien_Tope_Bajo:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Cien_Tope_Bajo:
  definition result.sport_expenses_amount equals $149.99
  definition result.taxpayer_age equals 80
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $149.99
```

### 35. Tope exacto de 150,00

Gasto `$150.00`, 80 años: deducción `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Cien_Tope_Exacto:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Cien_Tope_Exacto:
  definition result.sport_expenses_amount equals $150.00
  definition result.taxpayer_age equals 80
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

### 36. Un céntimo por encima de 150,00

Gasto `$150.01`, 80 años: el tope deja la deducción en `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Cien_Tope_Sobre:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Cien_Tope_Sobre:
  definition result.sport_expenses_amount equals $150.01
  definition result.taxpayer_age equals 80
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

### 37. Tope de 150,00 con el 50 %

Gasto `$400.00`, 70 años: 0,50 × 400,00 = 200,00 > 150,00, deducción `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Cincuenta_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Cincuenta_Tope:
  definition result.sport_expenses_amount equals $400.00
  definition result.taxpayer_age equals 70
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

### 38. Tope de 150,00 con el 30 %

Gasto `$600.00`, 40 años: 0,30 × 600,00 = 180,00 > 150,00, deducción `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Treinta_Tope:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Treinta_Tope:
  definition result.sport_expenses_amount equals $600.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $150.00
```

## 9. Letra ad) — fronteras de discapacidad (33 % y 65 %)

### 39. Discapacidad del 33 % ya aplica el 50 %

40 años, `Between33And65`, gasto `$200.00`: 0,50 × 200,00 = `$100.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Discapacidad_Treinta_y_Tres:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Discapacidad_Treinta_y_Tres:
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals Between33And65
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

### 40. Sin discapacidad se queda en el 30 %

40 años, `None`, gasto `$200.00`: 0,30 × 200,00 = `$60.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Sin_Discapacidad:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Sin_Discapacidad:
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $60.00
```

### 41. Discapacidad del 65 % aplica el 100 %

40 años, `AtLeast65`, gasto `$100.00`: 1,00 × 100,00 = `$100.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Discapacidad_Sesenta_y_Cinco:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Discapacidad_Sesenta_y_Cinco:
  definition result.sport_expenses_amount equals $100.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals AtLeast65
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

### 42. Precedencia: 76 años con discapacidad del 33 % cae en el 100 %

El tramo de 75 años (100 %) prevalece sobre el del 33 % (50 %). Gasto `$100.00`: `$100.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Precedencia_Edad:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Precedencia_Edad:
  definition result.sport_expenses_amount equals $100.00
  definition result.taxpayer_age equals 76
  definition result.disability_level equals Between33And65
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

### 43. Precedencia: 66 años con discapacidad del 65 % cae en el 100 %

El tramo de la discapacidad del 65 % (100 %) prevalece sobre el de 65 años (50 %). Gasto
`$100.00`: `$100.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Precedencia_Discapacidad:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Precedencia_Discapacidad:
  definition result.sport_expenses_amount equals $100.00
  definition result.taxpayer_age equals 66
  definition result.disability_level equals AtLeast65
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $100.00
```

## 10. Letra ad) — minoración, prorrateo y clases de entrada

### 44. Coeficiente 0,5 con el tope agotado (30 %)

Gasto `$1,000.00`, 40 años: 0,30 × 1.000,00 = 300,00, se topa en 150,00 y se minora 0,5:
150,00 × 0,5 = `$75.00`. Al estar agotado el tope, el resultado coincide tanto si la minoración
multiplica el tope como si se aplica al importe ya topado.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Coeficiente_Medio:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Coeficiente_Medio:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $75.00
```

### 45. Coeficiente 0,5 con el tope agotado (100 %)

Gasto `$1,000.00`, 80 años: 1,00 × 1.000,00 = 1.000,00, tope 150,00, minoración 0,5:
`$75.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Coeficiente_Medio_Cien:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Coeficiente_Medio_Cien:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 80
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $75.00
```

### 46. Prorrateo: se reparte la base, no el tope

Gasto `$1,000.00`, 40 años, coeficiente 1, dos declarantes: la base se reparte (1.000,00 ÷ 2 =
500,00) y cada declarante aplica el 30 % a su parte (0,30 × 500,00 = 150,00), que cabe justo en el
tope de 150,00 → `$150.00`. Repartir el importe ya topado (min(300,00; 150,00) ÷ 2 = 75,00) daría
la mitad del límite a cada uno, contra «el límite de deducción se establecerá por contribuyente».

```catala
#[test]
declaration scope Test_Valencia_Deporte_Prorrateo_Dos:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Prorrateo_Dos:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $150.00
```

### 47. Prorrateo con coeficiente 0,5

Gasto `$1,000.00`, 40 años, coeficiente 0,5, dos declarantes: base 1.000,00 ÷ 2 = 500,00;
0,30 × 500,00 = 150,00; tope minorado 150,00 × 0,5 = 75,00 → `$75.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Prorrateo_Coeficiente:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Prorrateo_Coeficiente:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $75.00
```

### 48. Prorrateo con el tope sin agotar

Gasto `$800.00`, 40 años, coeficiente 1, dos declarantes: base 800,00 ÷ 2 = 400,00; 0,30 × 400,00 =
120,00, por debajo del tope de 150,00 → `$120.00`. Es el único caso que separa las tres lecturas
posibles del prorrateo: repartir la base da 120,00; repartir el importe ya topado da
min(0,30 × 800,00; 150,00) ÷ 2 = 75,00; y no prorratear da 150,00. Los casos 46 y 47 no bastan,
porque en ellos el tope se agota antes y después del reparto a la vez.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Prorrateo_Tope_Sin_Agotar:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Prorrateo_Tope_Sin_Agotar:
  definition result.sport_expenses_amount equals $800.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.sport_deduction = $120.00
```

### 49. Divisor cero se blinda a uno

Gasto `$1,000.00`, 40 años, coeficiente 1, `taxpayers_sharing_deduction = 0`: reparto como con
un declarante → `$150.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Divisor_Cero:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Divisor_Cero:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.sport_deduction = $150.00
```

### 50. Importe negativo

Gasto `-$500.00`, 40 años: el porcentaje da negativo y la deducción se acota en `$0.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Importe_Negativo:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Importe_Negativo:
  definition result.sport_expenses_amount equals -$500.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

### 51. Límite de renta no cumplido

`high_income_limit_met = false`: `$0.00` aunque el gasto sea alto.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Limite_Renta_No_Cumplido:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Limite_Renta_No_Cumplido:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 80
  definition result.disability_level equals None
  definition result.high_income_limit_met equals false
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

## 11. Letra ad) — fronteras de la minoración por renta

### 52. Coeficiente 1 en el suelo de 54.000,00

Gasto `$200.00`, 40 años, coeficiente 1: 0,30 × 200,00 = `$60.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Coeficiente_Uno_Cincuenta_y_Cuatro_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Coeficiente_Uno_Cincuenta_y_Cuatro_Mil:
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $60.00
```

### 53. Coeficiente 0 en el techo de 60.000,00 (límite aún cumplido)

Gasto `$1,000.00`, 40 años, coeficiente 0: `$0.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Coeficiente_Cero_Sesenta_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Coeficiente_Cero_Sesenta_Mil:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

### 54. Coeficiente 1 en el suelo de 72.000,00 en conjunta

Gasto `$200.00`, 40 años, coeficiente 1: `$60.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Coeficiente_Uno_Setenta_y_Dos_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Coeficiente_Uno_Setenta_y_Dos_Mil:
  definition result.sport_expenses_amount equals $200.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $60.00
```

### 55. Coeficiente 0 en el techo de 78.000,00 en conjunta (límite aún cumplido)

Gasto `$1,000.00`, 40 años, coeficiente 0: `$0.00`.

```catala
#[test]
declaration scope Test_Valencia_Deporte_Coeficiente_Cero_Setenta_y_Ocho_Mil:
  output result scope Valencia_health_and_sport_deductions.ValenciaSportDeduction

scope Test_Valencia_Deporte_Coeficiente_Cero_Setenta_y_Ocho_Mil:
  definition result.sport_expenses_amount equals $1,000.00
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.high_income_limit_met equals true
  definition result.high_income_deduction_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.sport_deduction = $0.00
```

## 12. Resumen de cobertura

| Frontera del backlog | Casos | Cálculo |
| --- | --- | --- |
| `$100.00` (tope fijo crónica/daño cerebral) | 03 / 04 / 05, 09 | `99,99` · `100,00` · `100,01 → 100,00` |
| `$150.00` (tope familia crónica/daño cerebral) | 06 / 07 / 08, 10 | `149,99` · `150,00` · `150,01 → 150,00` |
| `$150.00` (tope porcentajes ac y ad) | 12, 13, 37, 38 | 30 % y 50 % topados en 150,00 |
| `$100.00` (tope lentes) | 14 | 30 % topado en 100,00 |
| `$54,000.00` | 22, 52 | coeficiente 1 → deducción íntegra |
| `$60,000.00` | 23, 53 | límite cumplido, coeficiente 0 → `$0.00` |
| `$72,000.00` (conjunta) | 24, 54 | coeficiente 1 → deducción íntegra |
| `$78,000.00` (conjunta) | 25, 55 | límite cumplido, coeficiente 0 → `$0.00` |
| `65 años` | 28 / 29 / 30 | 64 → 30 %, 65 → 50 %, 66 → 50 % |
| `75 años` | 31 / 32 / 33 | 74 → 50 %, 75 → 100 %, 76 → 100 % |
| `33 %` (discapacidad) | 39 / 40 | `Between33And65` → 50 %, `None` → 30 % |
| `65 %` (discapacidad) | 41 / 43 | `AtLeast65` → 100 %, prevalece sobre el 50 % |
| `30 %` | 11, 28, 40 | 0,30 × gasto |
| `50 %` | 29, 31, 37, 39 | 0,50 × gasto |
| `100 %` | 32, 34 / 35 / 36, 41 | 1,00 × gasto |

Clases de entrada declaradas (`negative_money`, `zero_divisor`): casos 19, 20 y 21 (sanidad) y
49, 50 (deporte), con importes negativos literales (`-$100.00`, `-$500.00`) y un divisor
`taxpayers_sharing_deduction = 0`.
