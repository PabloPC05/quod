> Using LaRioja_patronage_and_heritage_deductions

# Tests de frontera — W2-LR-11. Deducciones por mecenazgo y por el patrimonio histórico, con su límite conjunto y el del 30 % (art. 32.14, 32.15 y 32.16)

Cubre los umbrales del ticket que el módulo aplica de verdad: el **límite conjunto de 500,00 euros**
del art. 32.14.c) sobre la suma de las letras a) y b), los **topes individuales de 500,00 euros** de
los arts. 32.14.d), 32.14.e) y 32.15, y el **30 por 100 de la cuota íntegra autonómica** del
art. 32.14.g), junto con el suelo de la cuota líquida autonómica del art. 32.16.

Los importes esperados están calculados a mano desde el texto fijado, sin ejecutar el módulo, con la
regla de redondeo único del ADR 003 §3.d.1: el tipo se aplica en `decimal` sobre la base y la
conversión a `money` se hace una sola vez. Un tipo del 15 por 100 solo da un importe exacto cuando la
base es múltiplo de 20 euros (0,15 × 20 = 3,00) y un tipo del 20 por 100 cuando es múltiplo de 5
euros; por eso las bases de las fronteras no son redondas y se justifican en cada caso.

El umbral de **300.000,00 euros** del art. 32.14.d) mide los fondos propios de la empresa cultural
receptora, no la donación, y la `catala-metadata` congelada no recibe ese dato: llega resuelto como
calificación del llamador (decisión 6 del módulo). Los tres puntos de su frontera —299.999,99,
300.000,00 y 300.000,01 euros— se prueban como base de la donación, que es donde el módulo sí los ve,
y el resultado es el mismo tope de 500,00 euros en los tres: el 20 por 100 agota el tope mucho antes
del umbral.

Clases de entrada del ticket, `negative_money` y `empty_and_singleton_list`: importes negativos en
las bases y en las listas de deducciones —que nunca producen una minoración negativa (ADR 003
§4.1)—, y las listas de deducciones vacía y de un solo elemento, que son los dos extremos del
recorrido de `Decimal.sum` en `LaRiojaPatronageDeductionsLimit`.

El módulo no divide ni prorratea entre cotitulares, por meses o por miembros de una unidad familiar
(decisión 12), así que no hay divisor que probar a cero: los ceros que colapsan los productos son las
bases de cada deducción, que se prueban en `$0` y `$0.01`, y la cuota íntegra de la que salen los dos
techos, que se prueba también en `$0` y `$0.01`.

## 1. Art. 32.14.a) y b) — las dos deducciones del 15 por 100 y su límite conjunto de 500 euros

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Sin_Donaciones:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Sin_Donaciones:
  # Base de la deducción en cero: sin donaciones no hay cantidad sobre la que aplicar el 15 por 100
  # de ninguna de las dos letras, y el límite conjunto no tiene nada que acotar.
  definition result.promotion_donations equals $0
  definition result.heritage_donations equals $0
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Un_Centimo:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Un_Centimo:
  # Base de la deducción en un céntimo: el 15 por 100 de 0,01 son 0,0015 euros, que no llegan al
  # céntimo; las dos letras dan cero.
  definition result.promotion_donations equals $0.01
  definition result.heritage_donations equals $0.01
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Donaciones_Negativas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Donaciones_Negativas:
  # Clase `negative_money`: una donación negativa es un dato fuera de dominio del llamador y no puede
  # convertirse en una minoración negativa de la cuota; las dos salidas se acotan en $0 (ADR 003
  # §4.1).
  definition result.promotion_donations equals -$1,000.00
  definition result.heritage_donations equals -$1,000.00
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Letra_A_Negativa:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Letra_A_Negativa:
  # Clase `negative_money` en una sola letra: la a) se acota en cero y no arrastra a la b), que se
  # calcula entera porque la suma de las dos no llega al límite conjunto.
  definition result.promotion_donations equals -$1,000.00
  definition result.heritage_donations equals $2,000.00
  assertion result.promotion_donations_deduction = $0.00
  assertion result.heritage_patronage_donations_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Limite_Conjunto_U_Menos:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Limite_Conjunto_U_Menos:
  # Frontera `u - 0,01` del límite conjunto: 1.000,00 al 15 por 100 dan 150,00 y 2.333,26 al 15 por
  # 100 dan 349,989, es decir 499,989 en total. La suma no llega a 500,00 y las dos letras se
  # publican enteras: 150,00 y 349,99.
  definition result.promotion_donations equals $1,000.00
  definition result.heritage_donations equals $2,333.26
  assertion result.promotion_donations_deduction = $150.00
  assertion result.heritage_patronage_donations_deduction = $349.99
