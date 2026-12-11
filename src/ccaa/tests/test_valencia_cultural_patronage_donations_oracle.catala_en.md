> Using Valencia_cultural_patronage_donations

# Tests (Oracle) — W2-CV-14 Donaciones al fomento del valenciano y al mecenazgo cultural, científico o deportivo, y tope del 30 % de la base liquidable (art. 4.Uno.r, 4.Uno.s, 4.Dos)

Oracle ciego del ticket `W2-CV-14` (arts. 4.Uno.r, 4.Uno.s y 4.Dos de la Ley 13/1997 de la
Comunitat Valenciana). Todos los valores esperados de este fichero están **deducidos a mano del
texto legal y de la spec congelada**, con la aritmética escrita junto a cada caso; ninguno procede
de una ejecución del módulo (`AGENTS.md` §5.2). El módulo se entrega en paralelo, así que la puerta
de este fichero es `clerk typecheck` —que prueba que los casos encajan con la `catala-metadata`
congelada— y el cruce contra la implementación lo hace la auditoría *streaming*. Si un caso falla,
el hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON: **no se ajusta el
caso**.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), bloques `fomento_valenciano` (líneas 526-534),
`otros_fines_culturales` (líneas 536-564) y `tope_30_por_cien` (líneas 764-766). Spec congelada por
el Planner en `docs/wave2_backlog/comunitat_valenciana.json`, huella
`52380d8a5374df8830b9745fee9124b01d4670e363dc2f044e5a90b00c4bb6ea`.

## 0. La interfaz que se prueba (tres *scopes* del módulo)

| *Scope* | Entradas | Salida | Artículo |
| :--- | :--- | :--- | :--- |
| `ValenciaValencianLanguageDonationsDeduction` | `donation_amount`, `donations_base_limit` | `valencian_language_donations_deduction` | 4.Uno.r) |
| `ValenciaCulturalPatronageDonationsDeduction` | `donation_or_loan_value`, `state_article_68_3_a_deduction_applied`, `arms_length_market_value`, `donations_base_limit` | `cultural_patronage_donations_deduction` | 4.Uno.s).1 y .3 |
| `ValenciaDonationsBaseLimit` | `general_taxable_base`, `savings_taxable_base` | `donations_base_limit` | 4.Dos |

Las cinco declaraciones `internal` de la spec (`deductible_donation`, `deductible_value`, los dos
pares `first_bracket_amount` / `remaining_bracket_amount` y `combined_taxable_base`) no son
accesibles desde un subscope: sus valores se comprueban **a través de las tres salidas**, que es la
única superficie que el módulo publica. Cada caso fija una sola salida, de modo que un fallo
identifica el *scope* y la regla.

### 0.1 La cadena que deduzco del texto

Art. 4.Uno.r), literal: «Por donaciones destinadas al fomento del valenciano: el 20 por ciento para
los primeros 250 euros y el 25 por ciento para el resto del importe de las donaciones de importes
dinerarios efectuadas durante el periodo impositivo». La escala de la letra r) es, por tanto, una
escala de dos tramos con el mismo límite en el tramo inferior y en el superior:

- tramo 1: `min(base, 250,00) × 0,20`
- tramo 2: `max(base − 250,00; 0) × 0,25`

Art. 4.Uno.s).1, literal: «una deducción del 25 por ciento de las cuantías en que se valoren las
donaciones o los préstamos de uso o comodato …», con el «No obstante» que rebaja al 20 % «los
primeros 250 euros del valor de la donación» cuando el contribuyente «se aplique la deducción
prevista en la letra a) del apartado 3 del artículo 68 de la Ley 35/2006». La estructura es la misma
que la de la letra r), con el tipo del tramo 1 condicionado:

- `state_article_68_3_a_deduction_applied` = cierto: `min(base, 250,00) × 0,20` más el resto al 25 %
- `state_article_68_3_a_deduction_applied` = falso: `base × 0,25` sobre el total

