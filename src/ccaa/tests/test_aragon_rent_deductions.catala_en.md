> Using Aragon_rent_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AR-09. Deducciones por arrendamiento de vivienda habitual tras dación en pago y por arrendamiento de vivienda social

Los tres umbrales del ticket se prueban en sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`):

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$15,000.00` | art. 110-12.1.a), límite individual | suma de las bases imponibles general y del ahorro, declaración individual | 480,00 € en 14.999,99 € y en 15.000,00 €; `$0.00` en 15.000,01 € |
| `$25,000.00` | art. 110-12.1.a), límite conjunto | idem, declaración conjunta | 480,00 € en 24.999,99 € y en 25.000,00 €; `$0.00` en 25.000,01 € |
| `$4,800.00` | art. 110-12.1, base máxima | cantidades satisfechas por el arrendamiento | 479,999 € redondea a 480,00 € con 4.799,99 €; 480,00 € con 4.800,00 €; 480,00 € con 4.800,01 €, y el tope se ve en 10.000,00 € (480,00 y no 1.000,00) |

Las dos bases de las deducciones se prueban además en `$0` y en `$0.01`: el 10 % de un céntimo no
llega al céntimo de deducción y la salida del art. 110-12 queda en `$0.00`; la parte de base de un
céntimo en el art. 110-13 tampoco.

Las dos clases de entrada del ticket se cubren así:

- `negative_money`: una cantidad satisfecha negativa por el arrendamiento es un dato fuera de dominio
  del llamador y la deducción del art. 110-12 se acota en `$0` (ADR 003 §4.1, regla de las
  deducciones en cuota); una base imponible general negativa —supuesto legal de los arts. 48.a y
  50.3 LIRPF— se conserva con su signo y el límite de la letra a) se cumple igual. En el art. 110-13
  se prueban las tres: base liquidable general negativa, base liquidable de los arrendamientos
  negativa y cuota íntegra autonómica negativa.
- `zero_divisor`: base liquidable general `$0.00`, que es el divisor del reparto del art. 110-13.2, y
  base liquidable general negativa. En los dos casos la proporción no existe, la parte de base es
  nula y el módulo no divide (ADR 003 §3.e.4 y ADR 006 §2).

Los importes esperados están calculados a mano desde los arts. 110-12 y 110-13 del Texto Refundido
aragonés con una sola conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1): art. 110-12,
`10 % × min(cantidades; 4.800)` si la suma de las bases no supera 15.000 (individual) o 25.000
(conjunta), y `$0` en otro caso; art. 110-13,
`30 % × cuota íntegra autonómica de la base general × (base de los arrendamientos ÷ base liquidable
general)`, con la proporción acotada en `[0, 1]` (ADR 006 §2).

## 1. Artículo 110-12 — límite de la letra a), declaración individual

```catala
#[test]
declaration scope Test_W2AR09_11012_Limite_Individual_Frontera_Inferior:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 14.999,99 euros de suma de las bases, con 6.000,00
  # euros de alquiler acotados en la base máxima de 4.800,00 -> 480,00 euros.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $14,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Limite_Individual_En_El_Umbral:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Limite_Individual_En_El_Umbral:
  # Frontera `u` del límite individual: «no sea superior a la cuantía de 15.000 euros» es `<=`
  # (ADR 003 §1.1), así que los 15.000,00 euros exactos dan derecho a la deducción: 480,00 euros.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Limite_Individual_Frontera_Superior:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01` del límite individual: 15.000,01 euros de suma de las bases retira el
  # derecho, aunque el alquiler esté por debajo de la base máxima.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $15,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11012_Suma_De_Las_Dos_Bases_En_El_Umbral:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Suma_De_Las_Dos_Bases_En_El_Umbral:
  # Art. 110-12.1.a): el límite se compara con «la suma de la base imponible general y de la base
  # imponible del ahorro», no con una sola de ellas. 10.000,00 + 5.000,00 = 15.000,00 exactos dan
  # derecho a 480,00 euros; el ahorro por separado (5.000,00) no diría nada.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Suma_De_Las_Dos_Bases_Sobre_El_Umbral:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Suma_De_Las_Dos_Bases_Sobre_El_Umbral:
  # La misma suma un céntimo por encima del límite individual (10.000,00 + 5.000,01 = 15.000,01)
  # retira la deducción: el límite es de la suma y no de la base general.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00
```

## 2. Artículo 110-12 — límite de la letra a), declaración conjunta

```catala
#[test]
declaration scope Test_W2AR09_11012_Limite_Conjunto_Frontera_Inferior:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 24.999,99 euros dan derecho a 480,00 euros, y la misma
  # suma en declaración individual no lo daría: la modalidad es la que fija el umbral.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Limite_Conjunto_En_El_Umbral:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite conjunto: los 25.000,00 euros exactos de «25.000 euros en el supuesto de
  # declaración conjunta» dan derecho a la deducción (ADR 003 §1.1).
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Limite_Conjunto_Frontera_Superior:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: 25.000,01 euros retiran la deducción en conjunta.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11012_Limite_Individual_Agotado_En_Conjunta:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Limite_Individual_Agotado_En_Conjunta:
  # La misma suma (20.000,00) supera el límite individual y no el conjunto: 480,00 euros en
  # declaración conjunta.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals $15,000.01
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

