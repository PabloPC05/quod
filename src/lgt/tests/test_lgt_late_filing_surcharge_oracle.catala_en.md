> Using Lgt_late_filing_surcharge

# Tests (Oracle) — W6-LGT-02 Recargos por declaración extemporánea sin requerimiento previo: escala del 1 por ciento mensual, 15 por ciento pasados 12 meses, supresión por regularización y reducción del 25 por ciento

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 27 (líneas 542-578) y artículo 62.2
(líneas 1216-1220).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`7a7ebdf7daabe74587ff4331585bf91bb7cb8cd016a955154442205ae4996de1`. Los cinco *scopes* del ticket
son `LgtLateFilingSurchargeApplicability`, `LgtLateFilingSurcharge`,
`LgtLateFilingSurchargeInterest`, `LgtLateFilingSurchargeWaiver` y
`LgtLateFilingSurchargeReduction`, y todos los escenarios de este fichero se declaran con el
prefijo `Test_W6LGT02_`.

## 0. Texto fijado que se aplica

### 0.1 Arts. 27.1 y 27.2, párrafos primero a tercero (`:542-550`)

```text
1\. Los recargos por declaración extemporánea son prestaciones accesorias que deben satisfacer los obligados tributarios como consecuencia de la presentación de autoliquidaciones o declaraciones fuera de plazo sin requerimiento previo de la Administración tributaria.

A los efectos de este artículo, se considera requerimiento previo cualquier actuación administrativa realizada con conocimiento formal del obligado tributario conducente al reconocimiento, regularización, comprobación, inspección, aseguramiento o liquidación de la deuda tributaria.

2\. El recargo será un porcentaje igual al 1 por ciento más otro 1 por ciento adicional por cada mes completo de retraso con que se presente la autoliquidación o declaración respecto al término del plazo establecido para la presentación e ingreso.

Dicho recargo se calculará sobre el importe a ingresar resultante de las autoliquidaciones o sobre el importe de la liquidación derivado de las declaraciones extemporáneas y excluirá las sanciones que hubieran podido exigirse y los intereses de demora devengados hasta la presentación de la autoliquidación o declaración.

Si la presentación de la autoliquidación o declaración se efectúa una vez transcurridos 12 meses desde el término del plazo establecido para la presentación, el recargo será del 15 por ciento y excluirá las sanciones que hubieran podido exigirse. En estos casos, se exigirán los intereses de demora por el período transcurrido desde el día siguiente al término de los 12 meses posteriores a la finalización del plazo establecido para la presentación hasta el momento en que la autoliquidación o declaración se haya presentado.
```

### 0.2 Art. 27.2, párrafo cuarto (`:552`, abierto en `sources/` porque el extracto fijado no lo incluye)

```text
En las liquidaciones derivadas de declaraciones presentadas fuera de plazo sin requerimiento previo no se exigirán intereses de demora por el tiempo transcurrido desde la presentación de la declaración hasta la finalización del plazo de pago en período voluntario correspondiente a la liquidación que se practique, sin perjuicio de los recargos e intereses que corresponda exigir por la presentación extemporánea.
```

### 0.3 Art. 27.3 (`:568`, abierto en `sources/` porque el extracto fijado no lo incluye)

```text
3\. Cuando los obligados tributarios no efectúen el ingreso ni presenten solicitud de aplazamiento, fraccionamiento o compensación al tiempo de la presentación de la autoliquidación extemporánea, la liquidación administrativa que proceda por recargos e intereses de demora derivada de la presentación extemporánea según lo dispuesto en el apartado anterior no impedirá la exigencia de los recargos e intereses del período ejecutivo que correspondan sobre el importe de la autoliquidación.
```

### 0.4 Art. 27.2, párrafos quinto a séptimo (`:554-564`)

```text
No obstante lo anterior, no se exigirán los recargos de este apartado si el obligado tributario regulariza, mediante la presentación de una declaración o autoliquidación correspondiente a otros períodos del mismo concepto impositivo, unos hechos o circunstancias idénticos a los regularizados por la Administración, y concurren las siguientes circunstancias:

a) Que la declaración o autoliquidación se presente en el plazo de seis meses a contar desde el día siguiente a aquél en que la liquidación se notifique o se entienda notificada.

b) Que se produzca el completo reconocimiento y pago de las cantidades resultantes de la declaración o autoliquidación en los términos previstos en el apartado 5 de este artículo.

c) Que no se presente solicitud de rectificación de la declaración o autoliquidación, ni se interponga recurso o reclamación contra la liquidación dictada por la Administración.

d) Que de la regularización efectuada por la Administración no derive la imposición de una sanción.

El incumplimiento de cualquiera de estas circunstancias determinará la exigencia del recargo correspondiente sin más requisito que la notificación al interesado.
```

### 0.5 Art. 27.5 (`:572-574`)

```text
5\. El importe de los recargos a que se refiere el apartado 2 anterior se reducirá en el 25 por ciento siempre que se realice el ingreso total del importe restante del recargo en el plazo del apartado 2 del artículo 62 de esta Ley abierto con la notificación de la liquidación de dicho recargo y siempre que se realice el ingreso total del importe de la deuda resultante de la autoliquidación extemporánea o de la liquidación practicada por la Administración derivada de la declaración extemporánea, al tiempo de su presentación o en el plazo del apartado 2 del artículo 62 de esta Ley, respectivamente, o siempre que se realice el ingreso en el plazo o plazos fijados en el acuerdo de aplazamiento o fraccionamiento de dicha deuda que la Administración tributaria hubiera concedido con garantía de aval o certificado de seguro de caución y que el obligado al pago hubiera solicitado al tiempo de presentar la autoliquidación extemporánea o con anterioridad a la finalización del plazo del apartado 2 del artículo 62 de esta Ley abierto con la notificación de la liquidación resultante de la declaración extemporánea.

El importe de la reducción practicada de acuerdo con lo dispuesto en este apartado se exigirá sin más requisito que la notificación al interesado, cuando no se hayan realizado los ingresos a que se refiere el párrafo anterior en los plazos previstos incluidos los correspondientes al acuerdo de aplazamiento o fraccionamiento.
```

### 0.6 Notas de vigencia del art. 27 (`:576-578`, sin el `>` inicial del extracto)

```text
<small>Se modifica el apartado 2 por el art. 13.3 de la Ley 11/2021, de 9 de julio. [Ref. BOE-A-2021-11473#ad-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-11473)</small>

<small>Téngase en cuenta, para su aplicación, la disposición transitoria primera.1 de la citada Ley.</small>
```

La disposición transitoria primera.1 de la Ley 11/2021 gobierna el tránsito de la redacción anterior
del art. 27.2, no las declaraciones extemporáneas de 2026: la redacción que este fichero prueba es la
del texto fijado (ADR 018 §15).

### 0.7 Art. 62.2, plazos del período voluntario (`:1216-1220`)

