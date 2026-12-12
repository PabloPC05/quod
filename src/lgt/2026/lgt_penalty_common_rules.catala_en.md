> Module Lgt_penalty_common_rules
> Using Fiscal_types

# W6-SAN-02 — Calificación de las infracciones: clases, ocultación, medios fraudulentos y base de
# la sanción (arts. 183 y 184)

Modela las reglas comunes de calificación de las infracciones tributarias del título IV de la Ley
58/2003: las tres clases del art. 183.2, la unidad de calificación y la aplicación de la multa
proporcional sobre la base de la sanción del art. 184.1, la ocultación de datos del art. 184.2 y
los medios fraudulentos del art. 184.3.

## Alcance del módulo

- `LgtPenaltyBaseApplication` — art. 184.1, párrafo segundo: cada infracción se califica de forma
  unitaria y la sanción de las multas proporcionales se aplica sobre la totalidad de la base de la
  sanción, con la única salvedad del art. 191.6.
- `LgtOcultation` — art. 184.2: hay ocultación cuando concurre el hecho objetivo y la incidencia de
  la deuda ocultada sobre la base de la sanción supera el 10 por ciento.
- `LgtFraudulentMeans` — art. 184.3: anomalías sustanciales en la contabilidad y en los libros o
  registros, empleo de documentos falsos o falseados y utilización de personas o entidades
  interpuestas.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 183.1: la definición de infracción tributaria no cuantifica nada; el tipo se cierra en los
  arts. 191 a 206, que son los tickets `W6-SAN-03` a `W6-SAN-07`.
- Art. 183.3: las infracciones y sanciones en materia de contrabando se rigen por su normativa
  específica, que no está en `sources/`.
- Arts. 185, 186 y 187 a 206: clases de sanciones, sanciones no pecuniarias, graduación, reducciones
  y tipos concretos son de otros tickets de la oleada.

## 1. Concepto y clases de infracciones tributarias (art. 183)

###### Artículo 183. Concepto y clases de infracciones tributarias.

1\. Son infracciones tributarias las acciones u omisiones dolosas o culposas con cualquier grado de negligencia que estén tipificadas y sancionadas como tales en esta u otra ley.

2\. Las infracciones tributarias se clasifican en leves, graves y muy graves.

3\. Las infracciones y sanciones en materia de contrabando se regirán por su normativa específica.

- **Modelado.** `LgtInfringementClass` es la enumeración de las tres clases del apartado 2 y la única
  declaración del tipo en la oleada: los módulos de los arts. 187, 191 a 195 y 206 bis la importan
  cualificada (`AGENTS.md` §1.3 y `docs/ADR/019-dudas-planner-lgt-sanciones.md` §2).

## 2. Calificación de las infracciones tributarias (art. 184)

###### Artículo 184. Calificación de las infracciones tributarias.

1\. Las infracciones tributarias se calificarán como leves, graves o muy graves de acuerdo con lo dispuesto en cada caso en los artículos 191 a 206 de esta ley.

Cada infracción tributaria se calificará de forma unitaria como leve, grave o muy grave y, en el caso de multas proporcionales, la sanción que proceda se aplicará sobre la totalidad de la base de la sanción que en cada caso corresponda, salvo en el supuesto del apartado 6 del artículo 191 de esta ley.

2\. A efectos de lo establecido en este título, se entenderá que existe ocultación de datos a la Administración tributaria cuando no se presenten declaraciones o se presenten declaraciones en las que se incluyan hechos u operaciones inexistentes o con importes falsos, o en las que se omitan total o parcialmente operaciones, ingresos, rentas, productos, bienes o cualquier otro dato que incida en la determinación de la deuda tributaria, siempre que la incidencia de la deuda derivada de la ocultación en relación con la base de la sanción sea superior al 10 por ciento.

3\. A efectos de lo establecido en este título, se consideran medios fraudulentos:

a) Las anomalías sustanciales en la contabilidad y en los libros o registros establecidos por la normativa tributaria.

Se consideran anomalías sustanciales:

1.º El incumplimiento absoluto de la obligación de llevanza de la contabilidad o de los libros o registros establecidos por la normativa tributaria.

2.º La llevanza de contabilidades distintas que, referidas a una misma actividad y ejercicio económico, no permitan conocer la verdadera situación de la empresa.

3.º La llevanza incorrecta de los libros de contabilidad o de los libros o registros establecidos por la normativa tributaria, mediante la falsedad de asientos, registros o importes, la omisión de operaciones realizadas o la contabilización en cuentas incorrectas de forma que se altere su consideración fiscal. La apreciación de esta circunstancia requerirá que la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 50 por ciento del importe de la base de la sanción.

