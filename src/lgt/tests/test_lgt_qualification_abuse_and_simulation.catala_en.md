> Using Lgt_qualification_abuse_and_simulation

# Tests (Coder) — W6-SAN-01 Calificación (art. 13), conflicto en la aplicación de la norma (art. 15) y simulación (art. 16)

Cubre los tres `scope` del módulo: la calificación del art. 13 (`LgtQualification`), el conflicto en
la aplicación de la norma del art. 15 (`LgtNormConflictApplication`) y la simulación del art. 16
(`LgtSimulation`).

Los umbrales del backlog son los valores `true`/`false` de las entradas de hecho, no importes: el
módulo no calcula ninguna magnitud en dinero (`rounding_notes` del ticket), de modo que cada umbral
se prueba en sus dos literales, `false` y `true`, y no hay `$u - 0.01` que probar.

- **Art. 13.** La desviación entre forma declarada y naturaleza jurídica se prueba en `false`
  (`DeclaredForm`) y en `true` (`LegalNatureRequalification`), cruzada con los dos literales de los
  defectos de validez: los tres mandatos del precepto son incondicionales y las salidas
  `taxation_follows_legal_nature`, `declared_denomination_is_binding` y
  `validity_defects_are_disregarded` no cambian con ninguna de las dos entradas.
- **Art. 15.1.** La evitación del hecho imponible y la minoración de la base o de la deuda se prueban
  por separado y juntas: cada miembro del supuesto basta por sí solo (`or`) y ninguno de los dos
  sirve sin las dos circunstancias acumulativas de las letras a) y b).
- **Art. 15.1.a) y b).** La artificiosidad notoria y la ausencia de efectos relevantes se prueban en
  `true` y en `false` sobre un supuesto ya cumplido: basta que falte una de las dos para que no haya
  conflicto.
- **Art. 15.2.** El informe previo favorable de la Comisión consultiva se prueba en `false` y en
  `true` sobre un supuesto cumplido: sin informe no hay declaración, y con él no cambia el régimen
  del art. 15.3.
- **Art. 16.1 y 16.3.** La existencia de simulación y la sujeción del acto efectivamente realizado
  se prueban en sus cuatro combinaciones: la primera desplaza el hecho imponible y las dos juntas
  hacen nacer los intereses de demora y la sanción.

## 1. Calificación (art. 13)

```catala
#[test]
declaration scope Test_W6SAN01_Qualification_Concordant_Without_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

scope Test_W6SAN01_Qualification_Concordant_Without_Defects:
  # Art. 13: la forma declarada coincide con la naturaleza jurídica y no hay defectos de validez;
  # la obligación se exige por la forma declarada y los tres mandatos del precepto se cumplen.
  definition result.declared_form_differs_from_legal_nature equals false
  definition result.validity_defects_affecting_the_act equals false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true
```

```catala
#[test]
declaration scope Test_W6SAN01_Qualification_Concordant_With_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

scope Test_W6SAN01_Qualification_Concordant_With_Defects:
  # Art. 13: «y prescindiendo de los defectos que pudieran afectar a su validez». Con la forma
  # declarada concorde con la naturaleza, los defectos no alteran ninguna de las cuatro salidas.
  definition result.declared_form_differs_from_legal_nature equals false
  definition result.validity_defects_affecting_the_act equals true
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true
```

```catala
#[test]
declaration scope Test_W6SAN01_Qualification_Divergent_Without_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

scope Test_W6SAN01_Qualification_Divergent_Without_Defects:
  # Art. 13: «cualquiera que sea la forma o denominación que los interesados le hubieran dado».
  # La forma se desvía de la naturaleza jurídica y la obligación se exige por la naturaleza.
  definition result.declared_form_differs_from_legal_nature equals true
  definition result.validity_defects_affecting_the_act equals false
  assertion result.applicable_taxation_regime = LegalNatureRequalification
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true
```

```catala
#[test]
declaration scope Test_W6SAN01_Qualification_Divergent_With_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

scope Test_W6SAN01_Qualification_Divergent_With_Defects:
  # Art. 13 en el cruce de los dos hechos: la forma se desvía de la naturaleza y el acto además
  # padece defectos de validez. Ni la desviación ni los defectos cambian el régimen exigible.
  definition result.declared_form_differs_from_legal_nature equals true
  definition result.validity_defects_affecting_the_act equals true
  assertion result.applicable_taxation_regime = LegalNatureRequalification
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true
```

