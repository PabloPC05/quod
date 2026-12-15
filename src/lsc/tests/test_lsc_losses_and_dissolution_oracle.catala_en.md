> Using Lsc_losses_and_dissolution

# Tests (Oracle) — W4-LSC-08 Reducción obligatoria y disolución por pérdidas

Escenarios independientes del art. 327 y del art. 363.1.e) y 363.1.f) de la LSC, calculados a mano
desde el texto fijado y la `catala-metadata` congelada (huella
`a3d72e31e0a6e8f7529545ed6ffebb7a07b22232b1f039abd98aa7ca1edfd1be`). Este fichero prueba el
contrato de los tres `scope` con lo que la ley manda, no con la implementación del Coder: si un caso
falla, el hallazgo es del módulo o de la spec, y se escala con el cierre JSON.

Todos los importes van en `$` (el literal `€` no parsea en `catala_en`) y ningún `money` lleva más
de dos decimales. Los capitales de los escenarios están elegidos para que las dos fracciones del
texto (la mitad y las dos terceras partes) sean exactas al céntimo, salvo el caso de redondeo
declarado en §3.4, que se resuelve a mano y sin ambigüedad.

## 1. Texto legal de referencia

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md`, líneas 3549–3554 (norma `LSC_1_2010`,
`BOE-A-2010-10544`, commit `71d07b76177e89a689b272407a8a08ec108cd77c`):

```text
###### Artículo 327. Carácter obligatorio de la reducción.

En la sociedad anónima, la reducción del capital tendrá carácter obligatorio cuando las pérdidas hayan disminuido su patrimonio neto por debajo de las dos terceras partes de la cifra del capital y hubiere transcurrido un ejercicio social sin haberse recuperado el patrimonio neto.

#### Sección 3.ª Reducción para dotar la reserva legal

```

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md`, líneas 3887–3910, el art. 363 (la nota de
consolidación del BOE va copiada sin el `>` inicial, porque este fichero no lleva más directiva que
`> Using`):

