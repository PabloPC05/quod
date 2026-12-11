> Using Murcia_donations_deductions

# Tests de frontera — W2-MU-05. Deducciones por donaciones del art. 1.Dos de Murcia

Los dos umbrales del ticket son el 50 por 100 de los números 1.a) y 2.a) y el 15 por 100 del número
3. Un tipo único sobre una base no tiene un umbral propio que probar en `u-0.01`/`u`/`u+0.01`: la
frontera la fija la base sobre la que se aplica, y el apartado Dos tiene dos. En las donaciones
dinerarias (números 1 y 2) la base se minora «en las cantidades que constituyan la base de deducción»
en la deducción estatal (números 1.d y 2.d), así que la frontera está donde esa minoración deja la
base en cero: base estatal en `donación − 0,01`, en `donación` y en `donación + 0,01`. En la donación
de bienes (número 3) el techo es «el valor normal en el mercado del bien», y la frontera está en
`valor contable − 0,01`, `valor contable` y `valor contable + 0,01` del valor de mercado. Las dos
deducciones dinerarias se prueban además en `$0` y `$0.01` de donación.

Las cuatro entradas del contrato son:

- `donations_to_cultural_patronage` / `donations_to_biosanitary_research`: art. 1.Dos.1.a)-1.c) y
  2.a)-2.c), la donación dineraria pura y simple ya calificada por el llamador —titular de un
  proyecto del art. 3 de la Ley de Mecenazgo murciana con destino a la protección del patrimonio
  cultural o a la promoción de actividades artísticas, sociales, científico-tecnológicas y
  medioambientales, o entidad de las letras 1.º y 2.º del número 2.c) con destino a la investigación
  biosanitaria de la Ley 4/1994—.
- `state_donation_deduction_base`: art. 1.Dos.1.d) y 2.d), la base de la deducción estatal por
  donativos del art. 68.3 LIRPF que el contribuyente aplica por las mismas cantidades.
- `donated_asset_book_value`, `donated_asset_patrimonial_value` y `donated_asset_market_value`:
  art. 1.Dos.3, párrafos segundo y tercero, el valor contable del bien donado, el valor del Impuesto
  sobre el Patrimonio que lo sustituye «en su defecto» y el valor normal en el mercado del bien.
- `regional_patronage_tax_credit_applied`: art. 1.Dos.4, el hecho de que el contribuyente aplique el
  crédito fiscal del art. 12 de la Ley de Mecenazgo murciana, que hace incompatibles las tres
  deducciones.

Clase de entrada del ticket: `negative_money`, que se cubre con donaciones, valores del bien y valores
de mercado en negativo, que no pueden convertirse en una minoración de cuota negativa (ADR 003 §4.1).
Ninguno de los tres *scopes* divide ni prorratea, así que no hay `zero_divisor` que blindar: los ceros
que colapsan los productos son el de la base de la deducción y el del valor del bien, y se prueban en
`$0` y `$0.01`.

Los importes esperados están calculados a mano desde el art. 1.Dos de la Ley 22/2009 y su texto
refundido murciano, sin ejecutar el módulo: `50 % × max(0; donación − base estatal)` en los números 1 y
2, y `15 % × min(valor contable o patrimonial; valor de mercado)` en el número 3, con un solo redondeo
al céntimo por importe legal (ADR 003 §3.d.1).

## Donación dineraria en cero y en un céntimo

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Donacion_Cero_Sin_Deduccion:
  # Art. 1.Dos.1.a): sin cantidades donadas no hay base de deducción, por mucha base estatal que se
  # minore: el 50 % de $0 es $0.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Donacion_Cero_Sin_Deduccion:
  definition result.donations_to_cultural_patronage equals $0
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Donacion_Un_Centimo:
  # Art. 1.Dos.1.a): el 50 % de un céntimo son 0,005 euros, que se redondean al céntimo más próximo
  # con la mitad al alza (ADR 003 §3.d): la deducción es 0,01.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Donacion_Un_Centimo:
  definition result.donations_to_cultural_patronage equals $0.01
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Donacion_Cero_Sin_Deduccion:
  # Art. 1.Dos.2.a): la misma frontera inferior en la deducción por investigación biosanitaria.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Donacion_Cero_Sin_Deduccion:
  definition result.donations_to_biosanitary_research equals $0
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Donacion_Un_Centimo:
  # Art. 1.Dos.2.a): 0,005 euros del 50 % de un céntimo, redondeados a 0,01.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Donacion_Un_Centimo:
  definition result.donations_to_biosanitary_research equals $0.01
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.01
```

## El 50 por 100 sin minoración: la base es la donación entera

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Base_Integra:
  # Art. 1.Dos.1.a): 1.000,00 × 50 % = 500,00 cuando el contribuyente no aplica la deducción estatal
  # y la base no se minora.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Base_Integra:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Base_Integra:
  # Art. 1.Dos.2.a): 2.500,00 × 50 % = 1.250,00.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Base_Integra:
  definition result.donations_to_biosanitary_research equals $2,500.00
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $1,250.00
```

