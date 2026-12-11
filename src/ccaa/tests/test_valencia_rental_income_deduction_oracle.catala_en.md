> Using Valencia_rental_income_deduction

# Tests (Oracle) — W2-CV-09 Deducción por rendimientos de arrendamientos de vivienda (art. 4.Uno.j)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que la implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre
JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letra j)** (líneas 408-418),
con el **artículo 4, apartado Dos** (línea 772) como requisito añadido de las letras j, k, l, m y o.
La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`e98ebc38b0363c6c72d5ea02e175b594f81de4ea3c7992b15d9fa33d4d41be60`.

## 0. Texto de partida (cita literal)

**4.Uno.j), encabezamiento (línea 408):** «Por obtención de rentas derivadas de arrendamientos de
vivienda, cuya renta no supere el precio de referencia de los alquileres privados de la Comunitat
Valenciana: el 5 % de los rendimientos íntegros en el periodo impositivo, siempre que se cumplan los
requisitos siguientes:».

**4.Uno.j).1 (línea 410):** «El rendimiento íntegro derive de contratos de arrendamiento de vivienda,
de conformidad con la legislación de arrendamientos urbanos, iniciados durante el periodo impositivo.»

**4.Uno.j).2 (línea 412):** «En el caso de que la vivienda hubiese estado arrendada con anterioridad
por una duración inferior a tres años, la persona inquilina no coincida con la establecida en el
contrato anterior.»

**4.Uno.j).3 (línea 414):** «La renta mensual pactada no supere el precio de referencia de los
alquileres privados de la Comunitat Valenciana.»

**4.Uno.j).4 (línea 416):** «Se haya constituido antes de la finalización del periodo impositivo el
depósito de la fianza a la que se refiere la legislación de arrendamientos urbanos, a favor de la
Generalitat.»

**4.Uno.j), último párrafo (línea 418):** «La base máxima anual de esta deducción se establece en
3.300 euros.»

**4.Dos (línea 772):** «La aplicación de las deducciones recogidas en las letras j, k, l, m y o del
apartado uno precedente requerirá que el importe comprobado del patrimonio del contribuyente al
finalizar el periodo impositivo exceda del valor que arrojase su comprobación al comienzo del mismo
en, al menos, la cuantía de las inversiones realizadas.»

## 1. Convenciones con las que se fijan los valores esperados

1. **El tope de 3.300 € es un tope sobre la BASE, no sobre la cuota.** El párrafo final habla de «la
   **base** máxima anual de esta deducción» y no de «importe máximo», de modo que el 5 % se aplica
   después: `rental_income_deduction = 5 % × min(gross_rental_income; 3.300,00)`. La deducción máxima
   posible es, por tanto, **165,00 €** (5 % × 3.300,00) y no 3.300,00 €. Es también la lectura de la
   `rounding_notes` del ticket: «El 5 % de los rendimientos íntegros se calcula en `decimal`, se topa
   en la base máxima de 3.300 euros y se convierte a `money` una sola vez».
2. **Un solo producto y un solo redondeo** (ADR 003 §3.c.1 y §3.d.1): `5 %` es el coeficiente
   `decimal` `0.05`, se multiplica por la base ya topada y se convierte a `money` una sola vez. No hay
   producto de porcentajes ni prorrateo en este *scope*.
3. **Redondeo del céntimo**: `money` redondea a dos decimales **alejándose de cero** en cada operación
   (ADR 003 §3.d, fijado en `src/core/fiscal_types.catala_en.md` §4). De ahí 164,9995 → **165,00** y
   0,505 → **0,51**. Los casos del §8 lo prueban en los dos sentidos.
4. **«inferior a tres años»** → `<`, con el valor exacto fuera (ADR 003 §1.1, fila «inferior a /
   menor de»). El umbral se mide en meses porque así lo entrega el contrato congelado
   (`previous_lease_duration_months content integer`): tres años son **36 meses**, de modo que el
   requisito 2) se activa con **35 meses** y **no** se activa con **36**. El valor exacto (36) queda
   del lado de «no inferior», que es el lado que el precepto deja sin exigencia.
5. **«no supere el precio de referencia»** (encabezamiento y requisito 3) es `<=` (ADR 003 §1.1), pero
   llega ya resuelto en `monthly_rent_within_reference_price`; el *scope* no recalcula el precio, solo
   lo consume. Lo mismo con la fianza (requisito 4) y con el art. 4.Dos, que el contrato congelado
   entrega como atestación del llamador.
