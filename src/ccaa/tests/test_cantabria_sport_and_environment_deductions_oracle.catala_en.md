> Using Cantabria_sport_and_environment_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CB-17 Deducción para fomentar el ejercicio físico y la práctica deportiva (art. 2.18) y deducción por compromiso medioambiental (art. 2.20)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), apartados **18** (líneas 450-473) y **20** (líneas
496-516). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cantabria.json`, con huella
`dfab9ac7ca869b0837a1154913e20667fab8c839e748c10a078a2526a2e9aeb1`: dos scopes
(`CantabriaSportDeduction` y `CantabriaEnvironmentalCommitmentDeduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Artículo 2.18 — Deducción para fomentar el ejercicio físico y la práctica deportiva (líneas 450-473)

```text
18\. Deducción para fomentar el ejercicio físico y la práctica deportiva.

El contribuyente se podrá deducir el 30 % de los gastos del contribuyente, del cónyuge y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar en servicios relativos al ejercicio físico y la práctica deportiva.

El límite máximo de esta deducción será 150 euros anuales.

Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades satisfechas y el límite de la misma se prorratearán por partes iguales.

Exclusivamente darán derecho a esta deducción las cantidades desembolsadas por los siguientes servicios relativos al ejercicio físico y la práctica deportiva:

a) Los prestados en gimnasios e instalaciones deportivas.

b) Los prestados por las entidades inscritas en el Registro de entidades deportivas de Cantabria.

c) Las clases para la práctica del deporte o la educación física.

d) Las licencias federativas emitidas por una federación deportiva de Cantabria.

Asimismo, será necesario que los servicios estén originados en el periodo impositivo y sean realizados en el ámbito territorial de Cantabria.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

```

### Artículo 2.20 — Deducción por compromiso medioambiental (líneas 496-516)

```text
20\. Deducción por compromiso medioambiental.

El contribuyente podrá deducirse hasta un máximo de 100 euros por realización de actuaciones medioambientales tales como la adhesión a programas voluntarios de compostaje doméstico o comunitario o de separación y recogida separada de materia orgánica separable, la participación en recogidas separadas para la posterior preparación para la reutilización y reciclado, aportaciones a puntos limpios o cualquier otra que reduzca la generación de residuos domésticos por el ciudadano.

El contribuyente deberá ser propietario o arrendatario de una vivienda, que constituya su residencia habitual, en el territorio de la Comunidad Autónoma de Cantabria por la que pague la tasa municipal por la prestación del servicio de recogida y tratamiento de los residuos. El límite de esta deducción será el importe satisfecho por la citada tasa, con un máximo de 100 euros. En el caso de que varios propietarios o arrendatarios de la vivienda tuviesen derecho a la deducción se prorrateará entre todos ellos.

Para la aplicación de esta deducción deberá aportarse documento acreditativo del pago de la tasa municipal por la prestación del servicio de recogida y tratamiento de los residuos y el certificado de la participación en las actuaciones medioambientales que dan lugar a la deducción expedido por un Ayuntamiento, Mancomunidad, empresa pública, o asociación, fundación u otra institución cuya finalidad sea reducir la generación de residuos en origen, con los que el Gobierno de Cantabria haya firmado el oportuno convenio.

```

## 1. Art. 2.18 — el 30 % y el tope de 150 euros anuales

Lectura del artículo, escrita como fórmula para poder auditar cada caso:

- deducción conjunta = mínimo(30 % × gastos, 150,00) — «se podrá deducir el 30 %» y «el límite
  máximo de esta deducción será 150 euros anuales».
- deducción del contribuyente = deducción conjunta / n, con n = contribuyentes con derecho, porque
  «las cantidades satisfechas **y el límite** de la misma se prorratearán por partes iguales».
- y todo ello solo si se cumple el requisito de base liquidable del párrafo final.

