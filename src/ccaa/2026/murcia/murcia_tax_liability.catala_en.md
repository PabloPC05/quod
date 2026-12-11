> Module Murcia_tax_liability
> Using Fiscal_types
> Using Murcia_scale

# Decreto Legislativo 1/2010 (Región de Murcia) y Ley 35/2006 (LIRPF), arts. 73 y 77 — cuota íntegra y cuota líquida autonómicas

Cierre de la capa autonómica murciana. El *scope* publica las seis magnitudes con las que la comunidad
entrega su cuota al Modelo 100: el mínimo personal y familiar del gravamen autonómico y el ajuste que
resulta frente al estatal (art. 56.3 LIRPF), las dos cuotas íntegras del art. 73 LIRPF y la cuota
líquida autonómica del art. 77 LIRPF, que disminuye la cuota íntegra en el 50 por ciento de las
deducciones de los apartados 2, 3, 4 y 5 del art. 68 y en el importe de las deducciones autonómicas del
capítulo I del título I del Decreto Legislativo 1/2010, con el suelo del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, texto consolidado fijado en `sources/MANIFEST.json`). Ninguno de los artículos 73,
74 y 77 LIRPF figura entre los preceptos con redacción de efectos 1 de enero de 2027 que enumera
`sources/README.md`, así que el texto de `2026/` es el vigente durante el ejercicio 2026. La norma de la
comunidad es `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (Decreto Legislativo 1/2010, de 5 de
noviembre; norma `CCAA_MURCIA` del `sources/MANIFEST.json`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), de la que este cierre solo cita el capítulo I del título I:
sus deducciones entran ya calculadas como `list of money` (art. 77.1.b LIRPF) y su escala la implementa
`Murcia_scale` (W2-MU-01). Las notas de consolidación del art. 74 y del art. 77 no forman parte del
texto articulado y se transcriben como citas, sin entrar en el modelo.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 2 y 56.2 y los arts. 73 a 76
LIRPF en `Murcia_scale.MurciaGrossTax` (W2-MU-01), que este *scope* invoca como sub-*scope* con las dos
bases liquidables, el mínimo estatal —que es el autonómico murciano— y los dos datos del art. 75. El
ajuste del art. 56.3 lo consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres
magnitudes de cuota son `input` de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

Decisiones de modelado que la letra de los preceptos no cierra y que se aplican aquí:

1. **El mínimo autonómico murciano es el estatal, y el ajuste del art. 56.3 es cero.** El art. 56.3
   LIRPF forma el mínimo personal y familiar con los mínimos de los arts. 57 a 60 «incrementados o
   disminuidos a efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido
   aprobados por la Comunidad Autónoma», y el capítulo I del título I del Decreto Legislativo 1/2010 no
   aprueba ninguno: solo tiene el art. 1 (deducciones) y el art. 2 (escala). Por eso
   `regional_personal_and_family_allowance` devuelve el mínimo estatal sin modular y
   `regional_allowance_adjustment` es `$0.00` (ADR 004 §2, decisión «LIRPF 56.3 y Murcia 1» del
   fragmento del Planner). No es un supuesto de hecho que no se modele, sino la ausencia de la
   aprobación que el precepto exige para modular.

2. **El 50 por ciento del art. 77.1.a) se arrastra en `decimal`, como fija la spec congelada.** La
   `catala-metadata` del ticket declara los tres internos de la suma en `decimal`
   (`article_68_half_of_deductions`, `regional_deductions_total` y `total_deductions`), de modo que la
   mitad de un importe de un céntimo —medio céntimo— no se redondea al calcularla y entra en el único
   redondeo de la cuota líquida, que se hace al convertir la resta a `money` una sola vez (ADR 003
   §3.d.1 y `AGENTS.md` §5.4). Es la forma del cierre de Madrid (`W2-M-18`); los de Andalucía y Galicia
   la llevan en `money` porque así lo fija su propia spec, y con un solo factor las dos dan el mismo
   céntimo, pero con el medio céntimo encadenado no.

3. **Cada sumando se acota en `$0` por separado (ADR 003 §4.1).** Los dos sumandos del art. 77.1 llegan
   del llamador y se acotan antes de restar: el agregado del art. 68.2 a 68.5, para que una mitad
   negativa no **aumente** la cuota, y cada elemento de `regional_deductions`, para que una deducción
   negativa no reste de las demás. El acotado es por sumando y no sobre el total porque el precepto suma
   deducciones y una deducción negativa no existe: el único recorte que la ley ordena sobre la cuota es
   el suelo del apartado 2.

4. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla base del apartado 1 lleva
   `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el resultado es
   negativo, igual que el art. 67.2 en `StateNetTaxLiability`. No se escribe como condición negativa de
   la regla base ni como `Money.max` de una regla sin excepción (`AGENTS.md` §1.2): el apartado 2 es un
   supuesto de hecho propio —«El resultado [...] no podrá ser negativo»— con su consecuencia propia.

