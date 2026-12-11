> Using Cantabria_tax_liability

# Tests (Oracle) — W2-CB-18 Cierre de la comunidad: cuota íntegra autonómica del art. 73 y cuota líquida autonómica del art. 77 LIRPF

Oracle ciego del ticket `W2-CB-18` (arts. 56.3, 73 y 77 LIRPF, con la escala del art. 1 y las
deducciones del art. 2 del Decreto Legislativo 62/2008 de Cantabria). Los valores esperados de este
fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a cada caso, y **no**
proceden de ninguna ejecución del módulo ni de su test (`AGENTS.md` §5.2). Si un caso falla, el hallazgo
es que el módulo o la spec están mal y se escala con el cierre JSON: el caso no se ajusta.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.3,
57.1, 73, 74.1, 75, 76 y 77 LIRPF, y `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md`
(BOCT-c-2008-90028, commit `b0a707d5bcda0b0fbd8c44276ecee5cce047b603`) para el art. 1 (escala) y el
art. 2 (deducciones) del Decreto Legislativo 62/2008. La interfaz que se prueba es la `catala-metadata`
congelada en `docs/wave2_backlog/cantabria.json`, con huella
`cbeac71987621e86f3bd16f32c9ad4aa320b9f722e622a87f21b47c416d9363c`: un *scope* `CantabriaTaxLiability`
con ocho entradas —`regional_personal_and_family_allowance`, `state_personal_and_family_allowance`,
`general_taxable_base`, `savings_taxable_base`, `food_annuities_to_children`,
`children_entitled_to_descendants_allowance`, `article_68_2_to_68_5_deductions` y
`regional_deductions` (lista de `money`)—, tres `internal`, un subscope
`gross_tax_scope scope Cantabria_scale.CantabriaGrossTax` y cuatro salidas de tipo `money`
—`regional_allowance_adjustment`, `regional_general_gross_tax`, `regional_savings_gross_tax` y
`regional_net_tax_liability`—.

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- regional_personal_and_family_allowance`: art. 56.3 LIRPF, mínimo personal y familiar a efectos del
  gravamen autonómico. Cantabria no ha aprobado importes propios (el Decreto Legislativo 62/2008 dedica
  sus arts. 1 y 2 a la escala y a las deducciones y no regula mínimos), así que el llamador entrega el
  mismo importe que en la entrada estatal y el ajuste resulta cero; el mínimo del contribuyente del art.
  57.1 LIRPF es 5.550 euros anuales.
- `-- state_personal_and_family_allowance`: el mínimo estatal que publica `Minimo_personal` (W1-11), que
  es el mismo dato agregado sin el ajuste autonómico.
- `-- general_taxable_base` y `-- savings_taxable_base`: arts. 50 y 56.2 LIRPF, bases liquidables general
  y del ahorro (W1-14).
- `-- food_annuities_to_children` y `-- children_entitled_to_descendants_allowance`: art. 75 LIRPF,
  anualidades por alimentos del art. 7.k a favor de los hijos y derecho de esos hijos al mínimo por
  descendientes del art. 58.
- `-- article_68_2_to_68_5_deductions`: importe **total agregado** de las deducciones de los apartados 2,
  3, 4 y 5 del art. 68 LIRPF, art. 77.1.a) LIRPF. El otro 50 % lo resta el art. 67.1.b) a la cuota íntegra
  estatal (`State_deductions`, W1-16) del mismo agregado.
- `-- regional_deductions`: una entrada por deducción del art. 2 del Decreto Legislativo 62/2008 que el
  contribuyente aplica, art. 77.1.b) LIRPF, cada una ya con sus límites y con la incompatibilidad
  resuelta por quien llama, que entrega `$0.00` en las que no aplican (ADR 004 §2).

## 1. Texto fijado, copiado literalmente de `sources/`

Artículo 73 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2632`:

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Artículo 77 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2704-2712`:

###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Artículo 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2106-2110`:

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

