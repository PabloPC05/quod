> Using CastileAndLeon_young_tenant_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CL-10. Deducción por el arrendamiento de la vivienda habitual por jóvenes

Los umbrales del ticket se prueban en sus tres puntos de frontera. Los de dinero, en `u - 0,01`, `u`
y `u + 0,01`; los de población, distancia y edad, que la spec congelada recibe como `integer`, en
`u - 1`, `u` y `u + 1`, que es la vecindad representable en ese dominio:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `3.000` habitantes | art. 7.5, medio rural a menos de 30 km | población de un municipio a 20 km de la capital | 25 % con 2.999 y 3.000 habitantes; 20 % con 3.001 |
| `10.000` habitantes | art. 7.5, medio rural a 30 km o más | población de un municipio a 45 km de la capital | 25 % con 9.999 y 10.000 habitantes; 20 % con 10.001 |
| `30` kilómetros | art. 7.5, «si dista menos de 30 kilómetros» | distancia a la capital con la población del otro escalón | 25 % con 29 km; 20 % con 30 y con 31 km |
| `$18,900.00` | art. 10.1, tributación individual | base general + ahorro − mínimo personal y familiar | 459,00 € en 18.899,99 € y en 18.900,00 €; `$0` en 18.900,01 € |
| `$31,500.00` | art. 10.1, tributación conjunta | idem, declaración conjunta | 459,00 € en 31.499,99 € y en 31.500,00 €; `$0` en 31.500,01 € |
| `36` años | art. 7.4, «menores de 36 años» | edad cumplida a la fecha de devengo | 459,00 € con 35 años; `$0` con 36 |
| `20 %` | art. 7.4 | cantidades satisfechas de un municipio no rural | 400,00 € con 2.000,00 € y 459,00 € desde 2.295,00 € |
| `25 %` | art. 7.5 | cantidades satisfechas de un municipio rural | 500,00 € con 2.000,00 € y 612,00 € desde 2.448,00 € |

Los dos importes fijos del texto llevan su propia frontera: el límite de `$459.00` se ve en 2.294,99 €
(458,998 → 459,00), 2.295,00 € (459,00) y 2.295,01 € (459,00, ya acotado), y el de `$612.00` en
2.447,99 € (611,9975 → 612,00), 2.448,00 € y 2.448,01 € (612,00 en los dos). El mínimo de `$0` del
párrafo segundo del art. 7.5 se prueba en `$0` y en `$0.01`: con 100,00 € de renta y 100,00 € de
ayudas la deducción es `$0.00`, y con 100,01 € de renta y 100,00 € de ayudas queda en `$0.01`, muy por
debajo del 20 % de la renta.

Las tres clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa por el arrendamiento es un dato fuera de dominio
  del llamador y el importe del contrato se acota en `0.0` (ADR 003 §4.1); una base imponible general
  negativa —supuesto legal de los arts. 48.a y 50.3 LIRPF— se conserva con su signo, baja la base
  imponible total y el límite de renta se cumple igual; unas ayudas negativas no pueden aumentar la
  deducción más allá del tope del apartado.
- `empty_and_singleton_list`: la lista de contratos vacía devuelve `$0.00`, y la de un solo contrato es
  el caso base de todos los demás tests.
- `boundary_dates`: nacimiento el 29 de febrero de un año bisiesto —con la fecha de devengo en un 29 de
  febrero y en un 31 de diciembre— y nacimiento el 31 de diciembre, que es el día del aniversario en la
  propia fecha de devengo.

Los importes esperados están calculados a mano desde los arts. 7.4, 7.5 y 10.1 del Texto Refundido
aprobado por Decreto Legislativo 1/2013, con una sola conversión a `money` por contrato (ADR 003
§3.c.1 y §3.d.1): `min(porcentaje × cantidades; 459 o 612)`, después `min(suma de contratos; 612)` y
después `min(resultado; rentas − ayudas)`, con suelo en `$0`, y `$0` si el contribuyente tiene 36 años
o más a la fecha de devengo o si la base imponible total menos el mínimo personal y familiar supera
18.900 euros en tributación individual o 31.500 en la conjunta.