```text
###### Artículo 363. Causas de disolución.

1\. La sociedad de capital deberá disolverse:

a) Por el cese en el ejercicio de la actividad o actividades que constituyan el objeto social. En particular, se entenderá que se ha producido el cese tras un período de inactividad superior a un año.

b) Por la conclusión de la empresa que constituya su objeto.

c) Por la imposibilidad manifiesta de conseguir el fin social.

d) Por la paralización de los órganos sociales de modo que resulte imposible su funcionamiento.

e) Por pérdidas que dejen reducido el patrimonio neto a una cantidad inferior a la mitad del capital social, a no ser que éste se aumente o se reduzca en la medida suficiente, y siempre que no sea procedente solicitar la declaración de concurso.

f) Por reducción del capital social por debajo del mínimo legal, que no sea consecuencia del cumplimiento de una ley.

g) Porque el valor nominal de las participaciones sociales sin voto o de las acciones sin voto excediera de la mitad del capital social desembolsado y no se restableciera la proporción en el plazo de dos años.

h) Por cualquier otra causa establecida en los estatutos.

2\. La sociedad comanditaria por acciones deberá disolverse también por fallecimiento, cese, incapacidad o apertura de la fase de liquidación en el concurso de acreedores de todos los socios colectivos, salvo que en el plazo de seis meses y mediante modificación de los estatutos se incorpore algún socio colectivo o se acuerde la transformación de la sociedad en otro tipo social.

<small>Se modifica por el art. 1.20 de la Ley 25/2011, de 1 de agosto. [Ref. BOE-A-2011-13240](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-13240).</small>
```

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md`, líneas 173–177, el art. 4.2 al que remite el mínimo
legal del art. 363.1.f), y las líneas 161–161, el art. 3.2 sobre la sociedad comanditaria por
acciones (las dos notas, sin el `>` inicial):

```text
2\. Las sociedades comanditarias por acciones se regirán por las normas específicamente aplicables a este tipo social y, en lo que no esté en ellas previsto, por lo establecido en esta ley para las sociedades anónimas.
```

```text
2\. El capital social de la sociedad anónima no podrá ser inferior a sesenta mil euros y se expresará precisamente en esa moneda.
```

## 2. Reglas que se deducen del texto

1. **«Por debajo de» y «inferior a» son estrictos.** El art. 327 exige que el patrimonio neto quede
   *por debajo* de las dos terceras partes del capital y el art. 363.1.e) que quede *inferior* a la
   mitad. La igualdad exacta con el umbral **no** cumple el supuesto: es el punto `u` de las tres
   fronteras y en los dos `scope` el resultado es `false`.
2. **Las fracciones no se dividen: se comparan multiplicando.** «Dos terceras partes de la cifra del
   capital» se contrasta con `patrimonio neto × 3 < capital × 2`, y «la mitad del capital» con
   `patrimonio neto × 2 < capital`, que es la lectura exacta y no desplaza el umbral (ADR 003 §3.a y
   §3.b, y `rounding_notes` de la spec). Con los capitales de este fichero la fracción es exacta al
   céntimo, de modo que la comparación exacta y la del umbral redondeado coinciden y los tres
   literales de cada frontera no dependen del criterio de redondeo.
3. **El art. 327 exige tres cosas a la vez** y las tres son conjunción, no alternativa: sociedad
   anónima **y** patrimonio neto por debajo de los dos tercios **y** un ejercicio social transcurrido
   sin recuperación. Basta que falle una para que la reducción no sea obligatoria.
4. **El art. 363.1.e) lleva dos excepciones encadenadas y cada una derrota el supuesto por sí sola:**
   que el capital «se aumente o se reduzca en la medida suficiente» (primera) y que «no sea
   procedente solicitar la declaración de concurso» (segunda). El texto las une con «a no ser que …
   y siempre que no …», de modo que la disolución solo procede si **ninguna** de las dos concurre.
5. **El art. 363.1.f) también es estricto y también tiene excepción:** disolución por capital «por
   debajo del mínimo legal», salvo que la reducción «sea consecuencia del cumplimiento de una ley».
   El mínimo es un dato del llamador (`minimum_share_capital`, del art. 4, que fija un euro para la
   sociedad de responsabilidad limitada y sesenta mil euros para la anónima, art. 4.1 y 4.2).
6. **Los umbrales se publican como importe legal, con un solo redondeo.** `mandatory_reduction_threshold`
   es `2/3 × capital` y `dissolution_threshold` es `1/2 × capital`, cada uno convertido a `money` una
   sola vez (ADR 003 §3.d). Por eso los dos se aseveran aunque el supuesto no se cumpla: son la cifra
   que el llamador necesita ver, no la conclusión.
7. **No hay escala ni «cuota íntegra» en este ticket.** Los umbrales del backlog que se prueban aquí
   son `$0`, `1/2 del capital` y `2/3 del capital`; no hay tramos que ordenar, así que la regla de
   ADR 003 §1.2 sobre el límite del tramo inferior no tiene objeto en este fichero.

## 3. Cálculo a mano de cada valor esperado

Capital base de casi todos los escenarios: **`$300,000.00`**, elegido porque es divisible por 6.

| Escenario | Capital | Umbral | Patrimonio neto | Resultado |
|---|---|---|---|---|
| §4.1, 2/3 − 0,01 | `$300,000.00` | `$200,000.00` | `$199,999.99` | art. 327: `true` |
| §4.2, 2/3 exacto | `$300,000.00` | `$200,000.00` | `$200,000.00` | art. 327: `false` |
| §4.3, 2/3 + 0,01 | `$300,000.00` | `$200,000.00` | `$200,000.01` | art. 327: `false` |
| §4.13, 1/2 − 0,01 | `$300,000.00` | `$150,000.00` | `$149,999.99` | art. 363.1.e): `true` |
| §4.14, 1/2 exacto | `$300,000.00` | `$150,000.00` | `$150,000.00` | art. 363.1.e): `false` |
| §4.15, 1/2 + 0,01 | `$300,000.00` | `$150,000.00` | `$150,000.01` | art. 363.1.e): `false` |
| §4.22, mínimo − 0,01 | `$0.99` | mínimo `$1.00` | — | art. 363.1.f): `true` |
| §4.23, mínimo exacto | `$1.00` | mínimo `$1.00` | — | art. 363.1.f): `false` |
| §4.24, mínimo + 0,01 | `$1.01` | mínimo `$1.00` | — | art. 363.1.f): `false` |
| §4.25, mínimo − 0,01 con ley | `$0.99` | mínimo `$1.00` | — | art. 363.1.f): `false` (excepción) |
| §4.26, capital nulo | `$0.00` | mínimo `$1.00` | — | art. 363.1.f): `true` |
| §4.26 bis, histórico | `$2,999.99` | mínimo `$1.00` | — | art. 363.1.f): `false` |

1. **`2/3 × $300,000.00 = $200,000.00`.** `300.000,00 ÷ 3 = 100.000,00` exacto y `× 2 = 200.000,00`:
   el umbral del art. 327 no tiene fracción de céntimo.
2. **`1/2 × $300,000.00 = $150,000.00`.** Igual de exacto.
3. **Banda entre los dos umbrales.** Con `$300,000.00` de capital y `$175,000.00` de patrimonio neto,
   `175.000,00 × 3 = 525.000,00` frente a `300.000,00 × 2 = 600.000,00`: el art. 327 se cumple. Y
   `175.000,00 × 2 = 350.000,00` frente a `300.000,00`: la mitad no se alcanza, así que el art.
   363.1.e) no se cumple. Es la banda en la que la reducción es obligatoria pero la sociedad no está
   en causa de disolución por pérdidas, y el único caso de este fichero en el que los dos artículos
   discrepan.
4. **Redondeo del umbral (caso de `$100,000.00`).** `100.000,00 × 2/3 = 66.666,6666…` y
   `100.000,00 × 1/2 = 50.000,00`. La cifra legal del art. 327 redondeada una sola vez al céntimo es
   `$66,666.67`: el tercer decimal es un 6, de modo que redondeo aritmético y redondeo al par dan lo
   mismo y el valor no depende del criterio. Con `$66,666.66` de patrimonio neto el supuesto se
   cumple (`666.666,6 < 666.666,6666…`) y con `$66,666.67` no (`666.666,7 > 666.666,6666…`): los dos
   escenarios están en el fichero y distinguen la comparación exacta de una comparación contra el
   umbral ya redondeado solo en el segundo decimal, que es donde la spec congela el criterio.
5. **Patrimonio neto nulo y negativo (umbral `$0`).** Con `$0.00` el doble es `0,00` y el triple
   `0,00`: `0 < 200.000,00` y `0 < 150.000,00` se cumplen, así que los dos artículos se aplican. Con
   `$0.01` también (`0,01 < 150.000,00`). Un patrimonio neto negativo conserva su signo (ADR 023 §2)
   y también queda por debajo de los dos umbrales.
6. **Capital nulo (divisor a cero).** Con `share_capital = $0.00` los dos umbrales son `$0.00` y el
   patrimonio neto `$0.00` no queda *por debajo* de `$0.00`: ni el art. 327 ni el art. 363.1.e) se
   cumplen. El caso prueba que la comparación es estricta y que no hay una división por cero detrás.

## 4. Escenarios

### 4.1 Art. 327 — frontera inferior de las dos terceras partes (`$200,000.00 − $0.01`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Two_Thirds_Minus_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Two_Thirds_Minus_One_Cent:
  # Art. 327: «por debajo de las dos terceras partes de la cifra del capital». 2/3 de
  # $300,000.00 = $200,000.00; $199,999.99 queda por debajo por un céntimo, con la sociedad
  # anónima y el ejercicio social ya transcurrido sin recuperación.
  # -- is_public_limited_company: true (art. 327: «En la sociedad anónima»)
  # -- share_capital: $300,000.00 (art. 327: «la cifra del capital»)
  # -- net_assets: $199,999.99 (art. 327: «las pérdidas hayan disminuido su patrimonio neto»)
  # -- financial_year_elapsed_without_recovery: true (art. 327: «hubiere transcurrido un ejercicio social sin haberse recuperado el patrimonio neto»)
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $199,999.99
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = true
```

