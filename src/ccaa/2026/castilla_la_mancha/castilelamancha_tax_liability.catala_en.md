> Module CastileLaMancha_tax_liability
> Using Fiscal_types
> Using CastileLaMancha_scale

# Ley 8/2013 (Castilla-La Mancha) y Ley 35/2006 (LIRPF) — arts. 56.3, 73 y 77. Cierre de la comunidad: ajuste del mínimo y cuota líquida autonómica

Cierre de la capa autonómica de Castilla-La Mancha. El módulo publica las cuatro magnitudes con
las que la comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del
art. 56.3 LIRPF —la diferencia entre el mínimo autonómico y el mínimo estatal antes de la
modulación—, las dos cuotas íntegras del art. 73 LIRPF y la cuota líquida autonómica del art. 77
LIRPF, que disminuye la cuota íntegra en el 50 por ciento de las deducciones de los apartados 2, 3,
4 y 5 del art. 68 y en las deducciones autonómicas de la Ley 8/2013, con el suelo del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley
35/2006, de 28 de noviembre, texto consolidado fijado en `sources/MANIFEST.json`). La norma
autonómica de la comunidad es la Ley 8/2013, de 21 de noviembre, de medidas tributarias, de
simplificación administrativa y en materia de función pública de Castilla-La Mancha
(`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`), pero este ticket no transcribe ninguno de sus
preceptos: sus arts. 1 a 12 nonies aportan las deducciones, que entran como datos del llamador.
Ninguno de los artículos 56, 73 y 77 LIRPF figura entre los preceptos con redacción de efectos 1 de
enero de 2027 que enumera `sources/README.md`, de modo que el texto de `2026/` es el vigente
durante el ejercicio 2026. Las notas de consolidación (`<small>`) que el BOE cuelga de los
apartados transcritos se reproducen como notas y no forman parte del texto articulado.

La cuota íntegra autonómica del art. 73 no se recalcula aquí: la publican los arts. 13 bis de la
Ley 8/2013 y 56.2 y 73 a 76 LIRPF en `CastileLaMancha_scale.CastileLaManchaGrossTax` (W2-CM-01),
que este *scope* invoca como sub-*scope* con las dos bases liquidables, el mínimo autonómico y los
dos datos del art. 75. El ajuste del art. 56.3 lo consume `Minimo_personal.TotalPersonalAndFamilyAllowance`
(W1-11) y las tres magnitudes de cuota son `input` de
`Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

## 1. Texto literal del BOE

### Artículo 56. Mínimo personal y familiar (apartado 3)

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2110-2116}

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

### Artículo 73. Cuota íntegra autonómica.

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2630-2632}

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

### Artículo 77. Cuota líquida autonómica.

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2704-2720}

###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

## 2. Decisiones de modelado

1. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El art. 56.3 forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o disminuidos a
   efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido aprobados por la
   Comunidad Autónoma». La Ley 8/2013 no aprueba importes propios del mínimo, de modo que el
   llamador entrega el mismo importe en `regional_personal_and_family_allowance` y en
   `state_personal_and_family_allowance` y el ajuste resulta `$0`; el *scope* calcula igualmente la
   diferencia para no romper la interfaz común de las comunidades. No se acota a `$0` porque el
   precepto admite el aumento y la disminución y el signo es el dato que la modulación necesita
   (`docs/ADR/003-convenciones-de-modelado.md` §4.1: solo se acota donde la ley lo dice).

2. **El art. 73 se publica por separado, cuota general y cuota del ahorro.** El precepto habla de «la
   suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la base liquidable
   general y del ahorro, respectivamente», y el art. 80.2 LIRPF necesita la cuota íntegra de cada
   tipo de renta para diferenciar los tipos medios (ADR 003 §3.e.5). Las dos salidas se toman del
   sub-*scope* y la resta del art. 77.1 se hace una sola vez sobre su suma, que es la cuota íntegra
   completa del art. 73.

3. **El 50 por ciento del art. 77.1.a) se lleva en `money`, como fija la spec congelada.** La
   `catala-metadata` del ticket declara `regional_half_of_article_68_deductions content money`, de
   modo que el porcentaje es un único producto sobre un importe legal y su redondeo es el nativo de
   `money` en Catala 1.3.2: al céntimo más próximo y el medio céntimo alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4), es decir `0,01 × 50 % = 0,005 → 0,01`. El módulo no
   encadena ninguna otra operación sobre ese importe —las restas del art. 77.1 son exactas sobre
   céntimos—, así que se cumple el redondeo único de ADR 003 §3.c.1, §3.c.3 y §3.d.1 sin arrastrar
   nada en `decimal`.

4. **No duplica ni adelanta el 50 por ciento estatal del art. 67.1.b).**
   `State_deductions.StateNetTaxLiability` (W1-16) resta a la cuota íntegra **estatal** el 50 por
   ciento del mismo agregado `article_68_2_to_68_5_deductions`. Este *scope* resta su mitad a la
   cuota íntegra **autonómica** y no consume ninguna salida de aquel módulo ni le pasa la suya: los
   dos reciben el importe total del llamador y cada uno aplica la mitad que el art. 67.1.b) o el
   art. 77.1.a) le atribuye.

5. **Ningún sumando del art. 77.1 puede subir la cuota líquida.** Toda deducción en cuota es una
   minoración y su importe nunca es negativo (ADR 003 §4.1, regla de las deducciones de la Oleada
   2). El agregado del art. 68.2 a 68.5 se acota en `$0` antes de aplicar el 50 por ciento y **cada
   elemento** de `regional_deductions` se acota en `$0` por separado, porque el apartado 1 suma
   deducciones y una deducción negativa no existe ni resta de las demás. El único recorte que la ley
   ordena sobre la cuota es el suelo del apartado 2.

6. **La lista `regional_deductions` entra con las del art. 13 de la Ley 8/2013 ya resueltas.** El
   art. 13.3 declara incompatibles varias deducciones entre sí y deja la elección al contribuyente,
   y el art. 13.2 deja fuera las que no cumplen sus requisitos: el llamador aporta la lista de las
   que aplica, cada una ya con sus límites, y este *scope* solo suma el importe del art. 77.1.b)
   (ADR 004 §2). Las deducciones autonómicas no se invocan como sub-*scope*: cada una exige los
   hechos de su artículo y su acreditación documental, que el cierre no conoce.

7. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla base del apartado 1 lleva
   `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el resultado
   es negativo, igual que el art. 67.2 en `StateNetTaxLiability`. No se escribe como `Money.max` de
   la regla base ni como condición negativa de ella (`AGENTS.md` §1.2): el apartado 2 es un supuesto
   de hecho propio —«el resultado [...] no podrá ser negativo»— con su consecuencia propia, y las
   excepciones se encadenan, nunca se ponen hermanas (ADR 003 §4.3).

8. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts.
   50.1 y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3):
   `CastileLaMancha_scale` la acota en el reparto del mínimo del art. 56.2 y
   `Fiscal_math.ProgressiveScale` no grava por debajo de `$0`, de modo que una base negativa da cuota
   cero y el suelo del art. 77.2 deja la cuota líquida en `$0`. Un mínimo estatal fuera de dominio,
   un agregado de deducciones fuera de contrato o una lista con importes no redondeados son errores
   de quien llama y no se corrigen aquí.

## 3. El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/castilla_la_mancha.json`,
ticket `W2-CM-14`, huella `adf0bfede80c0758f1069cde5159af86e86a0a289af3e9b8871c0548c401d85e`) y se
reproduce aquí completa y sin cambios: el sub-*scope* `gross_tax_scope`, que el esqueleto traía
comentado, se declara aquí.

```catala-metadata
declaration scope CastileLaManchaTaxLiability:
  # Arts. 56.3 y 57 a 60 LIRPF: mínimo personal y familiar a efectos autonómicos y mínimo estatal.
  # La Ley 8/2013 no aprueba importes propios, así que el llamador entrega el mismo importe en
  # las dos entradas y el ajuste del art. 56.3 resulta $0.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el art. 67.1.b)
  # a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas de los arts. 1 a 12 nonies que el contribuyente
  # aplica, cada una ya con sus límites y con la elección entre las incompatibles del art. 13.3
  # resuelta por quien llama (ADR 004 §2).
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope CastileLaMancha_scale.CastileLaManchaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope CastileLaManchaTaxLiability:
  # Contrato de las entradas:
  # -- regional_personal_and_family_allowance: money. Arts. 56.3 y 57 a 60 LIRPF: mínimo personal
  #    y familiar a efectos del gravamen autonómico; en Castilla-La Mancha es el mínimo estatal de
  #    `Minimo_personal` (W1-11), porque la Ley 8/2013 no aprueba importes propios.
  # -- state_personal_and_family_allowance: money. Arts. 56.3 y 57 a 60 LIRPF: el mismo mínimo sin
  #    la modulación autonómica, que es el que `Minimo_personal.TotalPersonalAndFamilyAllowance`
  #    (W1-11) modula con la salida `regional_allowance_adjustment`.
  # -- general_taxable_base: money. Arts. 50.1 y 56.2 LIRPF: base liquidable general (`TaxableBases`,
  #    W1-14); puede llegar negativa (arts. 48.a y 50.3).
  # -- savings_taxable_base: money. Art. 50.2 LIRPF: base liquidable del ahorro (`TaxableBases`,
  #    W1-14).
  # -- food_annuities_to_children: money. Arts. 7.k) y 75 LIRPF: anualidades por alimentos a favor
  #    de los hijos, ya calificadas por el llamador.
  # -- children_entitled_to_descendants_allowance: boolean. Arts. 58 y 75 LIRPF: true si los hijos
  #    tienen derecho al mínimo por descendientes.
  # -- article_68_2_to_68_5_deductions: money. Art. 77.1.a) LIRPF: «el importe total de las
  #    deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley», con los
  #    límites y requisitos de los arts. 69 y 70 ya aplicados.
  # -- regional_deductions: list of money. Art. 77.1.b) LIRPF y arts. 1 a 12 nonies de la Ley
  #    8/2013: deducciones autonómicas que el contribuyente aplica, cada una ya con sus límites y
  #    con la elección entre las incompatibles del art. 13.3 resuelta por quien llama (ADR 004 §2).

  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan el art. 13 bis de la Ley 8/2013 y
  # los arts. 56.2 y 74 a 76 LIRPF en CastileLaMancha_scale.CastileLaManchaGrossTax, que recibe las
  # dos bases liquidables, el mínimo autonómico y los dos datos del art. 75.
  definition gross_tax_scope.general_taxable_base equals
    general_taxable_base
  definition gross_tax_scope.savings_taxable_base equals
    savings_taxable_base
  definition gross_tax_scope.regional_personal_and_family_allowance equals
    regional_personal_and_family_allowance
  definition gross_tax_scope.food_annuities_to_children equals
    food_annuities_to_children
  definition gross_tax_scope.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 73: «la suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la base
  # liquidable general y del ahorro, respectivamente». Cada cuota se publica por separado porque el
  # art. 80.2 LIRPF las necesita para diferenciar el tipo de cada tipo de renta (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  # Art. 56.3 LIRPF: el mínimo personal y familiar del gravamen autonómico se «incrementa o
  # disminuye» respecto del estatal en los importes que aprueba la Comunidad Autónoma. El ajuste es
  # la diferencia, con su signo y sin recorte (ADR 003 §4.1). La Ley 8/2013 no aprueba importes
  # propios del mínimo, así que el llamador entrega las dos entradas iguales y el ajuste es $0.
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados
  # 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el agregado se acota
  # en $0 para que un importe fuera de dominio no la aumente (ADR 003 §4.1). El otro 50 % lo resta
  # el art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  definition regional_half_of_article_68_deductions equals
    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en $0 por la misma razón: una deducción negativa no resta de las demás ni sube
  # la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del art. 13.3 de la Ley
  # 8/2013 ya resueltas por el llamador (ADR 004 §2).
  definition regional_deductions_total equals
    Money.sum of (map each amount among regional_deductions to
      (Money.max of $0, amount))

  # Art. 77.1: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]».
  definition regional_net_tax_liability_before_floor equals
    gross_tax_scope.regional_gross_tax
      - regional_half_of_article_68_deductions
      - regional_deductions_total

  # Art. 77.1: la cuota líquida autonómica.
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    regional_net_tax_liability_before_floor

  # Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no podrá ser
  # negativo».
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```

