> Module Galicia_tax_liability
> Using Galicia_scale

# Decreto Legislativo 1/2011 (Galicia) y Ley 35/2006 (LIRPF) — arts. 56.3, 73 y 77. Cierre de la comunidad: ajuste del mínimo y cuota líquida autonómica

Cierre de la capa autonómica gallega. El módulo publica las cuatro magnitudes con las que la
comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del art. 56.3
LIRPF —la diferencia entre el mínimo autonómico del art. 4 bis del Decreto Legislativo 1/2011 y el
mínimo estatal antes de la modulación—, las dos cuotas íntegras del art. 73 LIRPF y la cuota líquida
autonómica del art. 77 LIRPF, que disminuye la cuota íntegra en el 50 por ciento de las deducciones
de los apartados 2, 3, 4 y 5 del art. 68 y en las deducciones autonómicas del art. 5 del Decreto
Legislativo 1/2011, con el suelo del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley
35/2006, de 28 de noviembre) y de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (Decreto
Legislativo 1/2011, de 28 de julio; norma `CCAA_GALICIA` del `sources/MANIFEST.json`, commit
`0cf377100bb14930bea220ecc7128940ffb15f5a`). Ninguno de los artículos 56, 73 y 77 LIRPF figura entre
los ocho preceptos con redacción de efectos 1 de enero de 2027 que enumera `sources/README.md`, de
modo que el texto de `2026/` es el vigente durante el ejercicio 2026. La nota de consolidación que
cierra el art. 56 y las del art. 77 no forman parte del texto articulado y no se transcriben.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 4 y 56.2 y los arts. 73 a 76
LIRPF en `Galicia_scale.GaliciaGrossTax` (W2-GA-01), que este *scope* invoca como sub-*scope* con
las dos bases liquidables, el mínimo autonómico y los datos del art. 75. El ajuste del art. 56.3 lo
consume `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres magnitudes restantes son
`input` de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

Decisiones de modelado que la letra de los preceptos no cierra y que se aplican aquí:

1. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El art. 56.3 forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o disminuidos a
   efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido aprobados por la
   Comunidad Autónoma», y el art. 4 bis del Decreto Legislativo 1/2011 es esa aprobación: fija las
   cuantías gallegas en lugar de las estatales. El ajuste es
   `regional_personal_and_family_allowance − state_personal_and_family_allowance` y no se acota a
   `$0`, porque el precepto admite el aumento y la disminución y el signo es el dato que el mínimo
   estatal modulado necesita. Los dos sentidos están fijados en
   `Test_W2GA15_Coder_Ajuste_Positivo_Art_56_3` y `Test_W2GA15_Coder_Ajuste_Negativo_Art_56_3`.

2. **El 50 por ciento del art. 77.1.a) se lleva en `money`, como fija la spec congelada.** La
   `catala-metadata` del ticket declara `regional_half_of_article_68_deductions content money`, de
   modo que el porcentaje es un único producto sobre un importe legal y su redondeo es el nativo de
   `money` en Catala 1.3.2: al céntimo más próximo y el medio céntimo alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4), es decir `0,01 × 50 % = 0,005 → 0,01`. El cierre de
   Madrid lo lleva en `decimal` porque así lo fija su propia spec congelada (`W2-M-18`); con un solo
   factor las dos formas dan el mismo céntimo —en `decimal` el producto no redondea y la conversión a
   `money` redondea igual— y este módulo no encadena ninguna otra operación sobre ese importe, así
   que no hay divergencia entre las dos (ADR 003 §3.c.1 y §3.d.1, AGENTS.md §5.4).

3. **No duplica ni adelanta el 50 por ciento estatal del art. 67.1.b).**
   `State_deductions.StateNetTaxLiability` (W1-16) resta a la cuota íntegra **estatal** el 50 por
   ciento del mismo agregado `article_68_2_to_68_5_deductions`. Este *scope* resta su mitad a la
   cuota íntegra **autonómica** y no consume ninguna salida de aquel módulo ni le pasa la suya: los
   dos reciben el importe total del llamador y cada uno aplica la mitad que el art. 67.1.b) o el
   art. 77.1.a) le atribuye. La minoración es la mitad y no el total:
   `Test_W2GA15_Coder_Cuota_Liquida_Estructura_Art_77_1` fija que 1.000,00 euros de deducciones
   restan 500,00 y no 1.000,00.

4. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla base del apartado 1 lleva
   `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el resultado
   es negativo, igual que el art. 67.2 en `StateNetTaxLiability`. No se escribe como `Money.max` de
   la regla base ni como condición negativa de ella (AGENTS.md §1.2): el apartado 2 es un supuesto de
   hecho propio —«el resultado [...] no podrá ser negativo»— con su consecuencia propia.

