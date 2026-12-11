> Using Madrid_donations_deduction

# Tests (Oracle) — W2-M-16 Deducción por donativos a fundaciones y clubes deportivos (art. 9)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado
de la Comunidad de Madrid (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, norma
`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`), artículos 9 y 18.3.
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si algún caso falla, el hallazgo es
que la implementación (o la `catala-metadata` congelada) no reproduce el BOE, y se escala con el
cierre JSON, no se ajusta el caso.

## Texto de partida (cita literal)

- Art. 9.1: «Los contribuyentes podrán deducir el 15 por 100 de las cantidades donadas a
  fundaciones que cumplan con los requisitos de la Ley 1/1998, de 2 de marzo, de Fundaciones de la
  Comunidad de Madrid, y persigan fines culturales, asistenciales, educativos o sanitarios o
  cualesquiera otros de naturaleza análoga a estos. […] será preciso que estas fundaciones se
  encuentren inscritas en el Registro de Fundaciones de la Comunidad de Madrid, rindan cuentas al
  órgano de protectorado correspondiente y que este haya ordenado su depósito en el Registro de
  Fundaciones.»
- Art. 9.2: «Los contribuyentes podrán deducir el 15 por 100 de las cantidades donadas a clubes
  deportivos elementales y básicos, definidos en los artículos 29 y 30 de la Ley 15/1994, de 28 de
  diciembre, del Deporte de la Comunidad de Madrid. […] será preciso que estos clubes se encuentren
  inscritos en el Registro de Asociaciones Deportivas de la Comunidad de Madrid.»
- Art. 18.3: «A efectos de la aplicación de la deducción contenida en el artículo 9, la base de la
  misma no podrá exceder del 10 por cien de la base liquidable, entendiendo como tal la suma de la
  base liquidable general y la del ahorro del contribuyente.»

## Cuentas a mano

El texto tiene **un solo porcentaje de deducción (15 %) y un solo tope (10 % de la base
liquidable, art. 18.3)**; no hay escala, ni mínimo, ni prorrateo, ni límite en euros. La
`catala-metadata` congelada recibe el tope ya calculado en `donations_base_limit` (nota del ticket:
lo calcula W2-M-17), de modo que este *scope* es:

```
donations_base       (decimal) = max(0, min(donations_to_foundations + donations_to_sports_clubs,
                                            donations_base_limit))
deduction_amount     (decimal) = donations_base × 15 %
donations_deduction  (money)   = redondeo único a céntimos de deduction_amount, con suelo en $0
```

- **Suelo en `$0`** de la deducción en cuota (ADR 003 §4.1): una minoración de la cuota íntegra
  autonómica (art. 3) nunca aumenta la cuota; con las donaciones o el tope negativos la salida es
  `$0`, no un importe negativo.
- **Un solo redondeo, al céntimo más próximo y mitad al alza** (ADR 003 §3.c.1 y §3.d.1, ADR 004 §7):
  el producto se arrastra en `decimal` y se convierte a `money` una vez. No hay cadena de dos
  productos, así que la única fracción de céntimo nace del 15 %.
- **Tope con `Money.min` / `Money.max`** (ADR 003 §3.b), no con `if`, y aplicado a la **suma** de los
  dos apartados: el art. 18.3 habla de «la base de la [deducción]» y el Manual práctico de Renta lo
  dice expresamente —«la base de la deducción **por todas las donaciones indicadas** no podrá
  exceder del 10 por 100 de la base liquidable»—, es decir, el límite es único para el 9.1 y el 9.2
  juntos y no dos límites independientes.

### El 15 % del art. 9: producto y punto del céntimo

Coeficiente exacto `15%` = `0.15`. La tercera cifra decimal decide el redondeo (mitad al alza):

| Base de la deducción | 15 % exacto en `decimal` | `money` | Lectura |
| ---: | ---: | ---: | :--- |
| 0,00 | 0 | $0.00 | sin base no hay deducción |
| 0,01 | 0,0015 | $0.00 | por debajo del céntimo |
| 0,09 | 0,0135 | $0.01 | tercera cifra 3, baja |
| 0,10 | 0,015 | $0.02 | **mitad exacta, al alza** |
| 0,11 | 0,0165 | $0.02 | tercera cifra 6, sube |
| 0,30 | 0,045 | $0.05 | **mitad exacta, al alza: el redondeo bancario (half-even) daría $0.04** |
| 1,00 | 0,15 | $0.15 | 15 % exacto |
| 1.000,00 | 150,00 | $150.00 | 15 % exacto |
| 1.234,50 | 185,175 | $185.18 | mitad exacta, al alza |
| 1.234,56 | 185,184 | $185.18 | tercera cifra 4, baja |
| 1.234,57 | 185,1855 | $185.19 | **truncar daría $185.18** |
| 9.999,99 | 1.499,9985 | $1.500.00 | **truncar daría $1.499.99** |
| 100.000,00 | 15.000,00 | $15,000.00 | sin tope |