## 1. Artículo 7.5 — umbral de 3.000 habitantes en un municipio a menos de 30 km

```catala
#[test]
declaration scope Test_W2CL10_Poblacion_3000_Frontera_Inferior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Poblacion_3000_Frontera_Inferior:
  # Frontera `u - 1` del escalón de 3.000 habitantes: 2.999 habitantes a 20 km de la capital están
  # en el medio rural del art. 7.5, así que el 25 % de 2.000,00 euros son 500,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 2999 -- distance_to_provincial_capital_km: 20 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00

#[test]
declaration scope Test_W2CL10_Poblacion_3000_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Poblacion_3000_En_El_Umbral:
  # Frontera `u` del escalón: «no exceda de 3.000 habitantes» es `<=` (ADR 003 §1.1), así que los
  # 3.000 habitantes exactos de un municipio a 20 km dan el 25 %: 500,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 3000 -- distance_to_provincial_capital_km: 20 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00

#[test]
declaration scope Test_W2CL10_Poblacion_3000_Frontera_Superior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Poblacion_3000_Frontera_Superior:
  # Frontera `u + 1`: 3.001 habitantes a 20 km de la capital se salen del escalón de 3.000 y, como
  # distan menos de 30 km, tampoco alcanzan el de 10.000: la vivienda no está en el medio rural y el
  # 20 % de 2.000,00 euros son 400,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 3001 -- distance_to_provincial_capital_km: 20 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00
```

## 2. Artículo 7.5 — umbral de 10.000 habitantes en un municipio a 30 km o más

```catala
#[test]
declaration scope Test_W2CL10_Poblacion_10000_Frontera_Inferior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Poblacion_10000_Frontera_Inferior:
  # Frontera `u - 1` del escalón de 10.000 habitantes: 9.999 habitantes a 45 km de la capital son
  # medio rural del art. 7.5, y el 25 % de 4.000,00 euros se acota en el tope de 612,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $4,000.00 -- municipality_population: 9999 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00

#[test]
declaration scope Test_W2CL10_Poblacion_10000_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Poblacion_10000_En_El_Umbral:
  # Frontera `u`: 10.000 habitantes exactos a 45 km siguen dentro del escalón general del art. 7.5
  # («no exceda de 10.000 habitantes, con carácter general»): 25 % de 4.000,00 = 1.000,00, acotado en
  # el límite de 612,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $4,000.00 -- municipality_population: 10000 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00

#[test]
declaration scope Test_W2CL10_Poblacion_10000_Frontera_Superior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Poblacion_10000_Frontera_Superior:
  # Frontera `u + 1`: 10.001 habitantes ya no son medio rural ni a 45 km, y la deducción vuelve al
  # 20 % del art. 7.4 con el límite de 459,00 euros: el 20 % de 4.000,00 son 800,00, acotados.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $4,000.00 -- municipality_population: 10001 -- distance_to_provincial_capital_km: 45 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

## 3. Artículo 7.5 — umbral de 30 kilómetros

```catala
#[test]
declaration scope Test_W2CL10_Distancia_29_Km_Con_2000_Habitantes:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Distancia_29_Km_Con_2000_Habitantes:
  # «Dista menos de 30 kilómetros» es `< 30` (ADR 003 §1.1): a 29 km rige el escalón de 3.000
  # habitantes, y 2.000 habitantes están dentro: 25 % de 2.000,00 = 500,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 2000 -- distance_to_provincial_capital_km: 29 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00

#[test]
declaration scope Test_W2CL10_Distancia_30_Km_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Distancia_30_Km_En_El_Umbral:
  # Frontera `u`: a 30 km exactos la condición «menos de 30 kilómetros» no se cumple y vuelve el
  # escalón general de 10.000 habitantes. Con 2.000 habitantes el municipio es medio rural igual, pero
  # con 5.000 habitantes —que no alcanzarían el escalón de 3.000— tampoco: la prueba fija el escalón
  # general con 5.000 habitantes a 30 km, que sí es medio rural.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 5000 -- distance_to_provincial_capital_km: 30 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00

