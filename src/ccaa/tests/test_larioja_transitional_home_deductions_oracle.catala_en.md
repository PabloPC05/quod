> Using LaRioja_transitional_home_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-LR-14 Deducciones transitorias por rehabilitación y por adquisición o construcción de vivienda habitual (DT 1.ª a y b, DT 2.ª)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket
(`docs/ticket_reports/W2-LR-14__oracle.json`).

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), disposición transitoria primera a) —líneas 1823-1838—,
disposición transitoria primera b) —líneas 1839-1849— y disposición transitoria segunda —líneas
1873-1882—. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, con huella
`1fca360c90504e0b3461ecb415de1673fac2ccd6c01054ccd29662fa8c6e523c`: dos *scope*
(`LaRiojaTransitionalRehabilitationDeduction` y `LaRiojaTransitionalAcquisitionDeduction`), con
`amounts_satisfied`, `taxpayer_birth_date`, `accrual_date`, `state_home_investment_deduction_base` e
`income_limit_met` como entradas comunes, `filing_mode` solo en el de rehabilitación, y los outputs
`transitional_rehabilitation_deduction`, `transitional_rehabilitation_deduction_base` y
`transitional_acquisition_deduction`.

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### DT 1.ª a) — líneas 1823-1838

```text
a) Deducción por las cantidades invertidas durante el ejercicio en obras de rehabilitación de vivienda habitual en La Rioja.

Siempre que se cumplan los requisitos para tener derecho a la deducción estatal por obras de rehabilitación en vivienda habitual establecidos en la disposición transitoria decimoctava.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:

1.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 5% de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

2.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja, cuya base liquidable general, sometida a tributación según el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro, sometida a tributación según el artículo 50, no supere los 1.800 euros, podrán aplicar un porcentaje de deducción del 7 % de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

3.º El resto de contribuyentes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducirse el 2 % de las cantidades satisfechas en el ejercicio en la rehabilitación de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

4.º Solo tendrán derecho a la presente deducción los contribuyentes mencionados en los puntos anteriores que hubieran satisfecho cantidades con anterioridad al 1 de enero de 2013 por obras de rehabilitación de la vivienda habitual, siempre que las mismas estén terminadas antes del 1 de enero de 2017. En todo caso, resultará necesario que el contribuyente hubiera practicado la deducción por rehabilitación en vivienda habitual en un periodo impositivo devengado antes del 1 de enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el artículo 68.1.2.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012, relativo a los límites de la aplicación de la deducción por adquisición o rehabilitación de otras viviendas habituales anteriores y por la generación de una ganancia patrimonial exenta por reinversión, que impiden la práctica de la deducción por rehabilitación de la nueva en tanto no se superen determinados importes detallados en dicho artículo.

b) Deducción para los jóvenes con residencia habitual en la Comunidad Autónoma de La Rioja por las cantidades invertidas en el ejercicio en la adquisición o construcción de vivienda habitual en La Rioja.

Siempre que se cumplan los requisitos para tener derecho a la deducción estatal por inversión en adquisición o construcción de vivienda habitual establecidos en la disposición transitoria decimoctava.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio:
```

### DT 1.ª b) — líneas 1839-1849

```text
1.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja podrán deducir el 3 % de las cantidades satisfechas en el ejercicio en la adquisición de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

2.º Los jóvenes con residencia habitual, a efectos fiscales, en la Comunidad Autónoma de La Rioja, cuya base liquidable general, sometida a tributación según el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro, sometida a tributación según el artículo 50, no supere los 1.800 euros, podrán aplicar un porcentaje de deducción del 5 % de las cantidades satisfechas en el ejercicio en la adquisición de aquella vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir su residencia habitual.

3.º Solo tendrán derecho a la presente deducción los contribuyentes mencionados en los puntos anteriores que hubieran adquirido su vivienda habitual antes del 1 de enero de 2013 o satisfecho cantidades con anterioridad a dicha fecha para la construcción de la misma. En este último supuesto, salvo las ampliaciones excepcionales contempladas en la normativa del impuesto en vigor a 31 de diciembre de 2012, las obras deberán finalizar antes del plazo de cuatro años desde el inicio de la inversión, conforme al régimen de deducción aplicable en caso de construcción de vivienda habitual. En todo caso, resultará necesario que el contribuyente hubiera practicado la deducción por inversión en vivienda habitual en un periodo impositivo devengado antes del 1 de enero de 2013, salvo que hubiera resultado de aplicación lo dispuesto en el artículo 68.1.2.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en su redacción vigente a 31 de diciembre de 2012, relativo a los límites de la aplicación de la deducción por adquisición o rehabilitación de otras viviendas habituales anteriores y por la generación de una ganancia patrimonial exenta por reinversión, que impiden la práctica de la deducción por adquisición de la nueva en tanto no se superen los importes detallados en dicho artículo.
```

### DT 2.ª — líneas 1873-1882

```text
###### Disposición transitoria segunda. Requisitos de aplicación de las deducciones autonómicas a aplicar sobre la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas, reguladas en la disposición transitoria primera.

1\. Para tener derecho a las deducciones autonómicas regulada en las letras a), b) y c) de la disposición transitoria primera, se exigirá el cumplimiento de todos los requisitos que establecía la normativa estatal reguladora del impuesto sobre la renta de las personas físicas en su redacción vigente a 31 de diciembre de 2012, para los conceptos de vivienda habitual, adquisición y rehabilitación de la misma; y elementos que integran la base de la deducción aplicable, así como sobre comprobación de la situación patrimonial del contribuyente al finalizar el periodo de la imposición. En todo caso, los criterios establecidos en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, sobre deducción por inversión en vivienda habitual serán de obligado cumplimiento.

2\. La base máxima anual de las deducciones autonómicas para adquisición de vivienda y de segunda vivienda en el medio rural, reguladas en las letras b) y c) de la disposición transitoria primera, vendrá constituida por el importe resultante de minorar la cantidad de 9.040 euros en aquellas cantidades que constituyan para el contribuyente la base de la deducción por inversión en vivienda habitual contemplada en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio. A estos efectos, en la consideración de la base de la deducción no se tendrá en cuenta lo que corresponda, en su caso, por las obras e instalaciones de adecuación efectuadas por las personas con discapacidad a que se refiere la normativa estatal reguladora del impuesto sobre la renta de las personas físicas.

3\. La base máxima anual conjunta de las deducciones por rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para personas con discapacidad, reguladas en las letras a) y d) de la disposición transitoria primera, se establece en 9.040 euros.

4\. A los efectos de la aplicación de las deducciones previstas en la disposición transitoria primera, tendrá la consideración de «joven» aquel contribuyente que no haya cumplido los 36 años de edad a la finalización del periodo impositivo. Asimismo, para tener la condición de «persona con discapacidad» deberán cumplirse los requisitos establecidos en el artículo 72.1 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero.
```