Artículo 57.1 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2118`:

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

Escala del art. 1 del Decreto Legislativo 62/2008 — `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:95-118`:

###### Artículo 1. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas.

| Base liquidable hasta – Euros | Cuota íntegra – Euros | Resto base liquidable – Euros | Tipo de gravamen – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 13.000,00 | 8,50 |
| 13.000,00 | 1.105,00 | 8.000,00 | 11,00 |
| 21.000,00 | 1.985,00 | 14.200,00 | 14,50 |
| 35.200,00 | 4.044,00 | 24.800,00 | 18,00 |
| 60.000,00 | 8.508,00 | 30.000,00 | 22,50 |
| 90.000,00 | 15.258,00 | En adelante | 24,50 |

Escala del ahorro del art. 76 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2702`:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, la escala prevista en el número 1.º anterior.

## 2. Convenciones que fijan los valores esperados

1. **El ajuste del art. 56.3 es una resta, no una constante.** El precepto dice «incrementados o
   disminuidos … en los importes … aprobados por la Comunidad Autónoma», y el backlog define
   `regional_allowance_adjustment` como «mínimo personal y familiar autonómico − mínimo estatal». Por eso
   el valor es la diferencia entre las dos entradas, con el signo que salga: con los dos mínimos iguales
   (el caso real de Cantabria en 2026, 5.550,00) el ajuste es `$0.00`, y con un mínimo autonómico menor
   sería negativo. La letra contempla las dos direcciones («incrementados o disminuidos») y ADR 003 §4.1
   deja la regla general de no recortar los importes que no son deducciones en cuota: «Fuera de esos casos
   el signo se conserva y se ve».
2. **El ajuste no entra en la cuota líquida.** El mínimo autonómico modula la escala dentro de
   `gross_tax_scope` (art. 74.1.2.º y art. 76.2.º LIRPF, ticket `W2-CB-01`); `regional_allowance_adjustment`
   es una salida informativa que consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). Los
   casos de §3 llevan las bases a `$0` precisamente para aislar esa resta sin fabricar una cuota.
3. **`gross_tax_scope` recibe las cinco entradas homónimas.** Es un subscope
   `Cantabria_scale.CantabriaGrossTax` con `general_taxable_base`, `savings_taxable_base`,
   `regional_personal_and_family_allowance`, `food_annuities_to_children` y
   `children_entitled_to_descendants_allowance`, los mismos nombres que las entradas de este *scope*. Los
   casos definen **solo** las entradas de `CantabriaTaxLiability`: que las cinco lleguen al subscope es
   contrato del módulo, y un caso que las definiera dos veces no probaría nada sobre ese enlace.
4. **Art. 73: la cuota íntegra es el resultado del subscope, no una suma fabricada aquí.** El art. 73
   manda sumar las cuantías del art. 74 (base general) y del art. 76 (base del ahorro), y esas cuantías ya
   vienen redondeadas al céntimo por la escala. En cada caso de §4 la aritmética escrita es la de los arts.
   74.1 y 76 sobre la tabla del BOE, con el mínimo repartido por el art. 56.2.
5. **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
   producto y cada suma de la escala redondean a céntimos alejándose de cero, de modo que la cuota es una
   suma de importes ya redondeados y un exceso de un céntimo dentro de un tramo puede aportar `$0.00`. El
   50 % del art. 77.1.a) es un `money` (`internal regional_half_of_article_68_deductions content money` en
   la spec congelada, igual que en `State_deductions`, W1-16), así que **se redondea una sola vez**: el
   medio céntimo sube (`$1,000.01 × 50 % = 500,005 → $500.01`).
6. **El 50 % no se duplica con el estatal.** El art. 67.1.b) resta el otro 50 % del mismo agregado a la
   cuota íntegra estatal. Aquí solo se resta una mitad: el caso C7 cae de `$1,875.00` a `$875.00` con
   `$2,000.00` de agregado del art. 68, no a `$0.00`.
