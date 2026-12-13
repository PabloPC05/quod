> Using Lsc_minimum_capital

# Tests (Oracle) — W4-LSC-01 Capital social mínimo (art. 4) y prohibición de capital inferior al mínimo legal (art. 5)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).

Fuente única: `sources/lsc_1_2010/2026/BOE-A-2010-10544.md` (BOE-A-2010-10544, commit
`71d07b76177e89a689b272407a8a08ec108cd77c`), art. 4 en las líneas 163-177 y art. 5 en las líneas
189-199.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`0b561ff218a62f263d36014743d707efedf3320561204ab8a5a7d08192565e85`, la de la recongelación del
ADR 030 §8.1 —que solo enmienda comentarios y no mueve un solo campo—. Los tres *scope* del ticket son
`LscMinimumShareCapital`, `LscCapitalBelowLegalMinimum` y `LscSubMinimumCapitalRules`, y todos los
escenarios de este fichero se declaran con el prefijo `Test_W4LSC01_`, que es el prefijo de este
ticket y de ningún otro.

## 0. Texto fijado que se aplica

```text
###### Artículo 4. Capital social mínimo.

1\. El capital de la sociedad de responsabilidad limitada no podrá ser inferior a un euro y se expresará precisamente en esa moneda.

Mientras el capital de las sociedades de responsabilidad limitada no alcance la cifra de tres mil euros, se aplicarán las siguientes reglas:

Deberá destinarse a la reserva legal una cifra al menos igual al 20 por ciento del beneficio hasta que dicha reserva junto con el capital social alcance el importe de tres mil euros.

En caso de liquidación, voluntaria o forzosa, si el patrimonio de la sociedad fuera insuficiente para atender el pago de las obligaciones sociales, los socios responderán solidariamente de la diferencia entre el importe de tres mil euros y la cifra del capital suscrito.

2\. El capital social de la sociedad anónima no podrá ser inferior a sesenta mil euros y se expresará precisamente en esa moneda.

<small>Se modifica por el art. 2.1 de la Ley 18/2022, de 28 de septiembre. [Ref. BOE-A-2022-15818#a2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-15818)</small>

<small>Se modifica por el art. 12.1 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>
```

```text
###### Artículo 5. Prohibición de capital inferior al mínimo legal.

No se autorizarán escrituras de constitución de sociedad de capital que tengan una cifra de capital social inferior al legalmente establecido, ni escrituras de modificación del capital social que lo dejen reducido por debajo de dicha cifra, salvo que sea consecuencia del cumplimiento de una ley.

<small>Se modifica por el art. 2.3 de la Ley 18/2022, de 28 de septiembre. [Ref. BOE-A-2022-15818#a2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-15818)</small>

<small>Se modifica por el art. 12.3 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

### CAPÍTULO II. Denominación, nacionalidad y domicilio

#### Sección 1.ª Denominación
```

El art. 4.1 tiene **cuatro párrafos y ningún apartado letrado**: el BOE los publica sueltos en las
líneas 165 (el mínimo del euro), 167 (el chapeau «Mientras el capital … no alcance la cifra de tres
mil euros»), 169 (la reserva del 20 por ciento) y 171 (la responsabilidad solidaria), y ese texto
consolidado no numera con letras ninguno de ellos. Por eso este fichero los cita siempre como «párrafo
primero» a «párrafo cuarto» y en ningún sitio como «letra c)»: la letra no existe contra `sources/`
(ADR 030 §1.4). El art. 4 bis figura como **(Suprimido)** por el art. 2.2 de la Ley 18/2022 (líneas
179-183) y no se modela; las dos reglas de los párrafos tercero y cuarto siguen vigentes y son las de
`LscSubMinimumCapitalRules` (ADR 020 §4).

## 1. Contrato de lectura: qué dice el texto y qué se espera

### 1.1 Los tres *scope* y su cadena

| *Scope* | Artículo | Qué publica |
| :--- | :--- | :--- |
| `LscMinimumShareCapital` | 4.1 y 4.2 | El mínimo legal del tipo social: un euro para la sociedad de responsabilidad limitada y sesenta mil euros para la anónima |
| `LscCapitalBelowLegalMinimum` | 5 | Si la cifra escriturada queda por debajo de ese mínimo, con la excepción del «salvo que sea consecuencia del cumplimiento de una ley» |
| `LscSubMinimumCapitalRules` | 4.1, párrafos segundo a cuarto | Mientras el capital de la limitada no alcance tres mil euros: la dotación del 20 por ciento del beneficio a la reserva legal y la responsabilidad solidaria de los socios en la liquidación |

