> Using CastileLaMancha_tax_liability

# Tests (Oracle) — W2-CM-14 Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77 (LIRPF)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y **no** procede de ninguna ejecución del módulo ni de su test
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket; el
caso no se ajusta.

Texto fijado: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2,
56.3, 57.1, 67.1.b), 73, 75 y 77 LIRPF, y
`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`) para el art. 13 bis de la Ley 8/2013, que es la escala
autonómica con la que se calcula la cuota íntegra del art. 73. La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/castilla_la_mancha.json`, con huella
`adf0bfede80c0758f1069cde5159af86e86a0a289af3e9b8871c0548c401d85e`: un *scope*
`CastileLaManchaTaxLiability` con ocho entradas, tres `internal`, el subscope `gross_tax_scope` de
`CastileLaMancha_scale.CastileLaManchaGrossTax` y las cuatro salidas de tipo `money`
—`regional_allowance_adjustment`, `regional_general_gross_tax`, `regional_savings_gross_tax` y
`regional_net_tax_liability`—.

`gross_tax_scope` es un subscope `CastileLaMancha_scale.CastileLaManchaGrossTax` (ticket `W2-CM-01`)
cuyas cinco entradas tienen el mismo nombre que las cinco entradas homónimas de este *scope*
(`general_taxable_base`, `savings_taxable_base`, `regional_personal_and_family_allowance`,
`food_annuities_to_children` y `children_entitled_to_descendants_allowance`). Los casos definen **solo**
las entradas de `CastileLaManchaTaxLiability`: que las cinco lleguen al subscope es contrato del módulo,
y un caso que las definiera dos veces no probaría nada sobre ese enlace. El reparto del mínimo del art.
56.2 y las escalas de los arts. 13 bis y 76 los aplica ese subscope, de modo que aquí se prueba lo que
este ticket publica: el ajuste del art. 56.3, la suma del art. 73 y la cuota líquida del art. 77.

Contrato de las entradas, con su cita, tal como las entrega el llamador:

- `-- regional_personal_and_family_allowance`: mínimo personal y familiar **autonómico**, arts. 56.3 y 57
  a 60 LIRPF. La Ley 8/2013 no aprueba importes propios del mínimo —sus arts. 1 a 12 nonies son
  deducciones y su art. 13 bis es la escala—, así que el llamador entrega aquí el mínimo estatal.
- `-- state_personal_and_family_allowance`: el mismo mínimo **estatal** de `Minimo_personal` (W1-11),
  arts. 57 a 60 LIRPF, antes de la modulación del art. 56.3.
- `-- general_taxable_base` y `-- savings_taxable_base`: bases liquidables de los arts. 50 y 56.2 LIRPF,
  tal como las entrega `TaxableBases` (W1-14), con su signo (arts. 48.a y 50.3).
- `-- food_annuities_to_children`: anualidades por alimentos a favor de los hijos del art. 7.k) LIRPF
  (art. 75).
- `-- children_entitled_to_descendants_allowance`: verdadero si los hijos tienen derecho al mínimo por
  descendientes del art. 58, que es la condición negativa que el art. 75 pone a su especialidad.
- `-- article_68_2_to_68_5_deductions`: importe total agregado de las deducciones de los apartados 2, 3,
  4 y 5 del art. 68 LIRPF, art. 77.1.a), con los límites de los arts. 69 y 70 ya resueltos por quien
  llama. El otro 50 % lo resta el art. 67.1.b) a la cuota íntegra estatal (`State_deductions`, W1-16).
- `-- regional_deductions`: una lista con el importe de cada deducción autonómica de los arts. 1 a 12
  nonies de la Ley 8/2013 que el contribuyente aplica, art. 77.1.b), cada una con sus límites y con la
  elección entre las incompatibles del art. 13.3 resuelta por quien llama (ADR 004 §2).

## 1. Texto fijado, copiado literalmente de `sources/`

**Artículo 73 LIRPF** — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2632`

Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

**Artículo 77 LIRPF** — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2704-2720`

Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Las notas de consolidación que el BOE cuelga de los apartados 1 y 2 se excluyen como notas, conforme a
`sources/README.md`; el texto transcrito es el vigente en el ejercicio 2026.

**Artículo 56.3 LIRPF** — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2110`

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

**Artículo 57.1 LIRPF** — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2118`

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

**Artículo 67.1 LIRPF** — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2358-2362`

1\. La cuota líquida estatal del Impuesto será el resultado de disminuir la cuota íntegra estatal en la suma de:

b) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta ley.

**Artículo 75 LIRPF** — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2656-2658`

Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

### 1.1 La escala del art. 13 bis de la Ley 8/2013

`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md:701-712`

###### Artículo 13 bis. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas.

La escala autonómica del Impuesto sobre la Renta de las Personas Físicas aplicable a la base liquidable general es la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |

### 1.2 La escala del ahorro del art. 76.1.º LIRPF

`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2682`

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

### 1.3 Coherencia de las dos columnas «Cuota íntegra»

Es la prueba aritmética de que el límite de cada tramo pertenece al tramo inferior (ADR 003 §1.2.2) y
de que las amplitudes encadenan sin hueco ni solape.

- Art. 13 bis: 12.450,00 × 9,50 % = 1.182,75; 7.750,00 × 12,00 % = 930,00 y 1.182,75 + 930,00 =
  2.112,75; 15.000,00 × 15,00 % = 2.250,00 y 2.112,75 + 2.250,00 = 4.362,75; 24.800,00 × 18,50 % =
  4.588,00 y 4.362,75 + 4.588,00 = 8.950,75. Amplitudes: 0 + 12.450,00 = 12.450,00; + 7.750,00 =
  20.200,00; + 15.000,00 = 35.200,00; + 24.800,00 = 60.000,00.
- Art. 76.1.º: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620,00 y 570 + 4.620,00 = 5.190,00; 150.000 ×
  11,5 % = 17.250,00 y 5.190,00 + 17.250,00 = 22.440,00; 100.000 × 13,5 % = 13.500,00 y 22.440,00 +
  13.500,00 = 35.940,00. Amplitudes: 0 + 6.000 = 6.000; + 44.000 = 50.000; + 150.000 = 200.000; +
  100.000 = 300.000.

Los cinco primeros tramos del art. 13 bis coinciden al céntimo con los del art. 63.1 LIRPF, pero el
art. 13 bis **acaba donde el estatal sigue**: su quinto tramo es «En adelante» al 22,50 %, mientras que
el art. 63.1 tiene un quinto tramo de 240.000,00 al 22,50 % (hasta 300.000,00 con cuota íntegra
62.950,75) y un sexto «En adelante» al 24,50 %. Es competencia de la Comunidad (art. 74.1.1.º LIRPF) y
no una errata, así que aquí se usa solo el art. 13 bis: el caso B9 lo fija con una base de 400.000,00,
donde el art. 13 bis da 85.450,75 de escala y el estatal daría 87.450,75.

## 2. Convenciones que fijan los valores esperados

1. **Redondeo por operación de `money`, alejándose de cero** (`src/core/fiscal_types.catala_en.md` §4 y
   ADR 003 §3.d): cada producto de un tramo redondea al céntimo, la cuota de una escala es la suma de
   importes ya redondeados y la cuota del art. 74 es la resta de dos importes de escala ya redondeados
   (ADR 003 §3.c.2). En estas dos escalas todos los productos de la columna «Cuota íntegra» son exactos
   en céntimos, así que la suma por tramos coincide con el BOE sin desviación.
2. **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en el límite `u` la cuota
   es exactamente la columna «Cuota íntegra» del BOE, y en `u + 0,01` la cuota no se mueve porque el
   céntimo que entra en el tramo siguiente aporta 0,01 × tipo = 0,00095 / 0,0012 / 0,0015 / 0,00185 /
   0,00225 / 0,00105 / 0,00115 / 0,00135 / 0,0015, todos por debajo del medio céntimo → `$0.00`.
3. **El mínimo de referencia es `$5,550.00`**, el mínimo del contribuyente del art. 57.1 LIRPF, porque
   Castilla-La Mancha no aprueba importes propios del mínimo (art. 56.3). Su escala es 5.550,00 ×
   9,50 % = **527,25**, que es la minoración de referencia del art. 74.1.2.º con la base general.
4. **El ajuste del art. 56.3 es la diferencia entre el mínimo autonómico y el estatal, con su signo y
   sin recorte**: el precepto dice «incrementados o disminuidos … en los importes … aprobados por la
   Comunidad Autónoma», de modo que la magnitud es la resta de los dos importes legales. ADR 003 §4.1
   reserva el recorte a `$0` para las deducciones en cuota y para los supuestos que la ley acota
   expresamente («fuera de esos casos el signo se conserva y se ve»), y el ajuste no es una deducción.
   En Castilla-La Mancha el llamador entrega el mismo importe en las dos entradas y el ajuste es
   `$0.00`; los casos A2 y A3 fijan el signo de la resta con un céntimo de diferencia, que es la única
   forma de distinguir la resta de un `$0.00` escrito a mano.
5. **La cuota íntegra autonómica es la suma de las dos cuotas** (art. 73) y este *scope* la recibe del
   subscope sin recalcularla. La cuota general es, por el art. 74.1, la escala sobre la base liquidable
   general menos la escala sobre la parte de esa base que corresponde al mínimo autonómico (art. 56.2);
   la cuota del ahorro es la misma resta con la escala del art. 76.1.º.
6. **El 50 % del art. 77.1.a) se lleva en `money`** —la spec congelada declara `internal
   regional_half_of_article_68_deductions content money`, como `State_deductions` del art. 67.1.b)—,
   así que redondea una sola vez al céntimo alejándose de cero y el medio céntimo sube: `$0.01 × 50 % =
   0,005 → $0.01` y `$1,000.05 × 50 % = 500,025 → $500.03` (ADR 004 §9).
7. **Datos fuera de dominio: acotado en `$0` documentado y por sumando** (ADR 003 §4.1, regla de las
   deducciones de la Oleada 2: «toda deducción en cuota (estatal o autonómica) es una minoración y su
   importe nunca es negativo»). El acotado se aplica a **cada** sumando de `regional_deductions`, que
   son deducciones una a una, y al 50 % de `article_68_2_to_68_5_deductions`. No se aplica a
   `regional_allowance_adjustment`, que no es una deducción (§2.4).
8. **El suelo del art. 77.2 es la única excepción de este *scope*.** «El resultado de las operaciones a
   que se refiere el apartado anterior no podrá ser negativo» es un supuesto con su propio hecho, no una
   condición negativa de la regla general: se modela con `label` y `exception` encadenadas
   (`AGENTS.md` §1.2) y con `Money.max of $0, (…)`, nunca con `not cond_B`. Se aplica una sola vez, al
   resultado de las dos letras, y no a las cuotas íntegras publicadas (§9).
9. **Cadena de excepciones del ticket.** Son dos, y las dos se prueban aquí: la del art. 75 («sin que
   pueda resultar negativa como consecuencia de tal minoración»), que vive en la escala y se prueba en
   D7, y la del art. 77.2, que es la de este *scope* y se prueba en G1 a G5. En la del art. 77.2 el
   suelo prevalece sobre las dos letras del apartado 1 cuando concurren (G4) y sobre la letra b) sola
   (G5).
10. **Este ticket no tiene umbrales en años, porcentajes ni fechas.** El único umbral del backlog es
    `$0`, que se prueba en `$0.00` (G2) y `$0.01` (G1), con el punto inferior cubierto por el resultado
    negativo de G3 (que no es una base liquidable sino el resultado de la resta) y por el ajuste de
    `-$0.01` de A3. No hay entradas de fecha ni de duración en el contrato congelado, así que
    `boundary_dates` no tiene objeto, y el *scope* solo suma y resta, así que tampoco hay divisor que
    blindar (`zero_divisor`).

## 3. Art. 56.3 — el ajuste del mínimo personal y familiar

En Castilla-La Mancha los dos mínimos son el mismo importe, así que el ajuste es `$0.00`: con la
declaración a cero (A1), con una liquidación completa (D1) y con las cuotas íntegras en su valor de
tabla (B9). A2 y A3 rompen la igualdad un céntimo en cada sentido para fijar cuál es el minuendo:
5.550,01 − 5.550,00 = **0,01** y 5.549,99 − 5.550,00 = **−0,01**, que se publica con su signo.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Adjustment_Zero_All_Zero:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Adjustment_Zero_All_Zero:
  # A1. u = $0 de todos los umbrales del ticket a la vez y lista vacía de deducciones
  # autonómicas: sin bases liquidables, con el mínimo del art. 57.1 en las dos entradas y sin
  # deducciones del art. 68. El ajuste del art. 56.3 es 5.550,00 - 5.550,00 = 0,00; el mínimo
  # no tiene base donde entrar (art. 56.2, párrafo tercero, sin base general y con base del
  # ahorro cero), así que las dos cuotas íntegras son 0,00; la cuota líquida del art. 77 es
  # 0,00 - 0,00 - 0,00 = 0,00, que el apartado 2 no tiene nada que recortar.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Adjustment_Plus_One_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Adjustment_Plus_One_Cent:
  # A2. u + 0,01 del umbral $0 del ajuste: el mínimo autonómico excede el estatal en un céntimo.
  # 5.550,01 - 5.550,00 = 0,01. Sin bases, las cuotas y la cuota líquida siguen en 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.01
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.01
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Adjustment_Minus_One_Cent_Sign_Kept:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Adjustment_Minus_One_Cent_Sign_Kept:
  # A3. u - 0,01: el mínimo autonómico queda un céntimo por debajo del estatal y el art. 56.3
  # habla de mínimos «incrementados o disminuidos», así que el ajuste es -0,01 y se conserva
  # (ADR 003 §4.1: fuera de las deducciones en cuota y de los supuestos que la ley acota, el
  # signo se conserva y se ve). 5.549,99 - 5.550,00 = -0,01.
  definition result.regional_personal_and_family_allowance equals $5,549.99
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = -$0.01
  assertion result.regional_net_tax_liability = $0.00
```

