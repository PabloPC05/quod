> Using Lgt_penalty_failure_to_pay
> Using Lgt_penalty_common_rules

# Tests (Oracle) — W6-SAN-03 Dejar de ingresar la deuda tributaria de una autoliquidación (art. 191)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2).
Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 191 en las líneas 3816-3864.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`3cbc91f75239703f79af7198b9b3f91a85347925b149a61d68566e58d893879b`. Todos los escenarios de este
fichero se declaran con el prefijo `Test_W6SAN03_` y consumen el único *scope* del ticket,
`LgtPenaltyFailureToPay`. La enumeración de clases es la de `Lgt_penalty_common_rules`
(`LgtInfringementClass`: `Minor`, `Serious`, `VerySerious`), que es el módulo del que depende este
ticket según `docs/wave6_backlog/lgt_sanciones.json` (`depends_on: ["W6-SAN-02"]`).

## 0. Texto fijado que se aplica

```text
###### Artículo 191. Infracción tributaria por dejar de ingresar la deuda tributaria que debiera resultar de una autoliquidación.

1\. Constituye infracción tributaria dejar de ingresar dentro del plazo establecido en la normativa de cada tributo la totalidad o parte de la deuda tributaria que debiera resultar de la correcta autoliquidación del tributo, salvo que se regularice con arreglo al artículo 27 o proceda la aplicación del párrafo b) del apartado 1 del artículo 161, ambos de esta ley.

También constituye infracción tributaria la falta de ingreso total o parcial de la deuda tributaria de los socios, herederos, comuneros o partícipes derivada de las cantidades no atribuidas o atribuidas incorrectamente por las entidades en atribución de rentas.

La infracción tributaria prevista en este artículo será leve, grave o muy grave de acuerdo con lo dispuesto en los apartados siguientes.

La base de la sanción será la cuantía no ingresada en la autoliquidación como consecuencia de la comisión de la infracción.

2\. La infracción tributaria será leve cuando la base de la sanción sea inferior o igual a 3.000 euros o, siendo superior, no exista ocultación.

La infracción no será leve, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, aunque ello no sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento de la base de la sanción.

c) Cuando se hayan dejado de ingresar cantidades retenidas o que se hubieran debido retener o ingresos a cuenta.

La sanción por infracción leve consistirá en multa pecuniaria proporcional del 50 por ciento.

3\. La infracción será grave cuando la base de la sanción sea superior a 3.000 euros y exista ocultación.

La infracción también será grave, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, sin que ello sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento e inferior o igual al 50 por ciento de la base de la sanción.

c) Cuando se hayan dejado de ingresar cantidades retenidas o que se hubieran debido retener o ingresos a cuenta, siempre que las retenciones practicadas y no ingresadas, y los ingresos a cuenta repercutidos y no ingresados, representen un porcentaje inferior o igual al 50 por ciento del importe de la base de la sanción.

La utilización de medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave.

La sanción por infracción grave consistirá en multa pecuniaria proporcional del 50 al 100 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

4\. La infracción será muy grave cuando se hubieran utilizado medios fraudulentos.

La infracción también será muy grave, aunque no se hubieran utilizado medios fraudulentos, cuando se hubieran dejado de ingresar cantidades retenidas o que se hubieran debido retener o ingresos a cuenta, siempre que las retenciones practicadas y no ingresadas, y los ingresos a cuenta repercutidos y no ingresados, representen un porcentaje superior al 50 por ciento del importe de la base de la sanción.

La sanción por infracción muy grave consistirá en multa pecuniaria proporcional del 100 al 150 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

5\. Cuando el obligado tributario hubiera obtenido indebidamente una devolución y como consecuencia de la regularización practicada procediera la imposición de una sanción de las reguladas en este artículo, se entenderá que la cuantía no ingresada es el resultado de adicionar al importe de la devolución obtenida indebidamente la cuantía total que hubiera debido ingresarse en la autoliquidación y que el perjuicio económico es del 100 por ciento.

En estos supuestos, no será sancionable la infracción a la que se refiere el artículo 193 de esta ley, consistente en obtener indebidamente una devolución.

6\. No obstante lo dispuesto en los apartados anteriores, siempre constituirá infracción leve la falta de ingreso en plazo de tributos o pagos a cuenta que hubieran sido incluidos o regularizados por el mismo obligado tributario en una autoliquidación presentada con posterioridad sin cumplir los requisitos establecidos en el apartado 4 del artículo 27 de esta ley para la aplicación de los recargos por declaración extemporánea sin requerimiento previo.

Lo previsto en este apartado no será aplicable cuando la autoliquidación presentada incluya ingresos correspondientes a conceptos y períodos impositivos respecto a los que se hubiera notificado previamente un requerimiento de la Administración tributaria.
```