Los dos primeros se encadenan por el llamador (`minimum_share_capital` del art. 4 es la entrada del
art. 5), como fija la spec; el tercero es independiente y recibe el capital social del balance.

### 1.2 El art. 4.1 y el art. 4.2 fijan dos mínimos, no uno

«El capital de la sociedad de responsabilidad limitada no podrá ser inferior a un euro» (4.1) y «El
capital social de la sociedad anónima no podrá ser inferior a sesenta mil euros» (4.2). El tipo
social lo declara el llamador (`is_limited_liability_company`), porque la LSC no lo deduce de ningún
dato económico: por eso el mínimo es un importe publicado y no un booleano, y por eso el art. 5
compara cada cifra con el mínimo de su tipo sin duplicar los umbrales.

### 1.3 Art. 5: «inferior» y «por debajo» son estrictamente menores

El precepto prohíbe las escrituras «que tengan una cifra de capital social **inferior** al legalmente
establecido» y las que «lo dejen reducido **por debajo** de dicha cifra». Las dos expresiones son
desigualdad estricta, igual que el «no podrá ser inferior a» del art. 4: la cifra **igual** al mínimo
no queda por debajo del mínimo y la escritura se autoriza. Eso es lo que fija `$1.00` y `$60,000.00`
en `false` y sus `u - 0.01` en `true`.

La única excepción —«**salvo que** sea consecuencia del cumplimiento de una ley»— entra como hecho
del llamador (`consequence_of_legal_compliance`), porque calificar la causa de la reducción exige
leer la ley que la manda y esa ley no está en `sources/` (ADR 003 §4.2). Cuando concurre, la salida
es `false` aunque la cifra esté por debajo: la excepción legal prevalece sobre la prohibición y el
módulo no califica la escritura, solo dice si la cifra queda corta.

### 1.4 Art. 4.1, párrafo segundo: el chapeau alcanza a las dos reglas

«**Mientras el capital de las sociedades de responsabilidad limitada no alcance la cifra de tres mil
euros, se aplicarán las siguientes reglas**». El chapeau delimita sujeto (solo la limitada) y umbral
(solo por debajo de tres mil euros), y las dos reglas que siguen dependen de él:

- `sub_minimum_capital_rules_apply` = tipo limitada **y** capital estrictamente menor que
  `$3,000.00`. «No alcance» excluye el propio umbral: en `$3,000.00` las reglas ya no se aplican.
  Es la misma lectura que el ADR 003 §1.2 fija para los tramos de una escala —el límite pertenece al
  lado que ya ha llegado—, aplicada a un umbral que no es de escala.
- Una sociedad anónima con dos mil euros de capital no cae en el régimen del art. 4.1: su mínimo es
  el del art. 4.2 y su eventual ilegalidad la resuelve el art. 5, no este párrafo.

### 1.5 La dotación del 20 por ciento: qué se minora y con qué tope

«Deberá destinarse a la reserva legal una cifra **al menos igual al 20 por ciento del beneficio
hasta que dicha reserva junto con el capital social alcance el importe de tres mil euros**».

1. **La base es el beneficio del ejercicio**: `20 %` de `profit_of_the_year`, aplicado una sola vez
   (`0.20` en `decimal` y una única conversión a `money`, ADR 003 §3.d).
2. **El tope es lo que falta para tres mil euros contando reserva y capital**: el «hasta que» no
   habla solo del capital, habla de «dicha reserva **junto con** el capital social». La magnitud que
   falta es `$3,000.00 - capital - reserva legal`, con **el signo de los dos sustraendos** —el
   capital social y el saldo de la reserva son importes que el precepto nombra y resta, y acotar
   cualquiera de ellos antes de operar cambiaría el resultado de una resta que el texto manda hacer
   con esa cifra (ADR 030 §1.3)—. El suelo `$0` recae sobre el **resultado**, y solo porque el
   «hasta que … alcance» es una obligación de dar que cesa al llegar a la cifra: si la suma ya
   alcanzó los tres mil euros, la obligación está agotada y no hay dotación, aunque el capital siga
   por debajo del umbral (una limitada con dos mil euros de capital y mil de reserva ya llegó a tres
   mil). La spec lo nombra `reserve_amount_missing_from_threshold`, y por eso el tope se aplica como
   `Money.min of (20 por ciento del beneficio), (lo que falta)` con paréntesis en los dos argumentos.
3. **Las dos lecturas de la dotación se cruzan en el beneficio de `$5,000.00`** cuando faltan
   `$1,000.00`: por debajo manda el 20 por ciento y por encima manda el tope. Ese cruce se prueba en
   §4.6.