## 4. Art. 73 — los límites de la escala autonómica del art. 13 bis

Los casos de este apartado aíslan la escala con `regional_personal_and_family_allowance` a `$0.00`:
el mínimo no aporta parte alguna de la base (art. 56.2), de modo que la cuota general es la columna
«Cuota íntegra» del art. 13 bis sin más y el ajuste del art. 56.3 queda en `$0.00` mientras los dos
mínimos coincidan. B9 vuelve al mínimo del art. 57.1 para fijar el último tramo abierto.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_12450:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_12450:
  # B1. Primer límite del art. 13 bis: 12.450,00 x 9,50 % = 1.182,75, la columna del BOE.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,182.75
  assertion result.regional_net_tax_liability = $1,182.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_12450_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_12450_Plus_Cent:
  # B2. u + 0,01 del primer límite: 0,01 x 12,00 % = 0,0012 -> $0.00, así que el límite
  # pertenece al tramo inferior (ADR 003 §1.2.2) y la cuota no se mueve: 1.182,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $1,182.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_20200:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_20200:
  # B3. Segundo límite: 1.182,75 + 7.750,00 x 12,00 % = 1.182,75 + 930,00 = 2.112,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,112.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_20200_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_20200_Plus_Cent:
  # B4. u + 0,01: 0,01 x 15,00 % = 0,0015 -> $0.00 y la cuota sigue en 2.112,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $20,200.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,112.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_35200:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_35200:
  # B5. Tercer límite: 2.112,75 + 15.000,00 x 15,00 % = 2.112,75 + 2.250,00 = 4.362,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $35,200.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,362.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_35200_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_35200_Plus_Cent:
  # B6. u + 0,01: 0,01 x 18,50 % = 0,00185 -> $0.00 y la cuota sigue en 4.362,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $35,200.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $4,362.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_60000:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_60000:
  # B7. Último límite de la tabla: 4.362,75 + 24.800,00 x 18,50 % = 4.362,75 + 4.588,00 =
  # 8.950,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,950.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_60000_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Limit_60000_Plus_Cent:
  # B8. u + 0,01 del último límite: el tramo es «En adelante» al 22,50 %; 0,01 x 22,50 % =
  # 0,00225 -> $0.00 y la cuota sigue en 8.950,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $60,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $8,950.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Open_Bracket_400000:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_General_Scale_Open_Bracket_400000:
  # B9. El último tramo del art. 13 bis no tiene techo, al contrario que el art. 63.1 LIRPF.
  #   Escala de 400.000,00: 8.950,75 + 340.000,00 x 22,50 % = 8.950,75 + 76.500,00 = 85.450,75.
  #   Art. 74.1.2.º: el mínimo de 5.550,00 cabe en la base y su escala es 527,25.
  #   Cuota general: 85.450,75 - 527,25 = 84.923,50. Con la escala estatal (24,50 % a partir de
  #   300.000,00) serían 86.923,50, así que el caso discrimina la tabla autonómica.
  #   Ajuste del art. 56.3: 5.550,00 - 5.550,00 = 0,00. Sin deducciones, la cuota líquida es la
  #   cuota íntegra.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $400,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $84,923.50
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $84,923.50
```

## 5. Art. 73 — los límites de la escala del ahorro del art. 76.1.º

Sin base general y con el mínimo a `$0.00`, la base del ahorro pasa entera a la escala del art. 76 y la
cuota es la columna «Cuota íntegra» de su tabla: 570,00 / 5.190,00 / 22.440,00 / 35.940,00.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_6000:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_6000:
  # C1. Primer límite del ahorro: 6.000,00 x 9,5 % = 570,00. La cuota general es 0,00.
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
  assertion result.regional_net_tax_liability = $570.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_6000_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_6000_Plus_Cent:
  # C2. u + 0,01: 0,01 x 10,5 % = 0,00105 -> $0.00 y la cuota sigue en 570,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $6,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_50000:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_50000:
  # C3. Segundo límite: 570,00 + 44.000,00 x 10,5 % = 570,00 + 4.620,00 = 5.190,00.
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
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_50000_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_50000_Plus_Cent:
  # C4. u + 0,01: 0,01 x 11,5 % = 0,00115 -> $0.00 y la cuota sigue en 5.190,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $50,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_200000:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_200000:
  # C5. Tercer límite: 5.190,00 + 150.000,00 x 11,5 % = 5.190,00 + 17.250,00 = 22.440,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_200000_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_200000_Plus_Cent:
  # C6. u + 0,01: 0,01 x 13,5 % = 0,00135 -> $0.00 y la cuota sigue en 22.440,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $200,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_300000:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_300000:
  # C7. Último límite: 22.440,00 + 100.000,00 x 13,5 % = 22.440,00 + 13.500,00 = 35.940,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_300000_Plus_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Scale_Limit_300000_Plus_Cent:
  # C8. u + 0,01: el tramo es «En adelante» al 15 %; 0,01 x 15 % = 0,0015 -> $0.00 y la cuota
  # sigue en 35.940,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $300,000.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_savings_gross_tax = $35,940.00
```

