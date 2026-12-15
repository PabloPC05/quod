> Using Galicia_isd_home_and_family_business_reductions

# Tests (Coder) — W5-ISD-GA-02 Reducciones gallegas del 95 % por dinero donado para la primera vivienda habitual y del 99 % por empresa familiar

Los tres umbrales en dinero del ticket se prueban cada uno en `u - 0,01`, `u` y `u + 0,01`:

- **60.000,00 euros** del art. 8.Tres.b), el límite único de la donación y de las donaciones
  sucesivas a la misma donataria: 59.999,99, 60.000,00 y 60.000,01 euros, una vez con una sola
  donación y otra vez repartidos entre la donación que se liquida y las anteriores (29.999,99 /
  30.000,00 / 30.000,01 de donación sobre 30.000,00 ya donados), que es lo que hace que el límite
  sea «único».
- **30.000,00 euros** del art. 8.Tres.c), la base del IRPF del donatario menos su mínimo personal y
  familiar: 29.999,99, 30.000,00 y 30.000,01 euros.
- **0,00 euros** del suelo de las dos reducciones (ADR 003 §4.1), en `$0.00` y en `$0.01` sobre el
  dinero donado y sobre el valor de adquisición.

Los umbrales que no son importes se ejercitan en el punto donde cambian el resultado:

- **35 años** del art. 8.Tres.a) en 34, 35 y 36 años cumplidos, que es la frontera de
  `completed_age < 35` (ADR 002 y ADR 003 §1.1).
- **65 años** del art. 8.Cuatro.a) en 64, 65 y 66 años cumplidos, la frontera de
  `completed_age >= 65`.
- **6 meses** del art. 8.Tres.e) en el día anterior al vencimiento, el vencimiento mismo y el día
  siguiente, con una donación del 15 de enero; además con un 31 de agosto —que vence el último día
  de febrero— y con un 31 de agosto que vence un 29 de febrero bisiesto (ADR 003 §2.1 y §2.2).
- **95 %** y **99 %** de los dos apartados: se fijan con importes que no son múltiplos de un euro
  (1.234,56 euros dan 1.172,832 y 1.222,2144) y con el céntimo mínimo (0,05 y 0,01 euros), de modo
  que el único redondeo de cada magnitud queda a la vista.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con un dinero donado y un
valor de adquisición de -1.000,00 euros, que la reducción acota en `$0` porque es una minoración y
nunca negativa (ADR 003 §4.1); `boundary_dates`, con las fechas de fin de mes del 31 de agosto y del
29 de febrero bisiesto, que es donde `Date.add_round_down` recorta el vencimiento.

Los importes esperados están calculados a mano desde los apartados Tres y Cuatro del art. 8 del
Decreto Legislativo 1/2011, sin ejecutar el módulo. Cada reducción es un producto único sobre
`money` y se convierte a céntimos una sola vez (ADR 003 §3.d y ADR 012 §11.1).

## Artículo 8.Tres — 95 % del dinero donado para la primera vivienda habitual

### El suelo de la reducción y el céntimo

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Dinero_Cero:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Dinero_Cero:
  # $0,00 x 95 % = $0,00. Con todos los requisitos de las letras a) a e) cumplidos la reducción
  # procede, pero no hay importe que reducir.
  definition result.donation_amount equals $0.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Dinero_Un_Centimo:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Dinero_Un_Centimo:
  # $0,01 x 95 % = $0,0095, que redondea a $0,01 con el único redondeo de la magnitud legal.
  definition result.donation_amount equals $0.01
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Dinero_Negativo:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Dinero_Negativo:
  # Clase `negative_money`: un dinero donado de -1.000,00 euros es un dato fuera de dominio del
  # llamador y la reducción es una minoración, así que se acota en $0 (ADR 003 §4.1).
  definition result.donation_amount equals -$1,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction = $0.00