4. **El 20 por ciento es un suelo, no un importe con signo.** El precepto manda destinar «una cifra
   **al menos** igual al 20 por ciento del beneficio»: fija un mínimo, no una cifra. Con beneficio
   negativo ese mínimo es negativo y lo cumple cualquier cifra, empezando por `$0.00`; una dotación
   de `-$200.00` sería una minoración de la reserva legal, que el precepto no ordena y que contradice
   su finalidad —«hasta que dicha reserva junto con el capital social **alcance** el importe de tres
   mil euros»— y no tiene encaje legal (ADR 030 §1.5, que decide el suelo sobre el porcentaje y no
   sobre la resta). La dotación con pérdidas es `$0.00` (§4.9).

### 1.6 La responsabilidad solidaria del párrafo cuarto

«En caso de liquidación, voluntaria o forzosa, si el patrimonio de la sociedad fuera insuficiente
para atender el pago de las obligaciones sociales, los socios responderán solidariamente de la
**diferencia entre el importe de tres mil euros y la cifra del capital suscrito**».

- La diferencia es `$3,000.00 - capital`: una resta entre dos importes legales, sin producto ni
  división (ADR 003 §3.b), y **con suelo `$0` sobre el resultado**, porque una diferencia negativa no
  es una responsabilidad sino la constatación de que el capital supera los tres mil euros; es la
  misma acotación que el texto justifica al decir «la diferencia», que presupone capital menor. El
  suelo envuelve la resta entera y no toca el sustraendo.
- El hecho de la liquidación con patrimonio insuficiente lo aporta el llamador
  (`equity_insufficient_to_meet_social_obligations`): la LSC no calcula el patrimonio y el Código de
  Comercio no está en `sources/` (ADR 003 §4.2; ADR 020 §12). Sin ese hecho, la responsabilidad es
  `$0.00` aunque el capital sea cero.
- La regla vive dentro del chapeau, así que en una anónima la responsabilidad es `$0.00` y no la
  diferencia aritmética (§4.3).
- **Un capital suscrito negativo se resta con su signo.** El precepto nombra dos cifras —«el importe
  de tres mil euros» y «la cifra del capital suscrito»— y manda una resta, sin cláusula de no
  negatividad y sin autorizar que se acote el sustraendo: con capital suscrito de `-$1,000.00` la
  diferencia es `$3,000.00 - (-$1,000.00) = $4,000.00` y con `-$500.00`, `$3,000.00 - (-$500.00) =
  $3,500.00` (ADR 030 §1.2, que cierra la duda en este sentido). Que un capital negativo esté
  prohibido por el art. 4.1 y por el art. 5 no cambia la cifra: es un dato fuera de dominio del
  llamador y el *scope* no lo corrige ni lo enmascara (ADR 003 §4.4), de modo que quien llame con
  una cifra que la ley prohíbe recibe la aritmética que el precepto produce. Los dos casos del §4.9
  lo afirman.

### 1.7 Redondeo único: beneficios múltiplos de cinco céntimos

El 20 por ciento de un importe con céntimos es exacto cuando los céntimos del beneficio son
múltiplos de cinco (`céntimos × 20 ÷ 100` entero). Todos los beneficios de este fichero lo son, de
modo que el valor esperado no depende de la convención de redondeo y el caso prueba la regla, no el
redondeo:

| Beneficio | `20 %` | Céntimos |
| ---: | ---: | :--- |
| `$0.05` | `$0.01` | 5 × 20 ÷ 100 = 1 |
| `$1,000.00` | `$200.00` | 100.000 × 20 ÷ 100 = 20.000 |
| `$4,999.95` | `$999.99` | 499.995 × 20 ÷ 100 = 99.999 |
| `$5,000.00` | `$1,000.00` | 500.000 × 20 ÷ 100 = 100.000 |
| `$5,000.05` | `$1,000.01` | 500.005 × 20 ÷ 100 = 100.001 |
| `$15,000.00` | `$3,000.00` | 1.500.000 × 20 ÷ 100 = 300.000 |
| `-$1,000.00` | `-$200.00` | 100.000 × 20 ÷ 100 = 20.000; el «al menos» del precepto deja la dotación en `$0.00` (§4.9) |

### 1.8 Umbrales, tramos y clases de borde

Ninguno de los tres *scope* tiene escala ni cuota íntegra: no hay tramos que recorrer ni columna del
BOE que cuadrar, solo dos mínimos (art. 4) y un umbral (tres mil euros) que funciona como límite
exclusivo por arriba (§1.4). Los cuatro importes del backlog se prueban en sus tres literales y el
`20 %` en el cruce con el tope:

| Umbral | Respaldo | Dónde se prueba |
| :--- | :--- | :--- |
| `$0` | art. 4.1, párrafo cuarto: capital suscrito igual a tres mil euros, diferencia nula; y el suelo del art. 5 | `$0.00` y `$0.01` con mínimo cero en §3.1; `$0.00` de capital en §4.1, §4.3 y §4.8; suelo de la diferencia en §4.2 y §4.4 |
| `$1.00` | art. 4.1: «no podrá ser inferior a un euro» | `$0.99`, `$1.00` y `$1.01` en §3.2; el mínimo publicado en §2 |
| `$3,000.00` | art. 4.1, párrafo segundo: «no alcance la cifra de tres mil euros»; párrafo tercero: «hasta que dicha reserva junto con el capital social alcance el importe de tres mil euros»; párrafo cuarto: «la diferencia entre el importe de tres mil euros y la cifra del capital suscrito» | `$2,999.99`, `$3,000.00` y `$3,000.01` de capital en §4.2 y de reserva en §4.7, y de diferencia en §4.8; `$0.00` de diferencia en §4.2; las dos cifras negativas del párrafo cuarto en §4.9 |
| `$60,000.00` | art. 4.2: «no podrá ser inferior a sesenta mil euros» | `$59,999.99`, `$60,000.00` y `$60,000.01` en §3.3; el mínimo publicado en §2 |
| `20 %` | art. 4.1, párrafo tercero: «una cifra al menos igual al 20 por ciento del beneficio» | `$4,999.95`, `$5,000.00` y `$5,000.05` de beneficio en §4.6, más `$0.05` en §4.1 |

La única clase de borde declarada por el ticket es `negative_money`: se prueba con un capital
suscrito negativo (§3.5), con un capital social negativo, con un saldo de la reserva legal negativo y
con un beneficio negativo (§4.9). Los tres *scope* reciben importes y un booleano; no hay listas ni
divisores, así que las clases `empty_and_singleton_list`, `zero_divisor` y `boundary_dates` no tienen
entrada donde aplicarse en este ticket.

## 2. `LscMinimumShareCapital`: los dos mínimos del art. 4

| Tipo social | `minimum_share_capital` esperado | Artículo |
| :--- | ---: | :--- |
| Limitada (`true`) | `$1.00` | 4.1: «no podrá ser inferior a un euro» |
| Anónima (`false`) | `$60,000.00` | 4.2: «no podrá ser inferior a sesenta mil euros» |

```catala
#[test]
declaration scope Test_W4LSC01_Minimum_Limited_Liability_Company:
  output result scope Lsc_minimum_capital.LscMinimumShareCapital

scope Test_W4LSC01_Minimum_Limited_Liability_Company:
  definition result.is_limited_liability_company equals true
  assertion result.minimum_share_capital = $1.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Minimum_Public_Limited_Company:
  output result scope Lsc_minimum_capital.LscMinimumShareCapital

scope Test_W4LSC01_Minimum_Public_Limited_Company:
  definition result.is_limited_liability_company equals false
  assertion result.minimum_share_capital = $60,000.00
```

## 3. `LscCapitalBelowLegalMinimum`: las fronteras del art. 5

La salida vale `true` si y solo si la cifra escriturada es **estrictamente menor** que el mínimo y la
reducción no es consecuencia del cumplimiento de una ley (§1.3).

### 3.1 A la frontera `$0` no hay mínimo legal que incumplir

Con un mínimo de `$0.00`, ninguna cifra no negativa queda por debajo: `$0.00` y `$0.01` dan `false`.
El mínimo de la LSC nunca es cero (un euro o sesenta mil), de modo que estos dos casos prueban la
desigualdad estricta en su extremo inferior, no un supuesto real de escritura.

```catala
#[test]
declaration scope Test_W4LSC01_Below_Zero_Minimum_Zero:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Zero_Minimum_Zero:
  definition result.subscribed_capital equals $0.00
  definition result.minimum_share_capital equals $0.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_One_Cent_Minimum_Zero:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_One_Cent_Minimum_Zero:
  definition result.subscribed_capital equals $0.01
  definition result.minimum_share_capital equals $0.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false
```

### 3.2 El mínimo de la limitada: `$0.99`, `$1.00` y `$1.01`

`$0.99` es un céntimo menos que el euro del art. 4.1 y queda por debajo; `$1.00` es el mínimo y no
es «inferior»; `$1.01` lo supera. La frontera del euro queda así cerrada por los dos lados.