Las comparaciones de este precepto traducen «**inferior o igual**» con `<=` y «**superior**» con `>`
(ADR 003 §1.1 y §1.2): el valor exactamente igual al umbral pertenece al tramo inferior. Los dos
cocientes del artículo —la incidencia de la llevanza incorrecta (191.2.b y 191.3.b) y el porcentaje de
retenciones e ingresos a cuenta no ingresados (191.3.c y 191.4)— se comparan en `decimal`, no en
`money`, para que la proporción no redondee a céntimos antes de compararse (ADR 003 §3.a y §3.c.1).
Con base de la sanción igual a `$0.00` el cociente de retenciones no está definido (`Absent`, ADR 003
§3.e.4) y el llamador no puede invocar el supuesto (ADR 003 §4.4), así que todos los escenarios de
base cero de este fichero entregan `$0.00` en las retenciones.

## 1. La base de la sanción: art. 191.1, párrafo cuarto, y art. 191.5

Dos reglas, y la segunda sustituye a la primera:

1. Regla general (191.1, párrafo cuarto): «La base de la sanción será la cuantía no ingresada en la
   autoliquidación como consecuencia de la comisión de la infracción», es decir,
   `sanction_base = unpaid_amount`.
2. Regla de la devolución (191.5): «Cuando el obligado tributario hubiera obtenido indebidamente una
   devolución […] se entenderá que la cuantía no ingresada es el resultado de adicionar al importe de
   la devolución obtenida indebidamente la cuantía total que hubiera debido ingresarse en la
   autoliquidación», es decir, `sanction_base = refund_improperly_obtained +
   total_amount_that_should_have_been_paid`.

El supuesto exige que se **haya obtenido** una devolución: con devolución de `$0.00` no hay devolución
obtenida y rige la regla general; con `$0.01` ya hay devolución y la base es la suma, ignorando
`unpaid_amount`, porque el precepto dice «se entenderá que la cuantía no ingresada es el resultado de
adicionar…» y no «se sumará además». Las dos consecuencias del 191.5 acompañan a la suma: «el
perjuicio económico es del 100 por ciento» y «no será sancionable la infracción a la que se refiere el
artículo 193».

| Caso | `unpaid_amount` | `refund` | `total_should` | Base a mano | `economic_damage` | `article_193_excluded` |
| :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| `Base_Equals_Unpaid` | `$1,000.00` | `$0.00` | `$3,000.00` | `$1,000.00` (regla general) | `false` | `false` |
| `Base_Refund_One_Cent` | `$9,999.99` | `$0.01` | `$2,000.00` | `0,01 + 2.000,00 = $2,000.01` | `true` | `true` |
| `Base_Refund_Grave` | `$0.00` | `$2,000.00` | `$2,000.00` | `2.000,00 + 2.000,00 = $4,000.00` | `true` | `true` |
| `Base_Refund_Negative_Total` | `$0.00` | `$1,000.00` | `-$500.00` | `1.000,00 + (−500,00) = $500.00` | `true` | `true` |

`Base_Equals_Unpaid` lleva `total_amount_that_should_have_been_paid` de `$3,000.00` a propósito: sin
devolución obtenida, esa cuantía no entra en la base (si entrara, la base sería `$4,000.00` y la clase
grave por ocultación del caso siguiente no sería la única diferencia observable).

```catala
#[test]
declaration scope Test_W6SAN03_Base_Equals_Unpaid:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Base_Equals_Unpaid:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $3,000.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Base_Refund_One_Cent:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Base_Refund_One_Cent:
  definition result.unpaid_amount equals $9,999.99
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.01
  definition result.total_amount_that_should_have_been_paid equals $2,000.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $2,000.01
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = true
  assertion result.article_193_penalty_excluded = true

#[test]
declaration scope Test_W6SAN03_Base_Refund_Grave:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Base_Refund_Grave:
  definition result.unpaid_amount equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $2,000.00
  definition result.total_amount_that_should_have_been_paid equals $2,000.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $4,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = true
  assertion result.article_193_penalty_excluded = true

#[test]
declaration scope Test_W6SAN03_Base_Refund_Negative_Total:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Base_Refund_Negative_Total:
  definition result.unpaid_amount equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $1,000.00
  definition result.total_amount_that_should_have_been_paid equals -$500.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $500.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = true
  assertion result.article_193_penalty_excluded = true
```