### El 10 % del art. 18.3: el tope llega calculado

El 10 % es una regla sobre la **base liquidable** (general más ahorro) y no sobre las donaciones, y
la `catala-metadata` congelada la recibe resuelta en `donations_base_limit` (W2-M-17). Aquí se prueba
la frontera en esa interfaz, con el tope ya expresado en euros:

| Base liquidable | `donations_base_limit` (10 %) | Donaciones | Base de la deducción | Deducción |
| ---: | ---: | ---: | ---: | ---: |
| 0,00 | 0,00 | 1.000,00 | 0,00 | $0.00 |
| 10.001,00 | 1.000,10 | 1.000,09 | 1.000,09 | $150.01 |
| 10.001,00 | 1.000,10 | 1.000,10 | 1.000,10 | $150.02 |
| 10.001,00 | 1.000,10 | 1.000,11 | 1.000,10 | $150.02 |
| 10.001,00 | 1.000,10 | 10.000,00 | 1.000,10 | $150.02 |
| 12.345,70 | 1.234,57 | 5.000,00 | 1.234,57 | $185.19 |
| 100.000,00 | 10.000,00 | 1.000,00 | 1.000,00 | $150.00 |
| 100.000,00 | 10.000,00 | 10.000,00 | 10.000,00 | $1.500.00 |
| 100.000,00 | 10.000,00 | 10.000,01 | 10.000,00 | $1.500.00 |

De ahí sale la lectura útil para la auditoría: la deducción máxima del art. 9 es **15 % × 10 % =
1,5 % de la base liquidable** (100.000,00 → 1.500,00; comprobado también en sentido inverso:
1.500,00 ÷ 15 % = 10.000,00 = 10 % de 100.000,00).

## Fronteras de los umbrales del backlog

Los umbrales declarados son dos porcentajes, `15%` y `10%`, no importes; sus cuatro puntos se fijan
en la magnitud de entrada que los materializa.

| Umbral | `0` | `u−0,01` | `u` | `u+0,01` |
| :--- | :--- | :--- | :--- | :--- |
| 15 % (coeficiente del art. 9) | base 0,00 → $0.00 y base 0,01 → $0.00 | base 0,09 → $0.01 | base 0,10 → $0.02 (mitad al alza) | base 0,11 → $0.02 |
| 15 % (fracción de céntimo en un importe alto) | base 0,00 → $0.00 | base 1.234,56 → $185.18 | base 1.234,57 → $185.19 | base 1.234,58 → $185.19 |
| 10 % (tope del art. 18.3, llega como `donations_base_limit`) | límite 0,00 → $0.00 | suma 1.000,09 con límite 1.000,10 → $150.01 | suma 1.000,10 → $150.02 | suma 1.000,11 → $150.02 (el tope recorta 0,01) |

En el tramo alto de la tabla de 100.000,00 de base liquidable (tope de 10.000,00) el céntimo **no**
discrimina: 9.999,99 × 15 % = 1.499,9985 redondea a $1.500.00 igual que el tope exacto de 10.000,00,
y los dos escenarios están en el fichero precisamente para fijar que el céntimo de más no crece la
deducción.

Dos precisiones que la tabla deja a la vista:

1. **En un `min` el punto `u+0,01` es indistinguible del tope por construcción**: un exceso de un
   céntimo sobre el límite no cambia el producto de forma visible. Por eso los escenarios del tope
   incluyen además un exceso grande (10.000,00 con límite 1.000,10 → $150.02 frente a los $1.500.00
   que daría sin tope y los $750.00 de 5.000,00 con límite 1.234,57), que es donde un `min` ausente
   se ve.
2. **El punto `u` del tope se prueba con un límite de céntimo fraccionario** (1.234,57, que además es
   exactamente el 10 % de 12.345,70): la base baja al tope y el 15 % de 1.234,57 es 185,1855 →
   $185.19, mientras que el tope de un céntimo menos (1.234,56) da 185,184 → $185.18. El tope y el
   redondeo se cruzan en el mismo céntimo, que es lo que hay que fijar: truncar o redondear dos
   veces devuelve $185.18 en el primer caso.