6. **Conjunción, no escala**: los cuatro requisitos del precepto y el del art. 4.Dos son copulativos
   («siempre que se cumplan los requisitos siguientes», «requerirá que»). El único requisito
   condicional es el 2), y su condición es la del propio precepto.
7. **Caso base del fichero**: `gross_rental_income = $1,000.00`, contrato iniciado en el período,
   renta mensual dentro del precio de referencia, fianza depositada a favor de la Generalitat,
   `previous_lease_duration_months = 48` (vivienda arrendada antes cuatro años: el requisito 2) no se
   activa), `tenant_differs_from_previous_contract = false` y
   `wealth_increase_covers_investment = true`. Aritmética a mano: base = min(1.000,00; 3.300,00) =
   1.000,00; deducción = 0,05 × 1.000,00 = **50,00**. El valor exacto de tres años (36 meses) tiene su
   propio caso en el §5 y no se repite aquí.

## 2. Requisito 1) — contrato iniciado durante el período impositivo

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Baseline_All_Requirements_Met:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Baseline_All_Requirements_Met:
  # Caso base del §1.7 (arrendamiento anterior de 48 meses: el requisito 2) no se activa).
  # Base = min(1.000,00; 3.300,00) = 1.000,00. Deducción = 0,05 × 1.000,00 = 50,00.
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 48
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Contract_Not_Started_In_Period:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Contract_Not_Started_In_Period:
  # Requisito 1) incumplido: el rendimiento no deriva de un contrato iniciado en el período.
  # La deducción es 0,00 aunque la base sea 1.000,00 (0,05 × 0,00 = 0,00).
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals false
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Contract_Not_Started_With_Base_Over_Cap:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Contract_Not_Started_With_Base_Over_Cap:
  # El fallo del requisito 1) manda sobre el tope: con 10.000,00 de rendimientos la base sería
  # 3.300,00 (deducción 165,00), pero sin contrato iniciado en el período la deducción es 0,00.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals false
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

## 3. Requisito 3) — renta mensual que no supere el precio de referencia

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Monthly_Rent_Above_Reference_Price:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Monthly_Rent_Above_Reference_Price:
  # El encabezamiento exige «cuya renta no supere el precio de referencia» y el requisito 3) lo
  # repite: incumplido, la deducción es 0,00 (0,05 × 0,00 = 0,00), con la base intacta en 1.000,00.
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals false
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

## 4. Requisito 4) — fianza depositada a favor de la Generalitat

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Deposit_Not_Paid:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Deposit_Not_Paid:
  # Requisito 4) incumplido: no se constituyó el depósito de la fianza a favor de la Generalitat
  # antes de la finalización del período. Deducción 0,00 (0,05 × 0,00).
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals false
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

## 5. Requisito 2) — el umbral de los tres años

El requisito 2) es el único condicional del precepto: solo se exige «en el caso de que la vivienda
hubiese estado arrendada con anterioridad por una duración inferior a tres años». Se activa con 35
meses y no con 36 (ADR 003 §1.1, `<` deja el valor exacto fuera del supuesto).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_35_Months_Tenant_Coincides:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_35_Months_Tenant_Coincides:
  # 35 meses < 36 (tres años): el requisito 2) SÍ se activa. La persona inquilina coincide con la
  # del contrato anterior, así que el requisito no se cumple y la deducción es 0,00
  # (0,05 × 0,00; la base habría sido 1.000,00 → 50,00).
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 35
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_35_Months_Tenant_Differs:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_35_Months_Tenant_Differs:
  # 35 meses < 36 y la persona inquilina no coincide con la del contrato anterior: los cuatro
  # requisitos y el art. 4.Dos se cumplen. Deducción = 0,05 × min(1.000,00; 3.300,00) = 50,00.
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 35
  definition result.tenant_differs_from_previous_contract equals true
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_36_Months_Tenant_Coincides:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_36_Months_Tenant_Coincides:
  # 36 meses = tres años justos, que NO es «inferior a tres años»: el requisito 2) no se activa y la
  # coincidencia de la persona inquilina es indiferente. Deducción = 0,05 × 1.000,00 = 50,00.
  # Es la frontera exacta del umbral y el caso que separa 35 de 36.
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_120_Months_Tenant_Coincides:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Previous_Lease_120_Months_Tenant_Coincides:
  # 120 meses (diez años) es muy superior a tres años: el requisito 2) no se activa. Deducción =
  # 0,05 × 1.000,00 = 50,00 con inquilino coincidente.
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 120
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_No_Previous_Lease_Tenant_Differs:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_No_Previous_Lease_Tenant_Differs:
  # Vivienda sin arrendamiento anterior (0 meses). Las dos lecturas posibles del requisito 2)
  # coinciden aquí en 50,00: si «0 < 36» activa el requisito, se cumple porque la persona
  # inquilina no coincide con ninguna anterior; y si se entiende que no hubo arrendamiento previo,
  # el requisito no se activa. Deducción = 0,05 × 1.000,00 = 50,00 en ambos casos.
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals true
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_No_Previous_Lease_Tenant_Coincides:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_No_Previous_Lease_Tenant_Coincides:
  # 0 meses se lee literalmente como «duración inferior a tres años», así que el requisito 2) se
  # activa y exige que la persona inquilina no coincida: con la coincidencia marcada, la deducción
  # es 0,00 (0,05 × 0,00). Lectura literal del precepto; la lectura alternativa (sin arrendamiento
  # previo el requisito no se activa y la deducción sería 50,00) queda en las dudas abiertas del
  # cierre JSON, porque la interfaz congelada no distingue «sin arrendamiento previo» de
  # «arrendamiento previo inferior a tres años».
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 0
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

