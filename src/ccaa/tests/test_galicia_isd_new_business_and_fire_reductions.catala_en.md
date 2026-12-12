> Using Galicia_isd_new_business_and_fire_reductions

# Tests de frontera — W5-ISD-GA-04. Reducciones gallegas por creación de empresa (art. 8.Ocho) y por los incendios forestales de 2025 (art. 8.Diez)

Los umbrales en dinero del ticket llevan sus tres puntos de frontera, `u - 0,01`, `u` y `u + 0,01`, y el
`$0` se prueba en `$0` y en `$0.01`.

- **30.000 euros (art. 8.Ocho.2.a).** Base imponible total menos el mínimo personal y familiar del
  donatario: 29.999,99, 30.000,00 y 30.000,01 euros. «no podrá ser superior a 30.000 euros» es `<=`, así
  que el importe exacto del límite todavía cumple el requisito (ADR 003 §1.1 y §1.2).
- **250.000 euros (art. 8.Ocho.2.a, patrimonio neto).** 249.999,99, 250.000,00 y 250.000,01 euros, con la
  misma lectura cerrada de «no podrá superar el importe de 250.000 euros».
- **118.750 euros (art. 8.Ocho.1, límite de la reducción).** El producto del 95 % cruza el tope con
  donaciones de 124.999,99, 125.000,00 y 125.000,01 euros, y con la discapacidad acreditada —límite de
  237.500 euros— la reducción resultante es 118.749,99, 118.750,00 y 118.750,01 euros: los tres literales.
- **237.500 euros (art. 8.Ocho.1, límite con discapacidad).** Donaciones de 249.999,99, 250.000,00 y
  250.000,01 euros. El primero da 237.499,99 euros y los dos siguientes chocan con el tope: el `u + 0,01`
  de un tope no es alcanzable como resultado, porque `Money.min` devuelve el propio tope, de modo que se
  comprueba que 237.500,01 euros de producto legal se quedan en 237.500,00 euros.
- **250.000 euros (art. 8.Diez.a, base máxima de la reducción).** Donaciones de 249.999,99, 250.000,00 y
  250.000,01 euros con un daño no cubierto mayor: el tercero se queda en el tope.
- **4.000 euros (art. 8.Diez.f).** El umbral decide si la letra f) exige documento público, y esa
  formalización entra como hecho del llamador; los tres literales se prueban sobre el importe donado
  (3.999,99, 4.000,00 y 4.000,01 euros) para dejar fijada la cita del umbral en el contrato de la entrada.
- **402.678,11 euros (art. 8.Diez.b, patrimonio previo).** 402.678,10, 402.678,11 y 402.678,12 euros.
- **33 %, 95 % y 100 %.** Los dos últimos son coeficientes sin desigualdad que elegir y se prueban por su
  valor exacto: el 95 % del valor donado y el 100 % —el importe donado entero—. El 33 % es el hecho de la
  discapacidad, que el contrato entrega ya calificado como booleano; se prueba con sus dos valores, y el
  tope de 237.500 euros es lo que delata que se ha aplicado.
- **6 meses, 12 meses y 4 años.** Son plazos que el texto no deja componer con las entradas del módulo (no
  hay fecha de formalización ni de constitución en ninguno de los dos contratos), así que se prueban con
  sus dos valores del booleano y con la reducción que se pierde cuando no se cumplen.
- **2025-07-28 y 2026-06-30 (art. 8.Diez, párrafo tercero).** «entre el 28 de julio de 2025 y el 30 de
  junio de 2026, ambos inclusive»: 2025-07-27 y 2026-07-01 quedan fuera y 2025-07-28 y 2026-06-30 —fin de
  mes— dentro. La frontera es de días, no de céntimos.

Las clases de entrada del ticket se cubren así: `boundary_dates` con la donación de `|2026-06-30|`, que es
fin de mes y el extremo superior de la ventana; `negative_money` con un importe donado negativo, una
entrada fuera de dominio que el `Money.max` deja en `$0` y no convierte en una reducción negativa (ADR 003
§4.1 y §4.4). El módulo no divide ni prorratea, de modo que `zero_divisor` no se ejercita.

Los importes esperados están calculados a mano desde el art. 8.Ocho y el art. 8.Diez del Decreto
Legislativo 1/2011, sin ejecutar el módulo: `min(95 % × donación; límite − 95 % × donaciones anteriores)` con
suelo en `$0`, y `min(importe donado; daño − ayudas; 250.000 − reducciones previas)` con suelo en `$0`.

