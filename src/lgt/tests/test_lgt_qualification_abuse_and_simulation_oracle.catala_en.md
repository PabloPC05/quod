> Using Lgt_qualification_abuse_and_simulation

# Tests (Oracle) — W6-SAN-01 Calificación (art. 13), conflicto en la aplicación de la norma (art. 15) y simulación (art. 16)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículos 13 (líneas 390-392), 15 (398-412) y 16
(414-420).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`86d276061d87911b58c88022293d4ab5eec57c79e67a10ded61f7f091dc74c85`. Los tres *scopes* del ticket
son `LgtQualification`, `LgtNormConflictApplication` y `LgtSimulation`, y todos los escenarios de
este fichero se declaran con el prefijo `Test_W6SAN01_`.

## 0. Texto fijado que se aplica

```text
###### Artículo 13. Calificación.

Las obligaciones tributarias se exigirán con arreglo a la naturaleza jurídica del hecho, acto o negocio realizado, cualquiera que sea la forma o denominación que los interesados le hubieran dado, y prescindiendo de los defectos que pudieran afectar a su validez.
```

```text
###### Artículo 15. Conflicto en la aplicación de la norma tributaria.

1\. Se entenderá que existe conflicto en la aplicación de la norma tributaria cuando se evite total o parcialmente la realización del hecho imponible o se minore la base o la deuda tributaria mediante actos o negocios en los que concurran las siguientes circunstancias:

a) Que, individualmente considerados o en su conjunto, sean notoriamente artificiosos o impropios para la consecución del resultado obtenido.

b) Que de su utilización no resulten efectos jurídicos o económicos relevantes, distintos del ahorro fiscal y de los efectos que se hubieran obtenido con los actos o negocios usuales o propios.

2\. Para que la Administración tributaria pueda declarar el conflicto en la aplicación de la norma tributaria será necesario el previo informe favorable de la Comisión consultiva a que se refiere el artículo 159 de esta ley.

3\. En las liquidaciones que se realicen como resultado de lo dispuesto en este artículo se exigirá el tributo aplicando la norma que hubiera correspondido a los actos o negocios usuales o propios o eliminando las ventajas fiscales obtenidas, y se liquidarán intereses de demora.

<small>Se modifica el apartado 3 por el art. único.3 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#aunico](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>

<small>Téngase en cuenta para su aplicación la disposición transitoria única.1 de la citada Ley.</small>
```

```text
###### Artículo 16. Simulación.

1\. En los actos o negocios en los que exista simulación, el hecho imponible gravado será el efectivamente realizado por las partes.

2\. La existencia de simulación será declarada por la Administración tributaria en el correspondiente acto de liquidación, sin que dicha calificación produzca otros efectos que los exclusivamente tributarios.

3\. En la regularización que proceda como consecuencia de la existencia de simulación se exigirán los intereses de demora y, en su caso, la sanción pertinente.
```

## 1. Por qué este fichero no trae importes, listas ni fechas

Los tres *scopes* del ticket reciben y devuelven **solo booleanos** y el constructor
`LgtTaxationRegime`: ni un `money`, ni un `decimal`, ni una `date`, ni una lista. Por eso:

- No hay fronteras `u - 0.01`, `u`, `u + 0.01` que probar: los `boundary_thresholds` del ticket son
  condiciones booleanas, y la frontera de un booleano se prueba con sus dos literales, `true` y
  `false`, que es lo que recorre este fichero (cada condición de los arts. 13, 15.1.a, 15.1.b,
  15.2 y 16 aparece al menos una vez en cada valor).
- `edge_classes` del ticket está vacío y `edge_classes_strict: true` no añade nada: no hay importe
  negativo, ni divisor, ni lista de cero o un elemento, ni fecha que acotar. El importe negativo,
  el `$0` de un divisor y el 29 de febrero no existen como entradas de este módulo.
- No hay redondeo: ningún campo es un importe. La cadena del art. 15.3 y del art. 16.3 se publica
  como booleanos de consecuencia (si se exige el tributo por los actos usuales, si se liquidan
  intereses), no como cuotas.
