> Using Valencia_ecological_and_heritage_donations

# Tests (Oracle) — W2-CV-13 Donaciones con finalidad ecológica y al patrimonio cultural valenciano (art. 4.Uno.p, q)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado y de
la `catala-metadata` congelada, con la aritmética escrita al lado de cada caso, y no procede de ninguna
ejecución del módulo (`AGENTS.md` §5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests:
si un caso falla, el hallazgo es que la implementación o la especificación congelada no reproducen el
BOE, y se escala con el cierre JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letras p) y q)** (líneas
508-524) y **artículo 4, apartado Dos** (línea 772, con el párrafo del coeficiente en las líneas
764-766). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`f952cc57a78aa221ee5443b70d4ea8ac09486652ddd48a7cb15e44732916744b`.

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

## 1. Las dos operaciones que el texto autoriza, y la que no autoriza

De los tres preceptos se deducen exactamente dos operaciones y un reparto de papeles:

1. **La escala de dos tramos de cada letra.** «El 20 por ciento para los primeros 250 euros y el 25 por
   ciento para el resto». Con una base `B` ya acotada:

   `deducción = 0,20 × min(B, 250,00) + 0,25 × max(B − 250,00; 0)`

   El umbral de `250,00` euros es el mismo en las tres letras, y el límite pertenece al tramo inferior
   (ADR 003 §1.2): con `B = 250,00` exactos, los 250,00 se gravan al 20 % y el tramo del 25 % no se
   abre. La suma se arrastra en `decimal` y se convierte a `money` **una sola vez** (ADR 003 §3.d.1):
   redondear cada tramo por separado desplaza el céntimo, que es precisamente lo que discrimina el caso
   06 de cada bloque.
2. **El suelo en `$0`.** Ninguna de las tres deducciones puede ser negativa (ADR 003 §4.1): una
   donación negativa (dato imposible del llamador) o un tope negativo no pueden producir una deducción
   negativa que sume en la cuota.
3. **El tope del art. 4.Dos, que la spec congelada entrega como `donations_base_limit`, y que el texto
   solo impone a una parte de estas letras.** El párrafo dice literalmente «la base de las deducciones
   a las que se refieren **los números 2 y 3 de la letra q**, la letra r y la letra s». No menciona la
   letra p) ni el número 1 de la letra q. Este fichero lo aplica así:

   | Scope | Precepto | Tope del 4.Dos | Base de la deducción |
   | :--- | :--- | :--- | :--- |
   | `ValenciaEcologicalDonationsDeduction` | 4.Uno.p) | **no** | `max(donation_amount, 0)` |
   | `ValenciaHeritageDonationsDeduction` | 4.Uno.q).1 y q).2 | **solo al número 2** | `min(donation_value, tope)` en el 2; el valor donado en el 1 |
   | `ValenciaHeritageConservationDeduction` | 4.Uno.q).3 | **sí** | `min(conservation_amount, max(donations_base_limit, 0))` |

   De ahí que **el bloque ecológico fije `donations_base_limit` en importes grandes salvo en los casos
   12 y 13, que son los que prueban que la letra p) no está topada**, y de que el bloque de donaciones
   al patrimonio use topes holgados: la spec congelada da una sola entrada `donations_base_limit` para
   un scope que cubre dos números con régimen distinto, y ese reparto no lo puede decidir el Oracle
   (§6, duda 1). El bloque del número 3 sí prueba el tope en todas sus posiciones, porque ahí el texto
   no deja margen.

Las tres `internal` de cada scope (`first_bracket_amount`, `remaining_bracket_amount` y la base
deducible) no son accesibles desde un subscope: se comprueban **a través de la salida**, que es lo
único que ve el consumidor.

## 2. `ValenciaEcologicalDonationsDeduction` — art. 4.Uno.p)

### 01. Donación de `$0.00`: suelo y tramo inferior a la vez

`B = 0,00` → 20 % × 0,00 = 0,00; resto 0,00 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Zero_Donation:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Zero_Donation:
  # B = min(0,00; tope) = 0,00. 0,20 × 0,00 = 0,00. Deducción 0,00.
  definition result.donation_amount equals $0.00
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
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
  definition result.donations_base_limit equals $100,000.00
  assertion result.ecological_donations_deduction = $0.00
```

### 12. El art. 4.Dos no topa la letra p): tope a `$0.00`

El párrafo final del 4.Dos limita «los números 2 y 3 de la letra q, la letra r y la letra s». La letra
p) no está en esa lista, así que la entrada `donations_base_limit` **no acota** esta deducción: con
`B = 1.000,00` y el tope a 0,00 la deducción sigue siendo `$237.50`. Es el caso que separa la lectura
literal del BOE de una spec que aplicara el tope a las tres letras (§6, duda 1).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Base_Limit_Not_Applicable:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Base_Limit_Not_Applicable:
  # 4.Dos no cita la letra p): tope 0,00 y, sin embargo, 0,20 × 250,00 + 0,25 × 750,00 = 237,50.
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals $0.00
  assertion result.ecological_donations_deduction = $237.50
```

