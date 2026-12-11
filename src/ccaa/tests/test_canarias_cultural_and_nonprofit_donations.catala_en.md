> Using Canarias_cultural_and_nonprofit_donations

# Tests (Coder) — W2-CA-05. Donaciones para fines culturales, deportivos, investigación o docencia y donaciones a entidades sin ánimo de lucro

Los umbrales del ticket se prueban en los tres puntos del texto legal. Los importes esperados están
calculados a mano desde el art. 4 bis, el art. 4 ter y el redondeo de `money` a céntimos de
`src/core/fiscal_types.catala_en.md` §4, sin ejecutar el módulo.

- **Bases máximas de 50.000,00 y 3.000,00 euros (art. 4 bis.a a f).** Son topes de la **base**, no
  de la deducción, así que la frontera se prueba en el espacio de la entrada: 49.999,99 / 50.000,00 /
  50.000,01 euros y 2.999,99 / 3.000,00 / 3.000,01 euros. A los tres puntos de cada uno de ellos les
  corresponde la misma deducción —7.500,00 y 450,00 euros— porque el 15 por 100 de un céntimo de base
  son 0,0015 euros y no llega al céntimo de la salida: el céntimo de más sobre el tope no se ve en la
  deducción, pero tampoco se colaría en el caso de 60.000,00 y 4.000,00 euros, que sí separan la
  lectura de tope de la base (7.500,00 y 450,00) de la de un tope de la deducción (9.000,00 y
  600,00), y esos dos casos van también en la batería.
- **Límite del 5 por 100 de la cuota íntegra autonómica (art. 4 bis).** Es un importe que se compara
  con otro importe, así que se mueve con la cuota y no con la base: con una deducción de 7.500,00
  euros, una cuota de 150.000,00 euros da un límite de 7.500,00 (el punto `u`, que no recorta), una
  de 149.999,80 euros da 7.499,99 (`u − 0,01` del límite, y sí recorta) y una de 150.000,20 euros da
  7.500,01 (`u + 0,01`, que tampoco recorta porque la deducción ya está por debajo).
- **Frontera de los 150 euros de la escala del art. 4 ter.1.** El punto exacto pertenece al tramo del
  20 por 100 (ADR 003 §1.2) y «que exceda de 150 euros» empieza por encima (ADR 003 §1.1): con
  149,99, 150,00 y 150,01 euros de base de una sola entidad la deducción es 30,00 euros en los tres
  casos, y el escalón lo separa el caso de 1.000,00 euros —157,50 euros de deducción frente a los
  200,00 que daría un 20 por 100 aplicado a toda la base y a los 150,00 de un 15 por 100 aplicado a
  toda la base—, que también se prueba con la reiteración de la donación (178,75 euros).
- **Tipos del 20 por 100, del 15 por 100 y del 17,5 por 100.** Cada uno se prueba en el espacio del
  producto: 14,99 / 15,00 / 15,01 euros de deducción del tramo bajo (bases de 74,95 / 75,00 / 75,05
  euros), 44,99 / 45,00 / 45,01 euros del resto (bases de 249,93 / 250,00 / 250,07 euros sin
  reiteración) y 47,49 / 47,50 / 47,51 euros del resto reiterado (las mismas bases con
  `repeated_donation_to_same_entity`).
- **Límite del 10 por 100 de la base liquidable (art. 4 ter.2).** Con una base liquidable de
  30.000,00 euros el límite son 3.000,00 euros y la base de una entidad de 3.000,00 euros no se
  recorta: 20 % × 150,00 + 15 % × 2.850,00 = 457,50 euros. Los puntos `u − 0,01` y `u + 0,01` de la
  base liquidable (29.999,99 y 30.000,01) dan el mismo resultado porque el 10 por 100 de un céntimo
  son 0,001 euros y el límite se redondea a céntimos; por eso el recorte se prueba además con el
  caso de control del ADR 006 §5, que lleva el exceso a 1/6 de la base: base liquidable 25.000,00
  euros (20.000,00 generales + 5.000,00 del ahorro), límite 2.500,00 euros, factor 2.500/3.000 y
  20 % × 150,00 + 15 % × 2.350,00 = **382,50 euros** (con solo la base general serían 307,50).
- **Clase `empty_and_singleton_list` (art. 4 ter.1).** La lista vacía de entidades da `$0.00` sin
  regla aparte, porque `Decimal.sum` de una lista vacía es cero; el caso de una sola entidad es el de
  toda la escala y se prueba en los dos tramos, con y sin reiteración.