El 30 % se aplica en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d), redondeando al
céntimo la mitad hacia arriba en valor absoluto (`src/core/fiscal_types.catala_en.md` §4.2). En todos
los casos de esta sección el requisito de base liquidable se cumple con holgura
(`taxpayer_income_minus_allowance = $20,000.00`, tributación individual) y hay un solo contribuyente
con derecho (`n = 1`), de modo que lo único que se mueve es el porcentaje y el tope.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_00:
  # 30 % × 400,00 = 120,00, por debajo del tope de 150,00: la deducción es
  # $120.00. Este caso fija que el porcentaje es el 30 % y no otro.
  definition result.sport_and_physical_activity_expenses_paid equals $400.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_01:
  # 30 % × 400,01 = 120,003 → al céntimo, $120.00: el tercer decimal no llega a
  # medio céntimo. Un módulo que redondease por exceso daría $120.01.
  definition result.sport_and_physical_activity_expenses_paid equals $400.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_02:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_02:
  # 30 % × 400,02 = 120,006 → $120.01: el tercer decimal (6) supera el medio
  # céntimo y sube. Junto con 400,01 deja fijado el redondeo del céntimo.
  definition result.sport_and_physical_activity_expenses_paid equals $400.02
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $120.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_03:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Pct_400_03:
  # 30 % × 400,03 = 120,009 → $120.01. Confirma que el céntimo no se pierde al
  # arrastrar la cadena en decimal y convertir una sola vez (ADR 003 §3.d).
  definition result.sport_and_physical_activity_expenses_paid equals $400.03
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $120.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Pct_0_05:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Pct_0_05:
  # 30 % × 0,05 = 0,015, exactamente medio céntimo: el redondeo de money de
  # Catala 1.3.2 lo lleva hacia arriba en valor absoluto → $0.02.
  definition result.sport_and_physical_activity_expenses_paid equals $0.05
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Cap_499_90:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Cap_499_90:
  # u − 0,01 del tope: 30 % × 499,90 = 149,97, un céntimo por debajo de los
  # 150,00 del párrafo segundo, luego $149.97 (el tope aún no muerde).
  definition result.sport_and_physical_activity_expenses_paid equals $499.90
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $149.97
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Cap_500_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Cap_500_00:
  # u del tope: 30 % × 500,00 = 150,00 exactos, que es justo el límite máximo.
  # «El límite máximo de esta deducción será 150 euros anuales» es un tope
  # alcanzable (<=), no una cantidad que haya que superar, luego $150.00.
  definition result.sport_and_physical_activity_expenses_paid equals $500.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Cap_500_10:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Cap_500_10:
  # u + 0,01 del tope: 30 % × 500,10 = 150,03, recortado a los 150,00 del
  # párrafo segundo → $150.00. El exceso de 0,03 no se deduce.
  definition result.sport_and_physical_activity_expenses_paid equals $500.10
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Cap_1_000_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Cap_1_000_00:
  # 30 % × 1.000,00 = 300,00, muy por encima del tope: la deducción es
  # $150.00 y nunca $300.00. Es el caso base de las secciones 2, 3 y 5.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Base_0_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Base_0_01:
  # 30 % × 0,01 = 0,003, que al céntimo es $0.00 con el suelo de ADR 003 §4.1
  # (la deducción nunca es negativa, y aquí la cuota legal es cero céntimos).
  definition result.sport_and_physical_activity_expenses_paid equals $0.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Base_0_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Base_0_00:
  # Base cero: 30 % × 0,00 = 0,00 → $0.00. Sin gasto no hay deducción.
  definition result.sport_and_physical_activity_expenses_paid equals $0.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

## 2. Art. 2.18 — requisito de base liquidable en tributación individual (22.946 euros)

«Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea
**inferior a** 22.946 euros en tributación individual». «Inferior a» es un `<` estricto (ADR 003
§1.1): el valor exacto queda **fuera** del requisito y la deducción es cero. Gastos fijados en
1.000,00 (30 % = 300,00, tope 150,00) y un solo contribuyente, de modo que el output solo puede valer
$150.00 cuando el requisito se cumple y $0.00 cuando no.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Individual_22_945_99:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Individual_22_945_99:
  # u − 0,01 del umbral individual: 22.945,99 < 22.946,00, el requisito se
  # cumple y la deducción es la del tope, $150.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Individual_22_946_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Individual_22_946_00:
  # u del umbral individual: 22.946,00 no es «inferior a» 22.946,00; el valor
  # exacto queda fuera del requisito y no hay deducción → $0.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Individual_22_946_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Individual_22_946_01:
  # u + 0,01 del umbral individual: 22.946,01 tampoco es inferior al umbral, y
  # la deducción ya no nace → $0.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Individual_Base_Cero:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Individual_Base_Cero:
  # Una base liquidable de 0,00 sí es inferior a 22.946,00: el requisito es un
  # tope superior, no un mínimo, y la deducción es $150.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

## 3. Art. 2.18 — requisito de base liquidable en tributación conjunta (31.485 euros)

«[…] o a 31.485 euros en tributación conjunta.» El artículo da **dos** umbrales alternativos según el
modo de tributación, no uno con un recargo: en conjunta el umbral es 31.485,00 y no 22.946,00.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Joint_31_484_99:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Joint_31_484_99:
  # u − 0,01 del umbral conjunto: 31.484,99 < 31.485,00 → requisito cumplido,
  # deducción del tope $150.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  definition result.filing_mode equals Joint
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Joint_31_485_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Joint_31_485_00:
  # u del umbral conjunto: 31.485,00 no es inferior a 31.485,00 → $0.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  definition result.filing_mode equals Joint
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Joint_31_485_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Joint_31_485_01:
  # u + 0,01 del umbral conjunto: 31.485,01 supera el umbral → $0.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  definition result.filing_mode equals Joint
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Joint_30_000_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Joint_30_000_00:
  # 30.000,00 es inferior a 31.485,00 (umbral de conjunta) aunque sea superior a
  # 22.946,00 (umbral de individual): en conjunta la deducción es $150.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  definition result.filing_mode equals Joint
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Individual_30_000_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Individual_30_000_00:
  # El mismo contribuyente y los mismos 30.000,00, ahora en individual: 30.000,00
  # no es inferior a 22.946,00 → $0.00. Este caso y el anterior, con la misma
  # base, son la prueba de que el modo de tributación elige el umbral.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $30,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

## 4. Art. 2.18 — prorrateo «por partes iguales» de las cantidades y del límite

«Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las cantidades
satisfechas **y el límite de la misma** se prorratearán por partes iguales.» De ahí que el importe de
cada contribuyente sea mínimo(30 % × gastos, 150,00) / n: el tope también se reparte, y por eso este
ticket declara `taxpayers_with_right_to_the_deduction` como divisor. Todos los casos van en
tributación individual con base 20.000,00 (requisito cumplido) para que el output dependa solo del
reparto.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_2_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_2_Tope:
  # n = 2 con 1.000,00: la deducción conjunta es mínimo(300,00; 150,00) = 150,00
  # y se reparte en partes iguales → 150,00 / 2 = $75.00. Si el tope no se
  # prorratease (mínimo(300,00/2; 150,00)) saldría $150.00: el caso fija que el
  # «límite de la misma» también se divide, como dice el BOE.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 2
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_3_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_3_Tope:
  # n = 3 con 1.000,00: 150,00 / 3 = 50,00 → $50.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 3
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_4_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_4_Tope:
  # n = 4 con 1.000,00: 150,00 / 4 = 37,50 → $37.50.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 4
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_6_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_6_Tope:
  # n = 6 con 1.000,00: 150,00 / 6 = 25,00 → $25.00.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 6
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_7_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_7_Tope:
  # n = 7 con 1.000,00: 150,00 / 7 = 21,428571… → al céntimo, $21.43 (el tercer
  # decimal es 8 y sube). El reparto no es exacto y la parte se redondea una vez
  # al final de la cadena.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 7
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $21.43
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_2_Sin_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_2_Sin_Tope:
  # n = 2 con 300,00: 30 % × 300,00 = 90,00, por debajo del tope de 150,00;
  # repartido → 90,00 / 2 = $45.00. Prueba que se prorratea también cuando el
  # tope no muerde.
  definition result.sport_and_physical_activity_expenses_paid equals $300.00
  definition result.taxpayers_with_right_to_the_deduction equals 2
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $45.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_7_Sin_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_7_Sin_Tope:
  # n = 7 con 300,00: 90,00 / 7 = 12,857142… → $12.86. Fija el reparto cuando
  # la deducción conjunta no llega al tope.
  definition result.sport_and_physical_activity_expenses_paid equals $300.00
  definition result.taxpayers_with_right_to_the_deduction equals 7
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $12.86
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_3_Tope_Prorrateado:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_3_Tope_Prorrateado:
  # n = 3 con 100,00: 30 % × 100,00 = 30,00, ya por debajo del tope prorrateado
  # (150,00 / 3 = 50,00) → 30,00 / 3 = $10.00.
  definition result.sport_and_physical_activity_expenses_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 3
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $10.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_4_Mitad_Centimo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_4_Mitad_Centimo:
  # n = 4 con 0,10: 30 % × 0,10 = 0,03; 0,03 / 4 = 0,0075, medio céntimo
  # exacto → hacia arriba en valor absoluto, $0.01.
  definition result.sport_and_physical_activity_expenses_paid equals $0.10
  definition result.taxpayers_with_right_to_the_deduction equals 4
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_4_Bajo_Centimo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Prorrateo_4_Bajo_Centimo:
  # n = 4 con 0,04: 30 % × 0,04 = 0,012; 0,012 / 4 = 0,003, por debajo del
  # medio céntimo → $0.00. El reparto legal puede dejar en cero la parte de cada
  # contribuyente aunque el gasto sea positivo.
  definition result.sport_and_physical_activity_expenses_paid equals $0.04
  definition result.taxpayers_with_right_to_the_deduction equals 4
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

## 5. Art. 2.18 — clase `negative_money`

Un gasto negativo es un dato fuera del dominio del artículo (no existen cantidades satisfechas
negativas): el llamador no debe entregarlo, pero si lo hace la deducción se acota en `$0` y nunca
devuelve un importe negativo (ADR 003 §4.1, regla de las deducciones).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Negativo_0_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Negativo_0_01:
  # −0,01 de gasto: 30 % × (−0,01) = −0,003 → suelo $0.00.
  definition result.sport_and_physical_activity_expenses_paid equals -$0.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Negativo_1_000_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Negativo_1_000_00:
  # −1.000,00 de gasto: 30 % = −300,00 → suelo $0.00, no −$150.00.
  definition result.sport_and_physical_activity_expenses_paid equals -$1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Negativo_Prorrateo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Negativo_Prorrateo:
  # −1.000,00 de gasto con n = 2: la cadena da mínimo(−300,00; 150,00) = −300,00
  # y −300,00 / 2 = −150,00, que el suelo lleva a $0.00.
  definition result.sport_and_physical_activity_expenses_paid equals -$1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 2
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Income_Negativa:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Income_Negativa:
  # Una base liquidable de −100.000,00 es inferior a 22.946,00, así que el
  # requisito se cumple y la deducción es la del tope: $150.00. El requisito es
  # un máximo de base, no un mínimo, y un suelo artificial en la base no tiene
  # respaldo en el art. 2.18.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  definition result.taxpayer_income_minus_allowance equals -$100,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

## 6. Art. 2.18 — clase `zero_divisor`

