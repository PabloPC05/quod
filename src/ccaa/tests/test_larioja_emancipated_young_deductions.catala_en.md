> Using LaRioja_emancipated_young_deductions

# Tests (Coder) — W2-LR-09 Deducciones por acceso a Internet y por suministro de luz y gas de los jóvenes emancipados (art. 32.9 y 32.10)

Umbrales del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`:

- **36 años** del último párrafo de los dos apartados («no haya cumplido los 36 años de edad a la
  finalización del periodo impositivo»). La edad se calcula dentro del módulo con
  `Fiscal_types.CompletedAge` a la fecha de devengo, así que la frontera es ejecutable y se prueba con
  los años cumplidos a 31 de diciembre: 35 años dan derecho (`u - 1`), 36 años lo retiran (`u`), y 36
  años cumplidos un día antes del devengo también lo retiran (`u + 1`). Se añade el mismo nacimiento
  un año antes —35 años el 31 de diciembre de 2025— para fijar el cómputo al día, y el 29 de febrero
  de un año bisiesto, que es donde el aniversario se recorta al último día de febrero (ADR 003 §2.2 y
  divergencia D-2).
- **6 meses** de antelación mínima de la suscripción del contrato a la fecha de devengo (art. 32.9,
  letra b), y art. 32.10, letra b)). Es un umbral documental y no de test: la `catala-metadata`
  congelada no declara ninguna entrada con la fecha de suscripción y el precepto no fija ninguna
  consecuencia aritmética de ella, solo el requisito de que el contrato se haya suscrito con seis
  meses de antelación y se mantenga hasta el devengo. Queda en el contrato de la entrada del módulo
  (decisión 10), como el umbral «a partir del 1 de enero de 2017» de W2-LR-05.

El importe `$0` se prueba en `$0.00` y en `$0.01` en cada *scope*: un céntimo de gasto por el 30 % son
0,003 euros, que se redondean a `$0.00` y no a un céntimo.

Las tres clases de entrada del ticket se cubren así: `negative_money`, con gastos negativos de -$100.00
y -$1,000.00, que la deducción acota en `$0.00` porque una deducción en cuota nunca es negativa
(ADR 003 §4.1); `zero_divisor`, con `taxpayers_sharing_deduction` a 0 en el prorrateo —precondición
entero >= 1 que el módulo blinda con `Integer.max`, de modo que cero convivientes se comportan como un
único contribuyente (ADR 003 §4.4)—; y `boundary_dates`, con fechas de fin de mes y un 29 de febrero
bisiesto (`|2026-12-31|`, `|2025-12-31|`, `|2028-02-29|`).

Los tipos se prueban en las cuatro combinaciones del art. 32.9 y las tres del art. 32.10, incluida la
concurrencia de las dos circunstancias: en el art. 32.9 el 40 % es un solo tipo y no se suma al 30 %
(un 70 % daría 700,00 euros en el caso de 1.000,00 de gastos), y en el art. 32.10 el 25 % sustituye al
20 % y al 15 % (el 45 % daría 540,00 euros en el caso de control del ADR 006 §10 y el 20 % daría
240,00).

Los casos de reparto fijan la cadena de un solo redondeo: 1.000,00 euros por el 30 % entre siete
convivientes son 300,00 ÷ 7 = 42,857142…, que se convierten una sola vez y dan 42,86, y 1.200,00 euros
por el 15 % entre siete son 180,00 ÷ 7 = 25,714285…, que dan 25,71.

Los importes esperados están calculados a mano desde los arts. 32.9 y 32.10 de la Ley 10/2017, sin
ejecutar el módulo.

## Artículo 32.9 — acceso a Internet

### El tipo: 30 % general y 40 % con unidad familiar monoparental o municipio del anexo I

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_30_General:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_30_General:
  # Art. 32.9, primer párrafo: contribuyente joven sin unidad familiar monoparental y con residencia
  # fuera de los municipios del anexo I: 30 % de 1.000,00 = 300,00.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_40_Monoparental:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_40_Monoparental:
  # Art. 32.9, segundo párrafo, primer término: unidad familiar monoparental del art. 82.1.2.º LIRPF
  # sin residencia en el anexo I: 40 % de 1.000,00 = 400,00.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_40_Anexo_I:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_40_Anexo_I:
  # Art. 32.9, segundo párrafo, segundo término: residencia habitual en un municipio del anexo I sin
  # unidad familiar monoparental: 40 % de 1.000,00 = 400,00.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_40_Ambas:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_40_Ambas:
  # Art. 32.9, segundo párrafo: las dos circunstancias concurren y el precepto las enumera con una
  # disyunción («o»), así que hay un solo tipo, el 40 %. No se suman: 40 % de 1.000,00 = 400,00 y no
  # 700,00 (decisión 3).
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $400.00
```

