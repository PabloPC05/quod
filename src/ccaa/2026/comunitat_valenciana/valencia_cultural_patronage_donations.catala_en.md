> Module Valencia_cultural_patronage_donations
> Using Fiscal_types

# W2-CV-14 — Donaciones al fomento del valenciano y al mecenazgo cultural, científico o deportivo, y tope del 30 % de la base liquidable (art. 4.Uno.r, 4.Uno.s, 4.Dos)

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(Ley 13/1997, de 23 de diciembre, del tramo autonómico del Impuesto sobre la Renta de las Personas
Físicas y restantes tributos cedidos de la Comunitat Valenciana; `BOE-A-1998-8202`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, fijado en `sources/MANIFEST.json`). Es la redacción
vigente en el ejercicio 2026. La redacción con efectos 1 de enero de 2027 que el mismo fichero lleva
en una nota «Téngase en cuenta» no se transcribe ni se usa: en esta comunidad la escala y las notas
de 2027 entraron en el mismo commit y no hay instantánea `pre2027` posible (`sources/README.md`,
«Comunitat Valenciana»; `AGENTS.md` §5.10). Las notas `<small>` de consolidación del BOE se omiten
porque no forman parte del texto articulado.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-14`; artículos Valencia 4.Uno.r,
Valencia 4.Uno.s y Valencia 4.Dos; huella
`52380d8a5374df8830b9745fee9124b01d4670e363dc2f044e5a90b00c4bb6ea`) y se reproducen aquí sin
cambios. El módulo calcula las dos deducciones del bloque de mecenazgo —el 20 % y el 25 % de la
letra r) y el 25 % (o el 20 % de los primeros 250 euros) de la letra s)— y publica, una sola vez, el
tope del 30 por cien de la base liquidable que el apartado Dos impone a las dos.

Decisiones de modelado:

1. **La base de cada deducción es el menor de los importes legales, comparado en `money`.** En la
   letra r) la base es la donación dineraria, sin más, y el único tope que la recorta es el del
   apartado Dos. En la letra s) la base es el valor de la donación o del comodato que el llamador
   entrega ya valorado con las reglas del número 2 —importe dinerario, valor contable, el 4 por
   ciento del valor catastral, los dividendos o intereses, el interés legal del dinero o la
   valoración de la Junta de Valoración de Bienes del Patrimonio Cultural Valenciano—, con el
   «límite máximo» del valor normal de mercado del número 3 y, encima, el tope del apartado Dos.
   `Money.min` sobre importes ya en `money` no redondea nada (ADR 003 §3.b).

2. **El umbral de 250 euros pertenece al tramo inferior.** «El 20 por ciento para los primeros 250
   euros y el 25 por ciento para el resto» es una escala de dos tramos contiguos y el límite es del
   tramo de abajo (ADR 003 §1.2): a los 250,00 euros exactos el tramo del 20 por cien se agota y el
   del 25 por cien vale cero, de modo que no hay céntimo sin tipo ni solape entre los dos.

3. **Los dos tramos se suman en `decimal` y se convierten a `money` una sola vez.** Ni el 20 por
   cien ni el 25 por cien se redondean por separado: la suma de las dos fracciones de céntimo
   arrastra exacta hasta la conversión final (ADR 003 §3.c.1 y §3.d.1), que es lo que hace que el
   importe no dependa de dónde cae la frontera de los 250 euros.

4. **La letra s) rebaja al 20 por cien los primeros 250 euros solo si el contribuyente se aplica la
   deducción estatal.** El párrafo segundo del número 1 no crea una incompatibilidad ni una
   deducción adicional: cambia el tipo aplicable al primer tramo «en el caso de que el contribuyente
   se aplique la deducción prevista en la letra a) del apartado 3 del artículo 68 de la Ley
   35/2006». Sin esa deducción el 25 por cien alcanza a todo el valor y con ella los primeros 250
   euros van al 20 por cien y el resto al 25. El hecho es del llamador
   (`state_article_68_3_a_deduction_applied`) y el módulo no lo reconstruye ni lo comprueba (ADR 003
   §4.2).

5. **El tope del apartado Dos se resta de la base, no de la deducción ya calculada.** «La base de
   las deducciones ... no podrá superar el 30 por cien de la base liquidable del contribuyente»
   limita la base, de modo que el 20 por cien y el 25 por cien se aplican sobre el importe ya
   topado; recortar el resultado daría un tipo efectivo distinto del que la ley fija.

6. **El 30 por cien se compone en `decimal` y se convierte a `money` una sola vez.** «La base
   liquidable del contribuyente» es la suma de la base liquidable general y de la del ahorro de los
   arts. 50 y 51 LIRPF, que llega de `TaxableBases` (`W1-14`). Se suma en `money` —la suma de dos
   importes es exacta al céntimo—, se pasa a `decimal`, se multiplica por el 30 por cien y se
   convierte al céntimo una única vez, para que la comparación entre la donación y el tope no
   dependa de un céntimo redondeado dos veces (ADR 003 §3.d.1 y `rounding_notes` del ticket).

7. **El tope se acota en `$0` y las bases negativas no se recortan antes de sumar.** Los arts. 48.a
   y 50.3 LIRPF conservan el signo de las bases liquidables, así que una base negativa es un dato
   legalmente posible (clase `negative_money` del ticket); el 30 por cien de una base negativa no
   deja base que limitar, y el tope se acota en `$0` en lugar de devolver un límite negativo que
   obligaría a cada deducción a recortarlo otra vez (ADR 003 §4.1).

8. **Suelo `$0` en cada sumando y en la salida.** El primer tramo, el resto y la deducción de cada
   *scope* se acotan por separado: una donación, un valor o un tope negativos están fuera de
   dominio del llamador y una deducción en cuota es una minoración que nunca resta (ADR 003 §4.1 y
   §4.4). El recorte no toca las entradas, solo los resultados.

9. **Sin `label` ni `exception`.** El texto no declara incompatibilidad entre la letra r) y la letra
   s) —la s) solo dice que sus donaciones son «distintas a las descritas en las letras q) y r)»,
   que es un requisito del objeto de la donación que acredita el llamador— y cada `scope` tiene una
   sola regla de cálculo, así que no hay excepciones que encadenar ni condición negativa que
   silencie un `Conflict` (`AGENTS.md` §1.2).

10. **El módulo no divide.** No hay prorrateo por días, por cotitulares ni por miembros de la unidad
    familiar en estos tres artículos, así que no necesita la guarda `Integer.max of (n, 1)`; los
    ceros que colapsan los dos productos —la donación y el valor— se prueban en `$0` y en `$0.01`.

11. **Lo que el texto remite a un hecho ajeno al importe llega calificado.** La condición de entidad
    beneficiaria de las letras 1) a 5) de la r) y del art. 3 de la Ley 20/2018, la calificación del
    proyecto o actividad como de interés social y la valoración de los bienes y derechos de los
    números 2 y 4 de la s) son hechos que el llamador acredita con la certificación de la entidad
    donataria; el *scope* los recibe resueltos en el importe y no los reconstruye (ADR 003 §4.2).

```catala-metadata
declaration scope ValenciaValencianLanguageDonationsDeduction:
  # Art. 4.Uno.r): «el 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto
  # del importe de las donaciones de importes dinerarios ... en favor de las siguientes
  # entidades» que fomentan el valenciano.
  input donation_amount content money
  input donations_base_limit content money
  internal deductible_donation content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output valencian_language_donations_deduction content money

