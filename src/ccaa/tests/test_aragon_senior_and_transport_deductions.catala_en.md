> Using Aragon_senior_and_transport_deductions
> Using Fiscal_types

# Tests de frontera — W2-AR-10. Deducción para mayores de 70 años y deducción por adquisición de abonos de transporte público

Los tres umbrales en dinero del ticket —23.000,00, 35.000,00 y 50,00 euros— se prueban en `u-0.01`,
`u` y `u+0.01`, y las bases del art. 110-14.1.b) en `$0` y `$0.01`. El umbral de 70 años es de edad
cumplida, de modo que se prueba con 69, 70 y 71 años a la fecha de devengo, con el día anterior al
aniversario y con un nacimiento del 29 de febrero. El tope de 50 euros corta el resultado por arriba:
su `u+0.01` se prueba sobre el gasto, que es la magnitud que el tope devuelve al límite legal.

Las dos clases de entrada del ticket se cubren así: `boundary_dates`, con la fecha de devengo del
31 de diciembre, el día anterior al aniversario y un nacimiento del 29 de febrero en año bisiesto;
`negative_money`, con un gasto de abonos negativo y con una base imponible general negativa.

Los importes esperados están calculados a mano desde los arts. 110-14 y 110-20 del Decreto
Legislativo 1/2005 de Aragón, sin ejecutar el módulo.

## Artículo 110-14. Deducción de la cuota íntegra autonómica para mayores de 70 años

```catala
#[test]
declaration scope Test_W2AR10_Over70_Edad_U_Menos_Uno:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Edad_U_Menos_Uno:
  definition result.taxpayer_birth_date equals |1957-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $18,000
  definition result.savings_tax_base equals $4,000
  definition result.filing_mode equals Individual
  # u-1 del umbral de edad: el contribuyente cumple 69 años en la fecha de devengo («70 o más
  # años», letra a)) y no hay deducción.
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Edad_U:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Edad_U:
  definition result.taxpayer_birth_date equals |1956-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $18,000
  definition result.savings_tax_base equals $4,000
  definition result.filing_mode equals Individual
  # u del umbral de edad: 70 años exactos en la fecha de devengo. Suma de bases 22.000,00 por
  # debajo del límite individual, así que se concede la cantidad fija de 75 euros.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Edad_U_Mas_Uno:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Edad_U_Mas_Uno:
  definition result.taxpayer_birth_date equals |1956-12-31|
  definition result.accrual_date equals |2027-01-01|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $18,000
  definition result.savings_tax_base equals $4,000
  definition result.filing_mode equals Individual
  # u+1 del umbral de edad: 70 años y un día, con todos los requisitos, 75 euros.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Aniversario_Dia_Anterior:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Aniversario_Dia_Anterior:
  definition result.taxpayer_birth_date equals |1956-12-30|
  definition result.accrual_date equals |2026-12-29|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera de fecha: el día anterior al aniversario de 70 años la edad cumplida es 69 y no hay
  # deducción (art. 61.3.ª LIRPF, situaciones existentes en la fecha de devengo).
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Nacido_29_Febrero_Cumple:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Nacido_29_Febrero_Cumple:
  definition result.taxpayer_birth_date equals |1956-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera de fecha: en 2026 no existe el 29 de febrero y el aniversario se recorta al último
  # día del mes, así que el contribuyente cumple 70 años el 28 de febrero y tiene derecho.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Nacido_29_Febrero_Un_Dia_Antes:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Nacido_29_Febrero_Un_Dia_Antes:
  definition result.taxpayer_birth_date equals |1956-02-29|
  definition result.accrual_date equals |2026-02-27|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Frontera de fecha: el 27 de febrero de 2026 el aniversario recortado no ha llegado y la edad
  # cumplida es 69.
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Limite_Individual_U_Menos:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Limite_Individual_U_Menos:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $22,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u-0.01 del límite de 23.000 euros en declaración individual: la suma de bases no lo supera.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Limite_Individual_U:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Limite_Individual_U:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $23,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # u del límite individual: «no sea superior a 23.000 euros» admite el importe exacto (ADR 003
  # §1.1), así que 23.000,00 sigue teniendo derecho.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Limite_Individual_U_Mas:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Limite_Individual_U_Mas:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  # u+0.01 del límite individual: la suma 23.000,01 supera el límite y la letra b) decae. La suma
  # se hace sobre las dos bases imponibles, no sobre la general sola.
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Limite_Conjunto_U_Menos:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Limite_Conjunto_U_Menos:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u-0.01 del límite de 35.000 euros en declaración conjunta.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Limite_Conjunto_U:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Limite_Conjunto_U:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $35,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # u del límite conjunto: 35.000,00 exactos siguen teniendo derecho.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Integrador_Over70_Limite_Individual_U_Mas_Literal:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Integrador_Over70_Limite_Individual_U_Mas_Literal:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $23,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Integrador (check_boundaries): u+0,01 del límite individual en la base general: 23.000,01 > 23.000.
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Integrador_Over70_Limite_Conjunto_U_Mas_Literal:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Integrador_Over70_Limite_Conjunto_U_Mas_Literal:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Integrador (check_boundaries): u+0,01 del límite conjunto: 35.000,01 > 35.000 y la letra b) decae.
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Limite_Conjunto_U_Mas:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Limite_Conjunto_U_Mas:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  # u+0.01 del límite conjunto: 35.000,01 supera el límite y no hay deducción. La modalidad elige
  # el límite: con estas mismas bases, en Individual el límite de 23.000 ya estaría superado.
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Base_Cero:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Base_Cero:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Las dos bases en $0: la suma no supera ningún límite y el resto de requisitos se cumple, así
  # que el contribuyente de 70 años tiene derecho a la cantidad fija.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Base_Cero_Cero_Uno:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Base_Cero_Cero_Uno:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  # La frontera inferior de la base imponible del ahorro, $0.01, tampoco altera el resultado.
  assertion result.over_70_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Sin_Rendimientos_Trabajo_O_Actividades:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Sin_Rendimientos_Trabajo_O_Actividades:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals false
  definition result.general_tax_base equals $10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Letra a): con 70 años y bases por debajo del límite, si las rentas de la base general proceden
  # exclusivamente del capital no concurre el requisito subjetivo y no hay deducción.
  assertion result.over_70_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Over70_Base_General_Negativa:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_W2AR10_Over70_Base_General_Negativa:
  definition result.taxpayer_birth_date equals |1956-03-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals -$2,000
  definition result.savings_tax_base equals $25,000
  definition result.filing_mode equals Individual
  # Base imponible negativa: la suma −2.000,00 + 25.000,00 = 23.000,00 conserva el signo de la
  # base (ADR 003 §4.1: solo se acota a $0 donde la ley lo dice) y queda exactamente en el límite
  # individual, de modo que el contribuyente tiene derecho.
  assertion result.over_70_deduction = $75.00
```