```text
2\. En el caso de deudas tributarias resultantes de liquidaciones practicadas por la Administración, el pago en período voluntario deberá hacerse en los siguientes plazos:

a) Si la notificación de la liquidación se realiza entre los días uno y 15 de cada mes, desde la fecha de recepción de la notificación hasta el día 20 del mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.

b) Si la notificación de la liquidación se realiza entre los días 16 y último de cada mes, desde la fecha de recepción de la notificación hasta el día cinco del segundo mes posterior o, si éste no fuera hábil, hasta el inmediato hábil siguiente.
```

El art. 62.2 fija el plazo al que remiten el art. 27.5 y el párrafo cuarto del art. 27.2, pero **no se
calcula en este módulo**: el cumplimiento de esos plazos entra como hecho del llamador
(`surcharge_paid_within_voluntary_period`, `tax_debt_paid_within_voluntary_period`) según la
`catala-metadata` congelada. Aquí solo se prueba la consecuencia jurídica de ese hecho.

## 1. Reglas de cómputo que este fichero aplica

Tres decisiones transversales, todas respaldadas por el ADR 003, y ninguna de ellas deducida de la
implementación:

1. **Plazos de meses con `Date.add_round_down` (ADR 003 §2.2).** El «término de los 12 meses
   posteriores a la finalización del plazo» es `deadline + 12 meses` redondeado al último día del mes
   cuando el día no existe (`2024-02-29 + 12 mes = 2025-02-28`; `2025-12-31 + 6 mes = 2026-06-30`).
   El aniversario es el **último día** del plazo, como en la fila del ADR 003 §2.1 «dentro del año
   siguiente a `F`» (`F < fecha <= add_round_down(F, 1 year)`), de modo que «una vez transcurridos
   12 meses» exige `presentation_date > add_round_down(deadline, 12 month)` y «en el plazo de seis
   meses» exige `presentation_date <= add_round_down(notice, 6 month)`.
2. **Redondeo único al céntimo, alejándose de cero (ADR 003 §3.d y `docs/CATALA_1X_SPEC.md` §2).**
   El tipo del recargo se compone en `decimal` (`1% + 1% × meses`, o `15%`) y el recargo es **un solo**
   producto `amount_to_be_paid × surcharge_percentage` convertido a `money` una vez. La reducción es
   `25%` del recargo (un producto) y el importe reducido es la resta de dos importes legales, no un
   segundo producto (ADR 003 §3.c.2). Las fracciones de céntimo exactas se resuelven alejándose de
   cero: `$0.005 → $0.01`, `$499.9995 → $500.00`.
3. **El 15 por ciento se decide por fechas, no por el número de meses.** El párrafo tercero del
   art. 27.2 hace depender la rama del 15 por ciento de que la presentación ocurra «una vez
   transcurridos 12 meses desde el término del plazo»: es un umbral de fecha, no de meses completos
   de retraso. Por eso `Test_W6LGT02_Twelve_Months_Exactly_1000` presenta exactamente en el
   aniversario (12 meses completos) y espera la escala del 13 por ciento, y
   `Test_W6LGT02_Twelve_Months_Plus_One_Day_1000`, un día después, espera el 15 por ciento aunque el
   llamador siga contando 12 meses completos.

## 2. `LgtLateFilingSurchargeApplicability`: arts. 27.1 y 27.3

El art. 27.1 exige dos hechos acumulativos: presentación **fuera de plazo** y **sin requerimiento
previo** de la Administración. El requerimiento previo está definido en el párrafo segundo y entra
como booleano del llamador. La negación de cualquiera de los dos basta para que el recargo no se
exija: no hay escala ni excepción que encadenar aquí.

El art. 27.3 añade un tercer hecho, el que aporta `paid_or_requested_deferral_at_presentation`:
«cuando los obligados tributarios **no** efectúen el ingreso **ni** presenten solicitud de
aplazamiento, fraccionamiento o compensación al tiempo de la presentación», la liquidación por el
recargo «no impedirá la exigencia de los recargos e intereses del período ejecutivo». Es decir: los
recargos del período ejecutivo son **también** exigibles solo si el recargo del art. 27 se exige (el
precepto habla de «la liquidación ... derivada de la presentación extemporánea **según lo dispuesto
en el apartado anterior**») y si no hubo ingreso ni solicitud al presentar. Las ocho combinaciones de
los tres booleanos se prueban, porque dos de ellas discriminan las dos lecturas posibles del output:
`Test_W6LGT02_Applicability_Late_Unpaid_Deferral_Not_Requested` (el caso del precepto) y
`Test_W6LGT02_Applicability_Prior_Requirement_Unpaid` (recargo no exigible, así que tampoco hay nada
que se exija «simultáneamente»).

| Requerimiento previo | Fuera de plazo | Ingreso o aplazamiento al presentar | Recargo art. 27 | Recargos del período ejecutivo | Caso |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `false` | `true` | `false` | `true` | `true` | 27.1 y 27.3, supuesto base |
| `false` | `true` | `true` | `true` | `false` | 27.3, «no efectúen el ingreso ni presenten solicitud» no se cumple |
| `true` | `true` | `false` | `false` | `false` | 27.1, «sin requerimiento previo» no se cumple |
| `true` | `true` | `true` | `false` | `false` | sin recargo del 27 no hay nada que sea «también» exigible |
| `false` | `false` | `false` | `false` | `false` | presentación en plazo |
| `false` | `false` | `true` | `false` | `false` | presentación en plazo |
| `true` | `false` | `false` | `false` | `false` | presentación en plazo |
| `true` | `false` | `true` | `false` | `false` | presentación en plazo |

```catala
#[test]
declaration scope Test_W6LGT02_Applicability_Late_Unpaid_Deferral_Not_Requested:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_Late_Unpaid_Deferral_Not_Requested:
  # Art. 27.1: fuera de plazo y sin requerimiento previo; art. 27.3: ni ingreso ni aplazamiento
  # al presentar, así que el recargo no impide los recargos del período ejecutivo.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  assertion result.late_filing_surcharge_applies = true
  assertion result.enforcement_period_surcharges_also_chargeable = true

#[test]
declaration scope Test_W6LGT02_Applicability_Late_Paid_At_Presentation:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_Late_Paid_At_Presentation:
  # Art. 27.3: con ingreso o solicitud de aplazamiento al presentar, la exigencia simultánea de
  # los recargos del período ejecutivo no está amparada por el precepto.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals true
  assertion result.late_filing_surcharge_applies = true
  assertion result.enforcement_period_surcharges_also_chargeable = false

#[test]
declaration scope Test_W6LGT02_Applicability_Prior_Requirement_Unpaid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_Prior_Requirement_Unpaid:
  # Art. 27.1, párrafo segundo: con requerimiento previo no hay recargo del art. 27 y el art. 27.3
  # no puede desplegar su «no impedirá» sobre una liquidación que no existe.
  definition result.prior_administrative_requirement equals true
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false

#[test]
declaration scope Test_W6LGT02_Applicability_Prior_Requirement_Paid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_Prior_Requirement_Paid:
  definition result.prior_administrative_requirement equals true
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals true
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false

#[test]
declaration scope Test_W6LGT02_Applicability_On_Time_Unpaid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_On_Time_Unpaid:
  # Art. 27.1: la prestación accesoria nace «como consecuencia de la presentación ... fuera de
  # plazo»; en plazo no hay recargo.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals false
  definition result.paid_or_requested_deferral_at_presentation equals false
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false

#[test]
declaration scope Test_W6LGT02_Applicability_On_Time_Paid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_On_Time_Paid:
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals false
  definition result.paid_or_requested_deferral_at_presentation equals true
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false

#[test]
declaration scope Test_W6LGT02_Applicability_Prior_Requirement_On_Time_Unpaid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_Prior_Requirement_On_Time_Unpaid:
  definition result.prior_administrative_requirement equals true
  definition result.presented_after_statutory_deadline equals false
  definition result.paid_or_requested_deferral_at_presentation equals false
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false

#[test]
declaration scope Test_W6LGT02_Applicability_Prior_Requirement_On_Time_Paid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeApplicability

scope Test_W6LGT02_Applicability_Prior_Requirement_On_Time_Paid:
  definition result.prior_administrative_requirement equals true
  definition result.presented_after_statutory_deadline equals false
  definition result.paid_or_requested_deferral_at_presentation equals true
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false
```

