> Using Aragon_tax_liability

# Tests (Oracle) — W2-AR-14 Cierre de la comunidad: cuota líquida autonómica del art. 77 y ajuste del mínimo del art. 56.3

Oracle ciego del ticket `W2-AR-14` (arts. 56.3, 73 y 77 LIRPF, con las deducciones autonómicas del
capítulo I del título I del Decreto Legislativo 1/2005 de Aragón). Los valores esperados de este
fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a cada caso, y **no**
proceden de ninguna ejecución del módulo ni de su test (`AGENTS.md` §5.2). Si un caso falla, el
hallazgo es que el módulo o la spec están mal y se escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.3,
67.1, 73 y 77 LIRPF, y `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`) para el capítulo I del título I del Decreto Legislativo
1/2005 del que salen las deducciones de la letra b). La interfaz que se prueba es la `catala-metadata`
congelada en `docs/wave2_backlog/aragon.json`, con huella
`c5a6f4f0d30f88d28f169f0e45a011aa342d00dfc72a4af4f36c95423006bd9e`: un *scope*
`AragonTaxLiability` con cuatro entradas —`general_base_regional_gross_tax`,
`savings_base_regional_gross_tax`, `article_68_2_to_68_5_deductions` y `regional_deductions` (lista de
`money`)—, tres `internal` y cuatro salidas de tipo `money` —`regional_allowance_adjustment`,
`regional_general_gross_tax`, `regional_savings_gross_tax` y `regional_net_tax_liability`—.

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- general_base_regional_gross_tax`: cuota íntegra autonómica de la base liquidable general, art. 73
  LIRPF, calculada en `W2-AR-01` (`Aragon_scale.AragonGrossTax.regional_general_gross_tax`) sobre la
  escala del art. 110-1. Llega ya redondeada al céntimo.
- `-- savings_base_regional_gross_tax`: cuota íntegra autonómica de la base liquidable del ahorro, art.
  73 LIRPF, calculada en `W2-AR-01` (`Aragon_scale.AragonGrossTax.regional_savings_gross_tax`) sobre la
  escala del art. 110-2. Llega ya redondeada al céntimo.
- `-- article_68_2_to_68_5_deductions`: importe **total agregado** de las deducciones de los apartados
  2, 3, 4 y 5 del art. 68 LIRPF, art. 77.1.a) LIRPF. El otro 50 % lo resta el art. 67.1.b) a la cuota
  íntegra estatal (`State_deductions`, `W1-16`).
- `-- regional_deductions`: las deducciones autonómicas del capítulo I del título I del Decreto
  Legislativo 1/2005 que el contribuyente aplica, art. 77.1.b) LIRPF, cada una con sus límites y con
  las incompatibilidades ya resueltas por quien llama, que entrega `$0.00` en las que no aplican
  (ADR 004 §2).

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 77 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2704-2723`

Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

### Artículo 73 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2633`

Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

### Artículo 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2100-2115`

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

### Artículo 67.1 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2356-2383`

1\. La cuota líquida estatal del Impuesto será el resultado de disminuir la cuota íntegra estatal en la suma de:

a) Las deducciones previstas en el apartado 1 y 6 del artículo 68 de esta ley.

b) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta ley.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

## 2. Convenciones que fijan los valores esperados

1. **Una sola conversión a `money` por magnitud y redondeo alejándose de cero** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d). Todo producto y toda suma de `money` redondean al céntimo
   alejándose de cero. Es la regla que decide los casos de medio céntimo del §5: 1.000,01 × 50 % =
   500,005 → **500,01**; 1.000,05 × 50 % = 500,025 → **500,03**; 0,01 × 50 % = 0,005 → **0,01**. Un
   redondeo al par daría 500,00 y 500,02 y estos tres casos fallarían, que es exactamente lo que
   tienen que discriminar.
2. **La mitad del art. 77.1.a) se lleva en `money` y cada capa redondea la suya** (ADR 004 §9, que
   cita `State_deductions` y la nota de redondeo del backlog de este ticket): el 50 % del agregado,
   redondeado una vez. No hay una mitad única que se reparta entre las dos capas, así que con un
   agregado impar la autonómica resta su propio céntimo.