```

### El límite único de 60.000 euros del art. 8.Tres.b)

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Limite_Sesenta_Mil_Menos:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Limite_Sesenta_Mil_Menos:
  # 59.999,99 euros no sobrepasan el límite: 59.999,99 x 95 % = 56.999,9905, que redondea a
  # $56.999,99.
  definition result.donation_amount equals $59,999.99
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $56,999.99
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Limite_Sesenta_Mil_U:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Limite_Sesenta_Mil_U:
  # 60.000,00 euros exactos: «no podrá sobrepasar» es `<=` (ADR 003 §1.1), así que la reducción
  # procede y son el 95 % de 60.000,00 = $57.000,00.
  definition result.donation_amount equals $60,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $57,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Limite_Sesenta_Mil_Mas:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Limite_Sesenta_Mil_Mas:
  # 60.000,01 euros sobrepasan el límite: «no habrá derecho a reducción alguna», sin prorrateo.
  definition result.donation_amount equals $60,000.01
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Sucesivas_Sesenta_Mil_Menos:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Sucesivas_Sesenta_Mil_Menos:
  # El límite es único y se aplica a la suma: 30.000,00 ya donados más 29.999,99 de la donación que
  # se liquida son 59.999,99, por debajo del límite. La reducción se calcula solo sobre la donación
  # que se liquida: 29.999,99 x 95 % = 28.499,9905, que redondea a $28.499,99.
  definition result.donation_amount equals $29,999.99
  definition result.previous_donations_to_same_donee_amount equals $30,000.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $28,499.99
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Sucesivas_Sesenta_Mil_U:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Sucesivas_Sesenta_Mil_U:
  # 30.000,00 ya donados más 30.000,00 de la donación que se liquida son 60.000,00 exactos: el
  # límite se cumple y la reducción de esta donación es 30.000,00 x 95 % = $28.500,00.
  definition result.donation_amount equals $30,000.00
  definition result.previous_donations_to_same_donee_amount equals $30,000.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $28,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Sucesivas_Sesenta_Mil_Mas:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Sucesivas_Sesenta_Mil_Mas:
  # 30.000,00 ya donados más 30.000,01 de la donación que se liquida son 60.000,01: el límite se
  # sobrepasa y no hay reducción alguna, ni siquiera por la parte que cabría.
  definition result.donation_amount equals $30,000.01
  definition result.previous_donations_to_same_donee_amount equals $30,000.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### El límite de 30.000 euros de la base del IRPF del donatario, art. 8.Tres.c)

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Base_Irpf_Treinta_Mil_Menos:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Base_Irpf_Treinta_Mil_Menos:
  # 29.999,99 euros no son «superior[es] a 30.000 euros»: la reducción procede y son el 95 % de
  # 10.000,00 = $9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $29,999.99
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Base_Irpf_Treinta_Mil_U:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Base_Irpf_Treinta_Mil_U:
  # 30.000,00 euros exactos: «no podrá ser superior a» es `<=` (ADR 003 §1.1) y la reducción sigue
  # procediendo.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $30,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Base_Irpf_Treinta_Mil_Mas:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Base_Irpf_Treinta_Mil_Mas:
  # 30.000,01 euros son superiores al límite de la letra c) y la reducción no procede.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $30,000.01
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### La letra a): los 35 años y la rama de violencia de género

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Edad_Treinta_Y_Cinco_Menos:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Edad_Treinta_Y_Cinco_Menos:
  # 34 años cumplidos son «menor de 35 años» con la primera vivienda habitual: 10.000,00 x 95 % =
  # $9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 34
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Edad_Treinta_Y_Cinco_U:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Edad_Treinta_Y_Cinco_U:
  # 35 años cumplidos ya no son «menor de 35 años» y, sin la rama de violencia de género, no hay
  # reducción aunque sea la primera vivienda habitual.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 35
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Edad_Treinta_Y_Cinco_Mas:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Edad_Treinta_Y_Cinco_Mas:
  # 36 años cumplidos tampoco cumplen la letra a) por la vía de la edad.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 36
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Violencia_Sin_Otra_Vivienda:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Violencia_Sin_Otra_Vivienda:
  # La segunda rama de la letra a) —mujer víctima de violencia de género que no es titular de otra
  # vivienda— no exige ser menor de 35 años ni que sea la primera vivienda: con 40 años y sin ser
  # primera vivienda, la reducción procede. 20.000,00 x 95 % = $19.000,00.
  definition result.donation_amount equals $20,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 40
  definition result.donee_is_gender_violence_victim equals true
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $19,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Violencia_Con_Otra_Vivienda:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Violencia_Con_Otra_Vivienda:
  # «En el segundo, no debe ser titular de otra vivienda»: siendo víctima pero titular de otra
  # vivienda, la segunda rama no se cumple, y la primera tampoco porque ya tiene 40 años.
  definition result.donation_amount equals $20,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 40
  definition result.donee_is_gender_violence_victim equals true
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals true
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Sin_Primera_Vivienda:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Sin_Primera_Vivienda:
  # «En el primer caso debe tratarse de la adquisición de su primera vivienda habitual»: con 30 años
  # pero sin ser primera vivienda, ni esa rama ni la de violencia de género se cumplen.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals false
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### Las letras d) y e): escritura pública, declaración simultánea y vivienda en Galicia

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Sin_Escritura_Publica:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Sin_Escritura_Publica:
  # Letra d): sin escritura pública que exprese la voluntad de que el dinero se destine a la
  # vivienda habitual no hay reducción.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals false
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Declaracion_No_Simultanea:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Declaracion_No_Simultanea:
  # Letra d), último inciso: «Esta declaración de voluntad habrá de ser simultánea a la donación».
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals false
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Vivienda_Fuera_De_Galicia:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Vivienda_Fuera_De_Galicia:
  # Letra e): «deberá adquirir una vivienda ubicada en Galicia». Fuera de Galicia no hay reducción.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals false
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### El plazo de seis meses del art. 8.Tres.e)

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Plazo_Seis_Meses_Menos:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Plazo_Seis_Meses_Menos:
  # Donación del 15 de enero de 2026: el plazo vence el 15 de julio de 2026. Una compra del 14 de
  # julio está dentro y la reducción procede: 10.000,00 x 95 % = $9.500,00.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-07-14|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Plazo_Seis_Meses_U:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Plazo_Seis_Meses_U:
  # El 15 de julio de 2026 es el último día del plazo y entra en la ventana «inicio excluido, final
  # incluido» del ADR 003 §2.1.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-07-15|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Plazo_Seis_Meses_Mas:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Plazo_Seis_Meses_Mas:
  # Una compra del 16 de julio de 2026 ya está fuera del plazo de seis meses.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-07-16|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Compra_El_Mismo_Dia:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Compra_El_Mismo_Dia:
  # La ventana del ADR 003 §2.1 excluye el día inicial, así que la compra del mismo día de la
  # donación no está «en los seis meses siguientes» y, sin financiación acreditada, no hay
  # reducción.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-01-15|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Sin_Compra:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Sin_Compra:
  # Sin fecha de adquisición no hay vivienda a la que anclar la reducción, ni siquiera invocando la
  # financiación ajena de la letra e).
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Absent
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals true
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Fin_De_Mes_Vencimiento:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Fin_De_Mes_Vencimiento:
  # Clase `boundary_dates`: la donación del 31 de agosto de 2026 vence el 28 de febrero de 2027 con
  # `Date.add_round_down`, y el último día del plazo entra en la ventana (ADR 003 §2.2).
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.home_acquisition_date equals Present content |2027-02-28|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Fin_De_Mes_Un_Dia_Despues:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Fin_De_Mes_Un_Dia_Despues:
  # El plazo que arranca el 31 de agosto de 2026 no alcanza al 1 de marzo de 2027.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.home_acquisition_date equals Present content |2027-03-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Veintinueve_Febrero:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Veintinueve_Febrero:
  # Clase `boundary_dates`: la donación del 31 de agosto de 2023 vence el 29 de febrero de 2024, que
  # existe por ser bisiesto, y ese día entra en la ventana.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2023-08-31|
  definition result.home_acquisition_date equals Present content |2024-02-29|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Compra_Anterior_Con_Financiacion:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Compra_Anterior_Con_Financiacion:
  # Último párrafo de la letra e): la donación posterior a la compra sí da derecho cuando se acredita
  # que el dinero se destina al precio pendiente o a cancelar el crédito. La compra del 1 de junio de
  # 2025 es anterior a la donación del 15 de enero de 2026.
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2025-06-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals true
  assertion result.first_home_donation_reduction_applies = true
  assertion result.first_home_donation_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Compra_Anterior_Sin_Financiacion:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Compra_Anterior_Sin_Financiacion:
  # La misma compra anterior, sin precio aplazado ni financiación ajena acreditada, no da derecho:
  # «La reducción no se aplicará a donaciones de dinero posteriores a la compra de la vivienda».
  definition result.donation_amount equals $10,000.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2025-06-01|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction_applies = false
  assertion result.first_home_donation_reduction = $0.00
```