### 4.2 Art. 327 — las dos terceras partes exactas (`$200,000.00`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Two_Thirds_Exactly:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Two_Thirds_Exactly:
  # Art. 327: la igualdad con las dos terceras partes no queda «por debajo» de ellas, así que la
  # reducción no es obligatoria aunque el ejercicio haya transcurrido sin recuperación.
  # -- is_public_limited_company: true (art. 327: «En la sociedad anónima»)
  # -- share_capital: $300,000.00
  # -- net_assets: $200,000.00 (= 2/3 del capital, no por debajo)
  # -- financial_year_elapsed_without_recovery: true (el otro requisito sí se cumple)
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $200,000.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = false
```

### 4.3 Art. 327 — frontera superior de las dos terceras partes (`$200,000.00 + $0.01`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Two_Thirds_Plus_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Two_Thirds_Plus_One_Cent:
  # Art. 327: un céntimo por encima de las dos terceras partes deja de cumplir el supuesto.
  # -- is_public_limited_company: true
  # -- share_capital: $300,000.00
  # -- net_assets: $200,000.01 (por encima de 2/3 del capital)
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $200,000.01
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = false
```

### 4.4 Art. 327 — falta el ejercicio social transcurrido

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Financial_Year_Not_Elapsed:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Financial_Year_Not_Elapsed:
  # Art. 327: el patrimonio neto está por debajo de los dos tercios, pero el ejercicio social no ha
  # transcurrido sin recuperación, y el texto exige las dos cosas («y hubiere transcurrido»). El
  # umbral se publica igual porque es una cifra legal, no la conclusión.
  # -- is_public_limited_company: true
  # -- share_capital: $300,000.00
  # -- net_assets: $199,999.99 (por debajo de 2/3 del capital)
  # -- financial_year_elapsed_without_recovery: false (art. 327: no ha transcurrido el ejercicio social)
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $199,999.99
  definition result.financial_year_elapsed_without_recovery equals false
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = false
```

### 4.5 Art. 327 — sociedad que no es anónima

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Not_A_Public_Limited_Company:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Not_A_Public_Limited_Company:
  # Art. 327: el precepto empieza «En la sociedad anónima», así que una sociedad de
  # responsabilidad limitada con el patrimonio neto a cero no cae en su supuesto, por mucho que se
  # cumplan los otros dos requisitos. El umbral sigue siendo la cifra legal: 2/3 del capital, que es
  # aritmética y no depende del tipo social.
  # -- is_public_limited_company: false (sociedad de responsabilidad limitada)
  # -- share_capital: $300,000.00
  # -- net_assets: $0.00
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals false
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $0.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = false
```

### 4.6 Art. 327 — umbral `$0`: patrimonio neto nulo

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Net_Assets_Zero:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Net_Assets_Zero:
  # Umbral $0 del backlog (art. 327 con patrimonio neto nulo): 0 < 200,000.00, el supuesto se cumple.
  # -- is_public_limited_company: true
  # -- share_capital: $300,000.00
  # -- net_assets: $0.00 (patrimonio neto nulo)
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $0.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = true
```

### 4.7 Art. 327 — umbral `$0`: patrimonio neto de un céntimo

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Net_Assets_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Net_Assets_One_Cent:
  # Umbral $0 del backlog, punto superior: 0,01 < 200,000.00, el supuesto se cumple.
  # -- is_public_limited_company: true
  # -- share_capital: $300,000.00
  # -- net_assets: $0.01
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $0.01
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = true
```

