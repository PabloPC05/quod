> Module CastileLaMancha_foster_care_deductions
> Using Fiscal_types

# Ley 8/2013 (Castilla-La Mancha) — Artículos 7 y 8. Deducciones por acogimiento familiar no remunerado de menores y por acogimiento no remunerado de mayores de 65 años o discapacitados

Las dos deducciones de la cuota íntegra autonómica de Castilla-La Mancha que dependen de una
persona acogida: la del art. 7, por cada menor en régimen de acogimiento familiar no remunerado
—500 euros el primer menor y 600 el segundo y sucesivos—, y la del art. 8, de 600 euros por cada
persona mayor de 65 años o con un grado de discapacidad acreditado igual o superior al 33 por
ciento acogida sin contraprestación. Cada `scope` calcula y publica su propio importe; la
aplicación a la cuota líquida autonómica, las incompatibilidades y la suma de la comunidad son del
ticket de cierre (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Los requisitos son derecho a la deducción, no datos del cálculo.** El límite de renta del
   art. 7.5.a) y del art. 8.4.a), y la exigencia de que exista al menos una persona acogida,
   condicionan la deducción entera y no un tramo de su importe: se modelan con una regla general
   de importe `$0` y una `exception` con la conjunción de los requisitos, sin condiciones negativas
   en la regla general (AGENTS.md §1.2 y ADR 003 §4.3). Hay una sola excepción por `scope` porque
   el texto no establece prelación entre los requisitos: se exigen todos a la vez.
2. **Lo que el llamador depura entra como contador.** Los arts. 7.1, 7.2, 7.3 y 8.1 miden la
   convivencia en «más de ciento ochenta y tres días», excluyen del cómputo a los menores
   adoptados en el período (art. 7.3) y exigen que no se hayan recibido ayudas de la Junta
   (arts. 7.5.b y 8.1) y que no haya parentesco de consanguinidad o afinidad hasta el cuarto grado
   (art. 8.2). Son hechos acreditados que la letra no convierte en cálculo, así que llegan como
   contadores ya depurados (ADR 003 §4.2) y el módulo no los reconstruye: `fostered_minors` es el
   número de menores acogidos que superan los 183 días y no fueron adoptados en el período, y
   `fostered_persons_over_65_or_disabled` el de personas que reúnen las condiciones del art. 8.
3. **Un solo redondeo.** La cuantía legal se queda en `money` —es un importe que la ley nombra— y
   la parte del prorrateo del art. 7.4 y del art. 8.3 se arrastra en `decimal`, de modo que sobre
   la cuantía hay un único producto y una única conversión (AGENTS.md §5.4 y ADR 003 §3.d.1). La
   suma del primer menor y de los sucesivos es exacta en euros, así que no introduce redondeo
   intermedio.
4. **La deducción nunca es negativa.** El importe se acota en `$0` (ADR 003 §4.1): un contador
   fuera de contrato o una base desbordada no deben devolver una minoración negativa que la cuota
   líquida tendría que sumar. El divisor del prorrateo se acota a 1 para que un cero fuera de
   dominio no divida por cero (ADR 003 §4.4 y `zero_divisor_fields` del ticket).
5. **«No sea superior» es `<=`.** Los 12.500 euros en tributación individual y los 25.000 en
   conjunta del art. 7.5.a) y del art. 8.4.a) incluyen el valor exacto (ADR 003 §1.1): el límite
   se cumple en el euro exacto y se pierde un céntimo por encima.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-05`, huella
`0efbadf32535f725c63d7a269cfb94d767d5d46bc4d7d8478f94a3940786fc39`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope CastileLaManchaFosterCareDeduction:
  # Art. 7.1: por cada menor en régimen de acogimiento familiar no remunerado temporal,
  # permanente o por delegación de guarda para la convivencia preadoptiva, por acuerdo
  # administrativo o judicial, que conviva con el contribuyente durante más de 183 días del
  # período impositivo: 500 euros el primer menor y 600 euros el segundo y sucesivos.
  input fostered_minors content integer
  # Art. 7.5.a): la suma de la base imponible general y la del ahorro no superior a 12.500 euros
  # en tributación individual o a 25.000 euros en tributación conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 7.4: el importe se prorratea por partes iguales en la declaración de cada cónyuge o
  # miembro de la pareja de hecho si optaran por tributación individual.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal first_minor_amount content money
  internal following_minors_amount content money
  internal sharing_share content decimal
  internal foster_care_amount content money
  output foster_care_deduction content money

declaration scope CastileLaManchaElderlyFosterCareDeduction:
  # Art. 8.1: 600 euros por cada persona mayor de 65 años o con un grado de discapacidad
  # acreditado igual o superior al 33 por ciento que conviva con el contribuyente durante más
  # de 183 días al año en régimen de acogimiento sin contraprestación, cuando por ello no se
  # hayan obtenido ayudas o subvenciones de la Comunidad Autónoma.
  input fostered_persons_over_65_or_disabled content integer
  # Art. 8.4.a): la suma de la base imponible general y la del ahorro no superior a 12.500 euros
  # en tributación individual o a 25.000 euros en tributación conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 8.3: cuando la persona acogida genere el derecho para más de un contribuyente, el
  # importe se prorratea por partes iguales en la declaración de cada uno de ellos si optaran
  # por tributación individual.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal per_person_amount content money
  internal sharing_share content decimal
  internal elderly_foster_care_amount content money
  output elderly_foster_care_deduction content money
```

