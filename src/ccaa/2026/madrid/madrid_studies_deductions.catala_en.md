> Module Madrid_studies_deductions

# W2-M-13 — Deducción por intereses de préstamos a estudios de Grado, Máster y Doctorado y por estudios cursados por jóvenes menores de 30 años (arts. 12 bis y 12 ter)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado:
el art. 12 bis lo añadió el art. único.7 de la Ley 10/2023, de 12 de abril, aplicable a los períodos
impositivos que se inicien a partir del 1 de enero de 2023, su apartado 1 se debe a la disposición
final 1.3 de la Ley 6/2025, de 23 de diciembre, y el art. 12 ter lo añade la disposición final 1.4 de
esa misma Ley 6/2025. El fichero fijado no contiene redacción posterior de ninguno de los dos en el
cuerpo (`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-13`, huella
`a7c829ef5d9345a77cf3d51033f0aba05532f5f86f9d066da573075c129e2285`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration structure MadridStudyLoan:
  data interest_paid content money
  data granted_by_credit_entity content boolean

declaration scope MadridStudiesLoanInterestDeduction:
  # Art. 12 bis: el importe de los intereses satisfechos, sin límite.
  input study_loans content list of MadridStudyLoan
  internal interest_total content decimal
  output studies_loan_interest_deduction content money

declaration scope MadridYoungStudiesDeduction:
  # Art. 12 ter: 50 % de las cuantías abonadas de matrícula, con el límite de
  # 400 euros, para menores de treinta años.
  input taxpayer_age content integer
  input registration_fees_paid content money
  input social_security_registered_days content integer
  input full_course_enrolled content boolean
  internal deduction_amount content decimal
  output young_studies_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **La deducción del art. 12 bis es el importe íntegro de los intereses: no hay porcentaje ni tope
   que aplicar.** El apartado 1 concede «el importe de los intereses pagados en el período
   impositivo», sin porcentaje, sin límite en euros y sin remisión a los límites del art. 18, que
   ni siquiera lo enumera (nota 14). Se aplica la letra y no se inventa un tope (AGENTS.md §1.1;
   nota del Planner en `docs/wave2_backlog/madrid.json`: «La deducción no tiene límite en el texto:
   no se inventa un tope»). El contraste con el art. 12.1 del mismo Texto Refundido —«el 25 por
   ciento … con el límite máximo de deducción de 1.031 euros anuales»— confirma que el legislador
   autonómico dice el porcentaje y el tope cuando los quiere.
2. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** `interest_total` es `decimal` porque así lo fija
   la spec congelada: los intereses llegan en `money` de dos decimales, la suma se arrastra en
   `decimal` —exacta, ningún sumando tiene fracción de céntimo— y la conversión a `money` se hace
   una sola vez, con `$1.00 * interest_total`. Sumar en `money` daría hoy el mismo resultado, pero
   la regla del ADR es la que rige y la que los casos de varios préstamos dejan probada.
3. **El art. 12 bis.3 es un filtro sobre la lista, no una condición negativa sobre la salida
   (AGENTS.md §1.2).** «Sólo serán deducibles los intereses satisfechos por préstamos concedidos por
   entidades de crédito»: los préstamos en que `granted_by_credit_entity` es `false` no entran en la
   suma, y el derecho se escribe en positivo sobre el dato que sí lo genera. No hay dos supuestos
   hermanos que puedan concurrir sobre la misma salida, así que no hace falta encadenar excepciones
   ni silenciar ningún `Conflict`. El módulo no contiene ningún `not`.
4. **El inciso final del art. 12 bis.3 —la concesión gestionada por programas u organismos
   públicos— no altera el dato.** Que la tramitación sea pública no convierte el préstamo en uno de
   entidad pública ni excluye la deducción: `granted_by_credit_entity` describe la entidad que lo
   concede —la del contrato y la del art. 1 de la Ley 10/2014, de 26 de junio—, no la que gestiona
   la solicitud. El llamador no debe marcarlo en `false` por ese motivo.
5. **El art. 12 bis.2 es una precondición del llamador (ADR 003 §4.4 y §4.2).** La `catala-metadata`
   congelada recibe una lista de préstamos sin titular ni parentesco, así que la lista solo puede
   llevar los intereses que satisface el propio contribuyente por estudios suyos, de su cónyuge o de
   los descendientes con derecho al mínimo del art. 58 LIRPF (o con anualidades por alimentos de los
   arts. 64 y 75). El *scope* no reconstruye la titularidad ni el parentesco y no puede devolver un
   importe distinto por ese motivo.
6. **El art. 12 bis.1, párrafo segundo, también es contrato del llamador.** El título propio de
   Máster se deduce solo si la entidad que lo organiza imparte además formación que permita obtener
   un título oficial de los del art. 8 de la Ley Orgánica 2/2023; ni el carácter oficial del Grado,
   Máster o Doctorado ni la condición de la entidad organizadora tienen entrada en la metadata
   congelada. La lista lleva únicamente los préstamos que cumplen el apartado 1, igual que los
   requisitos de hecho que `sources/` no contiene en los módulos hermanos (ADR 003 §4.4).
7. **La salida se acota en `$0` (ADR 003 §4.1).** Una deducción en cuota es una minoración y su
   importe nunca es negativo: `Money.max of $0, (…)`. El acotado solo actúa sobre un dato fuera de
   dominio del llamador —un interés negativo, que ninguna entidad de crédito satisface— y no
   convierte el signo en una minoración (ADR 003 §4.4). Lo fija
   `Test_Art12bis_Negative_Interest_Clamped`.
8. **Art. 12 ter.1: el tope de 400 euros recae sobre la deducción, no sobre la base.** El precepto
   admite dos lecturas: (a) el 50 por 100 de la matrícula con un límite de 400 euros en la
   deducción, de modo que una matrícula de 800,00 euros o más ya agota el tope; (b) un límite de
   400 euros sobre las cuantías abonadas, que dejaría la deducción máxima en 200,00 euros. Se aplica
   (a) por tres razones: la sintaxis del precepto hace que el límite acompañe a «una deducción del
   50 por 100 de las cuantías …», igual que en el art. 12.1 el tope acompaña a la palabra deducción;
   el comentario congelado del Planner ya lo lee así («50 % de las cuantías abonadas de matrícula,
   con el límite de 400 euros»); y la lectura (b) dejaría el tope en la mitad del que el legislador
   escribió, sin apoyo en el texto. **Contraste con el Manual práctico de Renta 2025 de la AEAT:** el
   índice de epígrafes autonómicos de Madrid del Manual de Renta 2025, Parte 2
   (<https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025-deducciones-autonomicas/guia-deducciones-autonomicas/comunidad-madrid.html>),
   recoge la deducción del art. 12 bis —«Por el pago de intereses de préstamos a estudios de Grado,
   Máster y Doctorado»— pero no la del art. 12 ter: ningún epígrafe autonómico de Madrid del Manual
   habla de matrícula ni de estudios cursados por jóvenes, porque la deducción se incorpora con la
   Ley 6/2025, de 23 de diciembre, y el Manual describe el ejercicio 2025. El Manual no resuelve, por
   tanto, la lectura del tope de 400 euros: se aplica la letra y la duda queda abierta en el cierre
   del ticket.
9. **Art. 12 ter.1: «Los contribuyentes menores de 30 años» es `taxpayer_age < 30`** (ADR 003 §1.1 y
   ADR 002). La desigualdad es estricta: con la edad cumplida al devengo (art. 61.3.ª LIRPF,
   `Fiscal_types.CompletedAge`), 29 años o menos da derecho y 30 años o más no. A diferencia del
   art. 12.2, el art. 12 ter no tiene ninguna regla temporal que amplíe el derecho al ejercicio del
   cumpleaños, así que no hay motivo para leer el requisito «a lo largo del período impositivo». Los
   tres puntos están probados en 29, 30 y 31 años.
10. **Art. 12 ter.1: «al menos, durante 300 días dentro del periodo impositivo» es
    `social_security_registered_days >= 300`** (ADR 003 §1.1: «al menos» incluye el valor exacto).
    Probado en 299, 300 y 301 días.
11. **Art. 12 ter.2: la matriculación en el curso completo entra como `full_course_enrolled`; los
    otros dos requisitos del precepto no tienen entrada.** El apartado 2 exige además «la
    concurrencia en el mismo ejercicio de al menos 5 meses de la realización de la actividad con la
    formación recibida» y el apartado 3 excluye la actividad desarrollada «mediante un contrato de
    formación». La metadata congelada no recibe ni los meses de concurrencia ni la modalidad
    contractual, así que los dos quedan como precondiciones del llamador (ADR 003 §4.4) y como dudas
    abiertas del cierre: el umbral de 5 meses que declara el backlog no se puede probar contra
    ninguna entrada. `social_security_registered_days` no sirve de sustituto, porque son 300 días de
    alta en el período y no cinco meses de solapamiento con el curso. El caso
    `Test_Art12ter_Five_Months_Of_Registration_Only` fija que 150 días —cinco meses— no bastan.
12. **El módulo no divide por nada: no hay divisor que blindar.** Los dos *scope* suman y multiplican
    `decimal` por un porcentaje; el reparto mensual y el prorrateo son del llamador. La guarda
    `Integer.max of (…, 1)` de ADR 003 §4.4 no tiene aquí ningún denominador sobre el que actuar y
    no se añade de forma ceremonial.
13. **La lista vacía da `$0.00` sin regla aparte, y es la clase de entrada `empty_and_singleton_list`
    del ticket.** `Decimal.sum` de una lista vacía es cero, así que un contribuyente sin préstamos de
    entidad de crédito no necesita una excepción propia; el extremo de un solo préstamo fija que la
    suma no se pierde con un elemento. Los dos extremos están probados
    (`Test_Art12bis_Empty_Loan_List` y `Test_Art12bis_Singleton_Loan_List`).
14. **El art. 18 no limita la base imponible de estos dos preceptos.** El art. 18.1 somete las
    deducciones de los arts. 6, 7 y 8 —y el art. 4 en su párrafo segundo— y el art. 18.2 las de los
    arts. 10, 10 bis, 10 ter, 11, 11 bis, 13 y 13 bis; ni el 12 bis ni el 12 ter figuran en ninguna
    de las dos listas. Los dos *scope* no reciben por tanto booleano de
    `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17) ni lo necesitan; lo
    único que el art. 18 les añade es la justificación documental del apartado 4 (nota 15).
15. **La justificación documental del art. 18.4.e) y 18.4.f) no se modela.** Para el art. 12 bis hay
    que hacer constar el destino de los fondos en el contrato y acreditarlo con los justificantes;
    para el art. 12 ter, los justificantes del pago de la matrícula y de la matriculación en el curso
    completo. Son requisitos de prueba del expediente del contribuyente, no magnitudes que modulen el
    importe, y no tienen entrada en la metadata congelada.
16. **Ninguna condición negativa en las reglas generales (AGENTS.md §1.2).** El art. 12 bis se
    modela con una sola regla, porque no hay supuesto excluyente que expresar como condición, y el
    art. 12 ter con la regla general «sin los requisitos del precepto no hay deducción» y una única
    excepción con las tres condiciones positivas que sí llegan. No hay dos supuestos hermanos que
    puedan concurrir sobre la misma salida y ningún `Conflict` que silenciar.

## Artículo 12 bis. Deducción por el pago de intereses de préstamos a estudios de Grado, Máster y Doctorado.

1\. Los contribuyentes podrán deducir el importe de los intereses pagados en el período impositivo correspondientes a préstamos obtenidos para cursar estudios universitarios en cualquiera de los tres ciclos a que se refiere el artículo 9 de la Ley Orgánica 2/2023, de 22 de marzo, del Sistema Universitario. Asimismo, serán deducibles los intereses satisfechos por préstamos obtenidos para la realización de estudios que permitan la obtención de un título propio de Máster de la entidad que lo organice, siempre que dicha entidad imparta también formación que permita la obtención de un título oficial de los que se regulan en el artículo 8 de la Ley Orgánica 2/2023.

2\. La deducción será aplicable por quien resulte obligado a satisfacer tales intereses siempre que el préstamo se haya concedido para la realización de los estudios por el propio contribuyente, su cónyuge o cualquiera de los descendientes por los que tenga derecho a aplicar el mínimo por descendientes a que se refiere el artículo 58 de la Ley 35/2006, de 28 de noviembre, o a los que satisfaga anualidades por alimentos que gocen de la aplicación de las especialidades a que se refieren los artículos 64 y 75 de la misma Ley.

3\. Sólo serán deducibles los intereses satisfechos por préstamos concedidos por entidades de crédito a las que se refiere el artículo 1 de la Ley 10/2014, de 26 de junio, de ordenación, supervisión y solvencia de entidades de crédito, sin perjuicio de que la concesión del préstamo haya sido gestionada a través de programas u organismos públicos.

El precepto concede una deducción sin porcentaje y sin tope por el importe de los intereses
satisfechos (decisión 1), delimita qué préstamos la generan —los concedidos por entidades de crédito
(decisión 3)— y deja en el llamador la titularidad del préstamo y la naturaleza oficial de los
estudios (decisiones 5 y 6). La suma se arrastra en `decimal` y se convierte a `money` una sola vez
(decisión 2); una lista vacía da cero sin regla aparte (decisión 13) y la salida se acota en `$0`
(decisión 7).

```catala
scope MadridStudiesLoanInterestDeduction:
  # Art. 12 bis.1 y 12 bis.3: «Los contribuyentes podrán deducir el importe de los intereses
  # pagados en el período impositivo correspondientes a préstamos obtenidos para cursar estudios
  # universitarios» y «Sólo serán deducibles los intereses satisfechos por préstamos concedidos por
  # entidades de crédito». El filtro es la exclusión del apartado 3 y se escribe en positivo sobre
  # el dato que sí da derecho: no hay ningún `not` que oculte un `Conflict` (AGENTS.md §1.2;
  # decisión 3). La suma se arrastra en `decimal` —la spec congelada le da ese tipo— y la conversión
  # a `money` se hace una sola vez en la consecuencia (ADR 003 §3.c.1 y §3.d.1; decisión 2).
  # `Decimal.sum` de una lista vacía es cero, así que el contribuyente sin préstamos de entidad de
  # crédito no necesita regla aparte (decisión 13).
  # Cada interés se acota en `0.00` antes de sumarse: un préstamo con intereses negativos está fuera
  # de contrato y no puede restar de la deducción de los demás (ADR 003 §4.1 y §4.4).
  definition interest_total equals
    Decimal.sum of
      (map each loan among
        (list of loan among study_loans such that loan.granted_by_credit_entity)
       to (Decimal.max of (decimal of loan.interest_paid), 0.00))

  # Art. 12 bis.1: la deducción es el importe de los intereses, sin porcentaje ni tope (decisión 1).
  # Una deducción en cuota nunca es negativa: `Money.max of $0, (…)` acota un interés negativo, que
  # está fuera de contrato (ADR 003 §4.1 y §4.4; decisión 7).
  label studies_loan_interest_deduction_art_12_bis
  definition studies_loan_interest_deduction equals
    Money.max of $0, ($1.00 * interest_total)
```

## Artículo 12 ter. Deducción por estudios cursados por jóvenes menores de treinta años empleados por cuenta propia o ajena.

1\. Los contribuyentes menores de 30 años que realicen una actividad por cuenta propia o ajena por la que estén dados de alta en el régimen correspondiente de la Seguridad Social o mutualidad, al menos, durante 300 días dentro del periodo impositivo, que cursen estudios universitarios oficiales de Grado, del primer ciclo a que se refiere el artículo 9 de la Ley Orgánica 2/2023, de 22 de marzo, del Sistema Universitario o en los ciclos formativos de grado superior de formación profesional, podrán aplicarse una deducción del 50 por 100 de las cuantías que abonen correspondientes a la matrícula con un límite de 400 euros en el período impositivo en el que concurran estas circunstancias.

2\. Será necesario para la aplicación de la deducción la matriculación en el curso completo al que se refieran los estudios cursados y la concurrencia en el mismo ejercicio de al menos 5 meses de la realización de la actividad con la formación recibida.

3\. No se podrá aplicar la deducción cuando la actividad se desarrolle mediante un contrato de formación.

El apartado 1 fija el porcentaje y el tope —50 por 100 de las cuantías abonadas de matrícula, con un
límite de 400 euros que recae sobre la deducción (decisión 8)— y los dos requisitos cuantificados,
la edad y los 300 días de alta (decisiones 9 y 10). El apartado 2 añade la matriculación en el curso
completo, que entra como dato, y la concurrencia de cinco meses con la formación, que no tiene
entrada en la metadata congelada (decisión 11); el apartado 3 excluye el contrato de formación, que
tampoco la tiene. El porcentaje se aplica en `decimal` y la conversión a `money` es única antes del
tope, y la salida se acota en `$0` (decisiones 8, 12 y 16).

```catala
scope MadridYoungStudiesDeduction:
  # Art. 12 ter.1: «una deducción del 50 por 100 de las cuantías que abonen correspondientes a la
  # matrícula». El porcentaje se aplica en `decimal` sobre las cuantías abonadas y la conversión a
  # `money` se hace una sola vez, antes de comparar con el tope (ADR 003 §3.a, §3.c.1 y §3.d.1;
  # decisión 8).
  definition deduction_amount equals
    decimal of registration_fees_paid * 50%

  # Art. 12 ter.1 a 12 ter.3: sin los requisitos del precepto no hay deducción.
  label no_right_to_young_studies_deduction_art_12_ter
  definition young_studies_deduction equals $0

  # Art. 12 ter.1: «Los contribuyentes menores de 30 años que realicen una actividad … al menos,
  # durante 300 días dentro del periodo impositivo» —desigualdad estricta en la edad y cerrada en
  # los días (ADR 003 §1.1; decisiones 9 y 10)— y art. 12 ter.2: «la matriculación en el curso
  # completo al que se refieran los estudios cursados» (decisión 11). El tope de 400 euros del
  # apartado 1 recae sobre la deducción ya calculada (decisión 8) y la salida se acota en `$0`
  # porque una deducción en cuota nunca es negativa (ADR 003 §4.1; decisión 16).
  label young_studies_deduction_art_12_ter
  exception no_right_to_young_studies_deduction_art_12_ter
  definition young_studies_deduction
  under condition
    taxpayer_age < 30
    and social_security_registered_days >= 300
    and full_course_enrolled
  consequence equals
    Money.max of $0, (Money.min of ($1.00 * deduction_amount), $400.00)
```