declaration scope ValenciaCulturalPatronageDonationsDeduction:
  # Art. 4.Uno.s).1: «una deducción del 25 por ciento de las cuantías en que se valoren las
  # donaciones o los préstamos de uso o comodato efectuadas a proyectos o actividades culturales,
  # científicas o deportivas no profesionales declarados o considerados de interés social».
  input donation_or_loan_value content money
  # «No obstante, en el caso de que el contribuyente se aplique la deducción prevista en la letra
  # a) del apartado 3 del artículo 68 de la Ley 35/2006 ... los primeros 250 euros del valor de la
  # donación disfrutarán de una deducción del 20 por ciento».
  input state_article_68_3_a_deduction_applied content boolean
  # Número 3: «El valor determinado de acuerdo con lo dispuesto en el apartado anterior, tendrá
  # como límite máximo el valor normal en el mercado del bien o derecho transmitido».
  input arms_length_market_value content money
  input donations_base_limit content money
  internal deductible_value content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output cultural_patronage_donations_deduction content money

declaration scope ValenciaDonationsBaseLimit:
  # Art. 4.Dos, segundo inciso: «la base de las deducciones a las que se refieren los números 2 y
  # 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por
  # cien de la base liquidable del contribuyente».
  input general_taxable_base content money
  input savings_taxable_base content money
  internal combined_taxable_base content decimal
  output donations_base_limit content money