El sumando negativo del cuarto caso conserva su signo («adicionar» es una suma algebraica, ADR 023
§2): `$1,000.00 + (−$500.00) = $500.00`, y no `$1,500.00` ni `$0.00`.

## 2. La escalera del 3.000 euros: arts. 191.2 y 191.3

El art. 191.2 califica de leve «cuando la base de la sanción sea **inferior o igual** a 3.000 euros
**o**, siendo superior, **no exista ocultación**», y el art. 191.3 exige, para la grave, «base
**superior** a 3.000 euros **y** exista ocultación». De ahí salen cinco puntos, y el tercero es el que
más se equivoca: **la base de exactamente 3.000 euros con ocultación sigue siendo leve**, porque la
grave pide «superior a 3.000» y la ocultación no figura entre los supuestos del 191.2 que excluyen la
leve (letras a, b y c: documentos falsos, incidencia de la llevanza incorrecta superior al 10 por
ciento y retenciones no ingresadas).

| Caso | Base de la sanción | ¿Ocultación? | ¿Base > 3.000? | Leve (191.2) | Grave (191.3) | Clase |
| :--- | ---: | :---: | :---: | :---: | :---: | :--- |
| `Threshold_2999_99` | `$2,999.99` | no | no | sí | no | `Minor` |
| `Threshold_3000_00_No_Ocultation` | `$3,000.00` | no | no | sí | no | `Minor` |
| `Threshold_3000_00_With_Ocultation` | `$3,000.00` | sí | no | sí | no (191.3 pide «superior») | `Minor` |
| `Threshold_3000_01_No_Ocultation` | `$3,000.01` | no | sí | sí («siendo superior, no exista ocultación») | no | `Minor` |
| `Threshold_3000_01_With_Ocultation` | `$3,000.01` | sí | sí | no | sí | `Serious` |

```catala
#[test]
declaration scope Test_W6SAN03_Threshold_2999_99:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Threshold_2999_99:
  definition result.unpaid_amount equals $2,999.99
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $2,999.99
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Threshold_3000_00_No_Ocultation:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Threshold_3000_00_No_Ocultation:
  definition result.unpaid_amount equals $3,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Threshold_3000_00_With_Ocultation:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Threshold_3000_00_With_Ocultation:
  definition result.unpaid_amount equals $3,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Threshold_3000_01_No_Ocultation:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Threshold_3000_01_No_Ocultation:
  definition result.unpaid_amount equals $3,000.01
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Threshold_3000_01_With_Ocultation:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Threshold_3000_01_With_Ocultation:
  definition result.unpaid_amount equals $3,000.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

## 3. El umbral `$0` de la base de la sanción

`$0` se prueba en `$0` y en `$0.01` (`AGENTS.md` §3). Con base nula no hay cuantía dejada de ingresar
y el precepto solo puede calificar de leve («sea inferior o igual a 3.000 euros»): la enumeración
`LgtInfringementClass` no tiene valor para la ausencia de infracción, y el módulo publica la clase del
infractor cuando la hay. Con `$0.01` ya hay cuantía no ingresada y la clase es la misma. En los dos
casos la devolución es `$0.00` (no hay supuesto del 191.5) y las retenciones son `$0.00`, para no
invocar el 191.2.c ni el cociente indefinido (ADR 003 §3.e.4 y §4.4).

| Caso | Base | Clase | Multa mínima | Multa máxima |
| :--- | ---: | :--- | ---: | ---: |
| `Base_Zero` | `$0.00` | `Minor` | `0.5` | `0.5` |
| `Base_Zero_Point_Zero_One` | `$0.01` | `Minor` | `0.5` | `0.5` |

```catala
#[test]
declaration scope Test_W6SAN03_Base_Zero:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Base_Zero:
  definition result.unpaid_amount equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $0.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Base_Zero_Point_Zero_One:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Base_Zero_Point_Zero_One:
  definition result.unpaid_amount equals $0.01
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

## 4. La incidencia de la llevanza incorrecta: el 10 por ciento (191.2.b y 191.3.b)

