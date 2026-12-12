> Using Lgt_enforcement_surcharges

# Tests (Coder) — W6-LGT-03 Recargos del período ejecutivo: 5, 10 y 20 por ciento, incompatibilidad entre sí y compatibilidad con los intereses de demora

Cubre los dos `scope` del módulo: el recargo exigible y su importe (arts. 28.1 a 28.4 y 28.6) y su
relación con los intereses de demora del período ejecutivo (art. 28.5 y arts. 72.1 y 72.2 RGR).

Umbrales del backlog, con sus literales:

- **$0.** El art. 28.1 calcula los recargos «sobre la totalidad de la deuda no ingresada en período
  voluntario»: se prueba en `$0.00`, donde el recargo es de cero, y en `$0.01`, el primer céntimo de
  base, que también da un recargo de `$0.00` a los tres tipos. La misma frontera se prueba en la base
  de los intereses del RGR 72.2, en `$0.00` y en `$0.01`.
- **5 %, 10 % y 20 %.** Son tipos, no umbrales de comparación: el texto los asigna por ramas
  excluyentes, así que cada uno se prueba en su rama (`0.05`, `0.10` y `0.20`) y en un importe con
  fracción de céntimo, donde el único redondeo de la cadena se ve: `$1,234.56` al 5 % son `$61.728`
  y se publican `$61.73`, al 10 % son `$123.456` y se publican `$123.46`, y al 20 % son `$246.912` y
  se publican `$246.91`.
- **Incompatibilidad.** Ningún caso suma dos recargos: el art. 28.1 los declara incompatibles entre sí
  y la excepción del art. 28.6 se prueba concurriendo con la rama del 5 por ciento y con la del 20 por
  ciento.
- **Fechas de frontera.** La ventana de los intereses se prueba en fin de mes (`|2026-06-30|`,
  `|2026-01-31|` y `|2026-12-31|`) y en el 29 de febrero de un año bisiesto (`|2024-02-29|`), que es
  donde se rompen los cómputos de plazos.

```catala
#[test]
declaration scope Test_Art28_2_Ejecutivo_Cinco_Por_Ciento:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_2_Ejecutivo_Cinco_Por_Ciento:
  # Art. 28.2: pago total antes de la notificación de la providencia de apremio, 5 por ciento.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $50.00
```

```catala
#[test]
declaration scope Test_Art28_2_Ejecutivo_Redondeo_Al_Centimo:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_2_Ejecutivo_Redondeo_Al_Centimo:
  # Art. 28.2 con fracción de céntimo: $1,234.56 al 5 % son $61.728 y se publican $61.73.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,234.56
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $61.73
```

```catala
#[test]
declaration scope Test_Art28_3_Reducido_Diez_Por_Ciento:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_3_Reducido_Diez_Por_Ciento:
  # Art. 28.3: pago total antes de la finalización del plazo del art. 62.5, 10 por ciento.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = ReducedEnforcement
  assertion result.applicable_surcharge_percentage = 0.1
  assertion result.enforcement_surcharge_amount = $100.00
```

```catala
#[test]
declaration scope Test_Art28_3_Reducido_Redondeo_Al_Centimo:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_3_Reducido_Redondeo_Al_Centimo:
  # Art. 28.3 con fracción de céntimo: $1,234.56 al 10 % son $123.456 y se publican $123.46.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,234.56
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = ReducedEnforcement
  assertion result.applicable_surcharge_percentage = 0.1
  assertion result.enforcement_surcharge_amount = $123.46
```

```catala
#[test]
declaration scope Test_Art28_4_Ordinario_Veinte_Por_Ciento:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_4_Ordinario_Veinte_Por_Ciento:
  # Art. 28.4: sin las circunstancias de los apartados 2 y 3, el 20 por ciento residual.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = OrdinaryEnforcement
  assertion result.applicable_surcharge_percentage = 0.2
  assertion result.enforcement_surcharge_amount = $200.00
```

```catala
#[test]
declaration scope Test_Art28_4_Ordinario_Redondeo_Al_Centimo:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_4_Ordinario_Redondeo_Al_Centimo:
  # Art. 28.4 con fracción de céntimo: $1,234.56 al 20 % son $246.912 y se publican $246.91.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,234.56
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = OrdinaryEnforcement
  assertion result.applicable_surcharge_percentage = 0.2
  assertion result.enforcement_surcharge_amount = $246.91
```

```catala
#[test]
declaration scope Test_Art28_4_Prelacion_Del_Cobro:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_4_Prelacion_Del_Cobro:
  # Art. 28.2 y 28.3: los dos hechos concurren —un pago anterior a la providencia de apremio es
  # también anterior al plazo del art. 62.5— y la prelación del texto da el tipo menor, el 5 %.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals true
  assertion result.enforcement_surcharge_type = Executive
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $50.00
```