- **Clase `zero_divisor` (art. 4 ter.2).** El divisor es la base de las entidades (`recipient_base_sum`)
  en el cociente de `base_scale_factor`. Se prueba a cero de dos formas: la lista vacía y una entidad
  con donativo de `$0.00`; en las dos el techo del 10 por 100 no recorta una base nula y la división
  no llega a existir, porque la rama del cero vale `1.0` (ADR 003 §3.e.4).
- **Clase `negative_money`.** Un donativo negativo no resta de las demás entidades ni deja la salida
  por debajo de cero: cada base se acota en `$0` y la salida también (ADR 003 §4.1). Se prueba con las
  seis bases del art. 4 bis en negativo y una cuota íntegra negativa, y con una entidad de −500,00
  euros y una base liquidable negativa.
- **Suelo `$0`.** Un donativo de `$0.00` y otro de `$0.01` no generan deducción en ninguno de los dos
  `scope`.

## 1. Art. 4 bis — base máxima de 50.000 euros (letras a, d, e y f)

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_50000_u_menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_50000_u_menos_0_01:
  # u − 0,01 de la base máxima de la letra a): 49.999,99 × 15 % = 7.499,9985, que redondeado una
  # sola vez es 7.500,00. La cuota íntegra de 500.000,00 euros deja un límite de 25.000,00, de modo
  # que el 5 por 100 no interviene.
  definition result.public_administration_donation_base equals $49,999.99
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_50000_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_50000_u:
  # u del art. 4 bis.a): «La base máxima de deducción, a estos efectos, será de 50.000 euros por
  # periodo impositivo». La base cabe entera y el 15 por 100 son 7.500,00 euros exactos.
  definition result.public_administration_donation_base equals $50,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_50000_u_mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_50000_u_mas_0_01:
  # u + 0,01: el céntimo de más queda fuera de la base de deducción y la deducción no sube. El 15 por
  # 100 de ese céntimo serían 0,0015 euros, así que la salida es la misma que en el punto exacto.
  definition result.public_administration_donation_base equals $50,000.01
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_50000_Tope_De_La_Base_No_De_La_Deduccion:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_50000_Tope_De_La_Base_No_De_La_Deduccion:
  # Una donación de 60.000,00 euros a la Administración pública canaria deja la base en 50.000,00 y
  # la deducción en 7.500,00, no en los 9.000,00 que daría leer el tope como un máximo de la
  # deducción. Las otras letras de 50.000 euros del art. 4 bis (d, e y f) llevan el mismo tope.
  definition result.public_administration_donation_base equals $60,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $60,000.00
  definition result.higher_education_access_donation_base equals $60,000.00
  definition result.technology_based_capital_contribution_base equals $60,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.cultural_donations_deduction = $30,000.00
```

## 2. Art. 4 bis — base máxima de 3.000 euros (letras b y c)

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_3000_u_menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_3000_u_menos_0_01:
  # u − 0,01 de la base máxima de la letra b): 2.999,99 × 15 % = 449,9985, que redondeado una sola
  # vez es 450,00.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $2,999.99
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_3000_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_3000_u:
  # u del art. 4 bis.b): «La base máxima de deducción, a estos efectos, será de 3.000 euros por
  # periodo impositivo». 3.000,00 × 15 % = 450,00 euros exactos. La letra c) lleva el mismo tope.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $3,000.00
  definition result.scientific_company_donation_base equals $3,000.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_3000_u_mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_3000_u_mas_0_01:
  # u + 0,01: el céntimo de más queda fuera de la base de deducción y la deducción no sube.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $3,000.01
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_3000_Tope_De_La_Base:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Base_3000_Tope_De_La_Base:
  # Una donación de 4.000,00 euros a una empresa cultural deja la base en 3.000,00 y la deducción en
  # 450,00, no en los 600,00 que daría el 15 por 100 de la donación entera.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $4,000.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $450.00
```

