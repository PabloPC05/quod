> Module BalearicIslands_tax_liability
> Using Fiscal_types
> Using BalearicIslands_scale

# W2-IB-15 — Ley 35/2006 (LIRPF), arts. 73 y 77, y Decreto Legislativo 1/2014 (Illes Balears). Cierre de la comunidad: cuota íntegra y cuota líquida autonómica

Cierre de la capa autonómica balear. El *scope* publica las cuatro magnitudes con las que la
comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del art. 56.3
LIRPF —la diferencia entre el mínimo autonómico del art. 2 del Decreto Legislativo 1/2014 y el
mínimo estatal antes de la modulación—, las dos cuotas íntegras del art. 73 LIRPF y la cuota líquida
autonómica del art. 77 LIRPF, que disminuye la cuota íntegra en el 50 por ciento del importe total de
las deducciones de los apartados 2, 3, 4 y 5 del art. 68 y en el importe de las deducciones
autonómicas del capítulo I del título I del Decreto Legislativo 1/2014, con el suelo del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, texto consolidado fijado en `sources/MANIFEST.json`), líneas 2630 a 2633 y 2704 a
2723. Ninguno de los artículos 73 y 77 LIRPF figura entre los preceptos con redacción de efectos 1 de
enero de 2027 que enumera `sources/README.md`, y la norma balear fijada no interviene en estos dos
preceptos: el texto de `2026/` es el vigente durante el ejercicio 2026. Las cinco notas `<small>` que
cierran el art. 77 no forman parte del texto articulado y se transcriben sin el prefijo `>` con que
el BOE las marca, porque el léxico de Catala lee cualquier `>` inicial como directiva de módulo y
rompería el análisis del fichero entero.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 56.2 y 73 a 76 LIRPF en
`BalearicIslands_scale.BalearicIslandsGrossTax` (W2-IB-01), que este *scope* invoca como sub-*scope*
con las dos bases liquidables, el mínimo autonómico del art. 2 del Decreto Legislativo 1/2014 y los
dos datos del art. 75. El ajuste del art. 56.3 lo consume
`Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres magnitudes de cuota son `input`
de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

<small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

<small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

<small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

<small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

<small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/illes_balears.json`,
ticket `W2-IB-15`, huella `077b5a7853d6503977980ac418565d3030f0e2b7a57e4ecc8e22c04d7fb1c961`) y se
reproduce aquí completa y sin cambios, con el sub-*scope* de la escala que el esqueleto dejaba
comentado.

```catala-metadata
declaration scope BalearicIslandsTaxLiability:
  # Art. 56.3 LIRPF y art. 2 del Decreto Legislativo 1/2014: el mínimo autonómico y el mínimo
  # estatal antes de la modulación; su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % lo resta el art. 67.1.b) a
  # la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I del Decreto
  # Legislativo 1/2014 que el contribuyente aplica, cada una con sus límites y con las
  # incompatibilidades resueltas por quien llama. El orden lo fija el texto: las deducciones por
  # nacimiento (art. 6 ter.7) y por adopción (art. 6 quater.6) se aplican en primer lugar.
  input regional_deductions content list of money
  # Art. 6 ter.1 y 6 quater.1: «La aplicación de estas deducciones no puede dar como resultado
  # una cuota líquida negativa». Art. 77.2 LIRPF: la cuota líquida autonómica no puede ser
  # negativa.
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope BalearicIslands_scale.BalearicIslandsGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope BalearicIslandsTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan los arts. 56.2 y 73 a 76 LIRPF en
  # BalearicIslands_scale.BalearicIslandsGrossTax (W2-IB-01), que recibe las dos bases liquidables,
  # el mínimo autonómico del art. 2 del Decreto Legislativo 1/2014 y los dos datos del art. 75.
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

  # Art. 56.3 LIRPF y art. 2 del Decreto Legislativo 1/2014: el mínimo personal y familiar del
  # gravamen autonómico se «incrementa o disminuye» respecto del estatal en los importes que aprueba
  # la Comunidad Autónoma. El ajuste es la diferencia, con su signo y sin recorte.
  definition regional_allowance_adjustment equals
    regional_personal_and_family_allowance - state_personal_and_family_allowance

  # Art. 77.1.a): «El 50 por ciento del importe total de las deducciones previstas en los apartados
  # 2, 3, 4 y 5 del artículo 68 de esta Ley». Una deducción es una minoración: el agregado se acota
  # en $0 para que un importe fuera de dominio no la aumente (ADR 003 §4.1). La spec congelada fija
  # el importe en `money`, de modo que el porcentaje es un único producto sobre un importe legal y
  # su redondeo es el nativo de `money`, al céntimo y alejándose de cero
  # (`src/core/fiscal_types.catala_en.md` §4). El otro 50 % lo resta el art. 67.1.b) a la cuota
  # íntegra estatal (State_deductions, W1-16).
  definition regional_half_of_article_68_deductions equals
    Money.max of $0, (article_68_2_to_68_5_deductions * 50%)

  # Art. 77.1.b): «El importe de las deducciones establecidas por la Comunidad Autónoma». Cada
  # sumando se acota en $0 por la misma razón: una deducción negativa no resta de las demás ni sube
  # la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del capítulo I del título I
  # del Decreto Legislativo 1/2014 ya resueltas y en el orden del art. 6 ter.7 y del art. 6
  # quater.6 —nacimiento y adopción en primer lugar—, que fija el llamador (ADR 004 §2); el módulo
  # suma y no reordena.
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
  # negativo». Es el mismo suelo que los arts. 6 ter.1 y 6 quater.1 piden para las deducciones
  # autonómicas.
  label non_negative_rule_art_77_2
  exception regional_net_tax_liability_rule_art_77_1
  definition regional_net_tax_liability
  under condition regional_net_tax_liability_before_floor < $0
  consequence equals $0
```