7. **Datos fuera de dominio: acotado en `$0` documentado** (ADR 003 §4.1, regla de las deducciones de la
   Oleada 2). El acotado se aplica **a cada sumando** de `regional_deductions`, que son deducciones una a
   una, y al 50 % del agregado del art. 68. No se aplica a `regional_allowance_adjustment`, que no es una
   deducción (convención 1).
8. **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2): en el límite `u` la cuota es
   exactamente la de la columna «Cuota íntegra» del cuadro del BOE. En `u + 0,01` el céntimo de exceso
   aporta, con los tipos de Cantabria, menos de medio céntimo y la cuota no se mueve; en `u - 0,01` el
   último céntimo del tramo inferior ya aporta el céntimo completo, porque 8,5 % de 12.999,99 es
   1.104,99915, que redondeado es 1.105,00.
9. **Suelo del art. 77.2.** «no podrá ser negativo» es una regla con su propio supuesto de hecho, no una
   condición negativa de la regla general: se modela con `label` y `exception` (`AGENTS.md` §1.2). La
   frontera del umbral `$0` del backlog se prueba en `$0.00` (E1), en `$0.01` (E3) y en el punto negativo
   `-$0.01` (E2), que el suelo devuelve a `$0.00`.
10. **Mínimo de laboratorio `$0.00`.** Las secciones §5, §6 y §7 llegan a la cuota líquida con el mínimo a
    `$0.00` y una base general de 20.000,00, de modo que `regional_general_gross_tax` es exactamente
    1.105,00 + 7.000,00 × 11 % = **1.875,00** y cada caso aísla un único sumando de la resta del art. 77.1.
    El mínimo real de Cantabria (5.550,00) ya está probado en §3, §4 y §8.

## 3. Art. 56.3 — el ajuste del mínimo autonómico y sus fronteras

Cantabria no aprueba importes propios de mínimo, así que el ajuste real de 2026 es `$0.00`; los casos A1,
A3 y A4 separan las dos entradas para fijar la resta y su signo, que es lo único que el módulo puede
publicar cuando los dos mínimos no coinciden.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Increase:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Increase:
  # A1. Mínimo autonómico por encima del estatal, que es el supuesto «incrementados» del
  # art. 56.3: 6.000,00 - 5.550,00 = 450,00. Sin bases no hay escala: las dos cuotas y la
  # cuota líquida son $0.00 (art. 73 sin bases y art. 77.1 sin cuota).
  definition result.regional_personal_and_family_allowance equals $6,000.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $450.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Zero:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Zero:
  # A2. El caso real de Cantabria en 2026: el Decreto Legislativo 62/2008 no regula
  # mínimos, así que el autonómico es el del art. 57.1 LIRPF (5.550,00) y el ajuste del
  # art. 56.3 es 5.550,00 - 5.550,00 = 0,00. Punto u del umbral $0 del backlog.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Plus_One_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Plus_One_Cent:
  # A3. Punto u + 0,01 del umbral $0: 5.550,01 - 5.550,00 = 0,01.
  definition result.regional_personal_and_family_allowance equals $5,550.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.01

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Minus_One_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Adjustment_Minus_One_Cent:
  # A4. Punto u - 0,01 del umbral $0: 5.549,99 - 5.550,00 = -0,01. El art. 56.3 contempla
  # «disminuidos» y el signo se conserva (ADR 003 §4.1): recortarlo a $0 ocultaría una
  # modulación que la ley manda y falsearía el dato que suma TotalPersonalAndFamilyAllowance.
  # Clase de entrada negative_money.
  definition result.regional_personal_and_family_allowance equals $5,549.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$0.01