## 3. `LgtLateFilingSurcharge`: la escala del art. 27.2 y la rama del 15 por ciento

Las dos ramas del párrafo primero y del párrafo tercero son excluyentes. Sin retraso de meses
completos el tipo es el **1 por ciento** del párrafo primero, no cero: el texto dice «un porcentaje
igual al 1 por ciento **más** otro 1 por ciento adicional por cada mes completo», así que el sumando
del 1 por ciento es fijo y el variable arranca en el primer mes completo. El tipo, calculado a mano:

| Meses completos | Tipo (decimal) | Caso |
| ---: | ---: | :--- |
| 0 | `0.01` | `Test_W6LGT02_Scale_Zero_Months_1000` |
| 1 | `0.02` | `Test_W6LGT02_Scale_One_Month_1000`, `Test_W6LGT02_Month_End_Deadline_Scale_1000` |
| 2 | `0.03` | `Test_W6LGT02_Scale_Two_Months_1000` |
| 6 | `0.07` | `Test_W6LGT02_Scale_Six_Months_3333_33` |
| 11 | `0.12` | `Test_W6LGT02_Scale_Eleven_Months_1000`, `..._12345_67`, `..._Twelve_Months_Minus_One_Day_1000`, `..._Leap_Deadline_Minus_One_Day_1000` |
| 12 (aniversario, aún escala) | `0.13` | `Test_W6LGT02_Twelve_Months_Exactly_1000`, `..._Leap_Deadline_Exactly_1000` |
| 12 o más, pasados 12 meses | `0.15` | `Test_W6LGT02_Twelve_Months_Plus_One_Day_1000` y los del 15 por ciento |

### 3.1 Frontera de los 12 meses (`u = 12 meses`)

Los tres literales del umbral, con el aniversario como último día del plazo (ADR 003 §2.1 y §2.2):

| Caso | Plazo (`filing_deadline_date`) | Presentación | Meses | Rama | Tipo |
| :--- | :--- | :--- | ---: | :--- | ---: |
| `u - 1 día` | `2025-01-31` | `2026-01-30` | 11 | escala | `0.12` |
| `u` | `2025-01-31` | `2026-01-31` | 12 | escala | `0.13` |
| `u + 1 día` | `2025-01-31` | `2026-02-01` | 12 | 15 por ciento | `0.15` |
| `u - 1 día` (bisiesto) | `2024-02-29` | `2025-02-27` | 11 | escala | `0.12` |
| `u` (bisiesto) | `2024-02-29` | `2025-02-28` | 12 | escala | `0.13` |
| `u + 1 día` (bisiesto) | `2024-02-29` | `2025-03-01` | 12 | 15 por ciento | `0.15` |

### 3.2 Cálculo a mano del importe del recargo

Un solo producto y un solo redondeo al céntimo (ADR 003 §3.d): `importe × tipo`.

| Caso | Importe a ingresar | Tipo | Producto exacto | Recargo esperado |
| :--- | ---: | ---: | ---: | ---: |
| `Scale_Zero_Months_1000` | `$1,000.00` | `0.01` | `10.00` | `$10.00` |
| `Scale_One_Month_1000` | `$1,000.00` | `0.02` | `20.00` | `$20.00` |
| `Scale_Two_Months_1000` | `$1,000.00` | `0.03` | `30.00` | `$30.00` |
| `Scale_Six_Months_3333_33` | `$3,333.33` | `0.07` | `233.3331` | `$233.33` |
| `Scale_Eleven_Months_1000` | `$1,000.00` | `0.12` | `120.00` | `$120.00` |
| `Scale_Eleven_Months_12345_67` | `$12,345.67` | `0.12` | `1,481.4804` | `$1,481.48` |
| `Month_End_Deadline_Scale_1000` | `$1,000.00` | `0.02` | `20.00` | `$20.00` |
| `Scale_Rounds_Up_1234_56` | `$1,234.56` | `0.01` | `12.3456` | `$12.35` |
| `Twelve_Months_Exactly_1000` | `$1,000.00` | `0.13` | `130.00` | `$130.00` |
| `Twelve_Months_Plus_One_Day_1000` | `$1,000.00` | `0.15` | `150.00` | `$150.00` |
| `Fifteen_Percent_12345_67` | `$12,345.67` | `0.15` | `1,851.8505` | `$1,851.85` |
| `Fifteen_Percent_Rounds_Up_3333_33` | `$3,333.33` | `0.15` | `499.9995` | `$500.00` |
| `Leap_Deadline_Minus_One_Day_1000` | `$1,000.00` | `0.12` | `120.00` | `$120.00` |
| `Leap_Deadline_Exactly_1000` | `$1,000.00` | `0.13` | `130.00` | `$130.00` |
| `Leap_Deadline_Plus_One_Day_1000` | `$1,000.00` | `0.15` | `150.00` | `$150.00` |
| `Amount_Zero_Scale` | `$0.00` | `0.01` | `0.00` | `$0.00` |
| `Amount_One_Cent_Scale` | `$0.01` | `0.01` | `0.0001` | `$0.00` |
| `Amount_Half_Cent_Scale` | `$0.50` | `0.01` | `0.005` | `$0.01` |
| `Amount_Zero_Fifteen` | `$0.00` | `0.15` | `0.00` | `$0.00` |
| `Amount_One_Cent_Fifteen` | `$0.01` | `0.15` | `0.0015` | `$0.00` |

`$0.50 × 0.01 = 0.005` es la frontera exacta del redondeo: se resuelve alejándose de cero, `$0.01`.

### 3.3 `interest_excluded_by_surcharge`: las dos ramas excluyen cosas distintas

El párrafo segundo dice que el recargo «excluirá las sanciones ... **y los intereses de demora
devengados hasta la presentación**». El párrafo tercero, para la rama del 15 por ciento, dice que el
recargo «excluirá **las sanciones**» y añade que «se exigirán los intereses de demora por el período
transcurrido desde el día siguiente al término de los 12 meses». Son exclusiones distintas: en la
escala el recargo absorbe los intereses hasta la presentación (`true`); en la rama del 15 por ciento
los intereses se exigen desde el día siguiente a los 12 meses y el recargo no los excluye (`false`).

