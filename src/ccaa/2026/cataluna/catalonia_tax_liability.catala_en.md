> Module Catalonia_tax_liability
> Using Fiscal_types
> Using Catalonia_scale

# Cierre de la comunidad: ajuste del mínimo del art. 56.3 y cuota líquida autonómica del art. 77 (LIRPF)

Cierre de la capa autonómica catalana. El *scope* publica las cuatro magnitudes con las que la
comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del art. 56.3
LIRPF —la diferencia entre el mínimo autonómico de la Comunidad y el mínimo estatal antes de la
modulación—, las dos cuotas íntegras del art. 73 LIRPF y la cuota líquida autonómica del art. 77
LIRPF, que disminuye la cuota íntegra en el 50 por ciento del importe total de las deducciones de los
apartados 2, 3, 4 y 5 del art. 68 y en el importe de las deducciones autonómicas de los arts. 612-1 a
612-15, con el suelo del apartado 2 de ese mismo art. 77.

La `catala-metadata` del ticket la congeló el Planner (`docs/wave2_backlog/cataluna.json`, ticket
`W2-CT-13`, huella `b853ae4895ac86c36b0e837179430e7326fd81ce4868d3b41a6b6690b9111265`) y se
reproduce aquí completa y sin cambios, con el único sub-*scope* que el esqueleto traía comentado
—`gross_tax_scope`— ya declarado. Los nombres de las entradas y salidas son los de `docs/GLOSSARY.md`.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, texto consolidado fijado en
`sources/MANIFEST.json`). Los arts. 56, 73 y 77 LIRPF no figuran entre los preceptos con redacción de
efectos 1 de enero de 2027 que enumera `sources/README.md`, y la norma catalana fijada
(`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md`) solo lleva la redacción de 2027 en el art. 684-2:
el texto de `2026/` es el vigente durante el ejercicio. Las notas de consolidación que el BOE cuelga
del apartado 3 del art. 56 y del art. 77 no forman parte del texto articulado y se transcriben como
citas, sin entrar en el modelo.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 56.2 y 73 a 76 LIRPF y el art.
611-1 del Decreto Legislativo 1/2024 en `Catalonia_scale.CataloniaGrossTax` (W2-CT-01), que este
*scope* invoca como sub-*scope* con las dos bases liquidables, el mínimo autonómico y los dos datos
del art. 75. El ajuste del art. 56.3 lo consume `Minimo_personal.TotalPersonalAndFamilyAllowance`
(W1-11) y las tres magnitudes de cuota son `input` de
`Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

Decisiones de modelado que la letra de los preceptos no cierra y que se aplican aquí:

1. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El precepto forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF para el gravamen autonómico con los
   importes aprobados por la Comunidad. El art. 611-2 del Decreto Legislativo 1/2024 es esa
   aprobación para Cataluña, y la cuantía llega como `regional_personal_and_family_allowance` desde
   `CataloniaPersonalAndFamilyAllowance` (W2-CT-02). El ajuste es
   `regional_personal_and_family_allowance − state_personal_and_family_allowance` y no se acota a
   `$0`, porque el precepto admite el aumento y la disminución y el signo es el dato que el mínimo
   estatal modulado necesita.

2. **El 50 por ciento del art. 77.1.a) se lleva en `money`, como fija la spec congelada.** La
   `catala-metadata` declara `regional_half_of_article_68_deductions content money`, de modo que el
   porcentaje es un único producto sobre un importe legal y su redondeo es el nativo de `money` en
   Catala 1.3.2 —al céntimo más próximo, alejándose de cero— (`src/core/fiscal_types.catala_en.md`
   §4). No se encadena ninguna otra operación sobre ese importe, así que no hay cadena en `decimal`
   que arrastrar (ADR 003 §3.c.1 y §3.d.1, `AGENTS.md` §5.4).

3. **No duplica ni adelanta el 50 por ciento estatal del art. 67.1.b).**
   `State_deductions.StateNetTaxLiability` (W1-16) resta a la cuota íntegra **estatal** el 50 por
   ciento del mismo agregado `article_68_2_to_68_5_deductions`. Este *scope* resta su mitad a la
   cuota íntegra **autonómica** y no consume ninguna salida de aquel módulo ni le pasa la suya: los
   dos reciben el importe total del llamador y cada uno aplica la mitad que su precepto le atribuye.

4. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla del apartado 1 lleva
   `label` y el apartado 2 la exceptúa cuando el resultado es negativo, igual que el art. 67.2 en
   `StateNetTaxLiability` y que el cierre de Andalucía (W2-AN-12). No se escribe como condición
   negativa de la regla base (`AGENTS.md` §1.2): el apartado 2 es un supuesto de hecho propio con su
   consecuencia propia.

5. **Ninguna deducción fuera de dominio puede subir la cuota líquida (ADR 003 §4.1).** Los dos
   sumandos del art. 77.1 llegan del llamador y se acotan en `$0` **por sumando** antes de restar: el
   agregado del art. 68.2 a 68.5, para que una mitad negativa no aumente la cuota, y cada elemento de
   `regional_deductions`, para que una deducción negativa no reste de las demás. El único recorte que
   la ley ordena sobre la cuota es el suelo del apartado 2.

6. **La lista `regional_deductions` entra con las incompatibilidades ya resueltas (ADR 004 §2).** Las
   deducciones autonómicas catalanas son incompatibles entre sí en varios supuestos (art. 612-1.3) y
   la elección es del contribuyente; el llamador aporta la lista de las que aplica, cada una con sus
   límites y descartadas las que la vigencia condicionada del art. 612-15 no alcance. Este *scope*
   solo suma el importe del art. 77.1.b), porque no conoce las circunstancias que excluyen a las
   demás.

7. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts.
   50.1 y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3):
   `Catalonia_scale` la acota en el reparto del mínimo del art. 56.2 y la escala no grava por debajo
   de `$0`, de modo que una base negativa da cuota cero y el suelo del art. 77.2 deja la cuota líquida
   en `$0`. Un mínimo autonómico negativo o una lista con importes no redondeados son errores de
   quien llama y no se corrigen aquí.

```catala-metadata
declaration scope CataloniaTaxLiability:
  # Art. 56.3 LIRPF y art. 611-2 del Decreto Legislativo 1/2024: el mínimo autonómico y el
  # mínimo estatal antes de la modulación. Su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en
  # los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta el
  # art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas de los arts. 612-1 a 612-15 que el
  # contribuyente aplica, cada una ya con sus límites y resuelta por quien llama la
  # incompatibilidad del art. 612-1.3.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Catalonia_scale.CataloniaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

