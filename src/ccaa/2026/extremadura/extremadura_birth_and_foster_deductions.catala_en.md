> Module Extremadura_birth_and_foster_deductions
> Using Fiscal_types

# W2-EX-03 — Deducciones por parto o adopción múltiple, por nacimiento o adopción de descendientes y por acogimiento de menores

Las tres deducciones de la cuota íntegra autonómica de Extremadura que giran alrededor de los hijos y
de los menores acogidos: la del art. 3 por cada hijo nacido o adoptado en un parto o adopción
múltiple —300 euros por hijo, con el límite de bases imponibles de 30.000 euros en tributación
individual y 55.000 en conjunta—, la del art. 3 bis por cada hijo nacido o adoptado en el período
impositivo —500 euros por el primer hijo, 1.000 por el segundo y 1.200 por el tercero y siguientes,
en el año del nacimiento o adopción y en los dos siguientes, con el mismo límite de bases— y la del
art. 4 por cada menor en régimen de acogimiento familiar —250 euros con convivencia de 183 días o
más y 125 euros si la convivencia es inferior a 183 días y superior a 90—, que no tiene límite de
renta alguno. Las tres prorratean el importe por partes iguales cuando concurren varios
contribuyentes con derecho.

El art. 12 bis de la ley excluye los límites de renta para los contribuyentes con residencia
habitual en municipios y entidades locales menores de población inferior a 3.000 habitantes que
sean, además, familia numerosa o ascendiente separado legalmente o sin vínculo matrimonial con dos
hijos. El precepto nombra expresamente el art. 3 y **no** nombra el art. 3 bis ni el art. 4, así que
la exclusión solo alcanza a la deducción del art. 3.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, `BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`): líneas 163 a 171 para el art. 3, 173 a 191 para el
art. 3 bis, 193 a 199 para el art. 4 y 705 a 721 para el art. 12 bis. Se omiten las seis notas
`<small>` de consolidación del BOE que caen dentro de esos bloques (líneas 169, 171, 189, 191, 713,
715) porque no forman parte del texto articulado, y el intérprete de Catala 1.3.2 lee cualquier `>`
inicial como directiva de módulo.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El art. 3 exige parto o adopción múltiple.** El precepto concede los 300 euros «en el caso de
   parto o adopción múltiple» y los mide «por hijo nacido o adoptado en el período impositivo»: el
   supuesto es el nacimiento múltiple, de modo que un solo hijo nacido en el período no genera
   deducción. `children_count` es el número de hijos de ese parto o adopción —un dato ya acreditado
   por el llamador (ADR 003 §4.4)— y la cuantía por hijo solo existe a partir de dos.
2. **El ordinal del art. 3 bis.1 se cuenta entre todos los hijos del contribuyente** (ADR 007 §3,
   D-12). `birth_or_adoption_ordinals` es la lista de ordinales de los hijos **cuya deducción
   corresponde al ejercicio** —el año del nacimiento o adopción y los dos siguientes—; la ventana
   temporal la controla el llamador y el dos gemelos ocupan los ordinales primero y segundo.
3. **«No sea superior a» es `<=` y «inferior a» es `<` (ADR 003 §1.1).** La suma de la base
   imponible general y la del ahorro se compara en `money` con 30.000,00 euros en tributación
   individual y 55.000,00 en conjunta: el importe exacto del umbral da derecho a la deducción
   (arts. 3.1 y 3 bis.2) y el céntimo siguiente la deja en cero. La población del art. 12 bis se
   compara con `< 3.000` habitantes, porque «población inferior a 3.000 habitantes» excluye el
   valor exacto. Una base negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1):
   el límite se cumple igual y el módulo no la recorta a cero antes de comparar.
4. **La exclusión del art. 12 bis entra con sus dos requisitos copulativos.** No hay límite de renta
   cuando el contribuyente reside en un municipio o entidad local menor de población inferior a
   3.000 habitantes **y además** forma parte de una familia con consideración legal de numerosa
   (letra a) o es ascendiente separado legalmente o sin vínculo matrimonial con dos hijos sin
   derecho a anualidades por alimentos y con derecho a la totalidad del mínimo por descendientes
   (letra b). Los cuatro hechos son del llamador y entran como entradas ya resueltas: la población
   de derecho del municipio, el título de familia numerosa y la condición del ascendiente; el
   módulo no reconstruye ninguno (ADR 003 §4.2).