5. **La lista `regional_deductions` entra con las incompatibilidades resueltas (ADR 004 §2).** Las
   deducciones del capítulo I del título I del Decreto Legislativo 1/2010 son incompatibles entre sí en
   varios supuestos —vivienda habitual de jóvenes frente a familias numerosas, las tres deducciones por
   inversión en entidades «para las mismas inversiones», el arrendamiento frente a la inversión en
   vivienda— y la elección es del contribuyente. El llamador aporta la lista de las que aplica, con
   `$0.00` en las que no, y este *scope* solo suma el importe del art. 77.1.b). El cierre no puede
   elegir entre incompatibles por su cuenta porque no conoce las circunstancias que las excluyen.

6. **Las deducciones autonómicas no se invocan como sub-*scope*.** Cada una exige los hechos de su
   apartado del art. 1 y su acreditación documental, así que sus importes llegan ya calculados como
   `list of money`; el art. 77.1.b) solo manda restar «el importe de las deducciones», y esa suma la
   hace este *scope* con `Money.sum`.

7. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts. 50.1
   y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3): `Murcia_scale` la acota
   en el reparto del mínimo del art. 56.2 y `Fiscal_math.ProgressiveScale` no grava por debajo de
   `$0.00`, de modo que una base negativa da cuota cero y el suelo del art. 77.2 deja la cuota líquida
   en `$0.00`. Un mínimo estatal negativo, un agregado de deducciones fuera de contrato o una lista con
   importes no redondeados son errores de quien llama y no se corrigen aquí: el módulo solo acota lo que
   podría aumentar la cuota (decisión 3) y lo que la ley manda acotar (decisión 4).

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

- <small>Se modifica el apartado 1, con efectos desde 1 de enero de 2011, por el art. 62.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

- <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2010 por el art. 68.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

- <small>Se modifica por la disposición final 2.9 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

- <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2009 por el art. 67.2 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)</small>

- <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2008 por el art. 67.2 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

## Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/murcia.json`, ticket
`W2-MU-18`, huella `f1ab541bdd5a16762f8a3033dbb8e53731c051bc2dcc542ee6f83136b40b0388`) y se reproduce
aquí completa y sin cambios, con la línea del sub-*scope* ya declarada.

```catala-metadata
declaration scope MurciaTaxLiability:
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 56.3 LIRPF: el mínimo autonómico de la Región de Murcia es el estatal, porque la
  # Comunidad no ha aprobado incrementos ni disminuciones.
  input state_personal_and_family_allowance content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2010 y de su disposición transitoria única que el contribuyente aplica,
  # cada una ya con sus límites y con las incompatibilidades resueltas por quien llama.
  input regional_deductions content list of money
  internal article_68_half_of_deductions content decimal
  internal regional_deductions_total content decimal
  internal total_deductions content decimal
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Murcia_scale.MurciaGrossTax
  output regional_personal_and_family_allowance content money
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  # Art. 77.2 LIRPF: «El resultado de las operaciones a que se refiere el apartado anterior
  # no podrá ser negativo».
  output regional_net_tax_liability content money
```

```catala
scope MurciaTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan los arts. 2 y 56.2 y los arts. 74
  # a 76 LIRPF en Murcia_scale.MurciaGrossTax (W2-MU-01), que recibe las dos bases liquidables, el
  # mínimo estatal —el autonómico murciano— y los dos datos del art. 75.
  definition gross_tax_scope.general_taxable_base equals
    general_taxable_base
  definition gross_tax_scope.savings_taxable_base equals
    savings_taxable_base
  definition gross_tax_scope.state_personal_and_family_allowance equals
    state_personal_and_family_allowance
  definition gross_tax_scope.food_annuities_to_children equals
    food_annuities_to_children
  definition gross_tax_scope.children_entitled_to_descendants_allowance equals
    children_entitled_to_descendants_allowance

  # Art. 56.3 LIRPF: el mínimo personal y familiar del gravamen autonómico se modula «en los
  # importes que [...] hayan sido aprobados por la Comunidad Autónoma». El capítulo I del título I
  # del Decreto Legislativo 1/2010 no aprueba ninguno —solo tiene el art. 1 (deducciones) y el
  # art. 2 (escala)—, así que el mínimo murciano es el estatal y el ajuste es $0.00.
  definition regional_personal_and_family_allowance equals
    state_personal_and_family_allowance

  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 73 LIRPF: «la suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la
  # base liquidable general y del ahorro, respectivamente». Cada cuota se publica por separado
  # porque el art. 80.2 LIRPF las necesita para diferenciar el tipo de cada tipo de renta
  # (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  definition regional_gross_tax equals
    gross_tax_scope.regional_gross_tax

  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el agregado
  # se acota en $0.00 para que un importe fuera de dominio no la aumente (ADR 003 §4.1), y la mitad
  # se lleva en `decimal` porque la spec congelada la declara así: el medio céntimo no se redondea
  # aquí y entra en el único redondeo de la cuota líquida (ADR 003 §3.d.1). El otro 50 % lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  definition article_68_half_of_deductions equals
    (decimal of (Money.max of $0, (article_68_2_to_68_5_deductions))) * 50%

  # Art. 77.1.b) LIRPF: «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en $0.00 por la misma razón: una deducción negativa no resta de las demás ni
  # sube la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del capítulo I del título
  # I del Decreto Legislativo 1/2010 ya resueltas por el llamador (ADR 004 §2).
  definition regional_deductions_total equals
    decimal of (Money.sum of (map each amount among regional_deductions to
      (Money.max of $0, amount)))

  # Art. 77.1 LIRPF: la suma que disminuye la cuota íntegra autonómica, «a) [...] b) [...]».
  definition total_deductions equals
    article_68_half_of_deductions + regional_deductions_total

  # Art. 77.1 LIRPF: cuota líquida autonómica. Toda la resta se hace en `decimal` y se convierte a
  # `money` una sola vez con `$1.00 * ...`, que es el único redondeo de la cadena (ADR 003 §3.d.1).
  definition regional_net_tax_liability_before_floor equals
    $1.00 * ((decimal of regional_gross_tax) - total_deductions)

  # Art. 77.1 LIRPF: la cuota líquida autonómica.
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    regional_net_tax_liability_before_floor

  # Art. 77.2 LIRPF: «El resultado de las operaciones a que se refiere el apartado anterior no podrá
  # ser negativo».
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```