## Artículo 56. Mínimo personal y familiar (LIRPF, apartado 3)

Extracto del texto fijado en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`: epígrafe y apartado 3
en las líneas 2100 y 2110, y las notas de consolidación del apartado en las líneas 2112 y 2114. El
bloque que el Planner fijó en `source_lines` cierra en la línea 2116, que es el epígrafe del art. 57
—el mínimo del contribuyente— y no forma parte de este ticket.

###### Artículo 56. Mínimo personal y familiar.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## Artículo 73. Cuota íntegra autonómica (LIRPF)

Extracto del texto fijado en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 2630 a 2632.

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 77. Cuota líquida autonómica (LIRPF)

Extracto del texto fijado en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 2699 a 2720.

#### Sección 2.ª Determinación de la cuota líquida autonómica

###### Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

```catala
scope CataloniaTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan los arts. 56.2 y 73 a 76 LIRPF
  # y el art. 611-1 del Decreto Legislativo 1/2024 en Catalonia_scale.CataloniaGrossTax
  # (W2-CT-01), que recibe las dos bases liquidables, el mínimo autonómico del art. 611-2 y los
  # dos datos del art. 75. No se le pasa el mínimo estatal: el art. 56.3 no modula el mínimo que
  # grava la escala autonómica, solo explica la diferencia entre las dos cuantías, que es lo que
  # publica regional_allowance_adjustment.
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
  # liquidable general y del ahorro, respectivamente». Cada cuota se publica por separado porque
  # el art. 80.2 LIRPF las necesita para diferenciar el tipo de cada tipo de renta
  # (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  # Art. 56.3 LIRPF y art. 611-2 del Decreto Legislativo 1/2024: el mínimo personal y familiar del
  # gravamen autonómico se «incrementa o disminuye» respecto del estatal en los importes que
  # aprueba la Comunidad Autónoma. El ajuste es la diferencia, con su signo y sin recorte.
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
  # sube la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del art. 612-1.3 ya
  # resueltas por el llamador (ADR 004 §2).
  definition regional_deductions_total equals
    Money.sum of (map each amount among regional_deductions to
      (Money.max of $0, amount))

  # Art. 77.1: «disminuir la cuota íntegra autonómica en la suma de: a) [...] b) [...]». La resta
  # se hace una sola vez sobre la cuota íntegra completa del art. 73.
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