5. **El reparto del art. 3.2, del art. 3 bis.3 y del art. 4, párrafos segundo y tercero, es por
   partes iguales.** El divisor son los contribuyentes con derecho sobre los mismos hijos o el mismo
   menor, que entra como `taxpayers_sharing_deduction`, blindado con `Integer.max of (n, 1)` para
   que un cero —o un negativo, que es un dato fuera de contrato del llamador— no divida por cero
   (ADR 003 §3.e.2). La fracción resultante se acota en `[0, 1]` por los dos extremos: 1 es el valor
   por defecto y significa que no hay reparto. En el art. 4 el prorrateo solo procede cuando los
   cónyuges o los miembros de la pareja de hecho tributan individualmente, de modo que el llamador
   pasa 1 en tributación conjunta y 2 —o el número de miembros con derecho— en la individual.
6. **El art. 4 mide la convivencia en días y su escala tiene dos suelos.** «183 días o más» es
   `>= 183` (250 euros); «inferior a 183 días y superior a 90 días» es el tramo de 91 a 182 días
   (125 euros); 90 días o menos no da derecho a nada. Los días son un dato ya contado por el
   llamador (ADR 003 §2.3 y nota 5 del ticket): el módulo no reconstruye la duración del
   acogimiento ni su régimen —temporal, permanente, de urgencia o los simples, permanentes y
   preadoptivos subsistentes de la disposición adicional única del Decreto Legislativo 1/2018—.
7. **Un solo redondeo (ADR 003 §3.d).** Cada cuantía legal es exacta en céntimos (ADR 003 §3.b) y
   la cadena —la suma de las cuantías por hijo o por menor y el reparto por partes iguales— se
   compone en `decimal` y se convierte a `money` una sola vez, con `$1.00 *`. No hay dos productos
   ni dos divisiones encadenados sobre `money`: el reparto se aplica siempre después de sumar, para
   que el único truncamiento posible sea el del total y no el de cada sumando.
8. **Suelo en `$0` en cada deducción (ADR 003 §4.1).** Una deducción en cuota es una minoración y
   su importe nunca es negativo: la salida de los tres *scope* se acota con `Money.max of $0, (…)`.
   Cada sumando de los recorridos es una cuantía legal positiva o cero, de modo que el suelo ya se
   cumple en cada uno sin recortar ningún importe del BOE.
9. **Las tres deducciones se calculan por separado y son compatibles.** El art. 3 bis.4 declara la
   deducción del art. 3 bis compatible con la del art. 3, y el art. 4 no establece
   incompatibilidad alguna: cada *scope* publica su importe y las incompatibilidades con
   deducciones de otros tickets se resuelven en el llamador (ADR 003 §4.3).

## Texto literal

###### Artículo 3. Deducción autonómica por parto o adopción múltiple.

1\. En el caso de parto o adopción múltiple, los contribuyentes tendrán derecho a la aplicación de una deducción de 300 euros por hijo nacido o adoptado en el período impositivo, siempre que la suma de la base imponible general y del ahorro no sea superior a 30.000 euros en caso de tributación individual o a 55.000 euros en caso de tributación conjunta.

2\. La deducción corresponderá al contribuyente con quien convivan los hijos y que tenga derecho a aplicar el mínimo por descendiente regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio. Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

###### Artículo 3 bis. Deducción en la cuota íntegra autonómica por nacimiento o adopción de descendientes.

1\. Por cada hijo nacido o adoptado en el período impositivo, los contribuyentes podrán deducir de la cuota íntegra autonómica de dicho año y de los dos siguientes:

a) 500 euros por el primer hijo.

b) 1.000 euros por el segundo hijo.

c) 1.200 euros por el tercero y siguientes.

2\. Para aplicar esta deducción, la suma de las bases imponibles general y del ahorro del contribuyente no podrá ser superior a 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.

3\. La deducción corresponderá al contribuyente con quien convivan los hijos y que tenga derecho a aplicar el mínimo por descendiente regulado en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de No Residentes y sobre el Patrimonio. Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

4\. La aplicación de esta deducción será compatible con la prevista en el artículo 3 de esta Ley.

###### Artículo 4. Deducción autonómica por acogimiento de menores.

Los contribuyentes podrán deducir de la cuota íntegra autonómica la cantidad de 250 euros por cada menor en régimen de acogimiento familiar temporal, permanente o de urgencia, siempre que convivan con el menor 183 días o más durante el período impositivo. Si el tiempo de convivencia durante el período impositivo, incluido el acogimiento familiar que sea de urgencia, fuera inferior a 183 días y superior a 90 días, el importe de la deducción por cada menor acogido será de 125 euros.