## Los dos `internal` de la spec se prueban por la salida

La `catala-metadata` congelada declara `internal donations_base content decimal` y
`internal deduction_amount content decimal`, y un `scope` de test de Catala solo puede definir las
entradas del subscope y aseverar sus **salidas declaradas**: aseverar un `internal` hace que
`clerk typecheck` responda «Variable donations_base is not a declared output of scope
Madrid_donations_deduction.MadridDonationsDeduction». Por eso las fronteras se fijan todas con la
**salida** `donations_deduction`, que es la que ve la AEAT en la casilla de la deducción. Que un
`internal` no sea aseverable es una limitación del lenguaje de test, no del contrato.

## Qué no se prueba aquí, y por qué

- **Escala autonómica y columna «cuota íntegra»**: el art. 9 no contiene escala ni cuota íntegra; la
  escala es el art. 1 y su ticket es W2-M-01 (`Madrid_regional_gross_tax`), ya cubierto en
  `test_madrid_regional_gross_tax_oracle.catala_en.md`. Aquí no se duplica ni se inventa.
- **Cadena de `label`/`exception`**: el art. 9 no tiene excepciones ni prelación entre supuestos. Sus
  dos apartados (9.1 fundaciones, 9.2 clubes) son **acumulativos** —«podrán deducir el 15 por 100»
  en los dos—, no alternativos, y comparten un único tope por mandato del art. 18.3. Los escenarios
  `Rate_Both_Limbs_Additive_One_Thousand`, `Cap_Both_Limbs_Below_Limit` y
  `Cap_Aggregate_Both_Limbs_Exceed` fijan esa lectura: si el módulo los tratase como excluyentes o
  con dos topes separados, el resultado cambiaría.
- **Requisitos subjetivos del 9.1 y del 9.2** (inscripción en los registros, fines de la fundación):
  son hechos del donatario que el contrato congelado no recibe como entradas; quedan como
  precondición del llamador (ADR 003 §4.4) y se documentan en el cierre JSON.
- **Clases de entrada `zero_divisor`, `empty_and_singleton_list` y `boundary_dates`**: el ticket
  declara solo `negative_money` y el contrato congelado no tiene ningún cociente, ninguna lista y
  ninguna fecha; no se inventan casos para esas clases. La clase `negative_money` sí se cubre, con
  importes negativos literales en las tres entradas de dinero.
- **`money` con más de dos decimales**: el literal `$1.005` es error de sintaxis; el coeficiente
  0,15 vive en `decimal` dentro del módulo, no en el test.

## Clase de entrada `negative_money`

El contrato congelado tiene tres entradas de importe (`donations_to_foundations`,
`donations_to_sports_clubs` y `donations_base_limit`) y las tres admiten un importe negativo
literal. Se cubren las cuatro configuraciones y dos lecturas de la suma:

- **Donaciones negativas con tope positivo**: `Negative_Foundations` y `Negative_Both_Limbs` dan
  $0.00. Un importe negativo no es una cantidad «donada»: el art. 9 deduce «el 15 por 100 de las
  cantidades donadas», y una minoración negativa de la cuota no existe en el texto (ADR 003 §4.1).
- **Tope negativo**: `Negative_Limit_Positive_Donation` y `Negative_Everything` dan $0.00. Es la
  situación del art. 18.3 con base liquidable negativa (arts. 48.a y 50.3 LIRPF): el 10 % de una
  base negativa no habilita ninguna base de deducción, y el suelo en `$0` de la cadena lo fija
  aunque el llamador pase el tope sin acotar.
- **Suma con signo opuesto**: `Negative_Foundations_Net_Positive` y `Negative_Clubs_Net_Positive`
  prueban la lectura de la spec congelada, que acota **la base** («la base de la misma no podrá
  exceder del 10 por cien…») y no cada sumando. Los dos escenarios están calibrados para que la
  lectura cambie el resultado: con −100,00 y 1.050,00 la suma es 950,00, que cabe en el tope de
  1.000,00, de modo que la deducción es 950,00 × 15 % = 142,50 → **$142.50**; acotar cada apartado
  antes de sumar daría 0,00 + 1.050,00 = 1.050,00, acotado al tope de 1.000,00 → $150.00. El par es
  simétrico a propósito: el orden de los dos apartados no puede cambiar el resultado. La lectura
  adoptada es la de la spec y la duda se escala en el cierre.

