> Using Cantabria_young_home_acquisition_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-CB-10 Deducciones por la adquisición o rehabilitación de vivienda habitual y por depósitos en cuentas para menores de 36 años (art. 2.19)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), artículo **2.19**, apartados 1 (líneas 474-481) y 2
(líneas 482-494). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cantabria.json`, con huella
`faf14d42d7ab4304d0178521d411b264f6e5e2723d4440efbbb160ed52c11a56`: dos scopes
(`CantabriaYoungHomeAcquisitionDeduction` y `CantabriaYoungHomeDepositDeduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Artículo 2.19, apartado 1 — adquisición o rehabilitación de vivienda habitual (líneas 474-481)

```text
19\. Deducciones por la adquisición o rehabilitación de vivienda habitual para menores treinta y seis años.

1\. Los contribuyentes menores de treinta y seis años a fecha de devengo del impuesto podrán deducir el 15 % de las cantidades satisfechas en el periodo de que se trate por la adquisición o rehabilitación de la vivienda habitual situada en el territorio de la Comunidad Autónoma de Cantabria que vaya a constituir la residencia habitual del contribuyente. La base máxima de esta deducción será de 9.000 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, y demás gastos derivados de la misma.

Esta deducción podrá aplicarse el ejercicio impositivo en que se realiza la adquisición o rehabilitación de la vivienda y los dos siguientes.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

```

### Artículo 2.19, apartado 2 — depósitos en cuentas de entidades de crédito con convenio (líneas 482-494)

```text
2\. Los contribuyentes menores de treinta y seis años a fecha de devengo del impuesto podrán deducir el 15 % de las cantidades que se depositen en cuentas en entidades de crédito que hayan firmado convenio con el Gobierno de la Comunidad Autónoma de Cantabria, siempre que las cantidades que hayan generado el derecho a la deducción se destinen, a la adquisición o rehabilitación de la vivienda habitual.

La base máxima de esta deducción será de 6.000 euros anuales.

Las cantidades depositadas en cada periodo impositivo que hayan sido objeto de deducción deberán destinarse a la finalidad de adquisición o rehabilitación de la vivienda habitual antes de finalizar el periodo impositivo en el que se cumplan diez años desde el devengo del impuesto correspondiente a los periodos impositivos en que se practicó la deducción.

No darán derecho a deducción las cantidades que se depositen en la cuenta una vez transcurrido el plazo diez años desde la fecha de devengo del impuesto correspondiente al periodo impositivo de apertura de la misma.

Se entenderá que no se incumple el requisito de disposición cuando las cantidades depositadas que hayan generado el derecho a la deducción se repongan o se aporten íntegramente a la misma o a otra entidad de crédito con anterioridad al devengo del Impuesto.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

Las cantidades depositadas en las cuentas que hayan generado el derecho a la deducción no podrán volver a ser objeto de deducción cuando se destinen a la adquisición o rehabilitación de la vivienda habitual.

```

## 1. Fórmula deducida a mano del texto

La deducción de cada apartado es el 15 % de la base de la deducción, y la base está topada por la
letra: «La base máxima de esta deducción será de 9.000 euros anuales» (apartado 1) y «de 6.000 euros
anuales» (apartado 2). El tope recae sobre **la base**, no sobre la cuota, de modo que el importe
máximo deducible es 15 % × 9.000,00 = **1.350,00** en el apartado 1 y 15 % × 6.000,00 = **900,00** en
el apartado 2. Si el tope recayera sobre la cuota, con 9.000,01 euros satisfechos saldrían 1.350,00
igual, pero con 10.000,00 la deducción sería 1.500,00: los casos §2.7 y §9.6 existen para separar
esas dos lecturas.

```
base          = Money.min of cantidades_satisfechas, (9.000,00 | 6.000,00)
deducción     = Money.max of $0, (15 % × base)
```

