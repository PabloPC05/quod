> Module CastileAndLeon_tax_liability
> Using Fiscal_types
> Using CastileAndLeon_scale

# W2-CL-15 — Cierre de la comunidad: cuota líquida autonómica y modulación del mínimo personal
# y familiar

Cierre de la capa autonómica de Castilla y León. `CastileAndLeonTaxLiability` publica las cuatro
magnitudes con las que la Comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal
y familiar del art. 56.3 LIRPF —la diferencia entre el mínimo autonómico del art. 1 bis del
Decreto Legislativo 1/2013 y el mínimo estatal antes de la modulación—, las dos cuotas íntegras
del art. 73 LIRPF y la cuota líquida autonómica del art. 77 LIRPF, que disminuye la cuota íntegra
en el 50 por ciento de las deducciones de los apartados 2, 3, 4 y 5 del art. 68 y en las
deducciones autonómicas del capítulo I del título I del Decreto Legislativo 1/2013, con el suelo
del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley
35/2006, de 28 de noviembre) y de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(Decreto Legislativo 1/2013, de 12 de septiembre; norma `CCAA_CASTILLA_Y_LEON` del
`sources/MANIFEST.json`, commit `fc8b325b6bc25f43f1be19f97fd7af0dec512274`). Ninguno de los
artículos 56, 73 y 77 LIRPF figura entre los ocho preceptos con redacción de efectos 1 de enero de
2027 que enumera `sources/README.md`, y la norma castellano y leonesa fijada no lleva ninguna
anotación de 2027: la redacción de los ficheros de `2026/` es la vigente durante el ejercicio
2026. Las notas de consolidación que el BOE cuelga de cada artículo se transcriben como notas y no
forman parte del texto articulado.

La cuota íntegra autonómica no se recalcula aquí: la publica `CastileAndLeon_scale`, que aplica la
escala del art. 1 del Decreto Legislativo 1/2013 y los arts. 56.2 y 74 a 76 LIRPF en
`CastileAndLeonGrossTax` (W2-CL-01). Este *scope* invoca ese sub-*scope* con las dos bases
liquidables, el mínimo autonómico y los dos datos del art. 75, y añade lo que falta para cerrar la
comunidad: la diferencia de mínimos del art. 56.3 y las dos restas del art. 77.1. Las cuatro
salidas son la interfaz con la que el Integrador encadena la cuota líquida autonómica en
`Filing_obligation_and_modelo100` (W1-20) y la modulación del mínimo en
`Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11).

Las decisiones de modelado que la letra de los preceptos no cierra están razonadas al final, en
«Notas de modelado».

## 1. Texto literal del BOE

### Artículo 56 LIRPF — mínimo personal y familiar

Aplica el apartado 3, que modula el mínimo «a efectos de cálculo del gravamen autonómico»; los
apartados 1 y 2 se transcriben con él porque el apartado 3 no se lee sin ellos.

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2100-2115}

#### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

### Artículo 73 LIRPF — cuota íntegra autonómica

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2630-2633}

#### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

### Artículo 77 LIRPF — cuota líquida autonómica

{sources/lirpf_35_2006/2026/BOE-A-2006-20764.md, líneas 2704-2723}

#### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

### Artículo 2 del Decreto Legislativo 1/2013 — deducciones sobre la cuota íntegra autonómica

Es el precepto al que remite el art. 77.1.b) LIRPF: la lista de deducciones que el apartado 2 de
este artículo somete a las normas comunes del artículo 10 del mismo texto refundido.

{sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md, líneas 176-198}

#### Artículo 2. Deducciones sobre la cuota íntegra autonómica.

1\. Se establecen, sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, y en los términos previstos en los artículos 3 al 9 de este texto refundido, las siguientes deducciones:

– Por familia numerosa.

– Por nacimiento o adopción.

– Por cuidado de hijos menores.

– Por discapacidad.

– En materia de vivienda.

– Para el fomento del emprendimiento.

– Para la recuperación del patrimonio cultural y natural, por donaciones a fundaciones y para el fomento de la investigación, el desarrollo y la innovación y para el fomento de la movilidad sostenible.

2\. La aplicación de las deducciones establecidas en el apartado anterior se rige por las normas comunes previstas en el artículo 10.

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2019, por el art. 1.1 de la Ley 1/2019, de 14 de febrero. [Ref. BOE-A-2019-2864](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-2864)</small>

- <small>Se modifica el apartado 1 por el art. 1.1 de la Ley 11/2013, de 23 de diciembre. [Ref. BOE-A-2014-839](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-839).</small>

## 2. El `scope` del ticket

Es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`,
ticket `W2-CL-15`, huella
`ab4eec8043887f68719298057e0f50491c6ff86f9f271d26210e9b3405473a86`), reproducida completa y sin
cambios. El sub-*scope* `gross_tax_scope` es el que el esqueleto dejaba comentado y que este
módulo declara al definir su bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonTaxLiability:
  # Art. 56.3 LIRPF y art. 1 bis del Decreto Legislativo 1/2013: el mínimo autonómico y el
  # mínimo estatal antes de la modulación; su diferencia es el ajuste del art. 56.3.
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
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2013 que el contribuyente aplica, cada una ya con sus límites y con las
  # incompatibilidades resueltas por quien llama.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope CastileAndLeon_scale.CastileAndLeonGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