## 3. Art. 4 bis — límite del 5 por 100 de la cuota íntegra autonómica

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_5_Menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Limite_5_Menos_0_01:
  # La deducción del art. 4 bis son 7.500,00 euros (50.000,00 × 15 %) y el límite del 5 por 100 de
  # una cuota íntegra de 149.999,80 euros son 7.499,99: el límite recorta un céntimo. El punto es
  # u − 0,01 del límite, que se mueve 0,20 euros por cada 0,01 del importe deducible porque va
  # multiplicado por el 5 por 100.
  definition result.public_administration_donation_base equals $50,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $149,999.80
  assertion result.cultural_donations_deduction = $7,499.99
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_5_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Limite_5_u:
  # u del límite: 5 % × 150.000,00 = 7.500,00 euros, exactamente la deducción. «Con el límite del 5
  # por 100» deja pasar el valor exacto del límite (ADR 003 §1.1), así que la deducción se aplica
  # entera.
  definition result.public_administration_donation_base equals $50,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $150,000.00
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_5_Mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Limite_5_Mas_0_01:
  # u + 0,01 del límite: 5 % × 150.000,20 = 7.500,01 euros, por encima de la deducción, que sigue
  # siendo 7.500,00.
  definition result.public_administration_donation_base equals $50,000.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $150,000.20
  assertion result.cultural_donations_deduction = $7,500.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_5_Una_Sola_Vez_Para_Todo_El_Articulo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Limite_5_Una_Sola_Vez_Para_Todo_El_Articulo:
  # Las seis letras suman sus bases acotadas (50.000 + 3.000 + 3.000 + 50.000 + 50.000 + 50.000 =
  # 206.000,00) y el 15 por 100 son 30.900,00 euros, con un límite de 50.000,00 (5 % de
  # 1.000.000,00) que no recorta. El 5 por 100 es uno solo para el artículo y no uno por letra.
  definition result.public_administration_donation_base equals $50,000.00
  definition result.cultural_company_donation_base equals $3,000.00
  definition result.scientific_company_donation_base equals $3,000.00
  definition result.university_or_research_donation_base equals $50,000.00
  definition result.higher_education_access_donation_base equals $50,000.00
  definition result.technology_based_capital_contribution_base equals $50,000.00
  definition result.regional_gross_tax equals $1,000,000.00
  assertion result.cultural_donations_deduction = $30,900.00
```

## 4. Art. 4 bis — el 15 por 100 y las clases de importe nulo y negativo

```catala
#[test]
declaration scope Test_W2CA05_Coder_Quince_Por_Ciento_Menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Quince_Por_Ciento_Menos_0_01:
  # El tipo del art. 4 bis en el espacio del producto: 99,93 × 15 % = 14,9895 → 14,99 euros.
  definition result.public_administration_donation_base equals $99.93
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Quince_Por_Ciento_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Quince_Por_Ciento_u:
  # 100,00 × 15 % = 15,00 euros exactos.
  definition result.public_administration_donation_base equals $100.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Quince_Por_Ciento_Mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Quince_Por_Ciento_Mas_0_01:
  # 100,07 × 15 % = 15,0105 → 15,01 euros.
  definition result.public_administration_donation_base equals $100.07
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $500,000.00
  assertion result.cultural_donations_deduction = $15.01
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Donativo_Cero:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Donativo_Cero:
  # Sin donativos no hay base de deducción y la cuota íntegra es cero.
  definition result.public_administration_donation_base equals $0.00
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.cultural_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Donativo_Un_Centimo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Donativo_Un_Centimo:
  # 0,01 × 15 % = 0,0015 euros, que redondeado una sola vez es 0,00.
  definition result.public_administration_donation_base equals $0.01
  definition result.cultural_company_donation_base equals $0.00
  definition result.scientific_company_donation_base equals $0.00
  definition result.university_or_research_donation_base equals $0.00
  definition result.higher_education_access_donation_base equals $0.00
  definition result.technology_based_capital_contribution_base equals $0.00
  definition result.regional_gross_tax equals $0.00
  assertion result.cultural_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Importes_Negativos:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasCulturalDonationsDeduction

scope Test_W2CA05_Coder_Importes_Negativos:
  # Clase `negative_money`: las seis bases y la cuota íntegra en negativo. Cada base se acota en `$0`
  # y la salida también, así que una entrada fuera de dominio no deja una deducción negativa ni resta
  # de las demás (ADR 003 §4.1).
  definition result.public_administration_donation_base equals -$1,000.00
  definition result.cultural_company_donation_base equals -$1,000.00
  definition result.scientific_company_donation_base equals -$1,000.00
  definition result.university_or_research_donation_base equals -$1,000.00
  definition result.higher_education_access_donation_base equals -$1,000.00
  definition result.technology_based_capital_contribution_base equals -$1,000.00
  definition result.regional_gross_tax equals -$500.00
  assertion result.cultural_donations_deduction = $0.00