Las tres condiciones del apartado 1 son conjuntivas —edad, Base liquidable y destino de la vivienda
(esta última, del llamador)— y el texto no declara ninguna incompatibilidad ni preferencia entre
ellas: **no hay `label` ni `exception` que probar en este ticket**. El requisito de la Base
liquidable es condición de la deducción, no una excepción de otra regla, así que un incumplimiento
devuelve `$0.00` y no una excepción de Catala (§3, §4 y §10). Tampoco hay dos supuestos legales que
puedan concurrir sobre la misma definición: los dos apartados son dos scopes independientes, y que un
contribuyente aplique uno no excluye el otro en el texto (la exclusividad de las mismas cantidades la
declara el último párrafo del apartado 2 solo para las cantidades ya deducidas como depósito, y la
gestiona el llamador).

Convenciones que se aplican y su respaldo:

| Regla | Fuente |
| :--- | :--- |
| «inferior a 22.946 / 31.485» → `<` estricto: el valor exacto queda fuera | ADR 003 §1.1 |
| «menores de treinta y seis años» → `completed_age < 36` a la fecha de devengo | ADR 003 §1.1 y §1.3 (integra el ADR 002), art. 61.3.ª LIRPF |
| La cadena se arrastra en `decimal` y se convierte a `money` una sola vez, céntimo más próximo | ADR 003 §3.c.1 y §3.d |
| Suelo `$0` en toda deducción en cuota | ADR 003 §4.1 |

Los umbrales de importe se comparan en `money` contra `money` (ADR 003 §3.b): 22.946,00 y 31.485,00
son importes legales con dos decimales y la comparación es exacta, sin redondeo intermedio.

Un caso concreto de esa cadena conviene fijarlo por escrito antes de leer los casos: 15 % de
8.999,99 es **1.349,9985**, que al céntimo más próximo es 1.350,00 (dista 0,0015 de 1.350,00 y
0,0085 de 1.349,99). Por eso §2.4 llega al tope un céntimo antes del tope legal: es aritmética, no un
error del caso.

## 2. Art. 2.19.1 — el 15 % y la base máxima de 9.000 euros

Contribuyente de 34 años a 31-12-2026 (`taxpayer_birth_date = |1992-06-15|`) y Base liquidable de
10.000,00 euros en tributación individual, de modo que las dos condiciones se cumplen con holgura y
lo único que se mueve es la base de la deducción.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Rate_1_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Rate_1_000_00:
  # 15 % de 1.000,00 = 150,00, muy por debajo del tope: $150.00. Fija el tipo del
  # apartado 1 en el 15 % y no en el 10 % ni en el 20 % de otros artículos.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Rate_2_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Rate_2_000_00:
  # 15 % de 2.000,00 = 300,00 → $300.00. Doble de la base, doble de deducción:
  # no hay ningún tramo intermedio en este artículo.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $2,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_8_990_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_8_990_00:
  # Base netamente por debajo del tope: 15 % de 8.990,00 = 1.348,50 → $1,348.50,
  # exacto, sin fracción de céntimo y todavía sin llegar a los 1.350,00 del tope.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $8,990.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $1,348.50
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_8_999_99:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_8_999_99:
  # u − 0,01 del tope de la base. 15 % de 8.999,99 = 1.349,9985; al céntimo más
  # próximo, $1,350.00 (dista 0,0015 de 1.350,00 y 0,0085 de 1.349,99). El céntimo
  # que falta para el tope lo absorbe el redondeo final, no un recorte del tope.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $8,999.99
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_At_9_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_At_9_000_00:
  # u del tope de la base: 15 % de 9.000,00 = 1.350,00 exactos → $1,350.00. «La base
  # máxima [...] será de 9.000 euros anuales» incluye el valor exacto (es la propia
  # base máxima, no un «inferior a»), y el resultado coincide con el tope de la cuota.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $9,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_Over_9_000_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_Over_9_000_01:
  # u + 0,01 del tope de la base: la base se acota en 9.000,00 y la deducción sigue
  # siendo $1,350.00; el céntimo de más no se deduce.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $9,000.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_50_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_50_000_00:
  # Caso que separa el tope sobre la base del tope sobre la cuota: con 50.000,00
  # satisfechos, el 15 % sería 7.500,00 y el tope sobre la cuota daría 1.350,00;
  # acotando la base sale 15 % × 9.000,00 = $1,350.00. Coincide aquí, pero fija que
  # no aparece ningún importe superior al tope en ningún caso de este fichero.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $50,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $1,350.00