### 4.8 Art. 327 — patrimonio neto negativo (clase `negative_money`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Negative_Net_Assets:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Negative_Net_Assets:
  # Evidencia de negative_money (AGENTS.md §2 y §3): un patrimonio neto negativo no es una base
  # liquidable, pero el art. 327 no pone suelo — «las pérdidas hayan disminuido su patrimonio neto»
  # admite que lo dejen en negativo, y el signo se conserva (ADR 023 §2). −50,000.00 < 200,000.00.
  # -- is_public_limited_company: true
  # -- share_capital: $300,000.00
  # -- net_assets: -$50,000.00 (pérdidas que dejan el patrimonio neto en negativo)
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals -$50,000.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $200,000.00
  assertion result.mandatory_capital_reduction_due = true
```

### 4.9 Art. 327 — capital nulo (divisor a cero)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Zero_Capital:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Zero_Capital:
  # Capital a cero, que es el divisor que hay que blindar antes de calcular las dos terceras partes:
  # 2/3 de $0.00 es $0.00 y el patrimonio neto nulo no queda por debajo de $0.00, así que el
  # supuesto no se cumple y el módulo no divide por cero.
  # -- is_public_limited_company: true
  # -- share_capital: $0.00
  # -- net_assets: $0.00
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $0.00
  definition result.net_assets equals $0.00
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $0.00
  assertion result.mandatory_capital_reduction_due = false
```

### 4.10 Art. 327 — redondeo único del umbral sobre un capital no divisible por tres

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Threshold_Rounding_Below:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Threshold_Rounding_Below:
  # 2/3 de $100,000.00 = 66,666.6666…; el umbral publicado, con un solo redondeo al céntimo, es
  # $66,666.67 (el tercer decimal es 6, así que redondeo aritmético y redondeo al par coinciden).
  # Con $66,666.66 el patrimonio neto queda por debajo del umbral exacto y el supuesto se cumple.
  # -- is_public_limited_company: true
  # -- share_capital: $100,000.00
  # -- net_assets: $66,666.66
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $66,666.66
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $66,666.67
  assertion result.mandatory_capital_reduction_due = true
```

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Threshold_Rounding_Above:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Threshold_Rounding_Above:
  # El mismo capital: $66,666.67 ya supera las dos terceras partes exactas (66,666.6666…) por un
  # céntimo, así que el supuesto no se cumple. Es el par que distingue comparar contra la fracción
  # exacta de comparar contra una cifra truncada a céntimos.
  # -- is_public_limited_company: true
  # -- share_capital: $100,000.00
  # -- net_assets: $66,666.67
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $100,000.00
  definition result.net_assets equals $66,666.67
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $66,666.67
  assertion result.mandatory_capital_reduction_due = false
```

### 4.11 Art. 327 — capital de nueve millones

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_327_Large_Capital:
  output result scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction

scope Test_Lsc_Losses_And_Dissolution_327_Large_Capital:
  # Magnitud grande, misma aritmética: 2/3 de $9,000,000.00 = $6,000,000.00 exacto, y
  # $5,999,999.99 queda por debajo por un céntimo.
  # -- is_public_limited_company: true
  # -- share_capital: $9,000,000.00
  # -- net_assets: $5,999,999.99
  # -- financial_year_elapsed_without_recovery: true
  definition result.is_public_limited_company equals true
  definition result.share_capital equals $9,000,000.00
  definition result.net_assets equals $5,999,999.99
  definition result.financial_year_elapsed_without_recovery equals true
  assertion result.mandatory_reduction_threshold = $6,000,000.00
  assertion result.mandatory_capital_reduction_due = true
```

### 4.12 Art. 363.1.e) — frontera inferior de la mitad (`$150,000.00 − $0.01`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Half_Minus_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Half_Minus_One_Cent:
  # Art. 363.1.e): «inferior a la mitad del capital social». 1/2 de $300,000.00 = $150,000.00;
  # $149,999.99 es inferior por un céntimo y ninguna de las dos excepciones concurre.
  # -- share_capital: $300,000.00 (art. 363.1.e): «la mitad del capital social»)
  # -- net_assets: $149,999.99 (art. 363.1.e): «pérdidas que dejen reducido el patrimonio neto»)
  # -- capital_modified_to_sufficient_amount: false (art. 363.1.e): no se aumenta ni se reduce el capital)
  # -- insolvency_proceedings_applicable: false (art. 363.1.e): no procede solicitar el concurso)
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $149,999.99
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = true
```

