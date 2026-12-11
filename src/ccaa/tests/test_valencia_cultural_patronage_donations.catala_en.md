> Using Valencia_cultural_patronage_donations

# Tests de frontera — W2-CV-14. Donaciones al fomento del valenciano y al mecenazgo cultural, científico o deportivo, y tope del 30 % de la base liquidable

Los umbrales del ticket son el 20 por 100 y el 25 por 100 de las letras r) y s) del apartado Uno y
el 30 por 100 del apartado Dos, con la frontera en dinero de los 250 euros del primer tramo. Los
importes esperados están calculados a mano desde el texto del BOE, sin ejecutar el módulo:

- `ValenciaValencianLanguageDonationsDeduction` (letra r): `20 % × min(base; 250) + 25 % ×
  max(base − 250; 0)`, con `base = min(donación; tope del 30 por 100)`.
- `ValenciaCulturalPatronageDonationsDeduction` (letra s): el mismo esquema, con `base =
  min(valor; valor de mercado; tope del 30 por 100)`, salvo que sin la deducción estatal del art.
  68.3.a) LIRPF el primer tramo va también al 25 por 100.
- `ValenciaDonationsBaseLimit` (apartado Dos): `30 % × (base liquidable general + del ahorro)`.

La cadena se arrastra en `decimal` y se redondea una sola vez al céntimo, mitad al alza, al
convertirla a `money` (ADR 003 §3.d.1), así que las fronteras se calculan sobre la suma de las dos
fracciones de céntimo y no tramo a tramo.

Clase de entrada del ticket: `negative_money` —donación, valor, valor de mercado, tope y bases en
negativo, que no pueden convertirse en una minoración negativa (ADR 003 §4.1)—. El módulo no divide
(`zero_divisor_fields` vacío), así que los ceros que colapsan los productos se prueban en `$0` y en
`$0.01`.

## Letra r) — el primer tramo y la frontera de los 250 euros

```catala
#[test]
declaration scope Test_W2CV14_R_Donacion_Cero_Sin_Deduccion:
  # Art. 4.Uno.r): sin donación no hay importe sobre el que aplicar el 20 por 100 ni el 25 por 100.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Donacion_Cero_Sin_Deduccion:
  definition result.donation_amount equals $0
  definition result.donations_base_limit equals $100,000.00
  # 20 % × 0,00 + 25 % × 0,00 = 0,00.
  assertion result.valencian_language_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_R_Donacion_Un_Centimo_Sin_Deduccion:
  # El 20 % de un céntimo son 0,002 euros: no alcanza el céntimo y la deducción es cero.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Donacion_Un_Centimo_Sin_Deduccion:
  definition result.donation_amount equals $0.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_R_Frontera_250_U_Menos:
  # Donación 249,99: entera en el tramo del 20 por 100. 20 % × 249,99 = 49,998 → 50,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Frontera_250_U_Menos:
  definition result.donation_amount equals $249.99
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV14_R_Frontera_250_U:
  # Art. 4.Uno.r): «los primeros 250 euros» exactos son 50,00 al 20 por 100 y el resto del tramo del
  # 25 por 100 vale cero: el límite es del tramo inferior (ADR 003 §1.2).
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Frontera_250_U:
  definition result.donation_amount equals $250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $50.00
  # El 25 por 100 de los 250,00 euros daría 62,50: el tramo del 20 por 100 es el que muerde.
  assertion result.valencian_language_donations_deduction < $62.50
```

```catala
#[test]
declaration scope Test_W2CV14_R_Frontera_250_U_Mas:
  # Donación 250,01: el primer tramo se agota en 250,00 y el céntimo de más va al 25 por 100
  # —50,0025—, que no llega a mover el céntimo del total.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Frontera_250_U_Mas:
  definition result.donation_amount equals $250.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $50.00
```

## Letra r) — los tipos del 20 por 100 y del 25 por 100

```catala
#[test]
declaration scope Test_W2CV14_R_Tipo_20_Por_Cien:
  # Donación 1.250,00: 50,00 por los primeros 250 euros y 250,00 por el resto al 25 por 100.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Tipo_20_Por_Cien:
  definition result.donation_amount equals $1,250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $300.00
  # Aplicar el 25 por 100 a todo el importe daría 312,50.
  assertion result.valencian_language_donations_deduction < $312.50
```

```catala
#[test]
declaration scope Test_W2CV14_R_Tipo_25_Por_Cien_Del_Resto:
  # Donación 1.000,00: 50,00 + 25 % × 750,00 = 50,00 + 187,50.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Tipo_25_Por_Cien_Del_Resto:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $237.50
```