```

## 3. Art. 2.19.1 — frontera de los 22.946 euros en tributación individual

Base de la deducción fijada en 1.000,00 euros (15 % = 150,00) y edad de 34 años en todos los casos:
lo único que cambia es la Base liquidable, que es el requisito del párrafo final.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_Ind_Under_22_945_99:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_Ind_Under_22_945_99:
  # u − 0,01 del requisito individual: 22.945,99 es «inferior a 22.946» y la
  # deducción nace: 15 % × 1.000,00 = $150.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_Ind_At_22_946_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_Ind_At_22_946_00:
  # u del requisito individual: 22.946,00 no es «inferior a» 22.946 → la deducción
  # es $0.00. El valor exacto queda fuera del derecho (ADR 003 §1.1),
  # independientemente de la base de 1.000,00 que se entrega.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_Ind_Over_22_946_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_Ind_Over_22_946_01:
  # u + 0,01 del requisito individual: 22.946,01 tampoco es inferior → $0.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_31_485_00_Individual:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_31_485_00_Individual:
  # El mismo importe que en §4.2 pero en tributación individual: 31.485,00 no es
  # inferior a 22.946, luego $0.00. Fija que el límite de 31.485 solo opera en
  # tributación conjunta y que el llamador no puede colar el límite conjunto.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_22_946_00_Joint:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_22_946_00_Joint:
  # El mismo importe que en §3.2 pero en tributación conjunta: 22.946,00 sí es
  # inferior a 31.485 → $150.00. Los dos casos (§3.2 y este) son el par que prueba
  # que el umbral se elige por `filing_mode` y no por un único número.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  definition result.filing_mode equals Joint
  assertion result.young_home_acquisition_deduction = $150.00
```

## 4. Art. 2.19.1 — frontera de los 31.485 euros en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_Under_31_484_99:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_Under_31_484_99:
  # u − 0,01 del requisito conjunto: 31.484,99 es inferior a 31.485 → $150.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  definition result.filing_mode equals Joint
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_At_31_485_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_At_31_485_00:
  # u del requisito conjunto: 31.485,00 no es inferior a 31.485 → $0.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  definition result.filing_mode equals Joint
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_Over_31_485_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_Over_31_485_01:
  # u + 0,01 del requisito conjunto: 31.485,01 → $0.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  definition result.filing_mode equals Joint
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_Zero:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Income_Joint_Zero:
  # Base liquidable cero en conjunta: 0,00 < 31.485 → requisito cumplido y la
  # deducción depende solo de la base: 15 % × 1.000,00 = $150.00. Ni el cero del
  # importe hace sospechar un «sin base no hay deducción» que el texto no dice.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_home_acquisition_deduction = $150.00