## 6. Art. 4.Dos — el crecimiento del patrimonio cubre las inversiones

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Wealth_Increase_Insufficient:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Wealth_Increase_Insufficient:
  # Art. 4.Dos: con los cuatro requisitos de la letra j) cumplidos, si el patrimonio comprobado no
  # crece al menos en la cuantía de las inversiones la deducción no se aplica. Deducción = 0,00
  # (0,05 × 0,00; sin la atestación, la base de 1.000,00 daría 50,00).
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals false
  assertion result.rental_income_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Wealth_Increase_Insufficient_Over_Base_Cap:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Wealth_Increase_Insufficient_Over_Base_Cap:
  # El art. 4.Dos corta antes que el tope de la base: con 10.000,00 de rendimientos la base tope
  # sería 3.300,00 (deducción 165,00), pero sin el crecimiento de patrimonio la deducción es 0,00.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals false
  assertion result.rental_income_deduction = $0.00
```

## 7. La base máxima anual de 3.300 € — fronteras y lado correcto

El tope se aplica a la base (§1.1) y la deducción resultante es el 5 % de ella. Fronteras del tope:
**u − 0,01 = 3.299,99**, **u = 3.300,00** y **u + 0,01 = 3.300,01**. La de u + 0,01 se escribe también
con 3.301,00 porque en 3.300,01 el 5 % (165,0005 → 165,00) coincide con el valor topado y el céntimo
del tope no se vería; 3.301,00 sí lo separa (sin tope daría 165,05). Y en u − 0,01 el redondeo del
céntimo (164,9995 → 165,00) oculta el tope, de modo que el lado de abajo del tope se prueba en
3.299,00 (164,95) y en 3.000,00 (150,00).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Base_Linear_3000:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Base_Linear_3000:
  # Base = min(3.000,00; 3.300,00) = 3.000,00 (sin tope). Deducción = 0,05 × 3.000,00 = 150,00.
  definition result.gross_rental_income equals $3,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Base_Just_Below_Cap_3299_00:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Base_Just_Below_Cap_3299_00:
  # Base = min(3.299,00; 3.300,00) = 3.299,00 (1,00 euro por debajo del tope, sin redondeo de por
  # medio). Deducción = 0,05 × 3.299,00 = 164,95 exacto.
  definition result.gross_rental_income equals $3,299.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $164.95
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Base_Cap_Minus_One_Cent_3299_99:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Base_Cap_Minus_One_Cent_3299_99:
  # u − 0,01: base = min(3.299,99; 3.300,00) = 3.299,99 (el tope todavía no actúa).
  # Deducción = 0,05 × 3.299,99 = 164,9995 → el céntimo se redondea alejándose de cero → 165,00
  # (ADR 003 §3.d). Coincide con el valor topado, y eso es un hecho del redondeo, no del tope.
  definition result.gross_rental_income equals $3,299.99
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
declaration scope Test_Oracle_Valencia_Art4UnoJ_Base_Cap_At_3300_00:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Base_Cap_At_3300_00:
  # u del tope: «la base máxima anual [...] se establece en 3.300 euros» es un tope cerrado, así que
  # 3.300,00 entra entero. Base = 3.300,00. Deducción = 0,05 × 3.300,00 = 165,00 (deducción máxima
  # posible con el tope sobre la base).
  definition result.gross_rental_income equals $3,300.00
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
declaration scope Test_Oracle_Valencia_Art4UnoJ_Base_Cap_Plus_One_Cent_3300_01:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Base_Cap_Plus_One_Cent_3300_01:
  # u + 0,01: base = min(3.300,01; 3.300,00) = 3.300,00 (el tope ya actúa). Deducción =
  # 0,05 × 3.300,00 = 165,00. Sin tope el producto sería 0,05 × 3.300,01 = 165,0005 → 165,00, el
  # mismo importe: por eso el céntimo del tope se confirma junto con el caso de 3.301,00 (165,05
  # sin tope) y no con este.
  definition result.gross_rental_income equals $3,300.01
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
declaration scope Test_Oracle_Valencia_Art4UnoJ_Base_Over_Cap_3301_00:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Base_Over_Cap_3301_00:
  # u + 1,00: base = min(3.301,00; 3.300,00) = 3.300,00. Deducción = 0,05 × 3.300,00 = 165,00.
  # Sin tope habría sido 0,05 × 3.301,00 = 165,05: el céntimo de diferencia es lo que prueba que el
  # tope actúa por encima de 3.300,00 (en 3.300,01 el redondeo lo escondería).
  definition result.gross_rental_income equals $3,301.00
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
declaration scope Test_Oracle_Valencia_Art4UnoJ_Base_Far_Over_Cap_10000_00:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Base_Far_Over_Cap_10000_00:
  # Base = min(10.000,00; 3.300,00) = 3.300,00. Deducción = 0,05 × 3.300,00 = 165,00.
  # El tope es de base, no de cuota: sin él serían 0,05 × 10.000,00 = 500,00, y si el tope fuera de
  # 3.300 sobre la cuota el resultado sería 3.300,00. Ninguna de las dos cosas: 165,00.
  definition result.gross_rental_income equals $10,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $165.00
```