## 1. Regla que este fichero deduce a mano del texto

### 1.1 Las dos fórmulas

```
# Común a los dos scopes (DT 2.ª 2, con el suelo de ADR 003 §4.1 en la resta):
maximum_base   = max($0.00, 9.040,00 - state_home_investment_deduction_base)
deduction_base = min(amounts_satisfied, maximum_base)

# DT 1.ª a) — rehabilitación (7 % / 5 % / 2 %):
applicable_rate = 7% si young_taxpayer y income_limit_met
                = 5% si young_taxpayer
                = 2% en el resto de contribuyentes
transitional_rehabilitation_deduction      = max($0.00, applicable_rate × deduction_base)
transitional_rehabilitation_deduction_base = deduction_base

# DT 1.ª b) — adquisición o construcción (5 % / 3 %, y nada para el resto):
applicable_rate = 5% si young_taxpayer y income_limit_met
                = 3% si young_taxpayer
                = 0% en el resto de contribuyentes
transitional_acquisition_deduction = max($0.00, applicable_rate × deduction_base)

# DT 2.ª 4 — «joven»: edad a accrual_date < 36 años
```

Tres consecuencias del texto que separan los dos *scope* y que ningún caso de este fichero mezcla:

- La letra a) tiene un tipo residual del **2 %** para «el resto de contribuyentes»; la letra b) **no**:
  su párrafo primero habla solo de «los jóvenes» y no hay punto que dé derecho a los demás, de modo
  que un contribuyente no joven deduce **cero** por adquisición (§14) y, en cambio, sigue deduciendo
  el 2 % por rehabilitación (§4).
- El 7 % de a).2.º y el 5 % de b).2.º exigen el límite de base liquidable que la letra común
  (W2-LR-03) entrega ya resuelto en `income_limit_met`. Ese límite es doble en el texto —base
  liquidable general de 18.030 euros en individual o 30.050 en conjunta **y** base liquidable del
  ahorro de 1.800 euros— y se consume aquí como un único booleano (§10).
- La base máxima de la DT 2.ª 2 es la misma para las dos letras: la fija en 9.040 euros minorados en
  la base estatal, y la DT 2.ª 3 fija la de rehabilitación en 9.040 euros de base conjunta con la
  deducción por obras de adecuación. La spec congelada aplica la misma resta de la DT 2.ª 2 a los dos
  *scope*, y este fichero lo prueba en §6 y §15 con los mismos tres puntos de frontera.

### 1.2 La cadena de excepciones de la letra a): 7 % sobre 5 %, y 5 % sobre 2 %

Los tres porcentajes de a) son incompatibles entre sí (Manual de Renta 2025) y la `catala-metadata`
congelada los resuelve con `label`/`exception` dentro del *scope*: 2.º (7 %) prevalece sobre 1.º (5 %)
y 1.º (5 %) sobre 3.º (2 %). La tabla de verdad de §5 fija las cuatro combinaciones de
(`young_taxpayer`, `income_limit_met`) con el mismo importe y la misma base, de modo que un módulo que
eligiera el tipo por otra vía —o que sumara porcentajes— falla en alguna de las cuatro filas:

| Joven | Límite de base liquidable | Tipo de a) | Deducción sobre $1,000.00 |
| :--- | :--- | ---: | ---: |
| sí | cumplido | 7 % | $70.00 |
| sí | no cumplido | 5 % | $50.00 |
| no | cumplido | 2 % | $20.00 |
| no | no cumplido | 2 % | $20.00 |

Y para la letra b):

| Joven | Límite de base liquidable | Tipo de b) | Deducción sobre $1,000.00 |
| :--- | :--- | ---: | ---: |
| sí | cumplido | 5 % | $50.00 |
| sí | no cumplido | 3 % | $30.00 |
| no | cumplido | no hay | $0.00 |
| no | no cumplido | no hay | $0.00 |

El 7 % de a) y el 5 % de b) no son acumulables entre sí dentro de un mismo *scope*: cada uno es un
tipo único de su letra y el llamador invoca los dos *scope* por separado. Este fichero no asevera
ninguna suma entre los dos.

### 1.3 El redondeo es único y hacia el céntimo

El porcentaje se arrastra en `decimal` y el producto se convierte a `money` una sola vez
(ADR 003 §3.c.1 y §3.d.1: redondeo al céntimo más próximo, mitad al alza y alejándose de cero). Los
casos de §2, §3, §4, §12 y §13 fijan los tres regímenes con los cuatro tipos:

| Tipo | Base | Producto exacto | Redondeo | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 7 % | $0.50 | 0,035 | mitad exacta, al alza | $0.04 |
| 7 % | $0.01 | 0,0007 | por debajo de medio céntimo | $0.00 |
| 5 % | $0.10 | 0,005 | mitad exacta, al alza | $0.01 |
| 5 % | $0.09 | 0,0045 | por debajo de medio céntimo | $0.00 |
| 5 % | $0.50 | 0,025 | mitad exacta, al alza | $0.03 |
| 2 % | $0.25 | 0,005 | mitad exacta, al alza | $0.01 |
| 3 % | $0.50 | 0,015 | mitad exacta, al alza | $0.02 |

### 1.4 La frontera de los 36 años (DT 2.ª 4)

«Tendrá la consideración de «joven» aquel contribuyente que **no haya cumplido** los 36 años de edad
a la finalización del periodo impositivo». La edad se mide en la fecha de devengo y el día del
trigésimo sexto cumpleaños ya no es joven. Los siete casos de §9 fijan las dos direcciones del
umbral, incluidos un 29 de febrero bisiesto y dos fines de mes:

| Nacimiento | Devengo | Edad | ¿Joven? | Tipo de a) | Deducción sobre $1,000.00 |
| :--- | :--- | ---: | :--- | ---: | ---: |
| 1 de enero de 1991 | 31 de diciembre de 2026 | 35 | sí | 7 % | $70.00 |
| 31 de diciembre de 1990 | 31 de diciembre de 2026 | 36 (el mismo día) | no | 2 % | $20.00 |
| 1 de enero de 1990 | 31 de diciembre de 2026 | 36 | no | 2 % | $20.00 |
| 30 de junio de 1990 | 30 de junio de 2026 | 36 (el mismo día) | no | 2 % | $20.00 |
| 1 de julio de 1990 | 30 de junio de 2026 | 35 | sí | 7 % | $70.00 |
| 29 de febrero de 1988 | 29 de febrero de 2024 | 36 (el mismo día) | no | 2 % | $20.00 |
| 1 de marzo de 1988 | 29 de febrero de 2024 | 35 | sí | 7 % | $70.00 |