```

## 5. Art. 2.19.1 — frontera de los 36 años al devengo

Edad medida «a fecha de devengo del impuesto» (art. 61.3.ª LIRPF, ADR 003 §1.3): años cumplidos el
día del devengo o antes. «Menores de treinta y seis» es `completed_age < 36`, así que 36 años
cumplidos quedan fuera, también si se cumplen ese mismo 31 de diciembre. En todos los casos de este
apartado la base de la deducción es 1.000,00 (15 % = 150,00) y la Base liquidable 10.000,00 en
individual, de modo que solo mueve el resultado la edad.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_35:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_35:
  # u − 1 año: nacido el 01-01-1991, el 31-12-2026 tiene 35 años cumplidos (los
  # cumplió el 01-01-2026) → menor de 36 → $150.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_36:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_36:
  # u exacta: nacido el 01-01-1990, los 36 años se cumplieron el 01-01-2026, así
  # que el 31-12-2026 tiene 36 y no es «menor de treinta y seis» → $0.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_35_One_Day_Before_Birthday:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_35_One_Day_Before_Birthday:
  # u − 1 día: nacido el 02-01-1991, los 36 no llegan hasta el 02-01-2027, de modo
  # que el 31-12-2026 tiene 35 → $150.00. Es el compañero exacto de §5.2: un día
  # de nacimiento cambia el lado de la frontera.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-02|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_36_On_Birthday_Last_Day:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_36_On_Birthday_Last_Day:
  # Fin de año como cumpleaños: nacido el 31-12-1990, los 36 años se cumplen el
  # 31-12-2026, la propia fecha de devengo, luego ese día ya tiene 36 → $0.00. La
  # edad se mide al devengo incluido, no al día anterior.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_35_On_Birthday_Last_Day:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_35_On_Birthday_Last_Day:
  # El mismo 31 de diciembre como cumpleaños, un año después: nacido el 31-12-1991,
  # ese día cumple 35 → $150.00. El par §5.4/§5.5 aísla el día del cumpleaños de la
  # fecha de devengo.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_Month_End_Birthday:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_Month_End_Birthday:
  # Fin de mes como cumpleaños: nacido el 31-03-1991, el 31-03-2026 cumple 35 y el
  # devengo es el 31-03-2026 → $150.00. Fija que el día 31 de un mes de 31 días no
  # se confunde con el 30 al comparar (mes, día).
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-03-31|
  definition result.accrual_date equals |2026-03-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

## 6. Art. 2.19.1 — el 29 de febrero

La edad se computa con (año, mes, día) y el 29 de febrero solo existe en año bisiesto: 1992 y 2028 lo
son, 2026 no. Los cuatro casos fijan la aritmética sin depender de ninguna fecha inexistente.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_Leap_Birthday_Before:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_Leap_Birthday_Before:
  # Nacido el 29-02-1992 y devengo el 27-02-2026: todavía no ha llegado el día del
  # cumpleaños de 2026, así que tiene 33 años cumplidos (los 34 los cumple el
  # 28 o el 29 de febrero de 2026, después del devengo) → $150.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-02-27|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_Leap_Birthday_After:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_Leap_Birthday_After:
  # El mismo nacido el 29-02-1992, con el devengo el 01-03-2026: el cumpleaños de
  # 2026 ya pasó (se cumpliera el 28 o el 29 de febrero), luego tiene 34 años
  # cumplidos y sigue siendo menor de 36 → $150.00.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_Leap_Accrual_35:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_Leap_Accrual_35:
  # Devengo en año bisiesto, 29-02-2028, con nacimiento el 01-03-1992: los 36 años
  # llegan el 01-03-2028, un día después, de modo que el 29-02-2028 tiene 35 →
  # $150.00. Un devengo que solo existe cada cuatro años.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-03-01|
  definition result.accrual_date equals |2028-02-29|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Age_36_On_Leap_Day:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Age_36_On_Leap_Day:
  # Cumpleaños bisiesto justo en el devengo: nacido el 29-02-1992, el 29-02-2028
  # cumple 36 años → $0.00. Es la frontera exacta de la edad sobre una fecha que
  # solo existe en año bisiesto.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

## 7. Art. 2.19.1 — importes negativos y el suelo de la deducción

Toda deducción en cuota es una minoración y su importe nunca es negativo: si una entrada fuera de
dominio diera un resultado negativo, la salida se acota en `$0` (ADR 003 §4.1). Un importe negativo
de cantidades satisfechas no tiene encaje legal —no se «satisface» una cantidad negativa— y el
*scope* no lo corrige ni lo premia.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Negative_Expenses_1_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Negative_Expenses_1_000_00:
  # Cantidades satisfechas −$1.000,00: 15 % de −1.000,00 = −150,00, y el suelo de
  # la deducción lo deja en $0.00. Nunca −$150.00. El resto de condiciones se
  # cumplen (34 años, 10.000,00 de base liquidable) para que solo actúe el suelo.
  definition result.acquisition_or_rehabilitation_expenses_paid equals -$1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Negative_Expenses_0_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Negative_Expenses_0_01:
  # El importe negativo más pequeño: −$0,01. 15 % de −0,01 = −0,0015, que redondeado
  # a céntimo es −0,00 y acotado por el suelo, $0.00. Fija que el suelo se aplica
  # también al céntimo y no deja pasar un «−$0.00» con signo.
  definition result.acquisition_or_rehabilitation_expenses_paid equals -$0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Negative_Income:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Negative_Income:
  # Base liquidable −$100.000,00 (dato fuera de dominio del llamador): es inferior a
  # 22.946, así que el requisito del párrafo final se cumple y la deducción se
  # calcula sobre las cantidades: 15 % × 1.000,00 = $150.00. El requisito es una
  # comparación con el umbral, no una condición de positividad que el texto no dice.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals -$100,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $150.00
```