## 3. Artículo 110-12 — base máxima de 4.800 euros

```catala
#[test]
declaration scope Test_W2AR09_11012_Base_Maxima_Frontera_Inferior:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Base_Maxima_Frontera_Inferior:
  # Frontera `u - 0,01` de la base máxima: 4.799,99 × 10 % = 479,999, que redondea a 480,00 euros.
  definition result.rent_paid_after_dacion_en_pago equals $4,799.99
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Base_Maxima_En_El_Umbral:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Base_Maxima_En_El_Umbral:
  # Frontera `u` de la base máxima: 4.800,00 × 10 % = 480,00 euros exactos.
  definition result.rent_paid_after_dacion_en_pago equals $4,800.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Base_Maxima_Frontera_Superior:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Base_Maxima_Frontera_Superior:
  # Frontera `u + 0,01` de la base máxima: 4.800,01 euros se acotan en 4.800,00 y la deducción sigue
  # siendo 480,00 euros.
  definition result.rent_paid_after_dacion_en_pago equals $4,800.01
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00

#[test]
declaration scope Test_W2AR09_11012_Base_Maxima_Absorbe_El_Producto:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Base_Maxima_Absorbe_El_Producto:
  # El tope se ve lejos del umbral: con 10.000,00 euros de alquiler la deducción es 480,00 euros y no
  # 1.000,00. La base máxima acota la base, no el importe deducible (nota 3 del módulo).
  definition result.rent_paid_after_dacion_en_pago equals $10,000.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

## 4. Artículo 110-12 — base en `$0`, en un céntimo, negativa y base imponible negativa

```catala
#[test]
declaration scope Test_W2AR09_11012_Base_Cero:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Base_Cero:
  # Base `$0`: el 10 % de cero es cero y el límite de renta se cumple.
  definition result.rent_paid_after_dacion_en_pago equals $0.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11012_Base_Un_Centimo:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Base_Un_Centimo:
  # Base `$0.01`: 0,001 euros de deducción no llegan al céntimo y la salida queda en `$0.00`.
  definition result.rent_paid_after_dacion_en_pago equals $0.01
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11012_Cantidad_Satisfecha_Negativa:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Cantidad_Satisfecha_Negativa:
  # `negative_money`: una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la
  # deducción se acota en `$0` (ADR 003 §4.1, regla de las deducciones en cuota): el 10 % de
  # -1.200,00 no puede restar cuota.
  definition result.rent_paid_after_dacion_en_pago equals -$1,200.00
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11012_Base_Imponible_General_Negativa:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_Base_Imponible_General_Negativa:
  # `negative_money`: la base imponible general negativa (arts. 48.a y 50.3 LIRPF) se conserva con su
  # signo, la suma de las bases baja y el límite de la letra a) se cumple: 480,00 euros.
  definition result.rent_paid_after_dacion_en_pago equals $6,000.00
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.dacion_en_pago_rent_deduction = $480.00
```

## 5. Artículo 110-13 — reparto proporcional de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2AR09_11013_Caso_De_Control_ADR_006:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Caso_De_Control_ADR_006:
  # Caso de control del ADR 006 §2: proporción = 15.000,00 ÷ 45.000,00 = 0,3333…; base de la
  # deducción = 5.377,13 × 0,3333… = 1.792,376667; deducción = 30 % × 1.792,376667 = 537,713, que
  # redondea a 537,71 euros con el único redondeo final.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $537.71

#[test]
declaration scope Test_W2AR09_11013_Reparto_Un_Tercio:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Reparto_Un_Tercio:
  # Reparto exacto de un tercio sin fracción de céntimo: 3.000,00 × (10.000,00 ÷ 30.000,00) =
  # 1.000,00, y el 30 % son 300,00 euros.
  definition result.regional_general_gross_tax equals $3,000.00
  definition result.general_taxable_base equals $30,000.00
  definition result.rental_general_taxable_base equals $10,000.00
  assertion result.social_housing_rent_deduction = $300.00

#[test]
declaration scope Test_W2AR09_11013_Toda_La_Base_Son_Arrendamientos:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Toda_La_Base_Son_Arrendamientos:
  # Proporción igual a uno: 2.000,00 × 1 × 30 % = 600,00 euros.
  definition result.regional_general_gross_tax equals $2,000.00
  definition result.general_taxable_base equals $20,000.00
  definition result.rental_general_taxable_base equals $20,000.00
  assertion result.social_housing_rent_deduction = $600.00

#[test]
declaration scope Test_W2AR09_11013_Proporcion_Acotada_En_Uno:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Proporcion_Acotada_En_Uno:
  # Una parte de base mayor que la base liquidable general (dato fuera de dominio) se acota en 1
  # (ADR 003 §3.e.2): 2.000,00 × 30 % = 600,00 euros, no 900,00.
  definition result.regional_general_gross_tax equals $2,000.00
  definition result.general_taxable_base equals $20,000.00
  definition result.rental_general_taxable_base equals $30,000.00
  assertion result.social_housing_rent_deduction = $600.00
```