### 4.13 Art. 363.1.e) — la mitad exacta (`$150,000.00`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Half_Exactly:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Half_Exactly:
  # Art. 363.1.e): «inferior a la mitad», no «igual o inferior». Un patrimonio neto exactamente
  # igual a la mitad del capital no es causa de disolución.
  # -- share_capital: $300,000.00
  # -- net_assets: $150,000.00 (= 1/2 del capital, no inferior)
  # -- capital_modified_to_sufficient_amount: false
  # -- insolvency_proceedings_applicable: false
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $150,000.00
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = false
```

### 4.14 Art. 363.1.e) — frontera superior de la mitad (`$150,000.00 + $0.01`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Half_Plus_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Half_Plus_One_Cent:
  # Un céntimo por encima de la mitad y el supuesto deja de cumplirse.
  # -- share_capital: $300,000.00
  # -- net_assets: $150,000.01 (por encima de 1/2 del capital)
  # -- capital_modified_to_sufficient_amount: false
  # -- insolvency_proceedings_applicable: false
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $150,000.01
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = false
```

### 4.15 Art. 363.1.e) — primera excepción: el capital se modifica en la medida suficiente

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Capital_Modified:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Capital_Modified:
  # Art. 363.1.e), primera excepción: «a no ser que éste se aumente o se reduzca en la medida
  # suficiente». El patrimonio neto está por debajo de la mitad, pero la excepción derrota el
  # supuesto por sí sola, sin necesidad de la segunda.
  # -- share_capital: $300,000.00
  # -- net_assets: $149,999.99
  # -- capital_modified_to_sufficient_amount: true (art. 363.1.e): el capital se aumentó o redujo en la medida suficiente)
  # -- insolvency_proceedings_applicable: false
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $149,999.99
  definition result.capital_modified_to_sufficient_amount equals true
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = false
```

### 4.16 Art. 363.1.e) — segunda excepción: procede solicitar el concurso

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Insolvency_Applicable:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Insolvency_Applicable:
  # Art. 363.1.e), segunda excepción: «siempre que no sea procedente solicitar la declaración de
  # concurso». Si procede, no hay disolución por esta letra aunque el patrimonio neto esté por
  # debajo de la mitad, porque la ley manda el concurso como cauce.
  # -- share_capital: $300,000.00
  # -- net_assets: $149,999.99
  # -- capital_modified_to_sufficient_amount: false
  # -- insolvency_proceedings_applicable: true (art. 363.1.e): procede solicitar la declaración de concurso)
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $149,999.99
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals true
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = false
```

### 4.17 Art. 363.1.e) — las dos excepciones a la vez

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Both_Exceptions:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Both_Exceptions:
  # Las dos excepciones concurren: el resultado es el mismo `false` y ninguna de las dos «gana» a la
  # otra, que es lo que exige encadenar excepciones y no hermanarlas (AGENTS.md §1.2).
  # -- share_capital: $300,000.00
  # -- net_assets: $149,999.99
  # -- capital_modified_to_sufficient_amount: true
  # -- insolvency_proceedings_applicable: true
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $149,999.99
  definition result.capital_modified_to_sufficient_amount equals true
  definition result.insolvency_proceedings_applicable equals true
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = false
```

### 4.18 Art. 363.1.e) — umbral `$0`: patrimonio neto nulo

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Net_Assets_Zero:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Net_Assets_Zero:
  # Umbral $0 del backlog (art. 363.1.e) con patrimonio neto nulo): 0 < 150,000.00.
  # -- share_capital: $300,000.00
  # -- net_assets: $0.00
  # -- capital_modified_to_sufficient_amount: false
  # -- insolvency_proceedings_applicable: false
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $0.00
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = true
```

### 4.19 Art. 363.1.e) — umbral `$0`: patrimonio neto de un céntimo

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Net_Assets_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Net_Assets_One_Cent:
  # Punto superior del umbral $0: 0,01 < 150,000.00.
  # -- share_capital: $300,000.00
  # -- net_assets: $0.01
  # -- capital_modified_to_sufficient_amount: false
  # -- insolvency_proceedings_applicable: false
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals $0.01
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = true
```

### 4.20 Art. 363.1.e) — patrimonio neto negativo

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Negative_Net_Assets:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Negative_Net_Assets:
  # Segunda evidencia de negative_money: −1,000.00 < 150,000.00, con el signo conservado.
  # -- share_capital: $300,000.00
  # -- net_assets: -$1,000.00
  # -- capital_modified_to_sufficient_amount: false
  # -- insolvency_proceedings_applicable: false
  definition result.share_capital equals $300,000.00
  definition result.net_assets equals -$1,000.00
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $150,000.00
  assertion result.dissolution_by_losses_due = true
```

### 4.21 Art. 363.1.e) — capital nulo

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363_Zero_Capital:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_363_Zero_Capital:
  # Capital a cero: 1/2 de $0.00 es $0.00 y un patrimonio neto nulo no es «inferior» a cero, así que
  # el supuesto no se cumple y el módulo no divide por cero.
  # -- share_capital: $0.00
  # -- net_assets: $0.00
  # -- capital_modified_to_sufficient_amount: false
  # -- insolvency_proceedings_applicable: false
  definition result.share_capital equals $0.00
  definition result.net_assets equals $0.00
  definition result.capital_modified_to_sufficient_amount equals false
  definition result.insolvency_proceedings_applicable equals false
  assertion result.dissolution_threshold = $0.00
  assertion result.dissolution_by_losses_due = false
