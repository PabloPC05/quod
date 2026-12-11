> Using Andalucia_housing_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AN-03. Deducciones por vivienda habitual: inversión (protegida y jóvenes) y alquiler

Los siete umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`):

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$9,040.00` | art. 9.3, base máxima | base de la deducción del art. 9 | 542,40 € en los tres puntos: el 6 % de 9.039,99 € es 542,3994 y redondea a 542,40, así que el céntimo de la base no mueve el resultado; el tope sí se ve en 10.000,00 € (542,40 y no 600,00) |
| `$25,000.00` | art. 9.2 y art. 10.1.a), límite individual | suma de las bases imponibles, contribuyente individual | deducción en 24.999,99 y en 25.000,00; `$0` en 25.000,01 |
| `$30,000.00` | art. 9.2 y art. 10.1.a), límite conjunto | suma de las bases imponibles, tributación conjunta | deducción en 29.999,99 y en 30.000,00; `$0` en 30.000,01 |
| `$1,200.00` | art. 10.1, límite máximo | importe de la deducción del art. 10 | 1.199,99 € con 7.999,93 € de alquiler; 1.200,00 € con 8.000,00 €; 1.200,00 € con 8.000,07 € (el producto 1.200,01 queda absorbido por el tope) |
| `$1,500.00` | art. 10.2, límite con discapacidad | importe de la deducción del art. 10 | 1.499,99 € con 9.999,93 €; 1.500,00 € con 10.000,00 €; 1.500,00 € con 10.000,07 € y con 12.000,00 € |
| `35 años` | art. 9.1.b) y art. 10.1, «menor de 35 años» | edad cumplida a la fecha de devengo | 34 años da derecho; 35 y 36 no (ADR 003 §1.1: `< 35`) |
| `65 años` | art. 10.1, «mayores de 65 años» | edad cumplida a la fecha de devengo | 64 años no da derecho; 65 y 66 sí (ADR 002 y ADR 003 §1.1: `>= 65`) |

Las dos bases de las deducciones se prueban además en `$0` y en `$0.01`: el 6 % y el 15 % de un céntimo
no llegan al céntimo de deducción y ambas salidas quedan en `$0.00`.

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: una base imponible general negativa —supuesto legal de los arts. 48.a y 50.3
  LIRPF— se conserva con su signo, el límite de base imponible se cumple igual y la deducción se
  calcula sobre las cantidades satisfechas (ADR 003 §4.1). Una cantidad satisfecha negativa es un dato
  fuera de dominio del llamador y la salida se acota en `$0` porque ninguna deducción en cuota puede
  ser negativa (ADR 003 §4.1, regla de las deducciones).
- `boundary_dates`: nacimientos el 29 de febrero de un año bisiesto con fecha de devengo el 31 de
  diciembre y el 28 de febrero del año siguiente —donde el aniversario se recorta al último día de
  febrero (ADR 001)—, y nacimientos y devengos en fin de mes, que son los días que rompen los cómputos
  de edad.

Los importes esperados están calculados a mano desde los arts. 9 y 10 de la Ley 5/2021, con una sola
conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1): art. 9,
`6 % × min(cantidades; 9.040)`; art. 10, `min(15 % × cantidades; 1.200)` o `min(15 % × cantidades;
1.500)` si el contribuyente es persona con discapacidad.

## 1. Artículo 9 — base máxima de 9.040 euros (art. 9.3)

```catala
#[test]
declaration scope Test_W2AN03_Art9_Base_Maxima_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima: 9.039,99 × 6 % = 542,3994 -> 542,40 euros.
  definition result.housing_investment_amounts equals $9,039.99
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40

#[test]
declaration scope Test_W2AN03_Art9_Base_Maxima_En_El_Umbral:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Maxima_En_El_Umbral:
  # Frontera `u` de la base máxima: 9.040,00 × 6 % = 542,40 euros exactos.
  definition result.housing_investment_amounts equals $9,040.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40

#[test]
declaration scope Test_W2AN03_Art9_Base_Maxima_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01` de la base máxima: 9.040,01 se acota en 9.040,00 y el 6 % vuelve a dar
  # 542,40 euros; sin el tope serían 542,4006 -> 542,40, así que el céntimo lo absorbe el redondeo
  # único y el tope se prueba en el caso siguiente.
  definition result.housing_investment_amounts equals $9,040.01
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40

