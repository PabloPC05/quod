> Using Valencia_ecological_and_heritage_donations

# Tests (Oracle) — W2-CV-13 Donaciones con finalidad ecológica y al patrimonio cultural valenciano (art. 4.Uno.p, q)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, del
ADR 005 §21 (recongelado) y de la `catala-metadata` congelada, con la aritmética escrita al lado de cada
caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2). No se ha leído ni ejecutado el
módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la implementación o la especificación
congelada no reproducen el BOE, y se escala con el cierre JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, SHA-256
`a163e0eec4d7804b3207b6e38f181a7de89aa2adf92bec7547058d61f8a4f607`), **artículo 4, apartado Uno,
letras p) y q)** (líneas 508-524) y **artículo 4, apartado Dos** (línea 772, con el párrafo del
coeficiente en las líneas 764-766). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/comunitat_valenciana.json` **tras el recongelado del ADR 005 §21**, con
huella `dfe1cc0adda0d4119def0ef392e487a8d59cd155cff4dfc501f41b5b136796b3`:

| Scope | Precepto | Entradas |
| :--- | :--- | :--- |
| `ValenciaEcologicalDonationsDeduction` | 4.Uno.p) | `donation_amount` |
| `ValenciaHeritageDonationsDeduction` | 4.Uno.q).1 y q).2 | `in_kind_donation_value`, `cash_donation_value`, `donations_base_limit` |
| `ValenciaHeritageConservationDeduction` | 4.Uno.q).3 | `conservation_amount`, `donations_base_limit` |

## 0. Texto de los preceptos (cita literal)

**4.Uno.p) — donaciones con finalidad ecológica (líneas 508-514):**

```text
p) Por donaciones con finalidad ecológica: El 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto del importe de las donaciones efectuadas durante el período impositivo en favor de cualquiera de las siguientes entidades:

1\) La Generalitat y las Corporaciones Locales de la Comunitat Valenciana. A estos efectos, cuando la donación consista en dinero las cantidades recibidas quedarán afectas en el presupuesto del donatario a la financiación de programas de gasto que tengan por objeto la defensa y conservación del medio ambiente. De conformidad con ello, en el estado de gastos del presupuesto de cada ejercicio se consignará crédito en dichos programas por un importe como mínimo igual al de las donaciones percibidas durante el ejercicio inmediatamente anterior.

2\) Las entidades públicas dependientes de cualquiera de las Administraciones Territoriales citadas en el número 1) anterior cuyo objeto social sea la defensa y conservación del medio ambiente. Las cantidades recibidas por estas entidades quedarán sometidas a las mismas reglas de afectación recogidas en el citado número 1.

3\) Las entidades sin fines lucrativos reguladas en los apartados *a* y *b* del artículo 2 de la Ley 49/2002, de 23 de diciembre, de Régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que su fin exclusivo sea la defensa del medio ambiente y se hallen inscritas en los correspondientes registros de la Comunitat Valenciana.
```

**4.Uno.q) — donaciones relativas al patrimonio cultural valenciano (líneas 516-524):**

```text
q) Por donaciones relativas al patrimonio cultural valenciano el 20 por ciento para los primeros 250 euros

y el 25 por ciento para el resto del valor de:

1\) Las donaciones puras y simples efectuadas durante el período impositivo de bienes que, formando parte del patrimonio cultural valenciano, se hallen inscritos en el inventario general del citado patrimonio, de acuerdo con la normativa legal autonómica vigente, siempre que se realicen a favor de cualquiera de las entidades contempladas en el apartado *a*, siempre que estas entidades persigan fines de interés cultural, b, c, d, e y f del apartado primero del artículo 3 de la Ley 20/2018, de 25 de julio, del mecenazgo cultural, científico y deportivo no profesional en la Comunitat Valenciana y de las objetivamente comparables del apartado 2 del mencionado artículo.

2\) Las cantidades dinerarias donadas a cualquiera de las entidades a las que se refiere el número 1 anterior para la conservación, reparación y restauración de los bienes que, formando parte del patrimonio cultural valenciano, se hallen inscritos en su inventario general, siempre que se trate de donaciones para la financiación de programas de gasto o actuaciones que tengan por objeto la conservación, reparación y restauración de los mencionados bienes. A estos efectos, cuando la persona donataria sea la Generalitat o una de sus entidades públicas de carácter cultural, el importe recibido en cada ejercicio quedará afecto, como crédito mínimo, al programa de gastos de los presupuestos del ejercicio inmediatamente posterior que tengan por objeto la conservación, reparación y restauración de obras de arte y, en general, de bienes con valor histórico, artístico y cultural.