5. **Ninguna deducción fuera de dominio puede subir la cuota líquida (ADR 003 §4.1).** Los dos
   sumandos del art. 77.1 llegan del llamador y se acotan en `$0` antes de restar: el agregado del
   art. 68.2 a 68.5, para que una mitad negativa no **aumente** la cuota, y cada elemento de
   `regional_deductions`, para que una deducción negativa no reste de las demás. El acotado es por
   sumando y no sobre el total porque el precepto suma deducciones y una deducción negativa no
   existe: el único recorte que la ley ordena sobre la cuota es el suelo del apartado 2. Lo fijan
   `Test_W2GA15_Coder_Agregado_Negativo_No_Sube_La_Cuota` y
   `Test_W2GA15_Coder_Deduccion_Autonomica_Negativa_No_Resta`.

6. **La lista `regional_deductions` entra con las incompatibilidades del art. 5 ya resueltas
   (ADR 004 §2).** El art. 5 del Decreto Legislativo 1/2011 declara incompatibles varias deducciones
   entre sí y deja la elección al contribuyente; el llamador aporta la lista de las que aplica —con
   `$0` en las que no— y este *scope* solo suma el importe del art. 77.1.b). El cierre no puede
   sumar dos incompatibles por su cuenta porque no conoce las circunstancias que las excluyen, y por
   eso el contrato del campo lo advierte en la `catala-metadata` congelada.

7. **Las deducciones autonómicas no se invocan como sub-*scope*.** Cada una exige los hechos del
   art. 5 y su acreditación documental, así que sus importes llegan ya calculados como `list of
   money`; el art. 77.1.b) solo manda restar «el importe de las deducciones», y esa suma la hace este
   *scope* con `Money.sum` sobre céntimos exactos.

8. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts.
   50.1 y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3):
   `Galicia_scale` la acota en el reparto del mínimo del art. 56.2 y `Fiscal_math.ProgressiveScale`
   no grava por debajo de `$0`, de modo que una base negativa da cuota cero y el suelo del art. 77.2
   deja la cuota líquida en `$0`. Un mínimo autonómico negativo, un agregado de deducciones fuera de
   contrato o una lista con importes no redondeados son errores de quien llama y no se corrigen aquí:
   el módulo solo acota lo que podría aumentar la cuota (decisión 5) y lo que la ley manda acotar
   (decisión 4).

## Artículo 56. Mínimo personal y familiar.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

## Artículo 4 bis. Mínimo personal y familiar (Decreto Legislativo 1/2011).

Las cuantías correspondientes a los mínimos del contribuyente, por descendientes, por ascendientes y por discapacidad establecidos en los artículos 57, 58, 59 y 60 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas, y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, quedan fijadas en los siguientes importes:

El detalle de las cuantías —mínimo del contribuyente, por descendientes, por ascendientes y por
discapacidad— lo transcribe y lo modela `Galicia_minimum` (W2-GA-02); este módulo recibe su suma ya
calculada en `regional_personal_and_family_allowance` y no vuelve a componerla.

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/galicia.json`, ticket
`W2-GA-15`, huella `0515174b57ffea27de7fca40e675d880d8067de2416a72b0fabbcdf5c0580730`) y se
reproduce aquí completa y sin cambios.

```catala-metadata
declaration scope GaliciaTaxLiability:
  # Art. 56.3 LIRPF y art. 4 bis del Decreto Legislativo 1/2011: el mínimo autonómico y
  # el mínimo estatal antes de la modulación. Su diferencia es el ajuste del art. 56.3.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Arts. 50 y 56.2 LIRPF: bases liquidables general y del ahorro (W1-14).
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 75 LIRPF: anualidades por alimentos a favor de los hijos (art. 7.k).
  input food_annuities_to_children content money
  input children_entitled_to_descendants_allowance content boolean
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas
  # en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley». El otro 50 % ya lo resta
  # el art. 67.1.b) a la cuota íntegra estatal (State_deductions, W1-16).
  input article_68_2_to_68_5_deductions content money
  # Art. 77.1.b) LIRPF: deducciones autonómicas del art. 5 del Decreto Legislativo
  # 1/2011 que el contribuyente aplica, cada una ya con sus límites y resueltas por quien
  # llama las incompatibilidades del propio art. 5.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Galicia_scale.GaliciaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope GaliciaTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan los arts. 4, 56.2 y 74 a 76
  # LIRPF en Galicia_scale.GaliciaGrossTax, que recibe las dos bases liquidables, el mínimo
  # autonómico y los dos datos del art. 75.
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
  # porque el art. 80.2 LIRPF las necesita para diferenciar el tipo de cada tipo de renta
  # (ADR 003 §3.e.5).
  definition regional_general_gross_tax equals
    gross_tax_scope.regional_general_gross_tax

  definition regional_savings_gross_tax equals
    gross_tax_scope.regional_savings_gross_tax

  # Art. 56.3 LIRPF y art. 4 bis: el mínimo personal y familiar del gravamen autonómico se
  # «incrementa o disminuye» respecto del estatal en los importes que aprueba la Comunidad
  # Autónoma. El ajuste es la diferencia, con su signo y sin recorte.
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
  # sube la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del art. 5 del
  # Decreto Legislativo 1/2011 ya resueltas por el llamador (ADR 004 §2).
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

## Notas de modelado

1. **Contrato del sub-*scope*.** `gross_tax_scope` recibe las cinco entradas de
   `Galicia_scale.GaliciaGrossTax`: las dos bases liquidables (W1-14), el mínimo autonómico
   (W2-GA-02) y los dos datos del art. 75 LIRPF. No se le pasa el mínimo estatal: el art. 56.3 no
   modula el mínimo que grava la escala autonómica, solo explica la diferencia entre las dos
   cuantías, que es lo que publica `regional_allowance_adjustment`. La magnitud que la cuota líquida
   disminuye es `gross_tax_scope.regional_gross_tax` —la suma del art. 73—, de modo que la resta del
   art. 77.1 se hace una sola vez sobre la cuota íntegra completa.
2. **Redondeo (ADR 003 §3.c.2, §3.d.1 y AGENTS.md §5.4).** Las cuotas íntegras y el ajuste son
   sumas y restas de importes legales que la escala ya devuelve al céntimo; el 50 por ciento es un
   único producto sobre un importe legal; y la suma de `regional_deductions` es exacta porque sus
   elementos son céntimos ya redondeados. No hay ninguna cadena con dos productos o divisiones que
   arrastrar en `decimal`, y por eso el módulo no convierte nada a `decimal`.
3. **Frontera de `$0` del art. 77.2.** El suelo se prueba en `$0.00` exacto
   (`Test_W2GA15_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2GA15_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2GA15_Coder_Suelo_Cero_Por_Debajo`); el punto inferior negativo no es una cuota líquida,
   sino el supuesto que el apartado 2 recorta.
4. **Clases de entrada del ticket.** `negative_money`: el agregado del art. 68 y las deducciones
   autonómicas se prueban negativos y la base liquidable general se prueba negativa.
   `empty_and_singleton_list`: `regional_deductions` se prueba vacía y con un solo importe.
5. **Medio céntimo.** `0,01 × 50 % = 0,005` se redondea a `$0.01` —alejándose de cero—, de modo que
   una deducción de un céntimo minora la cuota en un céntimo y no en cero
   (`Test_W2GA15_Coder_Medio_Centimo_Art_77_1_a`); `0,03 × 50 % = 0,015` da `$0.02` y no `$0.01`
   (`Test_W2GA15_Coder_Medio_Centimo_Al_Alza_Art_77_1_a`). El caso del medio céntimo aislado
   (`Test_W2GA15_Coder_Medio_Centimo_En_La_Cuota`) lo hace observable sin resta: con 0,01 euros de
   cuota íntegra y 0,01 de deducción, una mitad truncada dejaría un céntimo de cuota líquida.
6. **Salidas.** Las cuatro salidas son la interfaz de la comunidad: las tres de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20) y el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). El resto de los campos son `internal`
   y no se exportan.