```

## 5. Art. 4 ter.1 — frontera de los 150 euros de la escala

```catala
#[test]
declaration scope Test_W2CA05_Coder_Escala_150_u_menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Escala_150_u_menos_0_01:
  # u − 0,01 del tramo bajo: 149,99 × 20 % = 29,998 → 30,00 euros. La base liquidable de 100.000,00
  # euros da un límite de 10.000,00, que no recorta.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $149.99
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Escala_150_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Escala_150_u:
  # u del tramo bajo: «Base de deducción importe hasta 150 euros. 20». El límite pertenece al tramo
  # inferior (ADR 003 §1.2), así que los 150,00 euros llevan el 20 por 100 entero: 30,00.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $150.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Escala_150_u_mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Escala_150_u_mas_0_01:
  # u + 0,01: el céntimo de más entra por el tramo del 15 por 100, «que exceda de 150 euros» (ADR 003
  # §1.1). 20 % × 150,00 + 15 % × 0,01 = 30,0015 → 30,00 euros.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $150.01
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Escala_150_Escalon_Del_Tramo_Bajo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Escala_150_Escalon_Del_Tramo_Bajo:
  # El escalón de los 150 euros se ve con una base que los rebasa: 20 % × 150,00 + 15 % × 850,00 =
  # 30,00 + 127,50 = 157,50 euros. Un 20 por 100 sobre toda la base daría 200,00 y un 15 por 100
  # sobre toda la base, 150,00.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $1,000.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $157.50
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Escala_150_Escalon_Con_Reiteracion:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Escala_150_Escalon_Con_Reiteracion:
  # Con la donación reiterada, el exceso de 150,00 euros va al 17,5 por 100: 30,00 + 17,5 % × 850,00 =
  # 30,00 + 148,75 = 178,75 euros. El tramo bajo sigue al 20 por 100 «en favor de esa misma entidad».
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $1,000.00
       -- repeated_donation_to_same_entity: true
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $178.75
```

## 6. Art. 4 ter.1 — tipos del 20 por 100, del 15 por 100 y del 17,5 por 100

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_20_Menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_20_Menos_0_01:
  # 74,95 × 20 % = 14,99 euros exactos.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $74.95
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $14.99
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_20_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_20_u:
  # 75,00 × 20 % = 15,00 euros exactos.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $75.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_20_Mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_20_Mas_0_01:
  # 75,05 × 20 % = 15,01 euros exactos.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $75.05
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $15.01
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_15_Resto_Menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_15_Resto_Menos_0_01:
  # «Resto base de deducción. 15»: 20 % × 150,00 + 15 % × 99,93 = 30,00 + 14,9895 → 30,00 + 14,99 =
  # 44,99 euros, con el redondeo único al cerrar la escala.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $249.93
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $44.99
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_15_Resto_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_15_Resto_u:
  # 20 % × 150,00 + 15 % × 100,00 = 30,00 + 15,00 = 45,00 euros exactos.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $250.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $45.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_15_Resto_Mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_15_Resto_Mas_0_01:
  # 20 % × 150,00 + 15 % × 100,07 = 30,00 + 15,0105 → 30,00 + 15,01 = 45,01 euros.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $250.07
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $45.01
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_17_5_Menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_17_5_Menos_0_01:
  # El 17,5 por 100 del exceso de la entidad reiterada: 20 % × 150,00 + 17,5 % × 99,94 =
  # 30,00 + 17,4895 → 30,00 + 17,49 = 47,49 euros.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $249.94
       -- repeated_donation_to_same_entity: true
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $47.49
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_17_5_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_17_5_u:
  # 20 % × 150,00 + 17,5 % × 100,00 = 30,00 + 17,50 = 47,50 euros exactos.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $250.00
       -- repeated_donation_to_same_entity: true
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $47.50
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Tipo_17_5_Mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Tipo_17_5_Mas_0_01:
  # 20 % × 150,00 + 17,5 % × 100,06 = 30,00 + 17,5105 → 30,00 + 17,51 = 47,51 euros.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $250.06
       -- repeated_donation_to_same_entity: true
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $47.51
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Escala_Por_Entidad_No_Por_Bolsa:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Escala_Por_Entidad_No_Por_Bolsa:
  # La escala es «en favor de esa misma entidad»: dos entidades de 1.000,00 y 500,00 euros, la primera
  # con la donación reiterada, dan (30,00 + 148,75) + (30,00 + 52,50) = 261,25 euros. Una bolsa única
  # del contribuyente (1.500,00 euros) daría 30,00 + 17,5 % × 1.350,00 = 266,25.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $1,000.00
       -- repeated_donation_to_same_entity: true
     };
     Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $500.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $261.25
```

