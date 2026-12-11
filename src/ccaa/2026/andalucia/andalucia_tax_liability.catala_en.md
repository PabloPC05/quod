> Module Andalucia_tax_liability
> Using Fiscal_types
> Using Andalucia_scale

# Ley 35/2006 (LIRPF), arts. 56.3, 73 y 77, y Ley 5/2021 (Andalucía), art. 23 bis. Cierre de la comunidad: ajuste del mínimo personal y familiar y cuota líquida autonómica

Cierre de la capa autonómica andaluza. El *scope* publica las cuatro magnitudes con las que la
comunidad entrega su cuota al Modelo 100: el ajuste del mínimo personal y familiar del art. 56.3
LIRPF —la diferencia entre el mínimo autonómico del art. 23 bis de la Ley 5/2021 y el mínimo estatal
antes de la modulación—, las dos cuotas íntegras del art. 73 LIRPF y la cuota líquida autonómica del
art. 77 LIRPF, que disminuye la cuota íntegra en el 50 por ciento de las deducciones de los apartados
2, 3, 4 y 5 del art. 68 y en el importe de las deducciones autonómicas del capítulo I del título I de
la Ley 5/2021, con el suelo del art. 77.2.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (Ley 35/2006,
de 28 de noviembre, texto consolidado fijado en `sources/MANIFEST.json`) y de
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (Ley 5/2021, de 20 de octubre, de Tributos Cedidos
de la Comunidad Autónoma de Andalucía, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`). Ninguno de los artículos 56, 73 y 77 LIRPF figura entre
los preceptos con redacción de efectos 1 de enero de 2027 que enumera `sources/README.md`, y la norma
andaluza fijada no lleva ninguna anotación de 2027: el texto de `2026/` es el vigente durante el
ejercicio 2026. Las notas de consolidación que cierran el art. 56 y el art. 77 y la que cierra el
art. 23 bis no forman parte del texto articulado y se transcriben como citas, sin entrar en el
modelo.

La cuota íntegra autonómica no se recalcula aquí: la publican los arts. 23, 56.2 y 73 a 76 LIRPF en
`Andalucia_scale.AndaluciaGrossTax` (W2-AN-01), que este *scope* invoca como sub-*scope* con las dos
bases liquidables, el mínimo autonómico y los datos del art. 75. El ajuste del art. 56.3 lo consume
`Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11) y las tres magnitudes de cuota son `input`
de `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20).

Decisiones de modelado que la letra de los preceptos no cierra y que se aplican aquí:

1. **El ajuste del art. 56.3 es una diferencia con signo, sin recorte.** El art. 56.3 forma el mínimo
   personal y familiar con los mínimos de los arts. 57 a 60 LIRPF «incrementados o disminuidos a
   efectos de cálculo del gravamen autonómico en los importes que [...] hayan sido aprobados por la
   Comunidad Autónoma», y el art. 23 bis de la Ley 5/2021 es esa aprobación: fija las cuantías
   andaluzas en lugar de las estatales. El ajuste es
   `regional_personal_and_family_allowance − state_personal_and_family_allowance` y no se acota a
   `$0`, porque el precepto admite el aumento y la disminución y el signo es el dato que el mínimo
   estatal modulado necesita.

2. **El 50 por ciento del art. 77.1.a) se lleva en `money`, como fija la spec congelada.** La
   `catala-metadata` del ticket declara `regional_half_of_article_68_deductions content money`, de
   modo que el porcentaje es un único producto sobre un importe legal y su redondeo es el nativo de
   `money` en Catala 1.3.2: al céntimo más próximo y el medio céntimo alejándose de cero
   (`src/core/fiscal_types.catala_en.md` §4), es decir `0,01 × 50 % = 0,005 → 0,01` y
   `0,05 × 50 % = 0,025 → 0,03`. El cierre de Madrid lo lleva en `decimal` porque así lo fija su
   propia spec congelada (`W2-M-18`); con un solo factor las dos formas dan el mismo céntimo —en
   `decimal` el producto no redondea y la conversión a `money` redondea igual— y este módulo no
   encadena ninguna otra operación sobre ese importe, así que no hay divergencia entre las dos
   (ADR 003 §3.c.1 y §3.d.1, `AGENTS.md` §5.4).

3. **No duplica ni adelanta el 50 por ciento estatal del art. 67.1.b).**
   `State_deductions.StateNetTaxLiability` (W1-16) resta a la cuota íntegra **estatal** el 50 por
   ciento del mismo agregado `article_68_2_to_68_5_deductions`. Este *scope* resta su mitad a la
   cuota íntegra **autonómica** y no consume ninguna salida de aquel módulo ni le pasa la suya: los
   dos reciben el importe total del llamador y cada uno aplica la mitad que su precepto le atribuye.

4. **El suelo del art. 77.2 se modela con `label` y `exception`.** La regla base del apartado 1 lleva
   `label regional_net_tax_liability_rule_art_77_1` y el apartado 2 la exceptúa cuando el resultado
   es negativo, igual que el art. 67.2 en `StateNetTaxLiability` y que el cierre de Galicia
   (`W2-GA-15`). No se escribe como condición negativa de la regla base (`AGENTS.md` §1.2): el
   apartado 2 es un supuesto de hecho propio —«el resultado [...] no podrá ser negativo»— con su
   consecuencia propia, y el resultado es el mismo que el de un acotado en `$0` porque la única
   consecuencia legal es cero.

5. **Ninguna deducción fuera de dominio puede subir la cuota líquida (ADR 003 §4.1).** Los dos
   sumandos del art. 77.1 llegan del llamador y se acotan en `$0` antes de restar: el agregado del
   art. 68.2 a 68.5, para que una mitad negativa no **aumente** la cuota, y cada elemento de
   `regional_deductions`, para que una deducción negativa no reste de las demás. El acotado es por
   sumando y no sobre el total porque el precepto suma deducciones y una deducción negativa no
   existe: el único recorte que la ley ordena sobre la cuota es el suelo del apartado 2.

6. **La lista `regional_deductions` entra con las incompatibilidades resueltas (ADR 004 §2).** Las
   deducciones autonómicas de la Ley 5/2021 son incompatibles entre sí en varios supuestos y la
   elección es del contribuyente; el llamador aporta la lista de las que aplica —con `$0` en las que
   no, y con los importes ya repartidos cuando la ley prorratea (ADR 005 §3)— y este *scope* solo
   suma el importe del art. 77.1.b). El cierre no puede elegir entre incompatibles por su cuenta
   porque no conoce las circunstancias que las excluyen.

7. **Las deducciones autonómicas no se invocan como sub-*scope*.** Cada una exige los hechos del
   capítulo I del título I de la Ley 5/2021 y su acreditación documental, así que sus importes llegan
   ya calculados como `list of money`; el art. 77.1.b) solo manda restar «el importe de las
   deducciones», y esa suma la hace este *scope* con `Money.sum` sobre céntimos exactos.

8. **Precondiciones del llamador (ADR 003 §4.4).** Las dos bases liquidables son las de los arts.
   50.1 y 50.2 LIRPF (W1-14) y la general puede llegar negativa (arts. 48.a y 50.3):
   `Andalucia_scale` la acota en el reparto del mínimo del art. 56.2 y
   `Fiscal_math.ProgressiveScale` no grava por debajo de `$0`, de modo que una base negativa da cuota
   cero y el suelo del art. 77.2 deja la cuota líquida en `$0`. Un mínimo autonómico negativo, un
   agregado de deducciones fuera de contrato o una lista con importes no redondeados son errores de
   quien llama y no se corrigen aquí: el módulo solo acota lo que podría aumentar la cuota
   (decisión 5) y lo que la ley manda acotar (decisión 4).

## Artículo 56. Mínimo personal y familiar (LIRPF)

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

- <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

## Artículo 73. Cuota íntegra autonómica (LIRPF)

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

## Artículo 77. Cuota líquida autonómica (LIRPF)

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

- <small>Se modifica el apartado 1 por el art. 1.52 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

- <small>Se modifica el apartado 1 por el art. 27.8 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

- <small>Se modifica el apartado 1, con efectos desde el 1 de enero de 2013, por el art. 1.5 de la Ley 16/2012, de 27 de diciembre. [Ref. BOE-A-2012-15650](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-15650).</small>

- <small>Se modifica por la disposición final 2.12 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

- <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5</small>

## Artículo 23 bis. Mínimo personal y familiar (Ley 5/2021)

De conformidad con lo dispuesto en el artículo 46.1.a) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se incrementan los mínimos del contribuyente, por descendientes, por ascendientes y por discapacidad establecidos en los artículos 57, 58, 59 y 60 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, que quedan fijados en los siguientes importes:

1\. El mínimo del contribuyente regulado por el artículo 57 de la Ley 35/2006, de 28 de noviembre, será:

a) Con carácter general, 5.790 euros anuales.

b) Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.200 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.460 euros anuales.

2\. El mínimo por descendientes regulado por el artículo 58 de la Ley 35/2006, de 28 de noviembre, será:

a) En los supuestos previstos en el apartado 1 del artículo 58 de la Ley 35/2006, de 28 de noviembre:

1.º 2.510 euros anuales por el primer descendiente.

2.º 2.820 euros anuales por el segundo descendiente.

3.º 4.170 euros anuales por el tercer descendiente.

4.º 4.700 euros anuales por el cuarto descendiente y siguientes.

b) Cuando el descendiente sea menor de tres años, el mínimo a que se refiere el apartado a) anterior se aumentará en 2.920 euros anuales.

3\. El mínimo por ascendientes regulado en el artículo 59 de la Ley 35/2006, de 28 de noviembre, será:

a) En el supuesto previsto en el apartado 1 del artículo 59 de la Ley 35/2006, de 28 de noviembre, 1.200 euros anuales.

b) Cuando el ascendiente sea mayor de 75 años, el mínimo a que se refiere el apartado a) anterior se aumentará en 1.460 euros anuales.

4\. El mínimo por discapacidad regulado en el artículo 60 de la Ley 35/2006, de 28 de noviembre, será:

a) En los supuestos previstos en el apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

1.º 3.130 euros anuales cuando el contribuyente sea una persona con discapacidad y de 9.390 euros anuales cuando el contribuyente acredite un grado de discapacidad igual o superior al 65 por ciento.

2.º En el supuesto previsto en el párrafo segundo del apartado 1 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.130 euros anuales.

b) En los supuestos previstos en el apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre:

1.º 3.130 euros anuales por cada uno de los ascendientes o descendientes con discapacidad.

2.º 9.390 euros anuales por cada uno de los ascendientes o descendientes cuando acrediten un grado de discapacidad igual o superior al 65 por ciento.

3.º En el supuesto previsto en el párrafo segundo del apartado 2 del artículo 60 de la Ley 35/2006, de 28 de noviembre, los mínimos regulados en este apartado se aumentarán en 3.130 euros anuales.

- <small>Se añade por el art. 1.2 del Decreto-ley 7/2022, de 20 de septiembre. [Ref. BOJA-b-2022-90287](https://www.boe.es/buscar/doc.php?id=BOJA-b-2022-90287)</small>

- <small>Téngase en cuenta que artículo surte efectos desde el 1 de enero de 2022, según establece la disposición final 2 del citado decreto-ley.</small>

### CAPÍTULO II. Impuesto sobre el patrimonio

El epígrafe del capítulo siguiente se transcribe porque cierra el bloque fijado del art. 23 bis en
`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`; no forma parte del articulado de este ticket.

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner (`docs/wave2_backlog/andalucia.json`, ticket
`W2-AN-12`, huella `6e93dd1f720287e30d13f043c595c93c578a5cc2db7dda959a1e07fe04ce8eb5`) y se
reproduce aquí completa y sin cambios.

```catala-metadata
declaration scope AndaluciaTaxLiability:
  # Art. 56.3 LIRPF y art. 23 bis de la Ley 5/2021: el mínimo autonómico y el mínimo
  # estatal antes de la modulación; su diferencia es el ajuste del art. 56.3.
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
  # Art. 77.1.b) LIRPF: deducciones autonómicas del capítulo I del título I de la Ley
  # 5/2021 que el contribuyente aplica, cada una ya con sus límites y con las
  # incompatibilidades resueltas por quien llama.
  input regional_deductions content list of money
  internal regional_half_of_article_68_deductions content money
  internal regional_deductions_total content money
  internal regional_net_tax_liability_before_floor content money
  gross_tax_scope scope Andalucia_scale.AndaluciaGrossTax
  output regional_allowance_adjustment content money
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_net_tax_liability content money
```

```catala
scope AndaluciaTaxLiability:
  # Art. 73 LIRPF: la cuota íntegra autonómica es la que calculan los arts. 23, 56.2 y 74 a 76
  # LIRPF en Andalucia_scale.AndaluciaGrossTax (W2-AN-01), que recibe las dos bases liquidables,
  # el mínimo autonómico del art. 23 bis y los dos datos del art. 75.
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

  # Art. 56.3 LIRPF y art. 23 bis de la Ley 5/2021: el mínimo personal y familiar del gravamen
  # autonómico se «incrementa o disminuye» respecto del estatal en los importes que aprueba la
  # Comunidad Autónoma. El ajuste es la diferencia, con su signo y sin recorte.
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
  # sube la cuota (ADR 003 §4.1). La lista llega con las incompatibilidades del capítulo I del
  # título I de la Ley 5/2021 ya resueltas por el llamador (ADR 004 §2).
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
   `Andalucia_scale.AndaluciaGrossTax`: las dos bases liquidables (W1-14), el mínimo autonómico
   (W2-AN-02) y los dos datos del art. 75 LIRPF. No se le pasa el mínimo estatal: el art. 56.3 no
   modula el mínimo que grava la escala autonómica, solo explica la diferencia entre las dos
   cuantías, que es lo que publica `regional_allowance_adjustment`. La magnitud que la cuota líquida
   disminuye es `gross_tax_scope.regional_gross_tax` —la suma del art. 73—, de modo que la resta del
   art. 77.1 se hace una sola vez sobre la cuota íntegra completa.

