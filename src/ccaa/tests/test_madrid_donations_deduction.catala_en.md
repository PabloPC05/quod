> Using Madrid_donations_deduction

# Tests (Coder) — W2-M-16 Deducción por donativos a fundaciones y clubes deportivos (art. 9)

Cubre los dos umbrales del ticket: el **15 %** del art. 9.1 y 9.2 y el **10 %** del art. 18.3, más la
clase de entrada `negative_money`.

El 15 % no es una cota contra la que se compare una base, sino el multiplicador del importe legal: la
`catala-metadata` congelada lo fija como literal en el módulo, de modo que los vecinos `u - 0,01` y
`u + 0,01` no se pueden pasar como entrada. Se fijan con el importe exacto que produce el tipo
—150,00 euros sobre 1.000,00 y 150.000,00 sobre 1.000.000,00—, que es lo que discrimina un tipo
vecino: sobre la base de un millón, un 14,99 % daría 149.900,00 euros y un 15,01 % daría 150.100,00,
así que los dos tests de porcentaje no pasan si el literal se mueve una centésima. Los dos tests del
medio céntimo (0,70 → 0,11 y 0,69 → 0,10) fijan además que la conversión final redondea al céntimo más
próximo y no trunca (ADR 003 §3.d.1 y §3.e.1).

El 10 % tampoco se aplica aquí: `donations_base_limit` llega ya calculado por
`Madrid_deduction_limits` (ticket W2-M-17). Lo que se prueba es que el tope se aplica **a la base** y
no a la cuota —con 100.000,00 euros donados y un tope de 1.000,00 euros la deducción es 150,00 y no
1.000,00, que es lo que daría la lectura contraria (nota 2 del módulo)—, que muerde sobre la suma de
los dos donativos y no sobre cada uno por separado, y que el céntimo anterior y posterior al tope se
comportan como manda la regla. Los tres puntos del 10 % se prueban sobre una base liquidable de
1.000.000,00 euros: 99.900,00 de tope (9,99 %), 100.000,00 (10 %) y 100.100,00 (10,01 %) dan 14.985,00,
15.000,00 y 15.015,00 euros de deducción, de modo que el módulo no puede estar aplicando un porcentaje
distinto del que le llega.

Clase de entrada del ticket, `negative_money`: una donación negativa y un tope negativo —una base
liquidable negativa de los arts. 48.a y 50.3 LIRPF, que el ticket W2-M-17 resuelve en un tope de
cero— son datos fuera de dominio del llamador y el *scope* no los convierte en una minoración
negativa (ADR 003 §4.1 y §4.4): la base se acota en cero y la deducción en `$0`.

El umbral `$0` se prueba en `$0` y en `$0.01`: una donación de un céntimo da 0,0015 euros, que
redondea a `$0.00`.

## 1. Art. 9.1 y 9.2 — el 15 por 100 de las cantidades donadas

```catala
#[test]
declaration scope Test_Art9_Foundations_Fifteen_Percent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_Foundations_Fifteen_Percent:
  # Art. 9.1: «el 15 por 100 de las cantidades donadas a fundaciones». Sobre 1.000,00 euros donados
  # son 150,00 euros, por debajo del tope de 5.000,00 que no muerde (nota 4 del módulo).
  definition result.donations_to_foundations equals $1,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Art9_Sports_Clubs_Fifteen_Percent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_Sports_Clubs_Fifteen_Percent:
  # Art. 9.2: «el 15 por 100 de las cantidades donadas a clubes deportivos elementales y básicos».
  # El mismo porcentaje que el apartado 1, sobre 1.000,00 euros: 150,00 euros.
  definition result.donations_to_foundations equals $0.00
  definition result.donations_to_sports_clubs equals $1,000.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Art9_Both_Concepts_Are_Additive:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_Both_Concepts_Are_Additive:
  # Nota 1 del módulo: los dos apartados del art. 9 son acumulativos. 600,00 euros a fundaciones y
  # 400,00 a clubes forman una base de 1.000,00 y una deducción de 150,00; como el 15 por 100 es
  # lineal, la suma da lo mismo que la deducción de cada donativo por separado, y solo el tope del
  # art. 18.3, que recae sobre la base conjunta, rompe esa equivalencia (test del art. 18.3).
  definition result.donations_to_foundations equals $600.00
  definition result.donations_to_sports_clubs equals $400.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Art9_Fifteen_Percent_Is_Not_A_Neighbour_Rate:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_Fifteen_Percent_Is_Not_A_Neighbour_Rate:
  # Frontera del umbral `15 %` en el espacio del importe: sobre una base de 1.000.000,00 euros el 15
  # por 100 son 150.000,00 euros. Un 14,99 por 100 daría 149.900,00 y un 15,01 por 100 daría
  # 150.100,00, de modo que este caso no pasa si el literal del tipo se mueve una centésima.
  definition result.donations_to_foundations equals $1,000,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $2,000,000.00
  assertion result.donations_deduction = $150,000.00
```