3. **El suelo del art. 77.2 se aplica una sola vez, al resultado de las dos letras del apartado 1**, y
   no a cada cuota íntegra por separado: la «cuota íntegra autonómica» sobre la que opera el art. 77.1
   es una sola magnitud, la suma del art. 73. Los tres casos del §7 fijan los tres puntos del umbral
   `$0`.
4. **Suelo de `$0` en cada sumando de una deducción** (ADR 003 §4.1): un importe negativo dentro de
   `regional_deductions` aporta `$0.00`, y no reduce la suma. Los casos F14 y F15 del §6 fijan la
   diferencia entre acotar cada sumando (1.975,00) y acotar el total (2.075,00).
5. **`regional_allowance_adjustment` es `$0.00` siempre**: el capítulo I del título I del Decreto
   Legislativo 1/2005 va del art. 110-1 al 110-22 y solo contiene la escala y las deducciones, así que
   Aragón no aprueba «los importes» del art. 56.3 LIRPF. El mínimo que modula la escala es el estatal,
   que entra por `Aragon_scale` (`W2-AR-01`), no por este *scope*.
6. **Las dos cuotas íntegras se publican sin recalcular** (spec congelada, nota del art. 73): este
   *scope* no vuelve a aplicar la escala ni acota el importe que recibe. El caso `negative_money` del
   §8 fija esa lectura con un importe negativo literal.
7. **Este ticket no tiene escala propia ni fechas.** La escala del art. 110-1 es `W2-AR-01` y sus
   fronteras de tramo se prueban en `test_aragon_scale_oracle.catala_en.md`; aquí la coherencia con la
   columna «Cuota íntegra» del BOE se conserva usando cuotas íntegras que la tabla publica (4.580,89 es
   la de 36.960,00). No hay entradas de fecha ni de duración en el contrato congelado, así que las
   clases `zero_divisor` y `boundary_dates` no tienen objeto; tampoco hay ningún divisor que blindar,
   porque el *scope* solo suma y resta.

## 3. Art. 56.3 — el ajuste del mínimo personal y familiar de Aragón es `$0.00`

Aragón no aprueba importes propios de mínimo, así que el ajuste es `$0.00` en los dos extremos: con la
declaración a cero y con una liquidación completa. En el caso F2, 1.000,00 + 400,00 = 1.400,00 de cuota
íntegra autonómica (art. 73), menos 600,00 × 50 % = 300,00 de la letra a) y menos 200,00 de la letra b):
**1.400,00 − 300,00 − 200,00 = 900,00**.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Allowance_Adjustment_All_Zero:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Allowance_Adjustment_All_Zero:
  # F1. u = $0 de todos los umbrales del ticket a la vez: sin cuota íntegra, sin deducciones y
  # sin deducciones autonómicas. El ajuste del art. 56.3 es 0,00 y la cuota líquida del art. 77
  # es 0,00 − 0,00 − 0,00 = 0,00, que el apartado 2 no tiene nada que recortar.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Allowance_Adjustment_With_Liability:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Allowance_Adjustment_With_Liability:
  # F2. Liquidación completa: el ajuste del art. 56.3 sigue siendo 0,00 aunque la cuota líquida
  # sea positiva. 1.400,00 − 300,00 − 200,00 = 900,00.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $400.00
  definition result.article_68_2_to_68_5_deductions equals $600.00
  definition result.regional_deductions equals [$200.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_net_tax_liability = $900.00
```

## 4. Art. 73 — las dos cuotas íntegras se publican tal como llegan y su suma es el minuendo

La cuota íntegra autonómica es «la suma de las cuantías resultantes de aplicar los tipos de gravamen»
a las dos bases: el minuendo del art. 77.1 es `general + ahorro`, no una de las dos por separado.

F3 usa la cuota que la columna «Cuota íntegra – Euros» del art. 110-1 publica para 36.960,00
(**4.580,89**), F4 una cuota del ahorro aislada (**1.872,00**) y F5 las dos juntas
(4.580,89 + 1.872,00 = **6.452,89**). Un módulo que solo mirara la base general daría 0,00 en F4 y
4.580,89 en F5, y las tres aserciones lo detectan.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR14_General_Gross_Tax_Published:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_General_Gross_Tax_Published:
  # F3. Solo base general: la cuota íntegra llega ya calculada por W2-AR-01 y se publica sin
  # recalcular. 4.580,89 − 0,00 − 0,00 = 4.580,89.
  definition result.general_base_regional_gross_tax equals $4,580.89
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,580.89
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $4,580.89

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Savings_Gross_Tax_Published:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Savings_Gross_Tax_Published:
  # F4. Solo base del ahorro: 1.872,00 − 0,00 − 0,00 = 1.872,00. La cuota del ahorro entra en el
  # minuendo del art. 77.1, no se ignora.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $1,872.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,872.00
  assertion result.regional_net_tax_liability = $1,872.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Both_Gross_Taxes_Summed:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Both_Gross_Taxes_Summed:
  # F5. Art. 73: la cuota íntegra autonómica es la suma de las dos. 4.580,89 + 1.872,00 = 6.452,89,
  # sin deducciones, que es la cuota líquida.
  definition result.general_base_regional_gross_tax equals $4,580.89
  definition result.savings_base_regional_gross_tax equals $1,872.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,580.89
  assertion result.regional_savings_gross_tax = $1,872.00
  assertion result.regional_net_tax_liability = $6,452.89
```

## 5. Art. 77.1.a) — el 50 % del agregado de los apartados 2 a 5 del art. 68

La letra a) resta «El 50 por ciento del importe total de las deducciones previstas en los apartados 2,
3, 4 y 5 del artículo 68». Sobre el agregado, no sobre cada deducción, y redondeado una vez al céntimo
alejándose de cero (ADR 004 §9 y `fiscal_math.catala_en.md` §4).

