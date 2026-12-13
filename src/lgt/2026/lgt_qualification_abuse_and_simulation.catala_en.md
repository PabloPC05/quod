> Module Lgt_qualification_abuse_and_simulation
> Using Fiscal_types

# W6-SAN-01 — Calificación (art. 13), conflicto en la aplicación de la norma (art. 15) y simulación (art. 16)

Modela las tres instituciones con las que la Ley 58/2003, de 17 de diciembre, General Tributaria,
determina **qué negocio se grava** con independencia de cómo lo hayan llamado las partes: la
calificación del art. 13, el conflicto en la aplicación de la norma del art. 15 y la simulación del
art. 16.

Texto literal copiado sin modificar de
`sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículos 13 (líneas 390-392), 15 (398-412) y 16
(414-420). La versión fijada es la vigente durante 2026 y ninguno de los tres preceptos tiene
reforma con efectos 1 de enero de 2027, así que no se recurre a ninguna instantánea `pre2027`. Se
omiten las notas `<small>` de consolidación salvo las dos del art. 15, que se transcriben sangradas
para dejar constancia de la reforma del apartado 3 por la Ley 34/2015 y de su disposición
transitoria única.

## Alcance del módulo

- `LgtQualification` — la calificación del art. 13: la obligación se exige con arreglo a la
  naturaleza jurídica del hecho, acto o negocio realizado, la forma o denominación de los
  interesados no vincula y los defectos de validez se prescinden.
- `LgtNormConflictApplication` — el conflicto en la aplicación de la norma del art. 15: el supuesto
  del apartado 1 con sus dos miembros y sus dos circunstancias acumulativas, el informe previo
  favorable de la Comisión consultiva del apartado 2 y las consecuencias del apartado 3.
- `LgtSimulation` — la simulación del art. 16: el hecho imponible gravado es el efectivamente
  realizado por las partes y la regularización exige intereses de demora y, en su caso, la sanción
  pertinente.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 14: la prohibición de la analogía se cita y no se modela, porque no tiene salida computable
  ni entrada propia (ADR 019 §2).
- Art. 159: la Comisión consultiva se cita como órgano, pero su informe entra como hecho del
  llamador: ni su composición ni su procedimiento están en el texto fijado de este ticket.
- Arts. 26 a 28: el **importe** de los intereses de demora y su cómputo son del Planner de deuda
  (`docs/wave6_backlog/lgt_deuda.json`, tickets `W6-LGT-*`); este módulo solo publica si procede
  liquidarlos.
- Art. 206 bis: la sanción del conflicto en la aplicación de la norma se modela en `W6-SAN-06`;
  aquí solo se publica que la sanción exige ese precepto.
- Arts. 195 y 191.6: la infracción por solicitud indebida y los supuestos especiales de sanción no
  forman parte de este ticket.

## 1. Calificación (art. 13)

###### Artículo 13. Calificación.

Las obligaciones tributarias se exigirán con arreglo a la naturaleza jurídica del hecho, acto o negocio realizado, cualquiera que sea la forma o denominación que los interesados le hubieran dado, y prescindiendo de los defectos que pudieran afectar a su validez.

- **Modelado.** El precepto tiene tres mandatos incondicionales y por eso tres de las salidas no
  dependen de ninguna entrada: `taxation_follows_legal_nature` vale `true` siempre,
  `declared_denomination_is_binding` vale `false` siempre y `validity_defects_are_disregarded` vale
  `true` siempre. No son entradas porque el art. 13 no admite excepción.
- `applicable_taxation_regime` distingue los dos casos que el precepto separa: la forma declarada
  que coincide con la naturaleza jurídica del negocio (`DeclaredForm`) y la que se desvía de ella y
  obliga a exigir por la naturaleza (`LegalNatureRequalification`).
- `validity_defects_affecting_the_act` entra en la interfaz como el hecho del llamador que el
  precepto neutraliza, no como condición de una salida: la ley manda prescindir de los defectos
  existan o no, y por eso `validity_defects_are_disregarded` no lo consulta. La consecuencia es un
  aviso `Unused variable` del compilador, que es el precio de una interfaz congelada con una
  entrada que el precepto neutraliza; la alternativa —una condición que devuelva `true` en sus dos
  ramas— sería una tautología de adorno y no un modelado.

## 2. Conflicto en la aplicación de la norma tributaria (art. 15)

###### Artículo 15. Conflicto en la aplicación de la norma tributaria.

1\. Se entenderá que existe conflicto en la aplicación de la norma tributaria cuando se evite total o parcialmente la realización del hecho imponible o se minore la base o la deuda tributaria mediante actos o negocios en los que concurran las siguientes circunstancias:

a) Que, individualmente considerados o en su conjunto, sean notoriamente artificiosos o impropios para la consecución del resultado obtenido.

b) Que de su utilización no resulten efectos jurídicos o económicos relevantes, distintos del ahorro fiscal y de los efectos que se hubieran obtenido con los actos o negocios usuales o propios.

2\. Para que la Administración tributaria pueda declarar el conflicto en la aplicación de la norma tributaria será necesario el previo informe favorable de la Comisión consultiva a que se refiere el artículo 159 de esta ley.

3\. En las liquidaciones que se realicen como resultado de lo dispuesto en este artículo se exigirá el tributo aplicando la norma que hubiera correspondido a los actos o negocios usuales o propios o eliminando las ventajas fiscales obtenidas, y se liquidarán intereses de demora.

  <small>Se modifica el apartado 3 por el art. único.3 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#aunico](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>

  <small>Téngase en cuenta para su aplicación la disposición transitoria única.1 de la citada Ley.</small>

- **Modelado.** El apartado 1 tiene dos miembros unidos por «o» —evitar el hecho imponible y
  minorar la base o la deuda— y las dos letras se exigen cumulativamente («en los que concurran
  las siguientes circunstancias»). `conflict_requirements_met` es esa conjunción y se publica como
  `internal` para que se vean por separado el supuesto y la habilitación del apartado 2.
- El informe previo favorable del apartado 2 es requisito de la **declaración**, no del supuesto:
  entra en `conflict_in_norm_application_declared` y no en `conflict_requirements_met`.
- El apartado 3 ordena exigir el tributo «aplicando la norma que hubiera correspondido a los actos
  o negocios usuales o propios o eliminando las ventajas fiscales obtenidas», que es una sola
  salida de régimen (`UsualOrProperActs`) y no dos cálculos alternativos, y liquidar intereses de
  demora. La sanción no aparece en el apartado 3: si procede, solo puede venir del art. 206 bis,
  que es lo que publica `penalty_requires_article_206_bis`.
- Las dos notas de consolidación del BOE se transcriben sangradas: el texto fijado las publica y
  Catala leería cualquier `>` inicial como directiva de módulo.

## 3. Simulación (art. 16)

###### Artículo 16. Simulación.

1\. En los actos o negocios en los que exista simulación, el hecho imponible gravado será el efectivamente realizado por las partes.

2\. La existencia de simulación será declarada por la Administración tributaria en el correspondiente acto de liquidación, sin que dicha calificación produzca otros efectos que los exclusivamente tributarios.

3\. En la regularización que proceda como consecuencia de la existencia de simulación se exigirán los intereses de demora y, en su caso, la sanción pertinente.

- **Modelado.** La existencia de la simulación la declara la Administración tributaria en el acto de
  liquidación (apartado 2) y la LGT fijada no contiene los indicios ni la prueba: `simulation_exists`
  y `actually_performed_act_covered_by_taxable_event` son hechos del llamador.
- El apartado 1 solo desplaza el hecho imponible cuando hay simulación; sin ella el régimen es el
  de la forma declarada (`DeclaredForm`), que es el mismo punto de partida del art. 13.
- El apartado 3 exige intereses de demora y, «en su caso», la sanción pertinente en la
  regularización: sin un acto efectivamente realizado bajo el hecho imponible no nace deuda que
  regularizar, así que las dos salidas exigen además esa sujeción.
- La simulación y el conflicto del art. 15 no se arbitran en un scope único: la LGT no fija la
  prelación entre ambos y el hecho de cada uno es del llamador, de modo que un scope que eligiera
  por su cuenta ocultaría un `Conflict` real (ADR 019 §2).

## 4. Contrato de las entradas

`LgtQualification`

- `declared_form_differs_from_legal_nature` — la forma o denominación declarada por los interesados
  no coincide con la naturaleza jurídica del hecho, acto o negocio realizado (art. 13).
- `validity_defects_affecting_the_act` — el acto padece defectos que pudieran afectar a su validez;
  el precepto manda prescindir de ellos (art. 13).

`LgtNormConflictApplication`

- `taxable_event_avoided_totally_or_partially` — primer miembro del supuesto del art. 15.1: se
  evita total o parcialmente la realización del hecho imponible.
- `tax_base_or_tax_debt_reduced` — segundo miembro del supuesto del art. 15.1: se minora la base o
  la deuda tributaria.
- `acts_notoriously_artificial_or_improper` — circunstancia a) del art. 15.1.
- `no_relevant_effects_distinct_from_tax_saving` — circunstancia b) del art. 15.1.
- `advisory_committee_favourable_report` — informe previo favorable de la Comisión consultiva del
  art. 159 (art. 15.2).

`LgtSimulation`

- `simulation_exists` — la Administración tributaria ha declarado la simulación en el acto de
  liquidación (art. 16.2).
- `actually_performed_act_covered_by_taxable_event` — el acto efectivamente realizado por las
  partes queda bajo el hecho imponible del tributo (arts. 16.1 y 16.3).

```catala-metadata
declaration enumeration LgtTaxationRegime:
  # Art. 13: la obligación se exige con arreglo a la naturaleza jurídica del hecho, acto o negocio.
  -- DeclaredForm
  -- LegalNatureRequalification
  # Art. 15.3: se exige el tributo aplicando la norma de los actos o negocios usuales o propios.
  -- UsualOrProperActs
  # Art. 16.1: el hecho imponible gravado es el efectivamente realizado por las partes.
  -- ActuallyPerformedAct