```catala
#[test]
declaration scope Test_W2CV14_R_Redondeo_Unico_De_Los_Dos_Tramos:
  # 50,00 + 25 % × 750,03 = 237,5075: las dos fracciones se suman en `decimal` y el único redondeo
  # al céntimo es 237,51 (ADR 003 §3.d.1).
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Redondeo_Unico_De_Los_Dos_Tramos:
  definition result.donation_amount equals $1,000.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $237.50
```

## Letra r) — el tope del 30 por 100 de la base liquidable

```catala
#[test]
declaration scope Test_W2CV14_R_Tope_De_La_Base_Muerde:
  # Art. 4.Dos: donación de 1.000,00 con un tope de 300,00 → base 300,00 → 50,00 + 12,50.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Tope_De_La_Base_Muerde:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $300.00
  assertion result.valencian_language_donations_deduction = $62.50
```

```catala
#[test]
declaration scope Test_W2CV14_R_Tope_De_La_Base_Cero:
  # Un tope de 0,00 deja la base en cero aunque la donación sea positiva.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Tope_De_La_Base_Cero:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $0
  assertion result.valencian_language_donations_deduction = $0.00
```

## Clase `negative_money` de la letra r)

```catala
#[test]
declaration scope Test_W2CV14_R_Donacion_Negativa_Sin_Deduccion:
  # Una donación negativa está fuera de dominio del llamador (ADR 003 §4.4): el 25 por 100 de un
  # importe negativo restaría de la cuota, de modo que la base se acota en $0 (ADR 003 §4.1).
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Donacion_Negativa_Sin_Deduccion:
  definition result.donation_amount equals -$1,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.valencian_language_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_R_Tope_Negativo_Sin_Deduccion:
  # Un tope negativo tampoco tiene encaje: la base se acota en $0.
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction
scope Test_W2CV14_R_Tope_Negativo_Sin_Deduccion:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals -$500.00
  assertion result.valencian_language_donations_deduction = $0.00
```

## Letra s) — el 25 por 100 general y el 20 por 100 de los primeros 250 euros

```catala
#[test]
declaration scope Test_W2CV14_S_Valor_Cero_Sin_Deduccion:
  # Art. 4.Uno.s).1: sin valor donado no hay base para el 25 por 100.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Valor_Cero_Sin_Deduccion:
  definition result.donation_or_loan_value equals $0
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Valor_Un_Centimo_Sin_Deduccion:
  # El 25 % de un céntimo son 0,0025 euros: no alcanza el céntimo.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Valor_Un_Centimo_Sin_Deduccion:
  definition result.donation_or_loan_value equals $0.01
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Sin_Deduccion_Estatal_Todo_Al_25:
  # Sin la deducción del art. 68.3.a) LIRPF el 25 por 100 alcanza a los 250,00 euros enteros, sin
  # tramo preferente: 25 % × 250,00 = 62,50 y no los 50,00 del 20 por 100.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Sin_Deduccion_Estatal_Todo_Al_25:
  definition result.donation_or_loan_value equals $250.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $62.50
```

```catala
#[test]
declaration scope Test_W2CV14_S_Con_Deduccion_Estatal_Primeros_250_Al_20:
  # Con la deducción del art. 68.3.a) LIRPF los primeros 250 euros van al 20 por 100 y el resto al
  # 25: 50,00 + 187,50.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Con_Deduccion_Estatal_Primeros_250_Al_20:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $237.50
```

```catala
#[test]
declaration scope Test_W2CV14_S_Sin_Deduccion_Estatal_Base_De_1_000:
  # Sin la deducción estatal el 25 por 100 de 1.000,00 son 250,00, frente a los 237,50 del supuesto
  # con tramo preferente: el booleano cambia el importe.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Sin_Deduccion_Estatal_Base_De_1_000:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Frontera_250_U_Menos:
  # Valor 249,99 con la deducción estatal: 20 % × 249,99 = 49,998 → 50,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Frontera_250_U_Menos:
  definition result.donation_or_loan_value equals $249.99
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Frontera_250_U:
  # Valor 250,00 exactos con la deducción estatal: 50,00 del primer tramo y cero del resto.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Frontera_250_U:
  definition result.donation_or_loan_value equals $250.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Frontera_250_U_Mas:
  # Valor 250,01: el céntimo de más va al 25 por 100 —50,0025— y el total no mueve el céntimo.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Frontera_250_U_Mas:
  definition result.donation_or_loan_value equals $250.01
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

## Letra s) — el límite del valor normal de mercado (número 3)

```catala
#[test]
declaration scope Test_W2CV14_S_Valor_De_Mercado_Muerde:
  # Art. 4.Uno.s).3: «tendrá como límite máximo el valor normal en el mercado». Valor 1.000,00 y
  # mercado 400,00 → base 400,00 → 25 % × 400,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Valor_De_Mercado_Muerde:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $400.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Valor_De_Mercado_En_La_Frontera_250:
  # El límite de mercado deja los 250 euros exactos en el tramo del 20 por 100: 50,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Valor_De_Mercado_En_La_Frontera_250:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Valor_De_Mercado_Justo_Encima_De_250:
  # Mercado 250,01 con tramo preferente: 50,00 + 25 % × 0,01 = 50,0025 → 50,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Valor_De_Mercado_Justo_Encima_De_250:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $250.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

