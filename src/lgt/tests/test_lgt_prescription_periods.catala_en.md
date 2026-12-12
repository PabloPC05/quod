> Using Lgt_prescription_periods

# Tests (Coder) — W6-LGT-05 Plazos de prescripción: los cuatro años del art. 66 y los diez años del art. 66 bis para comprobar bases y deducciones

Cubre los dos `scope` del módulo: el plazo de cuatro años de los cuatro derechos del art. 66
(`LgtPrescriptionPeriod`) y los dos plazos del derecho a comprobar bases y deducciones con su día
inicial (`LgtCompensationCheckPeriod`).

Umbrales del backlog, con sus literales:

- **4 años (art. 66).** El precepto escribe la cifra en años enteros («Prescribirán a los cuatro
  años los siguientes derechos»), así que el umbral se prueba en el valor exacto, `4`, para cada
  uno de los cuatro derechos de las letras a) a d). Un literal `3.99` o `4.01` no existe en el
  tipo: el plazo no es un importe ni un porcentaje y el precepto no admite fracción.
- **10 años (art. 66 bis.2).** Igual: el umbral se prueba en el valor exacto, `10`, y su
  alternativa en el plazo general de `4` del art. 66 bis.1, con el mismo `filing_deadline_date`
  para que la única diferencia entre los dos casos sea el hecho que separa los apartados.
- **La frontera que sí tiene dos lados es la fecha.** El día inicial es «el día siguiente a aquel
  en que finalice el plazo reglamentario», de modo que cada fecha de la frontera se prueba con su
  día siguiente: fin de mes de 31 días (`|2026-12-31|`, `|2026-01-31|`), fin de mes de 30
  (`|2026-06-30|`), fin de febrero de un año común (`|2023-02-28|`) y el 29 de febrero de un año
  bisiesto (`|2024-02-29|`), que es el punto donde se rompen los cómputos de plazos (clase de
  entrada `boundary_dates`, ADR 003, divergencia D-2).

```catala
#[test]
declaration scope Test_Art66_DetermineTaxDebtByAssessment:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_Art66_DetermineTaxDebtByAssessment:
  # Art. 66.a): el derecho a determinar la deuda tributaria mediante la oportuna liquidación
  # prescribe a los cuatro años.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  assertion result.prescription_years = 4
```

```catala
#[test]
declaration scope Test_Art66_EnforcePaymentOfLiquidatedDebt:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_Art66_EnforcePaymentOfLiquidatedDebt:
  # Art. 66.b): el derecho a exigir el pago de las deudas liquidadas y autoliquidadas prescribe a
  # los cuatro años.
  definition result.prescribed_right equals EnforcePaymentOfLiquidatedDebt
  assertion result.prescription_years = 4
```

```catala
#[test]
declaration scope Test_Art66_RequestRefunds:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_Art66_RequestRefunds:
  # Art. 66.c): el derecho a solicitar las devoluciones prescribe a los cuatro años.
  definition result.prescribed_right equals RequestRefunds
  assertion result.prescription_years = 4
```

```catala
#[test]
declaration scope Test_Art66_ObtainRefunds:
  output result scope Lgt_prescription_periods.LgtPrescriptionPeriod

scope Test_Art66_ObtainRefunds:
  # Art. 66.d): el derecho a obtener las devoluciones prescribe también a los cuatro años: el
  # precepto no distingue entre las letras.
  definition result.prescribed_right equals ObtainRefunds
  assertion result.prescription_years = 4
```

```catala
#[test]
declaration scope Test_Art66bis2_Bases_Compensadas_Diez_Anios:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis2_Bases_Compensadas_Diez_Anios:
  # Art. 66 bis.2: la comprobación de bases o cuotas compensadas prescribe a los diez años y se
  # cuenta desde el día siguiente al plazo reglamentario; aquí el plazo termina el 31 de diciembre
  # de 2026 y el cómputo empieza el 1 de enero de 2027.
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-12-31|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2027-01-01|
```

```catala
#[test]
declaration scope Test_Art66bis2_Deducciones_Aplicadas_Diez_Anios:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis2_Deducciones_Aplicadas_Diez_Anios:
  # Art. 66 bis.2: mismo plazo de diez años para las deducciones aplicadas o pendientes de
  # aplicación, con un plazo reglamentario que termina a mitad de mes.
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-03-15|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-03-16|
```

```catala
#[test]
declaration scope Test_Art66bis2_Fin_De_Mes_31_Enero:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis2_Fin_De_Mes_31_Enero:
  # Frontera de fecha: el plazo reglamentario termina el último día de enero y el día siguiente es
  # el 1 de febrero, no el 31.
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-01-31|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-02-01|
```

```catala
#[test]
declaration scope Test_Art66bis2_Fin_De_Mes_30_Junio:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis2_Fin_De_Mes_30_Junio:
  # Frontera de fecha: fin de mes de 30 días; el día siguiente abre el mes de julio.
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2026-06-30|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2026-07-01|
```

```catala
#[test]
declaration scope Test_Art66bis2_29_Febrero_Bisiesto:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis2_29_Febrero_Bisiesto:
  # Frontera de fecha: 29 de febrero de un año bisiesto; el día siguiente es el 1 de marzo.
  definition result.compensated_bases_or_applied_deductions_to_check equals true
  definition result.filing_deadline_date equals |2024-02-29|
  assertion result.check_right_prescription_years = 10
  assertion result.check_right_prescription_start_date = |2024-03-01|
```

```catala
#[test]
declaration scope Test_Art66bis1_Fin_De_Febrero_Anio_Comun:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis1_Fin_De_Febrero_Anio_Comun:
  # Frontera de fecha en un año no bisiesto: el 28 de febrero es el último día de febrero y el día
  # siguiente es el 1 de marzo.
  definition result.compensated_bases_or_applied_deductions_to_check equals false
  definition result.filing_deadline_date equals |2023-02-28|
  assertion result.check_right_prescription_years = 4
  assertion result.check_right_prescription_start_date = |2023-03-01|
```

```catala
#[test]
declaration scope Test_Art66bis1_Sin_Bases_Ni_Deducciones:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis1_Sin_Bases_Ni_Deducciones:
  # Art. 66 bis.1: si la comprobación no versa sobre bases, cuotas o deducciones, el plazo general
  # de comprobación es el del derecho a liquidar, cuatro años, con el mismo día inicial.
  definition result.compensated_bases_or_applied_deductions_to_check equals false
  definition result.filing_deadline_date equals |2026-12-31|
  assertion result.check_right_prescription_years = 4
  assertion result.check_right_prescription_start_date = |2027-01-01|
```

```catala
#[test]
declaration scope Test_Art66bis1_29_Febrero_Bisiesto:
  output result scope Lgt_prescription_periods.LgtCompensationCheckPeriod

scope Test_Art66bis1_29_Febrero_Bisiesto:
  # La rama de cuatro años comparte el cómputo del día inicial: el 29 de febrero bisiesto lleva al
  # 1 de marzo también aquí.
  definition result.compensated_bases_or_applied_deductions_to_check equals false
  definition result.filing_deadline_date equals |2024-02-29|
  assertion result.check_right_prescription_years = 4
  assertion result.check_right_prescription_start_date = |2024-03-01|
```
