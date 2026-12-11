> Using LaRioja_young_home_deductions

# Tests (Coder) — W2-LR-10. Deducciones por inversión y por arrendamiento de vivienda habitual de los menores de 36 años (art. 32.11 y 32.12)

Los dos umbrales del ticket se prueban en sus tres puntos de frontera. El de dinero, en `u - 0,01`,
`u` y `u + 0,01`; el de edad, que el *scope* recibe como fecha de nacimiento y resuelve en años
cumplidos, en `u - 1`, `u` y `u + 1` años cumplidos a la fecha de devengo. Las cuantías fijas del
texto —la base máxima de 9.000 euros, el tope de 300 euros por contrato, el de 400 euros por contrato
en municipio del anexo I y el tope total de 400 euros— llevan además su propia frontera y un caso en
el que el tope muerde de verdad, con la deducción sin topar por encima de él:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$9,000.00` | art. 32.11.1, base máxima | cantidades satisfechas por la adquisición | 1.350,00 € en 8.999,99 € (= 1.349,9985), en 9.000,00 € y en 9.000,01 € (ya acotada) |
| `36` años | art. 32.11.1 y 32.12.1.º | edad cumplida a la fecha de devengo | deduce con 35 años cumplidos el mismo día del devengo; `$0.00` con 36 y con 37 |
| `$300.00` | art. 32.12, primer inciso | tope por contrato de un municipio general (10 %) | 300,00 € desde 2.999,99 € (299,999) y en 3.000,10 € el tope muerde (sin topar serían 300,01) |
| `$400.00` | art. 32.12, segundo inciso | tope por contrato de un municipio del anexo I (20 %) | 400,00 € desde 1.999,99 € (399,998) y en 2.000,10 € el tope muerde (sin topar serían 400,02) |
| `$400.00` | Manual de Renta 2025 | tope total de la declaración antes del reparto | 400,00 € con dos contratos de 400,00 € cada uno y con el caso mixto del Manual |
| `$0` y `$0.01` | art. 32.11.1 y 32.12 | cantidad satisfecha | `$0.00` en los dos: el 15 % y el 10 % de un céntimo no llegan al céntimo de deducción |

Los importes esperados están calculados a mano desde los dos artículos y el Manual de Renta 2025, con
una sola conversión a `money` por deducción (ADR 003 §3.d.1):

- art. 32.11: `15 % × min(cantidades satisfechas; 9.000,00)`, con suelo en cero en la base y en el
  resultado, y `$0.00` sin menos de 36 años, con el límite de base liquidable del apartado 4
  incumplido o con la deducción transitoria de la disposición transitoria 1.ª a) y b) aplicándose.
- art. 32.12: `min(Σ min(tipo × cantidad no subvencionada; tope del contrato); 400,00) × (1 ÷
  declarantes con derecho)`, con el tipo y el tope de cada contrato elegidos por el municipio de su
  vivienda, suelo en cero en cada sumando y en la salida, la fracción acotada en `[0, 1]` y el divisor
  acotado a 1.

Las cuatro clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa en los dos *scope*. Es un dato fuera de dominio
  del llamador: la base se acota en cero, el importe del contrato se acota en `0,00` y no resta del
  importe de otro contrato (ADR 003 §4.1).
- `zero_divisor`: `taxpayers_sharing_deduction` vale 0 y, por separado, −2, fuera de la precondición
  «>= 1» de la spec congelada. El divisor se acota con `Integer.max of (n, 1)` antes de dividir, de
  modo que el tope de 400,00 euros recae entero sobre el contribuyente en lugar de llevar el cero al
  denominador (ADR 003 §3.e.2 y §4.4).
- `empty_and_singleton_list`: la lista de contratos vacía devuelve `$0.00` y la de un solo contrato es
  el caso base de todos los demás tests del art. 32.12.
- `boundary_dates`: nacimiento el 29 de febrero de un año bisiesto —con la fecha de devengo en un 31 de
  diciembre y en un 29 de febrero— y nacimiento el 31 de enero, que es el día del aniversario en la
  propia fecha de devengo.

## 1. Artículo 32.11 — base máxima de 9.000 euros

```catala
#[test]
declaration scope Test_W2LR10_3211_Base_Maxima_Frontera_Inferior:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01`: 8.999,99 euros no superan la base máxima, el 15 % son 1.349,9985 euros y el
  # redondeo único al céntimo los lleva a 1.350,00, que es el mismo importe que deja la base acotada.
  definition result.amounts_satisfied equals $8,999.99
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Base_Maxima_En_El_Limite:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Base_Maxima_En_El_Limite:
  # Frontera `u`: «La base máxima de esta deducción será de 9.000 euros anuales». Son un tope de la
  # base, no de la deducción, y el 15 % de 9.000,00 son 1.350,00 euros exactos.
  definition result.amounts_satisfied equals $9,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Base_Maxima_Frontera_Superior:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01`: 9.000,01 euros ya están por encima de la base máxima; la base se acota en
  # 9.000,00 y la deducción sigue siendo 1.350,00 euros.
  definition result.amounts_satisfied equals $9,000.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Base_Maxima_Muerde:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Base_Maxima_Muerde:
  # El tope de la base muerde: el 15 % de 12.345,67 euros serían 1.851,85 euros y la base acotada en
  # 9.000,00 deja la deducción en 1.350,00. Es el caso que distingue el tope de la base de un tope de
  # la deducción, que este artículo no tiene.
  definition result.amounts_satisfied equals $12,345.67
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $1,350.00
```

## 2. Artículo 32.11 — umbral de 36 años a la fecha de devengo

```catala
#[test]
declaration scope Test_W2LR10_3211_Edad_35:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Edad_35:
  # Nacido el 31 de diciembre de 1991 y devengo el 31 de diciembre de 2026: cumple 35 años el mismo día
  # del devengo, sigue siendo «menor de 36 años» y deduce el 15 % de 1.000,00 = 150,00 euros.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1991-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Edad_36:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Edad_36:
  # Umbral `u`: nacido el 31 de diciembre de 1990 y devengo el 31 de diciembre de 2026, cumple los 36
  # años el día del devengo y «menores de 36 años» es `completed_age < 36` (ADR 003 §1.3): la
  # deducción es `$0.00`.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Edad_37:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Edad_37:
  # Umbral `u + 1`: nacido el 31 de diciembre de 1989, 37 años cumplidos a la fecha de devengo.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1989-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