## 8. Art. 2.19.1 — cero y céntimos de base

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_0_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_0_00:
  # Base de la deducción $0,00: 15 % de 0,00 = $0.00. El suelo y el cero coinciden,
  # así que el caso solo prueba que no aparece un importe distinto de cero.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $0.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_0_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_0_01:
  # $0,01 de base: 15 % = 0,0015, por debajo del medio céntimo, luego $0.00. El
  # umbral del céntimo no se alcanza y no se inventa un céntimo de deducción.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_0_04:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_0_04:
  # $0,04 de base: 15 % = 0,006 → al céntimo más próximo, $0.01. Es el primer
  # importe de base que produce un céntimo de deducción, y separa el redondeo del
  # truncamiento (que daría $0.00).
  definition result.acquisition_or_rehabilitation_expenses_paid equals $0.04
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2191_Base_1_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
scope Test_Oracle_Cantabria_CB10_Art2191_Base_1_00:
  # $1,00 de base: 15 % = $0.15 exactos. Un importe pequeño no se redondea a cero
  # ni se eleva: el céntimo se ve.
  definition result.acquisition_or_rehabilitation_expenses_paid equals $1.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_acquisition_deduction = $0.15
```

## 9. Art. 2.19.2 — el 15 % y la base máxima de 6.000 euros

Mismos datos de edad y de Base liquidable que el §2; lo único que cambia es la base del depósito, cuyo
tope es 6.000,00 euros y no 9.000,00.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Rate_1_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Rate_1_000_00:
  # 15 % de 1.000,00 depositados = 150,00 → $150.00. Mismo tipo que el apartado 1.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_5_990_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_5_990_00:
  # 15 % de 5.990,00 = 898,50 → $898.50, por debajo del tope de 900,00 y sin
  # fracción de céntimo.
  definition result.deposits_in_qualifying_accounts equals $5,990.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $898.50
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_5_999_99:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_5_999_99:
  # u − 0,01 del tope de la base del depósito: 15 % de 5.999,99 = 899,9985; al
  # céntimo más próximo, $900.00 (dista 0,0015 de 900,00 y 0,0085 de 899,99).
  definition result.deposits_in_qualifying_accounts equals $5,999.99
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_At_6_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_At_6_000_00:
  # u del tope: 15 % de 6.000,00 = 900,00 exactos → $900.00.
  definition result.deposits_in_qualifying_accounts equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_Over_6_000_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_Over_6_000_01:
  # u + 0,01: la base se acota en 6.000,00 y la deducción no pasa de $900.00.
  definition result.deposits_in_qualifying_accounts equals $6,000.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_20_000_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_20_000_00:
  # Depósitos muy por encima del tope: 15 % × 6.000,00 = $900.00 y no 3.000,00.
  definition result.deposits_in_qualifying_accounts equals $20,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $900.00
```

