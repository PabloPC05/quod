> Module Andalucia_birth_and_adoption_deductions
> Using Fiscal_types

# Ley 5/2021, de 20 de octubre (Andalucía) — Artículos 11 y 12: deducciones por nacimiento,
# adopción, acogimiento familiar de menores y adopción internacional

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
(`BOE-A-2021-17915`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`, fijado en
`sources/MANIFEST.json`): Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma
de Andalucía. Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de consolidación
(el historial de reformas del art. 11 por la Ley 8/2025, de 22 de diciembre), que no forman parte del
texto articulado; `sources/README.md` confirma que el fichero está consolidado a 2026-01-01 y que la
norma no contiene redacción con efectos 1 de enero de 2027.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-04`, huella
`493d02e34ed46a7edd3a9321aebdccb85df08bb6cfb2256f0eaa707fe6f0e409`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AndaluciaBirthAdoptionOrFosterDeduction:
  # Art. 11.1: 200 euros por cada hijo nacido o adoptado y por cada menor en régimen de
  # acogimiento familiar simple, permanente o preadoptivo, administrativo o judicial. El
  # llamador excluye los supuestos que no dan derecho: ayudas de la Administración
  # vinculadas al acogimiento, convivencia inferior a 90 días y acogimiento preadoptivo
  # con adopción en el período (art. 11.6).
  input qualifying_births_adoptions_or_foster_placements content integer
  # Art. 11.2 y art. 8: 400 euros si el contribuyente reside en un municipio con
  # problemas de despoblación (cifra de población inferior a 3.000 habitantes).
  input municipality_population content integer
  # Art. 11.3: partos, adopciones o acogimientos múltiples; la cuantía correspondiente se
  # incrementa en 200 euros por cada hijo o menor.
  input multiple_birth_adoption_or_foster_placement content boolean
  # Art. 11.4: cuando sean dos los contribuyentes con derecho, partes iguales.
  input taxpayers_sharing_deduction content integer
  internal amount_per_child content money
  internal sharing_share content decimal
  output birth_adoption_or_foster_deduction content money

declaration scope AndaluciaInternationalAdoptionDeduction:
  # Art. 12.1: 600 euros por cada hijo adoptado en el ámbito internacional, en el período
  # en que se inscribe la adopción en el Registro Civil.
  input internationally_adopted_children_count content integer
  # Art. 12.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12.4: cuando sean dos los contribuyentes con derecho, partes iguales.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output international_adoption_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El contador de hijos llega ya depurado (art. 11.1 y 11.6).**
   `qualifying_births_adoptions_or_foster_placements` es el número de hijos nacidos o adoptados y de
   menores en acogimiento familiar **con derecho** a la deducción: el llamador excluye los tres
   supuestos del art. 11.6 —acogimiento en el que se han recibido ayudas de la Administración de la
   Comunidad Autónoma vinculadas con el acogimiento, convivencia con el menor inferior a 90 días en
   el período impositivo y acogimiento familiar preadoptivo cuando la adopción se ha producido en el
   período—, que dependen de hechos que no están en `sources/` ni en el contrato congelado (ADR 003
   §4.2 y §4.4). La frontera de los 90 días es «al menos 90 días», es decir `>= 90`, y también la
   resuelve el llamador al decidir si el menor computa: el módulo no recibe días de convivencia.

2. **La despoblación se mide con «menos de 3.000 habitantes» (art. 8.1 y art. 11.2).** «Menos de» es
   `<` en la tabla del ADR 003 §1.1, así que 3.000 habitantes exactos no dan los 400 euros y 2.999 sí.
   La cifra de población es la del padrón que el art. 8.2 remite al art. 10.4 b) de la Ley 6/2010, de
   11 de junio, que no está en `sources/MANIFEST.json`: entra como `municipality_population` ya
   resuelta y el módulo no la recalcula ni la completa.