La última fila es la que distingue el cómputo legal del cómputo por diferencia de años: 2024 − 1988 =
36, pero el trigésimo sexto cumpleaños es el 1 de marzo y el devengo es el 29 de febrero, así que el
contribuyente tiene 35 años y es joven.

### 1.5 Qué no puede probar este fichero y por qué

- **Residencia habitual, a efectos fiscales, en La Rioja**: la resuelve el llamador antes de invocar
  cualquier *scope* de la comunidad (ADR 006 §14); ninguno de los dos *scope* declara una entrada de
  residencia y aquí no se simula.
- **Haber satisfecho cantidades antes del 1 de enero de 2013, obras terminadas antes del 1 de enero de
  2017, deducción practicada en un periodo devengado antes de esa fecha con la salvedad del art.
  68.1.2.º y comprobación del patrimonio** (DT 1.ª a).4.º, b).3.º y DT 2.ª 1): son hechos del llamador
  en la spec congelada y no hay entrada que los represente.
- **Los dos límites de la base liquidable** (18.030 / 30.050 euros y 1.800 euros de ahorro) llegan
  destilados en `income_limit_met` desde `LaRiojaDeductionsIncomeLimits` (W2-LR-03); sus fronteras se
  prueban en el fichero de ese ticket y aquí solo se consume el booleano (§10).
- **No hay escala autonómica ni columna «cuota íntegra»**: este ticket no es un tramo de escala sino
  una deducción «a aplicar sobre la cuota íntegra autonómica» (encabezamiento de la DT 1.ª), de modo
  que ADR 003 §1.2 no tiene aquí ninguna tabla que contrastar; la escala riojana es el ticket
  `LaRioja_scale`.
- **No hay listas, ni divisores, ni reparto entre cotitulares** en ninguna de las dos interfaces: por
  eso la clase `empty_and_singleton_list` no es aplicable. La clase `zero_divisor` se cubre con el
  único campo de la interfaz cuyo nombre contiene una base, `state_home_investment_deduction_base`,
  llevado a `$0.00` en §6 y §15 (y es además el punto que deja la base máxima íntegra: 9.040,00 −
  0,00 = 9.040,00). El ticket declara como divisor propio `taxpayers_sharing_deduction`, que **no
  existe en esta interfaz**; queda anotado en el cierre JSON.

### 1.6 La base consumida de la letra a) y la DT 2.ª 3

`transitional_rehabilitation_deduction_base` es la base que la deducción ha consumido, y la DT 2.ª 3
la necesita para descontarla de la base conjunta de 9.040 euros de la deducción por obras de
adecuación para personas con discapacidad (W2-LR-15). Los casos de §7 fijan que es
`min(amounts_satisfied, maximum_base)` —no el resultado de la deducción— y que no depende del tipo:
en §7.4 un contribuyente no joven consume la misma base que un joven. Con la base estatal a `$0.00`
la base consumida nunca supera 9.040,00 (§7.2), que es el techo que la DT 2.ª 3 presupone.

## 2. El tipo del 7 % (joven con el límite de base liquidable cumplido)

`income_limit_met` es `true` en toda la sección; nacimiento 15 de junio de 1995 y devengo 31 de
diciembre de 2026 (31 años). Base estatal de la DT 18.ª LIRPF: `$0.00`, luego la base máxima es
9.040,00 y solo acota `amounts_satisfied`.

| Cantidades satisfechas | 7 % exacto | Redondeo al céntimo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0,0000 | cero | $0.00 |
| 0,01 | 0,0007 | por debajo de medio céntimo | $0.00 |
| 0,50 | 0,0350 | mitad exacta, al alza | $0.04 |
| 1.000,00 | 70,0000 | exacto | $70.00 |
| 1.234,56 | 86,4192 | por encima de medio céntimo | $86.42 |
| 9.039,99 | 632,7993 | por encima de medio céntimo | $632.80 |
| 9.040,00 | 632,8000 | exacto | $632.80 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Zero_Amounts:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Zero_Amounts:
  # Punto $0 del umbral: 7 % × 0,00 = 0,00, y el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.amounts_satisfied equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_One_Cent:
  # Punto $0.01: 7 % × 0,01 = 0,0007, que no llega a medio céntimo → $0.00 (no $0.01).
  definition result.amounts_satisfied equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Half_Cent_Up:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Half_Cent_Up:
  # 7 % × 0,50 = 0,035 exactos: la mitad se va al alza → $0.04 (truncar daría $0.03).
  definition result.amounts_satisfied equals $0.50
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.04
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_One_Thousand:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_One_Thousand:
  # DT 1.ª a).2.º: 7 % × 1.000,00 = 70,00, y la base consumida es 1.000,00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
  assertion result.transitional_rehabilitation_deduction_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Rounds_Up_1234_56:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Rounds_Up_1234_56:
  # 7 % × 1.234,56 = 86,4192 → $86.42 (un solo redondeo al final, ADR 003 §3.d.1).
  definition result.amounts_satisfied equals $1,234.56
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $86.42
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Base_Max_Minus_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Base_Max_Minus_One_Cent:
  # u − 0,01 de la base máxima de la DT 2.ª 2: 7 % × 9.039,99 = 632,7993 → $632.80.
  definition result.amounts_satisfied equals $9,039.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Base_Max_Exact:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate7_Base_Max_Exact:
  # u: 7 % × 9.040,00 = 632,80 exactos; la base consumida es 9.040,00 y no más.
  definition result.amounts_satisfied equals $9,040.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
  assertion result.transitional_rehabilitation_deduction_base = $9,040.00