Art. 4.Uno.s).3, literal: «El valor determinado de acuerdo con lo dispuesto en el apartado anterior,
tendrá como límite máximo el valor normal en el mercado del bien o derecho transmitido en el momento
de su transmisión». Es un tope de la base, no un tipo: entra como tercer término del mínimo.

Art. 4.Dos, segundo inciso, literal: «la base de las deducciones a las que se refieren los números 2
y 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por cien de
la base liquidable del contribuyente». La base de las dos letras de este módulo es, así:

- letra r): `max(0; min(donation_amount, donations_base_limit))`
- letra s): `max(0; min(donation_or_loan_value, arms_length_market_value, donations_base_limit))`

### 0.2 Convenciones que fijan los valores esperados

- **El límite pertenece al tramo inferior** (ADR 003 §1.2.3). «los primeros 250 euros» al 20 % y «el
  resto» al 25 %: con la base en `$250.00` todo va al 20 %, y en `$250.01` van `$250.00` al 20 % y
  `$0.01` al 25 %. No hay hueco entre los dos tramos porque `money` tiene dos decimales: entre
  `$249.99` y `$250.00` no existe ningún importe.
- **Desigualdad del art. 4.Dos.** «no podrá superar el 30 por cien» es un techo (`<=`), así que el
  tope se aplica con `Money.min` sobre la base y la base exactamente igual al 30 % sigue siendo
  deducible (ADR 003 §1.1 y §3.b).
- **Redondeo único, mitad al alza** (ADR 003 §3.d.1 y §3.d.4, y la nota de redondeo de la spec: las
  dos cuantías de la letra s) «se suman en `decimal` antes del único redondeo»). Los casos con
  fracción de céntimo de este fichero son deliberados y su valor esperado es el del céntimo más
  próximo, mitad al alza: `$249.99 × 0,20 = $49.998 → $50.00`; `$0.05 × 0,30 = $0.015 → $0.02`. Por
  eso los casos con fracción se concentran en la frontera de `$250.00`, que es donde la AEAT tiene
  que decidir el céntimo.
- **Suelo `$0` en la deducción** (ADR 003 §4.1: «toda deducción en cuota … es una minoración y su
  importe nunca es negativo: si una entrada fuera de dominio … diera un resultado negativo, la
  salida se acota en `$0`»). Lo aplico a las dos salidas de deducción, no al tope del art. 4.Dos,
  que no es una deducción: en la §1 los casos con base liquidable negativa se acotan por la banda
  `<= $0` en lugar de fijar un valor exacto, porque el texto no dice qué publica un tope negativo
  (duda abierta en el cierre).
- **Tipo como fracción, importe como `money`.** El 20 %, 25 % y 30 % del BOE se aplican como
  `0.20`, `0.25` y `0.30` sobre la cadena en `decimal`; lo que se aserta es siempre el `money`
  final, nunca un porcentaje (ADR 003 §3.e.2).

## 1. `ValenciaDonationsBaseLimit` — el tope del 30 % de la base liquidable (art. 4.Dos)

La magnitud es el 30 % de «la base liquidable del contribuyente», que en el IRPF es la suma de la
base liquidable general y la del ahorro. Todos los casos usan importes cuya multiplicación por 0,30
cae en céntimos exactos salvo los tres últimos de la sección, que fijan el redondeo.

### 01. Las dos bases a cero

0,30 × (0,00 + 0,00) = 0,00. El tope de una donación sin base liquidable es cero: no hay margen que
consumir.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Base_Cero:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Base_Cero:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.00
```

### 02. Solo base general (10.000,00)

0,30 × 10.000,00 = 3.000,00. La base del ahorro a cero no reduce el tope.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Solo_General:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Solo_General:
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $3,000.00
```

### 03. Las dos bases suman 50.000,00

0,30 × (30.000,00 + 20.000,00) = 0,30 × 50.000,00 = 15.000,00. La suma que decide es la de las
**dos** bases: si el módulo usara solo la general daría 9.000,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Dos_Bases:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Dos_Bases:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  assertion result.donations_base_limit = $15,000.00
```

### 04. Suma de 70.000,00

0,30 × 70.000,00 = 21.000,00. Base de referencia para la tabla de la §2: una donación de hasta
21.000,00 euros no la recorta el art. 4.Dos.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_70_MIL:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_70_MIL:
  definition result.general_taxable_base equals $45,000.00
  definition result.savings_taxable_base equals $25,000.00
  assertion result.donations_base_limit = $21,000.00
```