## Artículo 7. Deducción por acogimiento familiar no remunerado de menores

1\. Los contribuyentes podrán deducirse, por cada menor en régimen de acogimiento familiar no remunerado temporal, permanente o por delegación de guarda para la convivencia preadoptiva, por acuerdo administrativo o judicial, siempre que convivan con el menor durante más de ciento ochenta y tres días del período impositivo, las siguientes cantidades:

a) 500 euros si se trata del primer menor en régimen de acogimiento familiar no remunerado o por delegación de guarda para la convivencia preadoptiva.

b) 600 euros si se trata del segundo menor o sucesivo en régimen de acogimiento familiar no remunerado o por delegación de guarda para la convivencia preadoptiva.

2\. A efectos de determinación del número de orden del menor acogido solamente se computarán aquellos menores que hayan permanecido en dicho régimen durante más de ciento ochenta y tres días del período impositivo. En ningún caso, se computarán los menores que hayan sido adoptados durante dicho período impositivo por el contribuyente.

3\. No dará lugar a esta deducción el supuesto de acogimiento familiar temporal o por delegación de guarda para la convivencia preadoptiva, cuando se produjera la adopción del menor durante el período impositivo, sin perjuicio de la aplicación de la deducción establecida en el artículo 1 de esta ley.

4\. En el supuesto de acogimiento de menores por matrimonios o uniones de hecho, el importe de la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

5\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente no sea superior a 12.500 euros en tributación individual o a 25.000 euros en tributación conjunta.

b) Que se acredite, por la Consejería competente en la materia, la formalización del acogimiento, así como que el contribuyente no ha recibido ayudas de la Administración de la Junta de Comunidades de Castilla-La Mancha vinculadas con el acogimiento.

500 euros por el primer menor acogido y 600 por cada uno de los siguientes, en la parte que
corresponda a cada contribuyente con derecho, si la suma de la base imponible general y la del
ahorro no supera el límite de la modalidad de tributación (notas 1, 3 y 5).

```catala
scope CastileLaManchaFosterCareDeduction:
  # Contrato de la entrada: `fostered_minors` es el número de menores que el llamador entrega ya
  # depurado —con más de 183 días de convivencia en el período (art. 7.1 y 7.2) y no adoptados en
  # él (art. 7.2 y 7.3)—, y `taxpayers_sharing_deduction` es el número de contribuyentes con
  # derecho al prorrateo del art. 7.4 (precondición: >= 1, ADR 003 §4.4).

  # Art. 7.5.a): «no sea superior a 12.500 euros en tributación individual o a 25.000 euros en
  # tributación conjunta». «No sea superior» es `<=` (ADR 003 §1.1): el límite exacto da derecho y
  # un céntimo más lo quita. Una base negativa se conserva con su signo (ADR 003 §4.1) y el
  # requisito se cumple igual.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $12,500.00
    else (general_tax_base + savings_tax_base) <= $25,000.00

  # Art. 7.1.a): «500 euros si se trata del primer menor». Cuantía legal en `money`, no umbral
  # (ADR 003 §3.b).
  definition first_minor_amount equals $500.00

  # Art. 7.1.b): «600 euros si se trata del segundo menor o sucesivo». El contador se acota en 0
  # para que un dato fuera de contrato no reste —el caso sin menores lo resuelve la regla general
  # de importe `$0`— y el producto es exacto en euros, sin redondeo intermedio (ADR 003 §3.d.1).
  definition following_minors_amount equals
    $600.00 * (decimal of (Integer.max of ((fostered_minors - 1), 0)))

  # Art. 7.4: «el importe de la deducción se prorrateará por partes iguales en la declaración de
  # cada uno de ellos si optaran por tributación individual». En tributación conjunta la
  # declaración es una sola y el llamador entrega 1. La fracción se arrastra en `decimal` para no
  # redondear dos veces, y el divisor se acota a 1 para que un cero fuera de contrato no divida por
  # cero (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 7.1 y 7.4: la suma de la cuantía del primer menor y de los sucesivos —exacta en euros—,
  # prorrateada entre los contribuyentes con derecho, con un único producto sobre `money` y el
  # suelo en cero de toda deducción en cuota (ADR 003 §3.d.1 y §4.1).
  definition foster_care_amount equals
    Money.max of $0,
      ((first_minor_amount + following_minors_amount) * sharing_share)

  # Arts. 7.1 y 7.5: sin ningún menor acogido que compute, o con la suma de las bases imponibles
  # por encima del límite de la modalidad de tributación, no hay derecho a la deducción.
  label no_right_to_foster_care_deduction_art_7
  definition foster_care_deduction equals $0

  # Art. 7: 500 euros por el primer menor y 600 por cada uno de los siguientes, prorrateados por
  # partes iguales, cuando concurren el art. 7.1 y el requisito de renta del art. 7.5.a).
  label foster_care_deduction_art_7
  exception no_right_to_foster_care_deduction_art_7
  definition foster_care_deduction
  under condition fostered_minors >= 1 and income_limit_met
  consequence equals foster_care_amount
```

