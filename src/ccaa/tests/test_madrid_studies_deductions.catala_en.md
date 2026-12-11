> Using Madrid_studies_deductions

# Tests (Coder) — W2-M-13 Deducción por intereses de préstamos a estudios de Grado, Máster y Doctorado y por estudios cursados por jóvenes menores de 30 años (arts. 12 bis y 12 ter)

Cubre los cinco umbrales del ticket: el tope de **400,00 euros**, el porcentaje del **50 por
ciento**, la edad de **30 años** y los **300 días** de alta del art. 12 ter, y los **5 meses** de
concurrencia del apartado 2. Los cuatro primeros son entradas del contrato congelado y se prueban
en `u - 0,01`, `u` y `u + 0,01` (o en el entero anterior y posterior: 29, 30 y 31 años; 299, 300 y
301 días). Los 5 meses no tienen entrada en la `catala-metadata` congelada —decisión 11 del
módulo—, así que se documentan con el caso de 150 días de alta, que no llega a los 300 días y no
genera deducción.

La clase de entrada del ticket es `empty_and_singleton_list`: la lista de préstamos del art. 12 bis
se prueba vacía (sin préstamos de entidad de crédito, que da `$0.00` sin regla aparte) y con un solo
elemento. El extremo inferior del importe se prueba en `$0.00` y en `$0.01` en los dos *scope*: un
céntimo de intereses se deduce entero y un céntimo de matrícula da medio céntimo, que `money`
redondea a `$0.01`.

El art. 12 bis no tiene tope (decisión 1), de modo que su umbral es el propio importe: se comprueba
que 5.000,00 euros de intereses se deducen íntegros, frente al tope de 1.031 euros del art. 12 del
mismo Texto Refundido. El art. 12 ter se prueba además con dos fracciones de céntimo que solo salen
bien con un único redondeo (ADR 003 §3.d.1): 600,01 euros dan 300,005 arrastrados y `$300.01`, y
600,03 euros dan 300,015 y `$300.02`; truncar daría un céntimo menos en los dos casos.

El tope de 400,00 euros se prueba en el espacio de la entrada —799,98; 800,00 y 800,02 euros de
matrícula— porque el 50 por 100 se aplica sobre la matrícula: 800,02 euros dan `$400.01` antes del
tope y `$400.00` después. La frontera del redondeo y la del tope no coinciden exactamente, así que
799,99 euros —399,995 arrastrados, `$400.00` al redondear una sola vez— fijan que el módulo no
trunca antes de comparar con el tope.

## 1. Art. 12 bis — la lista de préstamos

```catala
#[test]
declaration scope Test_Art12bis_Empty_Loan_List:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_Empty_Loan_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin préstamos no hay intereses que deducir y
  # `Decimal.sum` de una lista vacía es cero, así que no hace falta regla aparte (decisión 13).
  definition result.study_loans equals []
  assertion result.studies_loan_interest_deduction = $0.00

#[test]
declaration scope Test_Art12bis_Singleton_Loan_List:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_Singleton_Loan_List:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento: 1.234,56 euros de intereses de un
  # préstamo concedido por una entidad de crédito se deducen íntegros.
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $1,234.56 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $1,234.56

#[test]
declaration scope Test_Art12bis_Two_Loans_Summed:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_Two_Loans_Summed:
  # Art. 12 bis.1: «el importe de los intereses pagados en el período impositivo correspondientes a
  # préstamos obtenidos para cursar estudios universitarios»; la deducción es la suma de los
  # intereses de todos los préstamos con derecho, con un solo redondeo (ADR 003 §3.d.1).
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $1,000.00 -- granted_by_credit_entity: true };
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $234.56 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $1,234.56

#[test]
declaration scope Test_Art12bis_Non_Credit_Entity_Loan_Excluded:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_Non_Credit_Entity_Loan_Excluded:
  # Art. 12 bis.3: «Sólo serán deducibles los intereses satisfechos por préstamos concedidos por
  # entidades de crédito». El préstamo marcado en `false` no suma y el de entidad de crédito sí
  # (decisión 3).
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $1,200.00 -- granted_by_credit_entity: true };
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $800.00 -- granted_by_credit_entity: false }]
  assertion result.studies_loan_interest_deduction = $1,200.00

#[test]
declaration scope Test_Art12bis_Only_Non_Credit_Entity_Loans:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_Only_Non_Credit_Entity_Loans:
  # Art. 12 bis.3: si todos los préstamos quedan fuera del apartado 3, la base del apartado 1 queda
  # vacía y la deducción es cero; no es una lista vacía, es una lista sin elementos con derecho.
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $500.00 -- granted_by_credit_entity: false }]
  assertion result.studies_loan_interest_deduction = $0.00

#[test]
declaration scope Test_Art12bis_Zero_Interest:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_Zero_Interest:
  # Extremo inferior `$0.00` del importe: cero intereses dan cero de deducción.
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $0.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0.00

#[test]
declaration scope Test_Art12bis_One_Cent_Of_Interest:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_One_Cent_Of_Interest:
  # Extremo `$0.01` del importe: como el art. 12 bis no tiene porcentaje ni tope, un céntimo de
  # intereses se deduce entero (a diferencia del 25 por 100 del art. 12, que lo dejaría en cero).
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $0.01 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0.01

#[test]
declaration scope Test_Art12bis_No_Cap_On_The_Interest:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_No_Cap_On_The_Interest:
  # Decisión 1: el art. 12 bis no fija tope. 5.000,00 euros de intereses se deducen íntegros, muy
  # por encima de los 1.031,00 euros que el art. 12.1 del mismo Texto Refundido pone a su deducción
  # de vivienda: el módulo no traslada un límite que su precepto no escribe.
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $5,000.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $5,000.00

#[test]
declaration scope Test_Art12bis_Negative_Interest_Clamped:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction

scope Test_Art12bis_Negative_Interest_Clamped:
  # ADR 003 §4.1: una deducción en cuota nunca es negativa. Un interés de signo negativo está fuera
  # de dominio del llamador y `Money.max of $0, (…)` lo acota en cero (decisión 7). La lista no
  # es vacía y el préstamo sí es de entidad de crédito: lo único que acota es el `Money.max`.
  definition result.study_loans equals [
              Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: -$500.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $0.00
```