### 13. Tope negativo en la letra p): tampoco resta

Misma lectura con el tope negativo: `-$500.00` de tope no puede producir una deducción negativa ni
minorar la del 4.Uno.p). `B = 1.000,00` → `$237.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Negative_Base_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Negative_Base_Limit:
  # Tope -500,00: fuera de dominio y, además, inaplicable a la letra p). Deducción 237,50.
  definition result.donation_amount equals $1,000.00
  definition result.donations_base_limit equals -$500.00
  assertion result.ecological_donations_deduction = $237.50
```

### 14. Los dos ceros: donación y tope

`B = 0,00` y tope `$0.00` → `$0.00`, con el suelo y el tramo inferior alineados.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoP_Zero_Donation_And_Zero_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaEcologicalDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoP_Zero_Donation_And_Zero_Limit:
  # Donación 0,00 y tope 0,00 → 0,20 × 0,00 = 0,00.
  definition result.donation_amount equals $0.00
  definition result.donations_base_limit equals $0.00
  assertion result.ecological_donations_deduction = $0.00
```

## 3. `ValenciaHeritageDonationsDeduction` — art. 4.Uno.q), números 1 y 2

El texto es el mismo del bloque anterior cambiando «el importe» por «el valor»: la escala de 20 % / 25 %
sobre `250,00` y el mismo suelo. Los topes de este bloque son holgados salvo donde el propio caso lo
pide, por la razón del §1: el número 1 no está topado y el número 2 sí, y la spec congelada no separa
ambos hechos con dos entradas (§6, duda 1).

### 21. Valor de `$0.00`

`V = 0,00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Zero_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Zero_Value:
  # V = 0,00 → 0,20 × 0,00 = 0,00.
  definition result.donation_value equals $0.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 22. Un céntimo de valor: `$0.01`

`V = 0,01` → 20 % × 0,01 = 0,002 → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_One_Cent_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_One_Cent_Value:
  # V = 0,01. 0,20 × 0,01 = 0,002 → 0,00.
  definition result.donation_value equals $0.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 23. Frontera por debajo del umbral: `$249.99`

`V = 249,99` → 20 % × 249,99 = 49,998 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Below_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Below_Threshold:
  # V = 249,99. 0,20 × 249,99 = 49,998 → 50,00.
  definition result.donation_value equals $249.99
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.00
```

### 24. Umbral exacto: `$250.00`

`V = 250,00` → 20 % × 250,00 = 50,00; resto 0,00 → `$50.00` (el límite es del tramo inferior).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Exactly_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Exactly_Threshold:
  # V = 250,00. 0,20 × 250,00 = 50,00; resto 0,00.
  definition result.donation_value equals $250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.00
```

### 25. Frontera por encima del umbral: `$250.01`

`V = 250,01` → 50,00 + 0,25 × 0,01 = 50,0025 → `$50.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Above_Threshold:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Above_Threshold:
  # V = 250,01. 50,00 + 0,0025 = 50,0025 → 50,00.
  definition result.donation_value equals $250.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.00
```

### 26. Medio céntimo al alza: `$250.02`

`V = 250,02` → 50,00 + 0,005 = 50,005 → `$50.01`, una sola conversión a `money` (ADR 003 §3.d.1).

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Half_Cent_Half_Up:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Half_Cent_Half_Up:
  # V = 250,02. 50,00 + 0,005 = 50,005 → 50,01.
  definition result.donation_value equals $250.02
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $50.01
```

### 27. Los dos tramos: `$1,000.00`

`V = 1.000,00` → 50,00 + 187,50 = `$237.50`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Both_Brackets:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Both_Brackets:
  # V = 1.000,00. 0,20 × 250,00 + 0,25 × 750,00 = 50,00 + 187,50 = 237,50.
  definition result.donation_value equals $1,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $237.50
```

### 28. El 25 % exacto: `$1,250.00`

`V = 1.250,00` → 50,00 + 250,00 = `$300.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Twenty_Five_Exact:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Twenty_Five_Exact:
  # V = 1.250,00. 50,00 + 0,25 × 1.000,00 = 300,00.
  definition result.donation_value equals $1,250.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $300.00
```

### 29. Valor alto de un bien inventariado: `$5,000.00`

`V = 5.000,00` → 50,00 + 25 % × 4.750,00 = 50,00 + 1.187,50 = `$1,237.50`. Es el caso de la donación
pura y simple de un bien del inventario general (número 1), que no lleva tope del 4.Dos.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_High_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_High_Value:
  # V = 5.000,00. 50,00 + 0,25 × 4.750,00 = 50,00 + 1.187,50 = 1.237,50.
  definition result.donation_value equals $5,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $1,237.50