#[test]
declaration scope Test_W2AN03_Art9_Base_Maxima_Absorbe_El_Producto:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Maxima_Absorbe_El_Producto:
  # El tope de la base visto desde arriba: 20.000,00 × 6 % serían 1.200,00 euros, pero la base se
  # acota en 9.040,00 y la deducción es 542,40 euros.
  definition result.housing_investment_amounts equals $20,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $542.40

#[test]
declaration scope Test_W2AN03_Art9_Base_Por_Debajo_Del_Tope:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Por_Debajo_Del_Tope:
  # Sin tope a la vista: 1.234,56 × 6 % = 74,0736 -> 74,07 euros con un solo redondeo.
  definition result.housing_investment_amounts equals $1,234.56
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $74.07

#[test]
declaration scope Test_W2AN03_Art9_Base_Cero:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Cero:
  # Base `$0`: el 6 % es cero y no hay deducción.
  definition result.housing_investment_amounts equals $0.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art9_Base_Un_Centimo:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Un_Centimo:
  # Base de un céntimo: el 6 % es 0,0006 euros y no llega al céntimo de deducción.
  definition result.housing_investment_amounts equals $0.01
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```

## 2. Artículo 9 — condición subjetiva del art. 9.1 y edad de 35 años

```catala
#[test]
declaration scope Test_W2AN03_Art9_Vivienda_Protegida_Sin_Requisito_De_Edad:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Vivienda_Protegida_Sin_Requisito_De_Edad:
  # Art. 9.1.a): la vivienda es protegida y el adquirente tiene 50 años; la letra a) basta por sí sola
  # («siempre que concurra alguna de las siguientes condiciones»). 1.000,00 × 6 % = 60,00 euros.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Menor_De_35_Anos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Menor_De_35_Anos:
  # Frontera inferior de la edad: nacido el 01-01-1992, el 31-12-2026 tiene 34 años cumplidos y es
  # «menor de 35 años» (ADR 003 §1.1). Vivienda no protegida: el derecho viene de la letra b).
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_35_Anos_Exactos_En_El_Devengo:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_35_Anos_Exactos_En_El_Devengo:
  # Frontera `u` de los 35 años: nacido el 31-12-1991, cumple 35 años justo el día del devengo, así
  # que ya no es «menor de 35 años» y no hay deducción (35 no es `< 35`).
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art9_35_Anos_Cumplidos_El_Primero_De_Enero:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_35_Anos_Cumplidos_El_Primero_De_Enero:
  # Otro 35 exacto con fin de mes de por medio: nacido el 31-01-1991, el 31-12-2026 ya ha cumplido 35
  # años (su aniversario de 2026 fue el 31 de enero). Sin deducción.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1991-01-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art9_36_Anos_Cumplidos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_36_Anos_Cumplidos:
  # Frontera `u + 0,01` de la edad: 36 años cumplidos tampoco dan derecho por la letra b).
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art9_Nacido_El_29_De_Febrero:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Nacido_El_29_De_Febrero:
  # `boundary_dates`: nacido el 29-02-1992, el aniversario de 2026 se recorta al 28 de febrero y a 31
  # de diciembre tiene 34 años cumplidos, así que es menor de 35 (ADR 001 y ADR 003 §1.3).
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Nacido_El_29_De_Febrero_Cumple_35:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Nacido_El_29_De_Febrero_Cumple_35:
  # `boundary_dates`: el día anterior al aniversario recortado —27-02-2027— todavía tiene 34 años; al
  # día siguiente, 28-02-2027, cumple 35 y pierde el derecho. Aquí, la víspera: 1.000,00 × 6 % = 60,00.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2027-02-27|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Nacido_El_29_De_Febrero_El_28_De_Febrero:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Nacido_El_29_De_Febrero_El_28_De_Febrero:
  # `boundary_dates`: el 28-02-2027 es el aniversario de quien nació el 29-02-1992 en un año no
  # bisiesto, así que ese día cumple 35 años y ya no hay deducción.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals false
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2027-02-28|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```

## 3. Artículo 9 — límite de base imponible (art. 9.2)

```catala
#[test]
declaration scope Test_W2AN03_Art9_Limite_Individual_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 20.000,00 + 4.999,99 = 24.999,99 <= 25.000,00 y la
  # deducción es 1.000,00 × 6 % = 60,00 euros.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Limite_Individual_En_El_Umbral:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Limite_Individual_En_El_Umbral:
  # Frontera `u` del límite individual: 20.000,00 + 5.000,00 = 25.000,00 exactos. «No sea superior a
  # 25.000» es `<=` (ADR 003 §1.1) y el límite se cumple.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Limite_Individual_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01` del límite individual: 25.000,01 superan el límite y no hay deducción.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art9_Limite_Conjunto_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 20.000,00 + 9.999,99 = 29.999,99 <= 30.000,00.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Limite_Conjunto_En_El_Umbral:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite conjunto: 20.000,00 + 10.000,00 = 30.000,00 exactos, dentro del límite.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Limite_Conjunto_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: 30.000,01 superan el límite de la conjunta y no hay
  # deducción, aunque en individual esos 30.000,01 también estarían fuera.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art9_Limite_Conjunto_No_Aplica_En_Individual:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Limite_Conjunto_No_Aplica_En_Individual:
  # La misma suma de 30.000,00 euros en tributación individual está fuera del límite de 25.000,00: el
  # límite de 30.000 solo rige en la conjunta.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```

