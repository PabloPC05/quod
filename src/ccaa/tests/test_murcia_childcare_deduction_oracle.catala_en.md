> Using Murcia_childcare_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-MU-06 Deducción por gastos de guardería del primer ciclo de educación infantil (Murcia, art. 1.Tres)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §2, fila 4, y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla,
el hallazgo es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con
el cierre JSON del ticket sin tocar la cifra del caso.

Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (`BOE-A-2011-10542`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), **artículo 1.Tres** (líneas 213-228). La interfaz que se
prueba es la `catala-metadata` congelada por el Planner en `docs/wave2_backlog/murcia.json`, huella
`9ab2bda06ed3e88a28ccd0a46bb32e6bb4ad1c08bb7690d7e8ec5330b9d3db48`.

La puerta de este fichero es `clerk typecheck` sobre esa `catala-metadata`: el ticket corre en
paralelo al Coder sobre un esqueleto sin lógica, así que `clerk test` fallaría por construcción y no
es criterio de entrega. El cruce de estos escenarios contra la implementación lo hace la auditoría
*streaming* al juntar las dos ramas.

## 0. Texto del artículo (cita literal)

```text
Tres. Deducción por gastos de guardería.

De acuerdo con lo establecido en el artículo 46.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece una deducción autonómica por gastos de guardería, con las siguientes condiciones:

1\. Los contribuyentes podrán deducir el 20 por 100 de las cantidades satisfechas por gastos educativos originados durante el período impositivo por los hijos o descendientes por los que tengan derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio, correspondientes a la etapa de Primer Ciclo de Educación Infantil a que se refiere el artículo 14.1 de la Ley Orgánica 2/2006, de 3 de mayo, de Educación, cursada en centros autorizados e inscritos por la Consejería competente en materia de educación.

2\. La base de deducción estará constituida por las cantidades satisfechas por los conceptos de custodia, alimentación y adquisición de vestuario de uso exclusivo escolar. A estos efectos las cantidades satisfechas a guarderías y centros de educación infantil por la preinscripción y matrícula de dichos menores se considerarán gastos de custodia. Dicha base de deducción se minorará en el importe de las becas y ayudas obtenidas de cualquier Administración Pública que cubran todos o parte de los gastos citados.

3\. La cantidad a deducir no excederá de 1.000 euros por cada uno de los hijos o descendientes que generen el derecho a la deducción.

4\. Será requisito para la aplicación de esta deducción que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere la cantidad de 30.000 euros, en declaraciones individuales y 50.000 euros en declaraciones conjuntas.

5\. Solo tendrán derecho a practicar la deducción los contribuyentes que convivan con los menores escolarizados. Cuando el menor conviva con más de un progenitor, tutor o adoptante, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, en caso de que optaran por tributación individual.

6\. Los contribuyentes deberán conservar, durante el plazo máximo de prescripción, las facturas acreditativas de los gastos previstos en el apartado 1.
```

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| 1.Tres.1 | «el 20 por 100 de las cantidades satisfechas» | — (coeficiente fijo) | el tipo no es una entrada: se prueba con la aritmética exacta de cada caso |
| 1.Tres.2 | «La base de deducción estará constituida por las cantidades satisfechas […] se minorará en el importe de las becas» | `childcare_expense` y `public_scholarship_amount` de cada elemento de `descendants` | base del descendiente = gasto − beca, con suelo 0,00 por sumando |
| 1.Tres.1 | «por los hijos o descendientes por los que tengan derecho al mínimo por descendientes» | `descendants` (lista) | lista ya filtrada por el llamador: un elemento por descendiente con derecho |
| 1.Tres.3 | «no excederá de 1.000 euros por cada uno de los hijos o descendientes» | — (tope fijo) | tope por descendiente, no por declaración |
| 1.Tres.4 | «la suma de la base imponible general y de la base imponible del ahorro no supere 30.000 euros […] y 50.000 en declaraciones conjuntas» | `general_tax_base`, `savings_tax_base`, `filing_mode` | umbral sobre la **suma** de las dos bases, inclusivo («no supere») |
| 1.Tres.5 | «el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno» | `taxpayers_sharing_deduction` | el tope de 1.000,00 se divide entre los declarantes con derecho (duda D-15 del fragmento: Manual 2025, 500 euros cada uno) |
| 1.Tres.5 | «en caso de que optaran por tributación individual» | `filing_mode` | el prorrateo no se aplica en conjunta; en conjunta el llamador entrega 1 |