#[test]
declaration scope Test_W2CL10_Distancia_29_Km_Con_5000_Habitantes:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Distancia_29_Km_Con_5000_Habitantes:
  # El otro lado de la frontera de los 30 km: los mismos 5.000 habitantes a 29 km se salen del
  # escalón de 3.000 y no alcanzan el de 10.000, así que la vivienda no es del medio rural y el
  # porcentaje es el 20 % del art. 7.4: 400,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 5000 -- distance_to_provincial_capital_km: 29 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00

#[test]
declaration scope Test_W2CL10_Distancia_31_Km_Con_5000_Habitantes:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Distancia_31_Km_Con_5000_Habitantes:
  # Frontera `u + 1` de la distancia: a 31 km el municipio vuelve al escalón general de 10.000
  # habitantes y 5.000 están dentro: 25 % de 2.000,00 = 500,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 5000 -- distance_to_provincial_capital_km: 31 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00
```

## 4. Artículo 10.1 — límite de renta en tributación individual (`$18,900.00`)

```catala
#[test]
declaration scope Test_W2CL10_Limite_Individual_Frontera_Inferior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 12.000,00 + 6.899,99 − 0,00 = 18.899,99 euros, por
  # debajo del umbral del art. 10.1. La deducción es el 20 % de 2.295,00 € = 459,00 €, el límite del
  # art. 7.4 exacto.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $6,899.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00

#[test]
declaration scope Test_W2CL10_Limite_Individual_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Individual_En_El_Umbral:
  # Frontera `u`: «supere la cuantía de 18.900 euros» es la causa de exclusión, así que la base
  # imponible total de 18.900,00 euros exactos —12.000,00 + 6.900,00− 0,00— conserva el derecho
  # (ADR 003 §1.1): 459,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $6,900.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00

#[test]
declaration scope Test_W2CL10_Limite_Individual_Frontera_Superior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01`: 18.900,01 euros de base imponible total superan el umbral y el art. 10.1
  # retira la deducción aunque el alquiler esté por debajo del límite del art. 7.4.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $6,900.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00

#[test]
declaration scope Test_W2CL10_Limite_Individual_Con_Minimo_Personal:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Individual_Con_Minimo_Personal:
  # Art. 10.1: el umbral se compara con la base imponible total «menos el mínimo personal y
  # familiar». Con 21.000,00 de base general, 3.000,00 de base del ahorro y 5.550,00 de mínimo la
  # diferencia son 18.450,00 euros, por debajo del límite: 459,00 euros. Sin restar el mínimo la
  # suma sería 24.000,00 y no habría deducción.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

## 5. Artículo 10.1 — límite de renta en tributación conjunta (`$31,500.00`)

```catala
#[test]
declaration scope Test_W2CL10_Limite_Conjunto_Frontera_Inferior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 20.000,00 + 11.499,99 = 31.499,99 euros dan derecho a
  # 459,00 euros en declaración conjunta, y la misma suma en individual no lo daría: la modalidad es
  # la que fija el umbral.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,499.99
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $459.00

#[test]
declaration scope Test_W2CL10_Limite_Conjunto_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Conjunto_En_El_Umbral:
  # Frontera `u`: 31.500,00 euros exactos en conjunta conservan el derecho: 459,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $459.00

#[test]
declaration scope Test_W2CL10_Limite_Conjunto_Frontera_Superior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01`: 31.500,01 euros en conjunta superan el umbral del art. 10.1 y la deducción
  # es cero.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $11,500.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $0.00
```

## 6. Artículo 7.4 — umbral de 36 años