## Artículo 8. Deducción por acogimiento no remunerado de mayores de 65 años o discapacitados

1\. Los contribuyentes podrán deducirse 600 euros por cada persona mayor de 65 años o con un grado de discapacidad acreditado igual o superior al 33 por ciento, que conviva con el contribuyente durante más de ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación, cuando por ello no hayan obtenido ayudas o subvenciones de la Comunidad Autónoma de Castilla-La Mancha.

2\. No se podrá practicar la presente deducción, en el supuesto de acogimiento de mayores de 65 años, cuando el acogido esté ligado al contribuyente por un vínculo de parentesco de consanguinidad o de afinidad hasta el cuarto grado incluido.

3\. Cuando la persona acogida genere el derecho a la deducción para más de un contribuyente simultáneamente, el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

4\. Para la aplicación de la deducción será necesario que se cumplan los siguientes requisitos:

a) Que la suma de la base imponible general y la del ahorro del contribuyente no sea superior a 12.500 euros en tributación individual o a 25.000 euros en tributación conjunta.

600 euros por cada persona acogida que reúna las condiciones del art. 8.1, en la parte que
corresponda a cada contribuyente con derecho, con el mismo límite de renta del art. 8.4.a) (notas
1, 2, 3 y 5).

```catala
scope CastileLaManchaElderlyFosterCareDeduction:
  # Contrato de la entrada: `fostered_persons_over_65_or_disabled` es el número de personas que el
  # llamador entrega ya depurado —mayores de 65 años o con grado de discapacidad acreditado igual o
  # superior al 33 por ciento, convivencia de más de 183 días, acogimiento sin contraprestación y
  # sin ayudas de la Junta (art. 8.1), y sin parentesco de consanguinidad o afinidad hasta el cuarto
  # grado incluido (art. 8.2)—, y `taxpayers_sharing_deduction` es el número de contribuyentes con
  # derecho al prorrateo del art. 8.3 (precondición: >= 1, ADR 003 §4.4).

  # Art. 8.4.a): el mismo límite de renta del art. 7.5.a) —«no sea superior a 12.500 euros en
  # tributación individual o a 25.000 euros en tributación conjunta»—, con `<=` en el valor exacto
  # (ADR 003 §1.1) y el signo de una base negativa conservado (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $12,500.00
    else (general_tax_base + savings_tax_base) <= $25,000.00

  # Art. 8.1: «600 euros por cada persona» mayor de 65 años o con un grado de discapacidad
  # acreditado igual o superior al 33 por ciento. Cuantía legal en `money` (ADR 003 §3.b).
  definition per_person_amount equals $600.00

  # Art. 8.3: «el importe de la misma se prorrateará por partes iguales en la declaración de cada
  # uno de ellos si optaran por tributación individual». Fracción en `decimal`, con el divisor
  # acotado a 1 (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 8.1 y 8.3: 600 euros por persona acogida, prorrateados por partes iguales, en una sola
  # cadena `decimal` con un único producto sobre `money` y el suelo en cero de toda deducción en
  # cuota (ADR 003 §3.d.1 y §4.1).
  definition elderly_foster_care_amount equals
    Money.max of $0,
      (per_person_amount
        * ((decimal of fostered_persons_over_65_or_disabled) * sharing_share))

  # Arts. 8.1 y 8.4.a): sin ninguna persona acogida que compute, o con la suma de las bases
  # imponibles por encima del límite de la modalidad de tributación, no hay derecho a la deducción.
  label no_right_to_elderly_foster_care_deduction_art_8
  definition elderly_foster_care_deduction equals $0

  # Art. 8: 600 euros por cada persona acogida, prorrateados por partes iguales, cuando concurren
  # el art. 8.1 y el requisito de renta del art. 8.4.a).
  label elderly_foster_care_deduction_art_8
  exception no_right_to_elderly_foster_care_deduction_art_8
  definition elderly_foster_care_deduction
  under condition fostered_persons_over_65_or_disabled >= 1 and income_limit_met
  consequence equals elderly_foster_care_amount
```
