> Using Bizkaia_age_deduction

# Tests (Coder) — W2-BI-20. Deducción por edad y deducción por viudedad

Los umbrales del ticket y sus tres puntos de frontera (`u - 0,01`, `u`, `u + 0,01`), con el caso que
los fija:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$20,000.00` | arts. 83.1 y 83 quinquies.1, límite de base imponible | base imponible de 19.999,99; 20.000,00; 20.000,01, con 65, con 75 y con viudedad | 393,00 y 714,00 euros hasta 20.000,00 inclusive; en 20.000,01 la rama lineal arranca en 392,999607 y 713,999286, que redondean a 393,00 y 714,00 |
| `$30,000.00` | arts. 83.2, 83.3 y 83 quinquies.2, límite superior del intervalo | base imponible de 29.999,99; 30.000,00; 30.000,01 | 0,000393 / 0,000714 / 0,0002 euros en 29.999,99 —redondean a `$0.00`— y `$0.00` en 30.000,00 y en 30.000,01 |
| `65 años` | art. 83.1, «edad superior a 65 años» | edad de 64, 65 y 66 años | `$0.00` con 64; 393,00 con 65 y con 66 (ADR 002) |
| `75 años` | arts. 83.1 y 83.3, «edad superior a 75 años» | edad de 74, 75 y 76 años | 393,00 con 74; 714,00 con 75 y con 76 (ADR 002) |
| `$393.00` | art. 83.1, cuantía con más de 65 años | cuantía del apartado 1 y primer céntimo de la rama lineal | 393,00 en el umbral; `$392.99` con base imponible de 20.000,25 (0,0393 × 0,25 = 0,009825) |
| `$714.00` | art. 83.1, cuantía con más de 75 años | cuantía del apartado 1 y primer céntimo de la rama lineal | 714,00 en el umbral; `$713.99` con base imponible de 20.000,14 (0,0714 × 0,14 = 0,009996) |
| `$200.00` | art. 83 quinquies.1, cuantía de la viudedad | cuantía del apartado 1 y primer céntimo de la rama lineal | 200,00 en el umbral; `$199.99` con base imponible de 20.000,50 (0,02 × 0,50 = 0,01) |
| `0,0393` / `0,0714` / `0,0200` | arts. 83.2, 83.3 y 83 quinquies.2, tipos de la minoración | base imponible de 25.000,00 en los tres casos | 196,50 (393 − 0,0393 × 5.000); 357,00 (714 − 0,0714 × 5.000); 100,00 (200 − 0,02 × 5.000) |

Las tres cuantías fijas del artículo (393, 714 y 200 euros) no son umbrales de una escala sino
máximos de la deducción: el punto `u + 0,01` de esas tres cuantías —`$393.01`, `$714.01` y
`$200.01`— no es alcanzable, porque la rama lineal solo resta y el suelo del ADR 003 §4.1 impide pasar
de la cuantía del apartado 1; ningún valor de la base imponible lo produce. Su frontera superior se
comprueba, por tanto, por el lado de la base imponible (20.000,01 sigue dando la cuantía íntegra tras
redondear) y no por el de la cuantía.

Las tres bases de las deducciones se prueban además en `$0` y en `$0.01` (art. 83.4: la base
imponible puede ser cero) y con un importe negativo, que es la clase de entrada del ticket:

- `negative_money`: una base imponible negativa es un dato fuera de dominio del llamador —el art. 83.4
  computa cero cuando la base imponible general arroja saldo negativo— y no puede producir una
  deducción negativa: con 65 años y con viudedad el resultado es la cuantía íntegra del apartado 1, y
  con 64 años es `$0.00` (ADR 003 §4.1, regla de las deducciones en cuota).

Los importes esperados están calculados a mano desde el texto de los arts. 83 y 83 quinquies con una
sola conversión a `money` por deducción (ADR 003 §3.c.1 y §3.d.1): en el apartado 1, 393 euros con 65
o más años y 714 con 75 o más, ambos con base imponible igual o inferior a 20.000; en los apartados 2
y 3, `393 − 0,0393 × (BI − 20.000)` y `714 − 0,0714 × (BI − 20.000)` con base imponible superior a
20.000 e inferior a 30.000; en el art. 83 quinquies, 200 euros y `200 − 0,0200 × (BI − 20.000)`.

## 1. Artículo 83 — umbrales de edad (65 y 75 años)

```catala
#[test]
declaration scope Test_W2BI20_Edad_64_Anios_Sin_Derecho:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad_64_Anios_Sin_Derecho:
  # «Edad superior a 65 años» es `>= 65` (ADR 002): con 64 años cumplidos no hay deducción, sea cual
  # sea la base imponible.
  definition result.taxpayer_age equals 64
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Edad_65_Anios_En_El_Umbral:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad_65_Anios_En_El_Umbral:
  # Los 65 años exactos ya dan derecho a la deducción del art. 83.1 (ADR 002 y ADR 003 §1.3).
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Edad_66_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad_66_Anios:
  # Por encima del umbral de 65 la cuantía es la del párrafo primero del art. 83.1.
  definition result.taxpayer_age equals 66
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_Edad_74_Anios_Cuantia_De_393:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad_74_Anios_Cuantia_De_393:
  # Frontera inferior del umbral de 75 años: con 74 años la cuantía sigue siendo 393,00 euros y el
  # tipo de la rama lineal es el 0,0393 del art. 83.2.
  definition result.taxpayer_age equals 74
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $196.50

