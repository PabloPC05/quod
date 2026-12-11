> Using Catalonia_thalidomide_deduction

# Tests (Coder) — W2-CT-12 Deducción por las ayudas a las personas afectadas por la talidomida (art. 612-13)

El art. 612-13 no tiene ninguna cifra en euros: el importe es «el resultado de aplicar los tipos
medios de gravamen al importe de la ayuda pública que se integre en la base liquidable», de modo que
el ticket no trae umbrales de frontera de dinero y lo que se fija aquí es la **aritmética** del
precepto, que es donde se rompe:

1. **El producto tipo × ayuda con el tipo en sus cuatro decimales de fracción.** `0.19` sobre
   `$1,000.00` da `$190.00` y `0.1925` sobre el mismo importe da `$192.50`: el tipo es una fracción en
   `[0, 1]` y no un porcentaje en escala 0-100 (ADR 003 §3.e.2), y el módulo no lo vuelve a dividir.
2. **Un solo redondeo, al final (ADR 003 §3.d.1).** Con `0.3333` sobre `$3.00` el producto exacto es
   `0.9999` y la deducción es `$1.00`; si el tipo se redondease a céntimos antes de aplicarlo saldría
   `$0.99`, que es lo que el test descarta. `0.5` sobre `$999.99` da `499.995` exacto y la conversión
   final redondea la mitad al alza, `$500.00`, en lugar de truncar a `$499.99`.
3. **El suelo `$0`, también en el céntimo vecino.** Ayuda de `$0.00` y de `$0.01` con un tipo del
   `19 %` dan `$0.00` y no `$0.01`; un tipo nulo sobre `$1,000.00` de ayuda da `$0.00`.
4. **El tipo medio se acota en `[0, 1]`.** `1.0` sobre `$100.00` da `$100.00` —el tipo nunca grava
   más que la ayuda entera—, y los valores fuera de contrato `1.5` y `-0.25` se acotan al límite
   superior y al inferior, con `$100.00` y `$0.00` respectivamente (ADR 003 §3.e.2 y §4.4).
5. **La clase de entrada del ticket, `negative_money`.** Una ayuda integrada negativa es un error de
   quien llama y se acota en `$0` antes de pasar a `decimal`: la deducción vale `$0.00` y no resta
   (ADR 003 §4.1 y §4.4).

## Art. 612-13.2 — tipo medio × ayuda integrada en la base liquidable general

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Rate_Times_Aid:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Rate_Times_Aid:
  # Art. 612-13.2: con el tipo medio general autonómico del 19 % sobre 1.000,00 euros de ayuda
  # integrada, la deducción es 190,00 euros.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.19
  assertion result.thalidomide_deduction = $190.00
  # Los dos céntimos vecinos del importe: no es 189,99 ni 190,01.
  assertion result.thalidomide_deduction != $189.99
  assertion result.thalidomide_deduction != $190.01
  # Y no se confunde con diez veces la ayuda ni con la ayuda entera.
  assertion result.thalidomide_deduction != $1,000.00
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Rate_Four_Decimals:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Rate_Four_Decimals:
  # El tipo es una fracción en `[0, 1]` con cuatro decimales (19,25 % = 0.1925, ADR 003 §3.e.2):
  # sobre 1.000,00 euros de ayuda la deducción es 192,50 euros y no 192,00 ni 192,25.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.1925
  assertion result.thalidomide_deduction = $192.50
  assertion result.thalidomide_deduction != $192.00
  assertion result.thalidomide_deduction != $192.25
  assertion result.thalidomide_deduction != $192.51
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Single_Rounding_Rate_Not_In_Cents:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Single_Rounding_Rate_Not_In_Cents:
  # El tipo no es un importe legal en `money`: si se redondease a céntimos antes de aplicarlo
  # (0,33) la deducción sería 0,99. La cadena se compone en `decimal` y el único redondeo es el
  # de la salida (ADR 003 §3.c.3 y §3.d.1): 0,3333 × 3,00 = 0,9999 y la deducción es 1,00 euro.
  definition result.public_aid_in_general_base equals $3.00
  definition result.regional_general_average_tax_rate equals 0.3333
  assertion result.thalidomide_deduction = $1.00
  assertion result.thalidomide_deduction != $0.99
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Single_Rounding_Half_Cent_Up:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Single_Rounding_Half_Cent_Up:
  # 0,5 × 999,99 = 499,995 exacto: la conversión final a `money` redondea la mitad al alza y da
  # 500,00 euros, no el 499,99 de un truncamiento (ADR 003 §3.d.1).
  definition result.public_aid_in_general_base equals $999.99
  definition result.regional_general_average_tax_rate equals 0.5
  assertion result.thalidomide_deduction = $500.00
  assertion result.thalidomide_deduction != $499.99
  assertion result.thalidomide_deduction != $500.01
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_High_Aid_Typical_Rate:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_High_Aid_Typical_Rate:
  # Ayuda de 45.000,00 euros con el tipo medio general autonómico del 20,81 %: 9.364,50 euros.
  definition result.public_aid_in_general_base equals $45,000.00
  definition result.regional_general_average_tax_rate equals 0.2081
  assertion result.thalidomide_deduction = $9,364.50
  assertion result.thalidomide_deduction != $9,364.49
  assertion result.thalidomide_deduction != $9,364.51