### La frontera de los 36 años a la finalización del periodo impositivo

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Edad_35:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Edad_35:
  # u - 1 del umbral de 36 años: nacido el 1 de enero de 1991, cumple 35 años el 31 de diciembre de
  # 2026 y es joven: «no haya cumplido los 36 años» es `completed_age < 36` (ADR 002 y ADR 003 §1.3).
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Edad_36_Devengo:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Edad_36_Devengo:
  # u del umbral de 36 años: nacido el 31 de diciembre de 1990, cumple los 36 el mismo día del
  # devengo. El texto dice «no haya cumplido los 36 años de edad a la finalización del periodo
  # impositivo», de modo que ya no es joven y la deducción es cero.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Edad_36_Un_Dia_Antes:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Edad_36_Un_Dia_Antes:
  # u + 1 del umbral de 36 años: nacido el 30 de diciembre de 1990, los cumplió un día antes del
  # devengo y tampoco es joven. Los dos lados del corte quedan fijados con un día de diferencia.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Edad_35_Un_Ano_Antes:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Edad_35_Un_Ano_Antes:
  # El mismo nacimiento del caso anterior, un ejercicio antes: el 31 de diciembre de 2025 tiene 35
  # años, así que la frontera no es el año de nacimiento sino la edad cumplida a la fecha de devengo.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2025-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Edad_29_Febrero_36:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Edad_29_Febrero_36:
  # Clase `boundary_dates`: nacido el 29 de febrero de 1992 y devengo el 29 de febrero de 2028, que es
  # bisiesto y fin de mes. Cumple los 36 exactamente y deja de ser joven (`completed_age < 36`).
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Edad_29_Febrero_35:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Edad_29_Febrero_35:
  # Clase `boundary_dates`: nacido el 1 de marzo de 1992 y devengo el 29 de febrero de 2028; el
  # aniversario de 2028 cae el 1 de marzo y todavía no lo ha alcanzado, así que tiene 35 años y es
  # joven. El par fija el recorte del aniversario al último día de febrero de los años no bisiestos
  # (ADR 003 §2.2, divergencia D-2).
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-03-01|
  definition result.accrual_date equals |2028-02-29|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $300.00
```

### Límite de base liquidable, prorrateo y gastos fuera de dominio

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Limite_No_Cumplido:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Limite_No_Cumplido:
  # Art. 32.9, último párrafo: con la base liquidable general o la del ahorro por encima de los
  # límites de 18.030, 30.050 y 1.800 euros, que resuelve LaRioja_deduction_limits (W2-LR-03), no hay
  # deducción aunque el contribuyente sea joven y cumpla las circunstancias del 40 %.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Prorrateo_Dos:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Prorrateo_Dos:
  # Art. 32.9, párrafo del prorrateo: dos contribuyentes con derecho en la misma vivienda habitual;
  # 30 % de 1.000,00 = 300,00 entre dos = 150,00.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Prorrateo_Siete:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Prorrateo_Siete:
  # Art. 32.9, párrafo del prorrateo, con siete convivientes con derecho: 300,00 ÷ 7 = 42,857142…,
  # que con la cadena en `decimal` y una única conversión a `money` da 42,86 y no 42,85 ni 42,84.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 7
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $42.86
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Divisor_Cero:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Divisor_Cero:
  # Clase `zero_divisor`: el número de convivientes con derecho tiene la precondición «>= 1»; un cero
  # es un error del llamador y el módulo blinda el divisor con `Integer.max of (…, 1)`, de modo que se
  # comporta como un único contribuyente: 30 % de 1.000,00 = 300,00 (ADR 003 §4.4).
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Gastos_Cero:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Gastos_Cero:
  # El `$0` del umbral de gastos: sin gastos facturados y pagados no hay base y la deducción es cero.
  definition result.annual_expenses equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Gastos_Un_Centimo:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Gastos_Un_Centimo:
  # El `$0.01` del umbral de gastos: el 30 % de un céntimo son 0,003 euros, que se redondean a 0,00 y
  # no a un céntimo: la deducción no se inventa un importe que el porcentaje no alcanza.
  definition result.annual_expenses equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Gastos_Negativos:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Gastos_Negativos:
  # Clase `negative_money`: unos gastos negativos son un dato fuera de dominio del llamador y una
  # deducción en cuota nunca es negativa, porque aumentaría la cuota en lugar de minorarla
  # (ADR 003 §4.1, regla de las deducciones en cuota): se acotan en $0.00.
  definition result.annual_expenses equals -$1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_Internet_Gastos_Negativos_40:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_W2LR09_Coder_Internet_Gastos_Negativos_40:
  # Clase `negative_money` con el tipo reforzado: -100,00 euros de gastos por el 40 % tampoco pueden
  # producir una deducción negativa.
  definition result.annual_expenses equals -$100.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

## Artículo 32.10 — suministro de luz y gas de uso doméstico

### Los tres tipos: 15 % general, 20 % con municipio del anexo I y 25 % con unidad monoparental

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_15_General:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_15_General:
  # Art. 32.10, primer párrafo: joven sin unidad familiar monoparental y fuera del anexo I, 15 % de
  # 1.200,00 = 180,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_20_Anexo_I:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_20_Anexo_I:
  # Art. 32.10, segundo párrafo: residencia habitual en un municipio del anexo I sin unidad
  # monoparental, 20 % de 1.200,00 = 240,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $240.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_25_Monoparental:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_25_Monoparental:
  # Art. 32.10, tercer párrafo: unidad familiar monoparental sin residencia en el anexo I, 25 % de
  # 1.200,00 = 300,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_25_Ambas:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_25_Ambas:
  # Caso de control del ADR 006 §10: gastos de 1.200,00 euros, contribuyente joven, unidad familiar
  # monoparental y residencia en el anexo I. Las dos ampliaciones sustituyen al 15 % y no se acumulan,
  # así que el tipo es el 25 % y la deducción 300,00: con el 45 % serían 540,00 y con el 20 %, 240,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $300.00
```