## 3. Implementación

```catala
scope CastileAndLeonTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica no se recalcula aquí. La publican los arts. 1 y
  # 1 bis del Decreto Legislativo 1/2013 y los arts. 56.2 y 73 a 76 LIRPF en
  # `CastileAndLeon_scale.CastileAndLeonGrossTax` (W2-CL-01), que recibe las dos bases
  # liquidables, el mínimo autonómico y los dos datos del art. 75.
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

  # Art. 73: «la suma de las cuantías resultantes de aplicar los tipos de gravamen [...] a la
  # base liquidable general y del ahorro, respectivamente». Cada cuota se publica por separado
  # porque el art. 80.2 LIRPF las necesita para diferenciar el tipo de gravamen de cada tipo de
  # renta (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  # Art. 56.3 LIRPF: los mínimos de los arts. 57 a 60 LIRPF se forman «incrementados o
  # disminuidos a efectos de cálculo del gravamen autonómico en los importes que [...] hayan
  # sido aprobados por la Comunidad Autónoma». El ajuste es la diferencia con su signo y sin
  # recorte: el art. 1 bis del Decreto Legislativo 1/2013 es esa aprobación.
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el
  # agregado se acota en $0 para que un importe fuera de dominio no la aumente (ADR 003 §4.1).
  # El otro 50 % lo resta el art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  definition regional_half_of_article_68_deductions equals
    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en $0 por la misma razón: una deducción negativa no resta de las demás ni
  # sube la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del art. 10.2 y del
  # capítulo I del título I ya resueltas por el llamador (ADR 004 §2).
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

  # Art. 77.2: «El resultado de las operaciones a que se refiere el apartado anterior no podrá
  # ser negativo».
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```

## 4. Notas de modelado

1. **Contrato del sub-*scope*.** `gross_tax_scope` recibe las cinco entradas de
   `CastileAndLeon_scale.CastileAndLeonGrossTax`: las dos bases liquidables (W1-14), el mínimo
   autonómico (W2-CL-02) y los dos datos del art. 75 LIRPF. No se le pasa el mínimo estatal: el
   art. 56.3 no modula el mínimo que grava la escala autonómica, solo explica la diferencia entre
   las dos cuantías, que es lo que publica `regional_allowance_adjustment`. La magnitud que la
   cuota líquida disminuye es `gross_tax_scope.regional_gross_tax` —la suma del art. 73—, de modo
   que la resta del art. 77.1 se hace una sola vez sobre la cuota íntegra completa.
2. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El art. 56.3 forma el
   mínimo personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o
   disminuidos a efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido
   aprobados por la Comunidad Autónoma», y el art. 1 bis del Decreto Legislativo 1/2013 es esa
   aprobación. El ajuste es `regional_personal_and_family_allowance −
   state_personal_and_family_allowance` y no se acota a `$0`, porque el precepto admite el
   aumento y la disminución y el signo es el dato que el mínimo estatal modulado necesita. Las
   cuantías del art. 1 bis reproducen hoy las estatales (5.550 euros de mínimo del contribuyente,
   2.400 / 2.700 / 4.000 / 4.500 por descendientes, 1.150 y +1.400 por ascendientes y 3.000 /
   9.000 por discapacidad), así que el ajuste observable en Castilla y León es `$0.00` cuando la
   composición familiar coincide; la dirección positiva la produce el aumento de 2.800 euros del
   art. 1 bis.Dos.b) y la negativa queda como frontera de dominio del campo.
3. **El 50 por ciento del art. 77.1.a) se lleva en `money`, como fija la spec congelada.** La
   `catala-metadata` del ticket declara `regional_half_of_article_68_deductions content money`, y
   el porcentaje es un único producto sobre un importe legal: no hay cadena que arrastrar y el
   redondeo de `money` es el del céntimo más próximo alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4), es decir `0,01 × 50 % = 0,005 → 0,01`. La nota de
   redondeo del backlog pide componer la mitad en `decimal` y convertir una sola vez; con un solo
   factor las dos formas dan el mismo céntimo —en `decimal` el producto no redondea y la
   conversión a `money` redondea igual— y este módulo no encadena ninguna otra operación sobre ese
   importe (ADR 003 §3.c.1 y §3.d.1, `AGENTS.md` §5.4). El cierre de Madrid lo lleva en `decimal`
   porque así lo fija su propia spec congelada.