#[test]
declaration scope Test_W2BI20_Edad_75_Anios_En_El_Umbral:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad_75_Anios_En_El_Umbral:
  # «edad superior a 75 años» es `>= 75` (ADR 002): los 75 años exactos dan los 714 euros del segundo
  # párrafo del art. 83.1.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_Edad_76_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Edad_76_Anios:
  # Por encima del umbral de 75 la cuantía se mantiene en 714,00 euros.
  definition result.taxpayer_age equals 76
  definition result.tax_base equals $10,000.00
  assertion result.age_deduction = $714.00
```

## 2. Artículo 83 — límite de la base imponible de 20.000 euros

```catala
#[test]
declaration scope Test_W2BI20_BI_19999_99_Con_65_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_19999_99_Con_65_Anios:
  # Frontera `u - 0,01` del límite de 20.000 euros del art. 83.1: la cuantía íntegra de 393 euros.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $19,999.99
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_BI_20000_00_Con_65_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_20000_00_Con_65_Anios:
  # «igual o inferior a 20.000 euros» es `<=` (ADR 003 §1.1): en el umbral exacto la deducción sigue
  # siendo la del apartado 1 y no la rama lineal (0,0393 × 0 no restaría nada, pero el apartado 2
  # exige «superior a 20.000 euros»).
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,000.00
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_BI_20000_01_Con_65_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_20000_01_Con_65_Anios:
  # Frontera `u + 0,01`: entra la rama lineal del art. 83.2 y el céntimo de exceso resta 0,000393
  # euros, que redondean a la cuantía íntegra de 393,00 euros.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,000.01
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_BI_20000_25_Con_65_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_20000_25_Con_65_Anios:
  # 0,0393 × 0,25 = 0,009825; 393 − 0,009825 = 392,990175, que redondea a 392,99 euros: es el primer
  # céntimo que se pierde de la cuantía del apartado 1. Fija que la minoración se calcula en `decimal`
  # y se convierte a `money` una sola vez (ADR 003 §3.d.1).
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,000.25
  assertion result.age_deduction = $392.99

#[test]
declaration scope Test_W2BI20_BI_20000_00_Con_75_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_20000_00_Con_75_Anios:
  # El límite de 20.000 euros del art. 83.1 alcanza también a los 714 euros del párrafo segundo: en el
  # umbral exacto la deducción es la cuantía íntegra.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $20,000.00
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_BI_20000_01_Con_75_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_20000_01_Con_75_Anios:
  # Frontera `u + 0,01` con 75 años: 0,0714 × 0,01 = 0,000714 de minoración, que redondean a 714,00.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $20,000.01
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_BI_20000_14_Con_75_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_20000_14_Con_75_Anios:
  # 0,0714 × 0,14 = 0,009996; 714 − 0,009996 = 713,990004, que redondea a 713,99 euros: el primer
  # céntimo que se pierde de los 714 euros del art. 83.1.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $20,000.14
  assertion result.age_deduction = $713.99

#[test]
declaration scope Test_W2BI20_BI_0_Sin_Edad:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_0_Sin_Edad:
  # Base imponible de `$0.00` con menos de 65 años: el art. 83.1 exige la edad y no la base, así que
  # la deducción es `$0.00` (el punto inferior del intervalo se prueba en `$0` y en `$0.01`).
  definition result.taxpayer_age equals 60
  definition result.tax_base equals $0.00
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_BI_0_Con_65_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_0_Con_65_Anios:
  # Base imponible de `$0.00`: el art. 83.4 permite que la suma de las dos bases sea cero —bastan una
  # base general negativa y una base del ahorro nula— y el art. 83.1 da la cuantía íntegra.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $0.00
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_BI_0_01_Con_65_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_0_01_Con_65_Anios:
  # Base imponible de `$0.01`: un céntimo está muy por debajo de 20.000 euros y la cuantía no cambia.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $0.01
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_BI_0_Con_75_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_0_Con_75_Anios:
  # Base imponible de `$0.00` con 75 años: los 714 euros del art. 83.1.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $0.00
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_BI_0_01_Con_75_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_0_01_Con_75_Anios:
  # Base imponible de `$0.01` con 75 años: los 714 euros del art. 83.1.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $0.01
  assertion result.age_deduction = $714.00