```

## 3. El tipo del 5 % (joven sin el límite de base liquidable)

`income_limit_met` es `false`: el contribuyente es joven pero su base liquidable general o la del
ahorro supera el límite de a).2.º, así que aplica el 5 % de a).1.º. Base estatal `$0.00`.

| Cantidades satisfechas | 5 % exacto | Redondeo al céntimo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,09 | 0,0045 | por debajo de medio céntimo | $0.00 |
| 0,10 | 0,0050 | mitad exacta, al alza | $0.01 |
| 0,50 | 0,0250 | mitad exacta, al alza | $0.03 |
| 1.000,00 | 50,0000 | exacto | $50.00 |
| 1.234,49 | 61,7245 | por debajo de medio céntimo | $61.72 |
| 1.234,51 | 61,7255 | por encima de medio céntimo | $61.73 |
| 9.039,99 | 451,9995 | por encima de medio céntimo | $452.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Nine_Cents_Below_Half_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Nine_Cents_Below_Half_Cent:
  # 5 % × 0,09 = 0,0045, por debajo de medio céntimo → $0.00.
  definition result.amounts_satisfied equals $0.09
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Ten_Cents_Half_Cent_Up:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Ten_Cents_Half_Cent_Up:
  # 5 % × 0,10 = 0,0050 exactos: mitad al alza → $0.01 (ADR 003 §3.d.4).
  definition result.amounts_satisfied equals $0.10
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Fifty_Cents_Half_Cent_Up:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Fifty_Cents_Half_Cent_Up:
  # 5 % × 0,50 = 0,0250 exactos → $0.03 (truncar daría $0.02).
  definition result.amounts_satisfied equals $0.50
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_One_Thousand:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_One_Thousand:
  # DT 1.ª a).1.º: joven que no cumple el límite de base liquidable → 5 % × 1.000,00 = $50.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Rounds_Down_1234_49:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Rounds_Down_1234_49:
  # 5 % × 1.234,49 = 61,7245 → $61.72 y no $61.73.
  definition result.amounts_satisfied equals $1,234.49
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $61.72
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Rounds_Up_1234_51:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Rounds_Up_1234_51:
  # 5 % × 1.234,51 = 61,7255 → $61.73.
  definition result.amounts_satisfied equals $1,234.51
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $61.73
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Base_Max_Minus_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate5_Base_Max_Minus_One_Cent:
  # u − 0,01 de la base máxima: 5 % × 9.039,99 = 451,9995 → $452.00 (el redondeo lleva al valor).
  definition result.amounts_satisfied equals $9,039.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $452.00
```

## 4. El tipo del 2 % (el resto de contribuyentes, DT 1.ª a).3.º)

El contribuyente no es joven (nacimiento 15 de junio de 1985, 41 años al devengo). El 2 % se aplica
también cuando `income_limit_met` es `true`: el 7 % de a).2.º está reservado a «los jóvenes», de modo
que el booleano es irrelevante para quien no lo es.

| Cantidades satisfechas | 2 % exacto | Redondeo al céntimo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,01 | 0,0002 | por debajo de medio céntimo | $0.00 |
| 0,25 | 0,0050 | mitad exacta, al alza | $0.01 |
| 1.000,00 | 20,0000 | exacto | $20.00 |
| 20.000,00 | base acotada en 9.040,00 → 180,8000 | exacto | $180.80 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_One_Cent:
  # 2 % × 0,01 = 0,0002 → $0.00.
  definition result.amounts_satisfied equals $0.01
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_Quarter_Half_Cent_Up:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_Quarter_Half_Cent_Up:
  # 2 % × 0,25 = 0,0050 exactos → $0.01.
  definition result.amounts_satisfied equals $0.25
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_Not_Young_With_Income_Limit:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_Not_Young_With_Income_Limit:
  # El límite de base liquidable cumplido no da el 7 % a quien no es joven: «El resto de
  # contribuyentes ... podrán deducirse el 2 %» → 2 % × 1.000,00 = $20.00 (no $70.00).
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_Beyond_Base_Max:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Rate2_Beyond_Base_Max:
  # 20.000,00 satisfechos, base máxima 9.040,00: 2 % × 9.040,00 = 180,80 → $180.80 (no $400.00).
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $180.80
  assertion result.transitional_rehabilitation_deduction_base = $9,040.00
```

## 5. La cadena de excepciones: 7 % sobre 5 %, y 5 % sobre 2 %

Los cuatro casos usan el mismo importe (`$1,000.00`) y la misma base estatal (`$0.00`) y solo cambian
los dos hechos que deciden el tipo. Un módulo que sumara los porcentajes, que aplicara el 7 % sin ser
joven o que diera el 5 % a quien cumple el límite falla en al menos una fila.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Chain_Young_Income_Limit_Seven_Percent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Chain_Young_Income_Limit_Seven_Percent:
  # Joven y límite cumplido: a).2.º prevalece sobre a).1.º → 7 % × 1.000,00 = $70.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Chain_Young_No_Income_Limit_Five_Percent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Chain_Young_No_Income_Limit_Five_Percent:
  # Joven sin el límite: a).1.º prevalece sobre a).3.º → 5 % × 1.000,00 = $50.00 (no $20.00).
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Chain_Not_Young_Income_Limit_Two_Percent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Chain_Not_Young_Income_Limit_Two_Percent:
  # No joven con el límite cumplido: solo queda a).3.º → 2 % × 1.000,00 = $20.00 (no $70.00).
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Chain_Not_Young_No_Income_Limit_Two_Percent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Chain_Not_Young_No_Income_Limit_Two_Percent:
  # No joven sin el límite: el mismo 2 % → $20.00. Es la fila que separa «resto de contribuyentes»
  # (a).3.º, por no ser joven) de «joven que no cumple el límite» (a).1.º, 5 %).
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $20.00
```

## 6. Frontera de la base máxima de la DT 2.ª 2 en rehabilitación: u = $9,040.00

La base máxima se mueve con la base estatal de la DT 18.ª LIRPF:
`maximum_base = max($0.00, $9,040.00 - state_home_investment_deduction_base)`. Los tres puntos de la
frontera se dan sobre la base estatal, con `$20,000.00` satisfechos (muy por encima de cualquier base
máxima) y el 7 %.