3\) Las cantidades dinerarias destinadas por las personas titulares de bienes pertenecientes al patrimonio cultural valenciano, inscritos en el inventario general del mismo, a la conservación, reparación y restauración de los citados bienes.
```

**4.Dos — párrafo final (línea 772), el único que se refiere a estas letras:**

```text
Asimismo, la base de las deducciones a las que se refieren los números 2 y 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por cien de la base liquidable del contribuyente.
```

Y el párrafo del coeficiente que aplica «cuando la suma de la base liquidable general y de la base
liquidable del ahorro del contribuyente esté comprendida entre 54.000 y 60.000 euros en tributación
individual, o entre 72.000 y 78.000 euros en tributación conjunta» (líneas 764-766), del que este
ticket **no** recibe ninguna entrada: el coeficiente lo resuelve el ticket del art. 4.Dos y lo entrega
ya aplicado en la entrada `donations_base_limit`.

## 1. Las dos operaciones que el texto autoriza, y a qué letras alcanza el tope

De los tres preceptos se deducen exactamente dos operaciones y un reparto de papeles que el ADR 005 §21
fija en la interfaz:

1. **La escala de dos tramos de cada letra.** «El 20 por ciento para los primeros 250 euros y el 25 por
   ciento para el resto». Con una base `B` ya acotada:

   `deducción = 0,20 × min(B, 250,00) + 0,25 × max(B − 250,00; 0)`

   El umbral de `250,00` euros es el mismo en las tres letras, y el límite pertenece al tramo inferior
   (ADR 003 §1.2): con `B = 250,00` exactos, los 250,00 se gravan al 20 % y el tramo del 25 % no se
   abre. La suma se arrastra en `decimal` y se convierte a `money` **una sola vez** (ADR 003 §3.d.1):
   redondear cada tramo por separado desplaza el céntimo, que es precisamente lo que discrimina el caso
   06 de cada bloque.
2. **El suelo en `$0`.** Ninguna de las tres deducciones puede ser negativa (ADR 003 §4.1): una
   donación negativa (dato imposible del llamador) no puede producir una deducción negativa que sume
   en la cuota.
3. **El tope del art. 4.Dos, que la spec congelada entrega como `donations_base_limit`, y que el texto
   solo impone a una parte de estas letras.** El párrafo dice literalmente «la base de las deducciones
   a las que se refieren **los números 2 y 3 de la letra q**, la letra r y la letra s». No menciona la
   letra p) ni el número 1 de la letra q). Tras el recongelado del ADR 005 §21 la interfaz lo refleja:

   | Scope | Precepto | Tope del 4.Dos | Base de la deducción |
   | :--- | :--- | :--- | :--- |
   | `ValenciaEcologicalDonationsDeduction` | 4.Uno.p) | **no** (no tiene la entrada) | `max(donation_amount, 0)` |
   | `ValenciaHeritageDonationsDeduction` | 4.Uno.q).1 y q).2 | **solo al número 2** | `max(in_kind, 0) + min(max(cash, 0), max(tope, 0))` |
   | `ValenciaHeritageConservationDeduction` | 4.Uno.q).3 | **sí** | `min(max(conservation_amount, 0), max(tope, 0))` |

   Las tres consecuencias, que son las que este fichero prueba:

   - la letra **p)** ya no recibe `donations_base_limit`: su única entrada es `donation_amount`, de modo
     que ningún tope puede recortarla ni por lectura ni por descuido (casos 12 y 13);
   - la letra **q) número 1** es el valor de los bienes donados (`in_kind_donation_value`) y **no** se
     acota: con el tope a `$0.00` sigue devengando su escala entera (casos 32 y 33);
   - la letra **q) número 2** son las cantidades dinerarias (`cash_donation_value`) y **sí** se acota;
     la escala del 20 % / 25 % se aplica **una sola vez sobre la suma** de los dos números ya acotada
     (casos 46, 47 y 51).

Las `internal` de cada scope (`deductible_donation`, `deductible_donation_value`,
`deductible_conservation_amount`, `first_bracket_amount` y `remaining_bracket_amount`) no son
accesibles desde un subscope: se comprueban **a través de la salida**, que es lo único que ve el
consumidor.

## 2. `ValenciaEcologicalDonationsDeduction` — art. 4.Uno.p)

Aquí `B = max(donation_amount, 0)` y no hay ninguna otra entrada: el art. 4.Dos no cita la letra p), así
que la deducción no se acota jamás al 30 % de la base liquidable.

### 01. Donación de `$0.00`: suelo y tramo inferior a la vez

`B = 0,00` → 20 % × 0,00 = 0,00; resto 0,00 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Zero_Donation:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Zero_Donation:
  # B = 0,00. 0,20 × 0,00 = 0,00. Deducción 0,00.
  definition result.donation_amount equals $0.00
  assertion result.ecological_donations_deduction = $0.00
```

### 02. Un céntimo de donación: `$0.01`

`B = 0,01` → 20 % × 0,01 = 0,002 → al céntimo más próximo, `$0.00`. Es la pareja `$0` / `$0.01` que
AGENTS.md §3 exige en el suelo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_One_Cent_Donation:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_One_Cent_Donation:
  # B = 0,01. 0,20 × 0,01 = 0,002 → 0,00 al céntimo.
  definition result.donation_amount equals $0.01
  assertion result.ecological_donations_deduction = $0.00
```

### 03. Frontera del umbral por debajo: `$249.99`

`B = 249,99` → 20 % × 249,99 = 49,998 → `$50.00` (el tramo del 25 % no se abre: el resto es 0,00).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Below_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Below_Threshold:
  # B = 249,99. 0,20 × 249,99 = 49,998 → 50,00. Resto 0,00.
  definition result.donation_amount equals $249.99
  assertion result.ecological_donations_deduction = $50.00
```

### 04. Umbral exacto: `$250.00` pertenece al tramo inferior