## 3. Artículo 32.11 — requisitos de los apartados 3 y 4, y frontera inferior de la base

```catala
#[test]
declaration scope Test_W2LR10_3211_Limite_De_Renta_No_Cumplido:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Limite_De_Renta_No_Cumplido:
  # Art. 32.11.4: el límite de base liquidable de la letra común (W2-LR-03) entra ya resuelto; con el
  # límite incumplido no hay deducción por mucho que se cumplan los demás requisitos.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals false
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Deduccion_Transitoria:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Deduccion_Transitoria:
  # Art. 32.11.3: la deducción «será incompatible con las establecidas en los apartados a) y b) de la
  # disposición transitoria 1.ª … para aquellos jóvenes que hubieran adquirido o rehabilitado su
  # vivienda antes del día 1 de enero de 2013». El llamador declara que el contribuyente aplica la
  # transitoria y la deducción es `$0.00`.
  definition result.amounts_satisfied equals $1,000.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals true
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Cantidad_Negativa:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Cantidad_Negativa:
  # Clase `negative_money`: una cantidad satisfecha negativa está fuera de contrato y no puede
  # producir una deducción negativa que aumente la cuota; la base se acota en `$0` y la salida en
  # `$0.00` (ADR 003 §4.1).
  definition result.amounts_satisfied equals -$1,234.56
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Cantidad_Cero:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Cantidad_Cero:
  # Límite inferior de la base en `$0`: el 15 % de cero es cero y la deducción es `$0.00`.
  definition result.amounts_satisfied equals $0.00
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Cantidad_De_Un_Centimo:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Cantidad_De_Un_Centimo:
  # Segundo punto de la base: un céntimo de cantidad satisfecha da 0,0015 euros de deducción, que no
  # llega al céntimo y se redondea a `$0.00` en la conversión única (ADR 003 §3.d.1).
  definition result.amounts_satisfied equals $0.01
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $0.00
```