```

## Artículo 4, apartado Uno, letra r) — donaciones al fomento del valenciano

Los cinco primeros párrafos del bloque que el Planner etiquetó `fomento_valenciano`
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:526-534`) abren la letra r) con el tipo
del 20 por cien y el del 25 por cien y con las entidades beneficiarias:

r) Por donaciones destinadas al fomento del valenciano: el 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto del importe de las donaciones de importes dinerarios efectuadas durante el periodo impositivo en favor de las siguientes entidades:

1\) La Generalitat, los organismos públicos y el sector público instrumental de la Generalitat.

2\) Las entidades locales de la Comunitat Valenciana, sus organismos públicos, fundaciones y consorcios de ellas dependientes.

3\) Las universidades públicas y privadas establecidas en la Comunitat Valenciana.

4\) Los centros superiores de enseñanzas artísticas de la Comunitat Valenciana.

El bloque que el Planner etiquetó `otros_fines_culturales`
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:536-538`) empieza con el punto 5) de la
misma letra r) y su párrafo final, que cierra la enumeración de entidades y afecta el importe
recibido a los presupuestos del ejercicio siguiente; se transcriben aquí, al final de la letra r),
porque es donde el texto los coloca:

5\) Las entidades inscritas el último día del periodo impositivo en el Censo de entidades de fomento del valenciano.

A estos efectos, cuando la persona donataria sea la Generalitat o una de sus entidades públicas, el importe recibido en cada ejercicio quedará afecto, como crédito mínimo, a programas de gasto de los presupuestos del ejercicio inmediatamente posterior que tengan por objeto el fomento de la lengua valenciana.

## Artículo 4, apartado Uno, letra s) — donaciones y comodatos para otros fines culturales, científicos o deportivos no profesionales

El resto del bloque `otros_fines_culturales`
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:540-564`) contiene la letra s) completa:
el tipo, la excepción del 20 por cien para los primeros 250 euros, las reglas de valoración de la
base y el límite del valor normal de mercado.

s) Por donaciones o cesiones de uso o comodatos para otros fines de carácter cultural, científico o deportivo no profesional:

1\) Se establece una deducción del 25 por ciento de las cuantías en que se valoren las donaciones o los préstamos de uso o comodato efectuadas a proyectos o actividades culturales, científicas o deportivas no profesionales declarados o considerados de interés social, distintas a las descritas en las letras q) y r), realizadas a favor de las personas y entidades beneficiarias del artículo 3 de la Ley 20/2018, de 25 de julio, del mecenazgo cultural, científico y deportivo no profesional en la Comunitat Valenciana.

No obstante, en el caso de que el contribuyente se aplique la deducción prevista en la letra a) del apartado 3 del artículo 68 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas, los primeros 250 euros del valor de la donación disfrutarán de una deducción del 20 por ciento.

2\) La base de las deducciones por donaciones realizadas será:

a) En las donaciones dinerarias, su importe.

b) En las donaciones de bienes o derechos, el valor contable que tuviesen en el momento de la transmisión y, en su defecto, el valor determinado conforme a las normas del impuesto sobre el patrimonio.

c) En la constitución de un derecho real de usufructo sobre bienes inmuebles, el importe anual que resulte de aplicar, en cada uno de los períodos impositivos de duración del usufructo, el 4 por ciento del valor catastral, determinándose proporcionalmente al número de días que corresponda en cada período impositivo.

d) En la constitución de un derecho real de usufructo sobre valores, el importe anual de los dividendos o intereses percibidos por la persona usufructuaria en cada uno de los períodos impositivos de duración del usufructo.

