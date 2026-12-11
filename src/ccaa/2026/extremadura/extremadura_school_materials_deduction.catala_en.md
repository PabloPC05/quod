> Module Extremadura_school_materials_deduction
> Using Fiscal_types

# W2-EX-07 — Deducción por la compra de material escolar (art. 10)

Ley 6/2010, de 17 de marzo, de medidas tributarias en la Comunidad Autónoma de Extremadura. Texto
literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md`
(`BOE-A-2018-8159`, commit `63d32a0bcea7b274aeb235759cbe7879c99d2eb1`, fijado en
`sources/MANIFEST.json`): el art. 10 en sus líneas 439–449 y el art. 12 bis en sus líneas 705–721.
Se copia la redacción vigente en 2026, incluida la modificación de la disposición final 2.9 de la
Ley 2/2026, de 3 de agosto, con efectos 1 de enero de 2026. Las notas `<small>` de consolidación
van indentadas para que no se lean como directivas Catala (`>` inicial) y no forman parte del texto
articulado.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-07`, huella
`3371c3e95f619b064e05b5f7386786121a62657adda0f5fd3e3aa4bff939f74f`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration scope ExtremaduraSchoolMaterialsDeduction:
  # Art. 10: 30 euros por hijo o descendiente en edad escolar obligatoria por el que se tenga
  # derecho al mínimo por descendientes. El Manual práctico de Renta 2025 concreta la edad
  # escolar obligatoria en «una edad comprendida entre los 6 y 15 años en la fecha de devengo del
  # impuesto». Un elemento por descendiente con derecho al mínimo por descendientes.
  input descendants_birth_dates content list of date
  input accrual_date content date
  # Art. 10, párrafo tercero: cuando un hijo o descendiente conviva con ambos padres o
  # ascendientes, el importe se prorratea por partes iguales si optan por tributación individual.
  input taxpayers_sharing_deduction content integer
  # Art. 10, párrafo primero, y 12 bis: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal school_age_descendants content list of date
  internal qualifying_descendants_count content integer
  internal amount_per_descendant content money
  internal sharing_share content decimal
  internal income_limit_met content boolean
  output school_materials_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La edad escolar obligatoria es la que concreta el Manual: 6 a 15 años cumplidos a la fecha de
   devengo.** El art. 10 no fija una edad; el Manual práctico de Renta 2025 de la AEAT concreta
   «una edad comprendida entre los 6 y 15 años en la fecha de devengo del impuesto», y esa lectura
   es la que congela el Planner (nota D-13 del backlog, ADR 003 §1.3 y §2.4). La edad se calcula
   dentro del módulo con `Fiscal_types.CompletedAge` a `accrual_date`, que recorta el aniversario
   del 29 de febrero al último día del mes en los años no bisiestos (ADR 003 §2.2). Los dos
   extremos son cerrados: 6 y 15 años cumplidos entran, 5 y 16 no.

2. **La lista de fechas de nacimiento llega ya depurada por el llamador.** El art. 10, párrafo
   segundo, exige que el descendiente dé derecho al mínimo por descendientes del art. 58 LIRPF: el
   llamador filtra la lista de `Minimo_personal` (W1-11) y entrega solo esas fechas (ADR 003
   §4.2). El módulo no reconstruye el mínimo estatal ni añade condiciones de convivencia: la
   deducción corresponde a los padres o ascendientes que convivan con los hijos escolarizados.

3. **El límite de renta es la suma de la base imponible general y la del ahorro, sin recortar
   signos.** «Las sumas de las bases imponibles general y del ahorro no sea superior a 30.000 euros
   en caso de tributación individual o a 55.000 euros en caso de tributación conjunta» es `<=` en
   `money` (ADR 003 §1.1 y §3.b). Una base general negativa se conserva con su signo (arts. 48.a y
   50.3 LIRPF, ADR 003 §4.1): la suma se cumple igual y no se acota.

4. **El art. 12 bis suprime el límite de renta, pero no crea derecho a la deducción.** Para los
   contribuyentes con residencia habitual en municipios o entidades locales menores de menos de
   3.000 habitantes que, además, sean familia numerosa o ascendientes separados legalmente o sin
   vínculo matrimonial con dos hijos en las condiciones de la letra b), «no existirá ningún límite
   en las bases imponibles general y del ahorro». La población se compara con `< 3.000` porque el
   texto dice «población inferior a 3.000 habitantes» (ADR 003 §1.1), y las dos circunstancias
   personales son hechos acreditados del llamador (ADR 003 §4.2). El artículo solo levanta el
   límite: los demás requisitos del art. 10 (edad escolar y mínimo por descendientes) siguen
   siendo necesarios.

