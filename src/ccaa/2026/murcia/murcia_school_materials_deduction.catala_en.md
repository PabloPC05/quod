> Module Murcia_school_materials_deduction
> Using Fiscal_types

# W2-MU-10 — Deducción por gastos en la adquisición de material escolar y libros de texto

Deducción autonómica de la cuota íntegra murciana por el material escolar y los libros de texto de
los descendientes escolarizados en el segundo ciclo de educación infantil, educación primaria y
educación secundaria obligatoria. El precepto tiene seis apartados: el primero define el hecho, el
segundo fija la cuantía en 120 euros por cada descendiente, el tercero condiciona el derecho a cuatro
límites de base imponible que dependen de la condición legal de familia numerosa y de la modalidad de
declaración, el cuarto atribuye la deducción al ascendiente que pagó y ordena el prorrateo por partes
iguales, el quinto limita los descendientes computables a los que dan derecho al mínimo por
descendientes del art. 58 LIRPF y el sexto minora el importe por descendiente en las becas y ayudas
que cubran esos gastos.

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` del `sources/MANIFEST.json`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`,
SHA-256 `8569e361abe5c359b06d124775c08a99a31c327210edb36f215849c74a8917f0`, líneas 347 a 372). El
texto fijado no trae notas de consolidación dentro de ese bloque.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **La cuantía es fija y se computa por descendiente (art. 1.Ocho.2, .4 y .6; ADR 004 §8).** La
   deducción es de 120 euros «por cada descendiente», sin porcentaje ni escala; la entrada es una
   lista con un elemento por descendiente porque la minoración del apartado 6 es «por cada
   descendiente» y el prorrateo del apartado 4 reparte una cuantía que se calcula uno a uno. Con una
   base agregada no se podría aplicar la beca de un descendiente sin arrastrar a los demás.
2. **Los cuatro límites del apartado 3 son `<=` y el valor exacto conserva el derecho
   (ADR 003 §1.1).** El texto dice «no supere los 20.000 euros», «los 40.000», «los 33.000» y «los
   53.000»: «no supere U» es `<= U` en la tabla del ADR 003 §1.1, de modo que 20.000,00 euros
   exactos deducen y 20.000,01 no. La base que se mide es la suma de la base imponible general y de
   la del ahorro, literal del apartado 3, comparada en `money` contra `money`, que es exacto
   (ADR 003 §3.b); una base general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF,
   ADR 003 §4.1) y la suma se cumple igual.
3. **La familia numerosa elige pareja de límites, no un importe distinto (art. 1.Ocho.3.a) y b)).**
   El título de familia numerosa no cambia la cuantía de 120 euros: cambia el techo de renta, de
   20.000/40.000 a 33.000/53.000. Las dos letras se modelan como la elección del umbral y no como dos
   reglas que concurran sobre la salida.
4. **La beca minora la deducción ya fijada, no el gasto (art. 1.Ocho.6).** «El importe de la
   deducción deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y
   ayudas», es decir, 120,00 menos la beca del descendiente. El suelo en `$0` es por sumando
   (ADR 003 §4.1): una beca superior a 120 euros deja su descendiente en 0,00 y no resta de los
   demás, y una beca negativa —dato fuera de contrato— no eleva la deducción por encima de 120,00.
5. **El prorrateo del apartado 4 se blinda en el denominador y en la fracción (ADR 003 §3.e.2 y
   §4.4).** `taxpayers_sharing_deduction` es el número de declarantes con derecho que aporta el
   llamador; el divisor se acota con `Integer.max of (n, 1)` para que el cero no llegue nunca al
   denominador y la fracción `1/n` se acota en `[0, 1]` porque es una cuota de titularidad que
   prorratea. Con un solo declarante la fracción es 1 y la deducción no se reduce.
6. **Un solo redondeo por sumando (ADR 003 §3.d.1 y AGENTS.md §5.4).** La cadena de cada descendiente
   —cuantía menos beca, dividida entre los declarantes— se arrastra en `decimal` y cada sumando se
   convierte a `money` una sola vez con `$1.00 * (…)`; la suma se hace con `Money.sum` sobre céntimos
   ya exactos, de modo que no hay un segundo redondeo. Con siete declarantes y dos descendientes cada
   sumando es 120,00 / 7 = 17,142857… → 17,14 y el total 34,28, frente a 34,29 si se convirtiera a
   `money` una sola vez al cerrar la suma.