e) En la constitución de un derecho real de usufructo sobre bienes y derechos, el importe anual resultante de aplicar el interés legal del dinero de cada ejercicio al valor del usufructo determinado en el momento de su constitución conforme a las normas del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados.

f) En las donaciones de bienes de interés cultural, bienes inventariados no declarados de interés cultural, bienes de relevancia local o de obras de arte de calidad garantizada, la valoración efectuada por la Junta de Valoración de Bienes del Patrimonio Cultural Valenciano. En el caso de los bienes culturales que no formen parte del patrimonio cultural valenciano, la junta valorará, asimismo, la suficiencia de la calidad de la obra.

3\) El valor determinado de acuerdo con lo dispuesto en el apartado anterior, tendrá como límite máximo el valor normal en el mercado del bien o derecho transmitido en el momento de su transmisión.

4\) La base de las deducciones por préstamos de uso o comodato será el importe anual que resulte de aplicar, en cada uno de los periodos impositivos de duración del préstamo, el 4 % a la valoración del bien efectuada por la Junta de Valoración de Bienes del Patrimonio Cultural Valenciano, determinándose proporcionalmente al número de días que corresponda en cada período impositivo.

En el caso de que se trate de préstamos de uso o de comodato de locales para la realización de proyectos o actividades, se aplicará el 4 % por ciento del valor catastral, proporcionalmente al número de días que corresponda de cada período impositivo.

## Artículo 4, apartado Dos — el tope del 30 por cien de la base liquidable

El tope que este módulo publica está en el segundo inciso del apartado Dos
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:772`), que el ticket no fijó en
`source_lines` y que se transcribe aquí con su ruta y su línea porque es el precepto del apartado
que el módulo implementa. El primer inciso, sobre el requisito de patrimonio de las letras j, k, l,
m y o, se transcribe con él para no partir el apartado:

Dos. La aplicación de las deducciones recogidas en las letras j, k, l, m y o del apartado uno precedente requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo impositivo exceda del valor que arrojase su comprobación al comienzo del mismo en, al menos, la cuantía de las inversiones realizadas. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el citado periodo impositivo por los bienes que al final del mismo sigan formando parte del patrimonio del contribuyente. Asimismo, la base de las deducciones a las que se refieren los números 2 y 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por cien de la base liquidable del contribuyente.

## Texto fijado del tercer escalón de las letras ac), ad) y ae) del apartado Uno

El bloque que el Planner etiquetó `tope_30_por_cien`
(`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md:764-766`) no es el tope del apartado
Dos: son los dos incisos con los que el apartado Cinco minora el límite de deducción de las letras
ac), ad) y ae) del apartado Uno entre 54.000 y 60.000 euros (72.000 y 78.000 en tributación
conjunta), cuya implementación es del ticket `W2-CV-03` (`Valencia_deduction_limits`). Se transcribe
aquí porque es el texto que el ticket tiene fijado, y este módulo no lo usa: el 30 por cien de la
base liquidable que sí implementa está en el apartado Dos, transcrito más arriba con su propia cita.

‒ En tributación individual, el resultado de multiplicar el límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 6.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 54.000).

‒ En tributación conjunta, el resultado de multiplicar el límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 6.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 72.000).

```catala
scope ValenciaValencianLanguageDonationsDeduction:
  # Art. 4.Uno.r) y 4.Dos: «el 20 por ciento para los primeros 250 euros y el 25 por ciento para el
  # resto del importe de las donaciones», sobre una base que «no podrá superar el 30 por cien de la
  # base liquidable del contribuyente». La base es la donación topada por el apartado Dos, acotada
  # en `$0` porque una donación o un tope negativos están fuera de dominio del llamador y un 25 por
  # cien de un importe negativo restaría de la cuota (ADR 003 §4.1 y §4.4).
  definition deductible_donation equals
    Money.max of $0, (Money.min of donation_amount, donations_base_limit)

  # Art. 4.Uno.r): «el 20 por ciento para los primeros 250 euros». El umbral pertenece a este tramo
  # (ADR 003 §1.2), el producto se arrastra en `decimal` sin redondear y el suelo `0.0` protege el
  # sumando (ADR 003 §3.d.1 y §4.1).
  definition first_bracket_amount equals
    Decimal.max of 0.0, ((decimal of (Money.min of deductible_donation, $250.00)) * 20%)

  # Art. 4.Uno.r): «el 25 por ciento para el resto del importe», es decir lo que excede de los 250
  # euros, sin que ese resto pueda ser negativo. También en `decimal` (ADR 003 §3.d.1).
  definition remaining_bracket_amount equals
    Decimal.max of 0.0,
      ((decimal of (Money.max of $0, (deductible_donation - $250.00))) * 25%)

  # Art. 4.Uno.r): los dos tipos se suman en `decimal` y se convierten a `money` una sola vez (ADR
  # 003 §3.c.1 y §3.d.1); la salida se acota en `$0` (ADR 003 §4.1).
  definition valencian_language_donations_deduction equals
    Money.max of $0,
      ($1.00 * (first_bracket_amount + remaining_bracket_amount))