```

## 4. Art. 73 — cuota íntegra autonómica

La cuota íntegra es la del subscope: art. 74.1 sobre la base general (escala dos veces, la segunda sobre
la parte de la base que corresponde al mínimo del art. 56.2, y la especialidad del art. 75) y art. 76 sobre
la base del ahorro (escala menos la escala sobre la parte del mínimo que quede en el ahorro). Los casos
B2 a B11 fijan la tabla del art. 1 del Decreto Legislativo 62/2008 contra la columna «Cuota íntegra» del
BOE con el mínimo a `$0.00`, que es el único modo de leer la tabla sin la minoración del art. 74.1.2.º.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Gross_Tax_Both_Bases:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Gross_Tax_Both_Bases:
  # B1. Base general 40.000,00 y base del ahorro 20.000,00 con el mínimo autonómico
  # 5.550,00. Art. 56.2, párrafo primero: la base general supera el mínimo, así que el
  # mínimo entero forma parte de ella y no queda resto para el ahorro.
  # Art. 74.1.1.º, escala sobre 40.000,00: 13.000,00 x 8,50 % = 1.105,00; 8.000,00 x
  #   11,00 % = 880,00; 14.200,00 x 14,50 % = 2.059,00; (40.000,00 - 35.200,00) x 18,00 %
  #   = 864,00; suma 4.908,00.
  # Art. 74.1.2.º, escala sobre los 5.550,00 del mínimo: 5.550,00 x 8,50 % = 471,75.
  #   4.908,00 - 471,75 = 4.436,25.
  # Art. 76, escala sobre 20.000,00: 6.000,00 x 9,5 % = 570,00; 14.000,00 x 10,5 % =
  #   1.470,00; suma 2.040,00, sin parte del mínimo que restar.
  # Art. 73: 4.436,25 + 2.040,00 = 6.476,25, que sin deducciones es la cuota líquida.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,436.25
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_net_tax_liability = $6,476.25

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Bracket_13000_Minus_One_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Bracket_13000_Minus_One_Cent:
  # B2. Punto u - 0,01 del primer límite: 12.999,99, todavía dentro del tramo del 8,50 %.
  # 12.999,99 x 8,50 % = 1.104,99915 -> 1.105,00, de modo que el céntimo antes del límite ya
  # vale la cuota entera del tramo. Mínimo a $0,00: no hay minoración del art. 74.1.2.º.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,105.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Bracket_13000:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Bracket_13000:
  # B3. Límite del primer tramo: 13.000,00 x 8,50 % = 1.105,00, exactamente la columna
  # «Cuota íntegra» del BOE. El límite pertenece al tramo inferior (ADR 003 §1.2): el
  # tramo del 11,00 % arranca en 13.000,00 con exceso cero.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $13,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,105.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Bracket_13000_Plus_One_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Bracket_13000_Plus_One_Cent:
  # B4. Punto u + 0,01 del primer límite: 13.000,01. El céntimo de exceso en el tramo del
  # 11,00 % aporta 0,01 x 11,00 % = 0,0011 -> 0,00, así que la cuota no se mueve: 1.105,00.
  # Es la frontera por arriba: el límite es del tramo inferior, no del superior.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $13,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,105.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Bracket_21000:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Bracket_21000:
  # B5. Límite del segundo tramo: 1.105,00 + 8.000,00 x 11,00 % (880,00) = 1.985,00, la
  # columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $21,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,985.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Bracket_35200:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Bracket_35200:
  # B6. Límite del tercer tramo: 1.985,00 + 14.200,00 x 14,50 % (2.059,00) = 4.044,00, la
  # columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $35,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,044.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Bracket_60000:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Bracket_60000:
  # B7. Límite del cuarto tramo: 4.044,00 + 24.800,00 x 18,00 % (4.464,00) = 8.508,00, la
  # columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,508.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Bracket_90000:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Bracket_90000:
  # B8. Límite del quinto tramo y comienzo del último, que grava «En adelante»:
  # 8.508,00 + 30.000,00 x 22,50 % (6.750,00) = 15.258,00, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $90,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $15,258.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Last_Bracket_100000:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Last_Bracket_100000:
  # B9. Último tramo, que no tiene límite superior: 15.258,00 + (100.000,00 - 90.000,00) x
  # 24,50 % = 15.258,00 + 2.450,00 = 17.708,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $100,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $17,708.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Savings_Bracket_6000:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Savings_Bracket_6000:
  # B10. Límite del primer tramo del ahorro (art. 76.1.º): 6.000,00 x 9,5 % = 570,00, la
  # columna del BOE. Base general y mínimo a $0,00, de modo que no hay parte del mínimo en
  # el ahorro que minorar (art. 76.2.º).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Savings_Bracket_50000:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Savings_Bracket_50000:
  # B11. Límite del segundo tramo del ahorro: 570,00 + 44.000,00 x 10,5 % (4.620,00) =
  # 5.190,00, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Food_Annuities_Art_75:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Food_Annuities_Art_75:
  # B12. Art. 75 LIRPF: anualidades de 5.000,00 a favor de los hijos, que no tienen derecho
  # al mínimo por descendientes, y base general 30.000,00 mayor que las anualidades. La
  # escala va por separado a las anualidades (5.000,00 x 8,50 % = 425,00) y al resto
  # (25.000,00: 1.105,00 + 880,00 + 4.000,00 x 14,50 % = 580,00; suma 2.565,00), y el total
  # se minora en la escala sobre el mínimo incrementado en 1.980,00 euros anuales
  # (5.550,00 + 1.980,00 = 7.530,00 x 8,50 % = 640,05): 425,00 + 2.565,00 - 640,05 =
  # 2.349,95. Sin base del ahorro, la cuota líquida es esa.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,349.95
  assertion result.regional_net_tax_liability = $2,349.95

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Food_Annuities_Excluded:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Food_Annuities_Excluded:
  # B13. La misma base y las mismas anualidades, pero con los hijos con derecho al mínimo
  # por descendientes del art. 58: el art. 75 no aplica y vuelve la regla general del
  # art. 74.1. Escala sobre 30.000,00: 1.105,00 + 880,00 + 9.000,00 x 14,50 % (1.305,00) =
  # 3.290,00; menos la escala sobre el mínimo 5.550,00 x 8,50 % (471,75) = 2.818,25. El caso
  # discrimina las dos ramas: 2.818,25 frente a los 2.349,95 de B12.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,818.25
  assertion result.regional_net_tax_liability = $2,818.25

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Minimum_Spills_To_Savings:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Minimum_Spills_To_Savings:
  # B14. Art. 56.2, párrafo segundo: base general 2.000,00 inferior al mínimo 5.550,00, así
  # que el mínimo forma parte de la general por 2.000,00 y del ahorro por el resto,
  # 3.550,00. La cuota general es 2.000,00 por escala menos 2.000,00 por escala = 0,00.
  # Ahorro: escala sobre 10.000,00 (570,00 + 4.000,00 x 10,5 % = 420,00; 990,00) menos la
  # escala sobre los 3.550,00 del mínimo (3.550,00 x 9,5 % = 337,25) = 652,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_net_tax_liability = $652.75
```

