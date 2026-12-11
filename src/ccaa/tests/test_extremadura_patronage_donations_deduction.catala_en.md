> Using Extremadura_patronage_donations_deduction
> Using Fiscal_types

# Tests (Coder) — W2-EX-11 Deducción por donaciones culturales, artísticas y de patrocinio deportivo (art. 11 quinquies)

El precepto no tiene umbrales de renta ni escalas de base: la deducción es el 20 por 100 de la suma de
las dos bases, con un único tope conjunto de 500 euros anuales por contribuyente y un suelo de `$0`.
Los puntos que se prueban son, por tanto, los dos extremos del importe —`$0` en `$0` y en `$0.01`—, el
tope del art. 11 quinquies.3 en `$499.99`, `$500.00` y `$500.01`, y las dos bases por separado para
comprobar que el límite es conjunto y no uno por deducción:

| Punto | Precepto | Casos |
| :--- | :--- | :--- |
| `$500.00` | art. 11 quinquies.3, «no podrá superar los 500 euros anuales por contribuyente» | `$499.99`, `$500.00`, `$500.01` de deducción |
| `$0.00` | suelo de toda deducción en cuota (ADR 003 §4.1) | base `$0.00` y base `$0.01` |

Las clases de entrada del ticket se cubren así: `negative_money` con las dos bases negativas, que el
`Money.max` deja en `$0` sin restar de la otra base ni producir una deducción negativa. El ticket no
declara `zero_divisor`, `empty_and_singleton_list` ni `boundary_dates`: el módulo no divide, no
recorre listas y no maneja fechas.

Los importes esperados están calculados a mano desde el art. 11 quinquies, sin ejecutar el módulo. El
20 por 100 se aplica siempre sobre la suma de las dos bases y el tope se aplica después, ya sobre la
deducción calculada; el redondeo es único, así que todos los productos de abajo se redondean una sola
vez al céntimo (ADR 003 §3.d).

## Art. 11 quinquies.1 y 2 — las dos bases y su suma

```catala
#[test]
declaration scope Test_W2EX11_SoloCulturales_1_000:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_SoloCulturales_1_000:
  # Art. 11 quinquies.1: 20 % de 1.000,00 euros donados a entidades culturales con domicilio fiscal
  # en Extremadura y sin nada donado en patrocinio deportivo: 1.000,00 × 0,20 = 200,00.
  definition result.cultural_entity_donations equals $1,000.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2EX11_SoloDeportivas_1_500:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_SoloDeportivas_1_500:
  # Art. 11 quinquies.2: el mismo 20 % sobre 1.500,00 euros de patrocinio deportivo y nada de
  # donaciones culturales: 1.500,00 × 0,20 = 300,00. El tope de 500,00 no llega a operar.
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals $1,500.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2EX11_DosBases_Suma_500:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_DosBases_Suma_500:
  # Los dos apartados se suman antes de aplicar el porcentaje: (400,00 + 100,00) × 0,20 = 100,00.
  # La base del 20 % es la suma de las dos cantidades donadas, no cada una por separado.
  definition result.cultural_entity_donations equals $400.00
  definition result.sports_sponsorship_donations equals $100.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX11_DosBases_Redondeo_Baja_1_234_55:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_DosBases_Redondeo_Baja_1_234_55:
  # Redondeo único con fracción de céntimo: 1.234,55 × 0,20 = 246,910 → 246,91. No hay dos
  # operaciones encadenadas sobre `money` (ADR 003 §3.d).
  definition result.cultural_entity_donations equals $1,234.55
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $246.91
```

```catala
#[test]
declaration scope Test_W2EX11_DosBases_Redondeo_Alza_1_000_03:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_DosBases_Redondeo_Alza_1_000_03:
  # Redondeo único que sube al céntimo siguiente: 1.000,03 × 0,20 = 200,006 → 200,01.
  definition result.cultural_entity_donations equals $1,000.03
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $200.01
```

```catala
#[test]
declaration scope Test_W2EX11_DosBases_Redondeo_112_34:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_DosBases_Redondeo_112_34:
  # 112,34 × 0,20 = 22,468 → 22,47: el redondeo se aplica sobre la base sumada y una sola vez.
  definition result.cultural_entity_donations equals $112.34
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $22.47
```

## Art. 11 quinquies.3 — el tope conjunto de 500 euros