- F6: agregado 1.200,00 → mitad 600,00; 5.000,00 + 1.000,00 = 6.000,00 → 6.000,00 − 600,00 = **5.400,00**.
- F7: agregado 1.000,01 → 1.000,01 × 50 % = 500,005 → **500,01**; 2.000,00 − 500,01 = **1.499,99**.
  Con redondeo al par la mitad sería 500,00 y la cuota 1.500,00.
- F8: agregado 1.000,05 → 1.000,05 × 50 % = 500,025 → **500,03**; 2.000,00 − 500,03 = **1.499,97**.
  Con redondeo al par la mitad sería 500,02 y la cuota 1.499,98.
- F9: agregado 0,01 → 0,005 → **0,01**; 1.000,00 − 0,01 = **999,99**.
- F10: agregado negativo −1.000,00 → la mitad en `money` sería −500,00 y restarla subiría la cuota a
  1.500,00; el suelo de `$0` de una deducción (ADR 003 §4.1) la deja en **0,00** y la cuota en
  **1.000,00**.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Half_Exact:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Half_Exact:
  # F6. Mitad exacta: 1.200,00 × 50 % = 600,00. 6.000,00 − 600,00 = 5.400,00.
  definition result.general_base_regional_gross_tax equals $5,000.00
  definition result.savings_base_regional_gross_tax equals $1,000.00
  definition result.article_68_2_to_68_5_deductions equals $1,200.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $5,400.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Half_Lower_Half_Cent:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Half_Lower_Half_Cent:
  # F7. Agregado impar: 1.000,01 × 50 % = 500,005, que se redondea a 500,01. 2.000,00 − 500,01 =
  # 1.499,99. Es el caso que distingue el redondeo alejándose de cero del redondeo al par.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,499.99

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Half_Upper_Half_Cent:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Half_Upper_Half_Cent:
  # F8. Segundo medio céntimo: 1.000,05 × 50 % = 500,025 → 500,03. 2.000,00 − 500,03 = 1.499,97.
  definition result.general_base_regional_gross_tax equals $2,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.05
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,499.97

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Half_Of_One_Cent:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Half_Of_One_Cent:
  # F9. u = $0,01 del agregado del art. 68: 0,01 × 50 % = 0,005 → 0,01, así que el último céntimo
  # del agregado sí se resta. 1.000,00 − 0,01 = 999,99.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $999.99

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Half_Negative_Aggregate_Clamped:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Half_Negative_Aggregate_Clamped:
  # F10. Clase de entrada `negative_money`: un agregado negativo (-1.000,00) está fuera del dominio
  # del llamador y su mitad se acota en $0 (ADR 003 §4.1); sin el acotado, restar -500,00 subiría la
  # cuota a 1.500,00. Con el acotado: 1.000,00 − 0,00 = 1.000,00.
  definition result.general_base_regional_gross_tax equals $1,000.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,000.00
