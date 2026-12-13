> Module Lgt_penalty_gradation_and_reductions
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-07 — Graduación de las sanciones y reducciones (arts. 187 y 188)

Modela los criterios de graduación de las sanciones tributarias del art. 187 de la Ley 58/2003
—comisión repetida de infracciones, perjuicio económico, incumplimiento sustancial de la obligación
de facturación y acuerdo o conformidad— y las reducciones del art. 188 —actas con acuerdo,
conformidad y pronto pago— sobre la sanción que fija el precepto tipificador de cada infracción.

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`, entrada `LGT_58_2003` del
`sources/MANIFEST.json`), líneas 3698 a 3748 (art. 187) y 3750 a 3782 (art. 188). Las notas de
consolidación `<small>` se copian sin el `>` inicial, que en Catala es una directiva de módulo.

## Alcance del módulo

- `LgtPenaltyGradation` — art. 187: publica la concurrencia de cada uno de los cuatro criterios, los
  dos cocientes que el precepto mide en porcentaje y el porcentaje mínimo de la sanción ya graduado.
  Los criterios son aplicables simultáneamente (art. 187.2), de modo que los tres incrementos se
  suman sobre el mínimo de la clase.
- `LgtPenaltyReduction` — art. 188: aplica la reducción del apartado 1 (65 por ciento por actas con
  acuerdo o 30 por ciento por conformidad) y, sobre el importe restante, la del apartado 3 (40 por
  ciento por pronto pago), que no alcanza a las actas con acuerdo.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 187.1.c), párrafo segundo: remite al supuesto del apartado 4 del art. 201 de la ley, que no
  está en esta oleada, y no añade un supuesto distinto de incumplimiento sustancial.
- Art. 187.1.a), «salvo que se establezca expresamente otra cosa»: la salvedad es una remisión a
  otros preceptos de la ley y no un hecho del llamador, así que no se modela ni se inventa.
- Art. 188.2 y 188.4: la exigencia del importe de la reducción practicada cuando se recurre y la
  innecesariedad de recurso independiente contra ese acto son consecuencias de procedimiento y no
  se publican como salidas.
- Arts. 186 y 189 y siguientes: las sanciones no pecuniarias, la extinción y la prescripción de las
  sanciones son de otros tickets de la oleada (ADR 019 §2).

## 1. Criterios de graduación de las sanciones tributarias (art. 187)

###### Artículo 187. Criterios de graduación de las sanciones tributarias.

1\. Las sanciones tributarias se graduarán exclusivamente conforme a los siguientes criterios, en la medida en que resulten aplicables:

a) Comisión repetida de infracciones tributarias.

Se entenderá producida esta circunstancia cuando el sujeto infractor hubiera sido sancionado por una infracción de la misma naturaleza, ya sea leve, grave o muy grave, en virtud de resolución firme en vía administrativa dentro de los cuatro años anteriores a la comisión de la infracción.

A estos efectos se considerarán de la misma naturaleza las infracciones previstas en un mismo artículo del capítulo III de este título. No obstante, las infracciones previstas en los artículos 191, 192 y 193 de esta ley se considerarán todas ellas de la misma naturaleza.

Cuando concurra esta circunstancia, la sanción mínima se incrementará en los siguientes porcentajes, salvo que se establezca expresamente otra cosa:

Cuando el sujeto infractor hubiera sido sancionado por una infracción leve, el incremento será de cinco puntos porcentuales.

Cuando el sujeto infractor hubiera sido sancionado por una infracción grave, el incremento será de 15 puntos porcentuales.

Cuando el sujeto infractor hubiera sido sancionado por una infracción muy grave, el incremento será de 25 puntos porcentuales.

b) Perjuicio económico para la Hacienda Pública.

El perjuicio económico se determinará por el porcentaje resultante de la relación existente entre:

1.º La base de la sanción; y

2.º La cuantía total que hubiera debido ingresarse en la autoliquidación o por la adecuada declaración del tributo o el importe de la devolución inicialmente obtenida.

Cuando concurra esta circunstancia, la sanción mínima se incrementará en los siguientes porcentajes:

Cuando el perjuicio económico sea superior al 10 por ciento e inferior o igual al 25 por ciento, el incremento será de 10 puntos porcentuales.

Cuando el perjuicio económico sea superior al 25 por ciento e inferior o igual al 50 por ciento, el incremento será de 15 puntos porcentuales.

Cuando el perjuicio económico sea superior al 50 por ciento e inferior o igual al 75 por ciento, el incremento será de 20 puntos porcentuales.

Cuando el perjuicio económico sea superior al 75 por ciento, el incremento será de 25 puntos porcentuales.

c) Incumplimiento sustancial de la obligación de facturación o documentación.

Se entenderá producida esta circunstancia cuando dicho incumplimiento afecte a más del 20 por ciento del importe de las operaciones sujetas al deber de facturación en relación con el tributo u obligación tributaria y período objeto de la comprobación o investigación o cuando, como consecuencia de dicho incumplimiento, la Administración tributaria no pueda conocer el importe de las operaciones sujetas al deber de facturación.

En el supuesto previsto en el apartado 4 del artículo 201 de esta ley, se entenderá producida esta circunstancia cuando el incumplimiento afecte a más del 20 por ciento de los documentos de circulación expedidos o utilizados en el período objeto de comprobación o investigación.

d) Acuerdo o conformidad del interesado.

En los procedimientos de verificación de datos y comprobación limitada, salvo que se requiera la conformidad expresa, se entenderá producida la conformidad siempre que la liquidación resultante no sea objeto de recurso o reclamación económico-administrativa.

En el procedimiento de inspección se aplicará este criterio de graduación cuando el obligado tributario suscriba un acta con acuerdo o un acta de conformidad.

Cuando concurra esta circunstancia, la sanción que resulte de la aplicación de los criterios previstos en los párrafos anteriores de este apartado se reducirá de acuerdo con lo dispuesto en el artículo siguiente.

2\. Los criterios de graduación son aplicables simultáneamente.

- **Modelado.** El art. 187.1.a) exige para la comisión repetida los dos hechos de su párrafo
  primero —sanción firme en vía administrativa dentro de los cuatro años anteriores— y de su
  párrafo segundo —misma naturaleza, entendida como el mismo artículo del capítulo III, con los
  arts. 191, 192 y 193 todos de la misma naturaleza—. Entran por separado en
  `prior_sanction_within_four_years` y `prior_infringement_same_nature`, y
  `repetition_criterion_applies` publica la concurrencia de los dos.
- **Modelado.** Los tres incrementos de la letra a) —cinco, 15 y 25 puntos porcentuales— dependen de
  la clase de la sanción anterior, que se recibe cualificada de `Lgt_penalty_common_rules`
  (`prior_sanction_class`): `repetition_increase` los resuelve en fracción de la unidad (0.05, 0.15
  y 0.25) y vale cero cuando la circunstancia no concurre.
- **Modelado.** El art. 187.1.b) mide el perjuicio económico como la relación entre la base de la
  sanción y la cuantía que hubiera debido ingresarse o el importe de la devolución obtenida. El
  cociente (`economic_damage_share`) se calcula y se compara en `decimal`, y sus cuatro tramos se
  cierran como los escribe el texto: `>` en el 10, el 25, el 50 y el 75 por ciento y `<=` en el 25,
  el 50 y el 75 (ADR 003 §1.1). Un perjuicio del 10 por ciento exacto no incrementa la sanción.
- **Modelado.** El art. 187.1.c) tiene dos ramas alternativas: más del 20 por ciento del importe de
  las operaciones sujetas al deber de facturación o la imposibilidad de la Administración de conocer
  ese importe. Las dos desembocan en `invoicing_breach_is_substantial`, y el cociente
  (`invoicing_breach_share`) se mide igual que el del perjuicio económico.
- **Modelado.** A diferencia de las letras a) y b), el art. 187.1.c) no fija ningún incremento en
  puntos porcentuales: el precepto tipificador de cada infracción es el que cuantifica el efecto del
  incumplimiento de la obligación de facturación. Por eso `invoicing_increase` es un sumando de
  valor cero y el módulo publica la concurrencia sin inventar una cifra que el texto no tiene.
- **Modelado.** El art. 187.1.d) no incrementa el mínimo: el acuerdo o la conformidad reducen la
  sanción conforme al art. 188. `reduction_criterion_applies` publica la concurrencia de cualquiera
  de las dos formas —acta con acuerdo o acta de conformidad, y la conformidad tácita de la
  verificación de datos y la comprobación limitada cuando la liquidación no se recurre— y
  `LgtPenaltyReduction` aplica los porcentajes.
- **Modelado.** El art. 187.2 hace simultáneos los criterios: `graded_minimum_penalty_percentage`
  suma los tres incrementos sobre el mínimo de la clase y no impone orden, prelación ni tope, porque
  el texto no los establece.

## 2. Reducción de las sanciones (art. 188)

###### Artículo 188. Reducción de las sanciones.

1\. La cuantía de las sanciones pecuniarias impuestas según los artículos 191 a 197 de esta Ley se reducirá en los siguientes porcentajes:

a) Un 65 por ciento en los supuestos de actas con acuerdo previstos en el artículo 155 de esta Ley.

b) Un 30 por ciento en los supuestos de conformidad.

2\. El importe de la reducción practicada conforme a lo dispuesto en el apartado anterior se exigirá sin más requisito que la notificación al interesado, cuando concurra alguna de las siguientes circunstancias:

a) En los supuestos previstos en el párrafo a) del apartado anterior, cuando se haya interpuesto contra la regularización o la sanción el correspondiente recurso contencioso-administrativo o, en el supuesto de haberse presentado aval o certificado de seguro de caución en sustitución del depósito, cuando no se ingresen las cantidades derivadas del acta con acuerdo en el plazo del apartado 2 del artículo 62 de esta Ley o en los plazos fijados en el acuerdo de aplazamiento o fraccionamiento que se hubiera concedido por la Administración tributaria con garantía de aval o certificado de seguro de caución.

b) En los supuestos de conformidad, cuando se haya interpuesto recurso o reclamación contra la regularización.

3\. El importe de la sanción que deba ingresarse por la comisión de cualquier infracción, una vez aplicada, en su caso, la reducción por conformidad a la que se refiere la letra b) del apartado 1 de este artículo, se reducirá en el 40 por ciento si concurren las siguientes circunstancias:

a) Que se realice el ingreso total del importe restante de dicha sanción en el plazo del apartado 2 del artículo 62 de esta Ley o en el plazo o plazos fijados en el acuerdo de aplazamiento o fraccionamiento que la Administración Tributaria hubiera concedido con garantía de aval o certificado de seguro de caución y que el obligado al pago hubiera solicitado con anterioridad a la finalización del plazo del apartado 2 del artículo 62 de esta Ley.

b) Que no se interponga recurso o reclamación contra la liquidación o sanción.

El importe de la reducción practicada conforme a lo dispuesto en este apartado se exigirá sin más requisito que la notificación al interesado, cuando se haya interpuesto recurso o reclamación en plazo contra la liquidación o la sanción.

La reducción prevista en este apartado no será aplicable a las sanciones que procedan en los supuestos de actas con acuerdo.

4\. Cuando según lo dispuesto en los apartados 2 y 3 de este artículo se exija el importe de la reducción practicada, no será necesario interponer recurso independiente contra dicho acto si previamente se hubiera interpuesto recurso o reclamación contra la sanción reducida.

Si se hubiera interpuesto recurso contra la sanción reducida se entenderá que la cuantía a la que se refiere dicho recurso será el importe total de la sanción, y se extenderán los efectos suspensivos derivados del recurso a la reducción practicada que se exija.

<small>Se modifican los apartados 1 y 3 por el art. 13.18 de la Ley 11/2021, de 9 de julio. [Ref. BOE-A-2021-11473#ad-3](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-11473)</small>

<small>Téngase en cuenta, para su aplicación, la disposición transitoria primera.2 de la citada Ley.</small>

<small>Se modifican los apartados 2 a) y 3 a) por los arts. 5.13 y 5.14 de la Ley 36/2006, de 29 de noviembre. [Ref. BOE-A-2006-20843#aquinto](https://www.boe.es/buscar/doc.php?id=BOE-A-2006-20843)</small>

- **Modelado.** El art. 188.1 fija dos porcentajes alternativos sobre las sanciones de los arts. 191
  a 197: 65 por ciento en los supuestos de actas con acuerdo del art. 155 y 30 por ciento en los
  supuestos de conformidad. `first_reduction_percentage` devuelve uno u otro según los dos hechos
  del llamador y cero cuando no concurre ninguno.
- **Modelado.** Cada reducción se aplica como un solo producto sobre el importe de la sanción, con un
  solo redondeo al céntimo: `amount_after_first_reduction` es el «importe de la sanción que deba
  ingresarse … una vez aplicada … la reducción por conformidad» que nombra el apartado 3, un importe
  legal y no un intermedio de cálculo (ADR 003 §3.d).
- **Modelado.** El art. 188.3 reduce en el 40 por ciento el importe restante —no el inicial— cuando
  concurren el ingreso total en el plazo del art. 62.2 o en el del aplazamiento o fraccionamiento con
  aval y la ausencia de recurso o reclamación. Los dos hechos entran en un solo booleano del
  llamador, `prompt_payment_without_appeal`, porque el precepto exige las dos cosas a la vez y el
  plazo y la garantía son del Planner de deuda.
- **Modelado.** El párrafo tercero del art. 188.3 excluye la reducción de pronto pago en las
  sanciones que procedan de actas con acuerdo. Se modela como `exception` encadenada sobre la regla
  general, no como condición negativa dentro de ella (AGENTS.md §1.2).
- **Modelado.** La disposición transitoria primera.2 de la Ley 11/2021 que citan las notas no cambia
  ninguna cifra del artículo para 2026: los porcentajes modelados son los del texto fijado, 65, 30 y
  40 por ciento, y no los de la redacción anterior (ADR 019 §1).

## 3. Contrato de las entradas y de las salidas

Cada entrada lleva su contrato en el comentario `-- campo: valor` del bloque `catala`, junto a la
cita del precepto del que procede. Las salidas del módulo son:

| Salida | Precepto | Significado |
| :--- | :--- | :--- |
| `repetition_criterion_applies` | art. 187.1.a) | concurre la comisión repetida de infracciones |
| `economic_damage_percentage` | art. 187.1.b) | perjuicio económico en fracción de la unidad, o `Absent` sin denominador |
| `invoicing_breach_is_substantial` | art. 187.1.c) | el incumplimiento de la obligación de facturación es sustancial |
| `reduction_criterion_applies` | art. 187.1.d) | concurre el acuerdo o la conformidad |
| `graded_minimum_penalty_percentage` | arts. 187.1 y 187.2 | porcentaje mínimo de la sanción ya graduado |
| `first_reduction_percentage` | art. 188.1 | 65 por ciento por actas con acuerdo, 30 por ciento por conformidad |
| `amount_after_first_reduction` | art. 188.1 y 188.3 | importe restante tras esa reducción |
| `prompt_payment_reduction_percentage` | art. 188.3 | 40 por ciento por pronto pago, salvo actas con acuerdo |
| `reduced_sanction_amount` | art. 188.3 | importe final de la sanción |

Los dos cocientes del art. 187 (`economic_damage_share` e `invoicing_breach_share`) y su salida
`economic_damage_percentage` son `optional of decimal`: `Absent` cuando el denominador es cero,
porque entonces la relación no está definida y un `0.0` afirmaría un perjuicio nulo (ADR 003 §3.a y
§3.e.4). No se acotan en `[0, 1]`: miden la incidencia de un importe sobre otro y el propio texto
admite valores por encima del 100 por ciento al fijar umbrales del 10 y del 75 por ciento.

```catala-metadata
declaration scope LgtPenaltyGradation:
  # Art. 187.1 LGT: comisión repetida, perjuicio económico, incumplimiento sustancial de la
  # obligación de facturación y acuerdo o conformidad.
  input minimum_penalty_percentage content decimal
  input prior_sanction_within_four_years content boolean
  input prior_sanction_class content Lgt_penalty_common_rules.LgtInfringementClass
  input prior_infringement_same_nature content boolean
  input sanction_base content money
  input total_amount_that_should_have_been_paid content money
  input operations_subject_to_invoicing_duty_amount content money
  input invoicing_breach_affected_amount content money
  input administration_cannot_know_invoicing_amount content boolean
  input agreement_with_tax_administration content boolean
  input conformity_of_the_interested_party content boolean
  internal repetition_increase content decimal
  internal economic_damage_share content optional of decimal
  internal economic_damage_increase content decimal
  internal invoicing_breach_share content optional of decimal
  internal invoicing_increase content decimal
  output repetition_criterion_applies content boolean
  output economic_damage_percentage content optional of decimal
  output invoicing_breach_is_substantial content boolean
  output reduction_criterion_applies content boolean
  output graded_minimum_penalty_percentage content decimal