## Artículo 9 — el 15 % sobre la base, sin tope

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_Zero:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_Zero:
  # Punto 0 del umbral: sin cantidades donadas no hay base y la deducción es $0.00.
  definition result.donations_to_foundations equals $0
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_One_Cent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_One_Cent:
  # Céntimo más pequeño de base: 0,01 × 15 % = 0,0015 → $0.00 (por debajo del céntimo).
  definition result.donations_to_foundations equals $0.01
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_Nine_Cents:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_Nine_Cents:
  # u−0,01 del primer céntimo de deducción: 0,09 × 15 % = 0,0135 → $0.01.
  definition result.donations_to_foundations equals $0.09
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_Ten_Cents_Half_Up:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_Ten_Cents_Half_Up:
  # u del 15 % en el primer céntimo: 0,10 × 15 % = 0,015 exacto → $0.02 (mitad al alza,
  # ADR 003 §3.d.1). Truncar daría $0.01.
  definition result.donations_to_foundations equals $0.10
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_Eleven_Cents:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_Eleven_Cents:
  # u+0,01: 0,11 × 15 % = 0,0165 → $0.02.
  definition result.donations_to_foundations equals $0.11
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_Thirty_Cents_Half_Even_Discriminator:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_Thirty_Cents_Half_Even_Discriminator:
  # 0,30 × 15 % = 0,045 exacto: mitad al alza → $0.05. El redondeo bancario (half-even)
  # daría $0.04, que es lo que este escenario descarta.
  definition result.donations_to_foundations equals $0.30
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $0.05
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_One_Euro:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_One_Euro:
  # 1,00 × 15 % = 0,15 → $0.15, el 15 % exacto en el primer euro.
  definition result.donations_to_foundations equals $1.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $0.15
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Both_Limbs_Additive_One_Thousand:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Both_Limbs_Additive_One_Thousand:
  # Los dos apartados del art. 9 son acumulativos: 400,00 (fundaciones) + 600,00 (clubes)
  # = 1.000,00 de base; 15 % = 150,00 → $150.00. Un módulo que los tratase como
  # alternativos daría $60.00 o $90.00.
  definition result.donations_to_foundations equals $400.00
  definition result.donations_to_sports_clubs equals $600.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_50_Exact_Half:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_50_Exact_Half:
  # 1.234,50 × 15 % = 185,175 exacto → $185.18 (mitad al alza).
  definition result.donations_to_foundations equals $1,234.50
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $185.18
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_56_Third_Digit_Four:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_56_Third_Digit_Four:
  # 1.234,56 × 15 % = 185,184 → $185.18: u−0,01 del céntimo que cambia de lado.
  definition result.donations_to_foundations equals $1,234.56
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $185.18
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_57_Truncation_Discriminator:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_57_Truncation_Discriminator:
  # 1.234,57 × 15 % = 185,1855 → $185.19. Truncar daría $185.18: es el escenario que separa
  # el redondeo único de ADR 003 §3.c.1/§3.d.1 del atajo.
  definition result.donations_to_foundations equals $1,234.57
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $185.19
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_58_Above_By_Cent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_1234_58_Above_By_Cent:
  # u+0,01: 1.234,58 × 15 % = 185,187 → $185.19. El céntimo que deja de cambiar de lado.
  definition result.donations_to_foundations equals $1,234.58
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $185.19
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_9999_99_Rounds_To_1500:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_9999_99_Rounds_To_1500:
  # 9.999,99 × 15 % = 1.499,9985 → $1.500.00. Truncar daría $1.499.99, y el tope de
  # 100.000,00 no interviene.
  definition result.donations_to_foundations equals $9,999.99
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Rate_Base_100000_Fifteen_Percent_Exact:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Rate_Base_100000_Fifteen_Percent_Exact:
  # Base y tope iguales a 100.000,00: 15 % exacto = 15.000,00 → $15,000.00. El `min` no
  # recorta porque los dos lados son el mismo importe.
  definition result.donations_to_foundations equals $100,000.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100,000.00
  assertion result.donations_deduction = $15,000.00