```

## 6. Art. 77.1.b) — el importe de las deducciones autonómicas

La letra b) resta «El importe de las deducciones establecidas por la Comunidad Autónoma», que llegan
como lista. La cuota de partida de esta sección es una sola cuota íntegra general de **2.075,00** (sin
mitad del art. 68 y sin cuota del ahorro), para que cada caso aisle un único sumando.

- F11: lista vacía → no hay nada que restar; **2.075,00**.
- F12: una sola deducción de 500,00 → 2.075,00 − 500,00 = **1.575,00**.
- F13: tres deducciones, 250,00 + 300,00 + 105,00 = 655,00 → 2.075,00 − 655,00 = **1.420,00**.
- F14: clase `negative_money` sobre la lista, una deducción de −250,00 que se acota en 0,00
  (ADR 003 §4.1) → **2.075,00**. Sin el acotado, restar −250,00 daría 2.325,00.
- F15: el acotado es **por sumando** y no sobre el total: −250,00 aporta 0,00 y 100,00 aporta 100,00, así
  que se restan 100,00 → **1.975,00**. Acotar la suma daría 100,00 − 250,00 = −150,00 → 0,00 y la cuota
  quedaría en 2.075,00.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Regional_Empty_List:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Regional_Empty_List:
  # F11. Clase de entrada `empty_and_singleton_list`, lista vacía: 2.075,00 − 0,00 = 2.075,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Regional_Singleton_List:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Regional_Singleton_List:
  # F12. Clase `empty_and_singleton_list`, lista de un solo elemento: 2.075,00 − 500,00 = 1.575,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $1,575.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Regional_Several_Deductions:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Regional_Several_Deductions:
  # F13. 250,00 + 300,00 + 105,00 = 655,00; 2.075,00 − 655,00 = 1.420,00. La suma de la lista es
  # exacta y el orden no altera el resultado.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00; $300.00; $105.00]
  assertion result.regional_net_tax_liability = $1,420.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Regional_Negative_Deduction_Clamped:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Regional_Negative_Deduction_Clamped:
  # F14. Clase `negative_money` dentro de la lista: -250,00 se acota en 0,00 (ADR 003 §4.1) y la
  # cuota queda en 2.075,00. Sin el acotado sería 2.325,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $2,075.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Regional_Mixed_List_Clamped_Per_Item:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Regional_Mixed_List_Clamped_Per_Item:
  # F15. Acotado por sumando: -250,00 aporta 0,00 y 100,00 aporta 100,00, así que se restan 100,00 y
  # la cuota es 1.975,00. Acotar el total daría -150,00 -> 0,00 y la cuota quedaría en 2.075,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $1,975.00
```

## 7. Art. 77.2 — el suelo `$0`, en sus tres puntos

«El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo». Sobre la
cuota íntegra general de 2.075,00, los tres puntos del umbral:

- F16, `u − 0,01` del resultado: 2.075,00 − 2.074,99 = **0,01**, que el apartado 2 no recorta.
- F17, `u`: 2.075,00 − 2.075,00 = **0,00** exacto.
- F18, `u + 0,01`: 2.075,00 − 2.075,01 = −0,01, que el apartado 2 lleva a **0,00**.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Leaves_One_Cent:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Leaves_One_Cent:
  # F16. u - 0,01 del umbral $0: 2.075,00 - 2.074,99 = 0,01.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,074.99]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Exhausts_Liability:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Exhausts_Liability:
  # F17. u del umbral $0: las deducciones agotan la cuota exactamente y el art. 77.2 no recorta.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,075.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Exceeds_Liability_By_Cent:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Exceeds_Liability_By_Cent:
  # F18. u + 0,01: 2.075,00 - 2.075,01 = -0,01, que el art. 77.2 lleva a 0,00. Nunca -0,01.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$2,075.01]
  assertion result.regional_net_tax_liability = $0.00