## 5. Art. 77.1.a) — el 50 % del agregado de los apartados 2 a 5 del art. 68

La letra a) resta «El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4
y 5 del artículo 68». Sobre el agregado, no sobre cada deducción, y redondeado una sola vez al céntimo
alejándose de cero (§2.5). La cuota de partida de toda la sección es 1.875,00 (§2.10).

- C1: agregado `$0.00`, el punto `u` del umbral: nada que restar, **1.875,00**.
- C2: agregado 1.000,00 → mitad 500,00; 1.875,00 − 500,00 = **1.375,00**.
- C3: agregado 1.000,01 → 1.000,01 × 50 % = 500,005 → **500,01**; 1.875,00 − 500,01 = **1.374,99**.
  Con redondeo al par la mitad sería 500,00 y la cuota 1.375,00.
- C4: agregado 1.000,05 → 1.000,05 × 50 % = 500,025 → **500,03**; 1.875,00 − 500,03 = **1.374,97**.
  Con redondeo al par sería 500,02 y la cuota 1.374,98.
- C5: agregado 0,01 → 0,005 → **0,01**; 1.875,00 − 0,01 = **1.874,99**. El último céntimo del agregado
  sí se resta.
- C6: agregado −1.000,00 → la mitad en `money` sería −500,00 y restarla subiría la cuota a 2.375,00; el
  suelo de `$0` del ADR 003 §4.1 la deja en 0,00 y la cuota en **1.875,00**.