`B = 250,00` → 20 % × 250,00 = 50,00; resto = 250,00 − 250,00 = 0,00 → `$50.00`. Si el límite se
asignara al tramo superior, la deducción sería 62,50 y la escala del BOE no cerraría (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Exactly_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Exactly_Threshold:
  # B = 250,00. 0,20 × 250,00 = 50,00; resto 0,00. El umbral es del tramo inferior.
  definition result.donation_amount equals $250.00
  assertion result.ecological_donations_deduction = $50.00
```

### 05. Frontera del umbral por encima: `$250.01`

`B = 250,01` → 50,00 + 25 % × 0,01 = 50,00 + 0,0025 = 50,0025 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Above_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Above_Threshold:
  # B = 250,01. 0,20 × 250,00 = 50,00; 0,25 × 0,01 = 0,0025; suma 50,0025 → 50,00.
  definition result.donation_amount equals $250.01
  assertion result.ecological_donations_deduction = $50.00
```

### 06. Medio céntimo exacto en la frontera: `$250.02`

`B = 250,02` → 50,00 + 25 % × 0,02 = 50,00 + 0,0050 = 50,0050 → **`$50.01`** por la regla de la AEAT
«redondeo una sola vez al céntimo más próximo, mitad al alza» (ADR 003 §3.d.1). Este caso es el que
discrimina: truncar el tramo, o redondear los dos tramos por separado con un criterio distinto, daría
`$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Half_Cent_Half_Up:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Half_Cent_Half_Up:
  # B = 250,02. 0,20 × 250,00 = 50,00; 0,25 × 0,02 = 0,005; total 50,005 → mitad al alza → 50,01.
  definition result.donation_amount equals $250.02
  assertion result.ecological_donations_deduction = $50.01
```

### 07. Los dos tramos a la vez: `$1,000.00`

`B = 1.000,00` → 50,00 + 25 % × 750,00 = 50,00 + 187,50 = `$237.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Both_Brackets:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Both_Brackets:
  # B = 1.000,00. 0,20 × 250,00 = 50,00; resto 750,00 × 0,25 = 187,50; total 237,50.
  definition result.donation_amount equals $1,000.00
  assertion result.ecological_donations_deduction = $237.50
```

### 08. El 25 % exacto: `$1,250.00`

`B = 1.250,00` → 50,00 + 25 % × 1.000,00 = 50,00 + 250,00 = `$300.00`. Fija el tipo del segundo tramo
sin ninguna fracción de céntimo de por medio.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Twenty_Five_Percent_Exact:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Twenty_Five_Percent_Exact:
  # B = 1.250,00. 0,20 × 250,00 = 50,00; 1.000,00 × 0,25 = 250,00; total 300,00.
  definition result.donation_amount equals $1,250.00
  assertion result.ecological_donations_deduction = $300.00
```

### 09. Importe grande sin ningún tope propio: `$2,000.00`

`B = 2.000,00` → 50,00 + 25 % × 1.750,00 = 50,00 + 437,50 = `$487.50`. La letra p) no tiene otro
límite que su propia escala: nada la acota al 30 % de la base liquidable.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_No_Own_Cap:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_No_Own_Cap:
  # B = 2.000,00. 0,20 × 250,00 = 50,00; 1.750,00 × 0,25 = 437,50; total 487,50.
  definition result.donation_amount equals $2,000.00
  assertion result.ecological_donations_deduction = $487.50
```

### 10. Donación negativa literal: `-$1,000.00`

Dato imposible del llamador (ADR 003 §4.1: el scope acota en 0, no inventa un resultado negativo):
`B = max(−1.000,00; 0) = 0,00` → `$0.00`. Evidencia `negative_money` del ticket.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Negative_Donation:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Negative_Donation:
  # B = max(-1.000,00; 0) = 0,00 → 0,20 × 0,00 = 0,00.
  definition result.donation_amount equals -$1,000.00
  assertion result.ecological_donations_deduction = $0.00
```

### 11. Un céntimo negativo: `-$0.01`

`B = max(−0,01; 0) = 0,00` → `$0.00`: el suelo es del importe, no del resultado, y por eso un céntimo
negativo no puede restar del tramo del 25 %.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Negative_One_Cent:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Negative_One_Cent:
  # B = max(-0,01; 0) = 0,00 → deducción 0,00.
  definition result.donation_amount equals -$0.01
  assertion result.ecological_donations_deduction = $0.00
```

### 12. El art. 4.Dos no topa la letra p): primer caso de control del §21

Es el primer caso de control del ADR 005 §21 (tabla: «Letra p): 1.000,00 donados, cualquier base →
237,50»). Antes del recongelado este caso se escribía con `donations_base_limit` a `$0.00`; hoy la
entrada **no existe** en el scope, y la expectativa es la misma: `B = 1.000,00` → 50,00 + 187,50 =
`$237.50`. Si el módulo recortara la letra p) al 30 % de una base liquidable (o mantuviera una lectura
antigua del 4.Dos), este caso lo delata.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Adr521_Control_Case:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Adr521_Control_Case:
  # ADR 005 §21, fila de la letra p): 0,20 × 250,00 + 0,25 × 750,00 = 50,00 + 187,50 = 237,50.
  definition result.donation_amount equals $1,000.00
  assertion result.ecological_donations_deduction = $237.50
```

### 13. La ausencia del tope, en grande: `$20,000.00`

`B = 20.000,00` → 50,00 + 25 % × 19.750,00 = 50,00 + 4.937,50 = `$4,987.50`. Con el tope del 4.Dos al
30 % de una base liquidable de 30.000,00 (9.000,00) la deducción no cambiaría, pero con una base de
10.000,00 el tope la habría dejado en 3.000,00: el caso prueba que la letra p) no lleva ningún tope y
que la escala se aplica sobre el importe donado entero.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_No_Base_Limit_Input:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_No_Base_Limit_Input:
  # B = 20.000,00. 0,20 × 250,00 = 50,00; 19.750,00 × 0,25 = 4.937,50; total 4.987,50.
  definition result.donation_amount equals $20,000.00
  assertion result.ecological_donations_deduction = $4,987.50
```

## 3. `ValenciaHeritageDonationsDeduction` — art. 4.Uno.q), números 1 y 2

El texto es el mismo del bloque anterior cambiando «el importe» por «el valor», y la letra q) se
desdobla en dos números con régimen distinto, que la `catala-metadata` recongelada separa en dos
entradas:

- `in_kind_donation_value` — número 1, las «donaciones puras y simples» de bienes del patrimonio
  cultural valenciano inscritos en su inventario general; el art. 4.Dos **no** lo topa;
- `cash_donation_value` — número 2, «las cantidades dinerarias donadas» para la conservación,
  reparación y restauración de esos bienes; el art. 4.Dos **sí** lo topa.

La base de la deducción es, según el §21, la suma de los dos números con el segundo acotado:

`B = max(in_kind_donation_value, 0) + min(max(cash_donation_value, 0), max(donations_base_limit, 0))`

y sobre esa `B` se aplica una sola vez la escala del 20 % / 25 % sobre 250,00 euros. Los bloques que
siguen van de lo simple a lo compuesto: primero el número 1 solo, luego el tope a cero sobre él, después
el número 2 solo con su tope, y por último la suma de los dos.