```

## 8. Las dos letras juntas, el minuendo del ahorro y las cuotas íntegras negativas

- F19: las dos letras del art. 77.1 a la vez, 500,00 de la a) (1.000,00 × 50 %) y 500,00 de la b)
  (400,00 + 100,00): 2.075,00 − 500,00 − 500,00 = **1.075,00**.
- F20: la cuota del ahorro es parte del minuendo (art. 73): 0,00 + 1.872,00 − 0,00 − 100,00 =
  **1.772,00**.
- F21: sin cuota íntegra y con deducciones, el resultado antes del suelo es 0,00 − 50,00 − 50,00 =
  −100,00 y el art. 77.2 lo deja en **0,00**. La mitad es 100,00 × 50 % = 50,00.
- F22: clase `negative_money` sobre las cuotas íntegras. La spec congelada manda publicarlas «sin
  recalcular», así que −5.000,00 y −200,00 se publican tal cual, y la cuota líquida es
  max(0, −5.200,00 − 0,00 − 0,00) = **0,00**. El suelo del apartado 2 es lo único que acota.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Both_Letters_Combined:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Both_Letters_Combined:
  # F19. 500,00 de la letra a) y 400,00 + 100,00 de la b): 2.075,00 - 500,00 - 500,00 = 1.075,00.
  definition result.general_base_regional_gross_tax equals $2,075.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$400.00; $100.00]
  assertion result.regional_net_tax_liability = $1,075.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Savings_Liability_Enters_The_Minuend:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Savings_Liability_Enters_The_Minuend:
  # F20. Solo cuota del ahorro, 1.872,00, menos una deducción autonómica de 100,00: 1.772,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $1,872.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$100.00]
  assertion result.regional_net_tax_liability = $1,772.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_No_Gross_Tax_With_Deductions:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_No_Gross_Tax_With_Deductions:
  # F21. Sin cuota íntegra y con deducciones: 0,00 - 50,00 - 50,00 = -100,00, que el art. 77.2
  # deja en 0,00.
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$50.00]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Aragon_W2AR14_Negative_Gross_Taxes_Published_As_Received:
  output result scope Aragon_tax_liability.AragonTaxLiability

scope Test_Oracle_Aragon_W2AR14_Negative_Gross_Taxes_Published_As_Received:
  # F22. Clase `negative_money` sobre las cuotas íntegras: la spec manda publicarlas sin recalcular,
  # así que -5.000,00 y -200,00 salen tal cual y el suelo del art. 77.2 lleva la cuota líquida a 0,00
  # (max(0, -5.200,00)).
  definition result.general_base_regional_gross_tax equals -$5,000.00
  definition result.savings_base_regional_gross_tax equals -$200.00
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = -$5,000.00
  assertion result.regional_savings_gross_tax = -$200.00
  assertion result.regional_net_tax_liability = $0.00
```

## 9. Resumen de la cobertura de este fichero

| Requisito del ticket | Casos |
| :--- | :--- |
| Art. 73, suma de las dos cuotas íntegras y publicación sin recalcular | F3, F4, F5, F22 |
| Art. 77.1.a), 50 % del agregado y medio céntimo | F6, F7, F8, F9, F10 |
| Art. 77.1.b), lista de deducciones autonómicas | F11, F12, F13, F14, F15 |
| Art. 77.2, suelo `$0` en `u − 0,01`, `u` y `u + 0,01` | F16, F17, F18 |
| Art. 56.3, ajuste autonómico `$0.00` | F1, F2, F22 |
| Clase `negative_money` | F10, F14, F15, F22 |
| Clase `empty_and_singleton_list` | F1 y F11 (`[]`) y F2 y F12 (lista de un solo elemento) |

La frontera `$0` del backlog («el resultado no podrá ser negativo», art. 77.2) se prueba en `$0.00`
(F17) y en `$0.01` (F16), y el punto inferior es el resultado negativo de F18, que no es una base
liquidable sino el resultado de la resta. No hay umbrales en años ni en porcentajes en este ticket: el
50 % del art. 77.1.a) se prueba en sus dos mitades de céntimo (F7, F8) y en el céntimo completo (F9).