```catala
#[test]
declaration scope Test_W6LGT02_Scale_Zero_Months_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Scale_Zero_Months_1000:
  # Art. 27.2, párrafo primero: un día de retraso, ningún mes completo, tipo del 1 por ciento.
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.presentation_date equals |2026-07-01|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $10.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Scale_One_Month_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Scale_One_Month_1000:
  # 1 por ciento + 1 por ciento del primer mes completo = 2 por ciento.
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.presentation_date equals |2026-07-31|
  definition result.complete_months_of_delay equals 1
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.02
  assertion result.late_filing_surcharge = $20.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Scale_Two_Months_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Scale_Two_Months_1000:
  # 1 por ciento + 2 meses completos = 3 por ciento.
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.presentation_date equals |2026-08-31|
  definition result.complete_months_of_delay equals 2
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.03
  assertion result.late_filing_surcharge = $30.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Scale_Six_Months_3333_33:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Scale_Six_Months_3333_33:
  # Escala con un tipo compuesto (1 + 6 = 7 por ciento) y un producto con fracción de céntimo:
  # 3,333.33 x 0.07 = 233.3331, que redondea a 233.33 con un solo redondeo.
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-07-31|
  definition result.complete_months_of_delay equals 6
  definition result.amount_to_be_paid equals $3,333.33
  assertion result.surcharge_percentage = 0.07
  assertion result.late_filing_surcharge = $233.33
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Scale_Eleven_Months_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Scale_Eleven_Months_1000:
  # Presentación exactamente once meses después del término: 1 + 11 = 12 por ciento, y el umbral
  # de los 12 meses no se ha alcanzado (el aniversario es 2026-01-31).
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2025-12-31|
  definition result.complete_months_of_delay equals 11
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.12
  assertion result.late_filing_surcharge = $120.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Scale_Eleven_Months_12345_67:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Scale_Eleven_Months_12345_67:
  # 12,345.67 x 0.12 = 1,481.4804 -> 1,481.48.
  definition result.filing_deadline_date equals |2025-02-28|
  definition result.presentation_date equals |2026-01-30|
  definition result.complete_months_of_delay equals 11
  definition result.amount_to_be_paid equals $12,345.67
  assertion result.surcharge_percentage = 0.12
  assertion result.late_filing_surcharge = $1,481.48
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Month_End_Deadline_Scale_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Month_End_Deadline_Scale_1000:
  # Plazo que termina en fin de mes (31 de agosto) y presentación en fin de mes (30 de septiembre):
  # un mes completo de retraso, 2 por ciento.
  definition result.filing_deadline_date equals |2025-08-31|
  definition result.presentation_date equals |2025-09-30|
  definition result.complete_months_of_delay equals 1
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.02
  assertion result.late_filing_surcharge = $20.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Scale_Rounds_Up_1234_56:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Scale_Rounds_Up_1234_56:
  # 1,234.56 x 0.01 = 12.3456 -> 12.35 (el tercer decimal es 5 y hay cifras detrás: sube).
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.presentation_date equals |2026-07-01|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $1,234.56
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $12.35
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Twelve_Months_Minus_One_Day_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Twelve_Months_Minus_One_Day_1000:
  # Frontera 12 meses, lado inferior: un día antes del aniversario, escala del 12 por ciento.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2026-01-30|
  definition result.complete_months_of_delay equals 11
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.12
  assertion result.late_filing_surcharge = $120.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Twelve_Months_Exactly_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Twelve_Months_Exactly_1000:
  # Frontera 12 meses, el literal exacto: el aniversario es el último día del plazo, así que
  # todavía no se han «transcurrido» los 12 meses y rige la escala con 12 meses completos:
  # 1 + 12 = 13 por ciento, y los intereses siguen excluidos por el recargo.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2026-01-31|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.13
  assertion result.late_filing_surcharge = $130.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Twelve_Months_Plus_One_Day_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Twelve_Months_Plus_One_Day_1000:
  # Frontera 12 meses, lado superior: un día después del aniversario entra el párrafo tercero y el
  # recargo pasa al 15 por ciento, con independencia de los 12 meses que cuenta el llamador, y el
  # recargo deja de excluir los intereses de demora.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2026-02-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $150.00
  assertion result.interest_excluded_by_surcharge = false

#[test]
declaration scope Test_W6LGT02_Fifteen_Percent_12345_67:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Fifteen_Percent_12345_67:
  # 12,345.67 x 0.15 = 1,851.8505 -> 1,851.85.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2026-02-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $12,345.67
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $1,851.85
  assertion result.interest_excluded_by_surcharge = false

#[test]
declaration scope Test_W6LGT02_Fifteen_Percent_Rounds_Up_3333_33:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Fifteen_Percent_Rounds_Up_3333_33:
  # 3,333.33 x 0.15 = 499.9995 -> 500.00 con el único redondeo de la cadena.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2026-06-30|
  definition result.complete_months_of_delay equals 17
  definition result.amount_to_be_paid equals $3,333.33
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $500.00
  assertion result.interest_excluded_by_surcharge = false

#[test]
declaration scope Test_W6LGT02_Leap_Deadline_Minus_One_Day_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Leap_Deadline_Minus_One_Day_1000:
  # Plazo que termina el 29 de febrero bisiesto: el aniversario de los 12 meses es 2025-02-28
  # (round down), así que el 2025-02-27 son 11 meses completos y escala del 12 por ciento.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.presentation_date equals |2025-02-27|
  definition result.complete_months_of_delay equals 11
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.12
  assertion result.late_filing_surcharge = $120.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Leap_Deadline_Exactly_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Leap_Deadline_Exactly_1000:
  # Frontera en el aniversario recortado al 28 de febrero de un año no bisiesto: escala del
  # 13 por ciento con 12 meses completos.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.presentation_date equals |2025-02-28|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.13
  assertion result.late_filing_surcharge = $130.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Leap_Deadline_Plus_One_Day_1000:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Leap_Deadline_Plus_One_Day_1000:
  # Un día después del aniversario recortado entra el 15 por ciento.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.presentation_date equals |2025-03-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $1,000.00
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $150.00
  assertion result.interest_excluded_by_surcharge = false

#[test]
declaration scope Test_W6LGT02_Amount_Zero_Scale:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Amount_Zero_Scale:
  # Importe a ingresar nulo: el producto del 1 por ciento es 0.00.
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.presentation_date equals |2026-07-01|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $0.00
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $0.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Amount_One_Cent_Scale:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Amount_One_Cent_Scale:
  # 0.01 x 0.01 = 0.0001: por debajo de medio céntimo, el recargo es 0.00.
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.presentation_date equals |2026-07-01|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $0.01
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $0.00
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Amount_Half_Cent_Scale:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Amount_Half_Cent_Scale:
  # 0.50 x 0.01 = 0.005, exactamente medio céntimo: el redondeo de money se aleja de cero y el
  # recargo es 0.01 (ADR 003 §3.d y CATALA_1X_SPEC §2).
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.presentation_date equals |2026-07-01|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $0.50
  assertion result.surcharge_percentage = 0.01
  assertion result.late_filing_surcharge = $0.01
  assertion result.interest_excluded_by_surcharge = true

#[test]
declaration scope Test_W6LGT02_Amount_Zero_Fifteen:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Amount_Zero_Fifteen:
  # Rama del 15 por ciento con importe nulo: el producto sigue siendo 0.00.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2026-02-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $0.00
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $0.00
  assertion result.interest_excluded_by_surcharge = false

#[test]
declaration scope Test_W6LGT02_Amount_One_Cent_Fifteen:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurcharge

scope Test_W6LGT02_Amount_One_Cent_Fifteen:
  # 0.01 x 0.15 = 0.0015: también por debajo de medio céntimo, el recargo es 0.00.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.presentation_date equals |2026-02-01|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $0.01
  assertion result.surcharge_percentage = 0.15
  assertion result.late_filing_surcharge = $0.00
  assertion result.interest_excluded_by_surcharge = false
```