## Notas de modelado

1. **Contrato del sub-*scope*.** `gross_tax_scope` recibe las cinco entradas de
   `Murcia_scale.MurciaGrossTax`: las dos bases liquidables (W1-14), el mínimo estatal (W1-11) —que
   Murcia no modula, decisión 1— y los dos datos del art. 75 LIRPF. No se le pasa ningún mínimo
   autonómico porque no existe: el que grava la escala es el estatal. La magnitud que la cuota líquida
   disminuye es `gross_tax_scope.regional_gross_tax` —la suma del art. 73—, de modo que la resta del
   art. 77.1 se hace una sola vez sobre la cuota íntegra completa y no cuota a cuota.

2. **Redondeo (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** Las cuotas íntegras y el ajuste son restas y sumas
   de importes que `Murcia_scale` ya devuelve al céntimo; la suma de `regional_deductions` es exacta
   porque sus elementos son céntimos ya redondeados; y la cadena 77.1 se compone en `decimal` con una
   sola conversión a `money` al final. El medio céntimo del art. 77.1.a) es lo que se ve en
   `Test_W2MU18_Coder_Medio_Centimo_Art_77_1_a`: un céntimo de deducción deja la cuota en el mismo
   céntimo —2.028,345 se redondea a 2.028,35— mientras que tres céntimos ya la bajan uno
   (`Test_W2MU18_Coder_Medio_Centimo_Al_Alza_Art_77_1_a`: 2.028,335 → 2.028,34).

3. **Frontera de `$0` del art. 77.2.** El suelo se prueba en `$0.00` exacto
   (`Test_W2MU18_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2MU18_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2MU18_Coder_Suelo_Cero_Por_Debajo`); el punto inferior negativo no es una cuota líquida, sino
   el supuesto que el apartado 2 recorta.

4. **Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, las deducciones
   autonómicas y la base liquidable general se prueban negativos. La lista `regional_deductions` se
   prueba además vacía (`Test_W2MU18_Coder_Minimo_Estatal_Sin_Ajuste_Art_56_3`) y con un solo importe
   (`Test_W2MU18_Coder_Cuota_Liquida_Estructura_Art_77_1`), que son los dos extremos de su recorrido.

5. **Art. 75 encadenado.** Los datos de las anualidades por alimentos entran al sub-*scope* de la escala
   y la especialidad se dispara allí, no aquí: `Test_W2MU18_Coder_Anualidades_Art_75` fija la cuota de
   1.789,25 euros que resulta de aplicar la escala a las anualidades y al resto de la base con la
   minoración del mínimo incrementado en 1.980 euros, frente a los 2.028,35 de la regla general que fija
   `Test_W2MU18_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75`.

6. **El ajuste del art. 56.3 es cero en Murcia y no un importe sin modelar.** `$0.00` es el resultado de
   la resta entre dos mínimos que la Comunidad no ha separado; si el Planner aprobara en el futuro
   cuantías murcianas del mínimo, el cambio entra por `regional_personal_and_family_allowance` y este
   *scope* ya lo propaga al ajuste sin tocar el art. 77.

7. **Salidas.** Las seis salidas son la interfaz de la comunidad: las cuatro de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20), el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y `regional_personal_and_family_allowance`
   publica el mínimo autonómico con el que ese mismo consumidor compone el total del art. 56.3. Los
   cuatro campos `internal` no se exportan.