La convivencia con el menor (1.Tres.5, primera frase), la etapa de Primer Ciclo de Educación Infantil
y la inscripción del centro (1.Tres.1) son hechos que acredita el llamador: no son entradas del
`scope` y no se prueban aquí (ADR 003 §4.2).

## 2. Las cuentas a mano

Con `n = taxpayers_sharing_deduction`, `G = general_tax_base`, `S = savings_tax_base` y cada elemento
`i` de `descendants`:

```
  base_i    = max( childcare_expense_i − public_scholarship_amount_i , 0,00 )
  bruto_i   = 20 % × base_i
  tope      = 1.000,00 ÷ max(n, 1)
  sumando_i = min( bruto_i , tope )                       y  sumando_i >= 0,00
  límite    = 30.000,00 si filing_mode = Individual ; 50.000,00 si filing_mode = Joint
  total     = 0,00                    si G + S > límite
            = Σ sumando_i             si G + S <= límite
```

El 20 % se compone en `decimal` y cada sumando se convierte a `money` una sola vez, antes de sumar
(ADR 003 §3.d.1); el tope y el suelo se aplican **por descendiente**, antes de la suma (ADR 003
§4.1). El redondeo de `money` va al céntimo más próximo y **alejándose de cero** (`Fiscal_types`
§4.2), así que 666,666… es 666,67 y 0,002 es 0,00. Los casos de este fichero evitan las mitades
exactas de céntimo salvo donde el texto no deja elección, para que el valor esperado no dependa de
una convención de redondeo sino del BOE.

### 2.1 El 20 por 100 del art. 1.Tres.1

El tipo no es una entrada del `scope`: la frontera «20 %» del backlog se prueba con aritmética exacta
sobre bases que devengan importes redondos y con las dos fronteras de la base (`$0.00`, `$0.01`).

| Base | 20 % × base | Esperado |
| ---: | ---: | ---: |
| 0,00 | 0,00 | $0.00 |
| 0,01 | 0,002 → 0,00 | $0.00 |
| 0,05 | 0,010 → 0,01 | $0.01 |
| 2,50 | 0,50 | $0.50 |
| 1.000,00 | 200,00 | $200.00 |
| 1.234,56 | 246,912 → 246,91 | $246.91 |
| 3.333,35 | 666,67 | $666.67 |

### 2.2 El tope de 1.000,00 euros por descendiente (art. 1.Tres.3)

Fronteras del umbral en el espacio de entrada: el tope se alcanza con una base de 5.000,00. Un céntimo
menos de base deja la deducción un céntimo por debajo del tope; un céntimo más ya no crece.

| Base | 20 % × base | Tope | Esperado |
| ---: | ---: | ---: | ---: |
| 4.999,95 | 999,99 | 1.000,00 | $999.99 |
| 5.000,00 | 1.000,00 | 1.000,00 | $1,000.00 |
| 5.000,05 | 1.000,01 | 1.000,00 | $1,000.00 |
| 10.000,00 | 2.000,00 | 1.000,00 | $1,000.00 |

### 2.3 La minoración por becas y ayudas (art. 1.Tres.2)

La beca reduce la base del **mismo** descendiente y no puede hacerla negativa: con beca igual al gasto
o mayor, el sumando es 0,00 y no resta de los demás descendientes.

| Gasto | Beca | Base | 20 % × base | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 3.000,00 | 1.000,00 | 2.000,00 | 400,00 | $400.00 |
| 3.000,00 | 300,00 | 2.700,00 | 540,00 | $540.00 |
| 3.000,00 | 3.000,00 | 0,00 | 0,00 | $0.00 |
| 3.000,00 | 4.000,00 | −1.000,00 → 0,00 | 0,00 | $0.00 |
| 3.000,00 | 2.999,99 | 0,01 | 0,002 → 0,00 | $0.00 |
| 3.000,00 | 2.999,95 | 0,05 | 0,010 → 0,01 | $0.01 |

### 2.4 El límite de renta del art. 1.Tres.4

«No supere» es `<=`: el umbral pertenece a la banda que **conserva** la deducción. La comparación se
hace sobre la suma `G + S`, no sobre cada base por separado, y el umbral depende de `filing_mode`
(30.000,00 en individual, 50.000,00 en conjunta).