```

### 4.22 Art. 363.1.f) — frontera inferior al mínimo legal de la limitada (`$1.00 − $0.01`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363f_Minimum_Minus_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_Lsc_Losses_And_Dissolution_363f_Minimum_Minus_One_Cent:
  # Art. 363.1.f): «por debajo del mínimo legal». El mínimo de la sociedad de responsabilidad
  # limitada es un euro (art. 4.1, párrafo primero: «no podrá ser inferior a un euro»), no los tres
  # mil euros del párrafo segundo, que son el umbral de su régimen de reserva legal y de
  # responsabilidad solidaria (§4.26 bis). Con el mínimo en $1.00, $0.99 está por debajo y la
  # reducción no es consecuencia del cumplimiento de una ley.
  # -- share_capital: $0.99 (art. 363.1.f): «reducción del capital social por debajo del mínimo legal»)
  # -- minimum_share_capital: $1.00 (art. 4.1, párrafo primero, mínimo de la sociedad de responsabilidad limitada)
  # -- consequence_of_legal_compliance: false (art. 363.1.f): no deriva del cumplimiento de una ley)
  definition result.share_capital equals $0.99
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = true
```

### 4.23 Art. 363.1.f) — capital exactamente igual al mínimo legal de la limitada

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363f_Minimum_Exactly:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_Lsc_Losses_And_Dissolution_363f_Minimum_Exactly:
  # «Por debajo del mínimo legal» no incluye la igualdad: un capital de $1.00 con el mínimo de la
  # limitada en $1.00 (art. 4.1, párrafo primero) no está por debajo.
  # -- share_capital: $1.00 (art. 363.1.f): no está por debajo del mínimo legal)
  # -- minimum_share_capital: $1.00 (art. 4.1, párrafo primero)
  # -- consequence_of_legal_compliance: false
  definition result.share_capital equals $1.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = false
```

### 4.24 Art. 363.1.f) — frontera superior al mínimo legal de la limitada (`$1.00 + $0.01`)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363f_Minimum_Plus_One_Cent:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_Lsc_Losses_And_Dissolution_363f_Minimum_Plus_One_Cent:
  # Un céntimo por encima del mínimo legal de un euro (art. 4.1, párrafo primero) y la causa de
  # disolución no concurre.
  # -- share_capital: $1.01 (art. 363.1.f): por encima del mínimo legal)
  # -- minimum_share_capital: $1.00 (art. 4.1, párrafo primero)
  # -- consequence_of_legal_compliance: false
  definition result.share_capital equals $1.01
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = false
```

### 4.25 Art. 363.1.f) — excepción del cumplimiento de una ley

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363f_Consequence_Of_Legal_Compliance:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_Lsc_Losses_And_Dissolution_363f_Consequence_Of_Legal_Compliance:
  # Art. 363.1.f), excepción: «que no sea consecuencia del cumplimiento de una ley». El capital está
  # por debajo del mínimo de un euro (art. 4.1, párrafo primero), pero la reducción la impone una
  # ley, así que no hay causa de disolución.
  # -- share_capital: $0.99
  # -- minimum_share_capital: $1.00 (art. 4.1, párrafo primero)
  # -- consequence_of_legal_compliance: true (art. 363.1.f): la reducción es consecuencia del cumplimiento de una ley)
  definition result.share_capital equals $0.99
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.dissolution_by_capital_below_minimum_due = false
```

### 4.26 Art. 363.1.f) — capital nulo frente al mínimo legal de la limitada

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363f_Zero_Capital:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_Lsc_Losses_And_Dissolution_363f_Zero_Capital:
  # Capital a cero, el extremo inferior del umbral: 0 < 1.00 (mínimo de la limitada, art. 4.1,
  # párrafo primero) y la reducción no deriva de una ley.
  # -- share_capital: $0.00
  # -- minimum_share_capital: $1.00 (art. 4.1, párrafo primero)
  # -- consequence_of_legal_compliance: false
  definition result.share_capital equals $0.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = true
```

### 4.26 bis Histórico excluido — los `$3,000.00` no son el mínimo legal sino el umbral del art. 4.1, párrafo segundo

Este apartado **no** es una medida del art. 363.1.f) sobre un capital de `$2,999.99`: es la
comprobación de que el régimen de los tres mil euros del art. 4.1, párrafo segundo, no es el mínimo
legal. Conserva, como evidencia, el caso que traía la primera pasada de este fichero, que sembraba
`minimum_share_capital = $3,000.00` llamándolo «mínimo legal de la sociedad de responsabilidad
limitada (art. 4.1)» y afirmaba, con esa siembra, que una limitada con `$2,999.99` de capital está
por debajo del mínimo legal y debe disolverse:

| Caso histórico (primera pasada) | Capital | Mínimo sembrado | Conclusión que afirmaba |
|---|---|---|---|
| §4.22 original, mínimo − 0,01 | `$2,999.99` | `$3,000.00` | art. 363.1.f): `true` |
| §4.23 original, mínimo exacto | `$3,000.00` | `$3,000.00` | art. 363.1.f): `false` |
| §4.24 original, mínimo + 0,01 | `$3,000.01` | `$3,000.00` | art. 363.1.f): `false` |
| §4.25 original, excepción del cumplimiento de una ley | `$2,999.99` | `$3,000.00` | art. 363.1.f): `false` |
| §4.26 original, capital nulo | `$0.00` | `$3,000.00` | art. 363.1.f): `true` |

