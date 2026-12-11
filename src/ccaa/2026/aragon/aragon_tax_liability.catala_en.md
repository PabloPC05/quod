> Module Aragon_tax_liability
> Using Fiscal_types
> Using Aragon_scale

# Decreto Legislativo 1/2005 (Aragón) y Ley 35/2006 (LIRPF) — arts. 56.3, 73 y 77. Cierre de la comunidad: ajuste del mínimo personal y familiar y cuota líquida autonómica

Cierre de la capa autonómica aragonesa. El *scope* publica las cuatro magnitudes con las que la
comunidad entrega su cuota al Modelo 100: las dos cuotas íntegras del art. 73 LIRPF —la de la base
liquidable general y la de la base liquidable del ahorro, que calcula W2-AR-01 sobre la escala del
art. 110-1 del Decreto Legislativo 1/2005—, la cuota líquida autonómica del art. 77 LIRPF, que
disminuye la cuota íntegra en el 50 por ciento de las deducciones de los apartados 2, 3, 4 y 5 del
art. 68 de la misma Ley y en el importe de las deducciones autonómicas del capítulo I del título I
del Decreto Legislativo 1/2005, con el suelo del art. 77.2, y el ajuste del mínimo personal y
familiar del art. 56.3 LIRPF, que en Aragón es cero porque la Comunidad no aprueba importes propios
de mínimo.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, texto consolidado fijado en `sources/MANIFEST.json`) y de
`sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (Decreto Legislativo 1/2005, de 26 de septiembre; norma
`CCAA_ARAGON` del `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`).
Ninguno de los artículos 56, 67, 73 y 77 LIRPF figura entre los ocho preceptos con redacción de
efectos 1 de enero de 2027 que enumera `sources/README.md`, de modo que el texto de `2026/` es el
vigente durante el ejercicio 2026. Las notas de consolidación que cierran los artículos transcritos
no forman parte del texto articulado y se copian aquí como citas, fuera del modelo.

La cuota íntegra autonómica no se recalcula en este módulo: la publican los arts. 56.2 y 73 a 76
LIRPF con la escala del art. 110-1 en `Aragon_scale.AragonGrossTax` (W2-AR-01), y este *scope* la
recibe por las dos entradas `general_base_regional_gross_tax` y `savings_base_regional_gross_tax`,
tal como fija la `catala-metadata` congelada. El ajuste del art. 56.3 lo consume
`Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres magnitudes de cuota son `input`
de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

## Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## Artículo 67. Cuota líquida estatal.

Se transcribe porque es el precepto que resta a la cuota íntegra **estatal** la otra mitad del
agregado del art. 68.2 a 68.5 que el art. 77.1.a) resta a la cuota íntegra autonómica: los dos
cierres consumen el mismo importe total y cada uno aplica la mitad que le atribuye su apartado.

1\. La cuota líquida estatal del Impuesto será el resultado de disminuir la cuota íntegra estatal en la suma de:

a) Las deducciones previstas en el apartado 1 y 6 del artículo 68 de esta ley.

b) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta ley.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 6.2.3 del Real Decreto-ley 29/2026, de 6 de octubre. [Ref. BOE-A-2026-20823#a6](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20823)</small>

- <small>Se deja sin efecto la modificación del apartado 1 por Resolución de 2 de octubre de 2026 que publica el Acuerdo del Congreso de los Diputados por el que se deroga el Real Decreto-ley 26/2026, de 29 de septiembre. [Ref. BOE-A-2026-20526](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20526)</small>

- <small>Se modifica el apartado 1 por el art. 6.2.3 del Real Decreto-ley 26/2026, de 29 de septiembre. [Ref. BOE-A-2026-20266#a6](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-20266)</small>

- <small>Se modifica el apartado 1 por el art. 1.43 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.3 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.1 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica el apartado 1 por la disposición final 2.7 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2008 por la disposición final 6.2.1 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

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

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/aragon.json`, ticket
`W2-AR-14`, huella `c5a6f4f0d30f88d28f169f0e45a011aa342d00dfc72a4af4f36c95423006bd9e`) y se
reproduce aquí completa y sin cambios. La spec no lleva sub-*scopes*: las dos cuotas del art. 73
entran como `input`, de modo que este módulo no invoca `Aragon_scale` como sub-*scope*.

```catala-metadata
declaration scope AragonTaxLiability:
  # Art. 73 LIRPF: cuotas íntegras autonómicas de las bases general y del ahorro, calculadas en
  # W2-AR-01 sobre la escala del art. 110-1.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 por ciento ya lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2005 que el contribuyente aplica, cada una con sus límites y con las
  # incompatibilidades ya resueltas por quien llama.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  # Art. 56.3 LIRPF: Aragón no aprueba importes propios de mínimo personal y familiar, así que el
  # ajuste autonómico es $0 y el mínimo aplicable a las dos capas es el estatal.
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope AragonTaxLiability:
  # Art. 73: «la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se
  # refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro,
  # respectivamente». Las dos cuantías las calcula W2-AR-01 y llegan ya redondeadas; se publican
  # por separado porque el art. 80.2 LIRPF las necesita para diferenciar el tipo de cada tipo de
  # renta (ADR 003 §3.e.5) y porque son dos de las cuatro salidas de la comunidad.
  definition regional_general_gross_tax equals
    general_base_regional_gross_tax

  definition regional_savings_gross_tax equals
    savings_base_regional_gross_tax

  # Art. 56.3: el mínimo personal y familiar se forma con los mínimos de los arts. 57 a 60 LIRPF
  # «incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que
  # [...] hayan sido aprobados por la Comunidad Autónoma». El capítulo I del título I del Decreto
  # Legislativo 1/2005 no aprueba ninguno —sus arts. 110-1 a 110-22 son escala y deducciones—, así
  # que no hay incremento ni disminución que aplicar y el ajuste es cero. El mínimo que modula la
  # escala autonómica es el estatal, y entra en W2-AR-01 como `personal_and_family_allowance`.
  definition regional_allowance_adjustment equals $0.00

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados
  # 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el agregado se acota
  # en $0 antes del porcentaje para que un importe fuera de dominio no aumente la cuota (ADR 003
  # §4.1). El porcentaje es un único producto sobre un importe legal, de modo que su redondeo es el
  # nativo de `money` en Catala 1.3.2 y coincide con el de `State_deductions` (W1-16), que resta la
  # otra mitad del mismo agregado a la cuota íntegra estatal por el art. 67.1.b).
  definition regional_half_of_article_68_deductions equals
    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en $0 por separado por la misma razón: una deducción negativa no minora menos
  # ni sube la cuota, y no compensa a las demás (ADR 003 §4.1). La lista llega con los límites y las
  # incompatibilidades de los arts. 110-8.3, 110-9.6, 110-16.3 y 110-19.4 ya resueltos por el
  # llamador, que entrega $0 en las deducciones que no aplican (ADR 004 §2).
  definition regional_deductions_total equals
    Money.sum of (map each amount among regional_deductions to
      (Money.max of $0, amount))

  # Art. 77.1: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]». La cuota
  # íntegra que se disminuye es la del art. 73, es decir la suma de las dos cuantías, y la resta se
  # hace una sola vez sobre esa suma.
  definition regional_net_tax_liability_before_floor equals
    (regional_general_gross_tax + regional_savings_gross_tax)
      - regional_half_of_article_68_deductions
      - regional_deductions_total

  # Art. 77.1: la cuota líquida autonómica.
  label regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability equals
    regional_net_tax_liability_before_floor

  # Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no podrá ser
  # negativo». El suelo se modela como excepción del apartado 1, con su `label`, y no como una
  # condición negativa sobre la regla general (AGENTS.md §1.2).
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```

## Notas de modelado

1. **Art. 73 — las cuotas íntegras no se recalculan.** `regional_general_gross_tax` y
   `regional_savings_gross_tax` son las dos cuantías que publica `Aragon_scale.AragonGrossTax`
   (W2-AR-01) y la spec congelada las entrega como `input` con nombre propio; el módulo las
   reexpone sin tocarlas. El art. 73 describe una suma, y esa suma es lo que la cuota líquida del
   art. 77 disminuye: la resta del apartado 1 se aplica una sola vez sobre las dos cuantías juntas.

2. **Art. 77.1.a) — el 50 por ciento se lleva en `money`.** La `catala-metadata` declara
   `regional_half_of_article_68_deductions content money`, de modo que el porcentaje es un único
   producto sobre un importe legal y no hay cadena que arrastrar en `decimal` (ADR 003 §3.c.1 y
   §3.d.1, `AGENTS.md` §5.4). Su redondeo es el nativo de `money` en Catala 1.3.2 —al céntimo más
   próximo, el medio céntimo alejándose de cero (`src/core/fiscal_types.catala_en.md` §4)—, es
   decir `0,01 × 50 % = 0,005 → 0,01` y `0,05 × 50 % = 0,025 → 0,03`. Es el mismo convenio y el mismo
   céntimo que `State_deductions.StateNetTaxLiability` (W1-16), que resta la otra mitad del mismo
   agregado a la cuota íntegra estatal por el art. 67.1.b): las dos capas reciben el importe total y
   cada una redondea su propia mitad (ADR 004 §9). La consecuencia que ese ADR documenta —con un
   agregado impar las dos mitades practicadas pueden sumar un céntimo más que la mitad legal— queda
   fijada aquí por los casos de medio céntimo y no se corrige en esta capa.

3. **Art. 77.1.a) — no duplica el 50 por ciento estatal.** El módulo resta su mitad a la cuota
   íntegra **autonómica** y no consume ninguna salida de `State_deductions` ni le pasa la suya: los
   dos scopes reciben de su llamador el importe total del agregado del art. 68.2 a 68.5 y cada uno
   aplica la mitad que el art. 67.1.b) o el art. 77.1.a) le atribuye. La minoración es la mitad y
   no el total. El agregado llega además con «los límites y requisitos de situación patrimonial
   previstos en sus artículos 69 y 70» ya aplicados: esos dos artículos recortan las deducciones del
   art. 68 por la base de la liquidación, no el importe que este cierre resta, y el contrato de la
   entrada lo deja escrito. Ningún ticket de la Oleada 1 publica ese agregado, de modo que es un
   dato del llamador (hueco ya registrado en `docs/WAVE1_BACKLOG.json`, W1-20).

4. **Art. 77.1.b) — contrato de la lista de deducciones.** `regional_deductions` llega del
   llamador con cada deducción autonómica del capítulo I del título I del Decreto Legislativo 1/2005
   ya calculada con sus límites y con las incompatibilidades de los arts. 110-8.3, 110-9.6, 110-16.3
   y 110-19.4 resueltas: la elección entre deducciones incompatibles es del contribuyente y entra
   como dato, con `$0` en las que no aplican (ADR 004 §2). El módulo se limita a sumar, acotando
   cada sumando en `$0` para que un importe negativo fuera de dominio no suba la cuota ni minore
   menos que cero (ADR 003 §4.1).

5. **Art. 77.2 — el suelo se modela con `label` y `exception`.** La regla base del apartado 1 lleva
   `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el resultado
   previo es negativo, con `consequence equals $0`. No hay ninguna condición negativa que silencie
   un `Conflict`: el apartado 2 es una regla legal propia, con su hecho propio (`AGENTS.md` §1.2).

6. **Art. 56.3 — el ajuste autonómico es cero.** El Decreto Legislativo 1/2005 no aprueba importes
   propios de mínimo personal y familiar (su capítulo I del título I son la escala del art. 110-1 y
   las deducciones de los arts. 110-2 a 110-22), así que la Comunidad no incrementa ni disminuye
   los mínimos de los arts. 57 a 60 LIRPF y el ajuste del art. 56.3 es `$0`. La salida existe
   igualmente porque es la interfaz de `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11): si
   una reforma aragonesa aprobara importes propios, se recongelan esta spec y la de W2-AR-01.

7. **Redondeo.** Las dos cuotas íntegras llegan ya redondeadas de W2-AR-01, el 50 por ciento es un
   único producto sobre un importe legal y la suma de `regional_deductions` es exacta porque sus
   elementos son céntimos ya redondeados: la cuota líquida es una suma y dos restas de importes
   legales y no hay ninguna cadena en `decimal` que convertir (ADR 003 §3.d.1). El único redondeo
   propio del módulo es el del porcentaje, ya descrito en la nota 2.

8. **Frontera de `$0` y clases de entrada.** El suelo del art. 77.2 se prueba en el `$0,00` exacto,
   un céntimo por encima (`$0,01`) y un céntimo por debajo (`−$0,01`); el punto inferior no es una
   cuota líquida, sino el supuesto que el propio apartado 2 recorta. `regional_deductions` se prueba
   vacía y con un solo importe (`empty_and_singleton_list`), y el agregado del art. 68, las
   deducciones autonómicas y las dos cuotas íntegras se prueban negativos (`negative_money`).

9. **Sin sub-*scope*: la interfaz la fija la spec congelada.** A diferencia de los cierres gallego y
   andaluz, que invocan su `*_scale` como sub-*scope*, la `catala-metadata` de este ticket declara
   las dos cuotas del art. 73 como `input` con nombre propio
   (`general_base_regional_gross_tax` y `savings_base_regional_gross_tax`) y no lleva ninguna línea
   de sub-*scope*. El módulo cumple esa interfaz al pie de la letra: `> Using Aragon_scale` viene del
   `module_header` del backlog y el cálculo de la escala del art. 110-1 se queda donde la spec lo
   puso, en W2-AR-01. Reencadenar aquí `AragonGrossTax` cambiaría la spec congelada y obligaría a
   recongelarla.
