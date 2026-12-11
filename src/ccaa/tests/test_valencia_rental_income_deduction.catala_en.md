> Using Valencia_rental_income_deduction

# Tests de frontera — W2-CV-09. Deducción por obtención de rentas derivadas del arrendamiento de vivienda (art. 4.Uno.j y art. 4.Dos de la Ley 13/1997)

Los tres umbrales del ticket se prueban en sus dos lados. El único umbral en dinero es la base
máxima de «3.300 euros» del párrafo último de la letra, que se fija en `$3,299.99`, `$3,300.00` y
`$3,300.01` como literales `money` y con la deducción del 5 % ya aplicada; el tope solo es
observable cuando el 5 % de los rendimientos supera los 165 euros, de modo que el caso de
`$3,320.00` —que sin tope daría 166,00 y con tope da 165,00— es el que discrimina la cota. El
umbral de «tres años» del requisito 2.º se prueba en meses, que es la unidad del dato congelado
—35, 36 y 37 meses—, junto con el caso de 0 meses, en el que la vivienda no estuvo arrendada con
anterioridad y el número 2.º no se activa. El «5 %» de la letra se prueba además en el céntimo que
hace cambiar el redondeo: `$0.10` da `$0.01` porque el medio céntimo va al alza y `$0.09` da
`$0.00`; `$1,234.56` da `$61.73` con la cadena compuesta en `decimal` y una sola conversión a
`money` (ADR 003 §3.d.1), y `$0.00` y `$0.01` dan `$0` porque el 5 % no llega al céntimo.

La clase de entrada declarada por el ticket es `negative_money`, y se cubre con unos rendimientos
íntegros de `-$1,000.00` con todos los requisitos cumplidos: el 5 % sería negativo y la salida se
acota en `$0`, porque una deducción en cuota es una minoración y su importe nunca es negativo
(ADR 003 §4.1). El ticket no declara `zero_divisor`, `empty_and_singleton_list` ni
`boundary_dates`, y el `scope` no divide por ningún dato ni recorre listas ni recibe fechas, así
que no hay más clases que cubrir.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Art. 4.Uno.j) y 4.Dos — los requisitos del número y la atestación de patrimonio

```catala
#[test]
declaration scope Test_W2CV09_Coder_Sin_Contrato_Iniciado:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Sin_Contrato_Iniciado:
  # Requisito 1.º: el rendimiento íntegro tiene que derivar de contratos «iniciados durante el
  # periodo impositivo». Un contrato anterior al período no devenga la deducción.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals false
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Sin_Precio_De_Referencia:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Sin_Precio_De_Referencia:
  # Requisito 3.º y cabecera de la letra: la renta mensual pactada no puede superar el precio de
  # referencia de los alquileres privados de la Comunitat Valenciana.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals false
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Sin_Fianza_Depositada:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Sin_Fianza_Depositada:
  # Requisito 4.º: el depósito de la fianza a favor de la Generalitat tiene que estar constituido
  # antes de la finalización del período impositivo.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals false
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Sin_Patrimonio_Suficiente:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Sin_Patrimonio_Suficiente:
  # Art. 4.Dos: la letra j) exige que el patrimonio comprobado crezca, al menos, en la cuantía de
  # las inversiones realizadas. Sin esa atestación del llamador no hay deducción, aunque se cumplan
  # los cuatro requisitos del número.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals false
  assertion result.rental_income_deduction = $0
```

## 2. Art. 4.Uno.j) — el tope de la base en 3.300 euros (frontera en dinero)