```catala
#[test]
declaration scope Test_Art9_Half_Cent_Rounds_Away_From_Zero:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_Half_Cent_Rounds_Away_From_Zero:
  # Único redondeo de la cadena (ADR 003 §3.d.1): el 15 por 100 de 0,70 euros es 0,105 exactos y la
  # conversión final a `money` da 0,11, no 0,10. Es el caso que distingue el redondeo del
  # truncamiento, que el ADR 003 §3.e.1 reserva al art. 80.2 LIRPF y no a una deducción autonómica.
  definition result.donations_to_foundations equals $0.70
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $1.00
  assertion result.donations_deduction = $0.11
```

```catala
#[test]
declaration scope Test_Art9_Below_Half_Cent_Rounds_Down:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_Below_Half_Cent_Rounds_Down:
  # El céntimo anterior al medio céntimo: el 15 por 100 de 0,69 euros es 0,1035 y da 0,10 euros.
  definition result.donations_to_foundations equals $0.69
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $1.00
  assertion result.donations_deduction = $0.10
```

## 2. Art. 18.3 — el tope de la base (10 por 100 de la base liquidable)

```catala
#[test]
declaration scope Test_Art18_3_Cap_Does_Not_Bite:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Cap_Does_Not_Bite:
  # Art. 18.3 con un tope holgado: 1.200,00 euros a fundaciones y 300,00 a clubes son una base de
  # 1.500,00, por debajo de los 5.000,00 del tope, y la deducción es el 15 por 100 de la base.
  definition result.donations_to_foundations equals $1,200.00
  definition result.donations_to_sports_clubs equals $300.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Art18_3_Cap_Bites:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Cap_Bites:
  # Art. 18.3: «la base de la misma no podrá exceder del 10 por cien de la base liquidable». Con
  # 2.500,00 euros donados y un tope de 2.000,00 la base se queda en 2.000,00 y la deducción en el
  # 15 por 100 de esa cifra: 300,00 euros.
  definition result.donations_to_foundations equals $2,500.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $2,000.00
  assertion result.donations_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Art18_3_Cap_On_The_Sum_Of_Both_Donations:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Cap_On_The_Sum_Of_Both_Donations:
  # El tope del art. 18.3 recae sobre «la base» de la deducción del artículo 9, que es la suma de los
  # dos donativos: 1.500,00 + 1.500,00 con un tope de 2.000,00 dan 300,00 euros. Aplicado a cada
  # donativo por separado, el tope no mordería (cada uno está por debajo) y la deducción sería 450,00.
  definition result.donations_to_foundations equals $1,500.00
  definition result.donations_to_sports_clubs equals $1,500.00
  definition result.donations_base_limit equals $2,000.00
  assertion result.donations_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Art18_3_Cap_One_Cent_Below:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Cap_One_Cent_Below:
  # Frontera del tope, céntimo anterior: la donación de 2.006,69 euros no llega al tope de 2.006,70,
  # de modo que la base es la donación y el 15 por 100 son 301,0035 → 301,00 euros.
  definition result.donations_to_foundations equals $2,006.69
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $2,006.70
  assertion result.donations_deduction = $301.00
```

```catala
#[test]
declaration scope Test_Art18_3_Cap_At_The_Cent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Cap_At_The_Cent:
  # Frontera del tope, punto exacto: la donación de 2.006,70 euros es igual al tope, la base se queda
  # en 2.006,70 y el 15 por 100 son 301,005 → 301,01 euros. Es el céntimo que separa este caso del
  # anterior: el redondeo único de la cadena se ve en la salida (ADR 003 §3.d.1).
  definition result.donations_to_foundations equals $2,006.70
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $2,006.70
  assertion result.donations_deduction = $301.01
```

```catala
#[test]
declaration scope Test_Art18_3_Cap_One_Cent_Above:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Cap_One_Cent_Above:
  # Frontera del tope, céntimo posterior: 2.006,71 euros donados con el mismo tope de 2.006,70. El
  # céntimo de exceso lo absorbe el tope —la base no puede excederlo— y la deducción no sube de
  # 301,01 euros.
  definition result.donations_to_foundations equals $2,006.71
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $2,006.70
  assertion result.donations_deduction = $301.01
```