En el caso de acogimiento de menores por matrimonio, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos, si optaran por la declaración individual.

Si, de acuerdo con el artículo 8 de la Ley 5/2003, de 20 de marzo, de Parejas de Hecho de la Comunidad Autónoma de Extremadura, el acogimiento de menores se realizara por parejas de hecho, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de sus miembros.

###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-03`, huella `d2d3c8e845b6b66a82efe66e105a90966ba7c8f7ef4cdb53d4435e0c011fcefb`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope ExtremaduraMultipleBirthDeduction:
  # Art. 3.1: 300 euros por cada hijo nacido o adoptado en el período impositivo en un parto o
  # adopción múltiple.
  input children_count content integer
  # Art. 3.1 y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  # Art. 3.2: cuando los hijos que dan derecho a la deducción convivan con más de un
  # contribuyente, el importe se prorratea por partes iguales.
  input taxpayers_sharing_deduction content integer
  internal article_12_bis_applies content boolean
  internal income_limit_met content boolean
  internal amount_per_child content money
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope ExtremaduraBirthOrAdoptionDeduction:
  # Art. 3 bis.1: 500 euros por el primer hijo, 1.000 por el segundo y 1.200 por el tercero y
  # siguientes, en el año del nacimiento o adopción y en los dos siguientes. Un elemento por
  # hijo cuya deducción corresponde al ejercicio, con su ordinal entre los hijos del
  # contribuyente.
  input birth_or_adoption_ordinals content list of integer
  # Art. 3 bis.2: suma de las bases imponibles general y del ahorro (no entra en la exclusión del
  # art. 12 bis, que no lo menciona).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 3 bis.3: reparto por partes iguales cuando los hijos conviven con más de un
  # contribuyente.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal amount_per_child content list of money
  internal total_amount content money
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money

declaration scope ExtremaduraFosterCareDeduction:
  # Art. 4: 250 euros por cada menor en régimen de acogimiento familiar temporal, permanente o de
  # urgencia con convivencia de 183 días o más; 125 euros si la convivencia es inferior a 183
  # días y superior a 90. Un elemento por menor acogido con sus días de convivencia.
  input foster_care_cohabitation_days content list of integer
  # Art. 4, párrafos segundo y tercero: matrimonio o pareja de hecho que tributan
  # individualmente.
  input taxpayers_sharing_deduction content integer
  internal amount_per_minor content list of money
  internal total_amount content money
  internal sharing_share content decimal
  output foster_care_deduction content money