### El 95 % y su único redondeo

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Noventa_Y_Cinco_Por_Ciento:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Noventa_Y_Cinco_Por_Ciento:
  # 100,00 x 95 % = $95,00 exactos: el porcentaje del art. 8.Tres sobre un importe redondo.
  definition result.donation_amount equals $100.00
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction = $95.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Redondeo_Unico:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Redondeo_Unico:
  # 1.234,56 x 95 % = 1.172,832, que se convierte a céntimos una sola vez: $1.172,83.
  definition result.donation_amount equals $1,234.56
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction = $1,172.83
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Tres_Centimos_Bajos:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFirstHomeDonationReduction
scope Test_W5ISDGA02_Art8Tres_Centimos_Bajos:
  # 0,05 x 95 % = 0,0475, que redondea a $0,05: el único redondeo de la magnitud legal, al alza
  # porque la cifra siguiente es un 7.
  definition result.donation_amount equals $0.05
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_completed_age equals 30
  definition result.donee_is_gender_violence_victim equals false
  definition result.home_is_donee_first_habitational_home equals true
  definition result.donee_owns_another_home equals false
  definition result.donee_income_tax_base_minus_allowance equals $20,000.00
  definition result.donation_formalized_in_public_deed equals true
  definition result.purpose_declaration_simultaneous_with_donation equals true
  definition result.first_donation_date equals |2026-01-15|
  definition result.home_acquisition_date equals Present content |2026-06-30|
  definition result.home_located_in_galicia equals true
  definition result.donation_paid_pending_price_or_third_party_financing equals false
  assertion result.first_home_donation_reduction = $0.05