Esa siembra es falsa. `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:165` (art. 4.1, párrafo primero)
dice literalmente:

```text
1\. El capital de la sociedad de responsabilidad limitada no podrá ser inferior a un euro y se expresará precisamente en esa moneda.
```

El mínimo legal de la limitada es, por tanto, **un euro**, y una sociedad con `$2,999.99` de capital
tiene 2.999 veces ese mínimo. Los tres mil euros no aparecen en el párrafo que fija el mínimo, sino
en los tres párrafos siguientes, que no fijan mínimo alguno sino el régimen aplicable *mientras* el
capital no los alcance (`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:167-171`):

- `:167` — «Mientras el capital de las sociedades de responsabilidad limitada no alcance la cifra de
  tres mil euros, se aplicarán las siguientes reglas».
- `:169` — primera regla: destinar a la reserva legal «una cifra al menos igual al 20 por ciento del
  beneficio hasta que dicha reserva junto con el capital social alcance el importe de tres mil
  euros».
- `:171` — segunda regla: en liquidación con patrimonio insuficiente, los socios «responderán
  solidariamente de la diferencia entre el importe de tres mil euros y la cifra del capital
  suscrito».

De ahí que los `$3,000.00` sean el **umbral del régimen del párrafo segundo del art. 4.1** (dotación
de la reserva legal y responsabilidad solidaria por la diferencia) y no el capital mínimo legal; el
mínimo que mide el art. 363.1.f) es el del párrafo primero para la limitada y el del art. 4.2 para
la anónima (`:173`, «no podrá ser inferior a sesenta mil euros»). Un capital de `$2,999.99` está,
pues, muy por encima del mínimo legal: la causa de disolución del art. 363.1.f) no concurre.

El test que sigue no mide el art. 363.1.f) sobre ese capital con el mínimo real —esa medida,
con el mínimo de `$1.00`, es la de §4.22–§4.26— sino que deja constancia de la conclusión jurídica
correcta para el capital del caso histórico: con `minimum_share_capital = $1.00`, el resultado es
`false`.

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363f_Historical_Three_Thousand_Is_Not_The_Minimum:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_Lsc_Losses_And_Dissolution_363f_Historical_Three_Thousand_Is_Not_The_Minimum:
  # Caso histórico excluido: mismo capital que la primera pasada ($2,999.99) y el mínimo real de la
  # limitada, un euro (art. 4.1, párrafo primero). $2,999.99 supera el mínimo, así que no hay
  # reducción por debajo del mínimo legal aunque el capital no llegue a los tres mil euros, que son
  # el umbral del párrafo segundo (reserva legal y responsabilidad solidaria), no el mínimo.
  # -- share_capital: $2,999.99 (caso histórico: por debajo de los $3,000.00 del párrafo segundo, muy por encima del mínimo)
  # -- minimum_share_capital: $1.00 (art. 4.1, párrafo primero, y no los $3,000.00 del párrafo segundo)
  # -- consequence_of_legal_compliance: false
  definition result.share_capital equals $2,999.99
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = false
```

### 4.27 Art. 363.1.f) — mínimo de la sociedad anónima (art. 4.2)

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_363f_Public_Limited_Company_Minimum:
  output result scope Lsc_losses_and_dissolution.LscDissolutionByCapitalBelowLegalMinimum

scope Test_Lsc_Losses_And_Dissolution_363f_Public_Limited_Company_Minimum:
  # El mínimo legal es un dato del llamador porque depende del tipo social: el art. 4.2 lo fija en
  # sesenta mil euros para la sociedad anónima y el art. 4.1 en un euro para la limitada (con las
  # reglas de los tres mil euros mientras no los alcance). Aquí el capital está un céntimo por
  # debajo del mínimo de la anónima.
  # -- share_capital: $59,999.99 (art. 363.1.f): por debajo del mínimo legal de la anónima)
  # -- minimum_share_capital: $60,000.00 (art. 4.2, mínimo de la sociedad anónima)
  # -- consequence_of_legal_compliance: false
  definition result.share_capital equals $59,999.99
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.dissolution_by_capital_below_minimum_due = true
```

### 4.28 Los dos artículos a la vez — banda entre la mitad y los dos tercios

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_Band_Between_Half_And_Two_Thirds:
  output reduction scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction
  output dissolution scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_Band_Between_Half_And_Two_Thirds:
  # Capital $300,000.00 y patrimonio neto $175,000.00: por debajo de los dos tercios
  # (175,000.00 × 3 = 525,000.00 < 600,000.00 = 300,000.00 × 2), así que el art. 327 obliga a
  # reducir; pero no por debajo de la mitad (175,000.00 × 2 = 350,000.00 > 300,000.00), así que el
  # art. 363.1.e) no concurre. Es la banda en que los dos artículos discrepan y el caso que impide
  # confundir los dos umbrales.
  # -- is_public_limited_company: true (art. 327)
  # -- share_capital: $300,000.00 (art. 327 y art. 363.1.e))
  # -- net_assets: $175,000.00
  # -- financial_year_elapsed_without_recovery: true (art. 327)
  # -- capital_modified_to_sufficient_amount: false (art. 363.1.e))
  # -- insolvency_proceedings_applicable: false (art. 363.1.e))
  definition reduction.is_public_limited_company equals true
  definition reduction.share_capital equals $300,000.00
  definition reduction.net_assets equals $175,000.00
  definition reduction.financial_year_elapsed_without_recovery equals true
  definition dissolution.share_capital equals $300,000.00
  definition dissolution.net_assets equals $175,000.00
  definition dissolution.capital_modified_to_sufficient_amount equals false
  definition dissolution.insolvency_proceedings_applicable equals false
  assertion reduction.mandatory_reduction_threshold = $200,000.00
  assertion reduction.mandatory_capital_reduction_due = true
  assertion dissolution.dissolution_threshold = $150,000.00
  assertion dissolution.dissolution_by_losses_due = false