5. **El prorrateo del art. 10, párrafo tercero, solo opera en tributación individual.** «Cuando un
   hijo o descendiente conviva con ambos padres o ascendientes el importe de la deducción se
   prorrateará por partes iguales en la declaración de cada uno de ellos, en el caso de que optaran
   por tributación individual». En tributación conjunta la deducción se practica entera una sola
   vez. El divisor se blinda con `Integer.max of (taxpayers_sharing_deduction, 1)` y la fracción se
   acota en `[0, 1]` (ADR 003 §3.e.2): el llamador entrega el número de contribuyentes que se
   reparten la deducción, que es 1 cuando no hay reparto.

6. **Una sola conversión a `money`.** El importe es `30 × descendientes × fracción de reparto`, una
   sola magnitud legal: se compone en `decimal` y se convierte a `money` una vez (ADR 003 §3.c.1 y
   §3.d.1). La salida se acota en `$0` porque una deducción en cuota nunca es negativa (ADR 003
   §4.1).

7. **Regla base de importe cero y excepción positiva (AGENTS.md §1.2).** La deducción se modela con
   una regla base de importe cero —el supuesto en que no se cumple el límite de renta— y la
   concesión como excepción de la anterior bajo la condición positiva `income_limit_met`. No
   aparece ningún `not` en `under condition`.

## Artículo 10. Deducción autonómica por la compra de material escolar.

###### Artículo 10. Deducción autonómica por la compra de material escolar.

Los contribuyentes que tengan a su cargo hijos o descendientes en edad escolar obligatoria podrán deducir 30 euros de la cuota íntegra autonómica por la compra de material escolar, siempre que las sumas de las bases imponibles general y del ahorro no sea superior a 30.000 euros en caso de tributación individual o a 55.000 euros en caso de tributación conjunta.

Se podrá aplicar la deducción por cada hijo o descendiente por los que tengan derecho al mínimo por descendientes regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio.

Solo tendrán derecho a practicar la deducción los padres o ascendientes que convivan con sus hijos o descendientes escolarizados. Cuando un hijo o descendiente conviva con ambos padres o ascendientes el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, en el caso de que optaran por tributación individual.

  <small>Se modifica por la disposición final 2.9 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

  <small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

El párrafo primero fija la cuantía —30 euros por hijo o descendiente en edad escolar obligatoria— y
el límite de renta de la suma de las dos bases imponibles; el párrafo segundo limita el universo de
descendientes a los que generan el mínimo del art. 58 LIRPF; el párrafo tercero atribuye la
deducción a los ascendientes que conviven con los hijos y ordena el reparto por partes iguales en
tributación individual.