- C7: agregado 2.000,00 → mitad 1.000,00; 1.875,00 − 1.000,00 = **875,00**. Si el módulo restara el
  importe entero —duplicando la mitad que ya resta el art. 67.1.b) a la cuota estatal— saldría 0,00.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Half_Zero_Aggregate:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Half_Zero_Aggregate:
  # C1. Agregado del art. 68 a $0,00 (punto u del umbral $0): 1.875,00 - 0,00 = 1.875,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,875.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Half_Exact:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Half_Exact:
  # C2. Mitad exacta: 1.000,00 x 50 % = 500,00. 1.875,00 - 500,00 = 1.375,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,375.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Half_Lower_Half_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Half_Lower_Half_Cent:
  # C3. Agregado impar: 1.000,01 x 50 % = 500,005, que se redondea a 500,01 alejándose de cero.
  # 1.875,00 - 500,01 = 1.374,99. Es el caso que distingue ese redondeo del redondeo al par.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,374.99

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Half_Upper_Half_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Half_Upper_Half_Cent:
  # C4. Segundo medio céntimo: 1.000,05 x 50 % = 500,025 -> 500,03. 1.875,00 - 500,03 =
  # 1.374,97.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.05
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,374.97

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Half_Of_One_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Half_Of_One_Cent:
  # C5. Agregado 0,01: 0,01 x 50 % = 0,005 -> 0,01, así que el último céntimo del agregado sí
  # se resta. 1.875,00 - 0,01 = 1.874,99.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,874.99

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Half_Negative_Aggregate_Clamped:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Half_Negative_Aggregate_Clamped:
  # C6. Clase de entrada negative_money: un agregado negativo (-1.000,00) está fuera del
  # dominio del llamador y su mitad se acota en $0 (ADR 003 §4.1). Sin el acotado, restar
  # -500,00 subiría la cuota a 2.375,00; con él, 1.875,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,875.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Half_Not_Doubled:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Half_Not_Doubled:
  # C7. El art. 77.1.a) resta el 50 %, no el importe total: 2.000,00 x 50 % = 1.000,00 y
  # 1.875,00 - 1.000,00 = 875,00. Restar los 2.000,00 enteros duplicaría la mitad que el
  # art. 67.1.b) resta a la cuota íntegra estatal y daría 0,00 (tras el suelo).
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $2,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $875.00
```

## 6. Art. 77.1.b) — el importe de las deducciones autonómicas

La letra b) resta «El importe de las deducciones establecidas por la Comunidad Autónoma», que llegan como
lista. La cuota de partida es la misma de §5 (1.875,00, sin mitad del art. 68) para que cada caso aísle un
único sumando.

- D1: lista vacía → no hay nada que restar; **1.875,00**.
- D2: una sola deducción de 500,00 → 1.875,00 − 500,00 = **1.375,00**.
- D3: tres deducciones, 250,00 + 300,00 + 105,00 = 655,00 → 1.875,00 − 655,00 = **1.220,00**.
- D4: una deducción de −250,00, clase `negative_money`, acotada en 0,00 (ADR 003 §4.1) → **1.875,00**.
  Sin el acotado, restar −250,00 daría 2.125,00.
- D5: el acotado es por sumando y no sobre el total: −250,00 aporta 0,00 y 100,00 aporta 100,00, así que
  se restan 100,00 → **1.775,00**. Acotar la suma daría 100,00 − 250,00 = −150,00 → 0,00 y la cuota
  quedaría en 1.875,00.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Regional_Empty_List:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Regional_Empty_List:
  # D1. Clase de entrada empty_and_singleton_list, lista vacía: 1.875,00 - 0,00 = 1.875,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,875.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Regional_Singleton_List:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Regional_Singleton_List:
  # D2. Clase empty_and_singleton_list, lista de un solo elemento: 1.875,00 - 500,00 = 1.375,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$500.00]
  assertion result.regional_net_tax_liability = $1,375.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Regional_Three_Deductions:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Regional_Three_Deductions:
  # D3. Tres deducciones del art. 2 del Decreto Legislativo 62/2008: 250,00 + 300,00 + 105,00
  # = 655,00. 1.875,00 - 655,00 = 1.220,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00; $300.00; $105.00]
  assertion result.regional_net_tax_liability = $1,220.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Regional_Negative_Clamped:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Regional_Negative_Clamped:
  # D4. Clase negative_money sobre la lista: una deducción de -250,00 se acota en 0,00
  # (ADR 003 §4.1). Sin el acotado, restar -250,00 daría 2.125,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $1,875.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Regional_Clamp_Per_Summand:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Regional_Clamp_Per_Summand:
  # D5. El acotado es por sumando: -250,00 aporta 0,00 y 100,00 aporta 100,00, así que se
  # restan 100,00 y la cuota es 1.775,00. Acotar la suma (100,00 - 250,00 = -150,00 -> 0,00)
  # daría 1.875,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $1,775.00
```