## 10. Art. 2.19.2 — requisito de Base liquidable (el mismo de los 22.946 / 31.485 euros)

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Income_Ind_Under_22_945_99:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Income_Ind_Under_22_945_99:
  # u − 0,01 en individual: 22.945,99 < 22.946 → deducción 15 % × 1.000,00 = $150.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Income_Ind_At_22_946_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Income_Ind_At_22_946_00:
  # u en individual: 22.946,00 no es inferior a 22.946 → $0.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Income_Ind_Over_22_946_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Income_Ind_Over_22_946_01:
  # u + 0,01 en individual: 22.946,01 → $0.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Income_Joint_Under_31_484_99:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Income_Joint_Under_31_484_99:
  # u − 0,01 en conjunta: 31.484,99 < 31.485 → $150.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  definition result.filing_mode equals Joint
  assertion result.young_home_deposit_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Income_Joint_At_31_485_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Income_Joint_At_31_485_00:
  # u en conjunta: 31.485,00 → $0.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  definition result.filing_mode equals Joint
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Income_Joint_Over_31_485_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Income_Joint_Over_31_485_01:
  # u + 0,01 en conjunta: 31.485,01 → $0.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  definition result.filing_mode equals Joint
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Income_22_946_00_Individual_From_Joint_Level:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Income_22_946_00_Individual_From_Joint_Level:
  # 22.946,00 en individual: justo el límite individual, luego $0.00; el mismo
  # importe en conjunta daría $150.00 (§11 no lo repite, lo prueba §3.5 en el otro
  # scope). Fija que el límite conjunto de 31.485 no se aplica por defecto.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

## 11. Art. 2.19.2 — frontera de los 36 años al devengo

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Age_35:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Age_35:
  # 35 años cumplidos al devengo (nacido el 01-01-1991) → $150.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Age_36:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Age_36:
  # 36 años cumplidos al devengo (nacido el 01-01-1990) → $0.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Age_36_On_Birthday_Last_Day:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Age_36_On_Birthday_Last_Day:
  # Cumpleaños el mismo día del devengo (31-12-1990 → 36 años el 31-12-2026):
  # la edad se mide al devengo incluido → $0.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Age_36_On_Leap_Day:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Age_36_On_Leap_Day:
  # Cumpleaños bisiesto en el devengo bisiesto: 29-02-1992 → 36 años el
  # 29-02-2028 → $0.00.
  definition result.deposits_in_qualifying_accounts equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