### 05. El tope arrastra céntimos (83.333,30 → 24.999,99)

0,30 × (50.000,00 + 33.333,30) = 0,30 × 83.333,30 = 24.999,99. Un tope que no es un número
redondo: se calcula en `decimal` y se convierte a `money` una sola vez (nota de redondeo del ticket).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Con_Centimos:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Con_Centimos:
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $33,333.30
  assertion result.donations_base_limit = $24,999.99
```

### 06. Diez céntimos de base (0,10 → 0,03)

0,30 × 0,10 = 0,03 exacto. El tope conserva los céntimos aunque la base sea minúscula: no se trunca
a cero por trabajar en unidades.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Diez_Centimos:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Diez_Centimos:
  definition result.general_taxable_base equals $0.10
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.03
```

### 07. Treinta céntimos de base (0,30 → 0,09)

0,30 × 0,30 = 0,09 exacto.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Treinta_Centimos:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Treinta_Centimos:
  definition result.general_taxable_base equals $0.30
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.09
```

### 08. Fracción de céntimo, mitad al alza (0,05 → 0,015 → 0,02)

0,30 × 0,05 = 0,015, que es exactamente la mitad de un céntimo: la AEAT redondea al céntimo más
próximo mitad al alza (ADR 003 §3.d.4), así que el tope es 0,02 y no 0,01.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Mitad_Al_Alza:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Mitad_Al_Alza:
  definition result.general_taxable_base equals $0.05
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.02
```

### 09. Fracción de céntimo por debajo de la mitad (0,02 → 0,006 → 0,01)

0,30 × 0,02 = 0,006, por debajo de la mitad de un céntimo: el céntimo más próximo es 0,01.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Bajo_La_Mitad:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Bajo_La_Mitad:
  definition result.general_taxable_base equals $0.02
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $0.01
```

### 10. Una base de 99.999,99 (0,30 × 99.999,99 = 29.999,997 → 30.000,00)

0,30 × 99.999,99 = 29.999,997, que redondeado al céntimo mitad al alza es 30.000,00: el tope sube un
céntimo por el redondeo y no se queda en 29.999,99 (truncar daría 29.999,99).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Redondeo_Al_Alza:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Redondeo_Al_Alza:
  definition result.general_taxable_base equals $99,999.99
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit = $30,000.00
```

### 11. Base general negativa compensada con el ahorro (-1.000,00 + 5.000,00 = 4.000,00)

0,30 × 4.000,00 = 1.200,00. El signo de la base general no se recorta antes de sumar (ADR 003
§4.1): la suma es la que decide y da un tope positivo.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Negativa_Compensada:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Negativa_Compensada:
  definition result.general_taxable_base equals -$1,000.00
  definition result.savings_taxable_base equals $5,000.00
  assertion result.donations_base_limit = $1,200.00
```

### 12. Base general negativa sin compensar (-10.000,00 + 0,00)

0,30 × (−10.000,00) = −3.000,00. La clase `negative_money` en su forma literal: un tope negativo no
tiene encaje legal («la base de las deducciones … no podrá superar el 30 por cien de la base
liquidable» deja la base de la donación en cero), y el texto no dice qué publica el módulo. Se acota
por la banda `<= $0.00` en lugar de fijar un valor exacto; el caso 14 fija después que, con la suma
negativa, la donación no deduce nada en los dos *scopes* de la letra r) y s).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Base_Negativa:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Base_Negativa:
  definition result.general_taxable_base equals -$10,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.donations_base_limit <= $0.00
```

### 13. Las dos bases negativas (-5.000,00 − 5.000,00 = -10.000,00)

Suma −10.000,00: otra vez la banda `<= $0.00`, sin fijar el signo que publica el módulo.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Tope_Dos_Bases_Negativas:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Tope_Dos_Bases_Negativas:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals -$5,000.00
  assertion result.donations_base_limit <= $0.00