b) El empleo de facturas, justificantes u otros documentos falsos o falseados, siempre que la incidencia de los documentos o soportes falsos o falseados represente un porcentaje superior al 10 por ciento de la base de la sanción.

c) La utilización de personas o entidades interpuestas cuando el sujeto infractor, con la finalidad de ocultar su identidad, haya hecho figurar a nombre de un tercero, con o sin su consentimiento, la titularidad de los bienes o derechos, la obtención de las rentas o ganancias patrimoniales o la realización de las operaciones con trascendencia tributaria de las que se deriva la obligación tributaria cuyo incumplimiento constituye la infracción que se sanciona.

- **Modelado.** El apartado 1, párrafo segundo, se resuelve en `LgtPenaltyBaseApplication`: la
  calificación es unitaria en todo caso y la base de la sanción es la que fija el precepto
  tipificador de cada infracción, que este módulo recibe ya cuantificada. La salvedad del
  apartado 6 del art. 191 llega como hecho del llamador `falls_under_article_191_six`.
- **Modelado.** El apartado 2 se resuelve en `LgtOcultation`: el hecho objetivo entra por sus dos
  ramas y la incidencia se mide como cociente en `decimal` contra la base de la sanción, con el
  umbral del 10 por ciento aplicado con `>`.
- **Modelado.** El apartado 3 se resuelve en `LgtFraudulentMeans`: las tres anomalías sustanciales
  de la letra a), con el umbral del 50 por ciento reservado a la llevanza incorrecta; los documentos
  falsos o falseados de la letra b), con el umbral del 10 por ciento; y la utilización de personas o
  entidades interpuestas de la letra c) en un solo booleano, porque el precepto agrupa en él la
  finalidad de ocultar la identidad y la titularidad o la realización figuradas a nombre de un
  tercero.

## 3. Contrato de las entradas y de las salidas

Cada entrada lleva su contrato en el comentario `-- campo: valor` del bloque `catala`, junto a la
cita del precepto del que procede. Las cuatro salidas booleanas y la salida de importe del módulo
son:

| Salida | Precepto | Significado |
| :--- | :--- | :--- |
| `sanction_base` | art. 184.1, párrafo segundo | base de la sanción sobre la que se aplica la multa proporcional |
| `unitary_classification` | art. 184.1, párrafo segundo | la infracción se califica de forma unitaria |
| `penalty_applies_over_whole_sanction_base` | art. 184.1, párrafo segundo | la sanción se aplica sobre la totalidad de la base, salvo el art. 191.6 |
| `ocultation_exists` | art. 184.2 | hay ocultación de datos |
| `substantial_accounting_anomaly` | art. 184.3.a) | concurre alguna anomalía sustancial de la contabilidad |
| `fraudulent_means_used` | art. 184.3 | concurre algún medio fraudulento |

Los tres cocientes del precepto (`hidden_debt_share`, `incorrect_bookkeeping_share` y
`false_documents_share`) se calculan y se comparan en `decimal` y son `optional of decimal`:
`Absent` cuando la base de la sanción es `$0`, porque entonces el cociente no está definido
(ADR 003 §3.a y §3.e.4). No se acotan en `[0, 1]`: no son fracciones de reparto, sino la
incidencia de un importe sobre la base, que el propio texto admite por encima del 100 por ciento al
fijar umbrales del 10 y del 50 por ciento.

```catala-metadata
declaration enumeration LgtInfringementClass:
  # Arts. 183.2 y 184.1 LGT: clases de infracción tributaria.
  -- Minor
  -- Serious
  -- VerySerious

declaration scope LgtPenaltyBaseApplication:
  # Art. 184.1, párrafo segundo LGT: calificación unitaria y multa proporcional sobre la totalidad
  # de la base de la sanción, salvo en el supuesto del art. 191.6.
  input sanction_base_amount content money
  input falls_under_article_191_six content boolean
  output sanction_base content money
  output unitary_classification content boolean
  output penalty_applies_over_whole_sanction_base content boolean

declaration scope LgtOcultation:
  # Art. 184.2 LGT: ocultación de datos, con la incidencia superior al 10 por ciento de la base.
  input declaration_not_filed_or_with_inexistent_or_false_data content boolean
  input operations_income_or_other_data_partially_omitted content boolean
  input debt_derived_from_ocultation content money
  input sanction_base content money
  internal hidden_debt_share content optional of decimal
  output ocultation_exists content boolean

declaration scope LgtFraudulentMeans:
  # Art. 184.3 LGT: anomalías sustanciales en la contabilidad, documentos falsos o falseados y
  # utilización de personas o entidades interpuestas.
  input absolute_failure_to_keep_accounting_or_books content boolean
  input separate_accountings_not_disclosing_true_position content boolean
  input incorrect_keeping_of_books content boolean
  input incorrect_bookkeeping_affected_amount content money
  input false_or_falsified_documents_used content boolean
  input false_documents_affected_amount content money
  input interposed_persons_used_to_conceal_identity content boolean
  input sanction_base content money
  internal incorrect_bookkeeping_share content optional of decimal
  internal false_documents_share content optional of decimal
  output substantial_accounting_anomaly content boolean
  output fraudulent_means_used content boolean
```