`taxpayers_with_right_to_the_deduction` es el divisor del prorrateo y su precondición es `>= 1`
(metadata congelada y `zero_divisor_fields` del backlog). Un divisor 0 o negativo es un error del
llamador; la convención del repo lo deja a salvo de la división con `Integer.max of (n, 1)`, es decir,
se comporta como un solo contribuyente. Estos casos fijan esa convención, no una lectura del BOE.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Divisor_Cero_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Divisor_Cero_Tope:
  # n = 0 con 1.000,00: el divisor se protege y equivale a 1, luego
  # mínimo(300,00; 150,00) / 1 = $150.00, sin excepción de división por cero.
  definition result.sport_and_physical_activity_expenses_paid equals $1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Divisor_Cero_Sin_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Divisor_Cero_Sin_Tope:
  # n = 0 con 400,00: 120,00 / 1 = $120.00, para que el valor no coincida con el
  # tope y se vea que el divisor protegido es 1 y no otra cosa.
  definition result.sport_and_physical_activity_expenses_paid equals $400.00
  definition result.taxpayers_with_right_to_the_deduction equals 0
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art218_Divisor_Negativo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaSportDeduction
scope Test_Oracle_Cantabria_CB17_Art218_Divisor_Negativo:
  # n = −2 con 400,00: un divisor negativo invertiría el signo del reparto, así
  # que también se acota a 1 → $120.00.
  definition result.sport_and_physical_activity_expenses_paid equals $400.00
  definition result.taxpayers_with_right_to_the_deduction equals -2
  definition result.taxpayer_income_minus_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.sport_deduction = $120.00
```

## 7. Art. 2.20 — el tope de 100 euros y el importe de la tasa

Lectura del artículo, escrita como fórmula: deducción = mínimo(tasa satisfecha, 100,00) / n, con n =
propietarios o arrendatarios con derecho. «El límite de esta deducción será el importe satisfecho por
la citada tasa, con un máximo de 100 euros»: el límite es doble (la tasa y los 100,00) y la base no es
un gasto voluntario sino la tasa municipal efectivamente pagada.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Tope_99_99:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Tope_99_99:
  # u − 0,01 del tope: tasa de 99,99, por debajo de los 100,00 → la deducción es
  # el importe satisfecho, $99.99 (el tope aún no muerde).
  definition result.waste_collection_fee_paid equals $99.99
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $99.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Tope_100_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Tope_100_00:
  # u del tope: tasa de 100,00, justo el máximo legal → $100.00. «con un máximo
  # de 100 euros» es un tope alcanzable, no una cantidad que haya que superar.
  definition result.waste_collection_fee_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Tope_100_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Tope_100_01:
  # u + 0,01 del tope: tasa de 100,01, recortada a los 100,00 del máximo → el
  # céntimo de exceso no se deduce, $100.00.
  definition result.waste_collection_fee_paid equals $100.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Tope_300_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Tope_300_00:
  # Tasa de 300,00 con un solo titular: el límite es la tasa «con un máximo de
  # 100 euros», luego $100.00 y nunca $300.00.
  definition result.waste_collection_fee_paid equals $300.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Base_0_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Base_0_01:
  # Tasa de 0,01: la deducción es el importe satisfecho, $0.01, sin tocar el
  # suelo de $0 (que solo actúa con importes negativos).
  definition result.waste_collection_fee_paid equals $0.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Base_0_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Base_0_00:
  # Tasa de 0,00: sin importe satisfecho no hay límite que aplicar → $0.00.
  definition result.waste_collection_fee_paid equals $0.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $0.00
```

## 8. Art. 2.20 — prorrateo entre propietarios o arrendatarios con derecho