| Modalidad | G | S | G + S | Deducción de base 5.000,00 | Esperado |
| :--- | ---: | ---: | ---: | :--- | ---: |
| Individual | 29.999,99 | 0,00 | 29.999,99 | < 30.000,00 | $1,000.00 |
| Individual | 30.000,00 | 0,00 | 30.000,00 | = 30.000,00 | $1,000.00 |
| Individual | 30.000,01 | 0,00 | 30.000,01 | > 30.000,00 | $0.00 |
| Individual | 20.000,00 | 10.000,00 | 30.000,00 | suma, no bases | $1,000.00 |
| Individual | 20.000,00 | 10.000,01 | 30.000,01 | suma, no bases | $0.00 |
| Individual | 40.000,00 | 0,00 | 40.000,00 | > 30.000,00 | $0.00 |
| Joint | 30.000,00 | 0,00 | 30.000,00 | < 50.000,00 | $1,000.00 |
| Joint | 40.000,00 | 0,00 | 40.000,00 | < 50.000,00 | $1,000.00 |
| Joint | 49.999,99 | 0,00 | 49.999,99 | < 50.000,00 | $1,000.00 |
| Joint | 50.000,00 | 0,00 | 50.000,00 | = 50.000,00 | $1,000.00 |
| Joint | 50.000,01 | 0,00 | 50.000,01 | > 50.000,00 | $0.00 |

### 2.5 El prorrateo del art. 1.Tres.5 (duda D-15)

El Manual 2025 fija el reparto: «cada uno podrá deducir el 20 por 100 del importe satisfecho con un
máximo de 500 euros cada uno, mientras que si solo uno de ellos tuviera derecho a ella podría deducir
el 20 por 100 de lo satisfecho por él con un límite máximo de 1.000 euros». El tope, por tanto, se
divide **por descendiente** y **antes** de acotar el sumando: `1.000,00 ÷ n`.

| `n` | Tope por declarante | Base | 20 % × base | Esperado |
| ---: | ---: | ---: | ---: | ---: |
| 0 (protegido a 1) | 1.000,00 | 5.000,00 | 1.000,00 | $1,000.00 |
| 0 (protegido a 1) | 1.000,00 | 1.000,00 | 200,00 | $200.00 |
| 1 | 1.000,00 | 5.000,00 | 1.000,00 | $1,000.00 |
| 2 | 500,00 | 5.000,00 | 1.000,00 → 500,00 | $500.00 |
| 2 | 500,00 | 2.500,00 | 500,00 | $500.00 |
| 2 | 500,00 | 2.000,00 | 400,00 | $400.00 |
| 3 | 333,3333… | 5.000,00 | 1.000,00 → 333,33 | $333.33 |
| 4 | 250,00 | 5.000,00 | 1.000,00 → 250,00 | $250.00 |
| 5 | 200,00 | 5.000,00 | 1.000,00 → 200,00 | $200.00 |

Que el tope se agote por descendiente y no por declaración lo separan:

| Caso | Descendientes | `n` | Sumandos | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| Dos hijos en el tope | 5.000,00 y 5.000,00 | 1 | 1.000,00 + 1.000,00 | $2,000.00 |
| Tres hijos en el tope | 5.000,00 × 3 | 1 | 1.000,00 × 3 | $3,000.00 |
| Uno en el tope, uno por debajo | 5.000,00 y 1.000,00 | 1 | 1.000,00 + 200,00 | $1,200.00 |
| Dos hijos, tope a la mitad | 5.000,00 y 5.000,00 | 2 | 500,00 + 500,00 | $1,000.00 |
| Beca por descendiente | (3.000,00 − 1.000,00) y (1.000,00 − 0,00) | 1 | 400,00 + 200,00 | $600.00 |

## 3. Casos

Todos los escenarios fijan las cinco entradas del contrato congelado y aseveran
`childcare_deduction`. Los importes negativos son literales (`-$…`) porque la `catala-metadata` no
prohíbe el signo: son datos fuera de dominio que el suelo de 0,00 por sumando absorbe.