### 3.1. Número 1 solo: `cash_donation_value = $0.00` y tope holgado

Con la cantidad dineraria a cero y un tope holgado, `B` es exactamente el valor de los bienes donados.
Son los casos que fijan la escala del número 1 sin que el tope intervenga.

### 21. Valor de `$0.00`

`B = 0,00` → 20 % × 0,00 = 0,00; resto 0,00 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Zero_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Zero_Value:
  # B = 0,00 + min(0,00; 100.000,00) = 0,00 → 0,20 × 0,00 = 0,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 22. Un céntimo de valor: `$0.01`

`B = 0,01` → 20 % × 0,01 = 0,002 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_One_Cent_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_One_Cent_Value:
  # B = 0,01. 0,20 × 0,01 = 0,002 → 0,00.
  definition result.in_kind_donation_value equals $0.01
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 23. Frontera del umbral por debajo: `$249.99`

`B = 249,99` → 20 % × 249,99 = 49,998 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Below_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Below_Threshold:
  # B = 249,99. 0,20 × 249,99 = 49,998 → 50,00.
  definition result.in_kind_donation_value equals $249.99
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.00
```

### 24. Umbral exacto: `$250.00`

`B = 250,00` → 20 % × 250,00 = 50,00; resto 0,00 → `$50.00` (el límite es del tramo inferior).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Exactly_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Exactly_Threshold:
  # B = 250,00. 0,20 × 250,00 = 50,00; resto 0,00.
  definition result.in_kind_donation_value equals $250.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.00
```

### 25. Frontera del umbral por encima: `$250.01`

`B = 250,01` → 50,00 + 0,25 × 0,01 = 50,0025 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Above_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Above_Threshold:
  # B = 250,01. 50,00 + 0,25 × 0,01 = 50,0025 → 50,00.
  definition result.in_kind_donation_value equals $250.01
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.00
```

### 26. Medio céntimo al alza: `$250.02`

`B = 250,02` → 50,00 + 0,005 = 50,005 → `$50.01`, una sola conversión a `money` (ADR 003 §3.d.1).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Half_Cent_Half_Up:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Half_Cent_Half_Up:
  # B = 250,02. 50,00 + 0,25 × 0,02 = 50,005 → 50,01.
  definition result.in_kind_donation_value equals $250.02
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.01
```

### 27. Los dos tramos: `$1,000.00`

`B = 1.000,00` → 50,00 + 187,50 = `$237.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Both_Brackets:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Both_Brackets:
  # B = 1.000,00. 0,20 × 250,00 + 0,25 × 750,00 = 50,00 + 187,50 = 237,50.
  definition result.in_kind_donation_value equals $1,000.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $237.50
```

### 28. El 25 % exacto: `$1,250.00`

`B = 1.250,00` → 50,00 + 250,00 = `$300.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Twenty_Five_Exact:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Twenty_Five_Exact:
  # B = 1.250,00. 50,00 + 0,25 × 1.000,00 = 300,00.
  definition result.in_kind_donation_value equals $1,250.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $300.00
```

### 29. Valor alto de un bien inventariado: `$5,000.00`

`B = 5.000,00` → 50,00 + 25 % × 4.750,00 = 50,00 + 1.187,50 = `$1,237.50`. Es la donación pura y
simple de un bien del inventario general (número 1), que no lleva tope del 4.Dos.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_High_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_High_Value:
  # B = 5.000,00. 50,00 + 0,25 × 4.750,00 = 50,00 + 1.187,50 = 1.237,50.
  definition result.in_kind_donation_value equals $5,000.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $1,237.50
```

### 30. Valor negativo literal: `-$1,000.00`

`B = max(−1.000,00; 0) + 0,00 = 0,00` → `$0.00`. Evidencia `negative_money`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Negative_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Negative_Value:
  # B = max(-1.000,00; 0) + min(0,00; 100.000,00) = 0,00 → deducción 0,00.
  definition result.in_kind_donation_value equals -$1,000.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 31. Un céntimo negativo: `-$0.01`

`B = max(−0,01; 0) = 0,00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_Negative_One_Cent:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_Negative_One_Cent:
  # B = max(-0,01; 0) = 0,00 → deducción 0,00.
  definition result.in_kind_donation_value equals -$0.01
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 3.2. Número 1 con el tope a `$0.00`: no se recorta

El art. 4.Dos no cita el número 1 de la letra q), así que el tope que acota el número 2 no puede
minorar el valor de los bienes donados. Son los casos que el §21 del ADR manda añadir.

### 32. `$1,000.00` de bienes con el tope a `$0.00`

`B = 1.000,00 + min(0,00; 0,00) = 1.000,00` → 50,00 + 187,50 = `$237.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_In_Kind_Not_Capped:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_In_Kind_Not_Capped:
  # 4.Dos no cita el número 1: tope 0,00 y, sin embargo, 0,20 × 250,00 + 0,25 × 750,00 = 237,50.
  definition result.in_kind_donation_value equals $1,000.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $0.00
  assertion result.heritage_donations_deduction = $237.50
```

### 33. `$5,000.00` de bienes con el tope a `$0.00`

`B = 5.000,00` → 50,00 + 1.187,50 = `$1,237.50`: el tope a cero no deja ni un céntimo de la escala del
número 1 sin devengar.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ1_High_Value_Not_Capped:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ1_High_Value_Not_Capped:
  # Tope 0,00 e inaplicable al número 1: 50,00 + 0,25 × 4.750,00 = 1.237,50.
  definition result.in_kind_donation_value equals $5,000.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $0.00
  assertion result.heritage_donations_deduction = $1,237.50