3. **El incremento del art. 11.3 es por hijo y se suma a la cuantía que corresponda, 200 o 400
   euros.** «La cuantía correspondiente de la deducción se incrementará en 200 euros por cada hijo o,
   en su caso, por cada menor»: con dos gemelos la cuantía por hijo es de 400 euros y de 600 en un
   municipio con problemas de despoblación. Se modela como excepción encadenada del importe unitario
   del art. 11.1 y no como condición negativa (`AGENTS.md` §1.2), y el incremento se aplica una sola
   vez por hijo, no una vez por parto múltiple.

4. **El reparto de los arts. 11.4 y 12.4 es por partes iguales y `taxpayers_sharing_deduction` es una
   precondición (entero ≥ 1).** La división se blinda con `Integer.max of (…, 1)`, igual que en
   `Madrid_birth_and_adoption_deductions` y `Galicia_birth_deduction`, para que un valor fuera de
   contrato no divida por cero (clase `zero_divisor` del ticket); el módulo no inventa un resultado
   para el cero. Con dos contribuyentes con derecho cada uno deduce la mitad; con uno, el importe
   entero.

5. **Redondeo único (ADR 003 §3.c.1 y §3.d.1, `AGENTS.md` §5.4).** El número de hijos, el importe
   unitario y la parte de cada contribuyente se componen en `decimal`, y el único producto sobre
   `money` convierte a céntimos una sola vez. Con 400 euros entre tres contribuyentes la deducción es
   de 133,33 euros y no de 133,34, que es lo que daría repartir un importe ya redondeado; dividir y
   después multiplicar en `money` redondearía dos veces. Los importes de 200, 400 y 600 euros son
   cuantías legales en `money`.

6. **El límite de renta del art. 12.2 se mide sobre la suma de las dos bases imponibles.** «No sea
   superior a 80.000 euros, en caso de tributación individual, o a 100.000 euros, en caso de
   tributación conjunta»: «no sea superior» es `<=` (ADR 003 §1.1), de modo que 80.000,00 euros
   exactos dan derecho y 80.000,01 no. La modalidad llega en `filing_mode` y el precepto fija un
   umbral distinto para cada una, así que no se extrapola a este artículo el par de otra comunidad ni
   se aplica un único tope por declaración cuando la ley dice dos.

7. **Sin derecho, importe cero: regla base y excepción positiva.** Las dos deducciones se modelan como
   las de `Andalucia_housing_deductions`: una regla base de importe cero —el supuesto en que no se
   cumplen los requisitos— y la concesión como excepción de la anterior, bajo una condición positiva.
   Así el límite de renta del art. 12.2 y el recorte del contador del art. 11.6 se expresan sin
   ningún `not` (`AGENTS.md` §1.2 y `docs/CATALA_1X_SPEC.md` §3.3), y ninguna deducción en cuota
   puede resultar negativa (ADR 003 §4.1).

8. **La incompatibilidad del art. 11.5 se declara fuera del módulo.** La deducción por nacimiento,
   adopción o acogimiento es incompatible con la del art. 12 y con la de familia numerosa del art.
   14: cada *scope* calcula la suya y el llamador entrega `$0` en las que no aplique (ADR 004 §2).
   Los dos *scope* del módulo no se excluyen entre sí; el art. 12 no contiene cláusula de
   incompatibilidad recíproca y la elección, cuando el contribuyente adopta internacionalmente, es
   suya.

## Artículo 8. Consideración de municipios con problemas de despoblación.

1\. A los efectos de esta Ley, tendrán la consideración de municipios con problemas de despoblación aquellos cuya cifra de población sea de menos de 3.000 habitantes.

2\. El concepto de cifra de población a que se refiere el apartado anterior es el fijado en el artículo 10.4 b) de la Ley 6/2010, de 11 de junio, reguladora de la participación de las entidades locales en los tributos de la Comunidad Autónoma de Andalucía, o norma que la sustituya.

El art. 8 fija el único concepto que el art. 11.2 necesita: un municipio con problemas de
despoblación es el de menos de 3.000 habitantes, y la cifra de población es la del padrón que fija la
Ley 6/2010, que no está en `sources/` y llega como entrada del llamador.

## Artículo 11. Deducción por nacimiento, adopción de hijos o acogimiento familiar de menores.