## 4. `LgtLateFilingSurchargeInterest`: desde cuándo se exigen los intereses

El párrafo tercero del art. 27.2 fija el inicio del devengo «desde el día siguiente al término de los
12 meses posteriores a la finalización del plazo establecido para la presentación». El término de esos
12 meses es `add_round_down(deadline, 12 month)` y el inicio es **el día siguiente**, que es una suma
de un día (ADR 003 §2.1 y §2.2):

| Caso | Plazo | 12 meses después | Inicio de intereses | Liquidación derivada | Tramos sin interés |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Interest_January_Deadline_Derived` | `2025-01-31` | `2026-01-31` | `2026-02-01` | `true` | `true` |
| `Interest_January_Deadline_Not_Derived` | `2025-01-31` | `2026-01-31` | `2026-02-01` | `false` | `false` |
| `Interest_Leap_Deadline_Derived` | `2024-02-29` | `2025-02-28` | `2025-03-01` | `true` | `true` |
| `Interest_June_Deadline_Not_Derived` | `2026-06-30` | `2027-06-30` | `2027-07-01` | `false` | `false` |
| `Interest_December_Deadline_Derived` | `2025-12-31` | `2026-12-31` | `2027-01-01` | `true` | `true` |
| `Interest_August_Deadline_Derived` | `2025-08-31` | `2026-08-31` | `2026-09-01` | `true` | `true` |

El cuarto párrafo del art. 27.2 resuelve lo contrario para las liquidaciones derivadas de
declaraciones extemporáneas: no se exigen intereses «por el tiempo transcurrido desde la presentación
de la declaración hasta la finalización del plazo de pago en período voluntario correspondiente a la
liquidación que se practique». Es el tramo que publica
`interest_waived_from_presentation_to_voluntary_period_end`, y depende solo de que el acto sea una
liquidación derivada de una declaración presentada fuera de plazo: `true` en esa clase de
liquidaciones y `false` en las demás.

```catala
#[test]
declaration scope Test_W6LGT02_Interest_January_Deadline_Derived:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_W6LGT02_Interest_January_Deadline_Derived:
  # Art. 27.2, párrafo tercero: el término de los 12 meses es 2026-01-31 y los intereses empiezan
  # el día siguiente. Párrafo cuarto: liquidación derivada de declaración extemporánea.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.liquidation_derived_from_late_declaration equals true
  assertion result.late_filing_interest_start_date = |2026-02-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = true

#[test]
declaration scope Test_W6LGT02_Interest_January_Deadline_Not_Derived:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_W6LGT02_Interest_January_Deadline_Not_Derived:
  # La fecha de inicio del párrafo tercero no depende del tipo de acto; el tramo sin interés del
  # párrafo cuarto sí, y aquí no es una liquidación derivada de declaración extemporánea.
  definition result.filing_deadline_date equals |2025-01-31|
  definition result.liquidation_derived_from_late_declaration equals false
  assertion result.late_filing_interest_start_date = |2026-02-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = false

#[test]
declaration scope Test_W6LGT02_Interest_Leap_Deadline_Derived:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_W6LGT02_Interest_Leap_Deadline_Derived:
  # 29 de febrero bisiesto: los 12 meses vencen el 2025-02-28 y los intereses empiezan el 2025-03-01.
  definition result.filing_deadline_date equals |2024-02-29|
  definition result.liquidation_derived_from_late_declaration equals true
  assertion result.late_filing_interest_start_date = |2025-03-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = true

#[test]
declaration scope Test_W6LGT02_Interest_June_Deadline_Not_Derived:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_W6LGT02_Interest_June_Deadline_Not_Derived:
  # Plazo en fin de mes (30 de junio): el término de los 12 meses es el 2027-06-30 y el inicio de
  # los intereses el 2027-07-01.
  definition result.filing_deadline_date equals |2026-06-30|
  definition result.liquidation_derived_from_late_declaration equals false
  assertion result.late_filing_interest_start_date = |2027-07-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = false

#[test]
declaration scope Test_W6LGT02_Interest_December_Deadline_Derived:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_W6LGT02_Interest_December_Deadline_Derived:
  # 31 de diciembre: el término de los 12 meses es el 2026-12-31 y el inicio el 2027-01-01.
  definition result.filing_deadline_date equals |2025-12-31|
  definition result.liquidation_derived_from_late_declaration equals true
  assertion result.late_filing_interest_start_date = |2027-01-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = true

#[test]
declaration scope Test_W6LGT02_Interest_August_Deadline_Derived:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeInterest

scope Test_W6LGT02_Interest_August_Deadline_Derived:
  # 31 de agosto: el término de los 12 meses es el 2026-08-31 y el inicio el 2026-09-01.
  definition result.filing_deadline_date equals |2025-08-31|
  definition result.liquidation_derived_from_late_declaration equals true
  assertion result.late_filing_interest_start_date = |2026-09-01|
  assertion result.interest_waived_from_presentation_to_voluntary_period_end = true