### Reparto por tramos del período, que hace el llamador

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Tramo_15:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Tramo_15:
  # ADR 006 §10, reparto por tramos: 200,00 euros satisfechos en la parte del período en que solo era
  # joven, al 15 % = 30,00. El llamador entrega cada tramo por separado y el scope aplica su tipo.
  definition result.annual_expenses equals $200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Tramo_20:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Tramo_20:
  # ADR 006 §10, reparto por tramos: 400,00 euros satisfechos en la parte del período en que además
  # residía en un municipio del anexo I, al 20 % = 80,00.
  definition result.annual_expenses equals $400.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $80.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Tramo_25:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Tramo_25:
  # ADR 006 §10, reparto por tramos: 600,00 euros satisfechos en la parte del período en que además
  # era unidad familiar monoparental, al 25 % = 150,00. Los tres tramos suman 30,00 + 80,00 + 150,00
  # = 260,00, que es el total del ADR para el mismo caso repartido.
  definition result.annual_expenses equals $600.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $150.00
```

### La frontera de los 36 años, el límite de renta y el prorrateo

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Edad_35:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Edad_35:
  # u - 1 del umbral de 36 años del art. 32.10, último párrafo: 35 años cumplidos el 31 de diciembre
  # de 2026, joven, 15 % de 1.200,00 = 180,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Edad_36:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Edad_36:
  # u del umbral de 36 años: los cumple el mismo día del devengo y ya no es joven, aunque concurran
  # las dos circunstancias del tipo reforzado.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Edad_36_Un_Dia_Antes:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Edad_36_Un_Dia_Antes:
  # u + 1 del umbral de 36 años: los cumplió el 30 de diciembre de 2026 y tampoco hay deducción.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Edad_29_Febrero:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Edad_29_Febrero:
  # Clase `boundary_dates`: nacido el 29 de febrero de 1992 y devengo el 29 de febrero de 2028;
  # cumple los 36 justo ese día y la deducción es cero.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Limite_No_Cumplido:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Limite_No_Cumplido:
  # Art. 32.10, último párrafo: con los límites de 18.030, 30.050 y 1.800 euros incumplidos no hay
  # deducción, aunque se cumplan la edad y las dos circunstancias del tipo reforzado.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Prorrateo_Dos:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Prorrateo_Dos:
  # Art. 32.10, párrafo del prorrateo: dos convivientes con derecho, 25 % de 1.200,00 = 300,00 entre
  # dos = 150,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Prorrateo_Siete:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Prorrateo_Siete:
  # Art. 32.10, párrafo del prorrateo, con siete convivientes con derecho: 180,00 ÷ 7 = 25,714285…,
  # que se convierte a `money` una sola vez y da 25,71.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 7
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $25.71
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Divisor_Cero:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Divisor_Cero:
  # Clase `zero_divisor`: cero convivientes con derecho se tratan como uno, para no dividir por cero
  # (ADR 003 §4.4): 15 % de 1.200,00 = 180,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $180.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Gastos_Cero:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Gastos_Cero:
  # El `$0` del umbral de gastos: sin gastos facturados y pagados la deducción es cero.
  definition result.annual_expenses equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Gastos_Un_Centimo:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Gastos_Un_Centimo:
  # El `$0.01` del umbral de gastos: el 15 % de un céntimo son 0,0015 euros, que se redondean a 0,00.
  definition result.annual_expenses equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR09_Coder_LuzGas_Gastos_Negativos:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_W2LR09_Coder_LuzGas_Gastos_Negativos:
  # Clase `negative_money`: unos gastos negativos no pueden producir una deducción negativa que
  # aumente la cuota; se acotan en $0.00 (ADR 003 §4.1, regla de las deducciones en cuota).
  definition result.annual_expenses equals -$100.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```