## Art. 8.Ocho — reducción del 95 % con límite por la creación de una empresa o negocio profesional

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Base:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Base:
  # Caso base: todos los requisitos del art. 8.Ocho.2 cumplidos y una donación de 10.000,00 euros.
  # El 95 % son 9.500,00 euros y el límite de 118.750 euros no muerde.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Renta_29_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Renta_29_999_99:
  # u - 0,01 del umbral de 30.000 euros del art. 8.Ocho.2.a): un céntimo por debajo del límite.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $29,999.99
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Renta_30_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Renta_30_000_00:
  # u del umbral de 30.000 euros: «no podrá ser superior a 30.000 euros» es `<=`, así que el importe
  # exacto del límite sigue cumpliendo el requisito del art. 8.Ocho.2.a).
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $30,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Renta_30_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Renta_30_000_01:
  # u + 0,01 del umbral de 30.000 euros: un céntimo por encima y el requisito del art. 8.Ocho.2.a)
  # deja de cumplirse, de modo que no hay derecho a la reducción.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $30,000.01
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Patrimonio_249_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Patrimonio_249_999_99:
  # u - 0,01 del umbral de 250.000 euros de patrimonio neto del art. 8.Ocho.2.a).
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $249,999.99
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Patrimonio_250_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Patrimonio_250_000_00:
  # u del umbral de 250.000 euros: «no podrá superar el importe de 250.000 euros» es `<=` (ADR 003
  # §1.1), así que el importe exacto del límite, excluida la vivienda habitual, todavía cumple.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $250,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Patrimonio_250_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Patrimonio_250_000_01:
  # u + 0,01 del umbral de 250.000 euros: el patrimonio neto supera el importe y el requisito del
  # art. 8.Ocho.2.a) no se cumple.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $250,000.01
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_118_749_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_118_749_99:
  # u - 0,01 del límite de 118.750 euros del art. 8.Ocho.1: 124.999,99 × 95 % = 118.749,9905, que
  # redondea a 118.749,99 y todavía no toca el tope. Sin discapacidad acreditada.
  definition result.donation_amount equals $124,999.99
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,749.99
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_118_750_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_118_750_00:
  # u del límite de 118.750 euros: 125.000,00 × 95 % = 118.750,00, exactamente el tope del
  # art. 8.Ocho.1 sin discapacidad.
  definition result.donation_amount equals $125,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_118_750_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_118_750_01:
  # u + 0,01 del límite de 118.750 euros. Aquí el tope se mide con la discapacidad acreditada, cuyo
  # límite es 237.500 euros: 125.000,01 × 95 % = 118.750,0095, que redondea a 118.750,01.
  definition result.donation_amount equals $125,000.01
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $118,750.01
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_237_499_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_237_499_99:
  # u - 0,01 del límite de 237.500 euros, el del art. 8.Ocho.1 con discapacidad igual o superior al
  # 33 %: 249.999,99 × 95 % = 237.499,9905, que redondea a 237.499,99.
  definition result.donation_amount equals $249,999.99
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $237,499.99
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_237_500_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_237_500_00:
  # u del límite de 237.500 euros: 250.000,00 × 95 % = 237.500,00, exactamente el tope con
  # discapacidad.
  definition result.donation_amount equals $250,000.00
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $237,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_237_500_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_237_500_01:
  # u + 0,01 del límite de 237.500 euros: 250.000,01 × 95 % = 237.500,0095, que redondea al producto
  # legal de $237,500.01 (un céntimo por encima del tope) y el tope lo devuelve a $237,500.00 (el
  # propio tope). El `u + 0,01` de un tope no es alcanzable como resultado: `Money.min` entrega el tope.
  definition result.donation_amount equals $250,000.01
  definition result.donee_disability_degree_at_least_33 equals true
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $237,500.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_Agotado:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_Agotado:
  # Art. 8.Ocho.1, párrafo segundo: el límite es único y se aplica también a las donaciones
  # sucesivas a la misma donataria. Una donación anterior de 125.000,00 euros ya generó 118.750,00
  # de reducción —el límite entero—, así que esta segunda donación no reduce nada y el derecho a la
  # reducción no concurre.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $125,000.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_Casi_Agotado:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Limite_Casi_Agotado:
  # El `$0.01` del límite: las donaciones anteriores de 124.999,99 euros generaron 118.749,99 de
  # reducción y dejan un céntimo de margen frente a los 118.750,00 del límite. La reducción de esta
  # donación es ese céntimo y no el 95 % de los 10.000,00 euros.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $124,999.99
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Donacion_Cero:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Donacion_Cero:
  # El `$0` del 95 %: una donación de 0,00 euros no genera reducción, y el límite está intacto, así
  # que el derecho concurre pero la cuantía es cero.
  definition result.donation_amount equals $0.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = true
  assertion result.new_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Plazo_Seis_Meses:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Plazo_Seis_Meses:
  # Art. 8.Ocho.2.c): los seis meses para constituir o adquirir la empresa. El cómputo del plazo no
  # se modela (no hay fecha de formalización en el contrato); el llamador entrega el hecho cumplido,
  # y sin él no hay reducción.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals false
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Cuatro_Anios_Centro:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Cuatro_Anios_Centro:
  # Art. 8.Ocho.2.d): el centro principal de gestión o el domicilio fiscal en Galicia «durante los
  # cuatro años siguientes a la fecha del devengo». El mantenimiento entra como hecho del llamador; si
  # no se mantiene, no hay reducción.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals false
  definition result.employment_contract_maintained_four_years equals true
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Nueva_Empresa_Cuatro_Anios_Contrato:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdNewBusinessReduction
scope Test_W5ISDGA04_Coder_Nueva_Empresa_Cuatro_Anios_Contrato:
  # Art. 8.Ocho.2.e): el contrato laboral a jornada completa «en este periodo de cuatro años». Si no
  # se mantiene, no hay reducción.
  definition result.donation_amount equals $10,000.00
  definition result.donee_disability_degree_at_least_33 equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.donee_income_tax_base_minus_allowance equals $10,000.00
  definition result.donee_net_wealth_excluding_habitual_home equals $100,000.00
  definition result.acceptance_formalized_in_public_deed_with_purpose equals true
  definition result.business_constituted_or_acquired_within_six_months equals true
  definition result.management_centre_or_tax_domicile_in_galicia equals true
  definition result.management_centre_kept_four_years equals true
  definition result.employment_contract_maintained_four_years equals false
  definition result.activity_and_investment_level_maintained equals true
  assertion result.new_business_reduction_applies = false
  assertion result.new_business_reduction = $0.00