```catala
#[test]
declaration scope Test_Art28_6_Asistencia_Mutua_Con_El_Recargo_Ejecutivo:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_6_Asistencia_Mutua_Con_El_Recargo_Ejecutivo:
  # Art. 28.6: la asistencia mutua es una excepción sobre la regla general y concurre con el
  # supuesto del art. 28.2; no se devenga ningún recargo.
  definition result.mutual_assistance_debt equals true
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = NoEnforcementSurcharge
  assertion result.applicable_surcharge_percentage = 0.0
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art28_6_Asistencia_Mutua_Con_El_Recargo_Ordinario:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_6_Asistencia_Mutua_Con_El_Recargo_Ordinario:
  # Art. 28.6 con la rama residual del art. 28.4: tampoco se devenga el 20 por ciento.
  definition result.mutual_assistance_debt equals true
  definition result.unpaid_in_voluntary_period_amount equals $1,234.56
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_type = NoEnforcementSurcharge
  assertion result.applicable_surcharge_percentage = 0.0
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art28_1_Deuda_No_Ingresada_Cero:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_1_Deuda_No_Ingresada_Cero:
  # Art. 28.1 en el umbral inferior: sin deuda no ingresada el recargo es de $0.00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.00
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art28_1_Deuda_No_Ingresada_Un_Centimo:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_1_Deuda_No_Ingresada_Un_Centimo:
  # Art. 28.1 un céntimo por encima del umbral: el 20 por ciento de $0.01 son $0.002 y el
  # producto redondea a $0.00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.01
  definition result.paid_before_enforcement_notice equals false
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.applicable_surcharge_percentage = 0.2
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art28_1_Deuda_No_Ingresada_Un_Centimo_Ejecutivo:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementSurcharge

scope Test_Art28_1_Deuda_No_Ingresada_Un_Centimo_Ejecutivo:
  # Art. 28.1 y 28.2: el 5 por ciento de $0.01 son $0.0005 y el producto redondea a $0.00.
  definition result.mutual_assistance_debt equals false
  definition result.unpaid_in_voluntary_period_amount equals $0.01
  definition result.paid_before_enforcement_notice equals true
  definition result.paid_before_reduced_enforcement_deadline equals false
  assertion result.applicable_surcharge_percentage = 0.05
  assertion result.enforcement_surcharge_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art28_5_Ordinario_Compatible_Con_Los_Intereses:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility

scope Test_Art28_5_Ordinario_Compatible_Con_Los_Intereses:
  # Art. 28.5, primera frase, y RGR 72.1 y 72.2: con el recargo de apremio ordinario los
  # intereses se exigen desde el inicio del período ejecutivo hasta la fecha del ingreso y su
  # base es la deuda, sin el recargo.
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-03-01|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $1,000.00
  assertion result.enforcement_interest_start_date = |2026-03-01|
  assertion result.enforcement_interest_end_date = |2026-06-30|
```

```catala
#[test]
declaration scope Test_Art28_5_Ejecutivo_No_Devenga_Desde_El_Inicio:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility

scope Test_Art28_5_Ejecutivo_No_Devenga_Desde_El_Inicio:
  # Art. 28.5, segunda frase: con el recargo ejecutivo no se exigen los intereses devengados
  # desde el inicio del período ejecutivo.
  definition result.enforcement_surcharge_type equals Executive
  definition result.enforcement_period_start_date equals |2026-01-31|
  definition result.payment_date equals |2026-12-31|
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  assertion result.interest_chargeable_from_enforcement_start = false
  assertion result.enforcement_interest_base = $1,000.00
  assertion result.enforcement_interest_start_date = |2026-01-31|
  assertion result.enforcement_interest_end_date = |2026-12-31|
```

```catala
#[test]
declaration scope Test_Art28_5_Reducido_No_Devenga_Desde_El_Inicio:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility

scope Test_Art28_5_Reducido_No_Devenga_Desde_El_Inicio:
  # Art. 28.5, segunda frase: el recargo de apremio reducido tampoco devenga intereses desde el
  # inicio del período ejecutivo.
  definition result.enforcement_surcharge_type equals ReducedEnforcement
  definition result.enforcement_period_start_date equals |2026-02-28|
  definition result.payment_date equals |2026-04-30|
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  assertion result.interest_chargeable_from_enforcement_start = false
  assertion result.enforcement_interest_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Art28_6_Sin_Recargo_Los_Intereses_Siguen_Exigiendose:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility

scope Test_Art28_6_Sin_Recargo_Los_Intereses_Siguen_Exigiendose:
  # Art. 28.5 y 28.6: la exclusión de la segunda frase alcanza solo al recargo ejecutivo y al
  # reducido; en el supuesto de no devengo del art. 28.6 los intereses del período ejecutivo se
  # siguen exigiendo desde su inicio (RGR 72.1 y art. 72 bis).
  definition result.enforcement_surcharge_type equals NoEnforcementSurcharge
  definition result.enforcement_period_start_date equals |2024-02-29|
  definition result.payment_date equals |2024-03-31|
  definition result.unpaid_in_voluntary_period_amount equals $1,000.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $1,000.00
  assertion result.enforcement_interest_start_date = |2024-02-29|
  assertion result.enforcement_interest_end_date = |2024-03-31|
```

```catala
#[test]
declaration scope Test_Rgr72_2_Base_Cero:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility

scope Test_Rgr72_2_Base_Cero:
  # RGR 72.2 en el umbral inferior: sin deuda la base de los intereses es de $0.00 y la ventana
  # de devengo sigue siendo la que entrega el llamador.
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-03-01|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $0.00
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $0.00
```

```catala
#[test]
declaration scope Test_Rgr72_2_Base_Un_Centimo:
  output result scope Lgt_enforcement_surcharges.LgtEnforcementInterestCompatibility

scope Test_Rgr72_2_Base_Un_Centimo:
  # RGR 72.2 un céntimo por encima del umbral: la base no incluye el recargo de apremio y es la
  # deuda no ingresada tal cual la entrega el llamador, sin segundo redondeo.
  definition result.enforcement_surcharge_type equals OrdinaryEnforcement
  definition result.enforcement_period_start_date equals |2026-03-01|
  definition result.payment_date equals |2026-06-30|
  definition result.unpaid_in_voluntary_period_amount equals $0.01
  assertion result.interest_chargeable_from_enforcement_start = true
  assertion result.enforcement_interest_base = $0.01
```