| Base estatal | Base máxima | Base consumida | 7 % | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 0,00 | 9.040,00 | 9.040,00 | 632,8000 | $632.80 |
| 0,01 | 9.039,99 | 9.039,99 | 632,7993 | $632.80 |
| 9.039,99 (u−0,01) | 0,01 | 0,01 | 0,0007 | $0.00 |
| 9.040,00 (u) | 0,00 | 0,00 | 0,0000 | $0.00 |
| 9.040,01 (u+0,01) | −0,01, suelo $0.00 | 0,00 | 0,0000 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Max_With_Zero_State_Base:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Max_With_Zero_State_Base:
  # Base estatal de la DT 18.ª LIRPF a $0.00 (cero sobre el campo de la interfaz cuyo nombre
  # contiene una base, clase `zero_divisor`): la base máxima íntegra son 9.040,00 y
  # 7 % × 9.040,00 = $632.80.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
  assertion result.transitional_rehabilitation_deduction_base = $9,040.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_One_Cent:
  # Un céntimo de base estatal deja la base máxima en 9.039,99: 7 % × 9.039,99 = 632,7993 →
  # $632.80, y la base consumida es 9.039,99 y no 9.040,00 (la frontera se ve por dentro).
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.01
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $632.80
  assertion result.transitional_rehabilitation_deduction_base = $9,039.99
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_Max_Minus_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_Max_Minus_One_Cent:
  # u − 0,01 de la base estatal: 9.040,00 − 9.039,99 = 0,01 de base máxima y
  # 7 % × 0,01 = 0,0007 → $0.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $9,039.99
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_Exact_No_Base_Left:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_Exact_No_Base_Left:
  # u: la base estatal consume íntegramente los 9.040,00 («minorar la cantidad de 9.040 euros en
  # aquellas cantidades que constituyan ... la base de la deducción por inversión en vivienda
  # habitual»): base máxima 0,00 y deducción $0.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $9,040.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_Plus_One_Cent_Floor:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_State_Base_Plus_One_Cent_Floor:
  # u + 0,01: la resta da −0,01 y el suelo de ADR 003 §4.1 la lleva a $0.00; una base negativa no
  # genera deducción ni base consumida negativa.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $9,040.01
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.00
```

## 7. La base consumida de la letra a) (DT 2.ª 3)

`transitional_rehabilitation_deduction_base` es `min(amounts_satisfied, maximum_base)`: la base que la
deducción ha consumido para que W2-LR-15 la reste de la base conjunta de 9.040 euros.

| Cantidades satisfechas | Base estatal | Base máxima | Base consumida | Deducción | Esperado |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5.000,00 | 0,00 | 9.040,00 | 5.000,00 | 7 % → 350,00 | $350.00 y $5,000.00 |
| 20.000,00 | 4.000,00 | 5.040,00 | 5.040,00 | 7 % → 352,80 | $352.80 y $5,040.00 |
| 3.000,00 | 9.039,99 | 0,01 | 0,01 | 7 % → 0,0007 | $0.00 y $0.01 |
| 1.000,00 (no joven) | 0,00 | 9.040,00 | 1.000,00 | 2 % → 20,00 | $20.00 y $1,000.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Below_Maximum:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Below_Maximum:
  # Base consumida = min(5.000,00, 9.040,00) = 5.000,00 y 7 % × 5.000,00 = $350.00.
  definition result.amounts_satisfied equals $5,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $350.00
  assertion result.transitional_rehabilitation_deduction_base = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Capped_By_State_Base:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Capped_By_State_Base:
  # Base estatal 4.000,00 → base máxima 5.040,00; con 20.000,00 satisfechos la base consumida es
  # 5.040,00 y 7 % × 5.040,00 = 352,80 → $352.80.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $4,000.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $352.80
  assertion result.transitional_rehabilitation_deduction_base = $5,040.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Almost_Exhausted:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Almost_Exhausted:
  # Base máxima 0,01: la base consumida es 0,01 (no 0,00) aunque la deducción sea $0.00, porque el
  # min se calcula sobre la base y no sobre el resultado redondeado.
  definition result.amounts_satisfied equals $3,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $9,039.99
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
  assertion result.transitional_rehabilitation_deduction_base = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Independent_Of_Rate:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Base_Consumed_Independent_Of_Rate:
  # Contribuyente no joven con 1.000,00 satisfechos: la base consumida es la misma que la de un
  # joven (1.000,00) y solo cambia la deducción, 2 % × 1.000,00 = $20.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $20.00
  assertion result.transitional_rehabilitation_deduction_base = $1,000.00
```

## 8. Importes negativos: el suelo $0 (clase negative_money)

`amounts_satisfied` es un `money` que llega del llamador y puede llegar negativo (correcciones o
atribuciones rectificadas); ADR 003 §4.1 exige el suelo `$0` en toda deducción. Un módulo sin suelo
devolvería la deducción en negativo. Solo se asevera la deducción: la spec congelada no dice si
`deduction_base` se acota también en `$0`, y esa ambigüedad queda anotada en el cierre JSON.