```

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Limite_Conjunto_U:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Limite_Conjunto_U:
  # Frontera `u` del límite conjunto: 1.000,00 dan 150,00 y 2.333,33 dan 349,9995, que en total son
  # 499,9995 y no superan los 500,00 del art. 32.14.c). La segunda letra se redondea una sola vez, a
  # 350,00, de modo que las dos suman exactamente el límite sin que el tope muerda (decisión 4).
  definition result.promotion_donations equals $1,000.00
  definition result.heritage_donations equals $2,333.33
  assertion result.promotion_donations_deduction = $150.00
  assertion result.heritage_patronage_donations_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Limite_Conjunto_U_Mas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Limite_Conjunto_U_Mas:
  # Frontera `u + 0,01`: 2.333,40 al 15 por 100 dan 350,01 y la suma, 500,01, supera el límite
  # conjunto por un céntimo. La letra a) se aplica entera (150,00) y la b) solo el resto, 350,00.
  definition result.promotion_donations equals $1,000.00
  definition result.heritage_donations equals $2,333.40
  assertion result.promotion_donations_deduction = $150.00
  assertion result.heritage_patronage_donations_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2LR11_Mecenazgo_Letra_A_Agota_El_Limite:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDonationsDeduction

scope Test_W2LR11_Mecenazgo_Letra_A_Agota_El_Limite:
  # El límite conjunto acota la suma, no cada letra: 10.000,00 al 15 por 100 son 1.500,00 y la letra
  # a) consume sola los 500,00 del art. 32.14.c), de modo que la b) —150,00 sin tope— queda a cero
  # (decisión 3).
  definition result.promotion_donations equals $10,000.00
  definition result.heritage_donations equals $1,000.00
  assertion result.promotion_donations_deduction = $500.00
  assertion result.heritage_patronage_donations_deduction = $0.00
```

## 2. Art. 32.14.d) — 20 por 100 a empresas culturales, con el tope de 500 euros

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Sin_Donaciones:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Sin_Donaciones:
  # Base de la deducción en cero: ninguna cantidad donada, ninguna deducción.
  definition result.donations_to_cultural_companies equals $0
  assertion result.cultural_companies_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Un_Centimo:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Un_Centimo:
  # Base de la deducción en un céntimo: el 20 por 100 de 0,01 son 0,002 euros y la deducción es cero.
  definition result.donations_to_cultural_companies equals $0.01
  assertion result.cultural_companies_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Donacion_Negativa:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Donacion_Negativa:
  # Clase `negative_money`: la donación negativa se acota en $0 y no minora la cuota (ADR 003 §4.1).
  definition result.donations_to_cultural_companies equals -$1,000.00
  assertion result.cultural_companies_donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Tope_U_Menos:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Tope_U_Menos:
  # Frontera `u - 0,01` del tope de 500,00 euros: 2.499,95 al 20 por 100 dan 499,99, un céntimo por
  # debajo del límite del art. 32.14.d).
  definition result.donations_to_cultural_companies equals $2,499.95
  assertion result.cultural_companies_donations_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Tope_U:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Tope_U:
  # Frontera `u`: 2.500,00 al 20 por 100 dan exactamente los 500,00 euros del tope, que no se
  # supera y se aplica entero.
  definition result.donations_to_cultural_companies equals $2,500.00
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Tope_U_Mas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Tope_U_Mas:
  # Frontera `u + 0,01`: 2.500,05 al 20 por 100 dan 500,01 y el tope devuelve la deducción a 500,00.
  definition result.donations_to_cultural_companies equals $2,500.05
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Umbral_300000_U_Menos:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Umbral_300000_U_Menos:
  # Frontera `u - 0,01` del umbral de 300.000,00 euros de fondos propios del art. 32.14.d), probada
  # en la base de la donación porque los fondos propios son una calificación del llamador (decisión
  # 6): una donación de 299.999,99 euros da 59.999,998 de deducción y el tope la deja en 500,00.
  definition result.donations_to_cultural_companies equals $299,999.99
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Umbral_300000_U:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Umbral_300000_U:
  # Frontera `u` del umbral: una donación de 300.000,00 euros da 60.000,00 de deducción y el tope la
  # deja igualmente en 500,00.
  definition result.donations_to_cultural_companies equals $300,000.00
  assertion result.cultural_companies_donations_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR11_Empresas_Culturales_Umbral_300000_U_Mas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaCulturalCompaniesDonationsDeduction

scope Test_W2LR11_Empresas_Culturales_Umbral_300000_U_Mas:
  # Frontera `u + 0,01` del umbral: 300.000,01 euros dan 60.000,002 de deducción y el tope la deja en
  # 500,00. El módulo no distingue los dos lados del umbral porque el umbral no es suyo.
  definition result.donations_to_cultural_companies equals $300,000.01
  assertion result.cultural_companies_donations_deduction = $500.00
```

## 3. Art. 32.14.e) — 20 por 100 de la valoración de los bienes culturales, con el tope de 500 euros

```catala
#[test]
declaration scope Test_W2LR11_Autores_Sin_Valoracion:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_W2LR11_Autores_Sin_Valoracion:
  # Base de la deducción en cero: sin bienes culturales donados no hay valoración que deducir.
  definition result.cultural_goods_valuation equals $0
  assertion result.authors_cultural_goods_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Autores_Un_Centimo:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_W2LR11_Autores_Un_Centimo:
  # Base de la deducción en un céntimo: el 20 por 100 de 0,01 son 0,002 euros y la deducción es cero.
  definition result.cultural_goods_valuation equals $0.01
  assertion result.authors_cultural_goods_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Autores_Valoracion_Negativa:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_W2LR11_Autores_Valoracion_Negativa:
  # Clase `negative_money`: una valoración negativa es un dato fuera de dominio y la deducción se
  # acota en $0 (ADR 003 §4.1).
  definition result.cultural_goods_valuation equals -$1,000.00
  assertion result.authors_cultural_goods_donation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Autores_Tope_U_Menos:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_W2LR11_Autores_Tope_U_Menos:
  # Frontera `u - 0,01` del tope: una valoración de 2.499,95 euros da 499,99, un céntimo por debajo
  # del límite de 500,00 euros del art. 32.14.e).
  definition result.cultural_goods_valuation equals $2,499.95
  assertion result.authors_cultural_goods_donation_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2LR11_Autores_Tope_U:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_W2LR11_Autores_Tope_U:
  # Frontera `u`: una valoración de 2.500,00 euros da exactamente 500,00 euros.
  definition result.cultural_goods_valuation equals $2,500.00
  assertion result.authors_cultural_goods_donation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR11_Autores_Tope_U_Mas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaAuthorsCulturalGoodsDonationDeduction

scope Test_W2LR11_Autores_Tope_U_Mas:
  # Frontera `u + 0,01`: 2.500,05 euros dan 500,01 de deducción y el tope la devuelve a 500,00.
  definition result.cultural_goods_valuation equals $2,500.05
  assertion result.authors_cultural_goods_donation_deduction = $500.00