```

## 5. `LgtLateFilingSurchargeWaiver`: la supresión por regularización y su cadena de excepciones

El párrafo quinto empieza con «**No obstante lo anterior**, no se exigirán los recargos»: es una
excepción que hace prevalecer el supuesto de regularización sobre la regla del párrafo primero, y las
cuatro circunstancias de las letras a) a d) son acumulativas. El párrafo séptimo cierra la cadena:
«El incumplimiento de **cualquiera** de estas circunstancias determinará la exigencia del recargo
correspondiente sin más requisito que la notificación al interesado». Eso es exactamente lo que el
módulo tiene que modelar con `label` / `exception`: no un `not` que silencie el conflicto, sino
excepciones encadenadas, cada una capaz de dejar sin efecto la supresión.

El plazo de la letra a) —«seis meses a contar desde el día siguiente»— se computa con el aniversario
como último día del plazo (ADR 003 §2.1 y §2.2): `add_round_down(notice, 6 month)`.

| Caso | Notificación | Presentación | Seis meses vencen | Letras b), c) y d) | Supresión |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Waiver_First_Day_Of_Period` | `2025-12-31` | `2026-01-01` | `2026-06-30` | `true`, `false`, `false` | `true` |
| `Waiver_Notice_Day_Itself` | `2025-12-31` | `2025-12-31` | `2026-06-30` | `true`, `false`, `false` | `true` |
| `Waiver_Six_Months_Minus_One_Day` | `2025-12-31` | `2026-06-29` | `2026-06-30` | `true`, `false`, `false` | `true` |
| `Waiver_Six_Months_Exactly` | `2025-12-31` | `2026-06-30` | `2026-06-30` | `true`, `false`, `false` | `true` |
| `Waiver_Six_Months_Plus_One_Day` | `2025-12-31` | `2026-07-01` | `2026-06-30` | `true`, `false`, `false` | `false` |
| `Waiver_Leap_Notice_Exactly` | `2024-02-29` | `2024-08-29` | `2024-08-29` | `true`, `false`, `false` | `true` |
| `Waiver_Leap_Notice_Plus_One_Day` | `2024-02-29` | `2024-08-30` | `2024-08-29` | `true`, `false`, `false` | `false` |
| `Waiver_Month_End_Notice_Exactly` | `2026-01-31` | `2026-07-31` | `2026-07-31` | `true`, `false`, `false` | `true` |
| `Waiver_Month_End_Notice_Plus_One_Day` | `2026-01-31` | `2026-08-01` | `2026-07-31` | `true`, `false`, `false` | `false` |
| `Waiver_No_Full_Payment` | `2025-12-31` | `2026-03-01` | `2026-06-30` | `false`, `false`, `false` | `false` |
| `Waiver_Rectification_Or_Appeal` | `2025-12-31` | `2026-03-01` | `2026-06-30` | `true`, `true`, `false` | `false` |
| `Waiver_Sanction_Derived` | `2025-12-31` | `2026-03-01` | `2026-06-30` | `true`, `false`, `true` | `false` |
| `Waiver_Three_Circumstances_Fail` | `2025-12-31` | `2026-03-01` | `2026-06-30` | `false`, `true`, `true` | `false` |

`Waiver_Notice_Day_Itself` fija la lectura de la letra a): el plazo es un **término máximo** de seis
meses y la notificación solo desplaza el cómputo de su último día; presentar el mismo día de la
notificación no llega tarde. Si la implementación modelara además un día inicial excluido (lo que el
ADR 003 §2.1 hace con las ventanas de dos extremos), el caso discrimina y la auditoría decide. La
identidad de «hechos o circunstancias» del párrafo quinto no es un dato de este *scope*: la
`catala-metadata` congelada no la recibe como entrada y este fichero la supone concurrente en todos
los casos.

```catala
#[test]
declaration scope Test_W6LGT02_Waiver_First_Day_Of_Period:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_First_Day_Of_Period:
  # Art. 27.2, letra a): el plazo de seis meses empieza el día siguiente a la notificación.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-01-01|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true

#[test]
declaration scope Test_W6LGT02_Waiver_Notice_Day_Itself:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Notice_Day_Itself:
  # La letra a) es un término máximo: presentar el mismo día de la notificación no incumple el
  # plazo de seis meses.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2025-12-31|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true

#[test]
declaration scope Test_W6LGT02_Waiver_Six_Months_Minus_One_Day:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Six_Months_Minus_One_Day:
  # Frontera seis meses, lado inferior (un día antes del vencimiento del 2026-06-30).
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-06-29|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true

#[test]
declaration scope Test_W6LGT02_Waiver_Six_Months_Exactly:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Six_Months_Exactly:
  # Frontera seis meses, el literal exacto: 31 de diciembre más seis meses con round down es el
  # 30 de junio, que es el último día del plazo y por tanto sigue dentro.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-06-30|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true

#[test]
declaration scope Test_W6LGT02_Waiver_Six_Months_Plus_One_Day:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Six_Months_Plus_One_Day:
  # Frontera seis meses, lado superior: el párrafo séptimo exige el recargo en cuanto se incumple
  # una circunstancia, y el plazo de la letra a) se incumple un día después.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-07-01|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false

#[test]
declaration scope Test_W6LGT02_Waiver_Leap_Notice_Exactly:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Leap_Notice_Exactly:
  # Notificación el 29 de febrero bisiesto: seis meses vencen el 2024-08-29 y la presentación de
  # ese mismo día está dentro.
  definition result.administration_notice_date equals |2024-02-29|
  definition result.presentation_date equals |2024-08-29|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true

#[test]
declaration scope Test_W6LGT02_Waiver_Leap_Notice_Plus_One_Day:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Leap_Notice_Plus_One_Day:
  definition result.administration_notice_date equals |2024-02-29|
  definition result.presentation_date equals |2024-08-30|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false

#[test]
declaration scope Test_W6LGT02_Waiver_Month_End_Notice_Exactly:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Month_End_Notice_Exactly:
  # Notificación el 31 de enero: seis meses vencen el 2026-07-31, que existe y es el último día.
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-07-31|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = true

#[test]
declaration scope Test_W6LGT02_Waiver_Month_End_Notice_Plus_One_Day:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Month_End_Notice_Plus_One_Day:
  definition result.administration_notice_date equals |2026-01-31|
  definition result.presentation_date equals |2026-08-01|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false

#[test]
declaration scope Test_W6LGT02_Waiver_No_Full_Payment:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_No_Full_Payment:
  # Letra b): sin el completo reconocimiento y pago no hay supresión, aunque el plazo se cumpla.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-03-01|
  definition result.full_acknowledgement_and_payment equals false
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false

#[test]
declaration scope Test_W6LGT02_Waiver_Rectification_Or_Appeal:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Rectification_Or_Appeal:
  # Letra c): la solicitud de rectificación o el recurso contra la liquidación dejan sin efecto la
  # supresión.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-03-01|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals true
  definition result.sanction_derived_from_administration_regularisation equals false
  assertion result.surcharge_waiver_applies = false

#[test]
declaration scope Test_W6LGT02_Waiver_Sanction_Derived:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Sanction_Derived:
  # Letra d): si de la regularización de la Administración deriva una sanción, no hay supresión.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-03-01|
  definition result.full_acknowledgement_and_payment equals true
  definition result.rectification_or_appeal_filed equals false
  definition result.sanction_derived_from_administration_regularisation equals true
  assertion result.surcharge_waiver_applies = false

#[test]
declaration scope Test_W6LGT02_Waiver_Three_Circumstances_Fail:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeWaiver

scope Test_W6LGT02_Waiver_Three_Circumstances_Fail:
  # Párrafo séptimo: el incumplimiento de cualquiera de las circunstancias basta; con tres
  # incumplidas el recargo se exige igual.
  definition result.administration_notice_date equals |2025-12-31|
  definition result.presentation_date equals |2026-03-01|
  definition result.full_acknowledgement_and_payment equals false
  definition result.rectification_or_appeal_filed equals true
  definition result.sanction_derived_from_administration_regularisation equals true
  assertion result.surcharge_waiver_applies = false
```

## 6. `LgtLateFilingSurchargeReduction`: la reducción del 25 por ciento del art. 27.5

La estructura del párrafo primero del art. 27.5 es una conjunción con una alternativa final:

1. ingreso total del importe restante del recargo en el plazo del art. 62.2 abierto con la
   notificación de la liquidación del recargo —`surcharge_paid_within_voluntary_period`—, **y**
2. ingreso total de la deuda resultante de la autoliquidación extemporánea (al presentarla o en el
   plazo del art. 62.2 de la liquidación derivada) —`tax_debt_paid_within_voluntary_period`—,
   **o** ingreso en los plazos del acuerdo de aplazamiento o fraccionamiento concedido con garantía de
   aval o certificado de seguro de caución —`instalment_granted_with_guarantee`—.

Es decir: `recargo ingresado en plazo y (deuda ingresada en plazo o aplazamiento garantizado)`. La
alternativa final del párrafo **no** dispensa del primer ingreso: el «o ... de **dicha deuda**» se
refiere a la deuda tributaria y sustituye solo la vía de ingreso de esa deuda —junto al «al tiempo de
su presentación o en el plazo del apartado 2 del artículo 62», que ya agota los tiempos de la misma
deuda—, y el párrafo segundo exige la reducción cuando no se han realizado «**los ingresos**» en
plural, «incluidos los correspondientes al acuerdo de aplazamiento o fraccionamiento», en los plazos
previstos. Si el aplazamiento garantizado dispensara del ingreso del recargo, el recargo quedaría sin
ingresar y la reducción se conservaría igualmente, que es justo lo que la reducción no puede premiar.
Las tres condiciones a la vez cumplen la reducción, que se aplica una sola vez. El párrafo
segundo explica por qué el output publica también `reduction_requirements_met`: si no se realizan los
ingresos en plazo, «el importe de la reducción practicada ... se exigirá sin más requisito que la
notificación al interesado», así que un requisito incumplido devuelve el recargo íntegro (`$0.00` de
reducción y el recargo completo como importe reducido).

Cálculo a mano (un solo producto del 25 por ciento y una resta de dos importes legales):

| Caso | Recargo | Requisitos | `25% × recargo` exacto | Reducción | Recargo reducido |
| :--- | ---: | :--- | ---: | ---: | ---: |
| `Reduction_Both_Payments` | `$1,000.00` | `true`, `true`, `false` | `250.00` | `$250.00` | `$750.00` |
| `Reduction_Instalment_With_Guarantee` | `$1,000.00` | `true`, `false`, `true` | `250.00` | `$250.00` | `$750.00` |
| `Reduction_All_Three` | `$1,000.00` | `true`, `true`, `true` | `250.00` | `$250.00` | `$750.00` |
| `Reduction_Instalment_100` | `$100.00` | `true`, `false`, `true` | `25.00` | `$25.00` | `$75.00` |
| `Reduction_500` | `$500.00` | `true`, `true`, `false` | `125.00` | `$125.00` | `$375.00` |
| `Reduction_No_Requirement_No_Payment` | `$1,000.00` | `false`, `false`, `false` | `0.00` | `$0.00` | `$1,000.00` |
| `Reduction_Surcharge_Unpaid` | `$1,000.00` | `false`, `true`, `false` | `0.00` | `$0.00` | `$1,000.00` |
| `Reduction_Tax_Debt_Unpaid` | `$1,000.00` | `true`, `false`, `false` | `0.00` | `$0.00` | `$1,000.00` |
| `Reduction_Instalment_Without_Surcharge_Payment` | `$1,000.00` | `false`, `false`, `true` | `0.00` | `$0.00` | `$1,000.00` |
| `Reduction_Rounds_1234_57` | `$1,234.57` | `true`, `true`, `false` | `308.6425` | `$308.64` | `$925.93` |
| `Reduction_Rounds_33_33` | `$33.33` | `true`, `true`, `false` | `8.3325` | `$8.33` | `$25.00` |
| `Reduction_Rounds_Up_0_03` | `$0.03` | `true`, `true`, `false` | `0.0075` | `$0.01` | `$0.02` |
| `Reduction_Rounds_Down_0_05` | `$0.05` | `true`, `false`, `true` | `0.0125` | `$0.01` | `$0.04` |
| `Reduction_One_Cent` | `$0.01` | `true`, `true`, `false` | `0.0025` | `$0.00` | `$0.01` |
| `Reduction_Half_Cent` | `$0.02` | `true`, `true`, `false` | `0.005` | `$0.01` | `$0.01` |
| `Reduction_Zero_Surcharge` | `$0.00` | `true`, `true`, `false` | `0.00` | `$0.00` | `$0.00` |

`$1,234.57 − $308.64 = $925.93` y `$33.33 − $8.33 = $25.00`: el importe reducido es **la resta** de los
dos importes legales, no un segundo producto del 75 por ciento, que daría `$925.9275` y `$24.9975` y
podría divergir en otros importes (ADR 003 §3.c.2 y §3.d).