```catala
#[test]
declaration scope Test_W2CL10_Edad_35_Anos:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Edad_35_Anos:
  # Frontera por debajo del umbral: 35 años cumplidos el 31 de diciembre de 2026 (nacido el 1 de
  # enero de 1991) es «menor de 36 años»: 20 % de 2.000,00 = 400,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00

#[test]
declaration scope Test_W2CL10_Edad_36_Anos_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Edad_36_Anos_En_El_Umbral:
  # Frontera `u`: el contribuyente que cumple 36 años el mismo día del devengo (nacido el 31 de
  # diciembre de 1990) ya no es «menor de 36 años» y la deducción es `$0`.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00

#[test]
declaration scope Test_W2CL10_Edad_36_Anos_Al_Dia_Siguiente:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Edad_36_Anos_Al_Dia_Siguiente:
  # El mismo nacido el 31 de diciembre de 1990 que en el test anterior, con la fecha de devengo un día
  # antes: el 30 de diciembre de 2026 aún no ha llegado su aniversario y la edad cumplida es 35, así
  # que sigue dentro del art. 7.4 y la deducción son 400,00 euros. El test fija que la frontera es el
  # aniversario y no el año natural.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $400.00
```

## 7. Artículo 7.4 — el 20 % y su límite de 459 euros

```catala
#[test]
declaration scope Test_W2CL10_Porcentaje_20_Por_Ciento:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Porcentaje_20_Por_Ciento:
  # Art. 7.4: «el 20 % de las cantidades satisfechas con un límite de 459 euros». Con 1.000,00 euros
  # satisfechos el importe está muy por debajo del límite y el porcentaje se ve entero: 200,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00

#[test]
declaration scope Test_W2CL10_Limite_459_Frontera_Inferior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_459_Frontera_Inferior:
  # Un céntimo por debajo del límite del art. 7.4: el 20 % de 2.294,99 euros son 458,998, que se
  # convierte a 459,00 euros en la única conversión a `money` del contrato (ADR 003 §3.d.1).
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,294.99 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00

#[test]
declaration scope Test_W2CL10_Limite_459_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_459_En_El_Umbral:
  # El 20 % de 2.295,00 euros son exactamente 459,00 euros: el límite y el porcentaje coinciden.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00

#[test]
declaration scope Test_W2CL10_Limite_459_Frontera_Superior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_459_Frontera_Superior:
  # Un céntimo por encima: el 20 % de 2.295,01 euros son 459,002, acotados en los 459,00 euros del
  # límite del art. 7.4.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.01 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

## 8. Artículo 7.5 — el 25 % y su límite de 612 euros

```catala
#[test]
declaration scope Test_W2CL10_Porcentaje_25_Por_Ciento:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Porcentaje_25_Por_Ciento:
  # Art. 7.5: «El porcentaje establecido en el apartado anterior será el 25 % con un límite de 612
  # euros». Con 1.000,00 euros en un municipio del medio rural: 250,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $250.00

#[test]
declaration scope Test_W2CL10_Limite_612_Frontera_Inferior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_612_Frontera_Inferior:
  # Un céntimo por debajo del límite del art. 7.5: el 25 % de 2.447,99 euros son 611,9975, que se
  # convierten a 612,00 euros de una sola vez.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,447.99 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00

#[test]
declaration scope Test_W2CL10_Limite_612_En_El_Umbral:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_612_En_El_Umbral:
  # El 25 % de 2.448,00 euros son exactamente los 612,00 euros del límite.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,448.00 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00

#[test]
declaration scope Test_W2CL10_Limite_612_Frontera_Superior:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_612_Frontera_Superior:
  # Un céntimo por encima: el 25 % de 2.448,01 euros se acota en los 612,00 euros del art. 7.5.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,448.01 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00
```

## 9. Artículo 7.5, párrafo segundo — diferencia entre rentas y ayudas

```catala
#[test]
declaration scope Test_W2CL10_Ayudas_Iguales_A_La_Renta:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Ayudas_Iguales_A_La_Renta:
  # El párrafo segundo del art. 7.5 acota el importe en «la diferencia entre las cantidades
  # efectivamente satisfechas … y el importe del total de las ayudas»: 100,00 − 100,00 = 0,00, así
  # que la deducción es `$0` aunque el 20 % del art. 7.4 serían 20,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $100.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $100.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00