```

```catala
scope ValenciaCulturalPatronageDonationsDeduction:
  # Art. 4.Uno.s).2 y .3, y 4.Dos: la base es el valor de la donación o del comodato —que llega ya
  # valorado con las reglas del número 2—, con el «límite máximo» del «valor normal en el mercado
  # del bien o derecho transmitido» (número 3) y el tope del 30 por cien de la base liquidable
  # (apartado Dos). El menor de los tres, en `money` y acotado en `$0` (ADR 003 §3.b, §4.1 y §4.4).
  definition deductible_value equals
    Money.max of $0,
      (Money.min of donation_or_loan_value,
        (Money.min of arms_length_market_value, (donations_base_limit)))

  # Art. 4.Uno.s).1: el primer tramo va al 20 por cien «en el caso de que el contribuyente se
  # aplique la deducción prevista en la letra a) del apartado 3 del artículo 68 de la Ley 35/2006» y
  # al 25 por cien cuando no se la aplique, porque entonces el 25 por cien alcanza a todo el valor.
  # El umbral de los 250 euros pertenece a este tramo (ADR 003 §1.2) y el producto se queda en
  # `decimal` (ADR 003 §3.d.1).
  definition first_bracket_amount equals
    Decimal.max of 0.0, ((decimal of (Money.min of deductible_value, $250.00))
      * (if state_article_68_3_a_deduction_applied then 20% else 25%))

  # Art. 4.Uno.s).1: «el resto» va siempre al 25 por cien, sin que el resto pueda ser negativo, y se
  # arrastra en `decimal` (ADR 003 §3.d.1).
  definition remaining_bracket_amount equals
    Decimal.max of 0.0,
      ((decimal of (Money.max of $0, (deductible_value - $250.00))) * 25%)

  # Art. 4.Uno.s).1: los dos tramos se suman en `decimal` y se convierten a `money` una sola vez
  # (ADR 003 §3.c.1 y §3.d.1); la salida se acota en `$0` (ADR 003 §4.1).
  definition cultural_patronage_donations_deduction equals
    Money.max of $0,
      ($1.00 * (first_bracket_amount + remaining_bracket_amount))
```

```catala
scope ValenciaDonationsBaseLimit:
  # Art. 4.Dos: «la base liquidable del contribuyente» es la suma de la base liquidable general y de
  # la base liquidable del ahorro (arts. 50 y 51 LIRPF). Se suma en `money`, que es exacto al céntimo
  # (ADR 003 §3.b), y se pasa a `decimal` para componer el porcentaje sin redondear dos veces. Las
  # bases pueden ser negativas —los arts. 48.a y 50.3 LIRPF conservan el signo— y aquí no se acotan:
  # el tope de la salida es quien se acota en `$0` (ADR 003 §4.1 y nota 7).
  definition combined_taxable_base equals
    decimal of (general_taxable_base + savings_taxable_base)

  # Art. 4.Dos: «no podrá superar el 30 por cien de la base liquidable del contribuyente». El
  # porcentaje se compone en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1 y §3.d.1).
  # El tope se acota en `$0` porque una base liquidable negativa no deja base que limitar y un límite
  # negativo obligaría a cada deducción de donaciones a recortarlo otra vez (ADR 003 §4.1): es la
  # clase `negative_money` del ticket.
  definition donations_base_limit equals
    Money.max of $0, ($1.00 * (combined_taxable_base * 30%))
```