```

## Artículo 18.3 — el tope del 10 % sobre la base de la deducción

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Limit_Zero_Positive_Donations:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Limit_Zero_Positive_Donations:
  # Base liquidable nula (o negativa, arts. 48.a y 50.3 LIRPF): el 10 % del art. 18.3 es
  # 0,00 y la base de la deducción queda en $0 aunque se hayan donado 1.000,00. Sin tope el
  # módulo devolvería $150.00.
  definition result.donations_to_foundations equals $1,000.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $0
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Sum_Below_Limit_By_Cent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Sum_Below_Limit_By_Cent:
  # u−0,01 del tope: base liquidable 10.001,00 → tope 1.000,10; donaciones 1.000,09, que
  # caben. 1.000,09 × 15 % = 150,0135 → $150.01.
  definition result.donations_to_foundations equals $1,000.09
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $1,000.10
  assertion result.donations_deduction = $150.01
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Sum_At_Limit_Exact:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Sum_At_Limit_Exact:
  # u del tope: donaciones 1.000,10 = tope. 1.000,10 × 15 % = 150,015 exacto → $150.02.
  definition result.donations_to_foundations equals $1,000.10
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $1,000.10
  assertion result.donations_deduction = $150.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Sum_Above_Limit_By_Cent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Sum_Above_Limit_By_Cent:
  # u+0,01 del tope: donaciones 1.000,11, base acotada a 1.000,10 → $150.02.
  definition result.donations_to_foundations equals $1,000.11
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $1,000.10
  assertion result.donations_deduction = $150.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Sum_Ten_Times_Limit:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Sum_Ten_Times_Limit:
  # Exceso grande sobre el tope: donaciones 10.000,00 con tope 1.000,10 → base 1.000,10 →
  # $150.02. Sin `Money.min` el módulo devolvería $1.500.00: es el escenario donde un tope
  # ausente se ve de un vistazo.
  definition result.donations_to_foundations equals $10,000.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $1,000.10
  assertion result.donations_deduction = $150.02
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Fraction_Of_Cent_Limit:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Fraction_Of_Cent_Limit:
  # Tope con fracción de céntimo: 1.234,57 (el 10 % exacto de 12.345,70 de base liquidable) y
  # donaciones de 5.000,00. Base 1.234,57 → 185,1855 → $185.19. Redondear el tope antes de
  # multiplicar daría $185.18 y no ampliar el tope daría $750.00.
  definition result.donations_to_foundations equals $5,000.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $1,234.57
  assertion result.donations_deduction = $185.19
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Aggregate_Both_Limbs_Exceed:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Aggregate_Both_Limbs_Exceed:
  # El tope es uno solo para los dos apartados (art. 18.3 y Manual de Renta: «la base de la
  # deducción por todas las donaciones indicadas»): 600,00 + 600,00 = 1.200,00, acotado a
  # 1.000,00 → $150.00. Con dos topes independientes, cada apartado cabría y daría $180.00.
  definition result.donations_to_foundations equals $600.00
  definition result.donations_to_sports_clubs equals $600.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Both_Limbs_Below_Limit:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Both_Limbs_Below_Limit:
  # Los dos apartados por debajo del tope: 1.000,00 + 500,00 = 1.500,00 sobre un tope de
  # 5.000,00; 15 % = 225,00 → $225.00. El `min` no recorta y la suma es la base.
  definition result.donations_to_foundations equals $1,000.00
  definition result.donations_to_sports_clubs equals $500.00
  definition result.donations_base_limit equals $5,000.00
  assertion result.donations_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Limit_Equals_Donation:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Limit_Equals_Donation:
  # Donación igual al tope: 100,00 × 15 % = 15,00 → $15.00; el `min` es indiferente en el
  # punto exacto y el redondeo no tiene fracción.
  definition result.donations_to_foundations equals $100.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $100.00
  assertion result.donations_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Limit_Far_Above_Donation:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Limit_Far_Above_Donation:
  # Tope muy holgado (10.000,00) con una donación de 1,00: 1,00 × 15 % = 0,15 → $0.15. La
  # base es la donación, no el tope: un módulo que devolviese el 15 % del tope fallaría.
  definition result.donations_to_foundations equals $1.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $0.15
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Ten_Percent_Of_100k_At_Limit:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Ten_Percent_Of_100k_At_Limit:
  # Deducción máxima del art. 9 con base liquidable de 100.000,00: tope 10.000,00 y
  # donaciones de 10.000,00 exactas → 1.500,00 = 15 % × 10 % = 1,5 % de la base liquidable.
  definition result.donations_to_foundations equals $10,000.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Cap_Ten_Percent_Of_100k_Above_By_Cent:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Cap_Ten_Percent_Of_100k_Above_By_Cent:
  # Un céntimo por encima del tope máximo: 10.000,01 con tope 10.000,00 → $1.500.00. La
  # deducción no crece por encima del 1,5 % de la base liquidable.
  definition result.donations_to_foundations equals $10,000.01
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $10,000.00
  assertion result.donations_deduction = $1,500.00
```

