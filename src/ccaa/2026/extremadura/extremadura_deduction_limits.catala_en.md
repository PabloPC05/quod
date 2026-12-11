> Module Extremadura_deduction_limits
> Using Fiscal_types

# W2-EX-15 — Límites de renta de las deducciones autonómicas y aplicación de las deducciones

Los tres artículos que cierran el bloque de deducciones de la cuota íntegra autonómica de
Extremadura: el art. 12, que declara una incompatibilidad entre deducciones y fija el suelo de la
parte autonómica de la cuota líquida; el art. 12 bis, que levanta los límites de renta de nueve
deducciones para los contribuyentes con residencia habitual en municipios y entidades locales
menores de población inferior a 3.000 habitantes que sean, además, familia numerosa o ascendientes
separados legalmente, o sin vínculo matrimonial, con dos hijos; y el art. 13, que define los
conceptos que las deducciones emplean y exige justificación documental.

El *scope* de este ticket publica el límite de renta que aplican las deducciones de los arts. 3.1,
3 bis.2, 5.1.b), 6.1.f), 7.1, 8.1.d), 9.1.f), 10, 11 ter.2, 11 quater.1.d) y 11 nonies.3 —30.000
euros en tributación individual y 55.000 euros en tributación conjunta, sin tramo intermedio por
tamaño del municipio—, la condición del art. 12 bis y si el contribuyente cumple el límite que le
corresponde. El suelo de la parte autonómica de la cuota líquida del art. 12.2 lo aplica el *scope*
de cierre (W2-EX-16) y la incompatibilidad del art. 12.1 la declara el fragmento del Planner en
`incompatibilities`, con `chooser: "contribuyente"`.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, `BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`): líneas 693 a 703 para el art. 12, 705 a 721 para el
art. 12 bis y 723 a 748 para el art. 13. Las nueve notas `<small>` de consolidación del BOE que caen
dentro de esos bloques se copian sin el `>` inicial con que las marca `sources/`, porque el
intérprete de Catala 1.3.2 lee cualquier `>` inicial como directiva de módulo; su contenido no se
altera.

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **Los dos límites son los del texto fijado, sin tramo intermedio por municipio (duda D-1 del
   fragmento).** Los 30.000 euros en tributación individual y los 55.000 en conjunta son la
   redacción vigente en 2026: los nueve apartados que los fijan se modificaron por las
   disposiciones finales 2.2 y 2.4 a 2.11 de la Ley 2/2026, de 3 de agosto, con efectos desde el
   1 de enero de 2026. El Manual práctico de Renta 2025 publica 19.000 y 24.000 euros con carácter
   general y 28.000 y 45.000 para los residentes en municipios de menos de 3.000 habitantes, pero
   describe la redacción anterior a esa ley. El art. 12 bis tampoco añade un tramo por municipio:
   lo que hace es suprimir el límite entero, y por eso el *scope* publica el límite legal y la
   exclusión como dos salidas distintas.
2. **«No podrá ser superior a» es `<=` (ADR 003 §1.1).** El importe exacto del umbral cumple el
   límite y es el céntimo siguiente el que lo incumple, tanto en la modalidad individual como en la
   conjunta. La comparación es `money` con `money` y es exacta (ADR 003 §3.b).
3. **La suma es la de la base imponible general y la del ahorro, en `money`.** El *scope* suma dos
   importes con céntimos ya exactos y compara; no hay producto ni división, de modo que aquí no se
   plantea ningún redondeo (§3.d del ADR 003 y `rounding_notes` del ticket). El llamador entrega las
   dos bases tal como las publica la Oleada 1 (W1-13) y la comparación se hace sobre la suma, nunca
   sobre una sola de ellas.
4. **La exclusión del art. 12 bis entra con sus dos requisitos copulativos.** No hay límite de renta
   cuando el contribuyente reside habitualmente en un municipio o entidad local menor con población
   **inferior** a 3.000 habitantes —`< 3000`, porque «inferior a» excluye el valor exacto (ADR 003
   §1.1): 3.000 habitantes no da derecho a la exclusión— **y además** concurre una de las dos letras
   del precepto, que son alternativas entre sí: formar parte de una familia con consideración legal
   de numerosa (letra a) o ser ascendiente separado legalmente, o sin vínculo matrimonial, con dos
   hijos sin derecho a anualidades por alimentos y con derecho a la totalidad del mínimo por
   descendientes del art. 58 LIRPF (letra b). Los cuatro hechos son del llamador y entran ya
   resueltos: la población de derecho del municipio, el título de familia numerosa y la condición
   del ascendiente (ADR 003 §4.2).