## 4. Artículo 32.12 — tope de 300 euros por contrato con carácter general

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_300_Frontera_Inferior:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_300_Frontera_Inferior:
  # Frontera `u - 0,01` del tope de 300 euros por contrato: el 10 % de 2.999,99 euros son 299,999 y el
  # redondeo único al céntimo lo lleva a 300,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,999.99
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_300_En_El_Limite:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_300_En_El_Limite:
  # Frontera `u`: el 10 % de 3.000,00 euros son 300,00, el tope exacto por contrato.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $3,000.00
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_300_Frontera_Superior:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_300_Frontera_Superior:
  # Frontera `u + 0,01`: el 10 % de 3.000,01 euros son 300,001 y el tope del contrato los deja en
  # 300,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $3,000.01
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_300_Muerde:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_300_Muerde:
  # El tope muerde: el 10 % de 3.000,10 euros serían 300,01 sin tope y el límite legal de 300 euros por
  # contrato deja la deducción en 300,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $3,000.10
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $300.00
```

## 5. Artículo 32.12 — tope de 400 euros por contrato en un municipio del anexo I

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_400_Frontera_Inferior:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_400_Frontera_Inferior:
  # Frontera `u - 0,01` del tope de 400 euros: el 20 % de 1.999,99 euros son 399,998 y el redondeo
  # único al céntimo lo lleva a 400,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $1,999.99
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_400_En_El_Limite:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_400_En_El_Limite:
  # Frontera `u`: el 20 % de 2.000,00 euros son 400,00, el tope exacto por contrato del segundo inciso.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_400_Frontera_Superior:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_400_Frontera_Superior:
  # Frontera `u + 0,01`: el 20 % de 2.000,01 euros son 400,002 y el tope del contrato los deja en
  # 400,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.01
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_400_Muerde:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_400_Muerde:
  # El tope muerde: el 20 % de 2.000,10 euros serían 400,02 sin tope y el límite legal de 400 euros por
  # contrato deja la deducción en 400,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.10
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

## 6. Artículo 32.12 — tope total de 400 euros de la declaración

```catala
#[test]
declaration scope Test_W2LR10_3212_Contrato_Sin_Topes:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Contrato_Sin_Topes:
  # Caso base por debajo de todos los topes: el 10 % de 1.000,00 euros son 100,00 y no hay acotación
  # que muerda.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $1,000.00
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Tope_Total_Dos_Contratos:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Tope_Total_Dos_Contratos:
  # Manual de Renta 2025: «la deducción total aplicada no podrá exceder de 400 euros, tanto en
  # tributación individual como en la conjunta». Dos contratos de 2.000,00 euros en municipios del
  # anexo I dan 400,00 + 400,00 = 800,00 y la suma se acota en 400,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     };
     LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Caso_Mixto_Del_Manual:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Caso_Mixto_Del_Manual:
  # Caso mixto del Manual de Renta 2025: cada contrato lleva su propio límite —300 euros el de un
  # municipio general (10 % de 3.000,00 = 300,00) y 400 el de un municipio del anexo I (20 % de
  # 2.000,00 = 400,00)— y la deducción total se acota en 400,00.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $3,000.00
       -- housing_in_small_municipality: false
     };
     LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

## 7. Artículo 32.12 — prorrateo del párrafo final

```catala
#[test]
declaration scope Test_W2LR10_3212_Prorrateo_Dos_Declarantes:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Prorrateo_Dos_Declarantes:
  # «Cuando dos contribuyentes tengan derecho a la aplicación de la deducción, el importe total, sin
  # exceder del límite establecido por contrato de arrendamiento, se prorrateará por partes iguales»:
  # 400,00 ÷ 2 = 200,00 euros en la declaración de cada uno.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.young_home_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Prorrateo_Tres_Declarantes:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Prorrateo_Tres_Declarantes:
  # Tres contribuyentes con derecho: 400,00 ÷ 3 = 133,3333… y el redondeo único al céntimo deja
  # 133,33 euros en cada declaración.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.young_home_rent_deduction = $133.33
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Divisor_Cero:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Divisor_Cero:
  # Clase `zero_divisor`: cero declarantes con derecho está fuera de la precondición «>= 1» de la
  # spec congelada. El divisor se acota a 1 antes de dividir y el tope de 400,00 euros recae entero
  # sobre el contribuyente (ADR 003 §3.e.2 y §4.4).
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Divisor_Negativo:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Divisor_Negativo:
  # Un número negativo de declarantes tampoco puede llegar al denominador: se acota a 1 y la fracción
  # del reparto se queda en 1 (ADR 003 §3.e.2 y §4.4), con la deducción en 400,00 euros.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.young_home_rent_deduction = $400.00
```

## 8. Artículo 32.12 — lista vacía, cantidades negativas y frontera inferior de la base