- Los artículos 13, 15 y 16 no contienen ningún `label` ni ninguna `exception`: la LGT no hace
  prevalecer aquí un precepto sobre otro con una cadena de excepciones. Lo único que se parece a
  una prelación es el informe previo del art. 15.2, que no desplaza al supuesto sino que condiciona
  la **declaración** del conflicto, y se prueba en los casos `C4`, `C9` y `C10`.

## 2. `LgtQualification` — art. 13: la calificación no la fija la forma

El art. 13 tiene una sola regla y tres consecuencias que no admiten excepción:

1. «se exigirán con arreglo a la **naturaleza jurídica** del hecho, acto o negocio realizado»: la
   exigencia sigue a la naturaleza, siempre (`taxation_follows_legal_nature = true`).
2. «**cualquiera que sea la forma o denominación** que los interesados le hubieran dado»: lo que
   declaren los interesados no obliga a la Administración (`declared_denomination_is_binding =
   false`), ni cuando coincide ni cuando discrepa.
3. «y **prescindiendo de los defectos** que pudieran afectar a su validez»: la validez civil del
   acto es indiferente para la calificación (`validity_defects_are_disregarded = true`), con
   defectos y sin ellos.

El único campo que depende de las entradas es `applicable_taxation_regime`: si la forma declarada
**coincide** con la naturaleza jurídica, no hay nada que recalificar y el régimen es el de la forma
declarada (`DeclaredForm`); si **discrepa**, la exigencia se hace con arreglo a la naturaleza y el
régimen es `LegalNatureRequalification`. Es la lectura literal de «cualquiera que sea la forma»: la
discrepancia es la que activa la recalificación, no un cambio de sujeto ni de importe.

| Caso | `declared_form_differs_from_legal_nature` | `validity_defects_affecting_the_act` | `applicable_taxation_regime` | `taxation_follows_legal_nature` | `declared_denomination_is_binding` | `validity_defects_are_disregarded` | Precepto |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| `Q1` | `false` | `false` | `DeclaredForm` | `true` | `false` | `true` | 13, forma = naturaleza |
| `Q2` | `true` | `false` | `LegalNatureRequalification` | `true` | `false` | `true` | 13, «cualquiera que sea la forma» |
| `Q3` | `false` | `true` | `DeclaredForm` | `true` | `false` | `true` | 13, «prescindiendo de los defectos» |
| `Q4` | `true` | `true` | `LegalNatureRequalification` | `true` | `false` | `true` | 13, los dos incisos a la vez |

Las cuatro combinaciones de los dos booleanos de entrada se agotan en la tabla: la validez defectuosa
no altera el régimen (Q1 = Q3 y Q2 = Q4) y la discrepancia sí (Q1 = Q3 ≠ Q2 = Q4).

```catala
#[test]
declaration scope Test_W6SAN01_Qualification_Form_Matches_Nature_No_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

#[test]
declaration scope Test_W6SAN01_Qualification_Form_Differs_No_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

#[test]
declaration scope Test_W6SAN01_Qualification_Form_Matches_Nature_With_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

#[test]
declaration scope Test_W6SAN01_Qualification_Form_Differs_With_Defects:
  output result scope Lgt_qualification_abuse_and_simulation.LgtQualification

scope Test_W6SAN01_Qualification_Form_Matches_Nature_No_Defects:
  # Q1: la forma declarada agota la naturaleza jurídica del negocio.
  definition result.declared_form_differs_from_legal_nature equals false
  definition result.validity_defects_affecting_the_act equals false
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true

scope Test_W6SAN01_Qualification_Form_Differs_No_Defects:
  # Q2: «cualquiera que sea la forma o denominación que los interesados le hubieran dado».
  definition result.declared_form_differs_from_legal_nature equals true
  definition result.validity_defects_affecting_the_act equals false
  assertion result.applicable_taxation_regime = LegalNatureRequalification
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true

scope Test_W6SAN01_Qualification_Form_Matches_Nature_With_Defects:
  # Q3: «prescindiendo de los defectos que pudieran afectar a su validez».
  definition result.declared_form_differs_from_legal_nature equals false
  definition result.validity_defects_affecting_the_act equals true
  assertion result.applicable_taxation_regime = DeclaredForm
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true

scope Test_W6SAN01_Qualification_Form_Differs_With_Defects:
  # Q4: los dos incisos del art. 13 a la vez; el defecto no rehabilita la forma declarada.
  definition result.declared_form_differs_from_legal_nature equals true
  definition result.validity_defects_affecting_the_act equals true
  assertion result.applicable_taxation_regime = LegalNatureRequalification
  assertion result.taxation_follows_legal_nature = true
  assertion result.declared_denomination_is_binding = false
  assertion result.validity_defects_are_disregarded = true
```