```catala
scope LgtPenaltyBaseApplication:
  # Contrato del llamador (art. 184.1, párrafo segundo): «la totalidad de la base de la sanción
  # que en cada caso corresponda».
  # -- sanction_base_amount: base de la sanción del precepto tipificador de la infracción
  #    (arts. 191.1, 192.1, 193.1, 194.1 y 195.1), ya redondeada al céntimo por ese precepto.
  # -- falls_under_article_191_six: concurre el supuesto del apartado 6 del art. 191, la única
  #    salvedad que el párrafo segundo del art. 184.1 nombra.

  # Art. 184.1, párrafo segundo: la sanción proporcional se aplica sobre la base del precepto
  # tipificador tal cual, sin reparto ni minoración. Este módulo no vuelve a redondearla: no hay
  # aquí ninguna operación que produzca un importe nuevo (ADR 003 §3.d y notas de redondeo del
  # ticket).
  definition sanction_base equals sanction_base_amount

  # Art. 184.1, párrafo segundo: cada infracción se califica «de forma unitaria» como leve, grave
  # o muy grave. El precepto no admite otra lectura, así que la unidad de calificación se cumple
  # siempre y no depende de ningún dato del llamador.
  definition unitary_classification equals true

  # Art. 184.1, párrafo segundo: la sanción de las multas proporcionales se aplica sobre la
  # totalidad de la base de la sanción.
  label art_184_1_base_integra
  definition penalty_applies_over_whole_sanction_base equals true

  # Art. 184.1, párrafo segundo: «salvo en el supuesto del apartado 6 del artículo 191». El
  # supuesto entra como hecho positivo del llamador para no escribir una condición negativa sobre
  # un hecho que el módulo no declara (AGENTS.md §1.2).
  exception art_184_1_base_integra
  definition penalty_applies_over_whole_sanction_base
  under condition falls_under_article_191_six
  consequence equals false
```

```catala
scope LgtOcultation:
  # Contrato del llamador (art. 184.2): «cuando no se presenten declaraciones o se presenten
  # declaraciones en las que se incluyan hechos u operaciones inexistentes o con importes
  # falsos».
  # -- declaration_not_filed_or_with_inexistent_or_false_data: concurre esa primera rama del
  #    hecho objetivo de la ocultación.
  # Contrato del llamador (art. 184.2): «o en las que se omitan total o parcialmente operaciones,
  # ingresos, rentas, productos, bienes o cualquier otro dato que incida en la determinación de la
  # deuda tributaria».
  # -- operations_income_or_other_data_partially_omitted: concurre esa segunda rama.
  # Contrato del llamador (art. 184.2): «la incidencia de la deuda derivada de la ocultación en
  # relación con la base de la sanción».
  # -- debt_derived_from_ocultation: deuda que la regularización deriva de los datos ocultados; la
  #    cuantifica el tributo de que se trate.
  # -- sanction_base: base de la sanción del precepto tipificador (arts. 191 a 195).

  # Art. 184.2: el cociente entre la deuda ocultada y la base de la sanción se calcula en
  # `decimal`, nunca en `money` (ADR 003 §3.a). Con base de la sanción de `$0` el cociente no está
  # definido y se publica `Absent`, no un `0.0` que afirmaría una incidencia nula habiendo base
  # (ADR 003 §3.e.4); el denominador queda además blindado con `Money.max of …, ($0.01)` para que
  # ninguna base fuera de dominio pueda llevarlo a cero.
  definition hidden_debt_share equals
    if sanction_base > $0 then
      Present content
        ((decimal of debt_derived_from_ocultation)
          / (decimal of (Money.max of sanction_base, ($0.01))))
    else Absent

  # Art. 184.2: la ocultación exige el hecho objetivo —cualquiera de sus dos ramas— y que la
  # incidencia sea superior al 10 por ciento. «Superior» es `>`, de modo que el valor exacto del
  # umbral no cumple (ADR 003 §1.1), y sin base de la sanción no hay incidencia que superar.
  definition ocultation_exists equals
    (declaration_not_filed_or_with_inexistent_or_false_data
      or operations_income_or_other_data_partially_omitted)
      and
      (match hidden_debt_share with pattern
       -- Absent: false
       -- Present content hidden_share: hidden_share > 10%)
```