declaration scope LgtPenaltyReduction:
  # Art. 188.1 y 188.3 LGT: reducciones por actas con acuerdo, por conformidad y por pronto pago.
  input sanction_amount content money
  input agreement_with_tax_administration content boolean
  input conformity_of_the_interested_party content boolean
  input prompt_payment_without_appeal content boolean
  output first_reduction_percentage content decimal
  output amount_after_first_reduction content money
  output prompt_payment_reduction_percentage content decimal
  output reduced_sanction_amount content money
```

```catala
scope LgtPenaltyGradation:
  # Contrato del llamador (art. 187.1): «la sanción mínima se incrementará en los siguientes
  # porcentajes».
  # -- minimum_penalty_percentage: porcentaje mínimo de la clase de la infracción, el que publica su
  #    precepto tipificador (arts. 191 a 195), en fracción de la unidad: 50 por ciento es 0.5.
  # Contrato del llamador (art. 187.1.a), párrafo primero): «cuando el sujeto infractor hubiera sido
  # sancionado por una infracción de la misma naturaleza … en virtud de resolución firme en vía
  # administrativa dentro de los cuatro años anteriores a la comisión de la infracción».
  # -- prior_sanction_within_four_years: hay resolución firme en vía administrativa de la sanción
  #    anterior dentro de los cuatro años previos a la comisión de la infracción.
  # -- prior_infringement_same_nature: la infracción sancionada es de la misma naturaleza, esto es,
  #    del mismo artículo del capítulo III, o de los arts. 191, 192 y 193, que el párrafo segundo de
  #    la letra a) considera todos de la misma naturaleza.
  # -- prior_sanction_class: clase —leve, grave o muy grave— de esa sanción anterior, que el tercer
  #    párrafo de la letra a) convierte en el incremento en puntos porcentuales.
  # Contrato del llamador (art. 187.1.b), párrafos segundo a cuarto): «El perjuicio económico se
  # determinará por el porcentaje resultante de la relación existente entre: 1.º La base de la
  # sanción; y 2.º La cuantía total que hubiera debido ingresarse en la autoliquidación o por la
  # adecuada declaración del tributo o el importe de la devolución inicialmente obtenida».
  # -- sanction_base: base de la sanción del precepto tipificador, ya redondeada al céntimo por ese
  #    precepto; es el numerador de la relación.
  # -- total_amount_that_should_have_been_paid: la segunda magnitud de la relación; el llamador elige
  #    la rama aplicable —cuantía que debió ingresarse o devolución inicialmente obtenida—.
  # Contrato del llamador (art. 187.1.c), párrafo primero): «cuando dicho incumplimiento afecte a más
  # del 20 por ciento del importe de las operaciones sujetas al deber de facturación en relación con
  # el tributo u obligación tributaria y período objeto de la comprobación o investigación».
  # -- operations_subject_to_invoicing_duty_amount: importe de las operaciones sujetas al deber de
  #    facturación del tributo y período objeto de la comprobación o investigación.
  # -- invoicing_breach_affected_amount: importe de esas operaciones afectado por el incumplimiento.
  # -- administration_cannot_know_invoicing_amount: «como consecuencia de dicho incumplimiento, la
  #    Administración tributaria no pueda conocer el importe de las operaciones sujetas al deber de
  #    facturación», segunda rama de la letra c).
  # Contrato del llamador (art. 187.1.d), párrafos segundo y tercero): la conformidad tácita de la
  # verificación de datos y la comprobación limitada cuando la liquidación no se recurre, y el acta
  # con acuerdo o el acta de conformidad del procedimiento de inspección.
  # -- agreement_with_tax_administration: el obligado suscribió un acta con acuerdo (art. 155).
  # -- conformity_of_the_interested_party: el obligado suscribió un acta de conformidad o se produjo
  #    la conformidad tácita del párrafo segundo.

  # Art. 187.1.a), párrafos primero y segundo: la comisión repetida exige los dos hechos a la vez, la
  # resolución firme dentro de los cuatro años anteriores y la misma naturaleza de la infracción
  # sancionada.
  definition repetition_criterion_applies equals
    prior_sanction_within_four_years and prior_infringement_same_nature

  # Art. 187.1.a), párrafo tercero: «la sanción mínima se incrementará en los siguientes
  # porcentajes». Los tres valores del texto en fracción de la unidad —cinco puntos porcentuales son
  # 0.05— (ADR 003 §3.e.2); sin la circunstancia no hay incremento.
  definition repetition_increase equals
    if repetition_criterion_applies then
      match prior_sanction_class with pattern
      -- Minor: 5%
      -- Serious: 15%
      -- VerySerious: 25%
    else 0%

  # Art. 187.1.b): el cociente entre la base de la sanción y la cuantía que hubiera debido ingresarse
  # se calcula en `decimal`, nunca en `money`, que redondearía a céntimos antes de comparar
  # (ADR 003 §3.a). Con denominador de `$0` la relación no está definida y se publica `Absent`, no un
  # `0.0` que afirmaría un perjuicio nulo (ADR 003 §3.e.4); el divisor va además blindado con
  # `Money.max of …, ($0.01)`.
  definition economic_damage_share equals
    if total_amount_that_should_have_been_paid > $0 then
      Present content
        ((decimal of sanction_base)
          / (decimal of (Money.max of total_amount_that_should_have_been_paid, ($0.01))))
    else Absent

  # Art. 187.1.b): el porcentaje del perjuicio económico que publica el módulo es el cociente del
  # precepto, sin acotarlo ni redondearlo.
  definition economic_damage_percentage equals economic_damage_share

  # Art. 187.1.b), párrafos cuarto a séptimo: los cuatro tramos del incremento. Los cierres son los
  # del texto —«superior al 10 por ciento e inferior o igual al 25»—, de modo que el 10 por ciento
  # exacto y los inferiores no incrementan y el 25, el 50 y el 75 exactos quedan en el tramo de
  # abajo (ADR 003 §1.1). Sin perjuicio determinado no hay incremento.
  definition economic_damage_increase equals
    match economic_damage_share with pattern
    -- Absent: 0%
    -- Present content damage_share:
      if damage_share > 10% and damage_share <= 25% then 10%
      else if damage_share > 25% and damage_share <= 50% then 15%
      else if damage_share > 50% and damage_share <= 75% then 20%
      else if damage_share > 75% then 25%
      else 0%

  # Art. 187.1.c), párrafo primero: la incidencia del incumplimiento sobre el importe de las
  # operaciones sujetas al deber de facturación, con el mismo tratamiento del cociente, del
  # denominador indefinido y del divisor blindado que el del art. 187.1.b).
  definition invoicing_breach_share equals
    if operations_subject_to_invoicing_duty_amount > $0 then
      Present content
        ((decimal of invoicing_breach_affected_amount)
          / (decimal of (Money.max of operations_subject_to_invoicing_duty_amount, ($0.01))))
    else Absent

  # Art. 187.1.c): el incumplimiento es sustancial cuando la incidencia es «más del 20 por ciento»
  # —`>`, así que el 20 exacto no cumple— o cuando la Administración no puede conocer el importe de
  # las operaciones, rama que no depende de ningún cociente.
  definition invoicing_breach_is_substantial equals
    administration_cannot_know_invoicing_amount
      or (match invoicing_breach_share with pattern
          -- Absent: false
          -- Present content breach_share: breach_share > 20%)

  # Art. 187.1.c): el precepto no fija incremento en puntos porcentuales para esta circunstancia, así
  # que el sumando del art. 187.2 es cero y el efecto del incumplimiento lo cuantifica el precepto
  # tipificador de cada infracción.
  definition invoicing_increase equals 0%

  # Art. 187.1.d): el acuerdo o la conformidad no incrementan el mínimo. La concurrencia se publica
  # para que el integrador aplique el art. 188.
  definition reduction_criterion_applies equals
    agreement_with_tax_administration or conformity_of_the_interested_party

  # Art. 187.2: «Los criterios de graduación son aplicables simultáneamente». Los tres incrementos se
  # suman en `decimal` sobre el mínimo de la clase, sin orden ni tope, porque el texto no los impone.
  definition graded_minimum_penalty_percentage equals
    minimum_penalty_percentage
      + repetition_increase
      + economic_damage_increase
      + invoicing_increase