## 7. Art. 77.2 — «no podrá ser negativo»

El suelo no es un recorte de ninguna entrada sino la última regla de la cadena, y su supuesto de hecho se
prueba en los tres puntos del umbral `$0` del backlog. La cuota de partida de la sección es la del ahorro
con base 6.000,00: escala 6.000,00 × 9,5 % = **570,00** (art. 76.1.º, una sola aplicación porque el mínimo
está a `$0.00` y no hay parte que minorar).

- E1: agregado 1.140,00 → mitad 570,00 → 570,00 − 570,00 = **0,00**, el punto `u` exacto: la cuota no es
  negativa y el suelo no tiene nada que recortar.
- E2: se añade una deducción autonómica de 0,01 → 570,00 − 570,00 − 0,01 = −0,01, que el art. 77.2 deja en
  **0,00**. Es el punto `u − 0,01` por abajo, y el único caso que necesita el suelo.
- E3: agregado 1.139,98 → mitad 569,99 → 570,00 − 569,99 = **0,01**. Es el punto `u + 0,01` por arriba: el
  suelo no toca una cuota líquida positiva de un céntimo.
- E4: las dos letras a la vez sobre una cuota de la base general de 21.000,00 (1.985,00, columna del BOE):
  mitad del agregado 1.000,00 → 500,00; deducciones 200,00 + 85,00 = 285,00 → 1.985,00 − 500,00 − 285,00 =
  **1.200,00**, sin suelo que aplicar.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Floor_Exactly_Zero:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Floor_Exactly_Zero:
  # E1. Punto u del umbral $0: la cuota del ahorro es 6.000,00 x 9,5 % = 570,00 y la mitad del
  # agregado del art. 68 es 1.140,00 x 50 % = 570,00. 570,00 - 570,00 = 0,00 exacto, así que
  # la cuota líquida no es negativa y el suelo del art. 77.2 no recorta nada.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,140.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Floor_Minus_One_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Floor_Minus_One_Cent:
  # E2. Punto u - 0,01: 570,00 - 570,00 - 0,01 = -0,01, que el art. 77.2 deja en 0,00. Es el caso
  # que el suelo existe para cubrir; sin él la cuota líquida sería negativa.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,140.00
  definition result.regional_deductions equals [$0.01]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Floor_Plus_One_Cent:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Floor_Plus_One_Cent:
  # E3. Punto u + 0,01: 1.139,98 x 50 % = 569,99 y 570,00 - 569,99 = 0,01. El suelo no toca una
  # cuota líquida positiva de un céntimo.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,139.98
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Both_Letters:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Both_Letters:
  # E4. Las dos letras del art. 77.1 sobre la cuota de la base general 21.000,00, que es la
  # columna del BOE (1.985,00): 1.985,00 - 500,00 (mitad de 1.000,00) - 285,00 (200,00 + 85,00)
  # = 1.200,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $21,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$200.00; $85.00]
  assertion result.regional_net_tax_liability = $1,200.00