## Artículo 110-20. Deducción por adquisición de abonos de transporte público

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Gasto_Cero:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Gasto_Cero:
  definition result.transport_pass_expenses equals $0
  definition result.deduction_in_force equals true
  # Sin gasto no hay deducción: la deducción es «el importe de dichos gastos».
  assertion result.transport_pass_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Gasto_Cero_Cero_Uno:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Gasto_Cero_Cero_Uno:
  definition result.transport_pass_expenses equals $0.01
  definition result.deduction_in_force equals true
  # Frontera inferior del gasto: un céntimo de abono se deduce entero, muy por debajo del tope.
  assertion result.transport_pass_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Tope_U_Menos:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Tope_U_Menos:
  definition result.transport_pass_expenses equals $49.99
  definition result.deduction_in_force equals true
  # u-0.01 del tope de 50 euros: el gasto aún no lo alcanza y se deduce íntegro.
  assertion result.transport_pass_deduction = $49.99
```

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Tope_U:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Tope_U:
  definition result.transport_pass_expenses equals $50
  definition result.deduction_in_force equals true
  # u del tope: 50,00 euros exactos son el límite legal y el gasto se deduce íntegro.
  assertion result.transport_pass_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Tope_U_Mas:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Tope_U_Mas:
  definition result.transport_pass_expenses equals $50.01
  definition result.deduction_in_force equals true
  # u+0.01 del tope: el gasto de 50,01 supera el límite y la deducción se queda en 50,00.
  assertion result.transport_pass_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Gasto_Alto:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Gasto_Alto:
  definition result.transport_pass_expenses equals $300
  definition result.deduction_in_force equals true
  # Un abono anual muy por encima del tope: la deducción nunca pasa de 50,00 euros.
  assertion result.transport_pass_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Gasto_Negativo:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Gasto_Negativo:
  definition result.transport_pass_expenses equals -$100
  definition result.deduction_in_force equals true
  # Gasto fuera de dominio: el importe de una deducción en cuota nunca es negativo y se acota en
  # $0 (ADR 003 §4.1).
  assertion result.transport_pass_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR10_Abonos_Reglamento_Sin_Vigor:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_W2AR10_Abonos_Reglamento_Sin_Vigor:
  definition result.transport_pass_expenses equals $40
  definition result.deduction_in_force equals false
  # Párrafo segundo del art. 110-20: sin el reglamento en vigor no hay deducción, aunque el gasto
  # exista y esté por debajo del tope.
  assertion result.transport_pass_deduction = $0
```