```catala
#[test]
declaration scope Test_W6LGT02_Reduction_Both_Payments:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Both_Payments:
  # Art. 27.5, primera vía: recargo y deuda ingresados en los plazos del art. 62.2.
  definition result.surcharge_amount equals $1,000.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $250.00
  assertion result.reduced_surcharge_amount = $750.00

#[test]
declaration scope Test_W6LGT02_Reduction_Instalment_With_Guarantee:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Instalment_With_Guarantee:
  # Art. 27.5, segunda vía del segundo término: aplazamiento o fraccionamiento con garantía de aval o
  # seguro de caución cumplido en sus plazos, que sustituye al ingreso de la deuda, con el recargo ya
  # ingresado en el plazo del art. 62.2. 1,000.00 x 0.25 = 250.00 y 1,000.00 - 250.00 = 750.00.
  definition result.surcharge_amount equals $1,000.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals true
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $250.00
  assertion result.reduced_surcharge_amount = $750.00

#[test]
declaration scope Test_W6LGT02_Reduction_Instalment_Without_Surcharge_Payment:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Instalment_Without_Surcharge_Payment:
  # El aplazamiento garantizado de la deuda sustituye solo el ingreso de la deuda: el primer término
  # del párrafo primero («el ingreso total del importe restante del recargo» en el plazo del art. 62.2
  # abierto con la notificación de la liquidación de «dicho recargo») sigue sin cumplirse, y el
  # párrafo segundo exige la reducción cuando faltan «los ingresos» en plural. Sin reducción:
  # 0.00 de reducción y el recargo íntegro de 1,000.00.
  definition result.surcharge_amount equals $1,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals true
  assertion result.reduction_requirements_met = false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $1,000.00

#[test]
declaration scope Test_W6LGT02_Reduction_All_Three:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_All_Three:
  # Las tres condiciones concurrentes no acumulan reducción: el 25 por ciento se aplica una vez.
  definition result.surcharge_amount equals $1,000.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals true
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $250.00
  assertion result.reduced_surcharge_amount = $750.00

#[test]
declaration scope Test_W6LGT02_Reduction_Instalment_100:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Instalment_100:
  # 100.00 x 0.25 = 25.00 exactos por la vía del aplazamiento garantizado, con el recargo ingresado.
  definition result.surcharge_amount equals $100.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals true
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $25.00
  assertion result.reduced_surcharge_amount = $75.00

#[test]
declaration scope Test_W6LGT02_Reduction_500:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_500:
  # 500.00 x 0.25 = 125.00 exactos.
  definition result.surcharge_amount equals $500.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $125.00
  assertion result.reduced_surcharge_amount = $375.00

#[test]
declaration scope Test_W6LGT02_Reduction_No_Requirement_No_Payment:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_No_Requirement_No_Payment:
  # Párrafo segundo del art. 27.5: sin los ingresos en plazo la reducción se exige y el recargo
  # que queda es el íntegro.
  definition result.surcharge_amount equals $1,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $1,000.00

#[test]
declaration scope Test_W6LGT02_Reduction_Surcharge_Unpaid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Surcharge_Unpaid:
  # Falta el ingreso del importe restante del recargo: no hay reducción.
  definition result.surcharge_amount equals $1,000.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $1,000.00

#[test]
declaration scope Test_W6LGT02_Reduction_Tax_Debt_Unpaid:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Tax_Debt_Unpaid:
  # Falta el ingreso de la deuda resultante de la autoliquidación: no hay reducción.
  definition result.surcharge_amount equals $1,000.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = false
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $1,000.00

#[test]
declaration scope Test_W6LGT02_Reduction_Rounds_1234_57:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Rounds_1234_57:
  # 1,234.57 x 0.25 = 308.6425 -> 308.64; el importe reducido es la resta 1,234.57 - 308.64.
  definition result.surcharge_amount equals $1,234.57
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $308.64
  assertion result.reduced_surcharge_amount = $925.93

#[test]
declaration scope Test_W6LGT02_Reduction_Rounds_33_33:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Rounds_33_33:
  # 33.33 x 0.25 = 8.3325 -> 8.33; 33.33 - 8.33 = 25.00.
  definition result.surcharge_amount equals $33.33
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $8.33
  assertion result.reduced_surcharge_amount = $25.00

#[test]
declaration scope Test_W6LGT02_Reduction_Rounds_Up_0_03:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Rounds_Up_0_03:
  # 0.03 x 0.25 = 0.0075, más de medio céntimo: la reducción es 0.01 y quedan 0.02.
  definition result.surcharge_amount equals $0.03
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $0.01
  assertion result.reduced_surcharge_amount = $0.02

#[test]
declaration scope Test_W6LGT02_Reduction_Rounds_Down_0_05:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Rounds_Down_0_05:
  # 0.05 x 0.25 = 0.0125, menos de dos céntimos: la reducción es 0.01 y quedan 0.04, por la vía del
  # aplazamiento garantizado y con el recargo ingresado en plazo.
  definition result.surcharge_amount equals $0.05
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals true
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $0.01
  assertion result.reduced_surcharge_amount = $0.04

#[test]
declaration scope Test_W6LGT02_Reduction_One_Cent:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_One_Cent:
  # 0.01 x 0.25 = 0.0025, por debajo de medio céntimo: reducción 0.00 y el recargo queda igual.
  definition result.surcharge_amount equals $0.01
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $0.01

#[test]
declaration scope Test_W6LGT02_Reduction_Half_Cent:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Half_Cent:
  # 0.02 x 0.25 = 0.005, medio céntimo exacto: se redondea alejándose de cero, 0.01, y quedan 0.01.
  definition result.surcharge_amount equals $0.02
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $0.01
  assertion result.reduced_surcharge_amount = $0.01

#[test]
declaration scope Test_W6LGT02_Reduction_Zero_Surcharge:
  output result scope Lgt_late_filing_surcharge.LgtLateFilingSurchargeReduction

scope Test_W6LGT02_Reduction_Zero_Surcharge:
  # Recargo nulo: la reducción es 0.00 y el reducido 0.00, con los requisitos cumplidos.
  definition result.surcharge_amount equals $0.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  assertion result.reduction_requirements_met = true
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $0.00
```

## 7. Mapa de umbrales y clases de entrada

Cada umbral que declara el ticket, con los casos que lo prueban. Los umbrales son porcentajes y
plazos, no importes en dinero, así que no hay frontera `u - 0.01` en `$`: la frontera de un tipo es su
literal exacto y la de un plazo, el día anterior, el día del vencimiento y el día siguiente.

| Umbral del backlog | Artículo | Literal exacto | Frontera inferior | Frontera superior | Casos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `1 %` | 27.2, párrafo primero | `0.01` | 0 meses completos (`0.01`) | primer mes completo (`0.02`) | `Scale_Zero_Months_1000`, `Scale_One_Month_1000` |
| `1 % por mes completo` | 27.2, párrafo primero | `1% + 1% × meses` | 0 meses | 11 y 12 meses | `Scale_Eleven_Months_1000`, `Twelve_Months_Exactly_1000` |
| `12 meses` | 27.2, párrafo tercero | aniversario `add_round_down(plazo, 12 month)` | `2026-01-30` y `2025-02-27` | `2026-02-01` y `2025-03-01` | `Twelve_Months_Minus_One_Day_1000`, `Twelve_Months_Exactly_1000`, `Twelve_Months_Plus_One_Day_1000`, `Leap_Deadline_*` |
| `15 %` | 27.2, párrafo tercero | `0.15` | escala del `0.13` en el aniversario | 15 por ciento un día después | `Twelve_Months_Exactly_1000`, `Twelve_Months_Plus_One_Day_1000` |
| `25 %` | 27.5 | `0.25` | `$0.01` → `$0.00` | `$0.02` → `$0.01` | `Reduction_One_Cent`, `Reduction_Half_Cent`, `Reduction_Rounds_*`, `Reduction_500`, `Reduction_Instalment_100` |
| `6 meses` | 27.2, letra a) | aniversario `add_round_down(notificación, 6 month)` | `2026-06-29` y `2024-08-29` | `2026-07-01` y `2024-08-30` | `Waiver_Six_Months_Minus_One_Day`, `Waiver_Six_Months_Exactly`, `Waiver_Six_Months_Plus_One_Day`, `Waiver_Leap_Notice_*` |

Clase de entrada declarada, `boundary_dates` (el ticket la declara `edge_classes_strict: true`):

| Evidencia exigida | Casos |
| :--- | :--- |
| Fecha de fin de mes | `2026-06-30` (`Scale_Zero_Months_1000`), `2026-01-31` y `2026-07-31` (`Scale_Six_Months_3333_33`, `Waiver_Month_End_Notice_*`), `2025-08-31` (`Month_End_Deadline_Scale_1000`, `Interest_August_Deadline_Derived`), `2025-12-31` (`Waiver_First_Day_Of_Period`, `Interest_December_Deadline_Derived`) |
| 29 de febrero bisiesto | `2024-02-29` (`Leap_Deadline_*`, `Interest_Leap_Deadline_Derived`, `Waiver_Leap_Notice_*`) |

Las clases `negative_money`, `zero_divisor` y `empty_and_singleton_list` no las declara este ticket:
sus cinco *scopes* no reciben listas ni importes que se dividan entre cotitulares o períodos, y el
único importe negativo posible (`amount_to_be_paid < 0`) es un error del llamador que el texto legal
no regula.