## 3. `LgtNormConflictApplication` — art. 15: supuesto acumulativo, informe previo y consecuencias

El art. 15.1 tiene **un supuesto disyuntivo** y **dos circunstancias acumulativas**:

- Supuesto: «cuando **se evite** total o parcialmente la realización del hecho imponible **o se
  minore** la base o la deuda tributaria». Son dos ramas unidas por «o»: basta una. Que la evitación
  sea total o parcial no se distingue —el precepto las iguala expresamente— y por eso las dos
  entradas son booleanos.
- Circunstancia a): «sean **notoriamente artificiosos o impropios** para la consecución del
  resultado obtenido».
- Circunstancia b): «**no resulten efectos** jurídicos o económicos **relevantes**, distintos del
  ahorro fiscal y de los efectos que se hubieran obtenido con los actos o negocios usuales o
  propios». La entrada `no_relevant_effects_distinct_from_tax_saving` ya lleva la negación dentro
  del nombre: `true` significa que **no** hay efectos relevantes distintos, que es lo que el
  precepto exige para que concurra la circunstancia. `false` significa que sí los hay, y entonces la
  circunstancia no concurre.

«mediante actos o negocios en los que **concurran las siguientes circunstancias**»: las dos, no una.
La conjunción es `(rama del supuesto) and (a) and (b)`.

El art. 15.2 no describe el supuesto, sino la **declaración**: «Para que la Administración tributaria
pueda **declarar** el conflicto … será necesario el previo informe favorable de la Comisión
consultiva». Por eso el informe entra en la conjunción de `conflict_in_norm_application_declared` y
no en el supuesto: con las dos circunstancias y una rama del supuesto pero sin informe, no hay
declaración (C4, C9, C10) y tampoco hay consecuencias del art. 15.3, porque el apartado 3 habla de
«las liquidaciones que se realicen **como resultado de lo dispuesto en este artículo**» y sin
declaración no hay liquidación de resultado.

El art. 15.3 fija las consecuencias, y solo para el conflicto declarado:

- `tax_charged_under_usual_or_proper_acts = true` y `applicable_taxation_regime = UsualOrProperActs`:
  «se exigirá el tributo aplicando la norma que hubiera correspondido a los actos o negocios usuales
  o propios o eliminando las ventajas fiscales obtenidas».
- `late_payment_interest_liquidated = true`: «**y se liquidarán intereses de demora**». El precepto
  no lo condiciona a nada más.
- `penalty_requires_article_206_bis = true` **solo** cuando el conflicto se declara (C5, C6 y C7).
  El art. 15.3 no menciona ninguna sanción: exige el tributo por los actos usuales y liquida
  intereses, y nada más. El título sancionador del conflicto es el art. 206 bis, que modela
  `W6-SAN-06`, así que la cuestión «¿hace falta el art. 206 bis para sancionar?» solo se plantea
  cuando el art. 15 ha producido la liquidación que puede sancionarse. Sin conflicto declarado
  (C1, C2, C3, C4, C8, C9 y C10) no hay sanción que exigir y la salida es `false`: afirmar ahí la
  necesidad del art. 206 bis sería predicar una necesidad de algo que no existe.