```

### 4.29 Los dos artículos a la vez — por debajo de la mitad

```catala
#[test]
declaration scope Test_Lsc_Losses_And_Dissolution_Both_Articles_Below_Half:
  output reduction scope Lsc_losses_and_dissolution.LscMandatoryCapitalReduction
  output dissolution scope Lsc_losses_and_dissolution.LscDissolutionByLosses

scope Test_Lsc_Losses_And_Dissolution_Both_Articles_Below_Half:
  # Patrimonio neto $149,999.99 con capital $300,000.00: por debajo de la mitad y, por tanto, por
  # debajo de los dos tercios. Los dos artículos se cumplen a la vez, sin excepciones.
  # -- is_public_limited_company: true (art. 327)
  # -- share_capital: $300,000.00
  # -- net_assets: $149,999.99
  # -- financial_year_elapsed_without_recovery: true (art. 327)
  # -- capital_modified_to_sufficient_amount: false (art. 363.1.e))
  # -- insolvency_proceedings_applicable: false (art. 363.1.e))
  definition reduction.is_public_limited_company equals true
  definition reduction.share_capital equals $300,000.00
  definition reduction.net_assets equals $149,999.99
  definition reduction.financial_year_elapsed_without_recovery equals true
  definition dissolution.share_capital equals $300,000.00
  definition dissolution.net_assets equals $149,999.99
  definition dissolution.capital_modified_to_sufficient_amount equals false
  definition dissolution.insolvency_proceedings_applicable equals false
  assertion reduction.mandatory_reduction_threshold = $200,000.00
  assertion reduction.mandatory_capital_reduction_due = true
  assertion dissolution.dissolution_threshold = $150,000.00
  assertion dissolution.dissolution_by_losses_due = true
```

## 5. Cobertura y lo que estos tests no prueban

- **Umbrales del backlog.** `2/3 del capital` (art. 327) en §4.1–§4.3 y §4.10, `1/2 del capital`
  (art. 363.1.e)) en §4.12–§4.14 y `$0` en §4.6, §4.7, §4.18, §4.19 y §4.21. Cada frontera `u`
  lleva sus tres literales `u − 0.01`, `u` y `u + 0.01`, y el umbral `$0` lleva `$0.00` y `$0.01`,
  que es su punto inferior admisible.
- **Mínimo legal** (art. 363.1.f)): `$0.99`, `$1.00` y `$1.01` frente al mínimo de un euro de la
  limitada (art. 4.1, párrafo primero) en §4.22–§4.24, la excepción del cumplimiento de una ley en
  §4.25, el capital nulo de §4.26 frente al mismo mínimo real y el mínimo de la anónima en §4.27
  (`$59,999.99` frente a `$60,000.00`, art. 4.2). §4.26 bis conserva como caso histórico excluido
  los `$2,999.99` / `$3,000.00` de la primera pasada, para dejar constancia de que los tres mil
  euros del art. 4.1, párrafo segundo, son el umbral de su régimen de reserva legal y
  responsabilidad solidaria y no el capital mínimo legal.
- **Clase de entrada `negative_money`**, la única que declara el ticket: §4.8 y §4.20, con los
  literales `-$50,000.00` y `-$1,000.00`.
- **Divisor a cero:** los dos capitales nulos de §4.9 y §4.21, que son el denominador de las dos
  fracciones del texto.
- **Lo que no se puede aseverar aquí.** Los tres `internal` de la spec
  (`net_assets_below_two_thirds`, `net_assets_below_half` y `capital_below_legal_minimum`) no son
  accesibles desde un escenario de test, así que se prueban indirectamente por los dos caminos de su
  salida booleana, que es la práctica del resto de la Oleada.
- **Fronteras de fecha y listas** no aplican: el ticket no declara `boundary_dates` ni
  `empty_and_singleton_list`, y el art. 327 entra como hecho booleano del llamador
  (`financial_year_elapsed_without_recovery`), sin fechas que computar (ADR 020).
- **La frontera del ejercicio social** («un ejercicio social sin haberse recuperado el patrimonio
  neto») no tiene un umbral en importe ni en días en este ticket: es un hecho del llamador, porque
  `sources/` no fija el cómputo del ejercicio social como plazo de días (ADR 003 §4.2 y ADR 020).
  Por eso los dos valores del booleano se prueban en §4.1 (`true`) y §4.4 (`false`).