```

## 3. Artículo 83 — minoración lineal y límite superior de 30.000 euros

```catala
#[test]
declaration scope Test_W2BI20_Lineal_65_Anios_En_25000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_65_Anios_En_25000:
  # Art. 83.2: 393 − 0,0393 × (25.000 − 20.000) = 393 − 196,50 = 196,50 euros.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $196.50

#[test]
declaration scope Test_W2BI20_Lineal_75_Anios_En_25000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_75_Anios_En_25000:
  # Art. 83.3: 714 − 0,0714 × (25.000 − 20.000) = 714 − 357 = 357,00 euros.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $357.00

#[test]
declaration scope Test_W2BI20_Lineal_65_Anios_En_20001:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_65_Anios_En_20001:
  # Primer euro del intervalo del art. 83.2: 393 − 0,0393 × 1 = 392,9607, que redondea a 392,96 euros.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $20,001.00
  assertion result.age_deduction = $392.96

#[test]
declaration scope Test_W2BI20_Lineal_65_Anios_En_29999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_65_Anios_En_29999_99:
  # Frontera `u - 0,01` del límite superior: 393 − 0,0393 × 9.999,99 = 0,000393 euros, que redondean a
  # `$0.00`.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $29,999.99
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Lineal_75_Anios_En_29999_99:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_75_Anios_En_29999_99:
  # La misma frontera con 75 años: 714 − 0,0714 × 9.999,99 = 0,000714 euros, que redondean a `$0.00`.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $29,999.99
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Lineal_65_Anios_En_30000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_65_Anios_En_30000:
  # «inferior a 30.000 euros» es `<` (ADR 003 §1.1): en el umbral exacto no hay deducción, porque el
  # apartado 1 tampoco alcanza (exige base igual o inferior a 20.000 euros).
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $30,000.00
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Lineal_65_Anios_En_30000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_65_Anios_En_30000_01:
  # Frontera `u + 0,01` del límite superior: por encima de 30.000 euros no hay deducción.
  definition result.taxpayer_age equals 65
  definition result.tax_base equals $30,000.01
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Lineal_75_Anios_En_30000:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_75_Anios_En_30000:
  # El límite superior de 30.000 euros también cierra la rama de los 714 euros.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $30,000.00
  assertion result.age_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Lineal_75_Anios_En_30000_01:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Lineal_75_Anios_En_30000_01:
  # Frontera `u + 0,01` del límite superior con 75 años: sin deducción.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals $30,000.01
  assertion result.age_deduction = $0.00
```

## 4. Artículo 83 — base imponible negativa (clase de entrada `negative_money`)

```catala
#[test]
declaration scope Test_W2BI20_BI_Negativa_Con_65_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_Negativa_Con_65_Anios:
  # Una base imponible de `-$1,000.00` es un dato fuera de dominio del llamador: el art. 83.4 computa
  # cero para la base general negativa y la suma no puede bajar de cero. El art. 83.1 da la cuantía
  # íntegra y la deducción nunca es negativa (ADR 003 §4.1).
  definition result.taxpayer_age equals 65
  definition result.tax_base equals -$1,000.00
  assertion result.age_deduction = $393.00

#[test]
declaration scope Test_W2BI20_BI_Negativa_Con_75_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_Negativa_Con_75_Anios:
  # La misma base imponible negativa con 75 años: los 714 euros del art. 83.1.
  definition result.taxpayer_age equals 75
  definition result.tax_base equals -$1,000.00
  assertion result.age_deduction = $714.00

#[test]
declaration scope Test_W2BI20_BI_Negativa_Con_60_Anios:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_BI_Negativa_Con_60_Anios:
  # Base imponible negativa y edad por debajo de 65: sin deducción, porque falta el requisito de edad
  # del art. 83.1.
  definition result.taxpayer_age equals 60
  definition result.tax_base equals -$1,000.00
  assertion result.age_deduction = $0.00