| Cantidades satisfechas | Producto con el tipo aplicable | Regla | Esperado |
| ---: | ---: | :--- | ---: |
| −0,01 | 7 % → −0,0007 | suelo | $0.00 |
| −1.234,56 | 7 % → −86,4192 | suelo | $0.00 |
| −20.000,00 | 7 % → −1.400,00 (base estatal 4.000,00) | suelo | $0.00 |
| −1.234,56 | 2 % → −24,6912 | suelo | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_One_Cent:
  # Importe negativo literal mínimo: 7 % × (−0,01) = −0,0007 → el suelo de ADR 003 §4.1 da $0.00.
  definition result.amounts_satisfied equals -$0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_Regular_Amount:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_Regular_Amount:
  # Importe negativo literal: 7 % × (−1.234,56) = −86,4192 → $0.00, no −$86.42.
  definition result.amounts_satisfied equals -$1,234.56
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_With_Capped_Base:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_With_Capped_Base:
  # La base máxima acotada (9.040,00 − 4.000,00 = 5.040,00) no levanta el suelo:
  # 7 % × (−20.000,00) = −1.400,00 → $0.00.
  definition result.amounts_satisfied equals -$20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $4,000.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_Not_Young:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Negative_Not_Young:
  # El suelo no depende del tipo: 2 % × (−1.234,56) = −24,6912 → $0.00.
  definition result.amounts_satisfied equals -$1,234.56
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $0.00
```

## 9. Frontera de los 36 años y fechas límite (clase boundary_dates)

Todos los casos de la sección usan `$1,000.00` satisfechos, base estatal `$0.00` e
`income_limit_met` a `true`, de modo que el único hecho que cambia el resultado es la edad: joven →
7 % → `$70.00`; no joven → 2 % → `$20.00`.

| Nacimiento | Devengo | Edad | Tipo | Esperado |
| :--- | :--- | ---: | ---: | ---: |
| 1 de enero de 1991 | 31 de diciembre de 2026 | 35 | 7 % | $70.00 |
| 31 de diciembre de 1990 | 31 de diciembre de 2026 | 36 el mismo día | 2 % | $20.00 |
| 1 de enero de 1990 | 31 de diciembre de 2026 | 36 | 2 % | $20.00 |
| 30 de junio de 1990 | 30 de junio de 2026 | 36 el mismo día | 2 % | $20.00 |
| 1 de julio de 1990 | 30 de junio de 2026 | 35 | 7 % | $70.00 |
| 29 de febrero de 1988 | 29 de febrero de 2024 | 36 el mismo día | 2 % | $20.00 |
| 1 de marzo de 1988 | 29 de febrero de 2024 | 35 | 7 % | $70.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Five_Is_Young:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Five_Is_Young:
  # Nacido el 1 de enero de 1991: cumple 35 el 1 de enero de 2026 y el devengo es el 31 de diciembre
  # de 2026 → 35 años → «no haya cumplido los 36» → joven → 7 % × 1.000,00 = $70.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_On_Accrual_Not_Young:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_On_Accrual_Not_Young:
  # Nacido el 31 de diciembre de 1990: cumple 36 el mismo día del devengo (31 de diciembre de 2026),
  # «a la finalización del periodo impositivo» → no es joven → 2 % × 1.000,00 = $20.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_In_January:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_In_January:
  # Nacido el 1 de enero de 1990: cumple 36 el 1 de enero de 2026, dentro del período → no joven.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_On_Month_End_Accrual:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_On_Month_End_Accrual:
  # Nacido el 30 de junio de 1990 (fin de mes) y devengo el 30 de junio de 2026 (fin de mes): el
  # trigésimo sexto cumpleaños cae en el devengo → no joven → $20.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Five_On_Month_End_Accrual:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Five_On_Month_End_Accrual:
  # Nacido el 1 de julio de 1990 con devengo el 30 de junio de 2026: el trigésimo sexto cumpleaños
  # es un día después → 35 años → joven → $70.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-07-01|
  definition result.accrual_date equals |2026-06-30|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_Leap_Birth_And_Accrual:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Thirty_Six_Leap_Birth_And_Accrual:
  # Nacido el 29 de febrero de 1988 (bisiesto) y devengo el 29 de febrero de 2024 (bisiesto): el
  # trigésimo sexto cumpleaños existe (2024-02-29) y cae en el devengo → no joven → $20.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Between_Birthdays_Is_Young:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Age_Between_Birthdays_Is_Young:
  # Nacido el 1 de marzo de 1988 con devengo el 29 de febrero de 2024: 2024 − 1988 = 36 por
  # diferencia de años, pero el trigésimo sexto cumpleaños es el 1 de marzo y aún no ha llegado →
  # 35 años → joven → $70.00. Un cómputo por diferencia de años devolvería $20.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-03-01|
  definition result.accrual_date equals |2024-02-29|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

## 10. Los límites de base liquidable de a).2.º: $1,800.00 de base del ahorro

El texto exige dos cosas para el 7 %: «cuya base liquidable general ... no exceda de 18.030 euros en
tributación individual o de 30.050 euros en tributación conjunta, **siempre que** la base liquidable
del ahorro ... no supere los 1.800 euros». Las dos llegan destiladas en `income_limit_met`
(W2-LR-03), porque ninguna de las dos es una entrada de estos *scope*; sus tres puntos de frontera se
prueban en el fichero de aquel ticket. Aquí se consume el booleano y se fija qué produce cada lado:

| Base liquidable del ahorro | `income_limit_met` | Tipo de a).2.º | Deducción sobre $1,000.00 |
| ---: | :--- | ---: | ---: |
| $1,799.99 (u−0,01) | `true` | 7 % | $70.00 |
| $1,800.00 (u) | `true` | 7 % | $70.00 |
| $1,800.01 (u+0,01) | `false` | 5 % | $50.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Savings_Base_Below_Limit:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Savings_Base_Below_Limit:
  # u − 0,01 de la base liquidable del ahorro (1.799,99) y base liquidable general de 17.000,00:
  # income_limit_met = true → 7 % × 1.000,00 = $70.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Savings_Base_Exact_Limit:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Savings_Base_Exact_Limit:
  # u: «no supere los 1.800 euros» incluye los 1.800,00 exactos → income_limit_met = true →
  # 7 % × 1.000,00 = $70.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Savings_Base_One_Cent_Over_Limit:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Savings_Base_One_Cent_Over_Limit:
  # u + 0,01: 1.800,01 de base liquidable del ahorro supera el límite → income_limit_met = false
  # y el joven cae al 5 % de a).1.º → $50.00 (no $70.00).
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $50.00
```

## 11. filing_mode no altera el resultado

La DT 1.ª a).2.º distingue el umbral de 18.030 euros en tributación individual del de 30.050 en
conjunta, pero esa distinción viaja ya resuelta en `income_limit_met`; el modo de declaración no
cambia el tipo ni la base, de modo que las dos declaraciones del mismo contribuyente con los mismos
hechos dan el mismo importe. El reparto entre cónyuges («las cantidades efectivamente invertidas por
ellos», nota de la letra b) es un hecho del llamador: `amounts_satisfied` llega ya atribuido.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Filing_Mode_Individual:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Filing_Mode_Individual:
  # Declaración individual, joven con el límite cumplido: 7 % × 1.000,00 = $70.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Individual
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Filing_Mode_Joint_Same_Result:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Filing_Mode_Joint_Same_Result:
  # Los mismos hechos en declaración conjunta: 7 % × 1.000,00 = $70.00, idéntico a la individual.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Joint
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_rehabilitation_deduction = $70.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Rehab_Filing_Mode_Joint_Two_Thousand:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalRehabilitationDeduction
scope Test_Oracle_LaRioja_W2LR14_Rehab_Filing_Mode_Joint_Two_Thousand:
  # Conjunta, joven sin el límite (base liquidable general de 40.000,00 > 30.050,00): 5 % ×
  # 2.000,00 = $100.00. El importe es el total de la declaración, sin reparto por cónyuge.
  definition result.amounts_satisfied equals $2,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.filing_mode equals Joint
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_rehabilitation_deduction = $100.00
```

## 12. Adquisición o construcción: el tipo del 5 % (joven con el límite)

`LaRiojaTransitionalAcquisitionDeduction` no recibe `filing_mode`. Base estatal `$0.00` salvo donde se
indica.

| Cantidades satisfechas | Base consumida | 5 % exacto | Esperado |
| ---: | ---: | ---: | ---: |
| 0,00 | 0,00 | 0,0000 | $0.00 |
| 0,01 | 0,01 | 0,0005 | $0.00 |
| 0,10 | 0,10 | 0,0050 | $0.01 |
| 1.000,00 | 1.000,00 | 50,0000 | $50.00 |
| 9.039,99 | 9.039,99 | 451,9995 | $452.00 |
| 20.000,00 | 9.040,00 | 452,0000 | $452.00 |
| 20.000,00 (base estatal 4.000,00) | 5.040,00 | 252,0000 | $252.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Zero_Amounts:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Zero_Amounts:
  # Punto $0: 5 % × 0,00 = 0,00.
  definition result.amounts_satisfied equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_One_Cent:
  # Punto $0.01: 5 % × 0,01 = 0,0005 → $0.00.
  definition result.amounts_satisfied equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Ten_Cents_Half_Cent_Up:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Ten_Cents_Half_Cent_Up:
  # 5 % × 0,10 = 0,0050 exactos → $0.01.
  definition result.amounts_satisfied equals $0.10
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_One_Thousand:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_One_Thousand:
  # DT 1.ª b).2.º: joven con el límite → 5 % × 1.000,00 = $50.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Base_Max_Minus_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Base_Max_Minus_One_Cent:
  # u − 0,01 de la base máxima: 5 % × 9.039,99 = 451,9995 → $452.00.
  definition result.amounts_satisfied equals $9,039.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Base_Max_Exact_ADR006_Section15:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Base_Max_Exact_ADR006_Section15:
  # Control de ADR 006 §15 («9.040,00 × 5 % = 452,00»): 20.000,00 satisfechos con la base estatal a
  # $0.00 → base máxima 9.040,00 → 5 % × 9.040,00 = $452.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Capped_By_State_Base:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate5_Capped_By_State_Base:
  # Base estatal 4.000,00 → base máxima 5.040,00 → 5 % × 5.040,00 = 252,00 → $252.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $4,000.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $252.00
```