```

### 3.3. Número 2 solo: `in_kind_donation_value = $0.00`

Aquí el tope del art. 4.Dos **sí** opera: el número 2 de la letra q) está en la lista literal del
párrafo. Con el valor de los bienes a cero, `B = min(max(cash_donation_value, 0),
max(donations_base_limit, 0))`, y el tope se aplica **antes** de la escala, no después.

### 34. Cantidad dineraria de `$0.00`

`B = min(0,00; 100.000,00) = 0,00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Zero_Cash:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Zero_Cash:
  # B = min(0,00; 100.000,00) = 0,00 → 0,20 × 0,00 = 0,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 35. Tope igual a la cantidad: `$1,000.00`

`B = min(1.000,00; 1.000,00) = 1.000,00` → 50,00 + 187,50 = `$237.50`. Control de que el `min` no
desplaza el importe cuando el tope se alcanza justo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Equals_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Equals_Value:
  # B = min(1.000,00; 1.000,00) = 1.000,00 → 50,00 + 187,50 = 237,50.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.heritage_donations_deduction = $237.50
```

### 36. Tope operativo a mitad de camino: `$500.00`

`B = min(1.000,00; 500,00) = 500,00` → 50,00 + 25 % × 250,00 = 50,00 + 62,50 = `$112.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Halves_The_Base:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Halves_The_Base:
  # B = min(1.000,00; 500,00) = 500,00. 50,00 + 0,25 × 250,00 = 112,50.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $500.00
  assertion result.heritage_donations_deduction = $112.50
```

### 37. Tope exactamente en el umbral: `$250.00`

`B = min(1.000,00; 250,00) = 250,00` → 20 % × 250,00 = `$50.00`: el tope deja la base justo en el
límite del primer tramo y el segundo no se abre.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_At_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_At_Threshold:
  # B = min(1.000,00; 250,00) = 250,00 → 0,20 × 250,00 = 50,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $250.00
  assertion result.heritage_donations_deduction = $50.00
```

### 38. Tope un céntimo por debajo del umbral: `$249.99`

`B = min(1.000,00; 249,99) = 249,99` → 20 % × 249,99 = 49,998 → `$50.00`. El tope también tiene su
frontera: un céntimo menos de base no cambia el resultado porque el redondeo final lo absorbe.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Below_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Below_Threshold:
  # B = min(1.000,00; 249,99) = 249,99 → 0,20 × 249,99 = 49,998 → 50,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $249.99
  assertion result.heritage_donations_deduction = $50.00
```

### 39. Tope un céntimo por encima del umbral: `$250.01`

`B = min(1.000,00; 250,01) = 250,01` → 50,00 + 25 % × 0,01 = 50,0025 → `$50.00`. El caso se aparta
del 38 en la base y no en el resultado: fija que el tope entra en la escala sin redondearse antes.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Above_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Above_Threshold:
  # B = min(1.000,00; 250,01) = 250,01 → 50,00 + 0,0025 = 50,0025 → 50,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $250.01
  assertion result.heritage_donations_deduction = $50.00
```

### 40. Tope a `$0.00`: la deducción del número 2 es nula

`B = min(1.000,00; 0,00) = 0,00` → `$0.00`. Es la mitad «con tope» del tercer caso de control del
ADR 005 §21; la otra mitad (el número 1 a cero) es el caso 47, y el resultado conjunto también es nulo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Zero_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Zero_Limit:
  # B = min(1.000,00; 0,00) = 0,00 → deducción 0,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $0.00
  assertion result.heritage_donations_deduction = $0.00
```

### 41. Tope negativo: suelo en `$0.00`

`B = min(1.000,00; max(−100,00; 0)) = 0,00` → `$0.00`. Un tope negativo es dato imposible del llamador
y no puede producir una deducción negativa (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Negative_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Negative_Limit:
  # Tope -100,00 → B = 0,00 → deducción 0,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals -$100.00
  assertion result.heritage_donations_deduction = $0.00
```

### 42. Cantidad dineraria negativa: `-$1,000.00`

`B = 0,00 + min(max(−1.000,00; 0); 100.000,00) = 0,00` → `$0.00`. Evidencia `negative_money`: el
número 2 no puede devengar una deducción negativa.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Negative_Cash:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Negative_Cash:
  # Cantidad -1.000,00 → B = 0,00 → deducción 0,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals -$1,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 43. Tope con fracción de céntimo: `$999.99`

`B = min(1.000,00; 999,99) = 999,99` → 50,00 + 25 % × 749,99 = 50,00 + 187,4975 = 237,4975 →
`$237.50` con una sola conversión; truncar el segundo tramo daría 187,49 y el total `$237.49`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_With_Fraction:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_With_Fraction:
  # B = 999,99. 50,00 + 0,25 × 749,99 = 50,00 + 187,4975 = 237,4975 → 237,50.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $999.99
  assertion result.heritage_donations_deduction = $237.50
```

### 44. El tope sobre una base que ya estaba por debajo del umbral: `$300.00` con tope `$250.01`

`B = min(300,00; 250,01) = 250,01` → 50,00 + 25 % × 0,01 = 50,0025 → `$50.00`. El tope se aplica
antes de la escala, no después: recortar la deducción una vez calculada sobre 300,00 (75,00) daría otra
cifra.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Applied_Before_Scale:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Applied_Before_Scale:
  # B = min(300,00; 250,01) = 250,01 → 50,00 + 0,0025 = 50,0025 → 50,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $300.00
  definition result.donations_base_limit equals $250.01
  assertion result.heritage_donations_deduction = $50.00
```

### 45. El medio céntimo lo corta el tope: `$250.02` con tope `$250.00`

`B = min(250,02; 250,00) = 250,00` → 20 % × 250,00 = `$50.00`: el medio céntimo del caso 26 desaparece
porque lo recorta el tope, no porque cambie el redondeo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Cuts_Half_Cent:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ2_Limit_Cuts_Half_Cent:
  # B = min(250,02; 250,00) = 250,00 → 0,20 × 250,00 = 50,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $250.02
  definition result.donations_base_limit equals $250.00
  assertion result.heritage_donations_deduction = $50.00