```

## 2. `ValenciaValencianLanguageDonationsDeduction` — letra r) del art. 4.Uno

Bloque de la tabla de fronteras de la letra r): el único umbral en euros del ticket, `$250.00`, se
prueba en `$249.99`, `$250.00` y `$250.01`; `$0` en `$0.00` y `$0.01`.

| Punto | Caso | Regla que fija |
| :--- | :--- | :--- |
| `$0.00` | 14 | base cero: sin deducción |
| `$0.01` | 15 | céntimo inicial: se redondea a cero |
| `$249.99` | 17 | `u - 0,01` del umbral: todo al 20 % |
| `$250.00` | 18 | `u`: el límite es del tramo inferior, todo al 20 % |
| `$250.01` | 19 | `u + 0,01`: `$250.00` al 20 % y `$0.01` al 25 % |
| techo del 30 % | 22 a 26 | la base no supera `donations_base_limit` |
| clase `negative_money` | 27 y 28 | importe de donación y tope negativos |

### 14. Donación de cero

base = max(0; min(0,00; 10.000,00)) = 0,00; 0,20 × 0,00 + 0,25 × 0,00 = 0,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Donacion_Cero:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Donacion_Cero:
  definition result.donation_amount equals $0.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $0.00
```

### 15. Donación de un céntimo (0,01 → 0,002 → 0,00)

0,20 × 0,01 = 0,002, por debajo de la mitad de un céntimo: la deducción es 0,00 y no 0,01.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Donacion_Un_Centimo:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Donacion_Un_Centimo:
  definition result.donation_amount equals $0.01
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $0.00
```

### 16. Cien euros, todo en el primer tramo

0,20 × 100,00 = 20,00; no queda resto.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Cien_Euros:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Cien_Euros:
  definition result.donation_amount equals $100.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $20.00
```

### 17. Un céntimo por debajo del umbral (249,99)

0,20 × 249,99 = 49,998 → 50,00 al céntimo más próximo mitad al alza. No hay resto por encima de los
250,00 euros: toda la donación va al 20 %.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Bajo_Umbral:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Bajo_Umbral:
  definition result.donation_amount equals $249.99
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $50.00
```

### 18. El umbral exacto (250,00)

«los primeros 250 euros» al 20 %: con la base en 250,00 el umbral pertenece al tramo inferior
(ADR 003 §1.2.3) y el tramo del 25 % arranca en el céntimo siguiente. 0,20 × 250,00 = 50,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Umbral_Exacto:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Umbral_Exacto:
  definition result.donation_amount equals $250.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $50.00
```

### 19. Un céntimo por encima del umbral (250,01)

0,20 × 250,00 = 50,00 y 0,25 × 0,01 = 0,0025; la suma en `decimal` es 50,0025, que redondeada al
céntimo es 50,00. El caso discrimina la frontera: 0,25 × 250,01 daría 62,5025 → 62,50 y 0,20 ×
250,01 daría 50,0020 → 50,00, así que sólo la escala de dos tramos da 50,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Sobre_Umbral:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Sobre_Umbral:
  definition result.donation_amount equals $250.01
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $50.00
```

### 20. Mil euros: 250,00 al 20 % y 750,00 al 25 %

0,20 × 250,00 = 50,00; 0,25 × 750,00 = 187,50; total 237,50. Si el módulo aplicara el 25 % a todo,
daría 250,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Mil_Euros:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Mil_Euros:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $237.50
```

### 21. Dos mil quinientos euros: 250,00 al 20 % y 2.250,00 al 25 %

0,20 × 250,00 = 50,00; 0,25 × 2.250,00 = 562,50; total 612,50.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Dos_MIL_QUINIENTOS:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Dos_MIL_QUINIENTOS:
  definition result.donation_amount equals $2,500.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $612.50