## 7. Art. 4 ter.2 — límite del 10 por 100 de la base liquidable

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_10_Menos_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Limite_10_Menos_0_01:
  # u − 0,01 de la base liquidable: 10 % × 29.999,99 = 2.999,999, que redondeado a céntimos es
  # 3.000,00, el mismo límite que en el punto exacto. La deducción no se recorta.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $3,000.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $29,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $457.50
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_10_u:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Limite_10_u:
  # u: 10 % × 30.000,00 = 3.000,00 euros, exactamente la base de la entidad. La escala entera se
  # aplica: 20 % × 150,00 + 15 % × 2.850,00 = 30,00 + 427,50 = 457,50 euros.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $3,000.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $457.50
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_10_Mas_0_01:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Limite_10_Mas_0_01:
  # u + 0,01: 10 % × 30.000,01 = 3.000,001 → 3.000,00 a céntimos, por encima de la base de la
  # entidad. La deducción sigue siendo 457,50 euros.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $3,000.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $30,000.01
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $457.50
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_10_Caso_De_Control_ADR_006_5:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Limite_10_Caso_De_Control_ADR_006_5:
  # Caso de control del ADR 006 §5: donativo de 3.000,00 euros a una sola entidad sin reiteración,
  # base liquidable general 20.000,00 y del ahorro 5.000,00. Límite = 10 % × 25.000,00 = 2.500,00;
  # factor 2.500/3.000; 20 % × 150,00 + 15 % × 2.350,00 = 30,00 + 352,50 = 382,50 euros. Si la base
  # liquidable fuera solo la general, el límite serían 2.000,00 y la deducción 307,50.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $3,000.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.non_profit_donations_deduction = $382.50
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Limite_10_Prorrateo_Entre_Entidades:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Limite_10_Prorrateo_Entre_Entidades:
  # Dos entidades de 3.000,00 euros, la primera reiterada, con base liquidable de 50.000,00 euros:
  # límite 5.000,00 y factor 5.000/6.000 = 5/6 para las dos. Cada base acotada son 2.500,00 euros;
  # la reiterada da 30,00 + 17,5 % × 2.350,00 = 441,25 y la otra 30,00 + 15 % × 2.350,00 = 382,50;
  # total 823,75 euros.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $3,000.00
       -- repeated_donation_to_same_entity: true
     };
     Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $3,000.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $823.75
```

## 8. Clases de entrada obligatorias y suelo `$0`

```catala
#[test]
declaration scope Test_W2CA05_Coder_Lista_Vacia:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Lista_Vacia:
  # Clase `empty_and_singleton_list` y clase `zero_divisor`: sin entidades la base que se reparte es
  # cero, la rama del divisor vale `1.0` y `Decimal.sum` de la lista vacía es cero, así que la salida
  # es `$0.00` sin regla aparte (ADR 003 §3.e.4 y §4.1).
  definition result.donation_recipients equals []
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Una_Entidad_Sin_Donativo:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Una_Entidad_Sin_Donativo:
  # Clase `zero_divisor` con lista no vacía: la única entidad tiene una base de `$0.00`, así que la
  # suma que divide el límite es cero y la fracción no existe.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $0.00
       -- repeated_donation_to_same_entity: true
     }]
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Donativo_Cero_Arter:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Donativo_Cero_Arter:
  # Suelo `$0`: sin donativo ni base liquidable no hay base de deducción.
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $0.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Donativo_Un_Centimo_Arter:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Donativo_Un_Centimo_Arter:
  # Un céntimo de donativo con una base liquidable holgada, para que el 10 por 100 no intervenga:
  # 0,01 × 20 % = 0,002 euros, que redondeado una sola vez es 0,00 (ADR 003 §3.d.1).
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $0.01
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Importes_Negativos_Arter:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Importes_Negativos_Arter:
  # Clase `negative_money`: un donativo de −500,00 euros se acota en `$0` y no resta de la segunda
  # entidad, que aporta 20 % × 150,00 = 30,00 euros con una base liquidable holgada (ADR 003 §4.1).
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: -$500.00
       -- repeated_donation_to_same_entity: true
     };
     Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $150.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2CA05_Coder_Base_Liquidable_Negativa:
  output result scope Canarias_cultural_and_nonprofit_donations.CanariasNonProfitDonationsDeduction

scope Test_W2CA05_Coder_Base_Liquidable_Negativa:
  # Clase `negative_money` sobre las bases del art. 4 ter.2: una base liquidable de −1.000,00 euros no
  # habilita deducción alguna, porque el 10 por 100 de una base negativa se acota en `$0.00` y la
  # fracción de reparto se queda en cero (ADR 003 §4.1 y ADR 006 §5).
  definition result.donation_recipients equals
    [Canarias_cultural_and_nonprofit_donations.CanariasDonationRecipient {
       -- deduction_base: $150.00
       -- repeated_donation_to_same_entity: false
     }]
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.non_profit_donations_deduction = $0.00
```