```catala
scope ExtremaduraSchoolMaterialsDeduction:
  # Art. 12 bis: el límite de renta no existe para los contribuyentes con residencia habitual en
  # municipios o entidades locales menores de menos de 3.000 habitantes que sean familia numerosa
  # (letra a) o ascendientes separados legalmente o sin vínculo matrimonial con dos hijos en las
  # condiciones de la letra b). «Población inferior a 3.000 habitantes» es `< 3000` (ADR 003
  # §1.1); las dos circunstancias personales son hechos acreditados del llamador (ADR 003 §4.2).
  definition article_12_bis_applies equals
    municipality_population < 3000
    and (large_family_title or single_parent_with_two_children)

  # Art. 10, párrafo primero, y art. 12 bis: «las sumas de las bases imponibles general y del
  # ahorro no sea superior a 30.000 euros en caso de tributación individual o a 55.000 euros en
  # caso de tributación conjunta». «No sea superior» es `<=` en `money` (ADR 003 §1.1 y §3.b): el
  # importe exacto conserva el derecho y el céntimo siguiente lo retira. Una base general negativa
  # se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1). El art. 12 bis sustituye
  # este requisito por la ausencia de límite, sin alterar el resto del art. 10.
  definition income_limit_met equals
    article_12_bis_applies
    or (if filing_mode = Individual then
          general_tax_base + savings_tax_base <= $30,000.00
        else
          general_tax_base + savings_tax_base <= $55,000.00)

  # Art. 10, párrafo segundo, y Manual práctico de Renta 2025: «edad comprendida entre los 6 y 15
  # años en la fecha de devengo del impuesto», con los dos extremos cerrados (ADR 003 §1.3 y
  # §2.4). La edad se mide con `Fiscal_types.CompletedAge`, que recorta el aniversario del 29 de
  # febrero al último día del mes (ADR 003 §2.2). La lista de entrada ya viene depurada por el
  # llamador con el mínimo por descendientes del art. 58 LIRPF.
  definition school_age_descendants equals
    list of birth_date among descendants_birth_dates such that
      (output of Fiscal_types.CompletedAge with {
        -- birth_date: birth_date
        -- reference_date: accrual_date
      }).completed_age >= 6
      and (output of Fiscal_types.CompletedAge with {
        -- birth_date: birth_date
        -- reference_date: accrual_date
      }).completed_age <= 15

  # Art. 10, párrafo segundo: «por cada hijo o descendiente por los que tengan derecho al mínimo
  # por descendientes», es decir, un elemento de la lista por cada descendiente que cumple la edad
  # escolar obligatoria.
  definition qualifying_descendants_count equals number of school_age_descendants

  # Art. 10, párrafo primero: «podrán deducir 30 euros […] por la compra de material escolar».
  definition amount_per_descendant equals $30.00

  # Art. 10, párrafo tercero: «Cuando un hijo o descendiente conviva con ambos padres o
  # ascendientes el importe de la deducción se prorrateará por partes iguales en la declaración de
  # cada uno de ellos, en el caso de que optaran por tributación individual». En conjunta no hay
  # reparto. El divisor se blinda con `Integer.max of (…, 1)` y la fracción queda en `[0, 1]`
  # (ADR 003 §3.e.2).
  definition sharing_share equals
    if filing_mode = Individual then
      Decimal.min of 1.0,
        (1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))))
    else 1.0

  # Art. 10, párrafo primero, y art. 12 bis: sin la suma de las bases imponibles dentro del límite
  # que corresponda a la modalidad —o sin límite por aplicación del art. 12 bis— no hay derecho a
  # la deducción. Es la regla base del importe y la concede la excepción positiva de abajo, sin
  # ningún `not` (AGENTS.md §1.2).
  label no_right_to_school_materials_deduction_art_10
  definition school_materials_deduction equals $0

  # Art. 10, párrafos primero a tercero: 30 euros por cada descendiente en edad escolar obligatoria
  # con derecho al mínimo por descendientes, prorrateados por partes iguales en tributación
  # individual. El producto se compone en `decimal` y se convierte a `money` una sola vez (ADR 003
  # §3.c.1 y §3.d.1); la aguja se acota en `$0` porque una deducción en cuota nunca es negativa
  # (ADR 003 §4.1).
  label school_materials_deduction_art_10
  exception no_right_to_school_materials_deduction_art_10
  definition school_materials_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($1.00
        * ((decimal of amount_per_descendant)
           * (decimal of qualifying_descendants_count)
           * sharing_share))
```

## Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

  <small>Se modifica por la disposición final 2.15 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

  <small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

  <small>Se modifica por la disposición final 1.3 de la Ley 1/2024, de 5 de febrero. [Ref. BOE-A-2024-3213](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-3213)</small>

  <small>Se añade por la disposición final 2.3 de la Ley 3/2022, de 17 de marzo. [Ref. BOE-A-2022-5853#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-5853)</small>

  <small>Este artículo será de aplicación a los hechos imponibles que se devengen a partir del 1 de enero de 2022, según establece la disposición final 5 de la citada Ley.</small>

El art. 12 bis comprende los arts. 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de la ley. Solo el
art. 10 tiene *scope* en este ticket; los demás pertenecen a sus propios módulos y no se modelan
aquí. La exclusión del límite alcanza a este art. 10 con las dos condiciones acumulativas que fija
el precepto: residencia en un municipio o entidad local menor de menos de 3.000 habitantes y alguna
de las letras a) o b). El art. 12 bis no amplía el universo de descendientes ni la edad escolar: el
art. 10 sigue exigiendo el mínimo por descendientes del art. 58 LIRPF y la edad escolar obligatoria.