## 4. Artículo 9 — importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_W2AN03_Art9_Base_Imponible_General_Negativa:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Base_Imponible_General_Negativa:
  # `negative_money`: una base imponible general negativa es un supuesto legal (arts. 48.a y 50.3
  # LIRPF) y se conserva con su signo (ADR 003 §4.1). -5.000,00 + 2.000,00 = -3.000,00 <= 25.000,00,
  # el límite se cumple y la deducción es 1.000,00 × 6 % = 60,00 euros.
  definition result.housing_investment_amounts equals $1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $60.00

#[test]
declaration scope Test_W2AN03_Art9_Cantidades_Satisfechas_Negativas:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Art9_Cantidades_Satisfechas_Negativas:
  # `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador
  # (ADR 003 §4.4) y el 6 % de -1.000,00 sería -60,00 euros; la deducción en cuota no puede ser
  # negativa y la salida se acota en `$0` (ADR 003 §4.1, regla de las deducciones).
  definition result.housing_investment_amounts equals -$1,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1976-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```

## 5. Artículo 10 — límite de 1.200 euros (art. 10.1)

```catala
#[test]
declaration scope Test_W2AN03_Art10_Tope_1200_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1200_Frontera_Inferior:
  # Frontera `u - 0,01` del tope: 7.999,93 × 15 % = 1.199,9895 -> 1.199,99 euros, por debajo del tope.
  definition result.rent_deduction_base equals $7,999.93
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,199.99

#[test]
declaration scope Test_W2AN03_Art10_Tope_1200_En_El_Umbral:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1200_En_El_Umbral:
  # Frontera `u` del tope: 8.000,00 × 15 % = 1.200,00 euros exactos, que es justo el límite máximo.
  definition result.rent_deduction_base equals $8,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00

#[test]
declaration scope Test_W2AN03_Art10_Tope_1200_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1200_Frontera_Superior:
  # Frontera `u + 0,01` del tope: 8.000,07 × 15 % = 1.200,0105 -> 1.200,01 euros, que el límite
  # máximo devuelve a 1.200,00. El tope no es un importe de la base: se aplica al producto.
  definition result.rent_deduction_base equals $8,000.07
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00