```

## 4. Art. 32.15 — 15 por 100 de las cantidades destinadas al patrimonio histórico, con el tope de 500 euros

```catala
#[test]
declaration scope Test_W2LR11_Patrimonio_Sin_Cantidades:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_W2LR11_Patrimonio_Sin_Cantidades:
  # Base de la deducción en cero: sin cantidades destinadas no hay nada que deducir.
  definition result.conservation_amounts equals $0
  assertion result.heritage_conservation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Patrimonio_Un_Centimo:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_W2LR11_Patrimonio_Un_Centimo:
  # Base de la deducción en un céntimo: el 15 por 100 de 0,01 son 0,0015 euros y la deducción es cero.
  definition result.conservation_amounts equals $0.01
  assertion result.heritage_conservation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Patrimonio_Cantidades_Negativas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_W2LR11_Patrimonio_Cantidades_Negativas:
  # Clase `negative_money`: unas cantidades destinadas negativas se acotan en $0 y no minoran la
  # cuota (ADR 003 §4.1).
  definition result.conservation_amounts equals -$1,000.00
  assertion result.heritage_conservation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Patrimonio_Tope_U_Menos:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_W2LR11_Patrimonio_Tope_U_Menos:
  # Frontera `u - 0,01` del tope: 3.333,26 al 15 por 100 dan 499,989, es decir 499,99, un céntimo
  # por debajo de los 500,00 euros del art. 32.15.
  definition result.conservation_amounts equals $3,333.26
  assertion result.heritage_conservation_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2LR11_Patrimonio_Tope_U:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_W2LR11_Patrimonio_Tope_U:
  # Frontera `u`: 3.333,33 al 15 por 100 dan 499,9995, que redondeados una sola vez son exactamente
  # los 500,00 euros del tope.
  definition result.conservation_amounts equals $3,333.33
  assertion result.heritage_conservation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR11_Patrimonio_Tope_U_Mas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaHeritageConservationDeduction

scope Test_W2LR11_Patrimonio_Tope_U_Mas:
  # Frontera `u + 0,01`: 3.333,40 al 15 por 100 dan 500,01 y el tope devuelve la deducción a 500,00.
  definition result.conservation_amounts equals $3,333.40
  assertion result.heritage_conservation_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR11_Section14_30_Percent_Does_Not_Limit_Section15:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit
scope Test_W2LR11_Section14_30_Percent_Does_Not_Limit_Section15:
  # ADR 009 §4: con cuota íntegra de 1.000,00, el apartado 14 se limita a 300,00 por el 30 %,
  # mientras que los 250,00 del apartado 15 se suman después y no reciben ese tope.
  definition result.regional_gross_tax equals $1,000.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$400.00]
  definition result.section_15_deduction equals $250.00
  assertion result.section_14_deductions_total = $300.00
  assertion result.patronage_and_heritage_deductions_total = $550.00