## 2. Conflicto en la aplicación de la norma (art. 15)

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_No_Requirements_No_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_No_Requirements_No_Report:
  # Art. 15.1: sin ninguno de los dos miembros del supuesto ni las circunstancias a) y b) no hay
  # conflicto, y sin conflicto el tributo se exige por la forma declarada (art. 13).
  definition result.taxable_event_avoided_totally_or_partially equals false
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Avoidance_Alone_Is_Not_Enough:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Avoidance_Alone_Is_Not_Enough:
  # Art. 15.1: el primer miembro del supuesto, solo, no basta; el precepto exige que concurran
  # las circunstancias de las letras a) y b).
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Minoration_Alone_Is_Not_Enough:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Minoration_Alone_Is_Not_Enough:
  # Art. 15.1: el segundo miembro del supuesto, solo, tampoco basta: «se minore la base o la deuda
  # tributaria» es la mitad del supuesto, no el supuesto entero.
  definition result.taxable_event_avoided_totally_or_partially equals false
  definition result.tax_base_or_tax_debt_reduced equals true
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Avoidance_Without_No_Relevant_Effects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Avoidance_Without_No_Relevant_Effects:
  # Art. 15.1.a) y b): con el primer miembro del supuesto y la artificiosidad notoria, si de la
  # utilización sí resultan efectos relevantes distintos del ahorro fiscal no hay conflicto.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Avoidance_Without_Artificiality:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Avoidance_Without_Artificiality:
  # Art. 15.1.a) y b): con el primer miembro del supuesto y la ausencia de efectos relevantes, si
  # los actos no son notoriamente artificiosos ni impropios tampoco hay conflicto.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Requirements_Met_Without_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Requirements_Met_Without_Report:
  # Art. 15.2: el supuesto del apartado 1 está cumplido por la vía de evitar el hecho imponible,
  # pero sin el previo informe favorable de la Comisión consultiva la Administración no puede
  # declarar el conflicto y el tributo se sigue exigiendo por la forma declarada.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Declared_By_Avoidance_With_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Declared_By_Avoidance_With_Report:
  # Art. 15.2 y 15.3: con el supuesto cumplido por la vía de evitar el hecho imponible y el
  # informe favorable, el conflicto se declara, el tributo se exige aplicando la norma de los
  # actos usuales o propios, se liquidan intereses de demora y la sanción exige el art. 206 bis.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = true
  assertion result.applicable_taxation_regime = UsualOrProperActs
  assertion result.tax_charged_under_usual_or_proper_acts = true
  assertion result.late_payment_interest_liquidated = true
  assertion result.penalty_requires_article_206_bis = true
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Declared_By_Minoration_With_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Declared_By_Minoration_With_Report:
  # Art. 15.1: el segundo miembro del supuesto basta por sí solo («o se minore la base o la deuda
  # tributaria») cuando concurren las letras a) y b) y hay informe favorable del apartado 2.
  definition result.taxable_event_avoided_totally_or_partially equals false
  definition result.tax_base_or_tax_debt_reduced equals true
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = true
  assertion result.applicable_taxation_regime = UsualOrProperActs
  assertion result.tax_charged_under_usual_or_proper_acts = true
  assertion result.late_payment_interest_liquidated = true
  assertion result.penalty_requires_article_206_bis = true
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Both_Limbs_Without_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Both_Limbs_Without_Report:
  # Art. 15.1 y 15.2: los dos miembros del supuesto y las dos circunstancias están cumplidos, pero
  # el informe previo favorable del apartado 2 sigue siendo necesario para declarar el conflicto.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals true
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Both_Limbs_With_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Both_Limbs_With_Report:
  # Art. 15.1 a 15.3: las cinco entradas en `true`. Los dos miembros del supuesto conviven, las
  # dos circunstancias se cumplen y el informe habilita la declaración del conflicto.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals true
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = true
  assertion result.applicable_taxation_regime = UsualOrProperActs
  assertion result.tax_charged_under_usual_or_proper_acts = true
  assertion result.late_payment_interest_liquidated = true
  assertion result.penalty_requires_article_206_bis = true
```

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_Only_Artificiality_Without_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_Only_Artificiality_Without_Report:
  # Art. 15.1: ninguna de las dos mitades del supuesto se cumple, aunque la artificiosidad notoria
  # y la ausencia de efectos relevantes sí concurran y haya informe favorable.
  definition result.taxable_event_avoided_totally_or_partially equals false
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

## 3. Simulación (art. 16)

```catala
#[test]
declaration scope Test_W6SAN01_Simulation_None_Not_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

scope Test_W6SAN01_Simulation_None_Not_Covered:
  # Art. 16.1: sin simulación no hay desplazamiento del hecho imponible y el régimen es el de la
  # forma declarada del art. 13. Sin acto efectivamente realizado bajo el hecho imponible no hay
  # regularización, y el art. 16.3 no exige ni intereses ni sanción.
  definition result.simulation_exists equals false
  definition result.actually_performed_act_covered_by_taxable_event equals false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.taxable_event_is_actually_performed_act = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_proceeds = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Simulation_None_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

scope Test_W6SAN01_Simulation_None_Covered:
  # Art. 16.1 y 16.3: que el acto declarado quede bajo el hecho imponible no convierte el negocio
  # en simulado; sin la declaración del art. 16.2 no hay desplazamiento ni regularización.
  definition result.simulation_exists equals false
  definition result.actually_performed_act_covered_by_taxable_event equals true
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.taxable_event_is_actually_performed_act = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_proceeds = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Simulation_Exists_Not_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

scope Test_W6SAN01_Simulation_Exists_Not_Covered:
  # Art. 16.1: existe simulación y el hecho imponible gravado es el efectivamente realizado por
  # las partes; si ese acto no queda bajo el hecho imponible no hay cuota que regularizar y el
  # art. 16.3 no puede exigir intereses ni sanción.
  definition result.simulation_exists equals true
  definition result.actually_performed_act_covered_by_taxable_event equals false
  assertion result.applicable_taxation_regime = ActuallyPerformedAct
  assertion result.taxable_event_is_actually_performed_act = true
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_proceeds = false
```

```catala
#[test]
declaration scope Test_W6SAN01_Simulation_Exists_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

scope Test_W6SAN01_Simulation_Exists_Covered:
  # Art. 16.1 y 16.3: existe simulación declarada y el acto efectivamente realizado queda bajo el
  # hecho imponible; la regularización exige los intereses de demora y, en su caso, la sanción.
  definition result.simulation_exists equals true
  definition result.actually_performed_act_covered_by_taxable_event equals true
  assertion result.applicable_taxation_regime = ActuallyPerformedAct
  assertion result.taxable_event_is_actually_performed_act = true
  assertion result.late_payment_interest_liquidated = true
  assertion result.penalty_proceeds = true
```