```

### 22. Tope del 30 % por debajo de la donación (1.000,00 contra 500,00)

base = min(1.000,00; 500,00) = 500,00; 0,20 × 250,00 = 50,00 y 0,25 × 250,00 = 62,50; total 112,50.
El tope del art. 4.Dos recorta la base **antes** de partirla en tramos, no el resultado.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Tope_Recorta_La_Base:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Tope_Recorta_La_Base:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $500.00
  assertion result.valencian_language_donations_deduction = $112.50
```

### 23. Tope del 30 % a cero (1.000,00 contra 0,00)

base = min(1.000,00; 0,00) = 0,00: sin margen en el art. 4.Dos no hay base de la deducción y la
salida es 0,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Tope_Cero:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Tope_Cero:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $0.00
  assertion result.valencian_language_donations_deduction = $0.00
```

### 24. Tope del 30 % de un céntimo (1.000,00 contra 0,01)

base = 0,01; 0,20 × 0,01 = 0,002, por debajo de la mitad de un céntimo: la deducción es 0,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Tope_Un_Centimo:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Tope_Un_Centimo:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $0.01
  assertion result.valencian_language_donations_deduction = $0.00
```

### 25. Tope del 30 % exactamente en el umbral (1.000,00 contra 250,00)

base = 250,00 y el umbral es del tramo inferior: 0,20 × 250,00 = 50,00, sin resto.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Tope_En_El_Umbral:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Tope_En_El_Umbral:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $250.00
  assertion result.valencian_language_donations_deduction = $50.00
```

### 26. Tope con céntimos (1.000,00 contra 333,33)

base = 333,33; 0,20 × 250,00 = 50,00 y 0,25 × 83,33 = 20,8325; suma 70,8325 → 70,83 al céntimo más
próximo. Es la fracción de céntimo de la letra r) con tope: el valor esperado es el de la cadena
exacta, que aquí coincide con el de redondear por operación (50,00 + 20,83), de modo que el caso fija
el céntimo del resultado y no el método.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Tope_Con_Centimos:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Tope_Con_Centimos:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $333.33
  assertion result.valencian_language_donations_deduction = $70.83
```

### 27. Donación negativa (clase `negative_money`)

base = max(0; min(−1.000,00; 10.000,00)) = 0,00. Un importe de donación negativo es una entrada
fuera de dominio; su deducción es una minoración y nunca negativa (ADR 003 §4.1): 0,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Donacion_Negativa:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Donacion_Negativa:
  definition result.donation_amount equals -$1,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.valencian_language_donations_deduction = $0.00
```

### 28. Tope del 30 % negativo (clase `negative_money`)

base = max(0; min(1.000,00; −100,00)) = 0,00: el mismo suelo de la deducción, esta vez por el lado
del tope.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_R_Tope_Negativo:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_R_Tope_Negativo:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals -$100.00
  assertion result.valencian_language_donations_deduction = $0.00
```

## 3. `ValenciaCulturalPatronageDonationsDeduction` — letra s) del art. 4.Uno

Tres reglas se cruzan: el tipo del número 1 (25 %, o 20 % en los primeros 250,00 euros si el
contribuyente se aplica la deducción estatal del art. 68.3.a), el tope del número 3 (valor normal de
mercado) y el tope del apartado Dos (30 % de la base liquidable). Los tres son topes de la **base**,
así que se encadenan como un mínimo de tres términos antes de aplicar el tipo.

### 29. Mil euros sin la deducción estatal: todo al 25 %

0,25 × 1.000,00 = 250,00. Es el tipo general de la letra s).1.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Mil_Euros:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Mil_Euros:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $250.00
```

### 30. Los mismos mil euros con la deducción estatal aplicada: 20 % de los primeros 250,00

0,20 × 250,00 = 50,00; 0,25 × 750,00 = 187,50; total 237,50. El «No obstante» sólo cambia el tipo
del primer tramo, no el del resto.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Con_Deduccion_Estatal:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Con_Deduccion_Estatal:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $237.50
```

### 31. Cien euros sin la deducción estatal

0,25 × 100,00 = 25,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Cien_Euros:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Cien_Euros:
  definition result.donation_or_loan_value equals $100.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $25.00