1\. Los contribuyentes tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 200 euros por cada hijo nacido, adoptado o por cada menor en régimen de acogimiento familiar simple, permanente o preadoptivo, administrativo o judicial, en el periodo impositivo en el que se produzca el nacimiento, la adopción o el acogimiento.

2\. No obstante, el importe de la deducción será de 400 euros si el contribuyente reside en un municipio con problemas de despoblación.

3\. En el caso de partos, adopciones o acogimientos múltiples, la cuantía correspondiente de la deducción se incrementará en 200 euros por cada hijo o, en su caso, por cada menor.

4\. Cuando sean dos los contribuyentes que tengan derecho a la aplicación de la deducción, su importe se distribuirá por partes iguales.

5\. Esta deducción es incompatible con la aplicación de la deducción autonómica por adopción de hijos en el ámbito internacional regulada en el artículo 12 y con la aplicación de la deducción para familia numerosa del artículo 14.

6\. En caso de acogimiento familiar, únicamente podrá aplicar la deducción el contribuyente que no haya recibido ayudas de la Administración de la Comunidad Autónoma de Andalucía vinculadas con el acogimiento. Asimismo, será necesario que el menor conviva con el contribuyente al menos 90 días durante el período impositivo en el que se produzca el acogimiento.

No dará lugar a esta deducción el supuesto de acogimiento familiar preadoptivo cuando se haya producido la adopción del menor durante el periodo impositivo, sin perjuicio de la aplicación, en su caso, de la deducción por adopción.

El apartado 1 fija la cuantía por hijo o menor —200 euros— y el período en que se practica; el
apartado 2 la eleva a 400 euros en los municipios con problemas de despoblación del art. 8; el
apartado 3 suma 200 euros por hijo en los supuestos múltiples; el apartado 4 reparte el importe por
partes iguales entre los dos contribuyentes con derecho; el apartado 5 declara la incompatibilidad con
los arts. 12 y 14; y el apartado 6 deja fuera tres supuestos de acogimiento. La numeración es la del
cuerpo consolidado, que ya aplica la supresión y la renumeración de la disposición final 9.2 de la Ley
8/2025 (ADR 005 §2): el reparto por partes iguales es el apartado 4 y la incompatibilidad el 5.

```catala
scope AndaluciaBirthAdoptionOrFosterDeduction:
  # Art. 11.1: 200 euros por cada hijo nacido, adoptado o por cada menor en régimen de acogimiento
  # familiar simple, permanente o preadoptivo, administrativo o judicial.
  label amount_per_child_art_11_1
  definition amount_per_child equals $200.00

  # Art. 11.2, que empieza con «No obstante»: el importe de la deducción es de 400 euros si el
  # contribuyente reside en un municipio con problemas de despoblación, y el art. 8.1 los define como
  # los de cifra de población «de menos de 3.000 habitantes», que es `<` (ADR 003 §1.1): 3.000
  # habitantes exactos se quedan en los 200 euros. Es una excepción de la regla del art. 11.1 y no una
  # condición negativa (AGENTS.md §1.2).
  label depopulation_amount_per_child_art_11_2
  exception amount_per_child_art_11_1
  definition amount_per_child
  under condition municipality_population < 3000
  consequence equals $400.00

  # Art. 11.3: en los partos, adopciones o acogimientos múltiples «la cuantía correspondiente de la
  # deducción se incrementará en 200 euros por cada hijo o, en su caso, por cada menor». La cuantía
  # que se incrementa es la del apartado 2 cuando concurre la despoblación y la del apartado 1 en el
  # resto de los casos, de modo que la cuantía por hijo pasa a 600 o a 400 euros. Se encadena como
  # excepción de la anterior —las dos pueden concurrir y hermanarlas lanzaría `Conflict` (ADR 003
  # §4.3)— y el incremento se aplica una sola vez por hijo.
  label multiple_birth_increase_art_11_3
  exception depopulation_amount_per_child_art_11_2
  definition amount_per_child
  under condition multiple_birth_adoption_or_foster_placement
  consequence equals
    (if municipality_population < 3000 then $400.00 else $200.00) + $200.00

  # Art. 11.4: «Cuando sean dos los contribuyentes que tengan derecho a la aplicación de la
  # deducción, su importe se distribuirá por partes iguales». La parte de cada uno se compone en
  # `decimal` para no redondear dos veces. El número de contribuyentes con derecho es una
  # precondición (entero >= 1) y se acota a 1 para que un valor fuera de contrato no divida por cero
  # (ADR 003 §4.4 y clase `zero_divisor` del ticket).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 11.1 a 11.4: la deducción es la cuantía por hijo multiplicada por el número de hijos o
  # menores con derecho y por la parte de cada contribuyente. Los tres factores se componen en
  # `decimal` y el único producto sobre `money` redondea una sola vez al céntimo (ADR 003 §3.c.1 y
  # §3.d.1). El contador de hijos se acota en 0 porque es una precondición (entero >= 0) y el importe
  # de una deducción en cuota nunca es negativo (ADR 003 §4.1).
  label birth_adoption_or_foster_deduction_art_11_1
  definition birth_adoption_or_foster_deduction equals
    Money.max of $0,
      (amount_per_child
       * (decimal of (Integer.max of (qualifying_births_adoptions_or_foster_placements, 0))
          * sharing_share))
```