«En el caso de que varios propietarios o arrendatarios de la vivienda tuviesen derecho a la deducción
se prorrateará entre todos ellos.» Lo que se reparte es **la deducción** (ya limitada por la tasa y
por los 100,00), de modo que la fórmula es mínimo(tasa, 100,00) / n y no mínimo(tasa / n, 100,00).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_2:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_2:
  # n = 2 con tasa de 100,00: 100,00 / 2 = $50.00.
  definition result.waste_collection_fee_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 2
  assertion result.environmental_commitment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_4:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_4:
  # n = 4 con tasa de 100,00: 100,00 / 4 = $25.00.
  definition result.waste_collection_fee_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 4
  assertion result.environmental_commitment_deduction = $25.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_2_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_2_Tope:
  # n = 2 con tasa de 300,00: la deducción limitada es 100,00 y se reparte →
  # 100,00 / 2 = $50.00. Si el tope no se prorratease (mínimo(300,00/2; 100,00))
  # saldría $100.00: el caso fija que se prorratea la deducción ya limitada,
  # como dice «se prorrateará entre todos ellos» sobre «esta deducción».
  definition result.waste_collection_fee_paid equals $300.00
  definition result.taxpayers_with_right_to_the_deduction equals 2
  assertion result.environmental_commitment_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_3_Sin_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_3_Sin_Tope:
  # n = 3 con tasa de 90,00 (por debajo del tope): 90,00 / 3 = $30.00.
  definition result.waste_collection_fee_paid equals $90.00
  definition result.taxpayers_with_right_to_the_deduction equals 3
  assertion result.environmental_commitment_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_3_Redondeo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_3_Redondeo:
  # n = 3 con tasa de 100,00: 100,00 / 3 = 33,3333… → $33.33.
  definition result.waste_collection_fee_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 3
  assertion result.environmental_commitment_deduction = $33.33
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_7_Redondeo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_7_Redondeo:
  # n = 7 con tasa de 100,00: 100,00 / 7 = 14,285714… → $14.29.
  definition result.waste_collection_fee_paid equals $100.00
  definition result.taxpayers_with_right_to_the_deduction equals 7
  assertion result.environmental_commitment_deduction = $14.29
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_3_Mitad_Alza:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_3_Mitad_Alza:
  # n = 3 con tasa de 50,00: 50,00 / 3 = 16,6666… → $16.67 (el tercer decimal
  # es 6 y sube).
  definition result.waste_collection_fee_paid equals $50.00
  definition result.taxpayers_with_right_to_the_deduction equals 3
  assertion result.environmental_commitment_deduction = $16.67
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_8_Mitad_Exacta:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_8_Mitad_Exacta:
  # n = 8 con tasa de 1,00: 1,00 / 8 = 0,125, exactamente medio céntimo → el
  # redondeo de money sube en valor absoluto, $0.13.
  definition result.waste_collection_fee_paid equals $1.00
  definition result.taxpayers_with_right_to_the_deduction equals 8
  assertion result.environmental_commitment_deduction = $0.13
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_8_Centimo_Exacto:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_8_Centimo_Exacto:
  # n = 8 con tasa de 0,04: 0,04 / 8 = 0,005, medio céntimo exacto → $0.01.
  definition result.waste_collection_fee_paid equals $0.04
  definition result.taxpayers_with_right_to_the_deduction equals 8
  assertion result.environmental_commitment_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_9_Bajo_Centimo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Prorrateo_9_Bajo_Centimo:
  # n = 9 con tasa de 0,04: 0,04 / 9 = 0,004444…, por debajo del medio céntimo
  # → $0.00. El reparto legal puede dejar en cero la parte de cada titular.
  definition result.waste_collection_fee_paid equals $0.04
  definition result.taxpayers_with_right_to_the_deduction equals 9
  assertion result.environmental_commitment_deduction = $0.00
```

## 9. Art. 2.20 — clase `negative_money`

Una tasa negativa es un dato fuera del dominio del artículo (la tasa municipal se paga, no se
cobra): la deducción se acota en `$0` (ADR 003 §4.1) y nunca devuelve un importe negativo.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Negativo_0_01:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Negativo_0_01:
  # Tasa de −0,01: mínimo(−0,01; 100,00) = −0,01 → suelo $0.00.
  definition result.waste_collection_fee_paid equals -$0.01
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Negativo_100_00:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Negativo_100_00:
  # Tasa de −100,00: mínimo(−100,00; 100,00) = −100,00 → suelo $0.00, no
  # −$100.00.
  definition result.waste_collection_fee_paid equals -$100.00
  definition result.taxpayers_with_right_to_the_deduction equals 1
  assertion result.environmental_commitment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Negativo_Prorrateo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Negativo_Prorrateo:
  # Tasa de −1.000,00 con n = 3: mínimo(−1.000,00; 100,00) = −1.000,00 y
  # −1.000,00 / 3 = −333,3333… → suelo $0.00.
  definition result.waste_collection_fee_paid equals -$1,000.00
  definition result.taxpayers_with_right_to_the_deduction equals 3
  assertion result.environmental_commitment_deduction = $0.00
```