| Caso | Evitación | Minoración | a) artificioso | b) sin efectos | Informe 15.2 | Declarado | Régimen | Tributo por actos usuales | Intereses | Sanción vía 206 bis |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| `C1` | `false` | `false` | `false` | `false` | `false` | `false` | — | `false` | `false` | `false` |
| `C2` | `true` | `false` | `false` | `false` | `false` | `false` | — | `false` | `false` | `false` |
| `C3` | `false` | `true` | `false` | `false` | `false` | `false` | — | `false` | `false` | `false` |
| `C4` | `true` | `false` | `true` | `true` | `false` | `false` | — | `false` | `false` | `false` |
| `C5` | `true` | `false` | `true` | `true` | `true` | `true` | `UsualOrProperActs` | `true` | `true` | `true` |
| `C6` | `false` | `true` | `true` | `true` | `true` | `true` | `UsualOrProperActs` | `true` | `true` | `true` |
| `C7` | `true` | `true` | `true` | `true` | `true` | `true` | `UsualOrProperActs` | `true` | `true` | `true` |
| `C8` | `true` | `true` | `false` | `true` | `true` | `false` | — | `false` | `false` | `false` |
| `C9` | `true` | `true` | `true` | `false` | `true` | `false` | — | `false` | `false` | `false` |
| `C10` | `false` | `false` | `true` | `true` | `true` | `false` | — | `false` | `false` | `false` |

Cada renglón se deduce del texto, no de los demás:

- **C1**: no hay supuesto ni circunstancias; nada del art. 15 se mueve.
- **C2 y C3**: hay una rama del supuesto, pero faltan las dos circunstancias acumulativas del
  art. 15.1, así que no hay conflicto. C2 prueba la rama de la evitación y C3 la de la minoración.
- **C4**: supuesto + a) + b) sin informe del art. 15.2: el supuesto está, la **declaración** no
  puede hacerse.
- **C5**: rama de la evitación con todo lo demás; es el caso completo del art. 15.1 y 15.3.
- **C6**: rama de la minoración con todo lo demás; mismo resultado por la «o» del art. 15.1.
- **C7**: las dos ramas a la vez; mismo resultado (la disyunción no se refuerza).
- **C8**: falta la circunstancia a): los actos no son «notoriamente artificiosos o impropios».
- **C9**: falta la circunstancia b): hay efectos relevantes distintos del ahorro fiscal.
- **C10**: están las dos circunstancias y el informe, pero no hay ninguna rama del supuesto: sin
  evitación ni minoración no hay conflicto, porque el supuesto no es una circunstancia más.
- **Sanción en C1 a C4 y C8 a C10**: el art. 15 no llega a declarar conflicto, así que no hay
  liquidación del apartado 3 que pueda sancionarse y `penalty_requires_article_206_bis` vale
  `false`. La columna «Sanción vía 206 bis» no mide si existe una sanción, sino si para imponerla
  hay que pasar por el art. 206 bis: sin conflicto declarado no hay nada que imponer. Los tres
  casos con conflicto (C5, C6 y C7) sí llevan el art. 206 bis como único título sancionador
  posible, porque el art. 15.3 no tipifica ninguna infracción.

El régimen `UsualOrProperActs` se afirma solo en los tres casos en que el art. 15.3 se aplica; en los
casos sin conflicto el precepto no dice qué régimen queda y este fichero no lo inventa (queda como
duda en el cierre del Oracle).