## Artículo 12. Deducción autonómica por adopción de hijos en el ámbito internacional.

1\. En los supuestos de adopción internacional, los contribuyentes tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 600 euros por cada hijo adoptado en el período impositivo en el que se haya inscrito la adopción en el Registro Civil.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros, en caso de tributación individual, o a 100.000 euros, en caso de tributación conjunta.

3\. Se entenderá que la adopción tiene carácter internacional cuando así resulte de las normas y convenios aplicables a esta materia.

4\. Cuando sean dos los contribuyentes que tengan derecho a la aplicación de la deducción prevista en este artículo, su importe se distribuirá por partes iguales.

El apartado 1 fija la cuantía —600 euros por cada hijo adoptado en el ámbito internacional, en el
período en que se inscribe la adopción en el Registro Civil—; el apartado 2 somete el derecho a que la
suma de las bases imponibles general y del ahorro no supere 80.000 euros en tributación individual ni
100.000 en conjunta; el apartado 3 remite a las normas y convenios aplicables para calificar la
adopción como internacional, calificación que no está en `sources/` y que el llamador aporta resuelta
al contar los hijos; y el apartado 4 reparte el importe por partes iguales entre los dos
contribuyentes con derecho.

```catala
scope AndaluciaInternationalAdoptionDeduction:
  # Art. 12.2: «cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000
  # euros, en caso de tributación individual, o a 100.000 euros, en caso de tributación conjunta».
  # «No sea superior» es `<=` (ADR 003 §1.1): 80.000,00 euros exactos en individual y 100.000,00 en
  # conjunta dan derecho. Una base general negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF,
  # ADR 003 §4.1): el límite se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $80,000.00
    else (general_tax_base + savings_tax_base) <= $100,000.00

  # Art. 12.4: «Cuando sean dos los contribuyentes que tengan derecho a la aplicación de la deducción
  # prevista en este artículo, su importe se distribuirá por partes iguales». Misma composición en
  # `decimal` y misma precondición (entero >= 1) que en el art. 11.4.
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 12.2: sin bases imponibles dentro del límite no hay derecho a la deducción.
  label no_right_to_international_adoption_deduction_art_12
  definition international_adoption_deduction equals $0

  # Art. 12.1 y 12.4: 600 euros por cada hijo adoptado en el ámbito internacional, repartidos por
  # partes iguales. El número de hijos se acota en 0 (precondición entero >= 0) y el producto sobre
  # `money` es único, con la parte de cada contribuyente ya compuesta en `decimal` (ADR 003 §3.c.1).
  label international_adoption_deduction_art_12_1
  exception no_right_to_international_adoption_deduction_art_12
  definition international_adoption_deduction
  under condition income_limit_met
  consequence equals
    Money.max of $0,
      ($600.00
       * (decimal of (Integer.max of (internationally_adopted_children_count, 0))
          * sharing_share))
```