### 3.1 Art. 1.Tres.1 — el 20 por 100 de la base

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_A01_Percent_Base_1000_00:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_A01_Percent_Base_1000_00:
  # 20 % × 1.000,00 = 200,00, por debajo del tope de 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_A02_Base_Zero:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_A02_Base_Zero:
  # Frontera inferior del importe: 20 % × 0,00 = 0,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $0.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_A03_Base_One_Cent:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_A03_Base_One_Cent:
  # Frontera $0,01: 20 % × 0,01 = 0,002, que no llega al céntimo y redondea a 0,00
  # (Fiscal_types §4.2, redondeo al céntimo alejándose de cero).
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $0.01 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_A04_Base_Five_Cents:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_A04_Base_Five_Cents:
  # Primer céntimo de deducción: 20 % × 0,05 = 0,010 → 0,01.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $0.05 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_A05_Base_Two_Fifty:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_A05_Base_Two_Fifty:
  # 20 % × 2,50 = 0,50. El tipo del art. 1.Tres.1 es exactamente el 20 por 100: con el 19 %
  # daría 0,48 y con el 21 % daría 0,53.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $2.50 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.50
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_A06_Base_1234_56:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_A06_Base_1234_56:
  # 20 % × 1.234,56 = 246,912 → 246,91 (un solo redondeo al céntimo, ADR 003 §3.d.1).
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,234.56 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_A07_Base_3333_35:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_A07_Base_3333_35:
  # 20 % × 3.333,35 = 666,67 exacto en céntimos: por debajo del tope de 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,333.35 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $666.67
```

### 3.2 Art. 1.Tres.3 — las fronteras del tope de 1.000,00 euros

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_B01_Cap_Minus_Cent:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_B01_Cap_Minus_Cent:
  # Frontera u − 0,01 del tope: 20 % × 4.999,95 = 999,99, un céntimo por debajo del tope.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $4,999.95 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_B02_Cap_At:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_B02_Cap_At:
  # Frontera u del tope: 20 % × 5.000,00 = 1.000,00, exactamente el máximo del art. 1.Tres.3.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_B03_Cap_Plus_Cent:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_B03_Cap_Plus_Cent:
  # Frontera u + 0,01 del tope: 20 % × 5.000,05 = $1,000.01 frente al máximo de 1.000 euros
  # del art. 1.Tres.3, que lo recorta a 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.05 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_B04_Cap_Double:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_B04_Cap_Double:
  # 20 % × 10.000,00 = 2.000,00, dos veces el tope: el art. 1.Tres.3 lo deja en 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $10,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_B05_Two_Descendants_Each_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_B05_Two_Descendants_Each_Cap:
  # El tope es «por cada uno de los hijos o descendientes»: 1.000,00 + 1.000,00 = 2.000,00.
  # Un tope por declaración daría 1.000,00 y este caso lo delata.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_B06_Three_Descendants_Each_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_B06_Three_Descendants_Each_Cap:
  # Tres descendientes en el tope: 1.000,00 × 3 = 3.000,00. El tope no se agota por declaración
  # ni se reparte entre hermanos.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_B07_Cap_And_Below_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_B07_Cap_And_Below_Cap:
  # Un descendiente en el tope (1.000,00) y otro por debajo (20 % × 1.000,00 = 200,00):
  # total 1.200,00. El tope no se contagia entre sumandos.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,200.00
```

### 3.3 Art. 1.Tres.2 — la minoración por becas y ayudas públicas

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C01_Scholarship_Partial:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C01_Scholarship_Partial:
  # Base = 3.000,00 − 1.000,00 = 2.000,00; 20 % × 2.000,00 = 400,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $1,000.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C02_Scholarship_Small:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C02_Scholarship_Small:
  # Base = 3.000,00 − 300,00 = 2.700,00; 20 % × 2.700,00 = 540,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $300.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $540.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C03_Scholarship_Equals_Expense:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C03_Scholarship_Equals_Expense:
  # La beca cubre todo el gasto: base 0,00 y deducción 0,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $3,000.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C04_Scholarship_Exceeds_Expense:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C04_Scholarship_Exceeds_Expense:
  # La beca supera el gasto: base −1.000,00, que el suelo de 0,00 por sumando absorbe
  # (ADR 003 §4.1). No puede convertirse en deducción negativa ni restar de otros hermanos.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $4,000.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C05_Scholarship_Leaves_One_Cent:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C05_Scholarship_Leaves_One_Cent:
  # Base = 3.000,00 − 2.999,99 = 0,01; 20 % × 0,01 = 0,002 → 0,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $2,999.99 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C06_Scholarship_Leaves_Five_Cents:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C06_Scholarship_Leaves_Five_Cents:
  # Base = 3.000,00 − 2.999,95 = 0,05; 20 % × 0,05 = 0,010 → 0,01.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $2,999.95 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C07_Scholarship_Per_Descendant:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C07_Scholarship_Per_Descendant:
  # La beca es del descendiente que la percibe: (3.000,00 − 1.000,00) × 20 % = 400,00 y
  # (1.000,00 − 0,00) × 20 % = 200,00; total 600,00. Si la beca se restara de la base agregada
  # el resultado sería 20 % × 3.000,00 = 600,00: el mismo total, así que el caso que discrimina
  # es que el sumando del primer descendiente vale 400,00 y no 300,00 (beca repartida).
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $3,000.00 -- public_scholarship_amount: $1,000.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_C08_Scholarship_Over_Expense_With_Sibling:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_C08_Scholarship_Over_Expense_With_Sibling:
  # El exceso de beca de un descendiente no minora al hermano: 0,00 + 20 % × 2.000,00 = 400,00.
  # Si el módulo restara la beca sobrante de la base agregada daría 20 % × 1.000,00 = 200,00.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $500.00 -- public_scholarship_amount: $1,500.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $2,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $400.00