## La minoración del art. 1.Dos.1.d): la base estatal deja la base en cero

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Minoracion_U_Menos:
  # u-0.01: base estatal de 999,99 sobre una donación de 1.000,00 deja 0,01 de base autonómica; el
  # 50 % son 0,005, que se redondean a 0,01. La minoración es casi total y la deducción no llega al
  # céntimo entero.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Minoracion_U_Menos:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $999.99
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Minoracion_U:
  # u: base estatal de 1.000,00, igual que la donación; la base de deducción autonómica es $0 y la
  # deducción es cero aunque la donación sea de mil euros.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Minoracion_U:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Minoracion_U_Mas:
  # u+0.01: una base estatal de 1.000,01 supera la donación en un céntimo; la minoración no deja base
  # negativa (ADR 003 §4.1) y la deducción es cero, no -0,01.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Minoracion_U_Mas:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $1,000.01
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Minoracion_U_Menos:
  # u-0.01 en el número 2.d): base estatal de 2.499,99 sobre 2.500,00 donados deja 0,01 de base y
  # 0,005 de deducción, redondeados a 0,01.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Minoracion_U_Menos:
  definition result.donations_to_biosanitary_research equals $2,500.00
  definition result.state_donation_deduction_base equals $2,499.99
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Minoracion_U:
  # u: base estatal de 2.500,00, igual que la donación; la base autonómica es $0.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Minoracion_U:
  definition result.donations_to_biosanitary_research equals $2,500.00
  definition result.state_donation_deduction_base equals $2,500.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Minoracion_U_Mas:
  # u+0.01: base estatal de 2.500,01; la base de deducción se acota en $0 y la deducción es cero.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Minoracion_U_Mas:
  definition result.donations_to_biosanitary_research equals $2,500.00
  definition result.state_donation_deduction_base equals $2,500.01
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.00
```

## El 15 por 100: valor contable, valor patrimonial «en su defecto» y techo de mercado

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Valor_Contable:
  # Art. 1.Dos.3: valor contable de 10.000,00, por debajo del valor normal en el mercado de
  # 20.000,00; la base es 10.000,00 y el 15 % son 1.500,00.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Valor_Contable:
  definition result.donated_asset_book_value equals $10,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $20,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_En_Defecto_Valor_Patrimonial:
  # Art. 1.Dos.3, párrafo segundo: sin valor contable, la base es el valor del Impuesto sobre el
  # Patrimonio, 8.000,00, y el 15 % son 1.200,00.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_En_Defecto_Valor_Patrimonial:
  definition result.donated_asset_book_value equals $0
  definition result.donated_asset_patrimonial_value equals $8,000.00
  definition result.donated_asset_market_value equals $20,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Sin_Valor_Alguno:
  # Art. 1.Dos.3: ni valor contable ni valor patrimonial dejan base de deducción; el 15 % de $0 es
  # $0 aunque el bien tenga un valor de mercado de 50.000,00.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Sin_Valor_Alguno:
  definition result.donated_asset_book_value equals $0
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $50,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Mercado_U_Menos:
  # u-0.01 del techo: valor de mercado de 9.999,99 frente a un valor contable de 10.000,00; la base
  # se queda en 9.999,99 y el 15 % son 1.499,9985, que se redondean a 1.500,00.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Mercado_U_Menos:
  definition result.donated_asset_book_value equals $10,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $9,999.99
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Mercado_U:
  # u: valor de mercado de 10.000,00, igual que el valor contable; el techo no muerde y la base es
  # 10.000,00, con 1.500,00 de deducción.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Mercado_U:
  definition result.donated_asset_book_value equals $10,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $10,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Mercado_U_Mas:
  # u+0.01: valor de mercado de 10.000,01 por encima del valor contable; el techo no muerde y la base
  # sigue siendo el valor contable, con 1.500,00 de deducción.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Mercado_U_Mas:
  definition result.donated_asset_book_value equals $10,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $10,000.01
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Techo_Muerde:
  # Art. 1.Dos.3, párrafo tercero: el valor normal en el mercado acota la base, no la deducción. Con
  # un valor contable de 10.000,00 y un mercado de 4.000,00 la base es 4.000,00 y la deducción
  # 600,00, no el 15 % de 10.000,00.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Techo_Muerde:
  definition result.donated_asset_book_value equals $10,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $4,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $600.00
```

