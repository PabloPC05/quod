> Module Cantabria_young_home_acquisition_deduction
> Using Fiscal_types

# W2-CB-10 — Deducciones por adquisición o rehabilitación de vivienda habitual y por depósitos en cuentas para menores de 36 años (art. 2.19)

Las dos deducciones de la cuota íntegra autonómica cántabra que el art. 2.19 reserva a los
contribuyentes menores de treinta y seis años: la del apartado 1, que minora el 15 % de las
cantidades satisfechas por la adquisición o rehabilitación de la vivienda habitual con una base
máxima de 9.000 euros anuales, y la del apartado 2, que aplica el mismo 15 % a las cantidades
depositadas en cuentas de entidades de crédito con convenio con el Gobierno de Cantabria, con una
base máxima de 6.000 euros anuales. Las dos exigen, en su párrafo final, que la base liquidable del
periodo después de las reducciones por mínimo personal y familiar quede por debajo de 22.946 euros
en tributación individual o de 31.485 euros en tributación conjunta. Cada `scope` calcula y publica
su propio importe; la aplicación de los dos a la cuota líquida autonómica, el reparto entre
declarantes, el plazo de diez años del apartado 2 y la suma con el resto de deducciones son del
ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 474 a 481 para el art. 2.19.1 y 482 a 494 para
el art. 2.19.2. Se omiten las notas `<small>` de consolidación (historial de reformas), que no
forman parte del texto articulado (`sources/README.md`). El apartado 19 lo añadió el art. 2.Siete
de la Ley de Cantabria 5/2026 con efectos desde el 1 de mayo de 2026; el Manual práctico de Renta
2025 no lo recoge, de modo que los umbrales y las bases máximas se toman del texto fijado y la
falta de cita del Manual queda anotada como duda documental.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos del párrafo final son derecho a la deducción, no datos del importe.** La edad
   menor de treinta y seis años a la fecha de devengo y la base liquidable por debajo del umbral se
   modelan con una regla general de `$0` y una sola `exception` encadenada, con condición positiva
   (`AGENTS.md` §1.2 y ADR 003 §4.3): un único supuesto de hecho, la conjunción de los dos
   requisitos, no dos supuestos alternativos que pudieran concurrir y provocar un `Conflict`.
2. **La edad se computa a la fecha de devengo del Impuesto.** El art. 61.3.ª LIRPF toma esa fecha
   como referencia de las circunstancias personales; el `scope` recibe las dos fechas y calcula los
   años cumplidos con `Fiscal_types.CompletedAge`, que es también la única implementación de la
   frontera del aniversario (ADR 001 y ADR 003 §1.3).
3. **«Menores de treinta y seis años» e «inferior a 22.946 o 31.485 euros» son desigualdades
   estrictas** (ADR 003 §1.1): treinta y seis años cumplidos en la fecha de devengo y 22.946,00 o
   31.485,00 euros exactos no dan derecho a la deducción.
4. **La base máxima acota la base, no la cuota.** El texto dice «La base máxima de esta deducción
   será de 9.000 euros anuales» y «será de 6.000 euros anuales»; son bases de la deducción —así se
   registran en los `fixed_amounts` del backlog—, de modo que el tope se aplica con `Money.min`
   sobre las cantidades satisfechas antes del 15 % y no sobre el producto. El resultado equivale a
   un máximo de 1.350,00 euros en el apartado 1 y de 900,00 euros en el apartado 2, pero el módulo
   respeta la letra y acota la base.
5. **Una sola conversión a `money` por deducción (ADR 003 §3.d.1).** El 15 % se compone en
   `decimal` sobre la base ya acotada y la conversión a `money` es única, al aplicar el suelo en
   `$0` de las deducciones en cuota (ADR 003 §4.1): una cantidad satisfecha negativa, que es un
   dato fuera de dominio del llamador, nunca produce una deducción negativa.
6. **El límite de base liquidable se elige por modalidad de tributación, no se reparte.** Los dos
   apartados fijan 22.946 euros en la declaración individual y 31.485 en la conjunta: el umbral es
   de la declaración, igual que en el resto de deducciones cántabras con ese requisito.
7. **El período de la deducción y el plazo de diez años son del llamador.** El apartado 1 se aplica
   «el ejercicio impositivo en que se realiza la adquisición o rehabilitación de la vivienda y los
   dos siguientes» y el apartado 2 somete el depósito a un plazo de diez años desde el devengo y
   prohíbe deducir dos veces las mismas cantidades: el `scope` recibe en cada ejercicio las
   cantidades del período ya depuradas y no reconstruye esas condiciones.
8. **Clases de entrada del ticket.** `negative_money` se cubre con cantidades satisfechas y
   depósitos negativos que dejan la deducción en `$0` (ADR 003 §4.1 y §4.4); `boundary_dates` se
   cubre con nacimientos que cumplen los treinta y seis años justo en la fecha de devengo, con el
   día anterior y con el 29 de febrero de un año bisiesto.

## Texto literal