```

### 32. Cien euros con la deducción estatal: todo al 20 %

0,20 × 100,00 = 20,00, porque los 100,00 euros caben en los primeros 250.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Cien_Euros_Estatal:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Cien_Euros_Estatal:
  definition result.donation_or_loan_value equals $100.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $20.00
```

### 33. Un céntimo por debajo del umbral, con la deducción estatal (249,99)

0,20 × 249,99 = 49,998 → 50,00. El caso `u - 0,01` de la letra s).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Bajo_Umbral:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Bajo_Umbral:
  definition result.donation_or_loan_value equals $249.99
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

### 34. El umbral exacto, con la deducción estatal (250,00 → 50,00)

0,20 × 250,00 = 50,00: el límite pertenece al tramo inferior.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Umbral_Exacto:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Umbral_Exacto:
  definition result.donation_or_loan_value equals $250.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

### 35. El umbral exacto sin la deducción estatal (250,00 → 62,50)

0,25 × 250,00 = 62,50. Sin el «No obstante» no hay tramo del 20 %: el umbral de 250,00 sólo existe
cuando el contribuyente se aplica la deducción estatal.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Umbral_Exacto_Sin_Estatal:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Umbral_Exacto_Sin_Estatal:
  definition result.donation_or_loan_value equals $250.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $62.50
```

### 36. Un céntimo por encima del umbral, con la deducción estatal (250,01)

0,20 × 250,00 = 50,00 y 0,25 × 0,01 = 0,0025; suma 50,0025 → 50,00. Es el caso que separa la escala
de dos tramos (50,00) del 20 % plano (50,0020 → 50,00, no discrimina) y del 25 % plano (62,5025 →
62,50).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Sobre_Umbral:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Sobre_Umbral:
  definition result.donation_or_loan_value equals $250.01
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

### 37. Un céntimo por encima del umbral, sin la deducción estatal (250,01 → 62,50)

0,25 × 250,01 = 62,5025 → 62,50: sin el «No obstante» el céntimo de más no cambia el resultado.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Sobre_Umbral_Sin_Estatal:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Sobre_Umbral_Sin_Estatal:
  definition result.donation_or_loan_value equals $250.01
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $62.50
```

### 38. Valor normal de mercado por debajo del valor declarado (1.000,00 contra 300,00)

base = min(1.000,00; 300,00; 10.000,00) = 300,00; 0,25 × 300,00 = 75,00. Es el tope del número 3:
«tendrá como límite máximo el valor normal en el mercado».

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Tope_De_Mercado:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Tope_De_Mercado:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $300.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $75.00
```

### 39. Valor de mercado de 100,00 con la deducción estatal

base = min(1.000,00; 100,00; 10.000,00) = 100,00, y los 100,00 euros caben en los primeros 250:
0,20 × 100,00 = 20,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Mercado_Y_Estatal:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Mercado_Y_Estatal:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $100.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $20.00
```

### 40. Tope del 30 % por debajo del valor (1.000,00 contra 200,00), sin la deducción estatal

base = min(1.000,00; 5.000,00; 200,00) = 200,00; 0,25 × 200,00 = 50,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Tope_Del_Treinta:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Tope_Del_Treinta:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $200.00
  assertion result.cultural_patronage_donations_deduction = $50.00
```

### 41. El mismo tope con la deducción estatal (200,00 → todo al 20 %)

base = 200,00 < 250,00: 0,20 × 200,00 = 40,00. Con el «No obstante» la base de 200,00 euros va
íntegra al 20 %, no sólo los primeros 250,00 (que no se alcanzan).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Tope_Del_Treinta_Estatal:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Tope_Del_Treinta_Estatal:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $200.00
  assertion result.cultural_patronage_donations_deduction = $40.00
```

### 42. Tope del 30 % en 237,50, con la deducción estatal

base = 237,50 < 250,00: 0,20 × 237,50 = 47,50. La base que queda por debajo del umbral se lleva
entera al 20 %.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Tope_Bajo_El_Umbral:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Tope_Bajo_El_Umbral:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $237.50
  assertion result.cultural_patronage_donations_deduction = $47.50