```catala
#[test]
declaration scope Test_W4LSC01_Below_Minimum_099:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Minimum_099:
  definition result.subscribed_capital equals $0.99
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Minimum_100:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Minimum_100:
  definition result.subscribed_capital equals $1.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Minimum_101:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Minimum_101:
  definition result.subscribed_capital equals $1.01
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false
```

### 3.3 El mínimo de la anónima: `$59,999.99`, `$60,000.00` y `$60,000.01`

`$59,999.99` queda por debajo de los sesenta mil euros del art. 4.2; `$60,000.00` es el mínimo y no
es «inferior»; `$60,000.01` lo supera.

```catala
#[test]
declaration scope Test_W4LSC01_Below_Sixty_Thousand_Minus_One_Cent:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Sixty_Thousand_Minus_One_Cent:
  definition result.subscribed_capital equals $59,999.99
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Sixty_Thousand_Exact:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Sixty_Thousand_Exact:
  definition result.subscribed_capital equals $60,000.00
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Sixty_Thousand_Plus_One_Cent:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Sixty_Thousand_Plus_One_Cent:
  definition result.subscribed_capital equals $60,000.01
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = false
```

### 3.4 La excepción del art. 5 prevalece sobre la prohibición

«… **salvo que sea consecuencia del cumplimiento de una ley**». Con el hecho a `true`, una cifra por
debajo del mínimo da `false`: es la excepción literal del precepto y no una reducción encubierta. El
tercer caso comprueba que la excepción no fabrica un resultado: por encima del mínimo la salida era
`false` de todos modos.

```catala
#[test]
declaration scope Test_W4LSC01_Below_Exception_Applies_Under_Minimum:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Exception_Applies_Under_Minimum:
  definition result.subscribed_capital equals $59,999.99
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.capital_below_legal_minimum = false
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Exception_Applies_At_Zero:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Exception_Applies_At_Zero:
  definition result.subscribed_capital equals $0.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.capital_below_legal_minimum = false
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Exception_Applies_Above_Minimum:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Exception_Applies_Above_Minimum:
  definition result.subscribed_capital equals $80,000.00
  definition result.minimum_share_capital equals $60,000.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.capital_below_legal_minimum = false
```

### 3.5 Capital negativo: el signo se conserva y queda por debajo de cualquier mínimo

Un capital suscrito negativo es un dato fuera de dominio del llamador, pero el art. 5 solo compara
cifras: `-$1,000.00` y `-$0.01` son menores que cualquier mínimo no negativo, y el signo no se acota
(ADR 003 §4.1: solo se recorta donde la ley lo manda). Con la excepción legal concurrente la salida
vuelve a `false`, porque la excepción no depende del signo.

```catala
#[test]
declaration scope Test_W4LSC01_Below_Negative_Capital:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Negative_Capital:
  definition result.subscribed_capital equals -$1,000.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Negative_Cent:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Negative_Cent:
  definition result.subscribed_capital equals -$0.01
  definition result.minimum_share_capital equals $0.00
  definition result.consequence_of_legal_compliance equals false
  assertion result.capital_below_legal_minimum = true
```

```catala
#[test]
declaration scope Test_W4LSC01_Below_Negative_Capital_With_Exception:
  output result scope Lsc_minimum_capital.LscCapitalBelowLegalMinimum

scope Test_W4LSC01_Below_Negative_Capital_With_Exception:
  definition result.subscribed_capital equals -$1,000.00
  definition result.minimum_share_capital equals $1.00
  definition result.consequence_of_legal_compliance equals true
  assertion result.capital_below_legal_minimum = false
```

## 4. `LscSubMinimumCapitalRules`: el régimen del capital inferior a tres mil euros

La aritmética que se contrasta, ya calculada a mano (§1.5 y §1.6). Las dos restas llevan **el signo
de sus sustraendos** y el suelo `$0` envuelve el resultado, nunca un sumando (ADR 030 §1.2 y §1.3):

- `sub_minimum_capital_rules_apply` = limitada **y** capital `< $3,000.00`.
- `lo que falta` = `Money.max of $0.00, ($3,000.00 - capital - reserva legal)`, con el capital y el
  saldo de la reserva tal como llegan, negativos incluidos.
- `mandatory_reserve_endowment` = reglas aplicables ? `Money.min of (20 % del beneficio), (lo que falta)` : `$0.00`.
  El 20 por ciento se acota en `$0.00` cuando el beneficio es negativo: «una cifra al menos igual al
  20 por ciento» no impone destinar un importe negativo (§1.5, punto 4).