7. **El apartado 5 y el art. 58 LIRPF son un filtro del llamador.** Solo computan los descendientes
   que dan derecho al mínimo por descendientes y esa condición se acredita fuera del módulo, como
   advierte el comentario del campo en la `catala-metadata` congelada: la lista que llega ya está
   filtrada y el módulo no reconstruye el mínimo.
8. **Regla base de importe cero y excepción positiva (AGENTS.md §1.2).** El importe se modela con una
   regla base de 0,00 euros —la base imponible fuera del límite del apartado 3— y la concesión como
   excepción de la anterior bajo la condición positiva `income_limit_met`. No aparece ningún `not` en
   `under condition`.

## Artículo 1.Ocho. Deducción por gastos en la adquisición de material escolar y libros de texto.

Ocho. Deducción por gastos en la adquisición de material escolar y libros de texto.

1\. Los contribuyentes podrán aplicar una deducción autonómica por la adquisición de material escolar y libros de texto derivados de la escolarización de sus descendientes en el segundo ciclo de educación infantil, educación primaria y educación secundaria obligatoria.

2\. El importe de la deducción será de 120 euros por cada descendiente.

3\. Tendrán derecho a esta deducción quienes cumplan los siguientes requisitos:

a) En el supuesto de contribuyentes que no formen parte de una unidad familiar que tenga la condición legal de familia numerosa:

1.º En caso de declaración individual, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 20.000 euros.

2.º En caso de declaración conjunta, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 40.000 euros.

b) En el supuesto de contribuyentes que formen parte de una unidad familiar que tenga la condición legal de familia numerosa:

1.º En caso de declaración individual, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 33.000 euros.

2.º En caso de declaración conjunta, aquellos en que la cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no supere los 53.000 euros.

4\. La deducción corresponderá al ascendiente que haya satisfecho las cantidades destinadas a la adquisición de los libros de texto y del material escolar. Cuando exista más de un declarante con derecho a la aplicación de la deducción, el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos.

5\. Para la aplicación de la presente deducción, sólo se tendrán en cuenta aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

6\. El importe de la deducción deberá minorarse, por cada descendiente, en la cantidad correspondiente a las becas y ayudas obtenidas en el período impositivo procedentes de la Comunidad Autónoma de la Región de Murcia o de cualquier otra Administración Pública, que cubra la totalidad o parte de los gastos por adquisición de material escolar o libros de texto.


## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/murcia.json`, ticket `W2-MU-10`,
huella `d1657f29bc3741390ab47e14dfd59d27b5b1d94ee86c57544bb0666e36bd94fa`) fija las entradas, las
tres salidas internas y la salida del `scope`; se reproduce completa y sin cambios:

```catala-metadata
declaration structure MurciaSchoolMaterialsDescendant:
  # Art. 1.Ocho.6: «El importe de la deducción deberá minorarse, por cada descendiente, en
  # la cantidad correspondiente a las becas y ayudas obtenidas en el período impositivo
  # procedentes de la Comunidad Autónoma de la Región de Murcia o de cualquier otra
  # Administración Pública» que cubran esos gastos.
  data scholarship_amount content money

declaration scope MurciaSchoolMaterialsDeduction:
  # Art. 1.Ocho.2: «El importe de la deducción será de 120 euros por cada descendiente».
  # Art. 1.Ocho.5: solo cuentan los descendientes que den derecho al mínimo por
  # descendientes del art. 58 LIRPF. Un elemento por descendiente, porque la minoración por
  # becas es por descendiente (ADR 004 §8).
  input descendants content list of MurciaSchoolMaterialsDescendant
  # Art. 1.Ocho.3: la suma de las bases imponibles no puede superar 20.000 euros en
  # individual y 40.000 en conjunta para las familias no numerosas, ni 33.000 y 53.000 para
  # las familias numerosas.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input large_family_title content boolean
  # Art. 1.Ocho.4: «Cuando exista más de un declarante con derecho a la aplicación de la
  # deducción, el importe de la misma se prorrateará por partes iguales en la declaración de
  # cada uno de ellos». El Manual 2025 añade que si uno de ellos no presenta declaración por
  # no estar obligado, el otro puede aplicarla en su totalidad (duda D-7).
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_per_descendant content money
  internal amount_per_descendant content list of decimal
  internal income_limit_met content boolean
  output school_materials_deduction content money
```