## Notas de modelado

1. **Contrato del sub-*scope*.** `gross_tax_scope` recibe las cinco entradas de
   `BalearicIslands_scale.BalearicIslandsGrossTax`: las dos bases liquidables (W1-14), el mínimo
   autonómico del art. 2 del Decreto Legislativo 1/2014 (W2-IB-02) y los dos datos del art. 75
   LIRPF. No se le pasa el mínimo estatal: el art. 56.3 no modula el mínimo que grava la escala
   autonómica —eso ya lo hace `BalearicIslandsGrossTax` con el mínimo autonómico que recibe—, sino
   que explica la diferencia entre las dos cuantías, que es lo que publica
   `regional_allowance_adjustment`. La magnitud que la cuota líquida disminuye es
   `gross_tax_scope.regional_gross_tax` —la suma del art. 73—, de modo que la resta del art. 77.1 se
   hace una sola vez sobre la cuota íntegra completa y no sobre cada una de sus dos mitades.

2. **Redondeo único (ADR 003 §3.c.2, §3.d.1 y `AGENTS.md` §5.4).** Las cuotas íntegras y el ajuste
   son sumas y restas de importes legales que la escala ya devuelve al céntimo; el 50 por ciento es
   un único producto sobre un importe legal, tal como lo fija la spec congelada con
   `regional_half_of_article_68_deductions content money`; y la suma de `regional_deductions` es
   exacta porque sus elementos son céntimos ya redondeados. No hay ninguna cadena con dos productos
   o divisiones que arrastrar en `decimal`, y por eso el módulo no convierte nada a `decimal` ni
   mantiene ningún `internal` en `decimal` entre dos operaciones.

3. **El 50 por ciento del art. 77.1.a) en `money`.** El redondeo es el nativo de `money`, al céntimo
   más próximo y el medio céntimo alejándose de cero (`src/core/fiscal_types.catala_en.md` §4): una
   deducción de 0,01 euros minora la cuota en 0,01 euros y no en cero, y 0,05 euros minoran en 0,03
   y no en 0,02. El otro 50 por ciento lo resta el art. 67.1.b) a la cuota íntegra estatal
   (`State_deductions.StateNetTaxLiability`, W1-16), con el mismo importe agregado, y por eso el
   módulo publica la mitad y no el agregado completo (ADR 004 §9).

4. **El orden de la lista no se reordena.** Los arts. 6 ter.7 y 6 quater.6 ordenan que las
   deducciones por nacimiento y por adopción «se aplicarán en primer lugar» cuando concurran con
   otras deducciones autonómicas, y el art. 6 ter.1 añade que «La aplicación de estas deducciones no
   puede dar como resultado una cuota líquida negativa». El llamador entrega `regional_deductions` en
   ese orden, con las incompatibilidades del capítulo I del título I ya resueltas (ADR 004 §2); el
   *scope* suma la lista, acota cada sumando en `$0` y acota el resultado en `$0` (art. 77.2), y no
   reordena nada por su cuenta.

5. **Frontera de `$0` del art. 77.2.** El suelo se prueba en el `$0,00` exacto
   (`Test_W2IB15_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2IB15_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2IB15_Coder_Suelo_Cero_Por_Debajo`); el punto inferior negativo no es una cuota líquida,
   sino el supuesto que el apartado 2 recorta.

6. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El art. 56.3 forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o disminuidos [...] en
   los importes que [...] hayan sido aprobados por la Comunidad Autónoma», y el art. 2 del Decreto
   Legislativo 1/2014 es esa aprobación. El ajuste es
   `regional_personal_and_family_allowance − state_personal_and_family_allowance` y no se acota a
   `$0`, porque el precepto admite el aumento y la disminución y el signo es el dato que el mínimo
   estatal modulado necesita. El caso de control de
   `docs/ADR/007-dudas-planner-oleada-2b-sur-oeste.md` §4 —mínimo autonómico de 6.815,00 euros frente
   a 6.700,00 estatales— da `$115.00`.

7. **Salidas.** Las cuatro salidas son la interfaz de la comunidad: las tres de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20) y el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). Los tres campos `internal` no se
   exportan.