## 8. El porcentaje del 5 % y el redondeo del céntimo

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Rate_Five_Percent_2000:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Rate_Five_Percent_2000:
  # El tipo es el 5 %, no otro: base = min(2.000,00; 3.300,00) = 2.000,00.
  # Deducción = 0,05 × 2.000,00 = 100,00 (un 4 % daría 80,00 y un 6 % daría 120,00).
  definition result.gross_rental_income equals $2,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Rate_Rounds_Half_Cent_Up_10_10:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Rate_Rounds_Half_Cent_Up_10_10:
  # Base = min(10,10; 3.300,00) = 10,10. Deducción = 0,05 × 10,10 = 0,505 → el medio céntimo se
  # redondea alejándose de cero → 0,51 (ADR 003 §3.d). Un truncamiento daría 0,50.
  definition result.gross_rental_income equals $10.10
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.51
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Rate_Rounds_Down_1000_05:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Rate_Rounds_Down_1000_05:
  # Base = min(1.000,05; 3.300,00) = 1.000,05. Deducción = 0,05 × 1.000,05 = 50,0025 → 50,00.
  # Es el otro lado del redondeo: por debajo del medio céntimo se queda en 50,00 y no sube a 50,01.
  definition result.gross_rental_income equals $1,000.05
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $50.00
```

## 9. Importes degenerados: cero y la clase `negative_money`

La clase de entrada declarada por el ticket es `negative_money` y su evidencia es un importe negativo
literal (`docs/wave2_backlog/comunitat_valenciana.json`, campo `edge_classes`). Los rendimientos
íntegros del arrendamiento no pueden ser negativos en el BOE —«rendimientos íntegros» es el importe
cobrado, sin gastos que restar—, así que un importe negativo es un dato imposible que no puede
aumentar la cuota: la deducción se fija en 0,00 y la duda de modelado se escala en el cierre JSON.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Zero_Gross_Income:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Zero_Gross_Income:
  # Sin rendimientos íntegros no hay base: base = min(0,00; 3.300,00) = 0,00.
  # Deducción = 0,05 × 0,00 = 0,00, aunque los cuatro requisitos y el art. 4.Dos se cumplan.
  definition result.gross_rental_income equals $0.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Negative_Gross_Income:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Negative_Gross_Income:
  # Clase negative_money: −1.000,00 de rendimientos íntegros. La deducción se resta de la cuota
  # íntegra autonómica y no puede añadir cuota, así que el importe es 0,00 y no −50,00
  # (0,05 × −1.000,00 = −50,00 es un resultado que el precepto no autoriza).
  definition result.gross_rental_income equals -$1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Negative_Gross_Income_Beyond_Base_Cap:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Negative_Gross_Income_Beyond_Base_Cap:
  # Con −3.500,00 el tope de la base no actúa (min(−3.500,00; 3.300,00) = −3.500,00) y el 5 % daría
  # −175,00, que tampoco es una deducción: 0,00. El tope nunca convierte un importe negativo en uno
  # positivo, porque el mínimo es el importe negativo.
  definition result.gross_rental_income equals -$3,500.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals true
  definition result.previous_lease_duration_months equals 36
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

## 10. Conjunción de los requisitos y la cadena de excepciones

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_All_Requirement_Facts_False:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_All_Requirement_Facts_False:
  # Los cinco hechos de requisito a la vez a falso (1, 3, 4 y el art. 4.Dos, más el 2) con 35 meses
  # e inquilino coincidente): deducción 0,00 sobre una base de 1.000,00 (0,05 × 0,00).
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals false
  definition result.monthly_rent_within_reference_price equals false
  definition result.deposit_paid_to_generalitat equals false
  definition result.previous_lease_duration_months equals 35
  definition result.tenant_differs_from_previous_contract equals false
  definition result.wealth_increase_covers_investment equals false
  assertion result.rental_income_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoJ_Requirement_Two_Met_But_Deposit_Missing:
  output result scope Valencia_rental_income_deduction.ValenciaRentalIncomeDeduction
scope Test_Oracle_Valencia_Art4UnoJ_Requirement_Two_Met_But_Deposit_Missing:
  # Cumplir el requisito condicional 2) (35 meses e inquilino distinto) no rescata la deducción si
  # falta el 4): deducción 0,00 (0,05 × 0,00), no 50,00. Prueba que los requisitos son copulativos
  # y que el 2) no se convierte en la regla general.
  definition result.gross_rental_income equals $1,000.00
  definition result.contract_started_in_period equals true
  definition result.monthly_rent_within_reference_price equals true
  definition result.deposit_paid_to_generalitat equals false
  definition result.previous_lease_duration_months equals 35
  definition result.tenant_differs_from_previous_contract equals true
  definition result.wealth_increase_covers_investment equals true
  assertion result.rental_income_deduction = $0.00
```