```catala
#[test]
declaration scope Test_W2CV09_Coder_Base_Tope_Centimo_Inferior:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Base_Tope_Centimo_Inferior:
  # Frontera inferior del umbral de 3.300 euros: 5 % × 3.299,99 = 164,9995, que redondeado al
  # céntimo es 165,00. El tope todavía no recorta la base.
  definition result.gross_rental_income equals $3,299.99
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Base_Tope_Exacto:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Base_Tope_Exacto:
  # El umbral exacto: 5 % × 3.300,00 = 165,00, que es la deducción máxima del precepto.
  definition result.gross_rental_income equals $3,300.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Base_Tope_Centimo_Superior:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Base_Tope_Centimo_Superior:
  # Frontera superior del umbral de 3.300 euros: la base se acota en 3.300,00 y el 5 % sigue dando
  # 165,00. Sin el tope, el 5 % de 3.300,01 sería 165,0005 y también redondearía a 165,00, de modo
  # que el céntimo del tope no cambia el importe; quien discrimina la cota es el caso siguiente.
  definition result.gross_rental_income equals $3,300.01
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Base_Tope_Recorta_Desde_3310:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Base_Tope_Recorta_Desde_3310:
  # Con 3.320,00 de rendimientos, el 5 % sin tope sería 166,00; con el tope de la base son
  # 3.300,00 × 5 % = 165,00. Es el primer importe redondo en que la cota se ve al céntimo.
  definition result.gross_rental_income equals $3,320.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Base_Muy_Por_Encima_Del_Tope:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Base_Muy_Por_Encima_Del_Tope:
  # «La base máxima anual de esta deducción se establece en 3.300 euros»: con 60.000,00 de
  # rendimientos la deducción sigue siendo 165,00 y no 3.000,00.
  definition result.gross_rental_income equals $60,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

## 3. Art. 4.Uno.j) — el 5 % y el redondeo único al céntimo

```catala
#[test]
declaration scope Test_W2CV09_Coder_Cinco_Por_Ciento_Redondeo_Unico:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Cinco_Por_Ciento_Redondeo_Unico:
  # 5 % × 1.234,56 = 61,728, que redondeado una sola vez al céntimo es 61,73 (ADR 003 §3.d.1).
  definition result.gross_rental_income equals $1,234.56
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $61.73
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Medio_Centimo_Al_Alza:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Medio_Centimo_Al_Alza:
  # 5 % × 0,10 = 0,005, exactamente medio céntimo: `money` redondea alejándose de cero y da 0,01.
  definition result.gross_rental_income equals $0.10
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Por_Debajo_Del_Medio_Centimo:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Por_Debajo_Del_Medio_Centimo:
  # 5 % × 0,09 = 0,0045, por debajo del medio céntimo: la deducción es 0,00.
  definition result.gross_rental_income equals $0.09
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Base_Cero:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Base_Cero:
  # `$0` de rendimientos íntegros: la deducción es `$0`.
  definition result.gross_rental_income equals $0.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Base_Un_Centimo:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Base_Un_Centimo:
  # `$0.01` de rendimientos íntegros: 5 % × 0,01 = 0,0005, que no llega al céntimo y da 0,00.
  definition result.gross_rental_income equals $0.01
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

## 4. Art. 4.Uno.j).2 — la duración del arrendamiento anterior frente a tres años

```catala
#[test]
declaration scope Test_W2CV09_Coder_Sin_Arrendamiento_Anterior:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Sin_Arrendamiento_Anterior:
  # 0 meses de arrendamiento previo: el supuesto de hecho del número 2.º («la vivienda hubiese
  # estado arrendada con anterioridad por una duración inferior a tres años») no se da, así que no
  # se exige una persona inquilina distinta de ninguna anterior.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Duracion_Previa_35_Meses_Mismo_Inquilino:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Duracion_Previa_35_Meses_Mismo_Inquilino:
  # Frontera inferior del umbral de tres años: 35 meses es una duración «inferior a tres años» y con
  # la misma persona inquilina que el contrato anterior el número 2.º no se cumple.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 35
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Duracion_Previa_35_Meses_Inquilino_Distinto:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Duracion_Previa_35_Meses_Inquilino_Distinto:
  # Los mismos 35 meses con una persona inquilina distinta de la del contrato anterior: el número
  # 2.º se cumple y la deducción se devenga en su importe completo.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 35
  definition result.tenant_differs_from_previous_contract equals true
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Duracion_Previa_36_Meses_Mismo_Inquilino:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Duracion_Previa_36_Meses_Mismo_Inquilino:
  # El umbral exacto: 36 meses son tres años, y el texto exige la persona inquilina distinta solo
  # cuando la duración anterior es «inferior a tres años», de modo que a partir de 36 meses el
  # requisito no se plantea (ADR 003 §1.1).
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

```catala
#[test]
declaration scope Test_W2CV09_Coder_Duracion_Previa_37_Meses_Mismo_Inquilino:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Duracion_Previa_37_Meses_Mismo_Inquilino:
  # Frontera superior del umbral: 37 meses superan los tres años y tampoco exigen inquilino nuevo.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 37
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

## 5. Clase de entrada `negative_money` — rendimientos negativos

```catala
#[test]
declaration scope Test_W2CV09_Coder_Rendimientos_Negativos:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction

scope Test_W2CV09_Coder_Rendimientos_Negativos:
  # Todos los requisitos cumplidos, pero con unos rendimientos íntegros negativos: el 5 % sería
  # -50,00 y la deducción se acota en `$0` porque una deducción en cuota es una minoración y su
  # importe nunca es negativo (ADR 003 §4.1).
  definition result.gross_rental_income equals -$1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0
```