```

## 8. Caso integrado

Un contribuyente con base liquidable general 45.000,00, base del ahorro 12.000,00, mínimo autonómico y
estatal de 5.550,00 (el de Cantabria en 2026), sin anualidades por alimentos, con 1.200,00 de deducciones
de los apartados 2 a 5 del art. 68 y dos deducciones autonómicas del art. 2 del Decreto Legislativo 62/2008
de 150,00 y 100,00.

- Art. 74.1.1.º, escala sobre 45.000,00: 1.105,00 + 880,00 + 2.059,00 + (45.000,00 − 35.200,00 = 9.800,00)
  × 18,00 % = 1.764,00; suma **5.808,00**.
- Art. 74.1.2.º, escala sobre el mínimo 5.550,00: 5.550,00 × 8,50 % = **471,75**; la cuota general es
  5.808,00 − 471,75 = **5.336,25**.
- Art. 76, escala sobre 12.000,00: 570,00 + (12.000,00 − 6.000,00) × 10,5 % = 630,00; suma **1.200,00**,
  sin parte del mínimo en el ahorro que minorar.
- Art. 73: 5.336,25 + 1.200,00 = **6.536,25**.
- Art. 77.1.a): 1.200,00 × 50 % = **600,00**. Art. 77.1.b): 150,00 + 100,00 = **250,00**.
- Art. 77.1: 6.536,25 − 600,00 − 250,00 = **5.686,25**, positivo, así que el art. 77.2 no interviene.
- Art. 56.3: 5.550,00 − 5.550,00 = **0,00**.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Tax_Liability_Integrated_Case:
  output result scope Cantabria_tax_liability.CantabriaTaxLiability

scope Test_Oracle_Cantabria_Tax_Liability_Integrated_Case:
  # F1. Caso integrado: 5.336,25 + 1.200,00 = 6.536,25 de cuota íntegra; menos 600,00 de la
  # mitad del art. 68 y 250,00 de deducciones autonómicas = 5.686,25 de cuota líquida.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $45,000.00
  definition result.savings_taxable_base equals $12,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,200.00
  definition result.regional_deductions equals [$150.00; $100.00]
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $5,336.25
  assertion result.regional_savings_gross_tax = $1,200.00
  assertion result.regional_net_tax_liability = $5,686.25
```

## 9. Índice de casos y cobertura

| Requisito del ticket | Casos |
| :--- | :--- |
| Art. 56.3, ajuste autonómico y frontera `$0` en `-0,01`, `0,00` y `+0,01` | A1, A2, A3, A4, F1 |
| Art. 73, suma de las dos cuotas y publicación de cada una | B1, B14, F1 |
| Escala del art. 1 del Decreto Legislativo 62/2008 en sus límites y coherencia con la columna «Cuota íntegra» | B2, B3, B4, B5, B6, B7, B8, B9 |
| Escala del ahorro del art. 76.1.º en sus límites | B10, B11 |
| Art. 75, anualidades por alimentos y su exclusión | B12, B13 |
| Art. 56.2, mínimo que pasa al ahorro | B14 |
| Art. 77.1.a), 50 % del agregado y medio céntimo | C1, C2, C3, C4, C5, C6, C7 |
| Art. 77.1.b), lista de deducciones autonómicas | D1, D2, D3, D4, D5 |
| Art. 77.2, suelo `$0` en `-0,01`, `0,00` y `+0,01` | E1, E2, E3, E4 |
| Clase `negative_money` | A4, C6, D4, D5 |
| Clase `empty_and_singleton_list` | D1 (`[]`) y D2 (lista de un solo elemento); también A1–A4 y C1–C7 por la lista vacía |

No hay umbrales en años ni en porcentajes en este ticket: el 50 % del art. 77.1.a) se prueba en sus dos
medias céntimos (C3, C4) y en el céntimo completo (C5), y los porcentajes de la escala se prueban a través
de los límites de tramo (B2 a B11). No hay fechas ni divisores, así que las clases `boundary_dates` y
`zero_divisor` no tienen entrada que probar en este módulo.