## 6. Artículo 110-13 — divisor cero, bases negativas, cuota negativa y `$0`

```catala
#[test]
declaration scope Test_W2AR09_11013_Base_Liquidable_General_Cero:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Base_Liquidable_General_Cero:
  # `zero_divisor`: base liquidable general `$0.00`, que es el divisor del reparto. La proporción no
  # existe, la parte de base es nula y el módulo no divide (ADR 003 §3.e.4; ADR 006 §2).
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $0.00
  definition result.rental_general_taxable_base equals $0.00
  assertion result.social_housing_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11013_Base_Cero_Con_Arrendamientos:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Base_Cero_Con_Arrendamientos:
  # `zero_divisor`: sin base liquidable general no hay cuota a la que atribuir los arrendamientos,
  # aunque la parte de base que aporta el llamador sea positiva: `$0.00` y ninguna división.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $0.00
  definition result.rental_general_taxable_base equals $15,000.00
  assertion result.social_housing_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11013_Base_Liquidable_General_Negativa:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Base_Liquidable_General_Negativa:
  # `zero_divisor` y `negative_money`: una base liquidable general negativa (arts. 48.a y 50.3
  # LIRPF) se conserva con su signo y tampoco crea parte de cuota: `$0.00`.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals -$10,000.00
  definition result.rental_general_taxable_base equals $0.00
  assertion result.social_housing_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11013_Arrendamientos_Negativos:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Arrendamientos_Negativos:
  # `negative_money`: una parte de base negativa del llamador se acota en `0.0` (ADR 003 §3.e.2) y
  # la deducción queda en `$0.00`, no en un importe que reste cuota.
  definition result.regional_general_gross_tax equals $2,000.00
  definition result.general_taxable_base equals $20,000.00
  definition result.rental_general_taxable_base equals -$5,000.00
  assertion result.social_housing_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11013_Cuota_Negativa:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Cuota_Negativa:
  # `negative_money`: una cuota íntegra autonómica negativa del llamador no puede producir una
  # deducción negativa (ADR 003 §4.1): suelo en `$0.00`.
  definition result.regional_general_gross_tax equals -$1,000.00
  definition result.general_taxable_base equals $20,000.00
  definition result.rental_general_taxable_base equals $20,000.00
  assertion result.social_housing_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11013_Cuota_Cero:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Cuota_Cero:
  # Cuota íntegra autonómica `$0`: el 30 % de cero es cero.
  definition result.regional_general_gross_tax equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.rental_general_taxable_base equals $20,000.00
  assertion result.social_housing_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11013_Cuota_Un_Centimo:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Cuota_Un_Centimo:
  # Cuota de `$0.01` con toda la base en arrendamientos: 0,003 euros de deducción, que quedan en
  # `$0.00`.
  definition result.regional_general_gross_tax equals $0.01
  definition result.general_taxable_base equals $20,000.00
  definition result.rental_general_taxable_base equals $20,000.00
  assertion result.social_housing_rent_deduction = $0.00

#[test]
declaration scope Test_W2AR09_11013_Arrendamientos_Un_Centimo:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_Arrendamientos_Un_Centimo:
  # Una parte de base de `$0.01` sobre 45.000,00 de base liquidable general da una proporción de
  # 0,0000002… y una deducción que no llega al céntimo: `$0.00`.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $0.01
  assertion result.social_housing_rent_deduction = $0.00
```

## 7. Las salidas no son negativas ni superan la cuota íntegra

```catala
#[test]
declaration scope Test_W2AR09_11013_La_Deduccion_No_Vence_La_Cuota:
  output result scope Aragon_rent_deductions.AragonSocialHousingRentDeduction

scope Test_W2AR09_11013_La_Deduccion_No_Vence_La_Cuota:
  # El 30 por 100 de la parte de cuota nunca supera la cuota íntegra autonómica de la base general:
  # 5.377,13 × 1 × 30 % = 1.613,139, que redondea a 1.613,14 euros.
  definition result.regional_general_gross_tax equals $5,377.13
  definition result.general_taxable_base equals $45,000.00
  definition result.rental_general_taxable_base equals $45,000.00
  assertion result.social_housing_rent_deduction = $1,613.14

#[test]
declaration scope Test_W2AR09_11012_La_Deduccion_Maxima_Es_El_Diez_Por_Ciento_Del_Tope:
  output result scope Aragon_rent_deductions.AragonDacionEnPagoRentDeduction

scope Test_W2AR09_11012_La_Deduccion_Maxima_Es_El_Diez_Por_Ciento_Del_Tope:
  # Comprobación de cierre del art. 110-12.1: con las bases justo en el límite conjunto (25.000,00)
  # y un alquiler muy por encima del tope, la deducción es el 10 % de 4.800,00 = 480,00 euros.
  definition result.rent_paid_after_dacion_en_pago equals $24,000.00
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.dacion_en_pago_rent_deduction = $480.00
```