```

## Art. 8.Diez — reducción del 100 % por los bienes destinados a reparar los daños de los incendios de 2025

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Base:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Base:
  # Caso base: donación dentro de la ventana, documento público, destino a la reparación en doce
  # meses, daño no cubierto amplio y tope intacto. El 100 % del importe donado son 100.000,00 euros.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $100,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $100,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Tope_249_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Tope_249_999_99:
  # u - 0,01 del tope de 250.000 euros de la letra a) del art. 8.Diez: un céntimo por debajo del
  # máximo y el 100 % del importe donado todavía no muerde el tope.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $249,999.99
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $249,999.99
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Tope_250_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Tope_250_000_00:
  # u del tope de 250.000 euros de la letra a): la base máxima de la reducción para el contribuyente
  # es exactamente el importe donado.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $250,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $250,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Tope_250_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Tope_250_000_01:
  # u + 0,01 del tope de 250.000 euros: «no podrá exceder los 250.000 euros», así que el céntimo de
  # más queda fuera de la reducción y el tope la devuelve a 250.000,00.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $250,000.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $250,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Reducciones_Previas:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Reducciones_Previas:
  # Art. 8.Diez.a): el tope es acumulado por contribuyente, «haya habido una o varias donaciones, de
  # uno o varios donadores». Con 100.000,00 euros ya aplicados en otra donación, el margen son
  # 150.000,00 euros y ahí se queda la reducción de 300.000,00 euros donados.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $300,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $100,000.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $150,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Danio_No_Cubierto:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Danio_No_Cubierto:
  # Art. 8.Diez.c): «la cantidad objeto de reducción para cada bien no podrá ser superior a la
  # diferencia entre el daño sufrido y las cantidades recibidas por ayudas o coberturas de seguro».
  # 10.000,00 de daño menos 4.000,00 de ayudas dejan 6.000,00 euros de reducción sobre 20.000,00
  # donados.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $20,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $10,000.00
  definition result.public_aid_and_insurance_received equals $4,000.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Danio_Cubierto:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Danio_Cubierto:
  # El `$0` del art. 8.Diez.c): si las ayudas y los seguros superan el daño, la diferencia es
  # negativa y no deja cantidad que reducir. El suelo en `$0` evita una reducción negativa (ADR 003
  # §4.1).
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $20,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $10,000.00
  definition result.public_aid_and_insurance_received equals $12,000.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Importe_Cero:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Importe_Cero:
  # El `$0` del importe donado: el 100 % de 0,00 euros es 0,00 y el derecho a la reducción concurre
  # igualmente.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $0.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Importe_Un_Centimo:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Importe_Un_Centimo:
  # El `$0.01` del importe donado: el 100 % de un céntimo es un céntimo, sin producto que redondear.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $0.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Fecha_2025_07_27:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Fecha_2025_07_27:
  # Un día antes del extremo inferior de la ventana del art. 8.Diez: «entre el 28 de julio de 2025».
  # La donación queda fuera y no hay reducción.
  definition result.donation_date equals |2025-07-27|
  definition result.donated_amount equals $5,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Fecha_2025_07_28:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Fecha_2025_07_28:
  # El extremo inferior del art. 8.Diez: «entre el 28 de julio de 2025 y el 30 de junio de 2026,
  # ambos inclusive». El primer día ya está dentro.
  definition result.donation_date equals |2025-07-28|
  definition result.donated_amount equals $5,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Fecha_2026_06_30:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Fecha_2026_06_30:
  # El extremo superior del art. 8.Diez, que es además fin de mes: el 30 de junio de 2026 está dentro
  # por ser «ambos inclusive» (clase de entrada `boundary_dates`).
  definition result.donation_date equals |2026-06-30|
  definition result.donated_amount equals $1,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Fecha_2026_07_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Fecha_2026_07_01:
  # Un día después del extremo superior de la ventana: la donación queda fuera y no hay reducción.
  definition result.donation_date equals |2026-07-01|
  definition result.donated_amount equals $1,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Patrimonio_402_678_10:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Patrimonio_402_678_10:
  # u - 0,01 del patrimonio previo de la letra b) del art. 8.Diez: un céntimo por debajo de
  # 402.678,11 euros.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $100,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $402,678.10
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $100,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Patrimonio_402_678_11:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Patrimonio_402_678_11:
  # u del patrimonio previo: «no podrá exceder los 402.678,11 euros» es `<=`, así que el importe
  # exacto del límite todavía cumple la letra b) del art. 8.Diez.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $100,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $402,678.11
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $100,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Patrimonio_402_678_12:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Patrimonio_402_678_12:
  # u + 0,01 del patrimonio previo: el céntimo de más deja fuera la letra b) y no hay reducción.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $100,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $402,678.12
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Documento_3_999_99:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Documento_3_999_99:
  # u - 0,01 del umbral de 4.000 euros de la letra f) del art. 8.Diez, que es el valor de lo donado
  # a partir del cual se exige documento público. La forma del documento entra como hecho del
  # llamador, así que la reducción es el 100 % del importe donado.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $3,999.99
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $3,999.99
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Documento_4_000_00:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Documento_4_000_00:
  # u del umbral de 4.000 euros de la letra f): «exceda los 4.000 euros» es `>` (ADR 003 §1.1), de
  # modo que el importe exacto todavía se queda en el lado que no obliga al documento público.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $4,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Documento_4_000_01:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Documento_4_000_01:
  # u + 0,01 del umbral de 4.000 euros de la letra f): por encima del umbral la letra f) exige
  # documento público, y el hecho llega cumplido en la entrada.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $4,000.01
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $4,000.01
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Importe_Negativo:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Importe_Negativo:
  # `negative_money`: un importe donado negativo es una entrada fuera de dominio, y el `Money.max`
  # deja la reducción en 0,00 en lugar de devolver una minoración negativa de la base (ADR 003
  # §4.1 y §4.4).
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals -$1,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = true
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Doce_Meses:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Doce_Meses:
  # Art. 8.Diez.g): «En el plazo máximo de doce meses desde la adquisición» los bienes deben
  # destinarse a reparar los daños. El plazo entra como hecho del llamador; sin él no hay reducción.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $100,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.goods_destined_to_repair_within_twelve_months equals false
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA04_Coder_Incendios_Sin_Documento_Publico:
  output result scope Galicia_isd_new_business_and_fire_reductions.GaliciaIsdWildfireRepairReduction
scope Test_W5ISDGA04_Coder_Incendios_Sin_Documento_Publico:
  # Art. 8.Diez.f): sin documento público —o sin formalizarlo dentro del plazo de presentación de la
  # autoliquidación— no hay reducción.
  definition result.donation_date equals |2025-08-15|
  definition result.donated_amount equals $100,000.00
  definition result.previous_reductions_to_same_taxpayer_amount equals $0.00
  definition result.donee_previous_wealth equals $100,000.00
  definition result.suffered_damage_amount equals $500,000.00
  definition result.public_aid_and_insurance_received equals $0.00
  definition result.acquisition_formalized_in_public_deed equals false
  definition result.goods_destined_to_repair_within_twelve_months equals true
  assertion result.wildfire_repair_reduction_applies = false
  assertion result.wildfire_repair_reduction = $0.00
```