```catala
#[test]
declaration scope Test_Art18_3_Ten_Percent_Threshold_At_Nine_Point_Ninety_Nine:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Ten_Percent_Threshold_At_Nine_Point_Ninety_Nine:
  # Frontera `u - 0,01` del 10 por 100 del art. 18.3: con una base liquidable de 1.000.000,00 euros el
  # tope del 9,99 por 100 son 99.900,00 euros. Donados 200.000,00, la base se queda en el tope y el 15
  # por 100 da 14.985,00 euros.
  definition result.donations_to_foundations equals $200,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $99,900.00
  assertion result.donations_deduction = $14,985.00
```

```catala
#[test]
declaration scope Test_Art18_3_Ten_Percent_Threshold_Exact:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Ten_Percent_Threshold_Exact:
  # Frontera `u` del 10 por 100: el 10 por 100 de 1.000.000,00 euros de base liquidable son
  # 100.000,00 de tope, y el 15 por 100 de ese tope son 15.000,00 euros de deducción.
  definition result.donations_to_foundations equals $200,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $15,000.00
```

```catala
#[test]
declaration scope Test_Art18_3_Ten_Percent_Threshold_At_Ten_Point_Zero_One:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Ten_Percent_Threshold_At_Ten_Point_Zero_One:
  # Frontera `u + 0,01` del 10 por 100: el 10,01 por 100 de 1.000.000,00 euros son 100.100,00 de tope
  # y 15.015,00 euros de deducción. El módulo no aplica el porcentaje —lo recibe resuelto en
  # `donations_base_limit` (nota 4)— y los tres casos del 10 por 100 fijan que no lo reinterpreta.
  definition result.donations_to_foundations equals $200,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $100,100.00
  assertion result.donations_deduction = $15,015.00
```

```catala
#[test]
declaration scope Test_Art18_3_Cap_Applies_To_The_Base_And_Not_To_The_Deduction:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art18_3_Cap_Applies_To_The_Base_And_Not_To_The_Deduction:
  # Nota 2 del módulo: el art. 18.3 dice que «la base de la misma no podrá exceder del 10 por cien de
  # la base liquidable», así que el tope acota la cantidad donada antes del 15 por 100. Con 100.000,00
  # euros donados y un tope de 1.000,00 la deducción son 150,00 euros; leído como tope de la cuota ya
  # calculada daría 1.000,00 euros.
  definition result.donations_to_foundations equals $100,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

## 3. Umbral `$0` y clase `negative_money`

```catala
#[test]
declaration scope Test_Art9_Zero_Donation:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_Zero_Donation:
  # Umbral `$0` en `$0`: sin donativos no hay base y la deducción es cero, sin regla aparte.
  definition result.donations_to_foundations equals $0.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Art9_One_Cent_Donation:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Art9_One_Cent_Donation:
  # Umbral `$0` en `$0.01`: el 15 por 100 de un céntimo es 0,0015 euros, que redondea a `$0.00`.
  definition result.donations_to_foundations equals $0.01
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Negative_Money_Donations:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Negative_Money_Donations:
  # Clase `negative_money`: una donación de -1.000,00 euros es un dato fuera de dominio del llamador
  # (ADR 003 §4.4). La base se acota en cero y la deducción en `$0`: el art. 18.3 la define como un
  # porcentaje de una base liquidable que no puede ser negativa (nota 7).
  definition result.donations_to_foundations equals -$1,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Negative_Money_Base_Limit:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_Negative_Money_Base_Limit:
  # Clase `negative_money`, por el lado del tope: una base liquidable negativa de los arts. 48.a y
  # 50.3 LIRPF deja el tope del art. 18.3 en cero (la cifra llega calculada por el ticket W2-M-17),
  # y una deducción en cuota —que es una minoración— no puede ser negativa (ADR 003 §4.1). Se pasa el
  # tope negativo en crudo para fijar que el *scope* no lo enmascara: lo acota.
  definition result.donations_to_foundations equals $1,000.00
  definition result.donations_to_sports_clubs equals $0.00
  definition result.donations_base_limit equals -$500.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2M16_Audit_Negative_Donation_Does_Not_Reduce_The_Other:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction

scope Test_W2M16_Audit_Negative_Donation_Does_Not_Reduce_The_Other:
  # Auditoría de la Oleada 2A: cada clase de donativo se acota en `$0` antes de sumarlas (ADR 003
  # §4.1). Con −1.000,00 a fundaciones y +1.000,00 a clubes la base es 1.000,00 y la deducción
  # $150.00, no $0.00.
  definition result.donations_to_foundations equals -$1,000.00
  definition result.donations_to_sports_clubs equals $1,000.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $150.00
```