declaration scope LgtQualification:
  # Art. 13 LGT: calificación; la forma o denominación de los interesados no altera la exigencia.
  input declared_form_differs_from_legal_nature content boolean
  input validity_defects_affecting_the_act content boolean
  output applicable_taxation_regime content LgtTaxationRegime
  output taxation_follows_legal_nature content boolean
  output declared_denomination_is_binding content boolean
  output validity_defects_are_disregarded content boolean

declaration scope LgtNormConflictApplication:
  # Art. 15.1 LGT: supuesto y circunstancias acumulativas del conflicto en la aplicación de la norma.
  input taxable_event_avoided_totally_or_partially content boolean
  input tax_base_or_tax_debt_reduced content boolean
  input acts_notoriously_artificial_or_improper content boolean
  input no_relevant_effects_distinct_from_tax_saving content boolean
  # Art. 15.2 LGT: informe previo favorable de la Comisión consultiva del art. 159.
  input advisory_committee_favourable_report content boolean
  internal conflict_requirements_met content boolean
  output conflict_in_norm_application_declared content boolean
  output applicable_taxation_regime content LgtTaxationRegime
  output tax_charged_under_usual_or_proper_acts content boolean
  output late_payment_interest_liquidated content boolean
  output penalty_requires_article_206_bis content boolean