```

## Artículo 8.Cuatro — 99 % del valor de adquisición por empresa familiar

### El suelo de la reducción y el céntimo

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Valor_Cero:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Valor_Cero:
  # $0,00 x 99 % = $0,00 con las siete condiciones de las letras a) a g) cumplidas.
  definition result.donated_business_acquisition_value equals $0.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Valor_Un_Centimo:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Valor_Un_Centimo:
  # $0,01 x 99 % = $0,0099, que redondea a $0,01 con el único redondeo de la magnitud legal.
  definition result.donated_business_acquisition_value equals $0.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Valor_Negativo:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Valor_Negativo:
  # Clase `negative_money`: un valor de adquisición de -1.000,00 euros es un dato fuera de dominio
  # del llamador y la reducción se acota en $0 (ADR 003 §4.1).
  definition result.donated_business_acquisition_value equals -$1,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $0.00
```

### La proporción del párrafo cuarto: exención total, parcial y nula

El párrafo cuarto del art. 8.Cuatro manda aplicar la reducción «en la misma proporción» cuando el
derecho a la exención del art. 4.8 de la Ley 19/1991 es parcial. La fracción entra en
`[0, 1]` (`ADR 003` §3.e.2) y el importe es un solo producto: `99 % × fracción × valor`, con un
único redondeo al céntimo (`ADR 003` §3.d, `ADR 038` §2).

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Exencion_Total:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Exencion_Total:
  # Exención plena (fracción 1): $100.000,00 × 99 % × 1 = $99.000,00. Es el caso que fija que la
  # fracción 1 reproduce el 99 % entero, sin tocar el importe que ya daba el contrato anterior.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Exencion_Parcial_Mitad:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Exencion_Parcial_Mitad:
  # Derecho parcial del 50 %: mismo valor que el caso de exención plena y única entrada distinta.
  # $100.000,00 × 99 % × 0,5 = $49.500,00 «en la misma proporción» (ADR 038 §2).
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.5
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $49,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Exencion_Parcial_Con_Redondeo:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Exencion_Parcial_Con_Redondeo:
  # Fracción del 25 % sobre $1.234,56: 0,99 × 0,25 = 0,2475 y $1.234,56 × 0,2475 = $305,5536, que
  # redondea una sola vez al céntimo, $305,55. Prueba que la cadena se arrastra en `decimal` y no se
  # redondea dos veces (ADR 003 §3.c.2 y §3.d).
  definition result.donated_business_acquisition_value equals $1,234.56
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.25
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $305.55
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Sin_Derecho_A_La_Exencion:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Sin_Derecho_A_La_Exencion:
  # Fracción 0: no hay derecho alguno a la exención del art. 4.8 de la Ley 19/1991, así que no
  # concurre la letra d) y no hay reducción. El suelo del dominio `[0, 1]` es el que apaga la
  # condición, sin condición negativa en la regla general (ADR 038 §2).
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### La letra a): los 65 años y la incapacidad

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Edad_Sesenta_Y_Cinco_Menos:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Edad_Sesenta_Y_Cinco_Menos:
  # 64 años cumplidos no son «65 años o más» y sin incapacidad no hay reducción.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Edad_Sesenta_Y_Cinco_U:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Edad_Sesenta_Y_Cinco_U:
  # 65 años cumplidos sí son «65 años o más»: 100.000,00 x 99 % = $99.000,00.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Edad_Sesenta_Y_Cinco_Mas:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Edad_Sesenta_Y_Cinco_Mas:
  # 66 años cumplidos siguen cumpliendo la letra a).
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Incapacidad_Absoluta:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Incapacidad_Absoluta:
  # La segunda rama de la letra a) —«o se encuentre en situación de incapacidad permanente en grado
  # de absoluta o grande invalidez»— no exige la edad: con 40 años la reducción procede.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 40
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = true
  assertion result.family_business_reduction = $99,000.00