## 6. Arts. 73 y 56.2 — el mínimo modula las dos escalas y el art. 75 lo aparta

Con el mínimo del art. 57.1 (`$5,550.00`) el art. 74.1.2.º resta la escala de la parte de la base
general que le corresponde, **527,25**, y el art. 56.2 reparte el mínimo entre las dos bases cuando la
general no lo absorbe entera.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Tax_Liability_Both_Bases:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Tax_Liability_Both_Bases:
  # D1. Las dos bases con el mínimo del art. 57.1 en las dos entradas.
  #   Art. 74.1.1.º: escala de 12.450,00 = 1.182,75.
  #   Art. 74.1.2.º: el mínimo de 5.550,00 cabe en la base general (art. 56.2, párrafo primero)
  #   y su escala es 5.550,00 x 9,50 % = 527,25. Cuota general: 1.182,75 - 527,25 = 655,50.
  #   Ahorro: 6.000,00 x 9,5 % = 570,00 sin parte del mínimo que restar.
  #   Art. 73: 655,50 + 570,00 = 1.225,50. Ajuste del art. 56.3: 0,00.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $6,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $655.50
  assertion result.regional_savings_gross_tax = $570.00
  assertion result.regional_net_tax_liability = $1,225.50

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Only_With_Minimum:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Savings_Only_With_Minimum:
  # D2. Sin base general: el art. 56.2, párrafo tercero, manda el mínimo íntegro al ahorro.
  #   Ahorro: escala de 10.000,00 = 570,00 + 4.000,00 x 10,5 % = 570,00 + 420,00 = 990,00;
  #   escala de la parte del mínimo, 5.550,00 x 9,5 % = 527,25. Cuota: 990,00 - 527,25 =
  #   462,75. La cuota general es 0,00 y el art. 73 no tiene nada que sumar.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_net_tax_liability = $462.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Net_Liability_Both_Letters:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Net_Liability_Both_Letters:
  # D3. Las dos bases y las dos minoraciones del art. 77.1 en la misma liquidación.
  #   General: escala de 30.000,00 = 2.112,75 + 9.800,00 x 15,00 % = 2.112,75 + 1.470,00 =
  #   3.582,75; menos la escala del mínimo, 527,25: 3.055,50.
  #   Ahorro: 990,00 - 0,00 = 990,00.
  #   Art. 73: 3.055,50 + 990,00 = 4.045,50.
  #   Art. 77.1.a): 1.000,00 x 50 % = 500,00.
  #   Art. 77.1.b): 1.234,56 + 0,44 = 1.235,00.
  #   4.045,50 - 500,00 - 1.235,00 = 2.310,50.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.00
  definition result.regional_deductions equals [$1,234.56; $0.44]
  assertion result.regional_general_gross_tax = $3,055.50
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_net_tax_liability = $2,310.50

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_Art_75:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_Art_75:
  # D4. Art. 75: anualidades de 6.000,00 < base general de 30.000,00 y sin derecho de los hijos
  # al mínimo por descendientes, así que la escala se aplica por separado.
  #   Anualidades: 6.000,00 x 9,50 % = 570,00.
  #   Resto 24.000,00: 1.182,75 + 7.750,00 x 12,00 % = 1.182,75 + 930,00 = 2.112,75, más
  #   3.800,00 x 15,00 % = 570,00: total 2.682,75. Cuantía total: 570,00 + 2.682,75 = 3.252,75.
  #   Minoración: el mínimo de 5.550,00 incrementado en 1.980,00 son 7.530,00, que cabe en la
  #   base; su escala es 7.530,00 x 9,50 % = 715,35.
  #   3.252,75 - 715,35 = 2.537,40.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $2,537.40
  assertion result.regional_net_tax_liability = $2,537.40

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_With_Descendants_Allowance:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_With_Descendants_Allowance:
  # D5. La misma liquidación que D4 con los hijos con derecho al mínimo por descendientes del
  # art. 58: el art. 75 no se aplica y rige el art. 74.1, 3.582,75 - 527,25 = 3.055,50. El
  # booleano es la condición negativa que el texto pone a la especialidad del art. 75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $3,055.50

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_Equal_To_Base:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_Equal_To_Base:
  # D6. Frontera del art. 75: «cuando el importe de aquellas sea inferior a la base liquidable
  # general». Con anualidades iguales a la base (6.000,00) no se cumple el supuesto y rige el
  # art. 74.1: escala de 6.000,00 = 570,00; escala de la parte del mínimo, 527,25;
  # 570,00 - 527,25 = 42,75.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $42.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_Minus_One_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Food_Annuities_Minus_One_Cent:
  # D7. Frontera del art. 75 por abajo y su suelo: 5.999,99 < 6.000,00, así que la
  # especialidad sí se aplica y la cuota pasa de 42,75 a 0,00.
  #   Anualidades 5.999,99 x 9,50 % = 569,999050 -> 570,00.
  #   Resto 0,01 x 9,50 % = 0,00095 -> 0,00. Cuantía total: 570,00.
  #   Minoración: el mínimo de 5.550,00 incrementado en 1.980,00 son 7.530,00, que no cabe en
  #   la base de 6.000,00; la parte de esa base sobre la que se aplica la escala es la base
  #   entera y su escala es 570,00. 570,00 - 570,00 = 0,00, «sin que pueda resultar negativa».
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $6,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $5,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Minimum_Split_Between_Bases:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Minimum_Split_Between_Bases:
  # D8. Art. 56.2, párrafo segundo: la base general (2.000,00) es inferior al mínimo (5.550,00),
  # así que el mínimo forma parte de ella por 2.000,00 «y de la base liquidable del ahorro por
  # el resto», 3.550,00.
  #   General: escala de 2.000,00 - escala de 2.000,00 = 190,00 - 190,00 = 0,00.
  #   Ahorro: escala de 10.000,00 = 990,00; escala de 3.550,00 = 3.550,00 x 9,5 % = 337,25;
  #   990,00 - 337,25 = 652,75.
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