- `partners_solidary_liability_amount` = reglas aplicables **y** patrimonio insuficiente ?
  `Money.max of $0.00, ($3,000.00 - capital)` : `$0.00`, con el capital suscrito tal como llega.

### 4.1 Frontera inferior: capital de `$0.00` y `$0.01` en la limitada

Con capital cero y sin beneficio no hay dotación y las reglas sí se aplican; con un céntimo de
capital faltan `$2,999.99` y el 20 por ciento de cinco céntimos de beneficio es un céntimo.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Capital_Zero:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Capital_Zero:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $0.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Capital_One_Cent:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Capital_One_Cent:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $0.01
  definition result.profit_of_the_year equals $0.05
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.01
  assertion result.partners_solidary_liability_amount = $0.00
```

### 4.2 El umbral de los tres mil euros: `$2,999.99`, `$3,000.00` y `$3,000.01`

«Mientras el capital … **no alcance** la cifra de tres mil euros»: `$2,999.99` todavía no la alcanza
y las reglas se aplican (faltan `$0.01`, que es todo lo que se dota aunque el 20 por ciento del
beneficio sean `$200.00`); `$3,000.00` ya la alcanza y las reglas cesan, igual que con `$3,000.01`.
En los dos casos en que cesan, el hecho de la liquidación con patrimonio insuficiente está a `true`
para que se vea que la responsabilidad también cesa: `$0.00`, no la diferencia aritmética.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Capital_Just_Below_Threshold:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Capital_Just_Below_Threshold:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,999.99
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.01
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Capital_At_Threshold:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Capital_At_Threshold:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $3,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Capital_Just_Above_Threshold:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Capital_Just_Above_Threshold:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $3,000.01
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

### 4.3 El chapeau excluye a la anónima

El párrafo segundo habla solo de «las sociedades de responsabilidad limitada». Una anónima con dos
mil euros de capital no entra en el régimen: ni dotación del 20 por ciento ni responsabilidad de los
socios, aunque el patrimonio sea insuficiente. El segundo caso lo repite en la frontera del capital
cero, donde la diferencia aritmética sería de `$3,000.00`.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Public_Limited_Company:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Public_Limited_Company:
  definition result.is_limited_liability_company equals false
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Public_Limited_Company_Zero_Capital:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Public_Limited_Company_Zero_Capital:
  definition result.is_limited_liability_company equals false
  definition result.share_capital equals $0.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = false
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

### 4.4 El 20 por ciento del beneficio cuando el tope no aprieta

Capital de `$2,000.00` y reserva cero: faltan `$1,000.00` para el umbral. Con un beneficio de
`$1,000.00` el 20 por ciento son `$200.00`, por debajo del tope, así que la dotación es el 20 por
ciento y no lo que falta.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Twenty_Percent_Below_Cap:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Twenty_Percent_Below_Cap:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $200.00
  assertion result.partners_solidary_liability_amount = $0.00
```

### 4.5 El tope manda cuando el 20 por ciento lo supera

Con el mismo capital de `$2,000.00` y una reserva de cero faltan `$1,000.00`; un beneficio de
`$15,000.00` daría `$3,000.00` de 20 por ciento, pero la reserva solo necesita mil euros para que
reserva y capital sumen los tres mil del precepto: la dotación es `$1,000.00`.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Twenty_Percent_Above_Cap:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Twenty_Percent_Above_Cap:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $15,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $1,000.00
  assertion result.partners_solidary_liability_amount = $0.00
```

### 4.6 El cruce del 20 por ciento con el tope: `$4,999.95`, `$5,000.00` y `$5,000.05`

Con capital de `$2,000.00` y reserva cero, el 20 por ciento iguala el tope exactamente cuando el
beneficio es `$5,000.00` (`20 % = $1,000.00 = lo que falta`). Un céntimo menos de beneficio deja el
20 por ciento en `$999.99`, por debajo del tope; un céntimo más lo deja en `$1,000.01` y la dotación
se queda en `$1,000.00`.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Profit_Four_Thousand_Nine_Hundred_Ninety_Nine:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Profit_Four_Thousand_Nine_Hundred_Ninety_Nine:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $4,999.95
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $999.99
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Profit_Five_Thousand:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Profit_Five_Thousand:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $5,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $1,000.00
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Profit_Five_Thousand_And_Five_Cents:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Profit_Five_Thousand_And_Five_Cents:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $5,000.05
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $1,000.00
  assertion result.partners_solidary_liability_amount = $0.00
```

### 4.7 El tope cuenta la reserva legal, no solo el capital