```

### Las condiciones de las letras b) a g), cada una necesaria

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Letra_B_Sin_Cese:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Letra_B_Sin_Cese:
  # Letra b): sin dejar de ejercer y percibir remuneraciones en el plazo de un año desde la
  # transmisión no hay reducción.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals false
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Letra_C_Fuera_De_Galicia:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Letra_C_Fuera_De_Galicia:
  # Letra c): el centro principal de gestión o el domicilio fiscal ha de estar situado en Galicia.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals false
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Letra_C_Sin_Mantener_Cinco_Anios:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Letra_C_Sin_Mantener_Cinco_Anios:
  # Letra c): «y que se mantenga durante los cinco años siguientes a la fecha del devengo».
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals false
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Letra_D_Sin_Exencion:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Letra_D_Sin_Exencion:
  # Letra d): sin la exención del número 8 del art. 4 de la Ley 19/1991 no hay reducción; la Ley
  # 19/1991 no está en `sources/` y entra como hecho acreditado del llamador.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 0.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Letra_E_Parentesco:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Letra_E_Parentesco:
  # Letra e): la adquisición ha de corresponder al cónyuge, descendientes o adoptados y colaterales
  # por consanguinidad hasta el tercer grado inclusive.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Letra_F_Sin_Mantener:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Letra_F_Sin_Mantener:
  # Letra f): la persona adquirente ha de mantener lo adquirido y cumplir los requisitos de la
  # exención durante los cinco años siguientes al devengo.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals false
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Letra_G_Dos_Anios:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Letra_G_Dos_Anios:
  # Letra g): la actividad ha de venir ejerciéndose «durante un período superior a los dos años
  # anteriores al devengo del impuesto».
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals false
  assertion result.family_business_reduction_applies = false
  assertion result.family_business_reduction = $0.00
```

### El 99 % y su único redondeo

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Noventa_Y_Nueve_Por_Ciento:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Noventa_Y_Nueve_Por_Ciento:
  # 100.000,00 x 99 % = $99.000,00 exactos: el porcentaje del art. 8.Cuatro sobre un importe
  # redondo.
  definition result.donated_business_acquisition_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $99,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA02_Art8Cuatro_Redondeo_Unico:
  output result scope Galicia_isd_home_and_family_business_reductions.GaliciaIsdFamilyBusinessReduction
scope Test_W5ISDGA02_Art8Cuatro_Redondeo_Unico:
  # 1.234,56 x 99 % = 1.222,2144, que se convierte a céntimos una sola vez: $1.222,21.
  definition result.donated_business_acquisition_value equals $1,234.56
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_ceased_director_functions_within_one_year equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_five_years equals true
  definition result.wealth_tax_business_exemption_fraction equals 1.0
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_assets_and_exemption_five_years equals true
  definition result.business_activity_period_over_two_years equals true
  assertion result.family_business_reduction = $1,222.21
```