### Artículo 2. Deducciones sobre la cuota íntegra autonómica. Apartado 19. Deducciones por la adquisición o rehabilitación de vivienda habitual para menores treinta y seis años. Apartado 1.

19\. Deducciones por la adquisición o rehabilitación de vivienda habitual para menores treinta y seis años.

1\. Los contribuyentes menores de treinta y seis años a fecha de devengo del impuesto podrán deducir el 15 % de las cantidades satisfechas en el periodo de que se trate por la adquisición o rehabilitación de la vivienda habitual situada en el territorio de la Comunidad Autónoma de Cantabria que vaya a constituir la residencia habitual del contribuyente. La base máxima de esta deducción será de 9.000 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, y demás gastos derivados de la misma.

Esta deducción podrá aplicarse el ejercicio impositivo en que se realiza la adquisición o rehabilitación de la vivienda y los dos siguientes.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

### Artículo 2. Apartado 19.2. Deducción por las cantidades depositadas en cuentas para la adquisición o rehabilitación de la vivienda habitual.

2\. Los contribuyentes menores de treinta y seis años a fecha de devengo del impuesto podrán deducir el 15 % de las cantidades que se depositen en cuentas en entidades de crédito que hayan firmado convenio con el Gobierno de la Comunidad Autónoma de Cantabria, siempre que las cantidades que hayan generado el derecho a la deducción se destinen, a la adquisición o rehabilitación de la vivienda habitual.

La base máxima de esta deducción será de 6.000 euros anuales.

Las cantidades depositadas en cada periodo impositivo que hayan sido objeto de deducción deberán destinarse a la finalidad de adquisición o rehabilitación de la vivienda habitual antes de finalizar el periodo impositivo en el que se cumplan diez años desde el devengo del impuesto correspondiente a los periodos impositivos en que se practicó la deducción.

No darán derecho a deducción las cantidades que se depositen en la cuenta una vez transcurrido el plazo diez años desde la fecha de devengo del impuesto correspondiente al periodo impositivo de apertura de la misma.

Se entenderá que no se incumple el requisito de disposición cuando las cantidades depositadas que hayan generado el derecho a la deducción se repongan o se aporten íntegramente a la misma o a otra entidad de crédito con anterioridad al devengo del Impuesto.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.

Las cantidades depositadas en las cuentas que hayan generado el derecho a la deducción no podrán volver a ser objeto de deducción cuando se destinen a la adquisición o rehabilitación de la vivienda habitual.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-10`, huella `faf14d42d7ab4304d0178521d411b264f6e5e2723d4440efbbb160ed52c11a56`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaYoungHomeAcquisitionDeduction:
  # Art. 2.19.1: «Los contribuyentes menores de treinta y seis años a fecha de devengo del
  # impuesto podrán deducir el 15 % de las cantidades satisfechas en el periodo de que se trate
  # por la adquisición o rehabilitación de la vivienda habitual situada en el territorio de la
  # Comunidad Autónoma de Cantabria [...] La base máxima de esta deducción será de 9.000 euros
  # anuales».
  input acquisition_or_rehabilitation_expenses_paid content money
  input taxpayer_birth_date content date
  # Art. 2.19.1: la edad se mide «a fecha de devengo del impuesto» (art. 61.3.ª LIRPF).
  input accrual_date content date
  # Art. 2.19.1, párrafo final: «Que la base liquidable del periodo, después de las reducciones
  # por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a
  # 31.485 euros en tributación conjunta».
  input taxpayer_income_minus_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal requirements_met content boolean
  internal deduction_before_cap content decimal
  output young_home_acquisition_deduction content money

declaration scope CantabriaYoungHomeDepositDeduction:
  # Art. 2.19.2: «podrán deducir el 15 % de las cantidades que se depositen en cuentas en
  # entidades de crédito que hayan firmado convenio con el Gobierno de la Comunidad Autónoma de
  # Cantabria, siempre que las cantidades que hayan generado el derecho a la deducción se destinen,
  # a la adquisición o rehabilitación de la vivienda habitual. La base máxima de esta deducción
  # será de 6.000 euros anuales».
  input deposits_in_qualifying_accounts content money
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 2.19.2, párrafos quinto y sexto: mismo requisito de base liquidable que el apartado 1, con
  # el límite de diez años desde el devengo para destinar el depósito y la prohibición de deducir
  # dos veces las mismas cantidades, que son del llamador.
  input taxpayer_income_minus_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal requirements_met content boolean
  internal deduction_before_cap content decimal
  output young_home_deposit_deduction content money
```

## Implementación