#[test]
declaration scope Test_W2CL10_Ayudas_Un_Centimo_Menos_Que_La_Renta:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Ayudas_Un_Centimo_Menos_Que_La_Renta:
  # El otro lado del mínimo de `$0`: 100,01 − 100,00 = 0,01 euros de diferencia, que es menor que el
  # 20 % de la renta (20,00 euros) y por tanto es el importe deducible.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $100.01 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $100.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.01

#[test]
declaration scope Test_W2CL10_Ayudas_Superiores_A_La_Renta:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Ayudas_Superiores_A_La_Renta:
  # Con ayudas por encima de la renta la diferencia del párrafo segundo es negativa y la deducción no
  # puede serlo: se acota en `$0` (ADR 003 §4.1). 2.000,00 de renta y 2.500,00 de ayudas.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $2,500.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00

#[test]
declaration scope Test_W2CL10_Ayudas_Parciales_Acotan_La_Deduccion:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Ayudas_Parciales_Acotan_La_Deduccion:
  # El mínimo del párrafo segundo actúa por debajo del límite de 459 euros: 2.295,00 de renta y
  # 2.095,00 de ayudas dejan 200,00 euros de diferencia, que es menos que el 20 % (459,00).
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $2,095.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

## 10. El límite máximo conjunto de 612 euros cuando hay más de una vivienda

```catala
#[test]
declaration scope Test_W2CL10_Dos_Viviendas_Rurales_Limite_Conjunto:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Dos_Viviendas_Rurales_Limite_Conjunto:
  # Dos viviendas del medio rural, cada una con su 25 % acotado en 612,00 euros: 612,00 + 612,00 =
  # 1.224,00 se acotan en el límite máximo conjunto de 612,00 euros del Manual de Renta 2025.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $4,000.00 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 };
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $4,000.00 -- municipality_population: 1500 -- distance_to_provincial_capital_km: 40 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $612.00

#[test]
declaration scope Test_W2CL10_Dos_Viviendas_Suma_Por_Debajo_Del_Limite:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Dos_Viviendas_Suma_Por_Debajo_Del_Limite:
  # Dos viviendas del medio rural con alquileres pequeños: 25 % de 1.000,00 = 250,00 cada una, y la
  # suma de 500,00 euros está por debajo del tope conjunto de 612,00.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 };
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 1500 -- distance_to_provincial_capital_km: 40 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $500.00

#[test]
declaration scope Test_W2CL10_Dos_Viviendas_Cada_Una_Con_Su_Porcentaje:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Dos_Viviendas_Cada_Una_Con_Su_Porcentaje:
  # Cada vivienda lleva el porcentaje de su municipio: la del medio rural aporta el 25 % de 1.000,00
  # = 250,00 euros y la de un municipio de 20.000 habitantes el 20 % de 1.000,00 = 200,00; la suma,
  # 450,00 euros, está por debajo del tope conjunto.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 };
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $450.00
```

## 11. Clase `empty_and_singleton_list`

```catala
#[test]
declaration scope Test_W2CL10_Sin_Contratos:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Sin_Contratos:
  # Lista de contratos vacía: sin cantidades satisfechas no hay base de deducción y la salida es
  # `$0.00`. Los requisitos personales y de renta se cumplen, así que el cero viene de la lista.
  definition result.rent_contracts equals []
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00

#[test]
declaration scope Test_W2CL10_Un_Solo_Contrato:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Un_Solo_Contrato:
  # Lista de un solo contrato, el extremo inferior del recorrido: 20 % de 500,00 euros = 100,00.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $500.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $100.00
```

## 12. Clase `negative_money`