```

### 3.4. Los dos números a la vez: la escala se aplica una sola vez sobre la suma

El §21 del ADR fija la operación: `B = in_kind_donation_value + min(cash_donation_value,
donations_base_limit)`, en `decimal`, y **una** escala de 20 % / 25 % sobre esa suma. Aplicar la escala
a cada número por separado (dos veces el tramo del 20 %) daría otra cifra en el caso 51, y el tercer
caso de control del §21 es el que fija el cero.

### 46. Tercer caso de control del §21: `1.000,00` + `1.000,00` con tope `500,00` → `$362.50`

`B = 1.000,00 + min(1.000,00; 500,00) = 1.500,00` → 50,00 + 25 % × 1.250,00 = 50,00 + 312,50 =
`$362.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Adr521_Control_Case:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Adr521_Control_Case:
  # ADR 005 §21: B = 1.000,00 + min(1.000,00; 500,00) = 1.500,00.
  # 0,20 × 250,00 + 0,25 × 1.250,00 = 50,00 + 312,50 = 362,50.
  definition result.in_kind_donation_value equals $1,000.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $500.00
  assertion result.heritage_donations_deduction = $362.50
```

### 47. Cuarto caso de control del §21: `0,00` + `1.000,00` con tope `0,00` → `$0.00`

`B = 0,00 + min(1.000,00; 0,00) = 0,00` → `$0.00`. Es el caso opuesto al 32: allí el tope a cero no
recorta porque el número 1 no está topado; aquí la única entrada positiva es del número 2 y el tope la
anula entera.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Adr521_Zero_Control_Case:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Adr521_Zero_Control_Case:
  # ADR 005 §21: B = 0,00 + min(1.000,00; 0,00) = 0,00 → deducción 0,00.
  definition result.in_kind_donation_value equals $0.00
  definition result.cash_donation_value equals $1,000.00
  definition result.donations_base_limit equals $0.00
  assertion result.heritage_donations_deduction = $0.00
```

### 48. La suma, ambos números positivos y sin tope operativo: `200,00` + `100,00` → `$62.50`

`B = 200,00 + min(100,00; 100.000,00) = 300,00` → 50,00 + 25 % × 50,00 = 50,00 + 12,50 = `$62.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Sum_Both_Values:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Sum_Both_Values:
  # B = 200,00 + 100,00 = 300,00. 50,00 + 0,25 × 50,00 = 62,50.
  definition result.in_kind_donation_value equals $200.00
  definition result.cash_donation_value equals $100.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $62.50
```

### 49. La suma cruza el umbral exacto: `249,99` + `0,01` → `$50.00`

`B = 249,99 + min(0,01; 0,01) = 250,00` → 20 % × 250,00 = `$50.00`. Ninguna de las dos entradas alcanza
el umbral por separado: la suma es la que lo toca, y el tramo del 25 % sigue sin abrirse porque el
límite pertenece al tramo inferior (ADR 003 §1.2).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Sum_At_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Sum_At_Threshold:
  # B = 249,99 + min(0,01; 0,01) = 250,00 → 0,20 × 250,00 = 50,00.
  definition result.in_kind_donation_value equals $249.99
  definition result.cash_donation_value equals $0.01
  definition result.donations_base_limit equals $0.01
  assertion result.heritage_donations_deduction = $50.00
```

### 50. La suma un céntimo por encima del umbral: `250,00` + `0,01` → `$50.00`

`B = 250,00 + min(0,01; 0,01) = 250,01` → 50,00 + 25 % × 0,01 = 50,0025 → `$50.00`. La base agregada es
la que abre el tramo del 25 %, no cada entrada por su lado.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Sum_Above_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Sum_Above_Threshold:
  # B = 250,00 + min(0,01; 0,01) = 250,01 → 50,00 + 0,0025 = 50,0025 → 50,00.
  definition result.in_kind_donation_value equals $250.00
  definition result.cash_donation_value equals $0.01
  definition result.donations_base_limit equals $0.01
  assertion result.heritage_donations_deduction = $50.00
```

### 51. Una sola escala sobre la suma: `250,00` + `250,00` → `$112.50`

`B = 250,00 + min(250,00; 100.000,00) = 500,00` → 50,00 + 25 % × 250,00 = 50,00 + 62,50 = `$112.50`.
Es el caso que discrimina el recongelado: aplicar la escala a cada número por separado abriría dos
tramos del 20 %, 50,00 + 50,00 = `$100.00`, y la escala del BOE se abriría dos veces para una sola
deducción.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Scale_Over_Sum_Once:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Scale_Over_Sum_Once:
  # B = 250,00 + 250,00 = 500,00. Una sola escala: 0,20 × 250,00 + 0,25 × 250,00 = 112,50.
  definition result.in_kind_donation_value equals $250.00
  definition result.cash_donation_value equals $250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $112.50
```

### 52. Tope operativo sobre una suma pequeña: `100,00` + `100,00` con tope `50,00` → `$30.00`

`B = 100,00 + min(100,00; 50,00) = 150,00` → 20 % × 150,00 = `$30.00`. El tope solo recorta el segundo
sumando y la escala se aplica una vez sobre el total acotado.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Sum_Small_With_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Sum_Small_With_Limit:
  # B = 100,00 + min(100,00; 50,00) = 150,00 → 0,20 × 150,00 = 30,00.
  definition result.in_kind_donation_value equals $100.00
  definition result.cash_donation_value equals $100.00
  definition result.donations_base_limit equals $50.00
  assertion result.heritage_donations_deduction = $30.00
```

## 4. `ValenciaHeritageConservationDeduction` — art. 4.Uno.q), número 3

Aquí el tope del art. 4.Dos también aplica: el número 3 de la letra q está en la lista literal del
párrafo. La base de la deducción es `min(max(conservation_amount, 0), max(donations_base_limit, 0))` y
sobre ella se aplica la escala 20 % / 25 % de 250,00 euros. El recongelado del §21 no cambia nada en
este scope: sus entradas son las mismas y el tope se aplica antes de la escala.