El `scope` las define así: `income_limit_met` es el requisito del apartado 3 con los cuatro umbrales,
`maximum_deduction_per_descendant` la cuantía del apartado 2, `amount_per_descendant` el importe que
aporta cada descendiente después de la beca del apartado 6 y del prorrateo del apartado 4, y
`school_materials_deduction` la suma de esos sumandos.

```catala
scope MurciaSchoolMaterialsDeduction:
  # Art. 1.Ocho.3.a) y b): «la cantidad resultante de la suma de la base imponible general y de la
  # base imponible del ahorro no supere los 20.000 euros» en individual y «los 40.000 euros» en
  # conjunta para quien no forma parte de una unidad familiar con la condición legal de familia
  # numerosa, ni «los 33.000 euros» en individual y «los 53.000 euros» en conjunta para quien sí la
  # tiene. «No supere U» es `<= U` y el importe exacto conserva el derecho (ADR 003 §1.1): el céntimo
  # siguiente lo retira. La comparación es `money` contra `money`, exacta (ADR 003 §3.b), y la base
  # imponible general se suma con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  definition income_limit_met equals
    if large_family_title then
      if filing_mode = Individual then
        (general_tax_base + savings_tax_base) <= $33,000.00
      else
        (general_tax_base + savings_tax_base) <= $53,000.00
    else if filing_mode = Individual then
      (general_tax_base + savings_tax_base) <= $20,000.00
    else
      (general_tax_base + savings_tax_base) <= $40,000.00

  # Art. 1.Ocho.2: «El importe de la deducción será de 120 euros por cada descendiente». Es una
  # cuantía fija por descendiente y no un porcentaje, y no depende del título de familia numerosa,
  # que solo mueve el techo de renta del apartado 3.
  definition maximum_deduction_per_descendant equals $120.00

  # Art. 1.Ocho.2, .4 y .6, en el orden del precepto: la cuantía del apartado 2 se minora «por cada
  # descendiente, en la cantidad correspondiente a las becas y ayudas» del apartado 6 y el resultado
  # «se prorrateará por partes iguales» entre los declarantes con derecho del apartado 4. La cadena va
  # en `decimal` y cada sumando se convierte a `money` una sola vez al cerrar la salida
  # (ADR 003 §3.d.1). La resta queda acotada por los dos extremos de la cuantía legal: el suelo en `$0`
  # es por sumando, de modo que una beca superior a 120 euros deja ese descendiente en cero y no resta
  # de los demás (ADR 003 §4.1), y el techo en la cuantía íntegra impide que una beca negativa —dato
  # fuera de contrato— convierta la minoración del apartado 6 en un aumento. El divisor se acota en 1
  # antes de dividir (`Integer.max of (n, 1)`, ADR 003 §4.4) y la fracción que prorratea se acota en
  # `[0, 1]` (ADR 003 §3.e.2).
  definition amount_per_descendant equals
    map each d among descendants to
      (decimal of
         (Money.min of maximum_deduction_per_descendant,
            (Money.max of $0, (maximum_deduction_per_descendant - d.scholarship_amount))))
      * (Decimal.min of 1.0,
          (Decimal.max of 0.0,
            (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))))))

  # Art. 1.Ocho.3: sin la suma de las bases imponibles dentro del límite que corresponde a la
  # modalidad de declaración y a la condición de familia numerosa no hay derecho a la deducción. Es la
  # regla base del importe y la concede la excepción positiva de abajo, sin ningún `not`
  # (AGENTS.md §1.2).
  label no_right_to_school_materials_deduction_art_1_ocho_3
  definition school_materials_deduction equals $0

  # Art. 1.Ocho.2, .4 y .6: con la base imponible dentro del límite, la deducción es la suma de los
  # importes por descendiente —cada uno ya minorado en su beca y prorrateado entre los declarantes con
  # derecho—. Cada sumando se convierte a `money` una sola vez con `$1.00 * (…)`, que es el único
  # redondeo de la cadena (ADR 003 §3.d.1), y la suma se hace con `Money.sum` sobre céntimos ya
  # exactos. `Money.sum` de una lista vacía es cero, así que la lista sin descendientes da 0,00 sin
  # regla aparte, y el total se acota en `$0` (ADR 003 §4.1).
  label school_materials_deduction_art_1_ocho_2
  exception no_right_to_school_materials_deduction_art_1_ocho_3
  definition school_materials_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      (Money.sum of (map each a among amount_per_descendant to $1.00 * a))
```