declaration scope LgtSimulation:
  # Art. 16 LGT: simulación.
  input simulation_exists content boolean
  input actually_performed_act_covered_by_taxable_event content boolean
  output applicable_taxation_regime content LgtTaxationRegime
  output taxable_event_is_actually_performed_act content boolean
  output late_payment_interest_liquidated content boolean
  output penalty_proceeds content boolean
```

```catala
scope LgtQualification:
  # Art. 13: «Las obligaciones tributarias se exigirán con arreglo a la naturaleza jurídica del
  # hecho, acto o negocio realizado». El mandato no tiene excepción: la exigencia sigue a la
  # naturaleza jurídica del negocio sea cual sea la forma que le hayan dado los interesados.
  definition taxation_follows_legal_nature equals true

  # Art. 13: «cualquiera que sea la forma o denominación que los interesados le hubieran dado».
  # Ninguna denominación de las partes vincula a la Administración tributaria.
  definition declared_denomination_is_binding equals false

  # Art. 13: «y prescindiendo de los defectos que pudieran afectar a su validez». El precepto
  # ordena prescindir de los defectos tanto si existen como si no, así que la salida no consulta
  # `validity_defects_affecting_the_act`: esa entrada es el hecho del llamador que el precepto
  # neutraliza, no una condición.
  definition validity_defects_are_disregarded equals true

  # Art. 13: la forma declarada solo se respeta cuando coincide con la naturaleza jurídica del
  # hecho, acto o negocio; cuando se desvía, la obligación se exige por esa naturaleza
  # (calificación), sin atender a la denominación ni a los defectos de validez.
  definition applicable_taxation_regime equals
    if declared_form_differs_from_legal_nature then LegalNatureRequalification else DeclaredForm