```

### 3.4 Art. 1.Tres.4 — el límite de renta (30.000,00 / 50.000,00)

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D01_Individual_Under_Limit:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D01_Individual_Under_Limit:
  # Frontera u − 0,01 del límite individual: 29.999,99 + 0,00 = 29.999,99 < 30.000,00 → deducción
  # íntegra, 20 % × 5.000,00 = 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D02_Individual_At_Limit:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D02_Individual_At_Limit:
  # Frontera u del límite individual: «no supere» es <=, así que 30.000,00 + 0,00 = 30.000,00
  # conserva la deducción íntegra de 1.000,00 (ADR 003 §1.1).
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D03_Individual_Over_Limit:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D03_Individual_Over_Limit:
  # Frontera u + 0,01 del límite individual: 30.000,01 > 30.000,00 → la deducción no es aplicable
  # y el resultado es 0,00 aunque el descendiente tenga 5.000,00 de gasto.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D04_Individual_Sum_Across_Bases:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D04_Individual_Sum_Across_Bases:
  # El precepto mide «la cantidad resultante de la suma»: 20.000,00 + 10.000,00 = 30.000,00 <=
  # 30.000,00 → deducción íntegra. Comparar cada base por separado daría lo mismo aquí, por eso
  # el caso siguiente sube solo la del ahorro.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D05_Individual_Sum_Over_Limit:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D05_Individual_Sum_Over_Limit:
  # 20.000,00 + 10.000,01 = 30.000,01 > 30.000,00 → 0,00. La base general está muy por debajo
  # del umbral: lo que lo supera es la suma, y ese es el requisito literal.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D06_Individual_Between_Limits:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D06_Individual_Between_Limits:
  # 40.000,00 está por encima de 30.000,00 y por debajo de 50.000,00: en individual no hay
  # deducción. Conjuntamente sí la habría (caso siguiente): el modo elige el umbral.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D07_Joint_At_Thirty_Thousand:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D07_Joint_At_Thirty_Thousand:
  # La misma renta que D06 en declaración conjunta: 30.000,00 < 50.000,00 → deducción íntegra
  # de 1.000,00. El par D06/D07 discrimina que el umbral se elige por `filing_mode`.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D08_Joint_Under_Limit:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D08_Joint_Under_Limit:
  # Frontera u − 0,01 del límite conjunto: 49.999,99 < 50.000,00 → 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $49,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D09_Joint_At_Limit:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D09_Joint_At_Limit:
  # Frontera u del límite conjunto: 50.000,00 + 0,00 = 50.000,00 «no supere» → 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D10_Joint_Over_Limit:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D10_Joint_Over_Limit:
  # Frontera u + 0,01 del límite conjunto: 50.000,01 > 50.000,00 → 0,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $50,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D11_Limit_Beats_Fertile_Descendants:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D11_Limit_Beats_Fertile_Descendants:
  # El requisito del art. 1.Tres.4 anula la deducción de todos los descendientes a la vez:
  # 30.000,01 en individual con tres hijos de 5.000,00 da 0,00 y no 3.000,00.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D12_Zero_Bases:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D12_Zero_Bases:
  # Bases a cero (frontera $0 del límite, que siempre se cumple) con 1.000,00 de gasto:
  # 20 % × 1.000,00 = 200,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_D13_Negative_Bases:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_D13_Negative_Bases:
  # Una base imponible negativa (−$1.000,00) suma −1.000,00, que no supera 30.000,00: el
  # requisito de renta se cumple y la deducción es la íntegra del tope.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

### 3.5 Art. 1.Tres.5 — el prorrateo por partes iguales entre declarantes

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E01_Shared_Two_At_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E01_Shared_Two_At_Cap:
  # Tope por descendiente 1.000,00 ÷ 2 = 500,00; el 20 % del gasto (1.000,00) lo supera, así que
  # queda en 500,00. Es la cifra del Manual 2025 («un máximo de 500 euros cada uno»).
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E02_Shared_Two_Exactly_At_Prorated_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E02_Shared_Two_Exactly_At_Prorated_Cap:
  # 20 % × 2.500,00 = 500,00, exactamente el tope prorrateado del caso anterior.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $2,500.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E03_Shared_Two_Below_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E03_Shared_Two_Below_Cap:
  # 20 % × 2.000,00 = 400,00, por debajo del tope prorrateado de 500,00: el prorrateo del tope
  # no rebaja la deducción cuando el gasto ya es la mitad de cada progenitor.
  # Un prorrateo del importe ya calculado daría 200,00 y este caso lo delataría.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $2,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E04_Shared_Two_Two_Descendants:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E04_Shared_Two_Two_Descendants:
  # Dos descendientes con el tope a la mitad: 1.000,00 ÷ 2 = 500,00 por cada uno,
  # 500,00 + 500,00 = 1.000,00. Dividir el tope de la declaración entera daría 500,00.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E05_Shared_Three_At_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E05_Shared_Three_At_Cap:
  # 1.000,00 ÷ 3 = 333,3333…; el 20 % del gasto es 1.000,00, así que el sumando es 333,33
  # (un solo redondeo al céntimo, ADR 003 §3.d.1).
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.childcare_deduction = $333.33
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E06_Shared_Four_At_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E06_Shared_Four_At_Cap:
  # 1.000,00 ÷ 4 = 250,00 exacto.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E07_Shared_Five_At_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E07_Shared_Five_At_Cap:
  # 1.000,00 ÷ 5 = 200,00 exacto.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 5
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E08_Shared_Zero_Divisor_At_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E08_Shared_Zero_Divisor_At_Cap:
  # Clase `zero_divisor`: cero declarantes no es un supuesto del texto. El tope se protege con
  # Integer.max of (n, 1), de modo que no se reparte nada y la deducción no se anula:
  # 1.000,00 ÷ 1 = 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E09_Shared_Zero_Divisor_Below_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E09_Shared_Zero_Divisor_Below_Cap:
  # Con divisor cero y un gasto que no llega al tope, la deducción es la del 20 %: 200,00.
  # Si el módulo devolviera 0,00 con divisor cero, este caso y el anterior fallarían.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $1,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.childcare_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E10_Shared_Two_Income_Limit_Fails:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E10_Shared_Two_Income_Limit_Fails:
  # Los dos límites son acumulativos: con 30.000,01 en individual el art. 1.Tres.4 anula la
  # deducción antes de que el prorrateo del art. 1.Tres.5 pueda aplicar los 500,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_E11_Joint_Keeps_Full_Cap:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_E11_Joint_Keeps_Full_Cap:
  # El prorrateo del art. 1.Tres.5 solo procede «en caso de que optaran por tributación
  # individual»: en conjunta el tope no se divide y el llamador entrega 1. La misma pareja que
  # E01 (500,00) deduce aquí 1.000,00. Que el llamador deba entregar 1 y no 2 en conjunta no lo
  # impone la `catala-metadata`: se anota como duda en el cierre JSON.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

### 3.6 Clases de borde de la lista de descendientes y del signo

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F01_Empty_List:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F01_Empty_List:
  # Clase `empty_and_singleton_list`, extremo vacío: sin descendientes con derecho al mínimo del
  # art. 58 LIRPF no hay sumando que el 20 % pueda gravar. La suma vacía es 0,00.
  definition result.descendants equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F02_Empty_List_Income_Limit_Fails:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F02_Empty_List_Income_Limit_Fails:
  # Lista vacía y renta por encima del límite: 0,00 por los dos caminos.
  definition result.descendants equals []
  definition result.general_tax_base equals $60,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F03_Singleton_List:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F03_Singleton_List:
  # Clase `empty_and_singleton_list`, extremo de un elemento: un descendiente en el tope,
  # 20 % × 5.000,00 = 1.000,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F04_Negative_Expense_Only:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F04_Negative_Expense_Only:
  # Clase `negative_money`: un gasto de −$100.00 es un dato fuera de dominio. El suelo de 0,00
  # por sumando (ADR 003 §4.1) impide que se convierta en una deducción negativa: 0,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: -$100.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F05_Negative_And_Positive:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F05_Negative_And_Positive:
  # El sumando negativo se acota a 0,00 y no resta del hermano: 0,00 + 1.000,00 = 1.000,00.
  # Sin suelo por sumando el −20,00 del negativo restaría del millar y el resultado sería 980,00:
  # el caso lo delata.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: -$100.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F06_Negative_And_Positive_Shared:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F06_Negative_And_Positive_Shared:
  # Con el tope a la mitad: 0,00 + min(1.000,00; 500,00) = 500,00.
  definition result.descendants equals [
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: -$100.00 -- public_scholarship_amount: $0.00 };
              Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F07_Negative_Large:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F07_Negative_Large:
  # Un gasto de −$5.000,00 no puede generar un sumando de −1.000,00: se acota a 0,00.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: -$5,000.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU06_F08_Everything_Zero:
  output result scope Murcia_childcare_deduction.MurciaChildcareDeduction

scope Test_Oracle_Murcia_W2MU06_F08_Everything_Zero:
  # Todas las magnitudes a cero: bases 0,00, gasto 0,00, beca 0,00 y divisor protegido. El
  # resultado es 0,00 y no un error de división por cero.
  definition result.descendants equals [Murcia_childcare_deduction.MurciaChildcareExpense { -- childcare_expense: $0.00 -- public_scholarship_amount: $0.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.childcare_deduction = $0.00
```