## 13. Adquisición o construcción: el tipo del 3 % (joven sin el límite)

`income_limit_met` es `false`: el joven aplica el 3 % de b).1.º. Base estatal `$0.00` salvo donde se
indica.

| Cantidades satisfechas | Base consumida | 3 % exacto | Esperado |
| ---: | ---: | ---: | ---: |
| 0,50 | 0,50 | 0,0150 | $0.02 |
| 1.000,00 | 1.000,00 | 30,0000 | $30.00 |
| 1.234,49 | 1.234,49 | 37,0347 | $37.03 |
| 1.234,50 | 1.234,50 | 37,0350 | $37.04 |
| 20.000,00 | 9.040,00 | 271,2000 | $271.20 |
| 20.000,00 (base estatal 9.039,99) | 0,01 | 0,0003 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Fifty_Cents_Half_Cent_Up:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Fifty_Cents_Half_Cent_Up:
  # 3 % × 0,50 = 0,0150 exactos: mitad al alza → $0.02 (truncar daría $0.01).
  definition result.amounts_satisfied equals $0.50
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_One_Thousand:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_One_Thousand:
  # DT 1.ª b).1.º: joven que no cumple el límite → 3 % × 1.000,00 = $30.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Rounds_Down_1234_49:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Rounds_Down_1234_49:
  # 3 % × 1.234,49 = 37,0347 → $37.03.
  definition result.amounts_satisfied equals $1,234.49
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $37.03
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Rounds_Up_1234_50:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Rounds_Up_1234_50:
  # 3 % × 1.234,50 = 37,0350 exactos: mitad al alza → $37.04 (un céntimo más que el caso anterior
  # con un céntimo más de base).
  definition result.amounts_satisfied equals $1,234.50
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $37.04
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Base_Max_Exact_ADR006_Section15:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Base_Max_Exact_ADR006_Section15:
  # Control de ADR 006 §15 («9.040,00 × 3 % = 271,20»): 20.000,00 satisfechos, base estatal $0.00
  # → base máxima 9.040,00 → 3 % × 9.040,00 = $271.20.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $271.20
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Base_Almost_Exhausted:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Rate3_Base_Almost_Exhausted:
  # Base estatal 9.039,99 → base máxima 0,01 → 3 % × 0,01 = 0,0003 → $0.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $9,039.99
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $0.00
```

## 14. Adquisición o construcción: sin deducción para quien no es joven

La letra b) solo da derecho a «los jóvenes» y no tiene un punto residual como el 3.º de la letra a):
un contribuyente no joven deduce cero por adquisición, aunque cumpla el límite de base liquidable.
Este es el contraste más importante entre los dos *scope* del ticket.

| Joven | `income_limit_met` | Cantidades satisfechas | Esperado |
| :--- | :--- | ---: | ---: |
| no | `true` | 1.000,00 | $0.00 |
| no | `false` | 20.000,00 | $0.00 |
| no (36 años el día del devengo) | `true` | 1.000,00 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Not_Young_No_Deduction:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Not_Young_No_Deduction:
  # No joven con el límite cumplido: la letra b) no le da ningún porcentaje → $0.00 (en la letra a)
  # el mismo contribuyente deduciría el 2 %).
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Not_Young_No_Deduction_Beyond_Base:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Not_Young_No_Deduction_Beyond_Base:
  # No joven sin el límite y con 20.000,00 satisfechos: $0.00, ni el 3 %, ni el 5 %, ni el 2 % de
  # la letra a).
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1985-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Thirty_Six_On_Accrual_No_Deduction:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Thirty_Six_On_Accrual_No_Deduction:
  # Nacido el 31 de diciembre de 1990 y devengo el 31 de diciembre de 2026: cumple 36 el mismo día
  # → no joven → $0.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

## 15. Frontera de la base máxima de la DT 2.ª 2 en adquisición: u = $9,040.00

La misma resta que en rehabilitación, con el mismo punto de partida (base estatal a `$0.00`, que es
también la evidencia de `zero_divisor` sobre el único campo con «base» en el nombre) y los tres puntos
de la frontera. `$20,000.00` satisfechos y joven con el límite (5 %).

| Base estatal | Base máxima | Base consumida | 5 % | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 0,00 | 9.040,00 | 9.040,00 | 452,0000 | $452.00 |
| 0,01 | 9.039,99 | 9.039,99 | 451,9995 | $452.00 |
| 9.039,99 (u−0,01) | 0,01 | 0,01 | 0,0005 | $0.00 |
| 9.040,00 (u) | 0,00 | 0,00 | 0,0000 | $0.00 |
| 9.040,01 (u+0,01) | −0,01, suelo $0.00 | 0,00 | 0,0000 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Base_Max_With_Zero_State_Base:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Base_Max_With_Zero_State_Base:
  # Base estatal de la DT 18.ª LIRPF a $0.00 (clase `zero_divisor` sobre el campo con «base» en el
  # nombre): base máxima íntegra de 9.040,00 y 5 % × 9.040,00 = $452.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_One_Cent:
  # Un céntimo de base estatal deja la base máxima en 9.039,99:
  # 5 % × 9.039,99 = 451,9995 → $452.00 (el redondeo lleva al mismo valor que la base íntegra).
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.01
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $452.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_Max_Minus_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_Max_Minus_One_Cent:
  # u − 0,01 de la base estatal: 0,01 de base máxima y 5 % × 0,01 = 0,0005 → $0.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $9,039.99
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_Exact_No_Base_Left:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_Exact_No_Base_Left:
  # u: 9.040,00 − 9.040,00 = 0,00 de base máxima → $0.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $9,040.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_Plus_One_Cent_Floor:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_State_Base_Plus_One_Cent_Floor:
  # u + 0,01: la resta da −0,01 y el suelo de ADR 003 §4.1 la lleva a $0.00 → $0.00.
  definition result.amounts_satisfied equals $20,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $9,040.01
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

## 16. Adquisición o construcción: importes negativos y fechas límite

| Caso | Cantidades satisfechas | Nacimiento / devengo | Esperado |
| :--- | ---: | :--- | ---: |
| negativo mínimo | −0,01 | 1995-06-15 / 2026-12-31 | $0.00 |
| negativo ordinario | −1.234,56 | 1995-06-15 / 2026-12-31 | $0.00 |
| joven con 35 años en bisiesto | 1.000,00 | 1988-03-01 / 2024-02-29 | $30.00 |
| 36 años en fin de mes | 1.000,00 | 1990-01-01 / 2026-01-31 | $0.00 |
| joven con 35 años en fin de mes | 1.000,00 | 1991-01-31 / 2026-01-31 | $50.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Negative_One_Cent:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Negative_One_Cent:
  # Importe negativo literal mínimo: 5 % × (−0,01) = −0,0005 → suelo de ADR 003 §4.1 → $0.00.
  definition result.amounts_satisfied equals -$0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Negative_Regular_Amount:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Negative_Regular_Amount:
  # Importe negativo literal: 5 % × (−1.234,56) = −61,728 → $0.00, no −$61.73.
  definition result.amounts_satisfied equals -$1,234.56
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Young_Leap_Birth_Day_Before_Accrual:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Young_Leap_Birth_Day_Before_Accrual:
  # Nacido el 1 de marzo de 1988 con devengo el 29 de febrero de 2024 (bisiesto): el trigésimo sexto
  # cumpleaños aún no ha llegado → 35 años → joven sin el límite → 3 % × 1.000,00 = $30.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-03-01|
  definition result.accrual_date equals |2024-02-29|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals false
  assertion result.transitional_acquisition_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Thirty_Six_On_Month_End_Accrual:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Thirty_Six_On_Month_End_Accrual:
  # Nacido el 1 de enero de 1990 con devengo el 31 de enero de 2026 (fin de mes): cumple 36 el 1 de
  # enero de 2026 → no joven → $0.00 (con 35 años habría sido el 5 %, $50.00).
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-01-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR14_Acq_Thirty_Five_On_Month_End_Accrual:
  output result scope LaRioja_transitional_home_deductions.LaRiojaTransitionalAcquisitionDeduction
scope Test_Oracle_LaRioja_W2LR14_Acq_Thirty_Five_On_Month_End_Accrual:
  # Nacido el 31 de enero de 1991 (fin de mes) con devengo el 31 de enero de 2026 (fin de mes):
  # cumple 35 justo en el devengo → joven con el límite → 5 % × 1.000,00 = $50.00.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-31|
  definition result.accrual_date equals |2026-01-31|
  definition result.state_home_investment_deduction_base equals $0.00
  definition result.income_limit_met equals true
  assertion result.transitional_acquisition_deduction = $50.00
```