«Hasta que **dicha reserva junto con el capital social** alcance el importe de tres mil euros». Con
capital de `$2,000.00` y reserva de `$999.99` falta un céntimo para los tres mil: la dotación es ese
céntimo, no los `$200.00` del 20 por ciento. Con reserva de `$1,000.00` la suma ya es exactamente
`$3,000.00` y no hay dotación; con `$1,000.01` la supera y tampoco.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Reserve_Just_Below_Threshold:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Reserve_Just_Below_Threshold:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $999.99
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.01
  assertion result.partners_solidary_liability_amount = $0.00
```

El mismo céntimo de distancia con un beneficio de `$100.00`, donde el 20 por ciento es `$20.00` y no
`$200.00`: la dotación sigue siendo el céntimo que falta, así que el caso separa el tope del 20 por
ciento (si el módulo devuelve `$20.00` ha descontado solo el capital y no el saldo de la reserva) y
repite el mismo valor esperado por una vía distinta. Distancia a mano: `$3,000.00 - $2,000.00 -
$999.99 = $0.01`; `Money.min of $20.00, $0.01 = $0.01`.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Reserve_Just_Below_Threshold_Small_Profit:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Reserve_Just_Below_Threshold_Small_Profit:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $100.00
  definition result.legal_reserve_balance equals $999.99
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.01
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Reserve_Reaches_Threshold:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Reserve_Reaches_Threshold:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $1,000.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Reserve_Above_Threshold:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Reserve_Above_Threshold:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $1,000.01
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

### 4.8 La responsabilidad solidaria: la diferencia con tres mil euros, con suelo

En la liquidación con patrimonio insuficiente, los socios responden de `$3,000.00 - capital`:
`$3,000.00` con capital cero, `$1,000.00` con dos mil, `$0.01` con `$2,999.99`. Sin el hecho de la
insuficiencia patrimonial, nada. La dotación y la responsabilidad conviven en el caso de capital de
`$1,000.00` y beneficio de `$1,000.00`: `$200.00` de reserva y `$2,000.00` de responsabilidad.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Liability_Zero_Capital:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Liability_Zero_Capital:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $0.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $3,000.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Liability_Two_Thousand_Capital:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Liability_Two_Thousand_Capital:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Liability_Just_Below_Threshold:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Liability_Just_Below_Threshold:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,999.99
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.01
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_No_Liquidation_Shortfall:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_No_Liquidation_Shortfall:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Endowment_And_Liability_Together:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Endowment_And_Liability_Together:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1,000.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $200.00
  assertion result.partners_solidary_liability_amount = $2,000.00
```

### 4.9 Importes negativos: capital suscrito, capital social, reserva y beneficio

La frontera `negative_money` se prueba con las cuatro entradas que admiten signo: el capital suscrito
del art. 5 (§3.5), el capital social, el saldo de la reserva legal y el beneficio del art. 4.1. Ni el
art. 4 ni el art. 5 tienen cláusula de no negatividad —no dicen «no podrá ser negativo» ni «sin que
pueda resultar negativa»—, de modo que el módulo no acota los datos que recibe (ADR 003 §4.1). Lo que
decide el texto es qué publica cada salida cuando el dato está fuera de dominio, y las tres salidas
del párrafo responden por vías distintas:

- **El chapeau se resuelve sin duda.** «Mientras el capital … no alcance la cifra de tres mil euros»
  es una comparación: `-$1,000.00` no alcanza los tres mil euros, así que las reglas se aplican.
- **La dotación se acota en `$0.00`.** «Una cifra **al menos** igual al 20 por ciento del beneficio»
  es un suelo: con beneficio de `-$1,000.00` el 20 por ciento es `-$200.00` y cualquier cifra igual o
  mayor lo cumple, empezando por `$0.00`. Una dotación de `-$200.00` sería una minoración de la
  reserva legal, que el precepto no ordena y que contradice su finalidad —«hasta que dicha reserva
  junto con el capital social **alcance** el importe de tres mil euros»—. **La dotación con pérdidas
  es `$0.00`** (ADR 030 §1.5), y el tope no llega a apretar: con capital de `$2,000.00` faltan
  `$1,000.00` para los tres mil y el mínimo que el precepto impone es cero.
- **La responsabilidad se toma literal, con el signo del capital suscrito.** «La diferencia entre el
  importe de tres mil euros y la cifra del capital suscrito» (`:171`) es una resta de dos importes
  legales, sin cláusula que acote el sustraendo: con `-$1,000.00` la diferencia es
  `$3,000.00 - (-$1,000.00) = $4,000.00` y con `-$500.00`, `$3,000.00 - (-$500.00) = $3,500.00`. El
  suelo `$0` recae sobre el resultado y aquí no recorta nada, porque las dos diferencias son
  positivas. Que un capital negativo esté prohibido por el art. 4.1 y por el art. 5 no cambia la
  cifra: es un dato fuera de dominio del llamador y el *scope* no lo corrige ni lo enmascara (ADR 003
  §4.4), así que recibe la aritmética que el precepto produce. ADR 030 §1.2 decide esta lectura y
  descarta la que acotaba el sustraendo antes de restar, que daría `$3,000.00` en los dos casos.