#[test]
declaration scope Test_W2AN03_Art10_Tope_1200_Absorbe_El_Producto:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1200_Absorbe_El_Producto:
  # El tope visto desde arriba: 10.000,00 × 15 % serían 1.500,00 euros, pero el límite es 1.200,00.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00

#[test]
declaration scope Test_W2AN03_Art10_Porcentaje_Sin_Tope:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Porcentaje_Sin_Tope:
  # El 15 % del art. 10.1 sin que el tope intervenga: 6.000,00 × 15 % = 900,00 euros.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Base_Cero:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Base_Cero:
  # Base `$0`: el 15 % es cero y no hay deducción.
  definition result.rent_deduction_base equals $0.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art10_Base_Un_Centimo:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Base_Un_Centimo:
  # Base de un céntimo: el 15 % es 0,0015 euros y no llega al céntimo de deducción.
  definition result.rent_deduction_base equals $0.01
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```

## 6. Artículo 10 — situación subjetiva: edades de 35 y 65 años y condición de víctima

```catala
#[test]
declaration scope Test_W2AN03_Art10_Menor_De_35_Anos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Menor_De_35_Anos:
  # Frontera inferior de los 35 años: nacido el 01-01-1992, a 31-12-2026 tiene 34 años cumplidos.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_35_Anos_Exactos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_35_Anos_Exactos:
  # Frontera `u` de los 35 años: cumple 35 justo el día del devengo y ya no es «menor de 35 años»; con
  # 35 años tampoco es «mayor de 65» ni víctima, así que no hay deducción.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art10_36_Anos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_36_Anos:
  # Frontera `u + 0,01` de los 35 años: 36 años tampoco dan derecho.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art10_64_Anos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_64_Anos:
  # Frontera `u - 0,01` de los 65 años: nacido el 01-01-1962, a 31-12-2026 tiene 64 años cumplidos,
  # no es menor de 35 ni mayor de 65 y no hay deducción.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art10_65_Anos_Exactos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_65_Anos_Exactos:
  # Frontera `u` de los 65 años: nacido el 31-12-1961, cumple 65 justo el día del devengo y «mayor de
  # 65 años» es `>= 65` (ADR 002 y ADR 003 §1.1), así que la deducción es 6.000,00 × 15 % = 900,00.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_66_Anos:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_66_Anos:
  # Frontera `u + 0,01` de los 65 años: 66 años cumplidos siguen dando derecho.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1960-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Victima_De_Violencia_Domestica:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Victima_De_Violencia_Domestica:
  # Art. 10.1 y art. 6: la condición de víctima de violencia doméstica da derecho con independencia
  # de la edad; el contribuyente tiene 45 años. 6.000,00 × 15 % = 900,00 euros.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals true
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Victima_Del_Terrorismo:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Victima_Del_Terrorismo:
  # Art. 10.1 y art. 7: víctima del terrorismo o persona afectada, también con 45 años.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals true
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Sin_Situacion_Subjetiva:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Sin_Situacion_Subjetiva:
  # Con 45 años, sin discapacidad y sin ser víctima no concurre ninguna situación del art. 10.1 ni del
  # art. 10.2: no hay deducción aunque la base imponible y el NIF del arrendador estén en regla.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art10_Nacido_El_29_De_Febrero:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Nacido_El_29_De_Febrero:
  # `boundary_dates`: nacido el 29-02-1992 y devengo el 31-12-2026, el aniversario recortado al 28 de
  # febrero da 34 años cumplidos y es menor de 35 (ADR 001 y ADR 003 §1.3).
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00
```

## 7. Artículo 10 — identificación del arrendador (art. 10.1.b)

```catala
#[test]
declaration scope Test_W2AN03_Art10_Sin_Nif_Del_Arrendador:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Sin_Nif_Del_Arrendador:
  # Art. 10.1.b): sin el NIF del arrendador en la autoliquidación no hay deducción, aunque la
  # situación subjetiva y la base imponible estén dentro de sus límites.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals false
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```

## 8. Artículo 10 — límite de 1.500 euros de la persona con discapacidad (art. 10.2)

```catala
#[test]
declaration scope Test_W2AN03_Art10_Tope_1500_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1500_Frontera_Inferior:
  # Frontera `u - 0,01` del tope del apartado 2: 9.999,93 × 15 % = 1.499,9895 -> 1.499,99 euros.
  definition result.rent_deduction_base equals $9,999.93
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,499.99