2. **Redondeo (ADR 003 §3.c.2, §3.d.1 y `AGENTS.md` §5.4).** Las cuotas íntegras y el ajuste son
   sumas y restas de importes legales que la escala ya devuelve al céntimo; el 50 por ciento es un
   único producto sobre un importe legal; y la suma de `regional_deductions` es exacta porque sus
   elementos son céntimos ya redondeados. No hay ninguna cadena con dos productos o divisiones que
   arrastrar en `decimal`, y por eso el módulo no convierte nada a `decimal`.

3. **Frontera de `$0` del art. 77.2.** El suelo se prueba en `$0.00` exacto
   (`Test_W2AN12_Coder_Suelo_Cero_Art_77_2`), un céntimo por encima
   (`Test_W2AN12_Coder_Suelo_Cero_Un_Centimo_Por_Encima`) y un céntimo por debajo
   (`Test_W2AN12_Coder_Suelo_Cero_Por_Debajo`); el punto inferior negativo no es una cuota líquida,
   sino el supuesto que el apartado 2 recorta.

4. **Clases de entrada del ticket.** `negative_money`: el agregado del art. 68, las deducciones
   autonómicas y la base liquidable general se prueban negativos. `empty_and_singleton_list`:
   `regional_deductions` se prueba vacía y con un solo importe.