```catala
#[test]
declaration scope Test_W2CL10_Cantidad_Satisfecha_Negativa:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Cantidad_Satisfecha_Negativa:
  # Una cantidad satisfecha negativa es un dato fuera de dominio del llamador: el importe del
  # contrato se acota en `0.0` y la deducción es `$0` (ADR 003 §4.1), no una deducción negativa.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: -$1,000.00 -- municipality_population: 800 -- distance_to_provincial_capital_km: 60 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00

#[test]
declaration scope Test_W2CL10_Base_Imponible_General_Negativa:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Base_Imponible_General_Negativa:
  # Base imponible general negativa (arts. 48.a y 50.3 LIRPF): se conserva con su signo, baja la base
  # imponible total y el límite del art. 10.1 se cumple. La deducción no se ve afectada.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$4,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00

#[test]
declaration scope Test_W2CL10_Ayudas_Negativas_No_Amplian_La_Deduccion:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Ayudas_Negativas_No_Amplian_La_Deduccion:
  # Unas ayudas negativas son un dato fuera de dominio: la diferencia del párrafo segundo queda por
  # encima de la renta y el importe sigue acotado por el 20 % y el límite del art. 7.4, 459,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $4,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: -$500.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

## 13. Clase `boundary_dates`

```catala
#[test]
declaration scope Test_W2CL10_Nacido_El_29_De_Febrero:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Nacido_El_29_De_Febrero:
  # Nacido el 29 de febrero de 1992 y devengo el 31 de diciembre de 2026: en un año no bisiesto el
  # aniversario es el 28 de febrero, de modo que la edad cumplida es 34 y la deducción es el 20 % de
  # 1.000,00 = 200,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00

#[test]
declaration scope Test_W2CL10_Nacido_El_29_De_Febrero_Con_Devengo_En_29_De_Febrero:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Nacido_El_29_De_Febrero_Con_Devengo_En_29_De_Febrero:
  # Nacido el 29 de febrero de 1992 y devengo el 29 de febrero de 2028: el aniversario cae en su día
  # y la edad cumplida es exactamente 36, así que ya no es «menor de 36 años» y la deducción es `$0`.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2028-02-29|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00

#[test]
declaration scope Test_W2CL10_Nacido_En_Fin_De_Mes:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Nacido_En_Fin_De_Mes:
  # Nacido el 31 de enero de 1991 y devengo el 31 de diciembre de 2026: 35 años cumplidos el 31 de
  # enero, dentro del plazo del art. 7.4. 20 % de 1.000,00 = 200,00 euros.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $1,000.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1991-01-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $200.00
```

## 6. Artículo 10.1 — fronteras con la base imponible total en una sola casilla

```catala
#[test]
declaration scope Test_W2CL10_Limite_Individual_Frontera_Inferior_Una_Casilla:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Individual_Frontera_Inferior_Una_Casilla:
  # Frontera `u - 0,01` del límite individual con la base imponible total en una sola casilla:
  # $18,899.99 queda por debajo de los 18.900 euros del art. 10.1 y la deducción es el 20 % de
  # 2.295,00 euros, 459,00.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $459.00
```

```catala
#[test]
declaration scope Test_W2CL10_Limite_Individual_Frontera_Superior_Una_Casilla:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Individual_Frontera_Superior_Una_Casilla:
  # Frontera `u + 0,01` del límite individual con la base en una sola casilla: $18,900.01 supera el
  # umbral del art. 10.1 y retira la deducción.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.young_tenant_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CL10_Limite_Conjunto_Frontera_Inferior_Una_Casilla:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Conjunto_Frontera_Inferior_Una_Casilla:
  # Frontera `u - 0,01` del límite de la conjunta con la base en una sola casilla: $31,499.99 no
  # supera los 31.500 euros del art. 10.1 y la deducción es 459,00.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $459.00
```

```catala
#[test]
declaration scope Test_W2CL10_Limite_Conjunto_Frontera_Superior_Una_Casilla:
  output result scope CastileAndLeon_young_tenant_deductions.CastileAndLeonYoungTenantDeduction

scope Test_W2CL10_Limite_Conjunto_Frontera_Superior_Una_Casilla:
  # Frontera `u + 0,01` del límite de la conjunta con la base en una sola casilla: $31,500.01 supera
  # el umbral del art. 10.1 y la deducción es 0,00.
  definition result.rent_contracts equals [
              CastileAndLeon_young_tenant_deductions.CastileAndLeonRentContract { -- rent_amount_paid: $2,295.00 -- municipality_population: 20000 -- distance_to_provincial_capital_km: 50 -- public_housing_aid_received: $0.00 }]
  definition result.taxpayer_birth_date equals |1995-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.young_tenant_deduction = $0.00
```