## Notas de modelado

1. **Contrato del sub-*scope*.** `gross_tax_scope` recibe las cinco entradas de
   `Catalonia_scale.CataloniaGrossTax`: las dos bases liquidables (W1-14), el mínimo autonómico
   (W2-CT-02) y los dos datos del art. 75 LIRPF. La magnitud que la cuota líquida disminuye es
   `gross_tax_scope.regional_gross_tax` —la suma del art. 73—, de modo que la resta del art. 77.1 se
   hace una sola vez sobre la cuota íntegra completa, y no base por base.

2. **Redondeo (ADR 003 §3.c.2, §3.d.1 y `AGENTS.md` §5.4).** Las cuotas íntegras y el ajuste del
   art. 56.3 son sumas y restas de importes legales que la escala y el mínimo ya devuelven al céntimo;
   el 50 por ciento es un único producto sobre un importe legal; y la suma de `regional_deductions`
   es exacta porque sus elementos son céntimos ya redondeados. No hay ninguna cadena con dos
   productos o divisiones que arrastrar en `decimal`, y por eso el módulo no convierte nada a
   `decimal`.

3. **Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto —la cuota líquida
   queda en cero sin que la excepción cambie el importe—, un céntimo por encima (`$0,01`) y un
   céntimo por debajo (`−$0,01`), que es el único punto en que actúa la excepción del apartado 2. El
   punto inferior de la frontera no es una cuota líquida negativa, sino el supuesto que el propio
   apartado 2 recorta.

4. **Medio céntimo del art. 77.1.a).** `0,01 × 50 % = 0,005` se redondea a `$0,01` —al céntimo más
   próximo, alejándose de cero—, de modo que una deducción de un céntimo minora la cuota en un
   céntimo y no en cero; `0,05 × 50 % = 0,025` da `$0,03` y no `$0,02`, que es lo que distinguiría un
   redondeo al par (`src/core/fiscal_types.catala_en.md` §4.2).

5. **Clases de entrada del ticket.** `empty_and_singleton_list`: `regional_deductions` se prueba
   vacía y con un solo importe. `negative_money`: el agregado del art. 68, la deducción autonómica y
   la base liquidable general se prueban en negativo.

6. **Art. 75 encadenado.** Los datos de las anualidades por alimentos entran al sub-*scope* de la
   escala y la especialidad se dispara allí, no aquí: la cuota de la base general es la que resulta
   de aplicar la escala a las anualidades y al resto de la base con la minoración del mínimo
   incrementado en 1.980 euros.

7. **Salidas.** Las cuatro salidas son la interfaz de la comunidad: las tres de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20) y el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). El resto de los campos son `internal`
   y no se exportan.