5. **Medio céntimo.** `0,01 × 50 % = 0,005` se redondea a `$0.01` —alejándose de cero—, de modo que
   una deducción de un céntimo minora la cuota en un céntimo y no en cero
   (`Test_W2AN12_Coder_Medio_Centimo_Art_77_1_a`); `0,05 × 50 % = 0,025` da `$0.03` y no `$0.02`
   (`Test_W2AN12_Coder_Medio_Centimo_Al_Alza_Art_77_1_a`), que es la frontera que distingue el
   redondeo de `money` del redondeo al par.

6. **Art. 75 encadenado.** El dato de las anualidades por alimentos entra al sub-*scope* de la escala
   y la especialidad se dispara allí, no aquí: `Test_W2AN12_Coder_Anualidades_Art_75` fija la cuota
   de 1.811,90 euros que resulta de aplicar la escala a las anualidades y al resto de la base con la
   minoración del mínimo incrementado en 1.980 euros, frente a los 2.075,00 de la regla general que
   fija `Test_W2AN12_Coder_Hijos_Con_Minimo_Desactivan_El_Art_75`.

7. **Salidas.** Las cuatro salidas son la interfaz de la comunidad: las tres de cuota son `input` de
   `Filing_obligation_and_modelo100.Modelo100StateReturn` (W1-20) y el ajuste lo es de
   `Minimo_personal.TotalPersonalAndFamilyAllowance` (W1-11). El resto de los campos son `internal`
   y no se exportan.