```catala
#[test]
declaration scope Test_W2EX11_Tope_499_99:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Tope_499_99:
  # Frontera inferior del tope: 2.499,95 × 0,20 = 499,990 → 499,99. Un céntimo por debajo de los
  # 500 euros la deducción es todavía el 20 % de la base y el tope no opera.
  definition result.cultural_entity_donations equals $2,499.95
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2EX11_Tope_500_00:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Tope_500_00:
  # El importe exacto del tope: 2.500,00 × 0,20 = 500,00. «No podrá superar los 500 euros» admite el
  # valor exacto (ADR 003 §1.1).
  definition result.cultural_entity_donations equals $2,500.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2EX11_Tope_500_01:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Tope_500_01:
  # Frontera superior del tope: 2.500,05 × 0,20 = 500,01, que sí supera los 500 euros y queda
  # recortado a 500,00. El céntimo siguiente de la base ya no mueve la deducción.
  definition result.cultural_entity_donations equals $2,500.05
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2EX11_Tope_Conjunto_2_500_mas_2_500:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Tope_Conjunto_2_500_mas_2_500:
  # El tope es conjunto, no uno por deducción: (2.500,00 + 2.500,00) × 0,20 = 1.000,00, acotado a
  # 500,00. Con 500 euros por cada base daría 1.000,00; el art. 11 quinquies.3 y el Manual lo
  # impiden.
  definition result.cultural_entity_donations equals $2,500.00
  definition result.sports_sponsorship_donations equals $2,500.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2EX11_Tope_3_000_mas_1_000:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Tope_3_000_mas_1_000:
  # (3.000,00 + 1.000,00) × 0,20 = 800,00, recortado al tope conjunto de 500,00.
  definition result.cultural_entity_donations equals $3,000.00
  definition result.sports_sponsorship_donations equals $1,000.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $500.00
```

## Suelo en `$0`, base nula y donaciones negativas

```catala
#[test]
declaration scope Test_W2EX11_Base_0:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Base_0:
  # Sin cantidades donadas no hay deducción: 0,00 × 0,20 = 0,00, que es también el suelo (ADR 003
  # §4.1).
  definition result.cultural_entity_donations equals $0.00
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX11_Base_0_01:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Base_0_01:
  # Un céntimo donado: 0,01 × 0,20 = 0,002 → 0,00. El redondeo único lleva el importe al suelo y no
  # hay una deducción de fracción de céntimo.
  definition result.cultural_entity_donations equals $0.01
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX11_Base_Negativa_Cultural:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Base_Negativa_Cultural:
  # Clase `negative_money`: una base cultural negativa es una entrada fuera de dominio y se acota en
  # `$0` antes de sumar, de modo que no resta de los 500,00 de patrocinio deportivo: 500,00 × 0,20 =
  # 100,00 (ADR 003 §4.1).
  definition result.cultural_entity_donations equals -$1,000.00
  definition result.sports_sponsorship_donations equals $500.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2EX11_Base_Negativa_Las_Dos:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Base_Negativa_Las_Dos:
  # Las dos bases negativas dejan la deducción en el suelo `$0`: el importe en cuota nunca es
  # negativo (ADR 003 §4.1).
  definition result.cultural_entity_donations equals -$1,000.00
  definition result.sports_sponsorship_donations equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

## Art. 11 quinquies.4 y 5 — sin los requisitos no hay deducción

```catala
#[test]
declaration scope Test_W2EX11_Requisitos_No_Cumplidos:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Requisitos_No_Cumplidos:
  # Art. 11 quinquies.4 y 5: una donación que no es pura, simple e irrevocable o que realiza un
  # socio, partícipe o familiar del beneficiario no da derecho a la deducción aunque la base sea de
  # 10.000,00 euros.
  definition result.cultural_entity_donations equals $5,000.00
  definition result.sports_sponsorship_donations equals $5,000.00
  definition result.requirements_met equals false
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2EX11_Requisitos_No_Cumplidos_Con_Tope_Agotado:
  output result scope Extremadura_patronage_donations_deduction.ExtremaduraCulturalAndSportsPatronageDeduction
scope Test_W2EX11_Requisitos_No_Cumplidos_Con_Tope_Agotado:
  # El requisito opera antes que el tope: sin los requisitos del apartado 4 o con una exclusión del
  # apartado 5 la deducción es `$0` aunque el 20 % de la base superase los 500 euros.
  definition result.cultural_entity_donations equals $2,500.05
  definition result.sports_sponsorship_donations equals $0.00
  definition result.requirements_met equals false
  assertion result.cultural_and_sports_patronage_deduction = $0.00
```