```catala
scope CantabriaYoungHomeAcquisitionDeduction:
  # Art. 2.19.1 y art. 61.3.ª LIRPF: la edad se computa en años cumplidos a la fecha de devengo
  # del Impuesto, que el llamador entrega ya resuelta en `accrual_date` (ADR 001 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 2.19.1: «Los contribuyentes menores de treinta y seis años a fecha de devengo del
  # impuesto» y «Requisito para la deducción: Que la base liquidable del periodo, después de las
  # reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual
  # o a 31.485 euros en tributación conjunta». «Menor de» e «inferior a» son desigualdades
  # estrictas (ADR 003 §1.1): 36 años cumplidos en el devengo y el umbral exacto quedan fuera. El
  # umbral se elige por modalidad de declaración y la renta entra ya resuelta por el llamador, sin
  # recortarse para comparar (ADR 003 §4.2 y §4.4).
  definition requirements_met equals
    taxpayer_age < 36
    and (if filing_mode = Individual
         then taxpayer_income_minus_allowance < $22,946
         else taxpayer_income_minus_allowance < $31,485)

  # Art. 2.19.1: «La base máxima de esta deducción será de 9.000 euros anuales». La base máxima es
  # un importe legal, en `money` y con `Money.min` (ADR 003 §3.b), y acota la base antes del 15 %,
  # porque es la base —no la cuota— la que el texto limita. El 15 % se compone después en `decimal`
  # y la conversión a `money` será única (ADR 003 §3.d.1).
  definition deduction_before_cap equals
    15% * (decimal of (Money.min of $9,000, acquisition_or_rehabilitation_expenses_paid))

  # Art. 2.19.1: sin los requisitos del párrafo final —edad menor de treinta y seis años a la fecha
  # de devengo y base liquidable por debajo del umbral— no hay derecho a la deducción. Es la regla
  # general del `scope` y el derecho es su `exception`, con condición positiva (AGENTS.md §1.2).
  label no_right_to_young_home_acquisition_deduction_art_2_19_1
  definition young_home_acquisition_deduction equals $0

  # Art. 2.19.1: el 15 % de las cantidades satisfechas por la adquisición o rehabilitación de la
  # vivienda habitual, con la base acotada en 9.000 euros anuales y el suelo en `$0` de toda
  # deducción en cuota (ADR 003 §4.1). La conversión desde el `decimal` es la única de la cadena
  # (ADR 003 §3.d.1). La vivienda situada en Cantabria y destinada a residencia habitual del
  # contribuyente, así como el ejercicio al que se imputa la deducción, son precondiciones del
  # llamador (notas del ticket).
  label young_home_acquisition_deduction_art_2_19_1
  exception no_right_to_young_home_acquisition_deduction_art_2_19_1
  definition young_home_acquisition_deduction
  under condition requirements_met
  consequence equals Money.max of ($0, ($1.00 * deduction_before_cap))
```

```catala
scope CantabriaYoungHomeDepositDeduction:
  # Art. 2.19.2: la edad se mide igual que en el apartado 1, «a fecha de devengo del impuesto»
  # (art. 61.3.ª LIRPF), con `Fiscal_types.CompletedAge` (ADR 001 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 2.19.2, párrafo quinto: «Requisito para la deducción: Que la base liquidable del periodo,
  # después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en
  # tributación individual o a 31.485 euros en tributación conjunta». El mismo requisito, con la
  # misma desigualdad estricta que el apartado 1 (ADR 003 §1.1) y el mismo umbral por modalidad de
  # declaración. El plazo de diez años para destinar el depósito y la prohibición de deducir dos
  # veces las mismas cantidades son reglas del llamador (notas del ticket y contrato del `scope`).
  definition requirements_met equals
    taxpayer_age < 36
    and (if filing_mode = Individual
         then taxpayer_income_minus_allowance < $22,946
         else taxpayer_income_minus_allowance < $31,485)

  # Art. 2.19.2, párrafo segundo: «La base máxima de esta deducción será de 6.000 euros anuales».
  # Acota la base de los depósitos antes del 15 %, en `money` y con `Money.min` (ADR 003 §3.b), y
  # el porcentaje se compone en `decimal` para que la conversión a `money` sea única (ADR 003
  # §3.d.1).
  definition deduction_before_cap equals
    15% * (decimal of (Money.min of $6,000, deposits_in_qualifying_accounts))

  # Art. 2.19.2: sin los requisitos —edad a la fecha de devengo y base liquidable por debajo del
  # umbral— no hay derecho a la deducción; el depósito en una cuenta de entidad de crédito con
  # convenio con el Gobierno de Cantabria y su destino a la adquisición o rehabilitación de la
  # vivienda habitual son precondiciones del llamador (notas del ticket). Regla general del `scope`
  # y derecho como su única `exception`, con condición positiva (AGENTS.md §1.2).
  label no_right_to_young_home_deposit_deduction_art_2_19_2
  definition young_home_deposit_deduction equals $0

  # Art. 2.19.2: el 15 % de las cantidades depositadas, con la base acotada en 6.000 euros anuales
  # y el suelo en `$0` de toda deducción en cuota (ADR 003 §4.1). La conversión desde el `decimal`
  # es la única de la cadena (ADR 003 §3.d.1).
  label young_home_deposit_deduction_art_2_19_2
  exception no_right_to_young_home_deposit_deduction_art_2_19_2
  definition young_home_deposit_deduction
  under condition requirements_met
  consequence equals Money.max of ($0, ($1.00 * deduction_before_cap))
```