## 10. Art. 2.20 — clase `zero_divisor`

El divisor es el número de propietarios o arrendatarios con derecho, con precondición `>= 1`. Igual que
en el art. 2.18, la convención `Integer.max of (n, 1)` hace que un divisor 0 o negativo se comporte
como un titular único; es una protección del modelo, no una regla del BOE.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Divisor_Cero:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Divisor_Cero:
  # n = 0 con tasa de 80,00: divisor protegido a 1 → $80.00, sin división por
  # cero y sin deducción nula.
  definition result.waste_collection_fee_paid equals $80.00
  definition result.taxpayers_with_right_to_the_deduction equals 0
  assertion result.environmental_commitment_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Divisor_Cero_Tope:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Divisor_Cero_Tope:
  # n = 0 con tasa de 300,00: mínimo(300,00; 100,00) = 100,00 y / 1 = $100.00,
  # el tope intacto.
  definition result.waste_collection_fee_paid equals $300.00
  definition result.taxpayers_with_right_to_the_deduction equals 0
  assertion result.environmental_commitment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB17_Art220_Divisor_Negativo:
  output result scope Cantabria_sport_and_environment_deductions.CantabriaEnvironmentalCommitmentDeduction
scope Test_Oracle_Cantabria_CB17_Art220_Divisor_Negativo:
  # n = −1 con tasa de 80,00: también se acota a 1 → $80.00.
  definition result.waste_collection_fee_paid equals $80.00
  definition result.taxpayers_with_right_to_the_deduction equals -1
  assertion result.environmental_commitment_deduction = $80.00
```

## 11. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Dónde se prueba |
| --- | --- |
| 30 % (art. 2.18) | §1: 400,00 → 120,00; 400,01 → 120,00; 400,02 → 120,01; 400,03 → 120,01; 0,05 → 0,02; 0,01 → 0,00 |
| $22,946.00 (individual) | §2: 22.945,99 / 22.946,00 / 22.946,01 y base 0,00 |
| $31,485.00 (conjunta) | §3: 31.484,99 / 31.485,00 / 31.485,01 y los 30.000,00 en los dos modos |
| $150.00 (tope del art. 2.18) | §1: 499,90 → 149,97; 500,00 → 150,00; 500,10 → 150,00; 1.000,00 → 150,00; y prorrateado en §4 |
| $100.00 (tope del art. 2.20) | §7: 99,99 / 100,00 / 100,01 / 300,00; y prorrateado en §8 |
| prorrateo «por partes iguales» | §4 (n = 2, 3, 4, 6, 7) y §8 (n = 2, 3, 4, 7, 8, 9) |

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | §5: −$0,01 y −$1.000,00 de gasto, base −$100.000,00, y −$1.000,00 con n = 2; §9: −$0,01, −$100,00 y −$1.000,00 de tasa con n = 3 |
| `zero_divisor` | §6: n = 0 con y sin tope, y n = −2; §10: n = 0 con y sin tope, y n = −1 |

No hay escala autonómica en este ticket (los tramos de escala pertenecen a `Cantabria_scale`) ni
entradas de tipo lista (`empty_and_singleton_list` no aplica) ni fechas de devengo entre las entradas
de los dos scopes (`boundary_dates` no aplica): la `catala-metadata` congelada de W2-CB-17 no recibe
ninguna fecha, solo importes monetarios, el modo de tributación y el número de contribuyentes.

### 11.1 Una limitación del formato, no del modelo

Un `scope` de test de Catala solo expone los **outputs** del scope que prueba: los `internal` de la
metadata congelada (`income_limit_met`, `prorated_deduction` en los dos scopes) no se pueden aseverar
desde aquí, y el typecheck lo rechaza con «is not a declared output of scope». Por eso todas las
aserciones de este fichero son sobre `sport_deduction` y `environmental_commitment_deduction`, y cada
caso elige las entradas de modo que el valor del output identifique unívocamente qué rama legal se ha
aplicado.