```

### 43. Valor de mercado cero

base = min(1.000,00; 0,00; 10.000,00) = 0,00: 0,25 × 0,00 = 0,00. El valor normal de mercado es una
entrada del llamador y su cero es un cero (duda abierta en el cierre: si el llamador no puede
valorar el bien, la spec no tiene forma de decirlo).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Mercado_Cero:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Mercado_Cero:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $0.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

### 44. Tope del 30 % de un céntimo

base = 0,01; 0,25 × 0,01 = 0,0025, por debajo de la mitad de un céntimo: 0,00.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Tope_Un_Centimo:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Tope_Un_Centimo:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $0.01
  assertion result.cultural_patronage_donations_deduction = $0.00
```

### 45. Valor cero del bien o derecho

base = 0,00: sin valor no hay deducción, sea cual sea el tipo aplicable. Es el `$0` de la frontera
inferior.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Valor_Cero:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Valor_Cero:
  definition result.donation_or_loan_value equals $0.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

### 46. Valor de un céntimo

0,25 × 0,01 = 0,0025 → 0,00: es el `$0.01` de la frontera inferior, con la deducción estatal
desactivada para que el tipo sea el del 25 %.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Valor_Un_Centimo:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Valor_Un_Centimo:
  definition result.donation_or_loan_value equals $0.01
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

### 47. Valor negativo (clase `negative_money`)

base = max(0; min(−1.000,00; 5.000,00; 10.000,00)) = 0,00: la deducción es una minoración y nunca
negativa (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Valor_Negativo:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Valor_Negativo:
  definition result.donation_or_loan_value equals -$1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

### 48. Valor de mercado negativo (clase `negative_money`)

base = max(0; min(1.000,00; −100,00; 10.000,00)) = 0,00. Un valor normal de mercado negativo es una
entrada fuera de dominio y el suelo de la deducción la lleva a cero.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Mercado_Negativo:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Mercado_Negativo:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals -$100.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

### 49. Tope del 30 % negativo (clase `negative_money`)

base = max(0; min(1.000,00; 5.000,00; −100,00)) = 0,00: el mismo suelo, esta vez por el tercer
término del mínimo.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Tope_Negativo:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Tope_Negativo:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals false
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals -$100.00
  assertion result.cultural_patronage_donations_deduction = $0.00
```

### 50. Tope de mercado con céntimos y deducción estatal (333,33)

base = 333,33; 0,20 × 250,00 = 50,00 y 0,25 × 83,33 = 20,8325; la cadena en `decimal` suma 70,8325 y
el único redondeo da 70,83. Con dos redondeos (50,00 + 20,83) saldría también 70,83; el caso 51 fija
la diferencia real.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Mercado_Con_Centimos:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Mercado_Con_Centimos:
  definition result.donation_or_loan_value equals $2,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $333.33
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $70.83
```

### 51. Un solo redondeo al final (250,00 + 3,33 al 25 %)

base = 253,33; 0,20 × 250,00 = 50,00; 0,25 × 3,33 = 0,8325. La suma en `decimal` es 50,8325 →
50,83. Redondear por operación el segundo sumando antes de sumar daría 50,00 + 0,83 = 50,83 igual;
redondear hacia abajo el primero (truncar 0,8325 a 0,83) también. Es un caso de coherencia con el
resto de la sección, no el que discrimina el método.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Redondeo_Unico:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Redondeo_Unico:
  definition result.donation_or_loan_value equals $253.33
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $10,000.00
  assertion result.cultural_patronage_donations_deduction = $50.83
```

### 52. El tope del 30 % en el umbral, con céntimos de resto (250,01)

base = 250,01; 0,20 × 250,00 = 50,00 y 0,25 × 0,01 = 0,0025; suma 50,0025 → 50,00. El caso `u + 0,01`
del umbral, esta vez con el tope del art. 4.Dos fijándolo.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_S_Tope_Sobre_El_Umbral:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_S_Tope_Sobre_El_Umbral:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $250.01
  assertion result.cultural_patronage_donations_deduction = $50.00
```

## 4. Coherencia entre los tres *scopes* — un caso de extremo a extremo

### 53. Base liquidable de 70.000,00, donación de 1.000,00 a la letra r) y de 1.000,00 a la letra s)

El tope del art. 4.Dos es 0,30 × 70.000,00 = 21.000,00 y no recorta ninguna de las dos bases, así que
las dos deducciones son las de los casos 20 y 30: 237,50 por la letra r) y 237,50 por la letra s) con
la deducción estatal aplicada. El caso comprueba que el tope se publica una sola vez y que las dos
letras lo consumen con el mismo redondeo. Se declara en tres bloques porque un `#[test]` de Catala
declara un solo subscope.

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Cruce_Tope:
  output result scope Valencia_cultural_patronage_donations.ValenciaDonationsBaseLimit