#[test]
declaration scope Test_W2AN03_Art10_Tope_1500_En_El_Umbral:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1500_En_El_Umbral:
  # Frontera `u` del tope del apartado 2: 10.000,00 × 15 % = 1.500,00 euros exactos.
  definition result.rent_deduction_base equals $10,000.00
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AN03_Art10_Tope_1500_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1500_Frontera_Superior:
  # Frontera `u + 0,01` del tope del apartado 2: 10.000,07 × 15 % = 1.500,0105 -> 1.500,01 euros, que
  # el límite devuelve a 1.500,00.
  definition result.rent_deduction_base equals $10,000.07
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AN03_Art10_Tope_1500_Discapacidad_Igual_O_Superior_Al_65:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Tope_1500_Discapacidad_Igual_O_Superior_Al_65:
  # El tope del apartado 2 no depende del grado: con `AtLeast65` y 12.000,00 euros de alquiler el
  # producto (1.800,00) queda absorbido por los 1.500,00 euros.
  definition result.rent_deduction_base equals $12,000.00
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,500.00

#[test]
declaration scope Test_W2AN03_Art10_Discapacidad_Situacion_Subjetiva_Propia:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Discapacidad_Situacion_Subjetiva_Propia:
  # Art. 10.2: con 45 años, sin ser víctima y con discapacidad, la persona con discapacidad tiene
  # derecho por el propio apartado 2 —solo se le exigen los requisitos a) y b)— con el tope de 1.500
  # euros: 6.000,00 × 15 % = 900,00 euros.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Discapacidad_Sin_Nif_Del_Arrendador:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Discapacidad_Sin_Nif_Del_Arrendador:
  # Art. 10.2 exige «los requisitos de los párrafos a) y b) del apartado anterior»; sin el NIF del
  # arrendador la persona con discapacidad tampoco tiene derecho.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1981-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art10_Sin_Discapacidad_Tope_1200:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Sin_Discapacidad_Tope_1200:
  # El mismo alquiler de 12.000,00 euros con `None` en el grado de discapacidad: el tope aplicable es
  # el del apartado 1 y la deducción queda en 1.200,00 euros.
  definition result.rent_deduction_base equals $12,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.00
```

## 9. Artículo 10 — límite de base imponible (art. 10.1.a)

```catala
#[test]
declaration scope Test_W2AN03_Art10_Limite_Individual_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01`: 20.000,00 + 4.999,99 = 24.999,99 <= 25.000,00; deducción 900,00 euros.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Limite_Individual_En_El_Umbral:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Limite_Individual_En_El_Umbral:
  # Frontera `u`: 25.000,00 exactos, dentro del límite («no sea superior a», ADR 003 §1.1).
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Limite_Individual_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01`: 25.000,01 superan el límite individual y no hay deducción.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00

#[test]
declaration scope Test_W2AN03_Art10_Limite_Conjunto_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 20.000,00 + 9.999,99 = 29.999,99 <= 30.000,00.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Limite_Conjunto_En_El_Umbral:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite conjunto: 30.000,00 exactos, dentro del límite.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Limite_Conjunto_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: 30.000,01 superan el límite y no hay deducción.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Joint
  assertion result.primary_residence_rent_deduction = $0.00