## 17. Tabla de cobertura de umbrales y clases de entrada

| Umbral del BOE | Valor | u−0,01 | u | u+0,01 | Sección |
| :--- | ---: | :--- | :--- | :--- | :--- |
| Base máxima de la DT 2.ª 2, vista desde la base estatal | $9,040.00 | `..._Rehab_State_Base_Max_Minus_One_Cent` | `..._Rehab_State_Base_Exact_No_Base_Left` | `..._Rehab_State_Base_Plus_One_Cent_Floor` | §6 |
| La misma frontera en adquisición | $9,040.00 | `..._Acq_State_Base_Max_Minus_One_Cent` | `..._Acq_State_Base_Exact_No_Base_Left` | `..._Acq_State_Base_Plus_One_Cent_Floor` | §15 |
| Base máxima, vista desde las cantidades satisfechas | $9,040.00 | `..._Rehab_Rate7_Base_Max_Minus_One_Cent` | `..._Rehab_Rate7_Base_Max_Exact` | `..._Acq_Rate5_Base_Max_Exact_ADR006_Section15` | §2, §12 |
| Base liquidable del ahorro (delegada en W2-LR-03) | $1,800.00 | `..._Rehab_Savings_Base_Below_Limit` | `..._Rehab_Savings_Base_Exact_Limit` | `..._Rehab_Savings_Base_One_Cent_Over_Limit` | §10 |
| Edad de «joven» (DT 2.ª 4) | 36 años | `..._Rehab_Age_Thirty_Five_Is_Young` | `..._Rehab_Age_Thirty_Six_On_Accrual_Not_Young` | `..._Rehab_Age_Thirty_Six_In_January` | §9 |
| Suelo de la deducción | $0.00 | `..._Rehab_Negative_One_Cent` | `..._Rehab_Rate7_Zero_Amounts` | `..._Rehab_Rate7_One_Cent` | §2, §8 |
| Tipos de la letra a) | 7 % / 5 % / 2 % | `..._Rehab_Rate5_Nine_Cents_Below_Half_Cent` | `..._Chain_Young_Income_Limit_Seven_Percent` | `..._Rehab_Rate2_Quarter_Half_Cent_Up` | §2-§5 |
| Tipos de la letra b) | 5 % / 3 % / nada | `..._Acq_Rate5_One_Cent` | `..._Acq_Rate3_One_Thousand` | `..._Acq_Not_Young_No_Deduction` | §12-§14 |

Clases de entrada declaradas por el ticket, con su evidencia:

- `negative_money`: §8 (cuatro importes negativos literales en rehabilitación: `-$0.01`,
  `-$1,234.56`, `-$20,000.00` y `-$1,234.56`) y §16 (dos en adquisición).
- `zero_divisor`: `state_home_investment_deduction_base` a `$0.00` en §6 y §15, el único campo de las
  dos interfaces cuyo nombre contiene una base; ningún *scope* divide por él, pero es el término de la
  resta de la DT 2.ª 2 y su cero es lo que deja la base máxima íntegra en 9.040,00.
- `boundary_dates`: §9 y §16 con `|2026-12-31|`, `|2026-06-30|`, `|2026-01-31|` y `|2024-02-29|`
  (29 de febrero bisiesto), y nacimientos también en fin de mes y en bisiesto.
- `empty_and_singleton_list`: no aplicable — ninguna de las dos interfaces recibe listas (§1.5); el
  ticket no la declara.