4. **No duplica ni adelanta el 50 por ciento estatal del art. 67.1.b).**
   `State_deductions.StateNetTaxLiability` (W1-16) resta a la cuota íntegra **estatal** el 50 por
   ciento del mismo agregado `article_68_2_to_68_5_deductions`; este *scope* resta su mitad a la
   cuota íntegra **autonómica** y no consume ninguna salida de aquel módulo ni le pasa la suya. Los
   dos reciben el importe total del llamador y cada uno aplica la mitad que su precepto le
   atribuye.
5. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla base del apartado 1
   lleva `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el
   resultado es negativo, igual que el art. 67.2 en `StateNetTaxLiability`. No se escribe como
   `Money.max` de la regla base ni como condición negativa de ella (`AGENTS.md` §1.2): el apartado
   2 es un supuesto de hecho propio —«el resultado [...] no podrá ser negativo»— con su
   consecuencia propia. La frontera se prueba en `$0.00` exacto, un céntimo por encima y un céntimo
   por debajo; el punto inferior negativo no es una cuota líquida, sino el supuesto que el
   apartado 2 recorta.
6. **Ninguna deducción fuera de dominio puede subir la cuota líquida (ADR 003 §4.1).** Los dos
   sumandos del art. 77.1 llegan del llamador y se acotan en `$0` antes de restar: el agregado del
   art. 68.2 a 68.5, para que una mitad negativa no **aumente** la cuota, y cada elemento de
   `regional_deductions`, para que una deducción negativa no reste de las demás. El acotado es por
   sumando y no sobre el total porque el precepto suma deducciones y una deducción negativa no
   existe: el único recorte que la ley ordena sobre la cuota es el suelo del apartado 2. La regla
   de las deducciones del ADR 003 §4.1 rige aquí sobre las deducciones, no sobre las bases, de modo
   que una base liquidable general negativa (arts. 48.a y 50.3) no se recorta: la acota la escala
   en el reparto del mínimo del art. 56.2 y `Fiscal_math.ProgressiveScale` no grava por debajo de
   `$0`.
7. **La lista `regional_deductions` entra con las incompatibilidades ya resueltas (ADR 004 §2).**
   El capítulo I del título I del Decreto Legislativo 1/2013 declara incompatibles varias
   deducciones entre sí —el art. 4.4 y el art. 4.5, por ejemplo, ya resueltos en W2-CL-04 y
   W2-CL-05— y el art. 10.2 somete todas al artículo 10 del mismo texto, que reparte topes y
   exclusiones. El llamador aporta la lista de las que aplica —con `$0` en las que no— y este
   *scope* solo suma el importe del art. 77.1.b). El cierre no puede sumar dos incompatibles por su
   cuenta porque no conoce las circunstancias que las excluyen, y por eso el contrato del campo lo
   advierte en la `catala-metadata` congelada. Tampoco prorratea: el reparto entre contribuyentes
   con derecho del art. 10.3.a) del Decreto Legislativo 1/2013 lo aplica cada *scope* de deducción
   antes de publicar su importe (es la decisión del ADR 007 §18 al recongelar W2-CL-05), de modo que
   dividir aquí otra vez volvería a repartir lo ya repartido.
8. **Las deducciones autonómicas no se invocan como sub-*scope*.** Cada una exige los hechos de su
   artículo y su acreditación documental, así que sus importes llegan ya calculados como `list of
   money`; el art. 77.1.b) solo manda restar «el importe de las deducciones», y esa suma la hace
   este *scope* con `Money.sum` sobre céntimos exactos.
9. **Redondeo (ADR 003 §3.c.2, §3.d.1 y `AGENTS.md` §5.4).** Las cuotas íntegras y el ajuste son
   sumas y restas de importes legales que la escala ya devuelve al céntimo; el 50 por ciento es un
   único producto sobre un importe legal; y la suma de `regional_deductions` es exacta porque sus
   elementos son céntimos ya redondeados. No hay ninguna cadena con dos productos o divisiones que
   arrastrar en `decimal`, y por eso el módulo no convierte nada a `decimal`.
10. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts.
    50.1 y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3): la escala la
    acota en el reparto del mínimo del art. 56.2 y no grava por debajo de `$0`, de modo que una base
    negativa da cuota cero y el suelo del art. 77.2 deja la cuota líquida en `$0.00`. Un mínimo
    autonómico negativo, un agregado de deducciones fuera de contrato o una lista con importes no
    redondeados son errores de quien llama y no se corrigen aquí: el módulo solo acota lo que
    podría aumentar la cuota (nota 6) y lo que la ley manda acotar (nota 5).
11. **Salidas.** `regional_allowance_adjustment`, `regional_general_gross_tax`,
    `regional_savings_gross_tax` y `regional_net_tax_liability` son la interfaz de la comunidad: el
    ajuste lo consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres
    magnitudes de cuota, `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20). Los tres
    campos `internal` no se exportan.