## 12. Art. 2.19.2 — importes negativos, cero y céntimos

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Negative_Deposits_500_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Negative_Deposits_500_00:
  # Depósitos −$500,00: 15 % = −75,00 y el suelo de la deducción lo deja en $0.00.
  definition result.deposits_in_qualifying_accounts equals -$500.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Negative_Deposits_0_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Negative_Deposits_0_01:
  # −$0,01 depositados: 15 % = −0,0015 → acotado, $0.00.
  definition result.deposits_in_qualifying_accounts equals -$0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_0_00:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_0_00:
  # Ningún depósito: 15 % de 0,00 = $0.00.
  definition result.deposits_in_qualifying_accounts equals $0.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_0_01:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_0_01:
  # $0,01 depositados: 15 % = 0,0015 < medio céntimo → $0.00.
  definition result.deposits_in_qualifying_accounts equals $0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Art2192_Base_0_04:
  output result scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Art2192_Base_0_04:
  # $0,04 depositados: 15 % = 0,006 → $0.01 al céntimo más próximo.
  definition result.deposits_in_qualifying_accounts equals $0.04
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.taxpayer_income_minus_allowance equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.young_home_deposit_deduction = $0.01
```

## 13. Los dos apartados en el mismo contribuyente: topes distintos

Los dos scopes son independientes en la metadata congelada y tienen bases máximas distintas, de modo
que la misma cantidad entregada a los dos da importes distintos. Un caso con los dos scopes a la vez
fija que 9.000,00 y 6.000,00 no se confunden.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Both_Scopes_Distinct_Caps:
  output adquisicion scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
  output deposito scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Both_Scopes_Distinct_Caps:
  # Mismo contribuyente de 34 años con 10.000,00 de base liquidable y 9.000,00
  # entregados a cada apartado. Adquisición: base acotada en 9.000,00 →
  # 15 % × 9.000,00 = $1,350.00. Depósito: base acotada en 6.000,00 →
  # 15 % × 6.000,00 = $900.00. Ni 1.350,00 en los dos ni 900,00 en los dos: los
  # topes son distintos porque el texto fija 9.000 euros en el 2.19.1 y 6.000 en
  # el 2.19.2.
  definition adquisicion.acquisition_or_rehabilitation_expenses_paid equals $9,000.00
  definition adquisicion.taxpayer_birth_date equals |1992-06-15|
  definition adquisicion.accrual_date equals |2026-12-31|
  definition adquisicion.taxpayer_income_minus_allowance equals $10,000.00
  definition adquisicion.filing_mode equals Individual
  definition deposito.deposits_in_qualifying_accounts equals $9,000.00
  definition deposito.taxpayer_birth_date equals |1992-06-15|
  definition deposito.accrual_date equals |2026-12-31|
  definition deposito.taxpayer_income_minus_allowance equals $10,000.00
  definition deposito.filing_mode equals Individual
  assertion adquisicion.young_home_acquisition_deduction = $1,350.00
  assertion deposito.young_home_deposit_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB10_Both_Scopes_Requirement_Fails:
  output adquisicion scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeAcquisitionDeduction
  output deposito scope Cantabria_young_home_acquisition_deduction.CantabriaYoungHomeDepositDeduction
scope Test_Oracle_Cantabria_CB10_Both_Scopes_Requirement_Fails:
  # El requisito del párrafo final es idéntico en los dos apartados y también falla
  # en los dos: 31.485,00 en tributación individual no es inferior a 22.946, luego
  # adquisición $0.00 y depósito $0.00, aunque las bases (1.000,00 cada una)
  # darían 150,00. Que el fallo sea simultáneo no es una excepción: son dos scopes
  # con la misma condición copiada del texto.
  definition adquisicion.acquisition_or_rehabilitation_expenses_paid equals $1,000.00
  definition adquisicion.taxpayer_birth_date equals |1992-06-15|
  definition adquisicion.accrual_date equals |2026-12-31|
  definition adquisicion.taxpayer_income_minus_allowance equals $31,485.00
  definition adquisicion.filing_mode equals Individual
  definition deposito.deposits_in_qualifying_accounts equals $1,000.00
  definition deposito.taxpayer_birth_date equals |1992-06-15|
  definition deposito.accrual_date equals |2026-12-31|
  definition deposito.taxpayer_income_minus_allowance equals $31,485.00
  definition deposito.filing_mode equals Individual
  assertion adquisicion.young_home_acquisition_deduction = $0.00
  assertion deposito.young_home_deposit_deduction = $0.00
```