- **La distancia del párrafo tercero se calcula con los dos sumandos y con su signo.** Con capital de
  `-$500.00` y saldo de la reserva de `-$100.00` la distancia es
  `$3,000.00 - (-$500.00) - (-$100.00) = $3,600.00`, y no `$3,000.00` como daría el acotado de los
  dos sustraendos; el 20 por ciento de un beneficio de `$1,000.00` son `$200.00`, por debajo de la
  distancia, así que la dotación es `$200.00` y —con patrimonio insuficiente— la responsabilidad es
  `$3,500.00` (ADR 030 §1.3). Es el caso que discrimina la lectura: cualquier módulo que acote la
  reserva o el capital devuelve otra cifra.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Negative_Share_Capital:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Negative_Share_Capital:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals -$1,000.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $4,000.00
```

Capital suscrito de `-$500.00`, la otra magnitud negativa que el párrafo cuarto puede restar:
`$3,000.00 - (-$500.00) = $3,500.00`. El caso cruza la cifra del §4.9 anterior con la mitad del
capital negativo para que el valor esperado no dependa de un solo literal.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Negative_Share_Capital_Half:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Negative_Share_Capital_Half:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals -$500.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $3,500.00
```

Capital de `-$500.00` y saldo de la reserva de `-$100.00` con un beneficio de `$1,000.00`: distancia
`$3,600.00` (los dos sustraendos con su signo), 20 por ciento `$200.00`, dotación `$200.00` y
responsabilidad `$3,500.00`.

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Negative_Capital_And_Reserve:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Negative_Capital_And_Reserve:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals -$500.00
  definition result.profit_of_the_year equals $1,000.00
  definition result.legal_reserve_balance equals -$100.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $200.00
  assertion result.partners_solidary_liability_amount = $3,500.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Negative_Profit:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Negative_Profit:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $2,000.00
  definition result.profit_of_the_year equals -$1,000.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals false
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $0.00
```

```catala
#[test]
declaration scope Test_W4LSC01_Sub_Minimum_Liability_Legal_Floor_Capital:
  output result scope Lsc_minimum_capital.LscSubMinimumCapitalRules

scope Test_W4LSC01_Sub_Minimum_Liability_Legal_Floor_Capital:
  definition result.is_limited_liability_company equals true
  definition result.share_capital equals $1.00
  definition result.profit_of_the_year equals $0.00
  definition result.legal_reserve_balance equals $0.00
  definition result.equity_insufficient_to_meet_social_obligations equals true
  assertion result.sub_minimum_capital_rules_apply = true
  assertion result.mandatory_reserve_endowment = $0.00
  assertion result.partners_solidary_liability_amount = $2,999.00
```

## 5. Cobertura de este fichero

| Requisito del ticket | Casos |
| :--- | :--- |
| `$0` | §3.1; §4.1, §4.3, §4.8; §4.9 (dotación con pérdidas) |
| `$1.00` con `$0.99` y `$1.01` | §3.2; y como capital social en §4.9 (responsabilidad `$2,999.00`) |
| `$3,000.00` con `$2,999.99` y `$3,000.01` | §4.2, §4.8; y de reserva en §4.7 |
| `$60,000.00` con `$59,999.99` y `$60,000.01` | §3.3 |
| `20 %` en el cruce con el tope (`$4,999.95`, `$5,000.00`, `$5,000.05`) | §4.6, y `$100.00` con el tope en §4.7 |
| El tope cuenta reserva y capital (`$999.99`, `$1,000.00`, `$1,000.01` de reserva) | §4.7 |
| `negative_money` | §3.5 (capital suscrito `-$1,000.00` y `-$0.01`); §4.9 (capital social `-$1,000.00` y `-$500.00`, reserva `-$100.00` y beneficio `-$1,000.00`) |
| Excepción del art. 5 | §3.4 |
| Chapeau del art. 4.1 (tipo social y umbral) | §4.3, §4.2 |
| Responsabilidad solidaria con y sin insuficiencia patrimonial | §4.8; §4.9 (frontera del euro, `-$1,000.00` → `$4,000.00` y `-$500.00` → `$3,500.00`) |