## 2. Art. 12 ter — el 50 por 100 de las cuantías abonadas de matrícula

```catala
#[test]
declaration scope Test_Art12ter_Half_Of_The_Fees:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Half_Of_The_Fees:
  # Art. 12 ter.1: «una deducción del 50 por 100 de las cuantías que abonen correspondientes a la
  # matrícula». 600,00 euros de matrícula dan 300,00 euros, por debajo del tope de 400,00.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $300.00

#[test]
declaration scope Test_Art12ter_Single_Rounding_Half_Cent_Up:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Single_Rounding_Half_Cent_Up:
  # ADR 003 §3.d.1: 600,01 euros de matrícula dan 300,005 arrastrados en `decimal` y `$300.01` al
  # convertir una sola vez, porque `money` redondea el medio céntimo alejándose de cero. Truncar
  # daría `$300.00`.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.01
  assertion result.young_studies_deduction = $300.01

#[test]
declaration scope Test_Art12ter_Single_Rounding_Three_Decimals:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Single_Rounding_Three_Decimals:
  # ADR 003 §3.d.1: 600,03 euros dan 300,015 arrastrados y `$300.02`; truncar daría `$300.01`.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.03
  assertion result.young_studies_deduction = $300.02

#[test]
declaration scope Test_Art12ter_Zero_Fees:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Zero_Fees:
  # Extremo inferior `$0.00`: sin cuantías abonadas de matrícula no hay base de deducción.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $0.00
  assertion result.young_studies_deduction = $0.00

#[test]
declaration scope Test_Art12ter_One_Cent_Of_Fees:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_One_Cent_Of_Fees:
  # Extremo `$0.01`: el 50 por 100 de un céntimo son 0,005, que `money` redondea a `$0.01` al
  # convertir una sola vez (ADR 003 §3.d.1).
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $0.01
  assertion result.young_studies_deduction = $0.01
```

## 3. Art. 12 ter.1 — el tope de 400 euros

```catala
#[test]
declaration scope Test_Art12ter_Cap_Below:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Cap_Below:
  # Frontera `u - 0,01` del tope: 799,98 euros de matrícula dan 399,99 euros de deducción, un céntimo
  # por debajo de los 400,00 del art. 12 ter.1.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $799.98
  assertion result.young_studies_deduction = $399.99

#[test]
declaration scope Test_Art12ter_Cap_At:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Cap_At:
  # Frontera `u` del tope: 800,00 euros de matrícula dan exactamente los 400,00 euros del art. 12
  # ter.1, que el tope incluye.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $800.00
  assertion result.young_studies_deduction = $400.00

#[test]
declaration scope Test_Art12ter_Cap_Above:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Cap_Above:
  # Frontera `u + 0,01` del tope: 800,02 euros de matrícula dan $400.01 antes del tope y el límite
  # del art. 12 ter.1 los deja en 400,00. El tope recae sobre la deducción y no sobre la base
  # (decisión 8): si topara la base, la deducción máxima serían 200,00 euros.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $800.02
  assertion result.young_studies_deduction = $400.00

#[test]
declaration scope Test_Art12ter_Cap_Above_Half_Cent:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Cap_Above_Half_Cent:
  # Frontera del redondeo pegada a la del tope: 799,99 euros dan 399,995 arrastrados, que redondeados
  # una sola vez son `$400.00` y no `$399.99`. Un módulo que truncara antes de comparar con el tope
  # se vería por este céntimo (ADR 003 §3.d.1; decisión 8).
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $799.99
  assertion result.young_studies_deduction = $400.00
```