```

## Artículo 3. Parto o adopción múltiple

El art. 3.1 concede 300 euros por hijo nacido o adoptado en un parto o adopción múltiple, con el
límite de bases imponibles del mismo apartado y el reparto del apartado 2. El art. 12 bis levanta ese
límite para los residentes en municipios de población inferior a 3.000 habitantes que cumplan una de
sus dos letras, y su lista de deducciones nombra el art. 3 expresamente.

```catala
scope ExtremaduraMultipleBirthDeduction:
  # Art. 12 bis: la exclusión del límite de renta exige residencia habitual en un municipio o
  # entidad local menor con población inferior a 3.000 habitantes (nota 3: «inferior a» es `<`,
  # ADR 003 §1.1) y, además, una de las dos letras del precepto —familia con consideración legal de
  # numerosa, o ascendiente separado legalmente o sin vínculo matrimonial con dos hijos sin derecho
  # a anualidades por alimentos y con la totalidad del mínimo por descendientes (nota 4)—. La
  # lista de deducciones del art. 12 bis nombra el art. 3 y no el art. 3 bis ni el art. 4.
  definition article_12_bis_applies equals
    (municipality_population < 3000)
      and (large_family_title or single_parent_with_two_children)

  # Arts. 3.1 y 12 bis: «siempre que la suma de la base imponible general y del ahorro no sea
  # superior a 30.000 euros en caso de tributación individual o a 55.000 euros en caso de
  # tributación conjunta» (nota 3: «no sea superior a» es `<=`, ADR 003 §1.1). El art. 12 bis deja
  # la condición del límite sin efecto cuando concurre, sin cambiar la cuantía de la deducción.
  definition income_limit_met equals
    article_12_bis_applies
      or (if filing_mode = Joint
          then (general_tax_base + savings_tax_base) <= $55,000.00
          else (general_tax_base + savings_tax_base) <= $30,000.00)

  # Art. 3.1: «En el caso de parto o adopción múltiple, los contribuyentes tendrán derecho a la
  # aplicación de una deducción de 300 euros por hijo nacido o adoptado en el período impositivo».
  # El supuesto legal es el nacimiento múltiple, así que un solo hijo en el período no genera
  # deducción (nota 1); los 300 euros son la cuantía de cada hijo del parto o adopción.
  definition amount_per_child equals
    if children_count >= 2 then $300.00 else $0.00

  # Arts. 3.2, 3 bis.3 y 4, párrafos segundo y tercero: «el importe de la deducción se prorrateará
  # por partes iguales» entre los contribuyentes con derecho. El divisor se blinda con
  # `Integer.max of (n, 1)` para que un cero —o un negativo, fuera de contrato del llamador— no
  # divida por cero, y la fracción se acota en `[0, 1]` por los dos extremos (nota 5 y ADR 003
  # §3.e.2): 1 significa que no hay reparto.
  definition sharing_share equals
    Decimal.min of 1.0,
      (1.0 / (decimal of Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 3.1 y 12 bis: sin la base imponible dentro del límite —y sin que la exclusión del
  # art. 12 bis la deje sin efecto— no hay deducción. Es la regla base del `scope` y la concesión
  # es su excepción, de modo que el requisito no se escribe como una condición negativa del
  # llamador (AGENTS.md §1.2).
  label multiple_birth_deduction_over_income_limit_art_3_1
  definition multiple_birth_deduction equals $0.00

  # Arts. 3.1, 3.2 y 12 bis: con la base imponible dentro del límite, la deducción es la cuantía
  # legal por hijo multiplicada por el número de hijos del parto o adopción y repartida por partes
  # iguales. La cadena se compone en `decimal` sobre céntimos exactos y se convierte a `money` una
  # sola vez, de modo que hay un único redondeo y el reparto se aplica después de sumar (nota 7 y
  # ADR 003 §3.d). El suelo en `$0` deja escrito que la deducción nunca es negativa (nota 8 y
  # ADR 003 §4.1).
  label multiple_birth_deduction_art_3_1
  exception multiple_birth_deduction_over_income_limit_art_3_1
  definition multiple_birth_deduction
  under condition income_limit_met
  consequence equals
    let amount_in_euros equals
      (decimal of amount_per_child) * (decimal of Integer.max of (children_count, 0))
        * sharing_share
    in Money.max of $0, ($1.00 * amount_in_euros)
```

## Artículo 3 bis. Nacimiento o adopción de descendientes

El art. 3 bis es nuevo del ejercicio 2026 (disposición final 2.3 de la Ley 2/2026, con efectos desde
el 1 de enero de 2026) y escala la deducción por el ordinal del hijo —500, 1.000 y 1.200 euros—, con
el mismo límite de bases imponibles y el mismo reparto por partes iguales que el art. 3. El ordinal
se cuenta entre todos los hijos del contribuyente y lo entrega el llamador (ADR 007 §3).

```catala
scope ExtremaduraBirthOrAdoptionDeduction:
  # Art. 3 bis.2: «la suma de las bases imponibles general y del ahorro del contribuyente no podrá
  # ser superior a 30.000 euros en tributación individual y 55.000 euros en tributación conjunta»
  # (nota 3: `<=`, ADR 003 §1.1). El art. 12 bis no nombra este artículo, así que aquí no hay
  # exclusión del límite.
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $55,000.00
    else (general_tax_base + savings_tax_base) <= $30,000.00

  # Art. 3 bis.1: «500 euros por el primer hijo», «1.000 euros por el segundo hijo» y «1.200 euros
  # por el tercero y siguientes». La cuantía depende del ordinal del hijo entre todos los hijos del
  # contribuyente y no del número de hijos de este ejercicio (nota 2 y ADR 007 §3): el recorrido
  # selecciona el escalón de cada elemento de la lista, donde los tres tramos no pueden concurrir
  # sobre el mismo hijo, y un ordinal fuera de dominio —cero o negativo, que es un dato fuera de
  # contrato del llamador (ADR 003 §4.4)— no aporta sumando (ADR 003 §4.1).
  definition amount_per_child equals
    map each birth_ordinal among birth_or_adoption_ordinals to
      (if birth_ordinal >= 3 then $1,200.00
       else if birth_ordinal = 2 then $1,000.00
       else if birth_ordinal = 1 then $500.00
       else $0.00)

  # Art. 3 bis.1: la deducción del ejercicio es la suma de las cuantías de los hijos cuya
  # deducción corresponde al año, sobre céntimos ya exactos (ADR 003 §3.b). Una lista vacía suma
  # cero, que es también su suelo (ADR 003 §4.1).
  definition total_amount equals Money.sum of amount_per_child

  # Art. 3 bis.3: el reparto del art. 3 bis es el mismo del art. 3.2 —«el importe de la deducción se
  # prorrateará por partes iguales»—, con el divisor blindado con `Integer.max of (n, 1)` y la
  # fracción acotada en `[0, 1]` por los dos extremos (nota 5 y ADR 003 §3.e.2).
  definition sharing_share equals
    Decimal.min of 1.0,
      (1.0 / (decimal of Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 3 bis.2: el límite de bases imponibles es requisito de la deducción. Es la regla base del
  # `scope` y la concesión es su excepción (AGENTS.md §1.2).
  label birth_or_adoption_deduction_over_income_limit_art_3_bis_2
  definition birth_or_adoption_deduction equals $0.00

  # Arts. 3 bis.1, 3 bis.2 y 3 bis.3: con la base imponible dentro del límite, la deducción es la
  # suma de las cuantías del apartado 1 repartida por partes iguales. La cadena se compone en
  # `decimal` y se convierte a `money` una sola vez (nota 7 y ADR 003 §3.d); el suelo en `$0` deja
  # escrito que la deducción nunca es negativa (nota 8 y ADR 003 §4.1).
  label birth_or_adoption_deduction_art_3_bis_1
  exception birth_or_adoption_deduction_over_income_limit_art_3_bis_2
  definition birth_or_adoption_deduction
  under condition income_limit_met
  consequence equals
    let amount_in_euros equals (decimal of total_amount) * sharing_share
    in Money.max of $0, ($1.00 * amount_in_euros)
```

## Artículo 4. Acogimiento de menores

El art. 4 mide la deducción en días de convivencia con cada menor acogido —250 euros con 183 días o
más y 125 euros entre 91 y 182 días—, la reparte por partes iguales cuando los cónyuges o los
miembros de la pareja de hecho tributan individualmente y no tiene límite de renta: ni propio, ni por
el art. 12 bis, cuya lista de deducciones no lo nombra.

```catala
scope ExtremaduraFosterCareDeduction:
  # Art. 4: «la cantidad de 250 euros por cada menor en régimen de acogimiento familiar temporal,
  # permanente o de urgencia, siempre que convivan con el menor 183 días o más durante el período
  # impositivo» y «Si el tiempo de convivencia … fuera inferior a 183 días y superior a 90 días, el
  # importe de la deducción por cada menor acogido será de 125 euros» (nota 6: `>= 183` y
  # `> 90`, ADR 003 §1.1). Con 90 días o menos no hay deducción, y el techo del tramo inferior es
  # el suelo del superior, de modo que los dos tramos no se solapan ni dejan hueco. Los días son un
  # dato ya contado por el llamador y el régimen del acogimiento un hecho acreditado.
  definition amount_per_minor equals
    map each cohabitation_days among foster_care_cohabitation_days to
      (if cohabitation_days >= 183 then $250.00
       else if cohabitation_days > 90 then $125.00
       else $0.00)

  # Art. 4, párrafo primero: la deducción del ejercicio es la suma de las cuantías de todos los
  # menores acogidos, sobre céntimos ya exactos (ADR 003 §3.b). Una lista vacía suma cero, que es
  # también su suelo (ADR 003 §4.1).
  definition total_amount equals Money.sum of amount_per_minor

  # Art. 4, párrafos segundo y tercero: «el importe de la deducción se prorrateará por partes
  # iguales en la declaración de cada uno de ellos, si optaran por la declaración individual» —para
  # el matrimonio— y lo mismo para los miembros de la pareja de hecho. El llamador pasa 1 en
  # tributación conjunta y el número de contribuyentes con derecho en la individual (nota 5); el
  # divisor se blinda con `Integer.max of (n, 1)` y la fracción se acota en `[0, 1]` por los dos
  # extremos (ADR 003 §3.e.2).
  definition sharing_share equals
    Decimal.min of 1.0,
      (1.0 / (decimal of Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4: la deducción es la suma de las cuantías por menor repartida por partes iguales. La
  # cadena se compone en `decimal` y se convierte a `money` una sola vez (nota 7 y ADR 003 §3.d);
  # el suelo en `$0` deja escrito que la deducción nunca es negativa (nota 8 y ADR 003 §4.1).
  definition foster_care_deduction equals
    let amount_in_euros equals (decimal of total_amount) * sharing_share
    in Money.max of $0, ($1.00 * amount_in_euros)
```