```

## 5. Artículo 83 quinquies — umbrales y cuantía de la viudedad

```catala
#[test]
declaration scope Test_W2BI20_Viudedad_No_Viudo:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_No_Viudo:
  # El art. 83 quinquies.1 exige ser viuda o viudo: sin esa condición no hay deducción, sea cual sea
  # la base imponible.
  definition result.widow_or_widower equals false
  definition result.tax_base equals $10,000.00
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_No_Viudo_Lineal:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_No_Viudo_Lineal:
  # Sin la condición de viudedad tampoco se aplica la rama lineal del apartado 2, aunque la base esté
  # en el intervalo: 200 − 0,0200 × 5.000 sería 100,00 euros y no lo es.
  definition result.widow_or_widower equals false
  definition result.tax_base equals $25,000.00
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_0:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_0:
  # Base imponible de `$0.00`: la cuantía íntegra de 200 euros del art. 83 quinquies.1.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $0.00
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_0_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_0_01:
  # Base imponible de `$0.01`: la cuantía íntegra de 200 euros del art. 83 quinquies.1.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $0.01
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_19999_99:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_19999_99:
  # Frontera `u - 0,01` del límite de 20.000 euros del art. 83 quinquies.1: 200,00 euros.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $19,999.99
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_20000_00:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_20000_00:
  # «igual o inferior a 20.000 euros» es `<=` (ADR 003 §1.1): en el umbral exacto la cuantía íntegra.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.00
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_20000_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_20000_01:
  # Frontera `u + 0,01`: entra el apartado 2 y 0,02 × 0,01 = 0,0002 euros de minoración, que redondean
  # a 200,00 euros.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.01
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_20000_50:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_20000_50:
  # 0,02 × 0,50 = 0,01; 200 − 0,01 = 199,99 euros: el primer céntimo que se pierde de la cuantía del
  # apartado 1.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $20,000.50
  assertion result.widowhood_deduction = $199.99

#[test]
declaration scope Test_W2BI20_Viudedad_BI_25000:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_25000:
  # Art. 83 quinquies.2: 200 − 0,0200 × (25.000 − 20.000) = 200 − 100 = 100,00 euros.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $25,000.00
  assertion result.widowhood_deduction = $100.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_29999_99:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_29999_99:
  # Frontera `u - 0,01` del límite superior: 200 − 0,02 × 9.999,99 = 0,0002 euros, que redondean a
  # `$0.00`.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $29,999.99
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_30000_00:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_30000_00:
  # «inferior a 30.000 euros» es `<` (ADR 003 §1.1): en el umbral exacto no hay deducción.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.00
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_30000_01:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_30000_01:
  # Frontera `u + 0,01` del límite superior: sin deducción por encima de 30.000 euros.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $30,000.01
  assertion result.widowhood_deduction = $0.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_Negativa:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_Negativa:
  # Base imponible negativa con la condición de viudedad acreditada: la cuantía íntegra del apartado 1,
  # que además impide una deducción negativa (ADR 003 §4.1).
  definition result.widow_or_widower equals true
  definition result.tax_base equals -$1,000.00
  assertion result.widowhood_deduction = $200.00

#[test]
declaration scope Test_W2BI20_Viudedad_BI_Negativa_No_Viudo:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Viudedad_BI_Negativa_No_Viudo:
  # Base imponible negativa sin la condición de viudedad: `$0.00`.
  definition result.widow_or_widower equals false
  definition result.tax_base equals -$1,000.00
  assertion result.widowhood_deduction = $0.00
```

## 6. Artículo 83 quinquies.4 — incompatibilidad con la deducción por edad

```catala
#[test]
declaration scope Test_W2BI20_Incompatibilidad_Las_Dos_Se_Calculan_Solas:
  output result scope Bizkaia_age_deduction.BizkaiaAgeDeduction

scope Test_W2BI20_Incompatibilidad_Las_Dos_Se_Calculan_Solas:
  # Art. 83 quinquies.4: «Esta deducción es incompatible con la deducción prevista en el artículo 83».
  # Los dos `scope` se publican por separado y no se suman (ADR 004 §2): la persona viuda de 70 años
  # con 25.000 euros de base imponible obtiene aquí la deducción por edad —393 − 0,0393 × 5.000 =
  # 196,50— y el llamador decide cuál de las dos aplica.
  definition result.taxpayer_age equals 70
  definition result.tax_base equals $25,000.00
  assertion result.age_deduction = $196.50

#[test]
declaration scope Test_W2BI20_Incompatibilidad_Viudedad_De_La_Misma_Persona:
  output result scope Bizkaia_age_deduction.BizkaiaWidowhoodDeduction

scope Test_W2BI20_Incompatibilidad_Viudedad_De_La_Misma_Persona:
  # La otra mitad del mismo supuesto: la deducción por viudedad de esa persona viuda de 70 años con
  # 25.000 euros de base imponible es 200 − 0,0200 × 5.000 = 100,00 euros. Son dos importes
  # alternativos, nunca acumulables.
  definition result.widow_or_widower equals true
  definition result.tax_base equals $25,000.00
  assertion result.widowhood_deduction = $100.00
```