## 7. Art. 77.1.a) — el 50 % del agregado de los apartados 2 a 5 del art. 68

La letra a) resta «El 50 por ciento del importe total de las deducciones previstas en los apartados 2,
3, 4 y 5 del artículo 68». Sobre el agregado, no sobre cada deducción, y redondeado una vez al céntimo
alejándose de cero (ADR 004 §9). Con la cuota general del primer tramo (1.182,75) las cinco cuotas
líquidas son 582,75 / 682,74 / 682,72 / 1.182,74 / 1.182,75.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Half_Exact:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Half_Exact:
  # E1. Mitad exacta: 1.200,00 x 50 % = 600,00. 1.182,75 - 600,00 = 582,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,200.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $582.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Half_Lower_Half_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Half_Lower_Half_Cent:
  # E2. Agregado impar: 1.000,01 x 50 % = 500,005, que se redondea a 500,01 alejándose de cero.
  # 1.182,75 - 500,01 = 682,74. Con redondeo al par la mitad sería 500,00 y la cuota 682,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $682.74

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Half_Upper_Half_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Half_Upper_Half_Cent:
  # E3. Segundo medio céntimo: 1.000,05 x 50 % = 500,025 -> 500,03.
  # 1.182,75 - 500,03 = 682,72. Con redondeo al par sería 500,02 y 682,73.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $1,000.05
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $682.72

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Half_Of_One_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Half_Of_One_Cent:
  # E4. u = $0,01 del agregado: 0,01 x 50 % = 0,005 -> 0,01, así que el último céntimo del
  # agregado sí se resta. 1.182,75 - 0,01 = 1.182,74.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.01
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,182.74

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Half_Negative_Aggregate_Clamped:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Half_Negative_Aggregate_Clamped:
  # E5. Clase `negative_money` sobre el agregado del art. 68: -1.000,00 está fuera del dominio
  # del llamador y una deducción en cuota nunca es negativa (ADR 003 §4.1), así que se acota en
  # 0,00 y su mitad es 0,00. Sin el acotado, la mitad sería -500,00 y restingarla subiría la
  # cuota a 1.682,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals -$1,000.00
  definition result.regional_deductions equals []
  assertion result.regional_net_tax_liability = $1,182.75