scope Test_Valencia_Mecenazgo_Cruce_Tope:
  definition result.general_taxable_base equals $45,000.00
  definition result.savings_taxable_base equals $25,000.00
  assertion result.donations_base_limit = $21,000.00
```

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Cruce_Letra_R:
  output result scope Valencia_cultural_patronage_donations.ValenciaValencianLanguageDonationsDeduction

scope Test_Valencia_Mecenazgo_Cruce_Letra_R:
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $21,000.00
  assertion result.valencian_language_donations_deduction = $237.50
```

```catala
#[test]
declaration scope Test_Valencia_Mecenazgo_Cruce_Letra_S:
  output result scope Valencia_cultural_patronage_donations.ValenciaCulturalPatronageDonationsDeduction

scope Test_Valencia_Mecenazgo_Cruce_Letra_S:
  definition result.donation_or_loan_value equals $1,000.00
  definition result.state_article_68_3_a_deduction_applied equals true
  definition result.arms_length_market_value equals $5,000.00
  definition result.donations_base_limit equals $21,000.00
  assertion result.cultural_patronage_donations_deduction = $237.50
```

## 5. Cobertura de fronteras y de clases de entrada

| Umbral del backlog | `u - 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| `$250.00` (letra r) | caso 17 (`$249.99`) | caso 18 (`$250.00`) | caso 19 (`$250.01`) |
| `$250.00` (letra s), con la deducción estatal) | caso 33 (`$249.99`) | caso 34 (`$250.00`) | caso 36 (`$250.01`) |
| `$250.00` (letra s), sin la deducción estatal) | caso 33 no aplica | caso 35 (`$250.00`) | caso 37 (`$250.01`) |
| `$0.00` / `$0.01` (frontera inferior) | casos 14 y 15 (r), 45 y 46 (s), 01 y 06 (tope) | | |

Los tres porcentajes del ticket no son importes y no tienen `u ± 0,01`: se fijan con los casos que
discriminan el tipo.

- **20 % (letra r)**: casos 16 (100,00 → 20,00) y 17 (249,99 → 49,998 → 50,00), que sólo salen con
  el 20 % aplicado a los primeros 250,00 euros.
- **25 % (letra r)**: casos 20 (750,00 → 187,50) y 21 (2.250,00 → 562,50).
- **25 % (letra s)**: casos 29 (1.000,00 → 250,00) y 38 (300,00 → 75,00).
- **20 % (letra s)**: casos 32 (100,00 → 20,00) y 41 (200,00 → 40,00).
- **30 % (art. 4.Dos)**: casos 02 (10.000,00 → 3.000,00), 04 (70.000,00 → 21.000,00) y 05
  (83.333,30 → 24.999,99); sus fracciones de céntimo, casos 08 (mitad al alza), 09 (bajo la mitad) y
  10 (redondeo al alza).

La clase `negative_money`, única `edge_class` del ticket, tiene seis evidencias literales: casos 12 y
13 (tope del 30 % con base liquidable negativa), 27 (donación negativa), 28 (tope negativo en la
letra r), 47 (valor negativo), 48 (valor de mercado negativo) y 49 (tope negativo en la letra s). Las
otras tres clases cerradas de `check_boundaries.py` no aplican a este ticket: no hay listas, ni
divisores por mes/día/cotitular, ni fechas en la `catala-metadata` congelada.