```

## 10. Artículo 10 — importes negativos (clase `negative_money`)

```catala
#[test]
declaration scope Test_W2AN03_Art10_Base_Imponible_General_Negativa:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Base_Imponible_General_Negativa:
  # `negative_money`: la base general negativa del art. 48.a LIRPF se conserva con su signo
  # (ADR 003 §4.1); -5.000,00 + 2.000,00 = -3.000,00 cumple el límite y la deducción es 900,00 euros.
  definition result.rent_deduction_base equals $6,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $900.00

#[test]
declaration scope Test_W2AN03_Art10_Alquiler_Negativo:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Art10_Alquiler_Negativo:
  # `negative_money`: un alquiler negativo es un dato fuera de dominio del llamador (ADR 003 §4.4);
  # el 15 % de -1.000,00 serían -150,00 euros y la deducción se acota en `$0` (ADR 003 §4.1).
  definition result.rent_deduction_base equals -$1,000.00
  definition result.taxpayer_birth_date equals |1996-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals None
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $0.00
```

## Fronteras literales de los umbrales de renta y de los topes (añadidas por el Integrador)

Las bases imponibles entran en un solo sumando para que cada frontera `u - 0,01` y `u + 0,01` del art. 9.2 y del art. 10.1.a) aparezca literal; los topes de 1.200 y 1.500 euros se prueban con discapacidad (art. 10.2), donde el tope de 1.200 no rige.

```catala
#[test]
declaration scope Test_W2AN03_Integrador_Art9_Renta_Individual_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Integrador_Art9_Renta_Individual_Frontera_Inferior:
  # Art. 9.2: 24.999,99 no es superior a 25.000: 5.000 × 6 % = 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AN03_Integrador_Art9_Renta_Individual_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Integrador_Art9_Renta_Individual_Frontera_Superior:
  # Art. 9.2: 25.000,01 supera el límite individual: sin deducción.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN03_Integrador_Art9_Renta_Conjunta_Frontera_Inferior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Integrador_Art9_Renta_Conjunta_Frontera_Inferior:
  # Art. 9.2: 29.999,99 en conjunta no supera 30.000: 300,00.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AN03_Integrador_Art9_Renta_Conjunta_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction

scope Test_W2AN03_Integrador_Art9_Renta_Conjunta_Frontera_Superior:
  # Art. 9.2: 30.000,01 en conjunta supera el límite: sin deducción.
  definition result.housing_investment_amounts equals $5,000.00
  definition result.protected_housing equals true
  definition result.taxpayer_birth_date equals |1990-01-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AN03_Integrador_Art10_Discapacidad_Supera_El_Tope_De_1200:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Integrador_Art10_Discapacidad_Supera_El_Tope_De_1200:
  # Art. 10.2: con discapacidad el tope es 1.500, así que 8.000,07 × 15 % = 1.200,0105 da 1.200,01 (sin discapacidad quedaría en 1.200,00).
  definition result.rent_deduction_base equals $8,000.07
  definition result.taxpayer_birth_date equals |1980-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction = $1,200.01
```

```catala
#[test]
declaration scope Test_W2AN03_Integrador_Art10_Discapacidad_Tope_1500_Frontera_Superior:
  output result scope Andalucia_housing_deductions.AndaluciaPrimaryResidenceRentDeduction

scope Test_W2AN03_Integrador_Art10_Discapacidad_Tope_1500_Frontera_Superior:
  # Art. 10.2: 10.000,07 × 15 % = 1.500,0105; el tope de 1.500 impide llegar a 1.500,01.
  definition result.rent_deduction_base equals $10,000.07
  definition result.taxpayer_birth_date equals |1980-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.victim_of_domestic_violence equals false
  definition result.victim_of_terrorism_or_affected_person equals false
  definition result.landlord_tax_identification_number_provided equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.primary_residence_rent_deduction < $1,500.01
  assertion result.primary_residence_rent_deduction = $1,500.00
```