La incidencia entra ya calculada como fracción `decimal` (es la del art. 184.3.a) 3.º, que el productor
del hecho mide sobre la base de la sanción). Con base de `$1,000.00` los tres literales de la frontera
son `0.0999`, `0.1` y `0.1001`:

| Caso | Incidencia | ¿«Superior al 10 %»? | Leve excluida (191.2.b) | Grave (191.3.b) | Clase |
| :--- | ---: | :---: | :---: | :---: | :--- |
| `Incidence_999_Per_Thousand` | `0.0999` | no (9,99 %) | no | no | `Minor` |
| `Incidence_Exactly_Ten_Percent` | `0.1` | no (10 % exacto) | no | no | `Minor` |
| `Incidence_1001_Per_Thousand` | `0.1001` | sí (10,01 %) | sí | sí | `Serious` |
| `Incidence_4999_Per_Thousand` | `0.4999` | sí (49,99 %) | sí | sí (≤ 50 %) | `Serious` |
| `Incidence_Exactly_Fifty_Percent` | `0.5` | sí (50 % exacto) | sí | sí («inferior o igual al 50») | `Serious` |
| `Incidence_Above_Threshold_Small_Base` | `0.11` | sí (11 %) | sí | sí | `Serious` |
| `Incidence_Negative` | `-0.5` | no | no | no | `Minor` |

`Incidence_Above_Threshold_Small_Base` usa base de `$100.00`: el 191.3.b dice «cualquiera que sea la
cuantía de la base de la sanción», así que la incidencia por encima del 10 por ciento convierte en
grave una infracción cuya base está muy por debajo de los 3.000 euros. `Incidence_Negative` usa una
incidencia negativa, que no es «un porcentaje superior al 10 por ciento» y por tanto no excluye la
leve.

```catala
#[test]
declaration scope Test_W6SAN03_Incidence_999_Per_Thousand:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_999_Per_Thousand:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0999
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Incidence_Exactly_Ten_Percent:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_Exactly_Ten_Percent:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Incidence_1001_Per_Thousand:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_1001_Per_Thousand:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1001
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Incidence_4999_Per_Thousand:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_4999_Per_Thousand:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.4999
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Incidence_Exactly_Fifty_Percent:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_Exactly_Fifty_Percent:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Incidence_Above_Threshold_Small_Base:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_Above_Threshold_Small_Base:
  definition result.unpaid_amount equals $100.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.11
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $100.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Incidence_Negative:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_Negative:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals -0.5
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

## 5. Las retenciones e ingresos a cuenta no ingresados: el 50 por ciento (191.2.c, 191.3.c y 191.4)

Este supuesto no tiene umbral mínimo: el art. 191.2.c excluye la leve «cualquiera que sea la cuantía de
la base» y el 50 por ciento decide después entre grave y muy grave. Los tres literales de la frontera,
con base de `$1,000.00`:

| Caso | Retenciones | Cociente a mano | ¿≤ 50 %? | 191.2.c | 191.3.c | 191.4 | Clase |
| :--- | ---: | ---: | :---: | :---: | :---: | :---: | :--- |
| `Withholdings_One_Cent` | `$0.01` | `0,01 ÷ 1.000,00 = 0,00001` | sí | sí | sí | no | `Serious` |
| `Withholdings_499_99` | `$499.99` | `499,99 ÷ 1.000,00 = 0,49999` | sí | sí | sí | no | `Serious` |
| `Withholdings_500_00` | `$500.00` | `500,00 ÷ 1.000,00 = 0,5` | sí (igual) | sí | sí | no | `Serious` |
| `Withholdings_500_01` | `$500.01` | `500,01 ÷ 1.000,00 = 0,50001` | no | sí | no | sí | `VerySerious` |
| `Withholdings_Over_Base` | `$2,000.00` | `2.000,00 ÷ 1.000,00 = 2,0` | no | sí | no | sí | `VerySerious` |
| `Withholdings_Negative` | `-$500.00` | `−500,00 ÷ 1.000,00 = −0,5` | sí | no (no hay cantidad dejada de ingresar) | no | no | `Minor` |

`Withholdings_One_Cent` es el caso extremo del 191.2.c: un solo céntimo de retenciones no ingresadas
excluye la calificación leve, porque la letra c) no exige porcentaje alguno. `Withholdings_Negative`
usa una cantidad negativa: «se hayan dejado de ingresar cantidades retenidas» describe una omisión de
ingreso, que un importe negativo no representa, así que el supuesto no se invoca y la infracción sigue
siendo leve.

```catala
#[test]
declaration scope Test_W6SAN03_Withholdings_One_Cent:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Withholdings_One_Cent:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.01
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Withholdings_499_99:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Withholdings_499_99:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $499.99
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Withholdings_500_00:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Withholdings_500_00:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $500.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Withholdings_500_01:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Withholdings_500_01:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $500.01
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Withholdings_Over_Base:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Withholdings_Over_Base:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $2,000.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Withholdings_Negative:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Withholdings_Negative:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals -$500.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