5. **La exclusión deja el límite sin efecto, no lo sustituye por otro importe.** Cuando el art.
   12 bis concurre, el límite se cumple con independencia de la suma de las bases: por eso
   `income_limit_met` es verdadero y `applicable_income_limit` sigue publicando el importe legal que
   el precepto deja inaplicado. La lista de deducciones del art. 12 bis nombra los arts. 3, 5, 6,
   7, 8, 9, 10, 11 ter y 11 quater, y no el art. 3 bis ni el art. 11 nonies, que se añadieron por la
   misma Ley 2/2026 (duda D-14 del fragmento); el *scope* publica `article_12_bis_applies` por
   separado para que la deducción que no está en esa lista compare su límite sin la exclusión.
6. **El signo de las bases se conserva (ADR 003 §4.1).** Este *scope* no recorta ninguna base a
   cero: una base imponible negativa —arts. 48.a y 50.3 LIRPF— entra en la suma con su signo y, al
   quedar por debajo del límite, lo cumple. El importe del límite aplicable es siempre positivo
   porque lo fija la ley y no depende de las bases. Una población negativa es un dato fuera de
   contrato del llamador (ADR 003 §4.4) y el *scope* tampoco lo corrige: el contrato pide la
   población de derecho del municipio, que no puede ser negativa.
7. **El art. 12.1 y el art. 12.2 no se modelan aquí.** El art. 12.1 declara incompatible la
   aplicación de las deducciones de los arts. 8 y 11 quater con la del art. 11 bis: el fragmento lo
   publica en `incompatibilities` con `chooser: "contribuyente"`, de modo que los dos *scope*
   calculan, el llamador entrega `$0` en la que no aplique y el modelo no lleva condiciones
   negativas para silenciar el conflicto (AGENTS.md §1.2 y ADR 004 §2). El art. 12.2 —«la parte
   autonómica de la cuota líquida no podrá ser negativa» y, si la suma de las deducciones supera esa
   parte, «ésa última será igual a cero»— es el suelo que aplica el *scope* de cierre (W2-EX-16), y
   la razón por la que cada deducción se acota además en `$0` (ADR 003 §4.1).
8. **El art. 13 no crea magnitudes: define hechos del llamador.** El concepto de familia numerosa
   (Ley 40/2003), el grado de discapacidad o la incapacitación reconocidos por el órgano competente,
   el mínimo por descendiente, la vivienda habitual, la vivienda de nueva construcción, la primera
   vivienda, la vivienda protegida (Ley 11/2019) y el valor de la vivienda entran como hechos
   acreditados y el módulo no reconstruye ninguno. La justificación documental del art. 13.2 es un
   requisito de procedimiento y no una magnitud modelable.

## Texto literal

###### Artículo 12. Incompatibilidades e importe máximo de las deducciones.

1\. La aplicación de las deducciones previstas en los artículos 8 y 11 quater anteriores no podrá simultanearse con la regulada en el artículo 11 bis de esta Ley.

2\. Una vez aplicadas las deducciones recogidas en los artículos anteriores y las establecidas por la normativa del Estado que procedan, la parte autonómica de la cuota líquida no podrá ser negativa.

Si la suma de las deducciones arrojara una cantidad superior a la parte autonómica de la cuota líquida, ésa última será igual a cero.

<small>Se modifica por el art. 45.4 de la Ley 5/2022, de 25 de noviembre. [Ref. BOE-A-2022-21019#a4-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21019)</small>

<small>Este artículo será de aplicación a los hechos imponibles que se devengen a partir del 1 de enero de 2022, según establece la disposición final 4.2 de la citada Ley.</small>

###### Artículo 12 bis. Exclusión de los límites de renta para contribuyentes residentes en municipios y entidades locales menores de Extremadura con población inferior a 3.000 habitantes a efectos de la aplicación de determinadas deducciones autonómicas.

Para la aplicación de las deducciones autonómicas establecidas en los artículos 3, 5, 6, 7, 8, 9, 10, 11.ter y 11.quater de esta ley, no existirá ningún límite en las bases imponibles general y del ahorro siempre que se trate de contribuyentes con residencia habitual en municipios y entidades locales menores con una población inferior a 3.000 habitantes y además:

a) formen parte de una familia que tenga la consideración legal de numerosa, o

b) sean ascendientes separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a percibir anualidades por alimentos y por los que tenga derecho a la totalidad del mínimo por descendientes, previsto en el artículo 58 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

<small>Se modifica por la disposición final 2.15 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se modifica por la disposición final 1.3 de la Ley 1/2024, de 5 de febrero. [Ref. BOE-A-2024-3213](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-3213)</small>

<small>Se añade por la disposición final 2.3 de la Ley 3/2022, de 17 de marzo. [Ref. BOE-A-2022-5853#df-2](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-5853)</small>

<small>Este artículo será de aplicación a los hechos imponibles que se devengen a partir del 1 de enero de 2022, según establece la disposición final 5 de la citada Ley.</small>

###### Artículo 13. Aplicación de las deducciones.

1\. A los efectos de la aplicación de esta ley:

a) El concepto de familia numerosa es el establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas.

b) El grado de discapacidad o la incapacitación serán reconocidas o declaradas por el órgano administrativo o judicial competente, de acuerdo con la normativa aplicable.