```catala
#[test]
declaration scope Test_W6SAN01_Conflict_No_Requirements_Met:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Avoided_Taxable_Event_Only:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Reduced_Base_Only:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Requirements_Met_Without_Advisory_Report:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Avoided_Taxable_Event_Declared:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Reduced_Base_Declared:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Both_Limbs_Declared:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Acts_Not_Artificial:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Relevant_Effects_Exist:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

#[test]
declaration scope Test_W6SAN01_Conflict_Circumstances_Without_Limb:
  output result scope Lgt_qualification_abuse_and_simulation.LgtNormConflictApplication

scope Test_W6SAN01_Conflict_No_Requirements_Met:
  # C1: ni supuesto ni circunstancias ni informe; el art. 15 no se mueve.
  definition result.taxable_event_avoided_totally_or_partially equals false
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false

scope Test_W6SAN01_Conflict_Avoided_Taxable_Event_Only:
  # C2: rama del supuesto («se evite … el hecho imponible») sin las circunstancias a) y b).
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false

scope Test_W6SAN01_Conflict_Reduced_Base_Only:
  # C3: rama del supuesto («se minore la base o la deuda») sin las circunstancias.
  definition result.taxable_event_avoided_totally_or_partially equals false
  definition result.tax_base_or_tax_debt_reduced equals true
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false

scope Test_W6SAN01_Conflict_Requirements_Met_Without_Advisory_Report:
  # C4: supuesto y circunstancias concurren, pero falta el informe previo del art. 15.2, que
  # condiciona la declaración y con ella la liquidación del art. 15.3.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals false
  assertion result.conflict_in_norm_application_declared = false
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false

scope Test_W6SAN01_Conflict_Avoided_Taxable_Event_Declared:
  # C5: el caso completo del art. 15.1 por la rama de la evitación del hecho imponible.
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

scope Test_W6SAN01_Conflict_Reduced_Base_Declared:
  # C6: el caso completo del art. 15.1 por la rama de la minoración de la base o de la deuda.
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

scope Test_W6SAN01_Conflict_Both_Limbs_Declared:
  # C7: las dos ramas del supuesto («o» no se refuerza) con las circunstancias y el informe.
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

scope Test_W6SAN01_Conflict_Acts_Not_Artificial:
  # C8: falta la circunstancia a) del art. 15.1: los actos no son notoriamente artificiosos.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals true
  definition result.acts_notoriously_artificial_or_improper equals false
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = false
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false

scope Test_W6SAN01_Conflict_Relevant_Effects_Exist:
  # C9: falta la circunstancia b) del art. 15.1: la utilización sí produce efectos relevantes
  # distintos del ahorro fiscal, así que `no_relevant_effects_distinct_from_tax_saving` es `false`.
  definition result.taxable_event_avoided_totally_or_partially equals true
  definition result.tax_base_or_tax_debt_reduced equals true
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals false
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = false
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false

scope Test_W6SAN01_Conflict_Circumstances_Without_Limb:
  # C10: hay circunstancias a) y b) y hay informe, pero no se evita el hecho imponible ni se
  # minora la base o la deuda: falta el supuesto del art. 15.1.
  definition result.taxable_event_avoided_totally_or_partially equals false
  definition result.tax_base_or_tax_debt_reduced equals false
  definition result.acts_notoriously_artificial_or_improper equals true
  definition result.no_relevant_effects_distinct_from_tax_saving equals true
  definition result.advisory_committee_favourable_report equals true
  assertion result.conflict_in_norm_application_declared = false
  assertion result.tax_charged_under_usual_or_proper_acts = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_requires_article_206_bis = false
```

## 4. `LgtSimulation` — art. 16: el hecho imponible es el acto efectivamente realizado

El art. 16.1 es condicional —«**En los actos o negocios en los que exista simulación**»— y su
consecuencia es cerrada: «el hecho imponible gravado será **el efectivamente realizado** por las
partes». De ahí que `taxable_event_is_actually_performed_act` siga a `simulation_exists` y no a la
sujeción del acto real: la regla de calificación se dispara con la simulación, haya o no deuda que
regularizar.

El art. 16.3 tiene dos requisitos acumulativos en su propia dicción: «**En la regularización que
proceda como consecuencia de la existencia de simulación**» —sin simulación no hay regularización del
art. 16— y la regularización ha de existir, lo que exige que el acto efectivamente realizado quede
bajo el hecho imponible (si no, no hay cuota que regularizar). Solo entonces «se exigirán los
intereses de demora y, en su caso, la sanción pertinente». Por eso `late_payment_interest_liquidated`
y `penalty_proceeds` valen `true` únicamente en el caso en que concurren las dos entradas.