```

```catala
scope LgtPenaltyReduction:
  # Contrato del llamador (art. 188.1): «La cuantía de las sanciones pecuniarias impuestas según los
  # artículos 191 a 197 de esta Ley se reducirá en los siguientes porcentajes».
  # -- sanction_amount: importe de la sanción ya graduada con el art. 187, sobre la base del
  #    precepto tipificador.
  # Contrato del llamador (art. 188.1.a)): «Un 65 por ciento en los supuestos de actas con acuerdo
  # previstos en el artículo 155 de esta Ley».
  # -- agreement_with_tax_administration: la sanción procede de un acta con acuerdo del art. 155.
  # Contrato del llamador (art. 188.1.b)): «Un 30 por ciento en los supuestos de conformidad».
  # -- conformity_of_the_interested_party: la sanción procede de un supuesto de conformidad.
  # Contrato del llamador (art. 188.3.a) y b)): «Que se realice el ingreso total del importe restante
  # de dicha sanción en el plazo del apartado 2 del artículo 62 de esta Ley o en el plazo o plazos
  # fijados en el acuerdo de aplazamiento o fraccionamiento … con garantía de aval o certificado de
  # seguro de caución» y «Que no se interponga recurso o reclamación contra la liquidación o sanción».
  # -- prompt_payment_without_appeal: concurren las dos circunstancias de la letra a) y la b); el
  #    plazo y la garantía son del Planner de deuda y aquí llegan acreditados.

  # Art. 188.1: los dos porcentajes del apartado 1 son alternativos —actas con acuerdo o conformidad—
  # y se aplican a las sanciones de los arts. 191 a 197. En fracción de la unidad (ADR 003 §3.e.2).
  label art_188_1_reduccion_de_la_sancion
  definition first_reduction_percentage equals
    if agreement_with_tax_administration then 65%
    else if conformity_of_the_interested_party then 30%
    else 0%

  # Art. 188.1: un solo producto del importe por el complemento del porcentaje, con un solo redondeo
  # al céntimo (ADR 003 §3.d). El resultado es el «importe de la sanción que deba ingresarse … una
  # vez aplicada … la reducción por conformidad» que nombra el apartado 3, un importe que el propio
  # texto nombra y no un intermedio de cálculo.
  definition amount_after_first_reduction equals
    sanction_amount * (1.0 - first_reduction_percentage)

  # Art. 188.3: «se reducirá en el 40 por ciento si concurren las siguientes circunstancias», que son
  # las dos del hecho del llamador.
  label art_188_3_reduccion_por_pronto_pago
  definition prompt_payment_reduction_percentage equals
    if prompt_payment_without_appeal then 40% else 0%

  # Art. 188.3, párrafo tercero: «La reducción prevista en este apartado no será aplicable a las
  # sanciones que procedan en los supuestos de actas con acuerdo». La exclusión alcanza exactamente a
  # las actas con acuerdo y se modela como excepción encadenada, no con una condición negativa dentro
  # de la regla general (AGENTS.md §1.2).
  exception art_188_3_reduccion_por_pronto_pago
  definition prompt_payment_reduction_percentage
  under condition agreement_with_tax_administration
  consequence equals 0%

  # Art. 188.3: la reducción del 40 por ciento se aplica sobre el importe restante —«una vez
  # aplicada, en su caso, la reducción por conformidad»—, con un solo producto y un solo redondeo al
  # céntimo (ADR 003 §3.d).
  definition reduced_sanction_amount equals
    amount_after_first_reduction * (1.0 - prompt_payment_reduction_percentage)
```