La concurrencia de los dos supuestos del apartado 3 la prueba un caso aparte: base de `$1,000.00`,
incidencia del 20 por ciento (excluye la leve por el 191.2.b y sería grave por el 191.3.b) y
retenciones de `$600.00` (`600,00 ÷ 1.000,00 = 0,6`, superior al 50 por ciento, muy grave por el
191.4 y prevalente):

```catala
#[test]
declaration scope Test_W6SAN03_Incidence_Withholdings_Above:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Incidence_Withholdings_Above:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.2
  definition result.withholdings_and_payments_on_account_not_paid equals $600.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

## 6. Medios fraudulentos: la muy grave del 191.4 y la del 191.3, párrafo segundo

«La infracción será muy grave cuando se hubieran utilizado medios fraudulentos» y «La utilización de
medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave». Es una
regla absoluta: no depende de la cuantía de la base ni de que exista ocultación.

| Caso | Base | Ocultación | Documentos falsos | Medios fraudulentos | Clase |
| :--- | ---: | :---: | :---: | :---: | :--- |
| `Fraudulent_Means_Tiny_Base` | `$100.00` | no | no | sí | `VerySerious` |
| `Fraudulent_Means_No_Ocultation` | `$10,000.00` | no | no | sí | `VerySerious` |
| `Fraudulent_Means_With_Documents` | `$1,000.00` | no | sí | sí | `VerySerious` |

```catala
#[test]
declaration scope Test_W6SAN03_Fraudulent_Means_Tiny_Base:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Fraudulent_Means_Tiny_Base:
  definition result.unpaid_amount equals $100.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $100.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Fraudulent_Means_No_Ocultation:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Fraudulent_Means_No_Ocultation:
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Fraudulent_Means_With_Documents:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Fraudulent_Means_With_Documents:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

## 7. Documentos falsos o falseados sin medio fraudulento (191.2.a y 191.3.a)

«Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, aunque ello no sea
constitutivo de medio fraudulento» excluye la leve cualquiera que sea la base y, con la misma salvedad,
el 191.3.a la convierte en grave. Ni la letra a) del 191.2 ni la del 191.3 llevan porcentaje: basta el
hecho. La letra a) del 191.2 no puede llevar a la muy grave por sí sola, porque el 191.4 la reserva a
los medios fraudulentos del art. 184.3.

| Caso | Base | Ocultación | Documentos falsos | Clase |
| :--- | ---: | :---: | :---: | :--- |
| `Documents_Small_Base` | `$1,000.00` | no | sí | `Serious` |
| `Documents_One_Cent_Base` | `$0.01` | no | sí | `Serious` |
| `Documents_And_Ocultation` | `$5,000.00` | sí | sí | `Serious` |