## Letra s) — el tope del 30 por 100 y la clase `negative_money`

```catala
#[test]
declaration scope Test_W2CV14_S_Tope_De_La_Base_Muerde:
  # Art. 4.Dos: valor y mercado de 10.000,00 con un tope de 750,00 → 25 % × 750,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Tope_De_La_Base_Muerde:
  definition result.donation_or_loan_value equals $10,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $750.00
  assertion result.cultural_patronage_donations_deduction = $187.50
```

```catala
#[test]
declaration scope Test_W2CV14_S_Redondeo_Unico:
  # 25 % × 1.000,03 = 250,0075: un solo redondeo al céntimo, mitad al alza → 250,01 (ADR 003 §3.d.1).
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Redondeo_Unico:
  definition result.donation_or_loan_value equals $1,000.03
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $250.01
```

```catala
#[test]
declaration scope Test_W2CV14_S_Valor_Negativo_Sin_Deduccion:
  # Un valor negativo está fuera de dominio del llamador: la base se acota en $0 (ADR 003 §4.1).
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Valor_Negativo_Sin_Deduccion:
  definition result.donation_or_loan_value equals -$2,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $10,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_S_Valor_De_Mercado_Negativo_Sin_Deduccion:
  # Un valor normal de mercado negativo deja la base en cero, aunque el valor donado sea positivo.
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction
scope Test_W2CV14_S_Valor_De_Mercado_Negativo_Sin_Deduccion:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals -$500.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

## Apartado Dos — el tope del 30 por 100 de la base liquidable

```catala
#[test]
declaration scope Test_W2CV14_Dos_Base_Cero_Sin_Tope:
  # Art. 4.Dos: sin base liquidable el tope es cero.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Base_Cero_Sin_Tope:
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $0
  assertion result.donations_base_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Base_De_Un_Centimo_Sin_Tope:
  # El 30 % de un céntimo son 0,003 euros y no llega al céntimo.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Base_De_Un_Centimo_Sin_Tope:
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $0
  assertion result.donations_base_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Base_De_Tres_Centimos:
  # 30 % × 0,03 = 0,009: el único redondeo al céntimo da 0,01.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Base_De_Tres_Centimos:
  definition result.general_taxable_base equals $0.03
  definition result.savings_taxable_base equals $0
  assertion result.donations_base_limit = $0.01
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Tipo_30_U_Menos:
  # Base 333,30 → 30 % = 99,99.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Tipo_30_U_Menos:
  definition result.general_taxable_base equals $333.30
  definition result.savings_taxable_base equals $0
  assertion result.donations_base_limit = $99.99
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Tipo_30_U:
  # Base 333,33 → 30 % = 99,999 → 100,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Tipo_30_U:
  definition result.general_taxable_base equals $333.33
  definition result.savings_taxable_base equals $0
  assertion result.donations_base_limit = $100.00
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Tipo_30_U_Mas:
  # Base 333,36 → 30 % = 100,008 → 100,01.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Tipo_30_U_Mas:
  definition result.general_taxable_base equals $333.36
  definition result.savings_taxable_base equals $0
  assertion result.donations_base_limit = $100.01
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Suma_De_Las_Dos_Bases:
  # «La base liquidable del contribuyente» es la suma de la general y la del ahorro:
  # 30 % × (10.000,00 + 5.000,00) = 4.500,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Suma_De_Las_Dos_Bases:
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.donations_base_limit = $4,500.00
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Redondeo_Unico_De_La_Base:
  # Base 1.000,03 → 30 % = 300,009: se compone en `decimal` y se redondea una sola vez → 300,01
  # (ADR 003 §3.d.1), no 300,00.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Redondeo_Unico_De_La_Base:
  definition result.general_taxable_base equals $0
  definition result.savings_taxable_base equals $1,000.03
  assertion result.donations_base_limit = $300.01
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Base_Negativa_Sin_Tope:
  # Los arts. 48.a y 50.3 LIRPF conservan el signo de las bases (clase `negative_money`): el 30 %
  # de una base negativa no deja base que limitar y el tope se acota en $0 (ADR 003 §4.1).
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Base_Negativa_Sin_Tope:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $0
  assertion result.donations_base_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2CV14_Dos_Suma_Negativa_Sin_Tope:
  # Una base del ahorro negativa que se come la general deja la suma en negativo y el tope en $0.
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit
scope Test_W2CV14_Dos_Suma_Negativa_Sin_Tope:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals -$5,000.00
  assertion result.donations_base_limit = $0.00
```