```

## 8. Art. 77.1.b) — la lista de deducciones autonómicas

`regional_deductions` recorre los dos extremos de la lista (vacía en A1 y en todos los casos de escala,
de un solo elemento en F1 y en G1 a G4) y fija el acotado por sumando del ADR 003 §4.1: `-$250.00` aporta `$0.00` y no reduce la suma, y en
`[-$250.00; $100.00]` solo se resta 100,00.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Regional_Singleton_List:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Regional_Singleton_List:
  # F1. Lista de un solo elemento: 1.182,75 - 100,00 = 1.082,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$100.00]
  assertion result.regional_net_tax_liability = $1,082.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Regional_List_Summed:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Regional_List_Summed:
  # F2. Tres deducciones autonómicas: 250,00 + 300,00 + 105,00 = 655,00;
  # 1.182,75 - 655,00 = 527,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$250.00; $300.00; $105.00]
  assertion result.regional_net_tax_liability = $527.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Regional_Negative_Deduction_Clamped:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Regional_Negative_Deduction_Clamped:
  # F3. Clase `negative_money` dentro de la lista: -250,00 se acota en 0,00 (ADR 003 §4.1) y la
  # cuota queda en 1.182,75. Sin el acotado sería 1.432,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00]
  assertion result.regional_net_tax_liability = $1,182.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Regional_Mixed_List_Clamped_Per_Item:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Regional_Mixed_List_Clamped_Per_Item:
  # F4. El acotado es por sumando y no por el total: -250,00 aporta 0,00 y 100,00 aporta 100,00,
  # así que se restan 100,00 y la cuota es 1.082,75. Acotar la suma daría 100,00 - 250,00 =
  # -150,00 -> 0,00 y la cuota quedaría en 1.182,75.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [-$250.00; $100.00]
  assertion result.regional_net_tax_liability = $1,082.75
```