```

## Art. 612-13.2 — suelo `$0` de la salida

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Zero_Aid_Floor:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Zero_Aid_Floor:
  # Sin ayuda integrada en la base liquidable no hay deducción: el suelo es `$0.00` y no su
  # céntimo vecino (ADR 003 §4.1).
  definition result.public_aid_in_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals 0.19
  assertion result.thalidomide_deduction = $0.00
  assertion result.thalidomide_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_One_Cent_Aid_Floor:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_One_Cent_Aid_Floor:
  # Un céntimo de ayuda al 19 % son 0,0019 euros: el redondeo final lo deja en el suelo `$0.00`
  # y nunca en `$0.01` (ADR 003 §4.1).
  definition result.public_aid_in_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals 0.19
  assertion result.thalidomide_deduction = $0.00
  assertion result.thalidomide_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Zero_Rate_Floor:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Zero_Rate_Floor:
  # Con base liquidable general cero el llamador entrega el tipo 0.0 (ADR 005 §9) y la
  # deducción es `$0.00`, porque el tipo nulo anula el producto.
  definition result.public_aid_in_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals 0.0
  assertion result.thalidomide_deduction = $0.00
  assertion result.thalidomide_deduction != $0.01
```

## Art. 612-13.2 — el tipo medio se acota en `[0, 1]` (ADR 003 §3.e.2)

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Rate_At_One_Boundary:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Rate_At_One_Boundary:
  # Frontera superior del tipo: una fracción de 1,0 deduplica la ayuda entera, 100,00 euros.
  definition result.public_aid_in_general_base equals $100.00
  definition result.regional_general_average_tax_rate equals 1.0
  assertion result.thalidomide_deduction = $100.00
  assertion result.thalidomide_deduction != $100.01
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Rate_Above_One_Clamped:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Rate_Above_One_Clamped:
  # Un tipo fuera de contrato (1,5) se acota en 1,0: la deducción es 100,00 euros y no 150,00,
  # de modo que nunca supera el importe de la ayuda (ADR 003 §3.e.2 y §4.4).
  definition result.public_aid_in_general_base equals $100.00
  definition result.regional_general_average_tax_rate equals 1.5
  assertion result.thalidomide_deduction = $100.00
  assertion result.thalidomide_deduction != $150.00
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Rate_Below_Zero_Clamped:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Rate_Below_Zero_Clamped:
  # Frontera inferior del tipo: un valor negativo se acota en 0,0 y la deducción queda en
  # `$0.00` en lugar de restar de la cuota (ADR 003 §3.e.2 y §4.1).
  definition result.public_aid_in_general_base equals $100.00
  definition result.regional_general_average_tax_rate equals 0.0 - 0.25
  assertion result.thalidomide_deduction = $0.00
  assertion result.thalidomide_deduction != $0.01
```

## Clase de entrada `negative_money` — ayuda integrada negativa

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Negative_Aid_Clamped:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Negative_Aid_Clamped:
  # Una ayuda integrada negativa es un error de quien llama (clase `negative_money` del
  # ticket): se acota en `$0` antes de pasar a `decimal` y la deducción no resta de la cuota
  # íntegra autonómica (ADR 003 §4.1 y §4.4). Frente al caso de la ayuda nula, el importe es el
  # mismo suelo `$0.00` y no su céntimo vecino `$0.01`.
  definition result.public_aid_in_general_base equals $0 - $500.00
  definition result.regional_general_average_tax_rate equals 0.19
  assertion result.thalidomide_deduction = $0.00
  assertion result.thalidomide_deduction != $0.01
```

```catala
#[test]
declaration scope Test_W2CT12_Art612_13_2_Negative_Aid_With_Full_Rate:
  output result scope Catalonia_thalidomide_deduction.CataloniaThalidomideDeduction
scope Test_W2CT12_Art612_13_2_Negative_Aid_With_Full_Rate:
  # La acotación de la ayuda es independiente de la del tipo: con el tipo en su frontera
  # superior (1,0) y la ayuda negativa, la deducción sigue siendo el suelo `$0.00` y no
  # −500,00 euros.
  definition result.public_aid_in_general_base equals $0 - $500.00
  definition result.regional_general_average_tax_rate equals 1.0
  assertion result.thalidomide_deduction = $0.00
  assertion result.thalidomide_deduction != $0.01
```