### 61. Cantidad destinada de `$0.00`

`B = 0,00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Zero_Amount:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Zero_Amount:
  # B = min(0,00; 100.000,00) = 0,00 → 0,20 × 0,00 = 0,00.
  definition result.conservation_amount equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $0.00
```

### 62. Un céntimo destinado: `$0.01`

`B = 0,01` → 20 % × 0,01 = 0,002 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_One_Cent_Amount:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_One_Cent_Amount:
  # B = 0,01. 0,20 × 0,01 = 0,002 → 0,00.
  definition result.conservation_amount equals $0.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $0.00
```

### 63. Frontera por debajo del umbral: `$249.99`

`B = 249,99` → 20 % × 249,99 = 49,998 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Below_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Below_Threshold:
  # B = 249,99. 0,20 × 249,99 = 49,998 → 50,00.
  definition result.conservation_amount equals $249.99
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $50.00
```

### 64. Umbral exacto: `$250.00`

`B = 250,00` → 50,00 + 0,00 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Exactly_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Exactly_Threshold:
  # B = 250,00. 0,20 × 250,00 = 50,00; resto 0,00.
  definition result.conservation_amount equals $250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $50.00
```

### 65. Frontera por encima del umbral: `$250.01`

`B = 250,01` → 50,00 + 0,0025 = 50,0025 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Above_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Above_Threshold:
  # B = 250,01. 50,00 + 0,25 × 0,01 = 50,0025 → 50,00.
  definition result.conservation_amount equals $250.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $50.00
```

### 66. Medio céntimo al alza: `$250.02`

`B = 250,02` → 50,00 + 0,005 = 50,005 → `$50.01`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Half_Cent_Half_Up:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Half_Cent_Half_Up:
  # B = 250,02. 50,00 + 0,005 = 50,005 → 50,01.
  definition result.conservation_amount equals $250.02
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $50.01
```

### 67. Los dos tramos sin tope operativo: `$1,000.00`

`B = 1.000,00` (tope holgado) → 50,00 + 187,50 = `$237.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Both_Brackets:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Both_Brackets:
  # B = 1.000,00. 0,20 × 250,00 + 0,25 × 750,00 = 237,50.
  definition result.conservation_amount equals $1,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $237.50
```

### 68. El 25 % exacto: `$1,250.00`

`B = 1.250,00` → 50,00 + 250,00 = `$300.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Twenty_Five_Exact:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Twenty_Five_Exact:
  # B = 1.250,00. 50,00 + 0,25 × 1.000,00 = 300,00.
  definition result.conservation_amount equals $1,250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $300.00
```

### 69. Tope operativo a mitad de camino: tope `$500.00`

`B = min(1.000,00; 500,00) = 500,00` → 50,00 + 25 % × 250,00 = 50,00 + 62,50 = `$112.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Halves_The_Base:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Halves_The_Base:
  # B = min(1.000,00; 500,00) = 500,00. 50,00 + 0,25 × 250,00 = 112,50.
  definition result.conservation_amount equals $1,000.00
  definition result.donations_base_limit equals $500.00
  assertion result.heritage_conservation_deduction = $112.50
```

### 70. Tope exactamente en el umbral: `$250.00`

`B = min(1.000,00; 250,00) = 250,00` → 20 % × 250,00 = `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Limit_At_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Limit_At_Threshold:
  # B = min(1.000,00; 250,00) = 250,00 → 0,20 × 250,00 = 50,00.
  definition result.conservation_amount equals $1,000.00
  definition result.donations_base_limit equals $250.00
  assertion result.heritage_conservation_deduction = $50.00
```

### 71. Tope un céntimo por debajo del umbral: `$249.99`

`B = min(1.000,00; 249,99) = 249,99` → 20 % × 249,99 = 49,998 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Below_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Below_Threshold:
  # B = min(1.000,00; 249,99) = 249,99 → 0,20 × 249,99 = 49,998 → 50,00.
  definition result.conservation_amount equals $1,000.00
  definition result.donations_base_limit equals $249.99
  assertion result.heritage_conservation_deduction = $50.00
```

### 72. Tope un céntimo por encima del umbral: `$250.01`

`B = min(300,00; 250,01) = 250,01` → 50,00 + 25 % × 0,01 = 50,0025 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Above_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Above_Threshold:
  # B = min(300,00; 250,01) = 250,01 → 50,00 + 0,0025 = 50,0025 → 50,00.
  definition result.conservation_amount equals $300.00
  definition result.donations_base_limit equals $250.01
  assertion result.heritage_conservation_deduction = $50.00
```

### 73. Tope a `$0.00`: la deducción es nula

`B = min(1.000,00; 0,00) = 0,00` → `$0.00`. Evidencia de límite a cero (`zero_divisor`).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Zero_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Zero_Limit:
  # B = min(1.000,00; 0,00) = 0,00 → deducción 0,00.
  definition result.conservation_amount equals $1,000.00
  definition result.donations_base_limit equals $0.00
  assertion result.heritage_conservation_deduction = $0.00
```

### 74. Tope negativo: suelo en `$0.00`

`B = min(1.000,00; max(−100,00; 0)) = 0,00` → `$0.00`. Un tope negativo es dato imposible del llamador
y no puede producir una deducción negativa (ADR 003 §4.1).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Negative_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Negative_Limit:
  # Tope -100,00 → B = 0,00 → deducción 0,00.
  definition result.conservation_amount equals $1,000.00
  definition result.donations_base_limit equals -$100.00
  assertion result.heritage_conservation_deduction = $0.00
```

### 75. Cantidad destinada negativa: `-$500.00`

`B = min(max(−500,00; 0); 100.000,00) = 0,00` → `$0.00`. Evidencia `negative_money`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Negative_Amount:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Negative_Amount:
  # Cantidad -500,00 → B = 0,00 → deducción 0,00.
  definition result.conservation_amount equals -$500.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_conservation_deduction = $0.00
```