```

## 5. Arts. 32.14.g) y 32.16 — el 30 por 100 de la cuota íntegra y el suelo de la cuota líquida

```catala
#[test]
declaration scope Test_W2LR11_Limite_Listas_Vacias:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Listas_Vacias:
  # Clase `empty_and_singleton_list`, extremo vacío: sin deducciones autonómicas ni deducciones de
  # los apartados 14 y 15, `Decimal.sum` de una lista vacía es cero y el techo del 30 por 100 se
  # publica igualmente: el 30 por 100 de 10.000,00 son 3.000,00 y la cuota líquida disponible es la
  # cuota íntegra entera.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals []
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Lista_Unitaria:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Lista_Unitaria:
  # Clase `empty_and_singleton_list`, extremo de un solo elemento: una deducción de 500,00 euros que
  # cabe entera bajo el techo de 3.000,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $500.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Treinta_U_Menos:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Treinta_U_Menos:
  # Frontera `u - 0,01` del 30 por 100: con una cuota íntegra de 10.000,00 el límite del art.
  # 32.14.g) son 3.000,00 y una deducción de 2.999,99 cabe entera.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$2,999.99]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $2,999.99
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Treinta_U:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Treinta_U:
  # Frontera `u`: una deducción de exactamente 3.000,00 contra un límite de 3.000,00. El art.
  # 32.14.g) dice «no podrá exceder», así que el importe igual al techo se aplica entero (ADR 003
  # §1.1, fila «no exceda U»).
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$3,000.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $3,000.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Treinta_U_Mas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Treinta_U_Mas:
  # Frontera `u + 0,01`: una deducción de 3.000,01 supera el 30 por 100 de la cuota íntegra y el
  # tope la devuelve a 3.000,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$3,000.01]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $3,000.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Sobre_La_Cuota_Integra:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Sobre_La_Cuota_Integra:
  # El 30 por 100 se mide sobre la cuota íntegra autonómica y no sobre la base liquidable ni sobre la
  # suma de deducciones (decisión 8): 4.000,00 de deducciones contra un techo de 3.000,00 quedan en
  # 3.000,00.
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$4,000.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $3,000.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Cuota_Liquida_Muerde:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Cuota_Liquida_Muerde:
  # Art. 32.16: la cuota líquida disponible manda cuando es menor que el 30 por 100. Con una cuota
  # íntegra de 1.000,00 y 900,00 euros de otras deducciones autonómicas quedan 100,00 de cuota
  # líquida, de modo que una deducción de 250,00 se reduce a 100,00 aunque el 30 por 100 sea 300,00.
  definition result.regional_gross_tax equals $1,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals [$900.00]
  definition result.section_14_deductions equals [$250.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $100.00
  assertion result.patronage_deductions_limit = $100.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Cuota_Liquida_Agotada:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Cuota_Liquida_Agotada:
  # Art. 32.16: si las demás deducciones agotan la cuota íntegra, la cuota líquida disponible es cero
  # y no queda nada que aplicar.
  definition result.regional_gross_tax equals $1,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals [$1,000.00]
  definition result.section_14_deductions equals [$250.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Cuota_Liquida_Negativa:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Cuota_Liquida_Negativa:
  # Art. 32.16: si las demás deducciones ya dejan la cuota líquida en negativo (dato fuera de
  # dominio del llamador), el suelo del art. 32.16 la deja en $0 y estas deducciones no pueden
  # aumentar el resultado negativo (decisión 11).
  definition result.regional_gross_tax equals $1,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals [$1,500.00]
  definition result.section_14_deductions equals [$250.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Mitad_Articulo_68:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Mitad_Articulo_68:
  # Art. 77.1.a) LIRPF: el 50 por 100 de las deducciones de los apartados 2, 3, 4 y 5 del art. 68
  # minora la cuota íntegra antes de estas deducciones. Con 2.000,00 de cuota íntegra y 400,00 de
  # art. 68, la mitad son 200,00, la cuota líquida disponible 1.800,00 y el techo lo fija el 30 por
  # 100, que son 600,00.
  definition result.regional_gross_tax equals $2,000.00
  definition result.article_68_2_to_68_5_deductions equals $400.00
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$700.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $600.00
  assertion result.patronage_deductions_limit = $600.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Cuota_Integra_Negativa:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Cuota_Integra_Negativa:
  # Clase `negative_money` en la cuota íntegra: el 30 por 100 de una cuota negativa no es un techo
  # utilizable y se acota en $0, de modo que no se aplica ninguna deducción (ADR 003 §4.1).
  definition result.regional_gross_tax equals -$1,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Deducciones_Negativas:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Deducciones_Negativas:
  # Clase `negative_money` en la lista de deducciones: los importes negativos no pueden aumentar el
  # total aplicado; la suma de -500,00 y 100,00 se acota en $0 (decisión 11).
  definition result.regional_gross_tax equals $10,000.00
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [-$500.00; $100.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $3,000.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Cuota_Integra_Cero:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Cuota_Integra_Cero:
  # Cuota íntegra en cero: el 30 por 100 es $0 y el techo también, sin división alguna que proteger
  # (decisión 12).
  definition result.regional_gross_tax equals $0
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $0.00
```

```catala
#[test]
declaration scope Test_W2LR11_Limite_Cuota_Integra_Un_Centimo:
  output result scope LaRioja_patronage_and_heritage_deductions.LaRiojaPatronageDeductionsLimit

scope Test_W2LR11_Limite_Cuota_Integra_Un_Centimo:
  # Cuota íntegra en un céntimo: el 30 por 100 son 0,003 euros, que se redondean a $0, y el techo es
  # cero.
  definition result.regional_gross_tax equals $0.01
  definition result.article_68_2_to_68_5_deductions equals $0
  definition result.other_regional_deductions equals []
  definition result.section_14_deductions equals [$500.00]
  definition result.section_15_deduction equals $0.00
  assertion result.patronage_and_heritage_deductions_total = $0.00
  assertion result.patronage_deductions_limit = $0.00
```