```catala
#[test]
declaration scope Test_W6SAN03_Documents_Small_Base:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Documents_Small_Base:
  definition result.unpaid_amount equals $1,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Documents_One_Cent_Base:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Documents_One_Cent_Base:
  definition result.unpaid_amount equals $0.01
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Documents_And_Ocultation:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Documents_And_Ocultation:
  definition result.unpaid_amount equals $5,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

## 8. La excepción del art. 191.6: «siempre constituirá infracción leve»

El apartado 6 es la única excepción de la escalera y lo es frente a **todos** los apartados anteriores
(«No obstante lo dispuesto en los apartados anteriores»): se aplica con base grande, con ocultación,
con documentos falsos, con medios fraudulentos y con retenciones por encima del 50 por ciento. Requiere
dos hechos que entrega el llamador: que la autoliquidación posterior se presentara «sin cumplir los
requisitos establecidos en el apartado 4 del artículo 27» y que **no** se hubiera notificado antes un
requerimiento por los mismos conceptos y períodos, porque en ese caso «Lo previsto en este apartado no
será aplicable».

| Caso | Base | Ocultación | Medios fraudulentos | Documentos | Retenciones | Art. 27.4 sin requisitos | Requerimiento previo | Clase |
| :--- | ---: | :---: | :---: | :---: | ---: | :---: | :---: | :--- |
| `Art191Six_Overrides_Very_Serious` | `$10,000.00` | sí | sí | sí | `$9,000.00` | sí | no | `Minor` |
| `Art191Six_Blocked_By_Prior_Requirement` | `$10,000.00` | sí | no | no | `$0.00` | sí | sí | `Serious` |
| `Art191Six_Not_Invoked` | `$10,000.00` | sí | no | no | `$0.00` | no | no | `Serious` |
| `Art191Six_With_Refund` | `$2,000.00 + $2,000.00 = $4,000.00` | sí | no | no | `$0.00` | sí | no | `Minor` |

En `Art191Six_Overrides_Very_Serious` las retenciones son `9.000,00 ÷ 10.000,00 = 0,9`, muy por encima
del 50 por ciento, y hay medios fraudulentos y documentos falsos: sin el apartado 6 la clase sería muy
grave por el 191.4. `Art191Six_Blocked_By_Prior_Requirement` es el mismo supuesto con el requerimiento
previo ya notificado y la escalera vuelve a su resultado normal (base superior a 3.000 euros con
ocultación, grave). `Art191Six_With_Refund` comprueba que el apartado 6 también desplaza la clase
cuando la base sale del art. 191.5, sin alterar el resto de las consecuencias de ese apartado (perjuicio
del 100 por ciento y exclusión del art. 193).

```catala
#[test]
declaration scope Test_W6SAN03_Art191Six_Overrides_Very_Serious:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Art191Six_Overrides_Very_Serious:
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $9,000.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals true
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Art191Six_Blocked_By_Prior_Requirement:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Art191Six_Blocked_By_Prior_Requirement:
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals true
  definition result.prior_requirement_for_same_concepts_and_periods equals true
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Art191Six_Not_Invoked:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Art191Six_Not_Invoked:
  definition result.unpaid_amount equals $10,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $10,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Art191Six_With_Refund:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Art191Six_With_Refund:
  definition result.unpaid_amount equals $9,999.99
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $2,000.00
  definition result.total_amount_that_should_have_been_paid equals $2,000.00
  definition result.self_regularisation_without_article_27_four_requirements equals true
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = $4,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = true
  assertion result.article_193_penalty_excluded = true
```

## 9. Los porcentajes de multa de cada clase

Se publican como fracciones `decimal`, no como `money` (notas de redondeo del ticket y ADR 003
§3.e.2): el importe de la multa lo obtiene el consumidor con un único producto `money * decimal`, sin
encadenar dos operaciones sobre `money` (ADR 003 §3.d).

| Clase | Texto legal | `minimum_penalty_percentage` | `maximum_penalty_percentage` |
| :--- | :--- | ---: | ---: |
| `Minor` | 191.2, párrafo cuarto: «multa pecuniaria proporcional del 50 por ciento» | `0.5` | `0.5` |
| `Serious` | 191.3, párrafo cuarto: «del 50 al 100 por ciento» | `0.5` | `1.0` |
| `VerySerious` | 191.4, párrafo tercero: «del 100 al 150 por ciento» | `1.0` | `1.5` |

El 100 por ciento es a la vez el máximo de la grave y el mínimo de la muy grave, y los casos de este
fichero lo fijan en las dos direcciones: `Threshold_3000_01_With_Ocultation` (grave) exige `1.0` en el
máximo y `Withholdings_500_01` (muy grave) exige `1.0` en el mínimo. El incremento de puntos del art.
187.1.a) y b) no se aplica aquí: la spec publica el porcentaje mínimo del precepto y la graduación y la
reducción las calcula `W6-SAN-07`, que es el reparto que fija el ticket para no encadenar dos productos
sobre `money`.

## 10. Clases de entrada declaradas por el ticket

### 10.1 `negative_money`

Importes negativos literales en los escenarios:

- `Base_Refund_Negative_Total`: `total_amount_that_should_have_been_paid = -$500.00`, sumando de la base
  del art. 191.5.
- `Withholdings_Negative`: `withholdings_and_payments_on_account_not_paid = -$500.00`, que no representa
  una cantidad dejada de ingresar y no invoca el 191.2.c.
- `Negative_Unpaid` y `Negative_Unpaid_With_Ocultation`: `unpaid_amount = -$1,234.56`. La base conserva
  su signo (ADR 023 §2: una base negativa no se eleva a cero) y, siendo «inferior o igual a 3.000
  euros», la clase es leve; en el segundo caso la ocultación no cambia nada porque la grave exige base
  «superior» a 3.000 euros.

```catala
#[test]
declaration scope Test_W6SAN03_Negative_Unpaid:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Negative_Unpaid:
  definition result.unpaid_amount equals -$1,234.56
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = -$1,234.56
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false