El «en su caso» del art. 16.3 no es una condición que este módulo pueda evaluar: remite a la
graduación y a los arts. 183 y siguientes, que no son de este ticket. Lo que el art. 16 aporta es que
la sanción **procede** cuando hay simulación declarada y acto real sujeto; su importe y sus
reducciones quedan fuera.

| Caso | `simulation_exists` | `actually_performed_act_covered_by_taxable_event` | `applicable_taxation_regime` | `taxable_event_is_actually_performed_act` | `late_payment_interest_liquidated` | `penalty_proceeds` |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: |
| `S1` | `false` | `false` | — | `false` | `false` | `false` |
| `S2` | `false` | `true` | — | `false` | `false` | `false` |
| `S3` | `true` | `false` | — | `true` | `false` | `false` |
| `S4` | `true` | `true` | `ActuallyPerformedAct` | `true` | `true` | `true` |

- **S1** y **S2**: sin simulación no se aplica el art. 16 en ninguna de sus ramas; que el acto real
  quede o no bajo el hecho imponible no cambia nada, porque la regularización del art. 16.3 es «como
  consecuencia de la existencia de simulación».
- **S3**: hay simulación y el acto efectivamente realizado **no** queda bajo el hecho imponible: la
  calificación del art. 16.1 se produce igual (`true`), pero no hay regularización y por tanto ni
  intereses ni sanción del art. 16.3.
- **S4**: las dos condiciones del art. 16.3 concurren: intereses de demora y sanción pertinente.

```catala
#[test]
declaration scope Test_W6SAN01_Simulation_None_Act_Not_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

#[test]
declaration scope Test_W6SAN01_Simulation_None_Act_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

#[test]
declaration scope Test_W6SAN01_Simulation_Exists_Act_Not_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

#[test]
declaration scope Test_W6SAN01_Simulation_Exists_Act_Covered:
  output result scope Lgt_qualification_abuse_and_simulation.LgtSimulation

scope Test_W6SAN01_Simulation_None_Act_Not_Covered:
  # S1: sin simulación el art. 16 no se aplica en ninguna de sus ramas.
  definition result.simulation_exists equals false
  definition result.actually_performed_act_covered_by_taxable_event equals false
  assertion result.taxable_event_is_actually_performed_act = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_proceeds = false

scope Test_W6SAN01_Simulation_None_Act_Covered:
  # S2: el acto real queda bajo el hecho imponible, pero no hay simulación declarada (art. 16.2),
  # así que tampoco hay regularización del art. 16.3.
  definition result.simulation_exists equals false
  definition result.actually_performed_act_covered_by_taxable_event equals true
  assertion result.taxable_event_is_actually_performed_act = false
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_proceeds = false

scope Test_W6SAN01_Simulation_Exists_Act_Not_Covered:
  # S3: art. 16.1 (el hecho imponible es el acto efectivamente realizado) sin regularización
  # posible: el acto real no queda bajo el hecho imponible.
  definition result.simulation_exists equals true
  definition result.actually_performed_act_covered_by_taxable_event equals false
  assertion result.taxable_event_is_actually_performed_act = true
  assertion result.late_payment_interest_liquidated = false
  assertion result.penalty_proceeds = false

scope Test_W6SAN01_Simulation_Exists_Act_Covered:
  # S4: art. 16.1 y 16.3 completos: acto real sujeto al tributo, intereses de demora y sanción.
  definition result.simulation_exists equals true
  definition result.actually_performed_act_covered_by_taxable_event equals true
  assertion result.taxable_event_is_actually_performed_act = true
  assertion result.applicable_taxation_regime = ActuallyPerformedAct
  assertion result.late_payment_interest_liquidated = true
  assertion result.penalty_proceeds = true
```