## 9. Art. 77.2 — el suelo `$0` de la cuota líquida

«El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo». Sobre la
cuota general de 1.182,75, los tres puntos del umbral: G1 deja `0,01`, G2 deja `0,00` exacto y G3
dejaría `-0,01`, que el apartado 2 lleva a `0,00`. G4 y G5 fijan que el suelo se aplica una sola vez,
al resultado de las dos letras juntas.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Minus_One_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Minus_One_Cent:
  # G1. u - 0,01 del resultado: 1.182,75 - 1.182,74 = 0,01, que el apartado 2 no recorta.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,182.74]
  assertion result.regional_net_tax_liability = $0.01

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Exactly_Zero:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Exactly_Zero:
  # G2. u del umbral $0: 1.182,75 - 1.182,75 = 0,00 exacto, sin recorte que aplicar.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,182.75]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Plus_One_Cent:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Plus_One_Cent:
  # G3. u + 0,01 del resultado: 1.182,75 - 1.182,76 = -0,01, que el apartado 2 lleva a 0,00.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals [$1,182.76]
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Over_Both_Letters:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Over_Both_Letters:
  # G4. El suelo actúa sobre el resultado de las dos letras juntas y no sobre cada una: la letra
  # a) resta 50,00 y la b) 1.200,00; 1.182,75 - 50,00 - 1.200,00 = -67,25 -> 0,00. La cuota
  # íntegra publicada no se recorta.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$1,200.00]
  assertion result.regional_general_gross_tax = $1,182.75
  assertion result.regional_net_tax_liability = $0.00

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Without_Gross_Tax:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Floor_Without_Gross_Tax:
  # G5. Sin cuota íntegra y con deducciones: 0,00 - 50,00 - 50,00 = -100,00, que el art. 77.2
  # deja en 0,00. Es el límite inferior del umbral $0: por debajo solo hay resultados negativos,
  # que no son una base liquidable.
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $100.00
  definition result.regional_deductions equals [$50.00]
  assertion result.regional_net_tax_liability = $0.00