```

```catala
scope LgtNormConflictApplication:
  # Art. 15.1: el supuesto tiene dos miembros unidos por «o» —«se evite total o parcialmente la
  # realización del hecho imponible» y «se minore la base o la deuda tributaria»— y las dos
  # circunstancias de las letras a) y b) se exigen cumulativamente («en los que concurran las
  # siguientes circunstancias»). Ninguna de las cuatro se presume.
  definition conflict_requirements_met equals
    (taxable_event_avoided_totally_or_partially or tax_base_or_tax_debt_reduced) and
      acts_notoriously_artificial_or_improper and
      no_relevant_effects_distinct_from_tax_saving

  # Art. 15.2: «Para que la Administración tributaria pueda declarar el conflicto en la aplicación
  # de la norma tributaria será necesario el previo informe favorable de la Comisión consultiva a
  # que se refiere el artículo 159». Es requisito de la declaración y no del supuesto: el informe
  # no crea el conflicto, solo habilita a declararlo.
  definition conflict_in_norm_application_declared equals
    conflict_requirements_met and advisory_committee_favourable_report

  # Art. 15.3: «se exigirá el tributo aplicando la norma que hubiera correspondido a los actos o
  # negocios usuales o propios o eliminando las ventajas fiscales obtenidas». Las dos vías del
  # precepto son un solo régimen de exigencia; sin conflicto declarado se exige por la forma
  # declarada, que es el punto de partida del art. 13.
  definition applicable_taxation_regime equals
    if conflict_in_norm_application_declared then UsualOrProperActs else DeclaredForm

  # Art. 15.3: la liquidación se practica «aplicando la norma que hubiera correspondido a los
  # actos o negocios usuales o propios o eliminando las ventajas fiscales obtenidas».
  definition tax_charged_under_usual_or_proper_acts equals
    conflict_in_norm_application_declared

  # Art. 15.3: «y se liquidarán intereses de demora». El precepto no condiciona los intereses a
  # nada más que a la liquidación que resulta del conflicto.
  definition late_payment_interest_liquidated equals conflict_in_norm_application_declared

  # Art. 15.3 no menciona sanción: la única vía sancionadora del conflicto en la aplicación de la
  # norma es el art. 206 bis, que modela `W6-SAN-06`.
  definition penalty_requires_article_206_bis equals conflict_in_norm_application_declared
```

```catala
scope LgtSimulation:
  # Art. 16.1: «En los actos o negocios en los que exista simulación, el hecho imponible gravado
  # será el efectivamente realizado por las partes». Sin simulación no hay desplazamiento del
  # hecho imponible y el régimen es el de la forma declarada (art. 13).
  definition applicable_taxation_regime equals
    if simulation_exists then ActuallyPerformedAct else DeclaredForm

  # Art. 16.1: es la regla del precepto, que se activa con la simulación declarada por la
  # Administración tributaria en el acto de liquidación (art. 16.2).
  definition taxable_event_is_actually_performed_act equals simulation_exists

  # Art. 16.3: «En la regularización que proceda como consecuencia de la existencia de simulación
  # se exigirán los intereses de demora». La regularización exige deuda que regularizar: si el acto
  # efectivamente realizado no queda bajo el hecho imponible no se devengan intereses.
  definition late_payment_interest_liquidated equals
    simulation_exists and actually_performed_act_covered_by_taxable_event

  # Art. 16.3: «y, en su caso, la sanción pertinente». La sanción se exige en la misma
  # regularización, con la misma condición de sujeción del acto efectivamente realizado.
  definition penalty_proceeds equals
    simulation_exists and actually_performed_act_covered_by_taxable_event
```