## 11. Lo que este ticket no cubre

- **Escala autonómica y columna «cuota íntegra» del cuadro del BOE**: el *scope* congelado
  `ValenciaRentalIncomeDeduction` no recibe base liquidable ni devuelve cuota íntegra, y el artículo
  4.Uno.j) no contiene tramos. La frontera «el límite pertenece al tramo inferior» (ADR 003 §1.2) y la
  coherencia de la columna «Cuota íntegra» se prueban en el ticket de la escala
  (`Valencia_scale`), no aquí; añadir un caso de escala en este fichero exigiría un *scope* que la
  especificación congelada de W2-CV-09 no declara.
- **Divisores, listas y fechas**: la interfaz no tiene ningún divisor, ninguna lista ni ninguna fecha,
  así que las clases `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no son aplicables a
  este ticket (el backlog solo declara `negative_money`, cubierta en el §9).

## 12. Dudas abiertas que este fichero deja vivas

1. **«Sin arrendamiento previo» no es representable** con `previous_lease_duration_months content
   integer`: 0 meses se lee literalmente como «inferior a tres años» y activa el requisito 2), que
   entonces exige una no coincidencia sin contrato anterior con el que comparar. El §5 fija la lectura
   literal (0 meses + inquilino coincidente → 0,00) y el caso con inquilino distinto (→ 50,00) es
   válido en las dos lecturas. Severidad alta en el cierre JSON: afecta al caso más común, una vivienda
   que se arrienda por primera vez.
2. **Sentido del tope de 3.300 €**: se modela como tope de la base (§1.1), que es lo que dice «la base
   máxima anual de esta deducción»; si se leyera como importe máximo de la deducción, 10.000,00 de
   rendimientos darían 500,00 en lugar de 165,00. No es una contradicción del BOE, sino una lectura que
   el texto cierra con la palabra «base».
3. **Rendimientos íntegros negativos**: el §9 los lleva a 0,00 y no a un importe negativo. El BOE no
   regula el supuesto porque no puede darse; la decisión se documenta para que el módulo no devuelva
   una deducción negativa.