```catala
scope LgtFraudulentMeans:
  # Contrato del llamador, art. 184.3.a) 1.º: «El incumplimiento absoluto de la obligación de
  # llevanza de la contabilidad o de los libros o registros establecidos por la normativa
  # tributaria».
  # -- absolute_failure_to_keep_accounting_or_books: concurre esa anomalía.
  # Contrato del llamador, art. 184.3.a) 2.º: «La llevanza de contabilidades distintas que,
  # referidas a una misma actividad y ejercicio económico, no permitan conocer la verdadera
  # situación de la empresa».
  # -- separate_accountings_not_disclosing_true_position: concurre esa anomalía.
  # Contrato del llamador, art. 184.3.a) 3.º: «La llevanza incorrecta de los libros de contabilidad
  # o de los libros o registros establecidos por la normativa tributaria, mediante la falsedad de
  # asientos, registros o importes, la omisión de operaciones realizadas o la contabilización en
  # cuentas incorrectas de forma que se altere su consideración fiscal».
  # -- incorrect_keeping_of_books: concurre esa tercera anomalía.
  # -- incorrect_bookkeeping_affected_amount: importe de las operaciones mal llevadas, con el que
  #    el precepto mide la incidencia de la llevanza incorrecta.
  # Contrato del llamador, art. 184.3.b): «El empleo de facturas, justificantes u otros documentos
  # falsos o falseados».
  # -- false_or_falsified_documents_used: concurre ese medio.
  # -- false_documents_affected_amount: importe de los documentos o soportes falsos o falseados.
  # Contrato del llamador, art. 184.3.c): «La utilización de personas o entidades interpuestas
  # cuando el sujeto infractor, con la finalidad de ocultar su identidad, haya hecho figurar a
  # nombre de un tercero … la titularidad de los bienes o derechos, la obtención de las rentas o
  # ganancias patrimoniales o la realización de las operaciones con trascendencia tributaria».
  # -- interposed_persons_used_to_conceal_identity: concurre ese medio fraudulento.
  # -- sanction_base: base de la sanción del precepto tipificador; es el denominador de los dos
  #    porcentajes del precepto y entra ya redondeada al céntimo.

  # Art. 184.3.a) 3.º: «La apreciación de esta circunstancia requerirá que la incidencia de la
  # llevanza incorrecta de los libros o registros represente un porcentaje superior al 50 por
  # ciento del importe de la base de la sanción». Mismo criterio que en el art. 184.2: el cociente
  # se hace en `decimal` (ADR 003 §3.a), sin base de la sanción está indefinido y se publica
  # `Absent` (ADR 003 §3.e.4) y el denominador se blinda con `Money.max of …, ($0.01)`.
  definition incorrect_bookkeeping_share equals
    if sanction_base > $0 then
      Present content
        ((decimal of incorrect_bookkeeping_affected_amount)
          / (decimal of (Money.max of sanction_base, ($0.01))))
    else Absent

  # Art. 184.3.b): el medio fraudulento exige que «la incidencia de los documentos o soportes
  # falsos o falseados represente un porcentaje superior al 10 por ciento de la base de la
  # sanción», con el mismo tratamiento del cociente y del denominador.
  definition false_documents_share equals
    if sanction_base > $0 then
      Present content
        ((decimal of false_documents_affected_amount)
          / (decimal of (Money.max of sanction_base, ($0.01))))
    else Absent

  # Art. 184.3.a): las tres anomalías sustanciales del precepto. Las dos primeras son
  # sustanciales sin más —el texto no les pone umbral—; la tercera solo lo es «siempre que» la
  # incidencia de la llevanza incorrecta supere el 50 por ciento de la base.
  definition substantial_accounting_anomaly equals
    absolute_failure_to_keep_accounting_or_books
      or separate_accountings_not_disclosing_true_position
      or (incorrect_keeping_of_books
        and (match incorrect_bookkeeping_share with pattern
             -- Absent: false
             -- Present content bookkeeping_share: bookkeeping_share > 50%))

  # Art. 184.3: son medios fraudulentos las anomalías sustanciales de la contabilidad de la letra
  # a), los documentos falsos o falseados de la letra b) —con su umbral del 10 por ciento— y las
  # personas o entidades interpuestas de la letra c).
  definition fraudulent_means_used equals
    substantial_accounting_anomaly
      or (false_or_falsified_documents_used
        and (match false_documents_share with pattern
             -- Absent: false
             -- Present content documents_share: documents_share > 10%))
      or interposed_persons_used_to_conceal_identity
```