c) El mínimo por descendiente es el regulado en la normativa del Impuesto sobre la Renta de las Personas Físicas.

d) Se considera vivienda habitual aquella que se ajusta a la definición y a los requisitos establecidos en la normativa del Impuesto sobre la Renta de las Personas Físicas.

e) Se considera vivienda de nueva construcción aquella cuya adquisición represente su primera transmisión con posterioridad a la declaración de obra nueva, siempre que no hayan transcurrido tres años desde ésta. Asimismo se considera vivienda de nueva construcción cuando el contribuyente satisfaga directamente los gastos derivados de la ejecución de las obras.

f) Se considera que el contribuyente adquiere una primera vivienda cuando no dispusiera, ni hubiera dispuesto, de ningún derecho de plena propiedad igual o superior al 50 % sobre otra vivienda.

g) El concepto de vivienda protegida será el establecido en la Ley 11/2019, de 11 de abril, de promoción y acceso a la vivienda de Extremadura.

h) El valor de la vivienda se determinará con arreglo a las reglas establecidas en la Ley del Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados.

2\. La aplicación de las deducciones reguladas en los artículos anteriores requerirá justificación documental adecuada.

<small>Se añaden las letras g) y h) al apartado 1 por la disposición final 2.16 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-15`, huella `c8978d45c78c83acc0a4572239179f0a96743f1e3efe4744b0b155219af1516a`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope ExtremaduraDeductionsIncomeLimit:
  # Arts. 3.1, 3 bis.2, 5.1.b), 6.1.f), 7.1, 8.1.d), 9.1.f), 10, 11 ter.2, 11 quater.1.d) y
  # 11 nonies.3: suma de las bases imponibles general y del ahorro del contribuyente.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12 bis: no existirá ningún límite en las bases imponibles para los contribuyentes con
  # residencia habitual en municipios y entidades locales menores con población inferior a 3.000
  # habitantes que formen parte de una familia numerosa o sean ascendientes separados legalmente,
  # o sin vínculo matrimonial, con dos hijos.
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  # 30.000 euros en tributación individual y 55.000 euros en tributación conjunta.
  output applicable_income_limit content money
  output article_12_bis_applies content boolean
  output income_limit_met content boolean
```

## Límite de renta aplicable y exclusión del art. 12 bis

El *scope* publica tres cosas que el resto de la capa autonómica consume por separado: el importe
del límite legal de la modalidad de tributación, la condición del art. 12 bis y el resultado de
comparar la suma de las bases con el límite ya corregido por esa condición.

```catala
scope ExtremaduraDeductionsIncomeLimit:
  # Art. 12 bis: la exclusión del límite de renta exige residencia habitual en un municipio o
  # entidad local menor con población inferior a 3.000 habitantes —«inferior a» es `<`, de modo que
  # 3.000 habitantes exactos no dan derecho (nota 4 y ADR 003 §1.1)— y, además, una de las dos
  # letras del precepto: familia con consideración legal de numerosa (letra a) o ascendiente
  # separado legalmente, o sin vínculo matrimonial, con dos hijos sin derecho a anualidades por
  # alimentos y con la totalidad del mínimo por descendientes del art. 58 LIRPF (letra b). Las dos
  # letras son alternativas y los tres hechos entran ya resueltos por el llamador (nota 4 y
  # ADR 003 §4.2); una población negativa es un dato fuera de contrato y el módulo no lo corrige
  # (nota 6).
  definition article_12_bis_applies equals
    (municipality_population < 3000)
      and (large_family_title or single_parent_with_two_children)

  # Arts. 3.1, 3 bis.2, 5.1.b), 6.1.f), 7.1, 8.1.d), 9.1.f), 10, 11 ter.2, 11 quater.1.d) y
  # 11 nonies.3: «30.000 euros en caso de tributación individual o … 55.000 euros en caso de
  # tributación conjunta», sin tramo intermedio por tamaño del municipio (nota 1 y duda D-1 del
  # fragmento). Es un importe legal que depende solo de la modalidad de tributación, así que el
  # art. 12 bis no lo sustituye: lo deja sin efecto cuando concurre (nota 5).
  definition applicable_income_limit equals
    if filing_mode = Joint then $55,000.00 else $30,000.00

  # Arts. 3.1 y concordantes: «no podrá ser superior a» es `<=` (nota 2 y ADR 003 §1.1), de modo
  # que el importe exacto del umbral cumple el límite y el céntimo siguiente lo incumple. La suma de
  # las dos bases se hace en `money`, sobre céntimos ya exactos y sin producto ni división, así que
  # no hay redondeo que aplicar (nota 3 y ADR 003 §3.b); el signo de una base negativa se conserva
  # (nota 6 y ADR 003 §4.1). El art. 12 bis deja la condición sin efecto cuando concurre (nota 5).
  definition income_limit_met equals
    article_12_bis_applies
      or ((general_tax_base + savings_tax_base) <= applicable_income_limit)
```