```

### 30. Valor negativo literal: `-$1,000.00`

`V = max(−1.000,00; 0) = 0,00` → `$0.00`. Evidencia `negative_money`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Negative_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Negative_Value:
  # V = max(-1.000,00; 0) = 0,00 → deducción 0,00.
  definition result.donation_value equals -$1,000.00
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 31. Un céntimo negativo: `-$0.01`

`V = max(−0,01; 0) = 0,00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Negative_One_Cent:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Negative_One_Cent:
  # V = max(-0,01; 0) = 0,00 → deducción 0,00.
  definition result.donation_value equals -$0.01
  definition result.donations_base_limit equals $100,000.00
  assertion result.heritage_donations_deduction = $0.00
```

### 32. Tope igual al valor: `$1,000.00` de tope y de valor

`V = min(1.000,00; 1.000,00) = 1.000,00` → 50,00 + 187,50 = `$237.50`. El caso es neutral entre las
dos lecturas posibles del tope en este scope y sirve de control de que el `min` no desplaza el importe
cuando el tope se alcanza justo.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Limit_Equals_Value:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Limit_Equals_Value:
  # V = min(1.000,00; 1.000,00) = 1.000,00 → 50,00 + 187,50 = 237,50.
  definition result.donation_value equals $1,000.00
  definition result.donations_base_limit equals $1,000.00
  assertion result.heritage_donations_deduction = $237.50
```

### 33. Los dos ceros: valor y tope

`V = 0,00` con tope `$0.00` → `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ_Donations_Zero_And_Zero_Limit:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageDonationsDeduction
scope Test_Oracle_Valencia_Art4UnoQ_Donations_Zero_And_Zero_Limit:
  # Valor 0,00 y tope 0,00 → 0,20 × 0,00 = 0,00.
  definition result.donation_value equals $0.00
  definition result.donations_base_limit equals $0.00
  assertion result.heritage_donations_deduction = $0.00
```

## 4. `ValenciaHeritageConservationDeduction` — art. 4.Uno.q), número 3

Aquí el tope del art. 4.Dos **sí** aplica: el número 3 de la letra q está en la lista literal del
párrafo. La base de la deducción es `min(max(conservation_amount, 0), max(donations_base_limit, 0))` y
sobre ella se aplica la escala 20 % / 25 % de 250,00 euros.

### 41. Cantidad destinada de `$0.00`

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

### 42. Un céntimo destinado: `$0.01`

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

### 43. Frontera por debajo del umbral: `$249.99`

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

### 44. Umbral exacto: `$250.00`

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

### 45. Frontera por encima del umbral: `$250.01`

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

### 46. Medio céntimo al alza: `$250.02`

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

### 47. Los dos tramos sin tope operativo: `$1,000.00`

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

### 48. El 25 % exacto: `$1,250.00`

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

### 49. Tope operativo a mitad de camino: tope `$500.00`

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

### 50. Tope exactamente en el umbral: `$250.00`

`B = min(1.000,00; 250,00) = 250,00` → 20 % × 250,00 = `$50.00`: el tope deja la base justo en el
límite del primer tramo y el segundo no se abre.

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

### 51. Tope un céntimo por debajo del umbral: `$249.99`

`B = min(1.000,00; 249,99) = 249,99` → 20 % × 249,99 = 49,998 → `$50.00`. El tope también tiene su
frontera: un céntimo menos de base no cambia el resultado porque el redondeo final lo absorbe.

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

### 52. Tope a `$0.00`: la deducción es nula

`B = min(1.000,00; 0,00) = 0,00` → `$0.00`. Evidencia de divisor/límite a cero.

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

### 53. Tope negativo: suelo en `$0.00`

`B = min(1.000,00; max(−100,00; 0)) = 0,00` → `$0.00`. Un tope negativo es dato imposible del
llamador y no puede producir una deducción negativa (ADR 003 §4.1).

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

### 54. Cantidad destinada negativa: `-$500.00`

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

### 55. Base diminuta con tope holgado: `$10.00`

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

### 56. Tope con fracción de céntimo: `$999.99`

`B = min(1.000,00; 999,99) = 999,99` → 50,00 + 25 % × 749,99 = 50,00 + 187,4975 = 237,4975 →
`$237.50` con una sola conversión; truncar el segundo tramo daría 187,49 y el total `$237.49`.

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

### 57. El tope sobre una base que ya estaba por debajo del umbral: `$300.00` con tope `$250.01`

`B = min(300,00; 250,01) = 250,01` → 50,00 + 25 % × 0,01 = 50,0025 → `$50.00`. El tope se aplica
antes de la escala, no después: recortar la deducción una vez calculada sobre 300,00 (75,00) daría
otra cifra.