## Clase `negative_money` — importes negativos literales en las tres entradas

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Negative_Foundations:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Negative_Foundations:
  # Donación a fundaciones de −500,00: una cantidad negativa no es una cantidad donada y la
  # deducción en cuota no puede ser negativa (ADR 003 §4.1). Base acotada a 0 → $0.00.
  definition result.donations_to_foundations equals -$500.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Negative_Both_Limbs:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Negative_Both_Limbs:
  # Los dos apartados negativos: −500,00 + −500,00 = −1.000,00, acotado a 0 → $0.00 (el tope
  # de 1.000,00 no interviene).
  definition result.donations_to_foundations equals -$500.00
  definition result.donations_to_sports_clubs equals -$500.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Negative_Limit_Positive_Donation:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Negative_Limit_Positive_Donation:
  # Tope negativo (−1.000,00, el 10 % de una base liquidable negativa) con donaciones
  # positivas de 5.000,00: el `min` da un importe negativo y el suelo de la base lo lleva a
  # 0 → $0.00. Sin el suelo, el producto sería −150,00 y la deducción crecería la cuota.
  definition result.donations_to_foundations equals $5,000.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals -$1,000.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Negative_Everything:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Negative_Everything:
  # Las tres entradas negativas: −800,00 + −200,00 = −1.000,00 y tope −100,00; el `min` es
  # −1.000,00 y el suelo lo lleva a 0 → $0.00.
  definition result.donations_to_foundations equals -$800.00
  definition result.donations_to_sports_clubs equals -$200.00
  definition result.donations_base_limit equals -$100.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Negative_Foundations_Net_Positive:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Negative_Foundations_Net_Positive:
  # **Recálculo de auditoría (Oleada 2A).** El Oracle esperaba aquí $142.50 con la suma con signo
  # opuesto: −100,00 + 1.050,00 = 950,00 → 15 % = 142,50. La auditoría decide acotar cada clase de
  # donativo en `$0` antes de sumarla (ADR 003 §4.1: un dato fuera de dominio no puede restar de la
  # deducción de otro): 0,00 + 1.050,00 = 1.050,00, recortado al tope de 1.000,00 → 15 % = $150.00,
  # que es el valor que el propio cierre del Oracle daba como alternativa.
  definition result.donations_to_foundations equals -$100.00
  definition result.donations_to_sports_clubs equals $1,050.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Negative_Clubs_Net_Positive:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Negative_Clubs_Net_Positive:
  # **Recálculo de auditoría (Oleada 2A)**, simétrico del caso anterior: con cada clase acotada en
  # `$0`, 1.050,00 + 0,00 = 1.050,00 y el tope de 1.000,00 deja 15 % = $150.00 (el Oracle esperaba
  # $142.50 con la suma con signo). El orden de los dos apartados no cambia el importe.
  definition result.donations_to_foundations equals $1,050.00
  definition result.donations_to_sports_clubs equals -$100.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.donations_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Madrid_W2M16_Negative_Donation_Equals_Negative_Limit:
  output result scope Madrid_donations_deduction.MadridDonationsDeduction
scope Test_Oracle_Madrid_W2M16_Negative_Donation_Equals_Negative_Limit:
  # Donación y tope negativos con el mismo importe: min(−1.000,00, −1.000,00) = −1.000,00;
  # el suelo de la base da 0 → $0.00. Aunque el llamador no acote el tope, el módulo no
  # devuelve una deducción negativa.
  definition result.donations_to_foundations equals -$1,000.00
  definition result.donations_to_sports_clubs equals $0
  definition result.donations_base_limit equals -$1,000.00
  assertion result.donations_deduction = $0.00
```

## Cierre del Oracle

- **33 escenarios** en 33 `#[test]` independientes: 14 del 15 %, 12 del tope del 10 % (incluida la
  interfaz con W2-M-17) y 7 de la clase `negative_money`.
- **Umbrales probados**: 15 % (con los cuatro puntos en el céntimo de la base y el discriminante
  mitad-al-alza `$0.05`), 10 % (los cuatro puntos en `donations_base_limit`), `$0` de base y `$0` de
  tope.
- **Sin casos ajustados a ninguna implementación**: si un escenario falla contra el módulo del
  Coder, el hallazgo se documenta en `docs/ticket_reports/W2-M-16__oracle.json` y se escala; no se
  toca el valor esperado.