## 4. Notas de modelado

1. **Contrato del sub-*scope*.** `gross_tax_scope` recibe las cinco entradas de
   `CastileLaMancha_scale.CastileLaManchaGrossTax`: las dos bases liquidables (W1-14), el mínimo
   autonómico (W1-11) y los dos datos del art. 75 LIRPF. No se le pasa el mínimo estatal: el
   art. 56.3 no modula el mínimo que grava la escala autonómica, solo explica la diferencia entre
   las dos cuantías, que es lo que publica `regional_allowance_adjustment`. La magnitud que la cuota
   líquida disminuye es `gross_tax_scope.regional_gross_tax` —la suma del art. 73—, de modo que la
   resta del art. 77.1 se hace una sola vez sobre la cuota íntegra completa.
2. **Redondeo (ADR 003 §3.c.2, §3.c.3, §3.d.1 y AGENTS.md §5.4).** Las cuotas íntegras y el ajuste
   son sumas y restas de importes legales que la escala ya devuelve al céntimo; el 50 por ciento es
   un único producto sobre un importe legal; y la suma de `regional_deductions` es exacta porque sus
   elementos son céntimos ya redondeados. No hay ninguna cadena con dos productos o divisiones que
   arrastrar en `decimal`, y por eso el módulo no convierte nada a `decimal`.
3. **Frontera de `$0` del art. 77.2.** El suelo se prueba en `$0.00` exacto
   (`Test_W2CM14_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2CM14_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2CM14_Coder_Suelo_Cero_Por_Debajo`); el punto inferior negativo no es una cuota líquida,
   sino el supuesto que el apartado 2 recorta.
4. **Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, las deducciones
   autonómicas y la base liquidable general se prueban negativos. `empty_and_singleton_list`:
   `regional_deductions` se prueba vacía y con un solo importe.
5. **Medio céntimo.** `0,01 × 50 % = 0,005` se redondea a `$0.01` —alejándose de cero—, de modo que
   una deducción de un céntimo minora la cuota en un céntimo y no en cero
   (`Test_W2CM14_Coder_Medio_Centimo_Art_77_1_a`); `0,03 × 50 % = 0,015` da `$0.02` y no `$0.01`
   (`Test_W2CM14_Coder_Medio_Centimo_Al_Alza_Art_77_1_a`).
6. **Salidas.** Las cuatro salidas son la interfaz de la comunidad: las tres de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20) y el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). El resto de los campos son `internal`
   y no se exportan.