### 76. Base diminuta con tope holgado: `$10.00`

`B = 10,00` → 20 % × 10,00 = 2,00 → `$2.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Small_Amount:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Small_Amount:
  # B = 10,00 → 0,20 × 10,00 = 2,00.
  definition result.conservation_amount equals $10.00
  definition result.donations_base_limit equals $100.00
  assertion result.heritage_conservation_deduction = $2.00
```

### 77. Tope con fracción de céntimo: `$999.99`

`B = min(1.000,00; 999,99) = 999,99` → 50,00 + 25 % × 749,99 = 50,00 + 187,4975 = 237,4975 →
`$237.50` con una sola conversión; truncar el segundo tramo daría `$237.49`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Limit_With_Fraction:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Limit_With_Fraction:
  # B = 999,99. 50,00 + 0,25 × 749,99 = 50,00 + 187,4975 = 237,4975 → 237,50.
  definition result.conservation_amount equals $1,000.00
  definition result.donations_base_limit equals $999.99
  assertion result.heritage_conservation_deduction = $237.50
```

### 78. El tope no se lee como tipo: `$250.02` de base con tope `$250.00`

`B = min(250,02; 250,00) = 250,00` → 20 % × 250,00 = `$50.00`: el medio céntimo del caso 66 desaparece
porque lo recorta el tope.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Cuts_Half_Cent:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Cuts_Half_Cent:
  # B = min(250,02; 250,00) = 250,00 → 0,20 × 250,00 = 50,00.
  definition result.conservation_amount equals $250.02
  definition result.donations_base_limit equals $250.00
  assertion result.heritage_conservation_deduction = $50.00
```

## 5. Cobertura de fronteras y de clases de entrada

### 5.1. Umbral de `$250.00` (el único umbral en euros del ticket)

| Scope | `u - 0,01` = `$249.99` | `u` = `$250.00` | `u + 0,01` = `$250.01` |
| :--- | :--- | :--- | :--- |
| `ValenciaEcologicalDonationsDeduction` | caso 03 | caso 04 | caso 05 |
| `ValenciaHeritageDonationsDeduction` (número 1) | caso 23 | caso 24 | caso 25 |
| `ValenciaHeritageDonationsDeduction` (número 2, vía tope) | caso 38 | caso 37 | caso 39 |
| `ValenciaHeritageDonationsDeduction` (suma de los dos números) | caso 49 | caso 49 | caso 50 |
| `ValenciaHeritageConservationDeduction` | caso 63 | caso 64 | caso 65 |
| `ValenciaHeritageConservationDeduction` (vía tope) | caso 71 | caso 70 | caso 72 |

El otro punto céntrico del umbral, el medio céntimo exacto que solo distingue redondear de truncar, se
prueba en 06, 26 y 66 (`$250.02` → `$50.01`). El suelo se prueba en `$0.00` (01, 21, 34, 61) y en
`$0.01` (02, 22, 62).

### 5.2. Los tipos del 20 % y del 25 %

No son umbrales con tope sino los dos tipos de una escala de dos tramos, así que se fijan con valores
exactos: el 20 % en 03/04/05 (23/24/25, 63/64/65) y el 25 % en `$1,250.00`, donde el segundo tramo da
`$250.00` sin fracción de céntimo (08, 28, 68).

### 5.3. Casos de control obligatorios del ADR 005 §21

| Fila de la tabla del §21 | Caso de este fichero |
| :--- | :--- |
| Letra p): 1.000,00 → 237,50 | caso 12 |
| Letra q): número 1 = 1.000,00, número 2 = 1.000,00, tope 500,00 → 362,50 | caso 46 |
| Letra q): número 1 = 0,00, número 2 = 1.000,00, tope 0,00 → 0,00 | caso 47 |
| Número 1 con el tope a 0,00 que no se recorta | casos 32 y 33 |

### 5.4. Clases de borde

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `-$1,000.00` (10, 30, 42), `-$0.01` (11, 31), `-$500.00` (75), y los topes negativos `-$100.00` (41, 74) |
| `zero_divisor` | `donations_base_limit` a `$0.00` en 32, 33, 40, 47 y 73, que es el término que acota la base antes de multiplicar |
| `empty_and_singleton_list` | no aplica: la `catala-metadata` congelada no declara ninguna lista de entrada |
| `boundary_dates` | no aplica: la `catala-metadata` congelada no declara ninguna fecha de entrada |

Los tres scopes tampoco reciben tramos de escala autonómica ni cuota íntegra: la escala y su columna
«cuota íntegra» se prueban en el ticket de escala de la comunidad, y el coeficiente del art. 4.Dos en
el ticket que publica `donations_base_limit`. Aquí ese valor entra ya resuelto por el llamador, y por
eso no hay ninguna frontera de 54.000 / 60.000 / 72.000 / 78.000 que probar.

## 6. Dudas que quedan

El recongelado del ADR 005 §21 cierra las dos dudas que este fichero documentaba en su primera versión:

1. **La letra p) no lleva el tope del art. 4.Dos** (§21, primer punto). La `catala-metadata` deja de
   darle `donations_base_limit` y sus casos son los 12 y 13. **Resuelta.**
2. **Los números 1 y 2 de la letra q) tienen régimen distinto** (§21, segundo punto). La spec los
   separa en `in_kind_donation_value` y `cash_donation_value`, y solo el segundo se acota; sus casos
   son del 32 al 52. **Resuelta.**

Queda una duda de contrato, heredada y no resuelta por el §21: el coeficiente del art. 4.Dos llega ya
aplicado en `donations_base_limit`. Este ticket no modela las fórmulas de las líneas 764-766; si el
ticket que la publica (W2-CV-14) la entrega como tope en euros sin el coeficiente, el resultado del
4.Uno.q).2 y del 4.Uno.q).3 se apartará del 4.Dos sin que este módulo pueda saberlo. Duda documental,
no de esta implementación.