## 14. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Dónde se prueba |
| :--- | :--- |
| 15 % (apartado 1) | §2.1, §2.2, §2.3 y §8.4 (1.000,00 → 150,00; 2.000,00 → 300,00) |
| 15 % (apartado 2) | §9.1 y §13.1 (1.000,00 → 150,00 sobre la base topada) |
| 36 años (apartado 1) | §5.1 (35), §5.2 (36), §5.3 (un día antes del 36), §5.4 y §5.5 (cumpleaños el 31-12), §5.6 (fin de mes), §6.1-§6.4 (29 de febrero) |
| 36 años (apartado 2) | §11.1 (35), §11.2 (36), §11.3 (cumpleaños el 31-12), §11.4 (29 de febrero bisiesto) |
| $22.946,00 (individual) | §3.1 / §3.2 / §3.3 (22.945,99 / 22.946,00 / 22.946,01), §3.4 (31.485,00 en individual → $0), §3.5 (22.946,00 en conjunta → $150) |
| $31.485,00 (conjunta) | §4.1 / §4.2 / §4.3 (31.484,99 / 31.485,00 / 31.485,01), §4.4 (base liquidable 0) |
| $9.000,00 (base máxima del apartado 1) | §2.3 (8.990,00 → 1.348,50), §2.4 (8.999,99 → 1.350,00 por redondeo), §2.5 (9.000,00), §2.6 (9.000,01), §2.7 (50.000,00) |
| $6.000,00 (base máxima del apartado 2) | §9.2 (5.990,00 → 898,50), §9.3 (5.999,99), §9.4 (6.000,00), §9.5 (6.000,01), §9.6 (20.000,00) |
| Requisito de Base liquidable en el apartado 2 | §10.1-§10.7 |

| Clase de entrada | Evidencia |
| :--- | :--- |
| `negative_money` | §7.1 (−$1.000,00 → $0.00), §7.2 (−$0,01 → $0.00), §7.3 (base liquidable −$100.000,00 → $150.00), §12.1 (−$500,00), §12.2 (−$0,01) |
| `boundary_dates` | §5.4 y §5.5 (cumpleaños el 31-12 con devengo el 31-12-2026), §5.3 (un día después del cumpleaños), §5.6 (31-03 como cumpleaños), §6.1-§6.4 (29-02 de 1992 y devengo el 29-02-2028), §11.3 y §11.4 |

No hay lista vacía ni de un solo elemento que probar: la metadata congelada de este ticket no declara
ninguna entrada de tipo lista. Tampoco hay ningún divisor que pueda valer cero (`zero_divisor_fields`
está vacío en el backlog): el 15 % es un producto por un literal, no un cociente, y los dos textos no
tienen prorrateos ni fracciones de titularidad. Y no hay escala autonómica en este ticket: los tramos
de escala que menciona el protocolo pertenecen al ticket de `Cantabria_scale`, no al art. 2.19.

Tampoco hay `label` ni `exception` que encadenar: el art. 2.19 no declara incompatibilidades ni
supuestos que se hagan prevalecer unos sobre otros. Las tres condiciones del apartado 1 (edad, Base
liquidable y destino de la vivienda) se acumulan con `and`, y el apartado 2 añade el plazo de diez
años y la prohibición de deducir dos veces las mismas cantidades como reglas del llamador, que
entrega en cada ejercicio solo las cantidades que dan derecho. Si el módulo introduce un `label` para
silenciar alguna de esas condiciones, estos casos lo delatan: un incumplimiento debe devolver `$0.00`
y no una excepción de Catala.

### 14.1 Una limitación del formato, no del modelo

Un `scope` de test de Catala solo expone los **outputs** del scope que prueba: los `internal` de la
metadata congelada (`taxpayer_age`, `requirements_met`, `deduction_before_cap`) no se pueden aseverar
desde aquí y el typecheck lo rechaza con «is not a declared output of scope». Por eso todas las
aserciones de este fichero son sobre `young_home_acquisition_deduction` y
`young_home_deposit_deduction`, y cada caso elige las entradas de modo que el valor del output
identifique unívocamente qué rama legal se ha aplicado: importes por debajo y por encima de la base
máxima separan el tipo del tope, y las Bases liquidables de 22.945,99 / 22.946,00 y 31.484,99 /
31.485,00 separan el requisito de la edad y del tipo.