```

## 10. Clase `negative_money` sobre las bases liquidables

Las bases liquidables pueden ser negativas (arts. 48.a y 50.3 LIRPF) y su signo se conserva hasta la
escala: una base general negativa equivale a «no existe base liquidable general» (art. 56.2, párrafo
tercero), y una base del ahorro negativa no es una parte de base a la que aplicar los tipos del art. 76.
En los dos casos la cuota correspondiente es `$0.00` y la otra no se toca.

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Negative_General_Base:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Negative_General_Base:
  # H1. Clase `negative_money`: base general de -5.000,00 con una base del ahorro de 10.000,00.
  #   Art. 56.2, párrafo tercero: no hay base general, así que el mínimo de 5.550,00 pasa entero
  #   al ahorro. La cuota general es 0,00.
  #   Ahorro: escala de 10.000,00 = 990,00; escala del mínimo, 527,25; 990,00 - 527,25 = 462,75.
  #   Ajuste del art. 56.3: 5.550,00 - 5.550,00 = 0,00, que no se recorta aunque la base sea
  #   negativa: el recorte del ADR 003 §4.1 es de las deducciones, no del ajuste.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_allowance_adjustment = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_net_tax_liability = $462.75

#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM14_Negative_Savings_Base:
  output result scope CastileLaMancha_tax_liability.CastileLaManchaTaxLiability

scope Test_Oracle_CastileLaMancha_W2CM14_Negative_Savings_Base:
  # H2. Clase `negative_money`: base del ahorro de -1.000,00 con base general de 12.450,00. El
  # art. 76 grava «la parte de base liquidable del ahorro que exceda … del importe del mínimo», y
  # una base negativa no es una parte de base gravable: la cuota del ahorro es 0,00.
  #   General: 1.182,75 - 527,25 = 655,50, que no se toca.
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.state_personal_and_family_allowance equals $5,550.00
  definition result.general_taxable_base equals $12,450.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.article_68_2_to_68_5_deductions equals $0.00
  definition result.regional_deductions equals []
  assertion result.regional_general_gross_tax = $655.50
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_net_tax_liability = $655.50
```

## 11. Resumen de la cobertura de este fichero

| Requisito del ticket | Casos |
| :--- | :--- |
| Art. 56.3, ajuste del mínimo con su signo y sin recorte | A1, A2, A3, B9, D1, H1 |
| Art. 73, suma de las dos cuotas íntegras y su publicación | D1, D2, D3, D8, H1, H2 |
| Art. 13 bis, los cuatro límites de tramo y el último abierto | B1 a B9 |
| Art. 76.1.º, los cuatro límites de tramo de la escala del ahorro | C1 a C8 |
| Art. 74.1.2.º, la escala de la parte del mínimo en la base | D1, D4, D5, D6, D7, D8 |
| Art. 75, anualidades por alimentos y su suelo | D4, D5, D6, D7 |
| Art. 77.1.a), 50 % del agregado y medio céntimo | E1, E2, E3, E4, E5 |
| Art. 77.1.b), lista de deducciones autonómicas | A1, F1, F2, F3, F4 |
| Art. 77.2, suelo `$0` en `u - 0,01`, `u` y `u + 0,01` | G1, G2, G3, G4, G5 |
| Clase `negative_money` | A3, E5, F3, F4, H1, H2 |
| Clase `empty_and_singleton_list` | A1 y los casos de escala (`[]`), F1 y G1 a G4 (lista de un solo elemento) |

La frontera `$0` del backlog (art. 77.2) se prueba en `$0.00` (G2) y en `$0.01` (G1); el punto inferior
es el resultado negativo de G3 y de G5, que no son bases liquidables sino el resultado de la resta. No
hay umbrales en años ni en porcentajes en este ticket: el 50 % del art. 77.1.a) se prueba en sus dos
mitades de céntimo (E2, E3) y en el céntimo completo (E4), y el 1.980 del art. 75 en los dos lados de la
frontera de su supuesto (D6, D7).