## 4. Art. 12 ter.1 — la edad de 30 años

```catala
#[test]
declaration scope Test_Art12ter_Age_29:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Age_29:
  # Frontera `u - 1` de la edad: con 29 años cumplidos al devengo el contribuyente es «menor de 30
  # años» y tiene derecho (ADR 003 §1.1; decisión 9).
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $300.00

#[test]
declaration scope Test_Art12ter_Age_30:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Age_30:
  # Frontera `u` de la edad: 30 años no es «menor de 30 años». El art. 12 ter no tiene una regla
  # temporal como la del art. 12.2, así que el ejercicio del cumpleaños queda fuera (decisión 9).
  definition result.taxpayer_age equals 30
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $0.00

#[test]
declaration scope Test_Art12ter_Age_31:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Age_31:
  # Frontera `u + 1` de la edad: 31 años quedan fuera del supuesto aunque se cumplan los demás
  # requisitos.
  definition result.taxpayer_age equals 31
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $0.00
```

## 5. Art. 12 ter.1 — los 300 días de alta

```catala
#[test]
declaration scope Test_Art12ter_Days_299:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Days_299:
  # Frontera `u - 1` de los días: 299 días no llegan al mínimo de 300 del art. 12 ter.1.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 299
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $0.00

#[test]
declaration scope Test_Art12ter_Days_300:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Days_300:
  # Frontera `u` de los días: «al menos, durante 300 días» incluye los 300 exactos (ADR 003 §1.1;
  # decisión 10).
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $300.00

#[test]
declaration scope Test_Art12ter_Days_301:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Days_301:
  # Frontera `u + 1` de los días: 301 días superan el mínimo y dan derecho.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 301
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $300.00
```

## 6. Art. 12 ter.2 y 12 ter.3 — el curso completo y los cinco meses

```catala
#[test]
declaration scope Test_Art12ter_Not_Enrolled_In_The_Full_Course:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Not_Enrolled_In_The_Full_Course:
  # Art. 12 ter.2: «Será necesario para la aplicación de la deducción la matriculación en el curso
  # completo al que se refieran los estudios cursados». Con la matrícula por asignaturas no hay
  # deducción aunque se cumplan la edad y los días de alta.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 300
  definition result.full_course_enrolled equals false
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $0.00

#[test]
declaration scope Test_Art12ter_Five_Months_Of_Registration_Only:
  output result scope Madrid_studies_deductions.MadridYoungStudiesDeduction

scope Test_Art12ter_Five_Months_Of_Registration_Only:
  # Art. 12 ter.1 y 12 ter.2: los cinco meses del apartado 2 son una concurrencia con la formación,
  # no un mínimo autónomo de alta. 150 días —cinco meses— no llegan a los 300 días del apartado 1,
  # así que no hay deducción (decisión 11). El requisito de concurrencia en sí no tiene entrada en
  # la `catala-metadata` congelada y es precondición del llamador.
  definition result.taxpayer_age equals 29
  definition result.social_security_registered_days equals 150
  definition result.full_course_enrolled equals true
  definition result.registration_fees_paid equals $600.00
  assertion result.young_studies_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M13_Audit_Negative_Interest_Does_Not_Reduce:
  output result scope Madrid_studies_deductions.MadridStudiesLoanInterestDeduction
scope Test_W2M13_Audit_Negative_Interest_Does_Not_Reduce:
  # Auditoría de la Oleada 2A: cada interés se acota en `0.00` antes de sumarse (ADR 003 §4.1). Con
  # un préstamo de +500,00 y otro de −500,00 la deducción es $500.00, no $0.00.
  definition result.study_loans equals
    [Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: $500.00 -- granted_by_credit_entity: true };
     Madrid_studies_deductions.MadridStudyLoan { -- interest_paid: -$500.00 -- granted_by_credit_entity: true }]
  assertion result.studies_loan_interest_deduction = $500.00
```