#[test]
declaration scope Test_W6SAN03_Negative_Unpaid_With_Ocultation:
  output result scope Lgt_penalty_failure_to_pay.LgtPenaltyFailureToPay

scope Test_W6SAN03_Negative_Unpaid_With_Ocultation:
  definition result.unpaid_amount equals -$1,234.56
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.withholdings_and_payments_on_account_not_paid equals $0.00
  definition result.refund_improperly_obtained equals $0.00
  definition result.total_amount_that_should_have_been_paid equals $0.00
  definition result.self_regularisation_without_article_27_four_requirements equals false
  definition result.prior_requirement_for_same_concepts_and_periods equals false
  assertion result.sanction_base = -$1,234.56
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
  assertion result.economic_damage_is_one_hundred_percent = false
  assertion result.article_193_penalty_excluded = false
```

### 10.2 `zero_divisor`

El divisor del módulo es la base de la sanción, sobre la que se calculan los dos cocientes del artículo
(191.3.c y 191.4 para las retenciones). `Base_Zero` y `Base_Zero_Point_Zero_One` la llevan a `$0.00`
—con `total_amount_that_should_have_been_paid = $0.00`, que es la cuantía del art. 191.5 que también
entra en la base y donde el Planner pone el divisor a cubrir— y dejan las retenciones en `$0.00`: el
cociente queda `Absent` y no se invoca el supuesto, que es la lectura de ADR 003 §3.e.4 y §4.4
(`docs/wave6_backlog/lgt_sanciones.json`, nota de `incorrect_bookkeeping_incidence_share`: «con base de
la sanción cero no está definida y el llamador no puede invocar el supuesto»).

Las otras dos clases de la lista cerrada de `scripts/check_boundaries.py` no aplican a este ticket: la
interfaz congelada no tiene listas (`empty_and_singleton_list`) ni fechas (`boundary_dates`), y el
ticket solo declara `zero_divisor` y `negative_money`.

## 11. Coherencia del precepto y huecos que estas pruebas no pueden cerrar

Se anotan las tres situaciones que el texto no resuelve, para que la auditoría *streaming* las conozca
antes de cruzar este fichero con la implementación:

1. **Incidencia de la llevanza incorrecta superior al 50 por ciento sin medios fraudulentos.** El
   191.2.b excluye la leve por encima del 10 por ciento y el 191.3.b solo alcanza hasta el 50 por
   ciento; por encima no hay clase en el artículo. El art. 184.3.a) 3.º convierte esa incidencia en
   anomalía sustancial (medio fraudulento), de modo que el productor del hecho debe entregar
   `fraudulent_means_used = true` y la clase sale del 191.4. El hueco solo se alcanza con un llamador
   incoherente y este fichero no fija clase para él.
2. **Base de la sanción nula.** El art. 191.1 describe la infracción como dejar de ingresar «la
   totalidad o parte de la deuda tributaria»: con cuantía no ingresada nula no hay infracción. La
   enumeración `LgtInfringementClass` no tiene valor para esa ausencia, así que el módulo publica la
   clase leve que resulta del umbral del 191.2; la puerta de la ausencia de infracción —la
   regularización conforme al art. 27 y el art. 161.1.b) del 191.1— queda en el llamador.
3. **Retenciones no ingresadas con base nula.** Los cocientes del 191.3.c y del 191.4 serían
   indefinidos; ADR 003 §4.4 aparta ese caso del contrato del llamador y por eso los escenarios de base
   cero de este fichero no mezclan retenciones con base nula.

Ninguna de las tres es una contradicción entre la spec congelada y el texto legal: la spec reproduce el
artículo 191 y publica las magnitudes que el precepto nombra. Quedan anotadas en el cierre JSON del rol
con su severidad.