```catala
#[test]
declaration scope Test_W2LR10_3212_Lista_Vacia:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin contratos de arrendamiento no hay cantidades satisfechas ni
  # deducción; la suma de la lista vacía es cero y la salida `$0.00`.
  definition result.rental_contracts equals []
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Cantidad_Negativa:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Cantidad_Negativa:
  # Clase `negative_money`: una renta negativa es un dato fuera de dominio y no puede producir una
  # deducción negativa; el importe del contrato se acota en `0,00` y la salida en `$0.00`
  # (ADR 003 §4.1).
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: -$500.00
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Negativa_No_Resta:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Negativa_No_Resta:
  # La renta negativa de un contrato no resta de la de otro: se acota en cero y la deducción es el
  # 10 % de los 1.000,00 euros del contrato válido, 100,00 euros (ADR 003 §4.1).
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: -$500.00
       -- housing_in_small_municipality: false
     };
     LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $1,000.00
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Cantidad_De_Un_Centimo:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Cantidad_De_Un_Centimo:
  # Segundo punto de la base del art. 32.12: un céntimo de alquiler da 0,001 euros de deducción, que
  # no llega al céntimo y se redondea a `$0.00` en la conversión única (ADR 003 §3.d.1).
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $0.01
       -- housing_in_small_municipality: false
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

## 9. Artículo 32.12 — requisitos de los apartados 1.º a 5.º

```catala
#[test]
declaration scope Test_W2LR10_3212_Incompatible_Con_Inversion:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Incompatible_Con_Inversion:
  # Art. 32.12.4.º: «Que el contribuyente no tenga derecho durante el mismo periodo impositivo a
  # deducción alguna por inversión en vivienda habitual». Con el llamador declarando que sí tiene
  # derecho, la deducción por arrendamiento es `$0.00`.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals true
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Limite_De_Renta_No_Cumplido:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Limite_De_Renta_No_Cumplido:
  # Art. 32.12.5.º: el límite de base liquidable de la letra común (W2-LR-03) entra ya resuelto; con el
  # límite incumplido no hay deducción.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR10_3212_Edad_36:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Edad_36:
  # Art. 32.12.1.º: «Que el contribuyente no haya cumplido los 36 años de edad a la fecha de devengo
  # del impuesto». Nacido el 31 de diciembre de 1990, cumple los 36 el día del devengo y la deducción
  # es `$0.00`; con 35 años cumplidos el mismo día del devengo (el 31 de diciembre de 1991) sí deduce.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00

#[test]
declaration scope Test_W2LR10_3212_Edad_35:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_3212_Edad_35:
  # El mismo caso con el aniversario sin cumplir: nacido el 1 de enero de 1991, 35 años cumplidos a
  # 31 de diciembre de 2026, deduce el 20 % de 2.000,00 = 400,00 euros.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

## 10. Clase `boundary_dates`

```catala
#[test]
declaration scope Test_W2LR10_Nacido_El_29_De_Febrero:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_Nacido_El_29_De_Febrero:
  # Nacido el 29 de febrero de 1992 y devengo el 31 de diciembre de 2026: en un año no bisiesto el
  # aniversario es el 28 de febrero (ADR 001 y `Fiscal_types.CompletedAge`), de modo que la edad
  # cumplida es 34 y deduce el 20 % de 2.000,00 = 400,00 euros.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00

#[test]
declaration scope Test_W2LR10_Nacido_El_29_De_Febrero_Devengo_Bisiesto:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_Nacido_El_29_De_Febrero_Devengo_Bisiesto:
  # Nacido el 29 de febrero de 1992 y devengo el 29 de febrero de 2028: el aniversario cae en su día y
  # la edad cumplida es exactamente 36, así que ya no es «menor de 36 años» y la deducción es `$0.00`.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $0.00

#[test]
declaration scope Test_W2LR10_Nacido_En_Fin_De_Mes:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeRentDeduction

scope Test_W2LR10_Nacido_En_Fin_De_Mes:
  # Nacido el 31 de enero de 1991 y devengo el 31 de diciembre de 2026: cumple 35 años el 31 de enero,
  # dentro del requisito del art. 32.12.1.º, y deduce el 20 % de 2.000,00 = 400,00 euros.
  definition result.rental_contracts equals
    [LaRioja_young_home_deductions.LaRiojaRentalContract {
       -- non_subsidised_rent_paid: $2,000.00
       -- housing_in_small_municipality: true
     }]
  definition result.taxpayer_birth_date equals |1991-01-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.home_investment_deduction_applies equals false
  definition result.income_limit_met equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.young_home_rent_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2LR10_3211_Nacido_En_Fin_De_Mes:
  output result scope LaRioja_young_home_deductions.LaRiojaYoungHomeInvestmentDeduction

scope Test_W2LR10_3211_Nacido_En_Fin_De_Mes:
  # El mismo cómputo en el art. 32.11: nacido el 30 de junio de 1991 y devengo el 31 de diciembre de
  # 2026, 35 años cumplidos, deduce el 15 % de 2.000,00 = 300,00 euros.
  definition result.amounts_satisfied equals $2,000.00
  definition result.taxpayer_birth_date equals |1991-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.transitional_home_deduction_applies equals false
  definition result.income_limit_met equals true
  assertion result.young_home_investment_deduction = $300.00
```