## 4. Lo que el artículo no tiene, y por qué no genera casos

- **Sin escala autonómica.** El art. 1.Tres es una deducción que minora la cuota íntegra autonómica
  ya calculada por `Murcia_scale` (W2-MU-01). La coherencia de la columna «cuota íntegra» del cuadro
  del BOE y las fronteras de los tramos pertenecen al oracle de la escala, que este fichero no
  duplica (ADR 003 §1.2).
- **Sin cadena de excepciones.** El artículo no tiene dos preceptos que compitan: el tope del
  apartado 3 y el requisito de renta del apartado 4 son acumulativos (se prueban juntos en E10 y en
  D11) y el prorrateo del apartado 5 no exceptúa a ninguno de los dos. No hay `label` ni
  `exception` que probar, y ningún caso debe resolverse con una condición negativa.
- **Sin fechas.** El contrato congelado no recibe ninguna fecha (el período impositivo y la etapa
  educativa son hechos del llamador), así que `boundary_dates` no es una clase de entrada de este
  ticket: el fragmento declara solo `negative_money`, `empty_and_singleton_list` y `zero_divisor`,
  con `edge_classes_strict: true`.
- **Sin base máxima ni porcentaje de prorrateo proporcional.** El reparto del apartado 5 es «por
  partes iguales»: no hay fracción que acotar en `[0, 1]` (ADR 003 §3.e.2), solo un divisor entero.

## 5. Dudas que este fichero deja abiertas

Se detallan en `docs/ticket_reports/W2-MU-06__oracle.json` (`open_doubts`). En resumen:

1. El art. 1.Tres.5 prorroga el reparto solo «en caso de que optaran por tributación individual»,
   pero la `catala-metadata` congela `taxpayers_sharing_deduction` como entero del llamador y no lo
   liga a `filing_mode`: en conjunta, el llamador debe entregar 1 (caso E11). Si entregara 2, el
   módulo dividiría el tope sin que el texto lo permita.
2. El art. 1.Tres.2 minora la base «en el importe de las becas», sin acotar la beca al gasto: el
   suelo de 0,00 por sumando (ADR 003 §4.1) es la única regla que evita una base negativa (C04 y
   F05). El texto no dice qué hacer con una beca negativa y este fichero no la prueba.
3. El 20 por 100 es un coeficiente fijo, no una entrada: su frontera se prueba con aritmética
   exacta (A05, A07) y no con `19,99 %` / `20,01 %`, que la interfaz no permite aportar.