```catala
#[test]
declaration scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Applied_Before_Scale:
  output result scope Valencia_ecological_and_heritage_donations.ValenciaHeritageConservationDeduction
scope Test_Oracle_Valencia_Art4UnoQ3_Limit_Applied_Before_Scale:
  # B = min(300,00; 250,01) = 250,01 → 50,00 + 0,0025 = 50,0025 → 50,00.
  definition result.conservation_amount equals $300.00
  definition result.donations_base_limit equals $250.01
  assertion result.heritage_conservation_deduction = $50.00
```

### 58. El tope no se lee como tipo: `$250.02` de base con tope `$250.00`

`B = min(250,02; 250,00) = 250,00` → 20 % × 250,00 = `$50.00`: el medio céntimo del caso 46 desaparece
porque lo recorta el tope, no porque cambie el redondeo.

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
| `ValenciaHeritageDonationsDeduction` | caso 23 | caso 24 | caso 25 |
| `ValenciaHeritageConservationDeduction` | caso 43 | caso 44 | caso 45 |

El otro punto céntrico del umbral, el medio céntimo exacto que solo distingue redondear de truncar, se
prueba en 06, 26 y 46 (`$250.02` → `$50.01`). El suelo se prueba en `$0.00` (01, 21, 41) y en `$0.01`
(02, 22, 42).

### 5.2. Los tipos del 20 % y del 25 %

No son umbrales con tope sino los dos tipos de una escala de dos tramos, así que se fijan con valores
exactos: el 20 % en 03/04/05 (23/24/25, 43/44/45) y el 25 % en `$1,250.00`, donde el segundo tramo da
`$250.00` sin fracción de céntimo (08, 28, 48). Los casos 12 y 13 fijan que la escala de la letra p) no
lleva el tope del art. 4.Dos.

### 5.3. Clases de borde

| Clase | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `-$1,000.00` (10, 30), `-$0.01` (11, 31), `-$500.00` (54), y los topes negativos `-$500.00` (13) y `-$100.00` (53) |
| `zero_divisor` (evidencia extra, no declarada por el ticket) | `donations_base_limit` a `$0.00` en 12, 14, 33 y 52, que es el término que acota la base antes de multiplicar |
| `empty_and_singleton_list` | no aplica: la `catala-metadata` congelada no declara ninguna lista de entrada |
| `boundary_dates` | no aplica: la `catala-metadata` congelada no declara ninguna fecha de entrada |

Los tres scopes tampoco reciben tramos de escala autonómica ni cuota íntegra: la escala y su columna
«cuota íntegra» se prueban en el ticket de escala de la comunidad, y el coeficiente del art. 4.Dos en
el ticket que publica `donations_base_limit`. Aquí ese valor entra ya resuelto por el llamador, y por
eso no hay ninguna frontera de 54.000 / 60.000 / 72.000 / 78.000 que probar.

## 6. Dudas abiertas que este fichero no puede cerrar solo

1. **La spec congelada aplica a las tres letras un tope que el art. 4.Dos limita a dos números.** El
   párrafo final del 4.Dos dice «los números 2 y 3 de la letra q, la letra r y la letra s»: no cita la
   letra p) ni el número 1 de la letra q). La `catala-metadata` declara `donations_base_limit` en los
   tres scopes y su comentario dice, para el ecológico, «la base de esta deducción no puede superar el
   30 por cien de la base liquidable». Si el módulo recorta con esa entrada la deducción de la letra p)
   o la del número 1 de la letra q), este fichero lo detecta en los casos 12 y 13. La duda no se cierra
   sin un ADR: hace falta decidir si la letra p) y el número 1 ignoran la entrada, y si el scope del
   patrimonio necesita dos entradas para separar el número 1 (sin tope) del número 2 (con tope).
2. **El reparto de la letra q) entre dos números con régimen distinto.** `ValenciaHeritageDonationsDeduction`
   cubre los números 1 y 2 con una sola entrada `donation_value` y un solo tope. El texto somete al
   tope solo el número 2, de modo que un mismo `donation_value` puede ser una donación de bien (número
   1, sin tope) o una cantidad dineraria para conservar bienes (número 2, con tope). Mientras la spec no
   separe ambos supuestos, este fichero deja el tope holgado en ese bloque (casos 21 a 31) y solo lo
   pone en el caso 32, donde es neutral.
3. **El coeficiente del 4.Dos llega ya aplicado, y la spec no dice cómo.** Este ticket no modela las
   fórmulas de las líneas 764-766: `donations_base_limit` entra resuelta. Si el ticket que la publica
   (W2-CV-14) la entrega como tope en euros sin el coeficiente, el resultado del 4.Uno.q).3 se apartará
   del 4.Dos sin que este módulo pueda saberlo. Duda documental, no de esta implementación.