## Redondeo único de cada importe legal

```catala
#[test]
declaration scope Test_W2MU05_Redondeo_A_La_Baja:
  # 2.000,01 × 50 % = 1.000,005 se convierte en 1.000,01 al céntimo más próximo con la mitad al alza
  # (ADR 003 §3.d); con 2.000,02 la mitad desaparece y el 50 % es 1.000,01 exacto.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Redondeo_A_La_Baja:
  definition result.donations_to_cultural_patronage equals $2,000.02
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $1,000.01
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Redondeo_Al_Alza:
  # 1.000,10 × 15 % = 150,015: la fracción de céntimo supera la mitad y la deducción es 150,02, con
  # un solo redondeo y sin truncar (ADR 003 §3.d.1 y §3.e.1).
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Redondeo_Al_Alza:
  definition result.donated_asset_book_value equals $1,000.10
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $20,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $150.02
```

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Redondeo_Al_Alza:
  # 1.000,03 × 50 % = 500,015, que se redondea a 500,02 una sola vez.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Redondeo_Al_Alza:
  definition result.donations_to_cultural_patronage equals $1,000.03
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $500.02
```

## Art. 1.Dos.4: el crédito fiscal de la Ley de Mecenazgo anula la deducción

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Credito_Fiscal_Aplicado:
  # Art. 1.Dos.4: la deducción es incompatible con el crédito fiscal del art. 12 de la Ley de
  # Mecenazgo, así que con el mismo donativo que da 500,00 sin crédito, aplicándolo es $0.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Credito_Fiscal_Aplicado:
  definition result.donations_to_cultural_patronage equals $1,000.00
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.cultural_patronage_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Credito_Fiscal_Aplicado:
  # Art. 1.Dos.4: ídem en la deducción por investigación biosanitaria, que sin crédito daría 1.250,00.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Credito_Fiscal_Aplicado:
  definition result.donations_to_biosanitary_research equals $2,500.00
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.biosanitary_research_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Credito_Fiscal_Aplicado:
  # Art. 1.Dos.4: ídem en la donación de bienes, que sin crédito daría 1.500,00.
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Credito_Fiscal_Aplicado:
  definition result.donated_asset_book_value equals $10,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $20,000.00
  definition result.regional_patronage_tax_credit_applied equals true
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

## Clase `negative_money`: ninguna minoración negativa (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2MU05_Mecenazgo_Donacion_Negativa_Sin_Deduccion:
  # Una donación negativa está fuera de dominio del llamador (ADR 003 §4.4) y no puede restar de la
  # cuota: la base se acota en $0 y la deducción es $0.
  output result scope Murcia_donations_deductions.MurciaCulturalPatronageDonationDeduction
scope Test_W2MU05_Mecenazgo_Donacion_Negativa_Sin_Deduccion:
  definition result.donations_to_cultural_patronage equals -$1,000.00
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_patronage_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Biosanitaria_Donacion_Negativa_Sin_Deduccion:
  # Ídem en el número 2.a): el 50 % de una donación negativa tampoco puede minorar la cuota.
  output result scope Murcia_donations_deductions.MurciaBiosanitaryResearchDonationDeduction
scope Test_W2MU05_Biosanitaria_Donacion_Negativa_Sin_Deduccion:
  definition result.donations_to_biosanitary_research equals -$2,500.00
  definition result.state_donation_deduction_base equals $0
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.biosanitary_research_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Valor_Contable_Negativo:
  # Un valor contable negativo no elige la rama del valor contable ni resta cuota: pasa al valor
  # patrimonial, que aquí es $0, y la deducción es $0 pese al valor de mercado (ADR 003 §4.1).
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Valor_Contable_Negativo:
  definition result.donated_asset_book_value equals -$1,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals $20,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU05_Bienes_Mercado_Negativo_Sin_Deduccion:
  # Art. 1.Dos.3, párrafo tercero: un valor normal en el mercado negativo acota la base en $0 y la
  # deducción es $0, nunca negativa (ADR 003 §4.1).
  output result scope Murcia_donations_deductions.MurciaCulturalHeritageAssetDonationDeduction
scope Test_W2MU05_Bienes_Mercado_Negativo_Sin_Deduccion:
  definition result.donated_asset_book_value equals $5,000.00
  definition result.donated_asset_patrimonial_value equals $0
  definition result.donated_asset_market_value equals -$1,000.00
  definition result.regional_patronage_tax_credit_applied equals false
  assertion result.cultural_heritage_asset_donation_deduction = $0.00
```
