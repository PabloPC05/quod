> Using Valencia_ecological_and_heritage_donations

# Tests de frontera — W2-CV-13. Donaciones con finalidad ecológica y al patrimonio cultural valenciano (art. 4.Uno.p y 4.Uno.q de la Ley 13/1997)

Los tres umbrales del ticket se prueban en sus dos lados. El único umbral en dinero es el de «los
primeros 250 euros», que se fija en `$249.99`, `$250.00` y `$250.01` en los tres *scopes*; el límite
del tramo es del tramo inferior, de modo que 250,00 euros enteros se deducen todavía al 20 por
ciento y el céntimo 250,01 ya devenga el 25 por ciento sobre 0,01 euros. Como el segundo tramo de
0,01 euros vale 0,0025, el céntimo 250,02 es el primero que mueve el resultado un céntimo (50,01
euros) y ese caso queda también fijado: es la prueba de que los dos tramos se suman en `decimal` y
se convierten a `money` una sola vez (ADR 003 §3.d.1). Los dos porcentajes del precepto, el 20 por
ciento y el 25 por ciento, se prueban en los dos lados del umbral y con un importe que mezcla los
dos tramos (`$1,234.56` → 50,00 + 246,14 = 296,14 euros) y con el céntimo que cruza el redondeo
(`$250.02` → 50,01 euros).

El segundo inciso del apartado Dos acota al 30 por cien la base de los números 2 y 3 de la letra q),
no la de la letra p) ni la del número 1: el tope llega ya calculado en `donations_base_limit`, así
que sus fronteras se prueban con topes literales. El caso que discrimina la lectura —el tope acota
la base y no la deducción— es una donación de `$10,000.00` con un tope de `$400.00`: la base se
recorta a 400,00 euros y la deducción es 50,00 + 0,25 × 150,00 = 87,50 euros, no el 25 por ciento de
10.000,00 acotado a 400,00. El caso `Test_W2CV13_Coder_P_Sin_Tope_Del_Apartado_Dos` fuerza un tope
de `$0.00` en la letra p) y obtiene la misma deducción que sin tope, que es como se comprueba que la
letra p) no está enumerada en el apartado Dos.

La clase de entrada declarada por el ticket es `negative_money`, y se cubre en los tres *scopes* con
importes negativos literales (`-$1,000.00` en la letra p) y en los números 1 y 2 de la letra q), y
`-$500.00` en el número 3) y con un tope negativo de `-$100.00`: la base se acota en `$0` y la
deducción también, porque una deducción en cuota es una minoración y su importe nunca es negativo
(ADR 003 §4.1). El importe `$0` se prueba en `$0` y en `$0.01`, que dan `$0` porque el 20 por ciento
de un céntimo no llega al céntimo. El ticket no declara `zero_divisor`, `empty_and_singleton_list`
ni `boundary_dates`, y los *scopes* no dividen por ningún dato, no recorren listas ni reciben fechas,
así que no hay más clases que cubrir.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.

## 1. Art. 4.Uno.p) — la base y el umbral de 250 euros

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Sin_Donacion:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Sin_Donacion:
  # Punto inferior del umbral de `$0`: sin donación no hay deducción, y el tope del apartado Dos no
  # interviene en la letra p).
  definition result.donation_amount equals $0
  definition result.donations_base_limit equals $0
  assertion result.ecological_donations_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Primer_Centimo:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Primer_Centimo:
  # El 20 por ciento de un céntimo es 0,002 euros y no llega al céntimo de la deducción.
  definition result.donation_amount equals $0.01
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.ecological_donations_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Frontera_Inferior:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Frontera_Inferior:
  # Frontera inferior del umbral de 250 euros: 20 % × 249,99 = 49,998, que redondeado al céntimo
  # más próximo es 50,00. El segundo tramo no existe.
  definition result.donation_amount equals $249.99
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.ecological_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Frontera_Exacta:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Frontera_Exacta:
  # Umbral exacto: los 250 euros enteros se deducen al 20 por ciento (50,00) y el resto es cero.
  definition result.donation_amount equals $250.00
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.ecological_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Frontera_Superior:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Frontera_Superior:
  # Frontera superior del umbral: un céntimo entra ya en el tramo del 25 por ciento. 50,00 + 0,0025
  # = 50,0025, que redondeado es 50,00 porque el medio céntimo no se alcanza.
  definition result.donation_amount equals $250.01
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.ecological_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Primer_Centimo_Del_Segundo_Tramo:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Primer_Centimo_Del_Segundo_Tramo:
  # 250,02 euros: el resto es 0,02 y el 25 por ciento son 0,005 euros. Con la cadena compuesta en
  # `decimal` y una sola conversión a `money` el resultado es 50,01 (ADR 003 §3.d.1).
  definition result.donation_amount equals $250.02
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.ecological_donations_deduction = $50.01
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Los_Dos_Tramos:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Los_Dos_Tramos:
  # 20 % × 250,00 = 50,00 y 25 % × 984,56 = 246,14, es decir 296,14 euros de deducción.
  definition result.donation_amount equals $1,234.56
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.ecological_donations_deduction = $296.14
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Sin_Tope_Del_Apartado_Dos:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Sin_Tope_Del_Apartado_Dos:
  # El segundo inciso del apartado Dos no enumera la letra p): con un tope de `$0.00` la deducción
  # sigue siendo 20 % × 250,00 + 25 % × 750,00 = 50,00 + 187,50 = 237,50 euros.
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $0
  assertion result.ecological_donations_deduction = $237.50
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_P_Donacion_Negativa:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction

scope Test_W2CV13_Coder_P_Donacion_Negativa:
  # Clase `negative_money`: una donación negativa está fuera de dominio y la salida se acota en `$0`
  # (ADR 003 §4.1).
  definition result.donation_amount equals -$1,000.00
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.ecological_donations_deduction = $0
```

## 2. Art. 4.Uno.q), números 1 y 2 — donaciones de bienes y cantidades dinerarias

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Sin_Donacion:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Sin_Donacion:
  # Punto inferior del umbral de `$0` con el tope también en cero.
  definition result.donation_value equals $0
  definition result.donations_base_limit equals $0
  assertion result.heritage_donations_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Primer_Centimo:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Primer_Centimo:
  # 20 % × 0,01 = 0,002 euros: no llega al céntimo de la deducción.
  definition result.donation_value equals $0.01
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_donations_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Frontera_Inferior:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Frontera_Inferior:
  # Frontera inferior del umbral de 250 euros: 20 % × 249,99 = 49,998, que redondeado es 50,00.
  definition result.donation_value equals $249.99
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Frontera_Exacta:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Frontera_Exacta:
  # Los 250 euros enteros se deducen al 20 por ciento y no queda resto.
  definition result.donation_value equals $250.00
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Frontera_Superior:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Frontera_Superior:
  # Frontera superior: 50,00 + 25 % × 0,01 = 50,0025, que redondeado al céntimo es 50,00.
  definition result.donation_value equals $250.01
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_donations_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Los_Dos_Tramos:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Los_Dos_Tramos:
  # 20 % × 250,00 = 50,00 y 25 % × 984,56 = 246,14: 296,14 euros. El tope de 1.234,56 euros no muerde.
  definition result.donation_value equals $1,234.56
  definition result.donations_base_limit equals $1,234.56
  assertion result.heritage_donations_deduction = $296.14
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Tope_Sobre_La_Base:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Tope_Sobre_La_Base:
  # Art. 4.Dos: el 30 por ciento acota la base, no la deducción. Con 10.000,00 euros donados y un
  # tope de 400,00 euros la base es 400,00 y la deducción 50,00 + 0,25 × 150,00 = 87,50 euros; si el
  # tope se aplicara a la deducción ya calculada serían 400,00 euros.
  definition result.donation_value equals $10,000.00
  definition result.donations_base_limit equals $400.00
  assertion result.heritage_donations_deduction = $87.50
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Tope_Bajo_El_Umbral:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Tope_Bajo_El_Umbral:
  # El tope deja la base en 250,02 euros, ya en el segundo tramo: 50,00 + 0,005 = 50,01 euros.
  definition result.donation_value equals $3,000.00
  definition result.donations_base_limit equals $250.02
  assertion result.heritage_donations_deduction = $50.01
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Donacion_Negativa:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Donacion_Negativa:
  # Clase `negative_money`: la base se acota en `$0` y la deducción también (ADR 003 §4.1).
  definition result.donation_value equals -$1,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.heritage_donations_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q12_Tope_Negativo:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction

scope Test_W2CV13_Coder_Q12_Tope_Negativo:
  # Clase `negative_money` por el lado del tope: un tope negativo está fuera de dominio, deja la base
  # en `$0` y la deducción en `$0` (ADR 003 §4.1 y §4.4).
  definition result.donation_value equals $1,000.00
  definition result.donations_base_limit equals -$100.00
  assertion result.heritage_donations_deduction = $0
```

## 3. Art. 4.Uno.q).3 — cantidades destinadas a conservación, reparación y restauración

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Sin_Cantidad:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Sin_Cantidad:
  # Punto inferior del umbral de `$0` con el tope también en cero.
  definition result.conservation_amount equals $0
  definition result.donations_base_limit equals $0
  assertion result.heritage_conservation_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Primer_Centimo:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Primer_Centimo:
  # 20 % × 0,01 = 0,002 euros: no llega al céntimo de la deducción.
  definition result.conservation_amount equals $0.01
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_conservation_deduction = $0
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Frontera_Inferior:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Frontera_Inferior:
  # Frontera inferior del umbral de 250 euros: 20 % × 249,99 = 49,998, que redondeado es 50,00.
  definition result.conservation_amount equals $249.99
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_conservation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Frontera_Exacta:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Frontera_Exacta:
  # Los 250 euros enteros se deducen al 20 por ciento y no queda resto.
  definition result.conservation_amount equals $250.00
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_conservation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Frontera_Superior:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Frontera_Superior:
  # Frontera superior: 50,00 + 25 % × 0,01 = 50,0025, que redondeado al céntimo es 50,00.
  definition result.conservation_amount equals $250.01
  definition result.donations_base_limit equals $1,000,000.00
  assertion result.heritage_conservation_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Los_Dos_Tramos:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Los_Dos_Tramos:
  # 20 % × 250,00 = 50,00 y 25 % × 2.750,00 = 687,50: 737,50 euros de deducción.
  definition result.conservation_amount equals $3,000.00
  definition result.donations_base_limit equals $3,000.00
  assertion result.heritage_conservation_deduction = $737.50
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Tope_Dentro_Del_Primer_Tramo:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Tope_Dentro_Del_Primer_Tramo:
  # Art. 4.Dos en el número 3 de la letra q): el tope deja la base en 100,00 euros, dentro del primer
  # tramo, y la deducción es 20 % × 100,00 = 20,00 euros.
  definition result.conservation_amount equals $3,000.00
  definition result.donations_base_limit equals $100.00
  assertion result.heritage_conservation_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2CV13_Coder_Q3_Cantidad_Negativa:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction

scope Test_W2CV13_Coder_Q3_Cantidad_Negativa:
  # Clase `negative_money`: las cantidades destinadas a conservación no pueden ser negativas y la
  # deducción se acota en `$0` (ADR 003 §4.1).
  definition result.conservation_amount equals -$500.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.heritage_conservation_deduction = $0
```
