> Using Lgt_penalty_assessment_and_refunds
> Using Lgt_penalty_common_rules

# Tests (Oracle) — W6-SAN-04 Declaraciones para practicar liquidaciones y obtención indebida de devoluciones (arts. 192 y 193)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §2 y §5.2). Fuente
única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), artículo 192 en las líneas 3866-3898, artículo 193 en
las líneas 3900-3932 y artículo 27 —al que remite la cláusula de regularización del art. 192.1— en
las líneas 540-548.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`d77ce6a18c09999dde402b65b8c2ec4fe3fe8c635165e42be09c92e18b74c3fe`. Todos los escenarios de este
fichero se declaran con el prefijo `Test_W6SAN04_` y consumen los dos *scopes* del ticket:
`LgtPenaltyIncompleteDeclaration` (art. 192) y `LgtPenaltyImproperRefunds` (art. 193). La enumeración
de clases es la de `Lgt_penalty_common_rules` (`LgtInfringementClass`: `Minor`, `Serious`,
`VerySerious`), que es el módulo del que depende este ticket según
`docs/wave6_backlog/lgt_sanciones.json` (`depends_on: ["W6-SAN-02"]`).

## 0. Texto fijado que se aplica

```text
###### Artículo 192. Infracción tributaria por incumplir la obligación de presentar de forma completa y correcta declaraciones o documentos necesarios para practicar liquidaciones.

1\. Constituye infracción tributaria incumplir la obligación de presentar de forma completa y correcta las declaraciones o documentos necesarios, incluidos los relacionados con las obligaciones aduaneras, para que la Administración tributaria pueda practicar la adecuada liquidación de aquellos tributos que no se exigen por el procedimiento de autoliquidación, salvo que se regularice con arreglo al artículo 27 de esta ley.

La infracción tributaria prevista en este artículo será leve, grave o muy grave de acuerdo con lo dispuesto en los apartados siguientes.

La base de la sanción será la cuantía de la liquidación cuando no se hubiera presentado declaración, o la diferencia entre la cuantía que resulte de la adecuada liquidación del tributo y la que hubiera procedido de acuerdo con los datos declarados.

2\. La infracción tributaria será leve cuando la base de la sanción sea inferior o igual a 3.000 euros o, siendo superior, no exista ocultación.

La infracción no será leve, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, aunque ello no sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento de la base de la sanción.

La sanción por infracción leve consistirá en multa pecuniaria proporcional del 50 por ciento.

3\. La infracción será grave cuando la base de la sanción sea superior a 3.000 euros y exista ocultación.

La infracción también será grave, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, sin que ello sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento e inferior o igual al 50 por ciento de la base de la sanción.

La utilización de medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave.

La sanción por infracción grave consistirá en multa pecuniaria proporcional del 50 al 100 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

4\. La infracción será muy grave cuando se hubieran utilizado medios fraudulentos.

La sanción por infracción muy grave consistirá en multa pecuniaria proporcional del 100 al 150 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.
```

```text
###### Artículo 193. Infracción tributaria por obtener indebidamente devoluciones.

1\. Constituye infracción tributaria obtener indebidamente devoluciones derivadas de la normativa de cada tributo.

La infracción tributaria prevista en este artículo será leve, grave o muy grave de acuerdo con lo dispuesto en los apartados siguientes.

La base de la sanción será la cantidad devuelta indebidamente como consecuencia de la comisión de la infracción.

2\. La infracción tributaria será leve cuando la base de la sanción sea inferior o igual a 3.000 euros o, siendo superior, no exista ocultación.

La infracción no será leve, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, aunque ello no sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento de la base de la sanción.

La sanción por infracción leve consistirá en multa pecuniaria proporcional del 50 por ciento.

3\. La infracción será grave cuando la base de la sanción sea superior a 3.000 euros y exista ocultación.

La infracción también será grave, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:

a) Cuando se hayan utilizado facturas, justificantes o documentos falsos o falseados, sin que ello sea constitutivo de medio fraudulento.

b) Cuando la incidencia de la llevanza incorrecta de los libros o registros represente un porcentaje superior al 10 por ciento e inferior o igual al 50 por ciento de la base de la sanción.

La utilización de medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave.

La sanción por infracción grave consistirá en multa pecuniaria proporcional del 50 al 100 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.

4\. La infracción será muy grave cuando se hubieran utilizado medios fraudulentos.

La sanción por infracción muy grave consistirá en multa pecuniaria proporcional del 100 al 150 por ciento y se graduará incrementando el porcentaje mínimo conforme a los criterios de comisión repetida de infracciones tributarias y de perjuicio económico para la Hacienda Pública, con los incrementos porcentuales previstos para cada caso en los párrafos a) y b) del apartado 1 del artículo 187 de esta ley.
```

El art. 192.1 remite a la regularización «con arreglo al artículo 27 de esta ley», que es el de los
recargos por declaración extemporánea sin requerimiento previo del bloque de deuda. El párrafo que
hace operativa la exclusión es el segundo del apartado 2:

```text
Dicho recargo se calculará sobre el importe a ingresar resultante de las autoliquidaciones o sobre el importe de la liquidación derivado de las declaraciones extemporáneas y excluirá las sanciones que hubieran podido exigirse y los intereses de demora devengados hasta la presentación de la autoliquidación o declaración.
```

Las comparaciones de los dos preceptos traducen «**inferior o igual**» con `<=` y «**superior**» con
`>` (ADR 003 §1.1 y §1.2): el valor exactamente igual al umbral pertenece al tramo inferior. Los dos
cocientes de cada artículo —la incidencia de la llevanza incorrecta de 192.2.b) y 192.3.b), idéntica en
193.2.b) y 193.3.b)— se comparan en `decimal`, no en `money`, para que la proporción no redondee a
céntimos antes de compararse (ADR 003 §3.a y §3.c.1). El art. 193 repite la escala del art. 192 palabra
por palabra: los dos preceptos solo cambian en el hecho tipificado y en la base, no en los umbrales.

## 1. El contrato congelado y qué publica cada salida

- `sanction_base` es la base del art. 192.1, párrafo tercero, con sus dos ramas: «la cuantía de la
  liquidación cuando no se hubiera presentado declaración» (`declaration_filed` en falso, la base es
  `assessment_amount`) «o la diferencia entre la cuantía que resulte de la adecuada liquidación del
  tributo y la que hubiera procedido de acuerdo con los datos declarados» (`declaration_filed` en
  verdadero, la base es `assessment_amount - amount_resulting_from_declared_data`). En el art. 193 la
  base es «la cantidad devuelta indebidamente», es decir `refund_obtained_amount` sin operación alguna.
  Ninguna de las dos bases lleva suelo `$0`: el art. 192.1 no acota su diferencia y el art. 193.1 nombra
  un importe legal sin resta, así que ambas conservan su signo (ADR 029 §4.4 y ADR 023 §2).
- `infringement_exists` es el art. 192.1, párrafo primero: «salvo que se regularice con arreglo al
  artículo 27 de esta ley». Se publica en falso cuando el hecho del llamador
  `regularisation_under_article_27` es verdadero y en verdadero en otro caso (ADR 029 §4.5.2), sin
  condición negativa sobre un hecho que no se declara. La clase, la base y los porcentajes **no**
  cambian de fórmula: la exclusión es del tipo, no de la escala (ADR 029 §4.5.3).
- `infringement_class` recorre la escala de 192.2, 192.3 y 192.4 —repetida en 193.2, 193.3 y 193.4—
  con el orden que impone el texto: medios fraudulentos vencen a todo («en todo caso como muy grave»);
  los documentos falsos o falseados del párrafo a) de los apartados 2 y 3 llevan a grave mientras no
  sean medio fraudulento; la incidencia de la llevanza incorrecta entre el 10 y el 50 por ciento lleva a
  grave; y sin ninguno de esos hechos decide el baremo «inferior o igual a 3.000 euros o, siendo
  superior, no exista ocultación».
- Los porcentajes de multa se publican como fracciones `decimal` de la tabla del §15: `Minor` 0,5 y 0,5;
  `Serious` 0,5 y 1,0; `VerySerious` 1,0 y 1,5.

## 2. La base de la sanción del art. 192.1 y su aritmética

Cada escenario del fichero declara la pareja `assessment_amount` / `amount_resulting_from_declared_data`
con la que la resta da el céntimo exacto de la base que se quiere probar, o lleva `declaration_filed` en
falso y entonces la base es `assessment_amount` sin tocar la segunda entrada. Las dos ramas se prueban:
la presentada en todo el fichero salvo `No_Declaration_Base_5000`, `No_Declaration_Base_Zero` y
`No_Declaration_Base_Zero_Point_Zero_One`, que son de la rama sin declaración. En la rama sin
declaración la entrada `amount_resulting_from_declared_data` se entrega en `$0.00` y el texto manda
ignorarla: la base es la cuantía de la liquidación, no su diferencia.

| Caso | `declaration_filed` | Liquidación | Datos declarados | Base esperada |
| :--- | :--- | ---: | ---: | ---: |
| `Baremo_2999_99_No_Ocultation` | `true` | `$10,000.00` | `$7,000.01` | `$10,000.00 - $7,000.01 = $2,999.99` |
| `Baremo_3000_00_With_Ocultation` | `true` | `$10,000.00` | `$7,000.00` | `$10,000.00 - $7,000.00 = $3,000.00` |
| `Baremo_3000_01_With_Ocultation` | `true` | `$10,000.01` | `$7,000.00` | `$10,000.01 - $7,000.00 = $3,000.01` |
| `No_Declaration_Base_5000` | `false` | `$5,000.00` | `$0.00` | `$5,000.00` (la liquidación, sin resta) |
| `Negative_Base_192_Leve` | `true` | `$1,000.00` | `$2,234.56` | `$1,000.00 - $2,234.56 = -$1,234.56` |

## 3. La frontera de los 3.000 euros (art. 192.2 y 192.3)

El art. 192.2 califica de leve «cuando la base de la sanción sea **inferior o igual** a 3.000 euros
**o**, siendo superior, **no exista ocultación**», y el 192.3.1 de grave «cuando la base de la sanción
sea **superior** a 3.000 euros **y** exista ocultación». De ahí los seis puntos de la frontera, que son
los tres literales `$2,999.99`, `$3,000.00` y `$3,000.01` cruzados con la ocultación:

- `$2,999.99` es leve con y sin ocultación: la ocultación no interviene mientras la base no supere el
  umbral.
- `$3,000.00` es leve **también con ocultación**: el tramo inferior incluye la igualdad y la grave pide
  «superior». Es el caso que decide la frontera.
- `$3,000.01` es leve sin ocultación —supera el umbral pero el 192.2.b) no se invoca y el 192.3.1 exige
  los dos hechos— y grave con ocultación, con la multa del 50 al 100 por ciento.

| Caso | Base | Ocultación | Clase | Mínima | Máxima |
| :--- | ---: | :--- | :--- | ---: | ---: |
| `Baremo_2999_99_No_Ocultation` | `$2,999.99` | `false` | `Minor` | `0.5` | `0.5` |
| `Baremo_2999_99_With_Ocultation` | `$2,999.99` | `true` | `Minor` | `0.5` | `0.5` |
| `Baremo_3000_00_No_Ocultation` | `$3,000.00` | `false` | `Minor` | `0.5` | `0.5` |
| `Baremo_3000_00_With_Ocultation` | `$3,000.00` | `true` | `Minor` | `0.5` | `0.5` |
| `Baremo_3000_01_No_Ocultation` | `$3,000.01` | `false` | `Minor` | `0.5` | `0.5` |
| `Baremo_3000_01_With_Ocultation` | `$3,000.01` | `true` | `Serious` | `0.5` | `1.0` |

```catala
#[test]
declaration scope Test_W6SAN04_Baremo_2999_99_No_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Baremo_2999_99_No_Ocultation:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $7,000.01
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $2,999.99
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Baremo_2999_99_With_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Baremo_2999_99_With_Ocultation:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $7,000.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $2,999.99
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Baremo_3000_00_No_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Baremo_3000_00_No_Ocultation:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $7,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Baremo_3000_00_With_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Baremo_3000_00_With_Ocultation:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.00
  definition result.amount_resulting_from_declared_data equals $7,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Baremo_3000_01_No_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Baremo_3000_01_No_Ocultation:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.01
  definition result.amount_resulting_from_declared_data equals $7,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Baremo_3000_01_With_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Baremo_3000_01_With_Ocultation:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $10,000.01
  definition result.amount_resulting_from_declared_data equals $7,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
```

## 4. La regularización del artículo 27: la exclusión del tipo y su contraste con el art. 193

El art. 192.1 define la infracción «**salvo que se regularice con arreglo al artículo 27 de esta ley**»:
la regularización no cambia la base ni la clase, aparta el tipo. Por eso `infringement_exists` es falso
cuando el llamador declara el hecho y verdadero cuando no, con los mismos importes y los mismos hechos
(ADR 029 §4.5.2 y §4.6.2). Los tres casos siguientes mantienen la base de `$5,000.00` con ocultación
—grave por el 192.3.1— y añaden la regularización, y el cuarto traslada el mismo importe al tramo leve
para probar que la exclusión alcanza a las dos clases y no solo a la grave:

- `Article27_Regularised_Base_5000`: base `$5,000.00 > $3,000.00` con ocultación, luego la clase del
  texto es grave, y la regularización del art. 27 hace `infringement_exists = false`.
- `Article27_Not_Regularised_Base_5000`: los mismos hechos con la regularización en falso dan
  `infringement_exists = true` y la clase grave, con la multa del 50 al 100 por ciento.
- `Article27_Regularised_Leve_Base_1000`: base `$1,000.00` sin ocultación, clase leve por el 192.2, y la
  regularización la excluye igual; los porcentajes siguen siendo los de la leve.
- `No_Declaration_Base_5000`: la rama sin declaración del art. 192.1 con base de `$5,000.00` y
  ocultación, sin regularización, para que la cuantía de la liquidación también llegue a la grave.

El control cruzado es el art. 193: su apartado 1 tipifica «obtener indebidamente devoluciones» y **no
tiene la cláusula del art. 27** que el 192.1 sí lleva. `LgtPenaltyImproperRefunds` no recibe el hecho y
sigue publicando la clase en la misma situación económica. `Refunds_Article27_Contrast_Base_5000` lleva
los `$5,000.00` con ocultación del primer caso de este apartado y espera la clase grave: la exclusión es
del art. 192 y no del bloque (ADR 029 §4.6.2.c).

| Caso | Scope | Base | Ocultación | Art. 27 | `infringement_exists` | Clase | Mínima | Máxima |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- | ---: | ---: |
| `Article27_Regularised_Base_5000` | 192 | `$5,000.00` | `true` | `true` | `false` | `Serious` | `0.5` | `1.0` |
| `Article27_Not_Regularised_Base_5000` | 192 | `$5,000.00` | `true` | `false` | `true` | `Serious` | `0.5` | `1.0` |
| `Article27_Regularised_Leve_Base_1000` | 192 | `$1,000.00` | `false` | `true` | `false` | `Minor` | `0.5` | `0.5` |
| `No_Declaration_Base_5000` | 192 | `$5,000.00` | `true` | `false` | `true` | `Serious` | `0.5` | `1.0` |
| `Refunds_Article27_Contrast_Base_5000` | 193 | `$5,000.00` | `true` | no existe | no se publica | `Serious` | `0.5` | `1.0` |

```catala
#[test]
declaration scope Test_W6SAN04_Article27_Regularised_Base_5000:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Article27_Regularised_Base_5000:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals true
  assertion result.infringement_exists = false
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Article27_Not_Regularised_Base_5000:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Article27_Not_Regularised_Base_5000:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Article27_Regularised_Leve_Base_1000:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Article27_Regularised_Leve_Base_1000:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $1,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals true
  assertion result.infringement_exists = false
  assertion result.sanction_base = $1,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_No_Declaration_Base_5000:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_No_Declaration_Base_5000:
  definition result.declaration_filed equals false
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Refunds_Article27_Contrast_Base_5000:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Article27_Contrast_Base_5000:
  definition result.refund_obtained_amount equals $5,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
```

## 5. La incidencia de la llevanza incorrecta: el 10 por ciento (192.2.b y 192.3.b)

La letra b) del apartado 2 saca la conducta del tramo leve «cualquiera que sea la cuantía de la base de
la sanción» cuando la incidencia de la llevanza incorrecta «represente un porcentaje **superior** al 10
por ciento», y la letra b) del apartado 3 la califica de grave mientras no pase del 50. El 10 por ciento
exacto no es «superior al 10 por ciento» y pertenece al tramo inferior: sigue siendo leve, igual que el
9,99. El 10,01 por ciento ya es grave, y lo es también con una base por debajo de los 3.000 euros,
porque el texto dice «cualquiera que sea la cuantía».

| Caso | Base | Incidencia | Ocultación | Clase | Mínima | Máxima |
| :--- | ---: | ---: | :--- | :--- | ---: | ---: |
| `Incidence_9_99` | `$5,000.00` | `0.0999` | `false` | `Minor` | `0.5` | `0.5` |
| `Incidence_10_00` | `$5,000.00` | `0.1` | `false` | `Minor` | `0.5` | `0.5` |
| `Incidence_10_01` | `$5,000.00` | `0.1001` | `false` | `Serious` | `0.5` | `1.0` |
| `Incidence_10_01_Small_Base` | `$100.00` | `0.1001` | `false` | `Serious` | `0.5` | `1.0` |

```catala
#[test]
declaration scope Test_W6SAN04_Incidence_9_99:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_9_99:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0999
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Incidence_10_00:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_10_00:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Incidence_10_01:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_10_01:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1001
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Incidence_10_01_Small_Base:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_10_01_Small_Base:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $100.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1001
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $100.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
```

## 6. El 50 por ciento y la zona que el texto no califica

El art. 192.3.b) alcanza hasta «un porcentaje superior al 10 por ciento e **inferior o igual** al 50 por
ciento»: el 49,99 y el 50 exacto son graves, y el 50 exacto lo es porque la igualdad entra en el tramo
que el propio párrafo declara grave. Por encima del 50 por ciento, con `fraudulent_means_used` en falso,
el texto no da clase: el 192.2.b) ya excluyó la leve y el 192.3.b) no llega; el art. 184.3.a) 3.º
convierte esa incidencia en anomalía sustancial, de modo que el llamador coherente entrega el medio
fraudulento en verdadero y la clase sale del 192.4 (ADR 029 §4.2 y §4.6.3). Por eso
`Incidence_50_01_No_Fraudulent_Means` **no asevera clase**: solo la base, que es lo único que el texto
fija con esos hechos, y `Incidence_50_01_With_Fraudulent_Means` sí, muy grave, con los mismos importes y
la misma incidencia.

| Caso | Base | Incidencia | Medios fraudulentos | Clase | Mínima | Máxima |
| :--- | ---: | ---: | :--- | :--- | ---: | ---: |
| `Incidence_49_99` | `$5,000.00` | `0.4999` | `false` | `Serious` | `0.5` | `1.0` |
| `Incidence_50_00` | `$5,000.00` | `0.5` | `false` | `Serious` | `0.5` | `1.0` |
| `Incidence_50_01_No_Fraudulent_Means` | `$5,000.00` | `0.5001` | `false` | sin aserción | sin aserción | sin aserción |
| `Incidence_50_01_With_Fraudulent_Means` | `$5,000.00` | `0.5001` | `true` | `VerySerious` | `1.0` | `1.5` |

```catala
#[test]
declaration scope Test_W6SAN04_Incidence_49_99:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_49_99:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.4999
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Incidence_50_00:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_50_00:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Incidence_50_01_No_Fraudulent_Means:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_50_01_No_Fraudulent_Means:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00

#[test]
declaration scope Test_W6SAN04_Incidence_50_01_With_Fraudulent_Means:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Incidence_50_01_With_Fraudulent_Means:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $5,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
```

## 7. Documentos falsos o falseados sin medio fraudulento (192.2.a y 192.3.a)

Las letras a) de los apartados 2 y 3 hacen que la infracción «no será leve» y que «también será grave»
«cualquiera que sea la cuantía de la base de la sanción» cuando se hayan utilizado facturas,
justificantes o documentos falsos o falseados, sin que ello sea constitutivo de medio fraudulento. El
efecto propio de la letra es doble: expulsa la base del tramo leve aunque esté por debajo de los 3.000
euros, y lleva a grave sin necesidad de ocultación ni de incidencia. `False_Documents_Base_3000_00`
toma la base exactamente igual al umbral con ocultación —el caso que sin la letra a) sería leve, como
demuestra `Baremo_3000_00_With_Ocultation`— y `False_Documents_Base_Zero_Point_Zero_One` la lleva a un
céntimo, que es la forma más literal de «cualquiera que sea la cuantía».

| Caso | Base | Ocultación | Documentos falsos | Clase | Mínima | Máxima |
| :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| `False_Documents_Base_3000_00` | `$3,000.00` | `true` | `true` | `Serious` | `0.5` | `1.0` |
| `False_Documents_Base_Zero_Point_Zero_One` | `$0.01` | `false` | `true` | `Serious` | `0.5` | `1.0` |

```catala
#[test]
declaration scope Test_W6SAN04_False_Documents_Base_3000_00:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_False_Documents_Base_3000_00:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $3,000.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_False_Documents_Base_Zero_Point_Zero_One:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_False_Documents_Base_Zero_Point_Zero_One:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $0.01
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0
```

## 8. Medios fraudulentos: la muy grave del art. 192.4

«La utilización de medios fraudulentos determinará que la infracción sea calificada **en todo caso** como
muy grave» (192.3, párrafo segundo) y el 192.4.1 confirma la clase. La multa es del 100 al 150 por
ciento. «En todo caso» significa que la clase no depende de la cuantía de la base ni de la ocultación ni
de la incidencia: `Fraudulent_Means_Base_One` lleva la base a `$1.00`, muy por debajo del umbral de los
3.000 euros, sin ocultación y con incidencia `0.0`, y aun así es muy grave.

| Caso | Base | Ocultación | Medios fraudulentos | Clase | Mínima | Máxima |
| :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| `Fraudulent_Means_Base_One` | `$1.00` | `false` | `true` | `VerySerious` | `1.0` | `1.5` |

```catala
#[test]
declaration scope Test_W6SAN04_Fraudulent_Means_Base_One:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Fraudulent_Means_Base_One:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $1.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $1.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
```

## 9. El umbral `$0` de la base del art. 192

`$0` se prueba en `$0` y en `$0.01` (`AGENTS.md` §3). Con base nula el art. 192.2 no puede sino
calificar de leve —«sea inferior o igual a 3.000 euros»—: la enumeración `LgtInfringementClass` no tiene
valor para la ausencia de infracción y el módulo publica la clase del tramo cuando la hay. `$0.01` ya es
una base positiva y la clase no cambia. Los dos casos usan la rama sin declaración, donde la base es la
cuantía de la liquidación sin resta, y `Declared_Difference_Zero_Point_Zero_One` prueba el mismo céntimo
en la rama con declaración, con una diferencia de un céntimo entre dos liquidaciones de cuatro cifras.

| Caso | `declaration_filed` | Base | Clase | Mínima | Máxima |
| :--- | :--- | ---: | :--- | ---: | ---: |
| `No_Declaration_Base_Zero` | `false` | `$0.00` | `Minor` | `0.5` | `0.5` |
| `No_Declaration_Base_Zero_Point_Zero_One` | `false` | `$0.01` | `Minor` | `0.5` | `0.5` |
| `Declared_Difference_Zero_Point_Zero_One` | `true` | `$3,000.01 - $3,000.00 = $0.01` | `Minor` | `0.5` | `0.5` |

```catala
#[test]
declaration scope Test_W6SAN04_No_Declaration_Base_Zero:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_No_Declaration_Base_Zero:
  definition result.declaration_filed equals false
  definition result.assessment_amount equals $0.00
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $0.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_No_Declaration_Base_Zero_Point_Zero_One:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_No_Declaration_Base_Zero_Point_Zero_One:
  definition result.declaration_filed equals false
  definition result.assessment_amount equals $0.01
  definition result.amount_resulting_from_declared_data equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Declared_Difference_Zero_Point_Zero_One:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Declared_Difference_Zero_Point_Zero_One:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $3,000.01
  definition result.amount_resulting_from_declared_data equals $3,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
```

## 10. La escala del art. 193 en su frontera de los 3.000 euros

El art. 193 repite el baremo del art. 192 con la misma redacción, y su base es «la cantidad devuelta
indebidamente» sin operación: `refund_obtained_amount` llega a la salida tal cual. Los cinco casos
cubren el `$0` y los tres literales de la frontera sobre esa base, para que la escala del art. 193 no
quede probada solo por simetría con la del 192:

- `$0.00` y `$2,999.99` son leves sin ocultación.
- `$3,000.00` es leve **también con ocultación**: la igualdad pertenece al tramo inferior.
- `$3,000.01` es leve sin ocultación y grave con ocultación.

| Caso | Devolución | Ocultación | Clase | Mínima | Máxima |
| :--- | ---: | :--- | :--- | ---: | ---: |
| `Refunds_Base_Zero` | `$0.00` | `false` | `Minor` | `0.5` | `0.5` |
| `Refunds_Base_2999_99` | `$2,999.99` | `false` | `Minor` | `0.5` | `0.5` |
| `Refunds_Base_3000_00_With_Ocultation` | `$3,000.00` | `true` | `Minor` | `0.5` | `0.5` |
| `Refunds_Base_3000_01_With_Ocultation` | `$3,000.01` | `true` | `Serious` | `0.5` | `1.0` |
| `Refunds_Base_3000_01_No_Ocultation` | `$3,000.01` | `false` | `Minor` | `0.5` | `0.5` |

```catala
#[test]
declaration scope Test_W6SAN04_Refunds_Base_Zero:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Base_Zero:
  definition result.refund_obtained_amount equals $0.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $0.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Refunds_Base_2999_99:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Base_2999_99:
  definition result.refund_obtained_amount equals $2,999.99
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $2,999.99
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Refunds_Base_3000_00_With_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Base_3000_00_With_Ocultation:
  definition result.refund_obtained_amount equals $3,000.00
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $3,000.00
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Refunds_Base_3000_01_With_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Base_3000_01_With_Ocultation:
  definition result.refund_obtained_amount equals $3,000.01
  definition result.ocultation_exists equals true
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Refunds_Base_3000_01_No_Ocultation:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Base_3000_01_No_Ocultation:
  definition result.refund_obtained_amount equals $3,000.01
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $3,000.01
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
```

## 11. Los porcentajes del 10 y del 50 por ciento en el art. 193

Las letras b) de los apartados 2 y 3 del art. 193 son las mismas del art. 192, y el fichero las prueba
sobre la base del 193 para que la coincidencia de escalas sea una aserción y no una suposición. El 10,01
por ciento es grave; el 50 exacto es grave porque el párrafo dice «inferior o igual al 50 por ciento»; y
por encima del 50 con el medio fraudulento en falso el texto no da clase, así que
`Refunds_Incidence_50_01_No_Fraudulent_Means` asevera solo la base, por la misma razón que su gemelo del
art. 192 (ADR 029 §4.2).

| Caso | Devolución | Incidencia | Medios fraudulentos | Clase | Mínima | Máxima |
| :--- | ---: | ---: | :--- | :--- | ---: | ---: |
| `Refunds_Incidence_10_01` | `$5,000.00` | `0.1001` | `false` | `Serious` | `0.5` | `1.0` |
| `Refunds_Incidence_50_00` | `$5,000.00` | `0.5` | `false` | `Serious` | `0.5` | `1.0` |
| `Refunds_Incidence_50_01_No_Fraudulent_Means` | `$5,000.00` | `0.5001` | `false` | sin aserción | sin aserción | sin aserción |

```catala
#[test]
declaration scope Test_W6SAN04_Refunds_Incidence_10_01:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Incidence_10_01:
  definition result.refund_obtained_amount equals $5,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.1001
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Refunds_Incidence_50_00:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Incidence_50_00:
  definition result.refund_obtained_amount equals $5,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5
  assertion result.sanction_base = $5,000.00
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Refunds_Incidence_50_01_No_Fraudulent_Means:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Incidence_50_01_No_Fraudulent_Means:
  definition result.refund_obtained_amount equals $5,000.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.5001
  assertion result.sanction_base = $5,000.00
```

## 12. Documentos falsos y medios fraudulentos en el art. 193

Las letras a) de los apartados 2 y 3 y el párrafo segundo del apartado 3 del art. 193 son literales del
art. 192, de modo que la devolución de `$0.01` con documentos falsos es grave —«cualquiera que sea la
cuantía»— y la de `$1.00` con medios fraudulentos es muy grave, con las mismas multas del art. 192.

| Caso | Devolución | Documentos falsos | Medios fraudulentos | Clase | Mínima | Máxima |
| :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| `Refunds_False_Documents_Small_Base` | `$0.01` | `true` | `false` | `Serious` | `0.5` | `1.0` |
| `Refunds_Fraudulent_Means` | `$1.00` | `false` | `true` | `VerySerious` | `1.0` | `1.5` |

```catala
#[test]
declaration scope Test_W6SAN04_Refunds_False_Documents_Small_Base:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_False_Documents_Small_Base:
  definition result.refund_obtained_amount equals $0.01
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals true
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $0.01
  assertion result.infringement_class = Serious
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 1.0

#[test]
declaration scope Test_W6SAN04_Refunds_Fraudulent_Means:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Fraudulent_Means:
  definition result.refund_obtained_amount equals $1.00
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals true
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = $1.00
  assertion result.infringement_class = VerySerious
  assertion result.minimum_penalty_percentage = 1.0
  assertion result.maximum_penalty_percentage = 1.5
```

## 13. Clase de entrada `negative_money`: la base conserva su signo

`negative_money` se acredita con dos importes negativos literales, uno en cada scope, y con la aserción
de que la base negativa **no** se acota a `$0`. El suelo `$0` de ADR 003 §4.1 se aplica a las deducciones
en cuota y a los sumandos de una base, no a la base de la sanción: el art. 192.1 no acota su diferencia y
el art. 193.1 nombra la cantidad devuelta sin operación, así que las dos conservan el signo (ADR 029
§4.4 y ADR 023 §2). Todo lo demás sigue igual: una base de `-$1,234.56` es «inferior o igual a 3.000
euros» y es leve.

- `Negative_Base_192_Leve`: la liquidación es menor que los datos declarados, la diferencia del art.
  192.1 es `$1,000.00 - $2,234.56 = -$1,234.56` y la clase es leve.
- `Refunds_Negative`: la cantidad devuelta indebidamente es `-$1,234.56` y la clase también es leve.

| Caso | Scope | Base | Clase | Mínima | Máxima |
| :--- | :--- | ---: | :--- | ---: | ---: |
| `Negative_Base_192_Leve` | 192 | `-$1,234.56` | `Minor` | `0.5` | `0.5` |
| `Refunds_Negative` | 193 | `-$1,234.56` | `Minor` | `0.5` | `0.5` |

```catala
#[test]
declaration scope Test_W6SAN04_Negative_Base_192_Leve:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyIncompleteDeclaration

scope Test_W6SAN04_Negative_Base_192_Leve:
  definition result.declaration_filed equals true
  definition result.assessment_amount equals $1,000.00
  definition result.amount_resulting_from_declared_data equals $2,234.56
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  definition result.regularisation_under_article_27 equals false
  assertion result.infringement_exists = true
  assertion result.sanction_base = -$1,234.56
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5

#[test]
declaration scope Test_W6SAN04_Refunds_Negative:
  output result scope Lgt_penalty_assessment_and_refunds.LgtPenaltyImproperRefunds

scope Test_W6SAN04_Refunds_Negative:
  definition result.refund_obtained_amount equals -$1,234.56
  definition result.ocultation_exists equals false
  definition result.fraudulent_means_used equals false
  definition result.false_or_falsified_documents_used equals false
  definition result.incorrect_bookkeeping_incidence_share equals 0.0
  assertion result.sanction_base = -$1,234.56
  assertion result.infringement_class = Minor
  assertion result.minimum_penalty_percentage = 0.5
  assertion result.maximum_penalty_percentage = 0.5
```

## 14. Clase de entrada `zero_divisor`: la base de la sanción a cero

El único divisor de este ticket es la base de la sanción, sobre la que el art. 192.2.b), el 192.3.b) —y
sus gemelos del art. 193— miden la incidencia de la llevanza incorrecta. El backlog lo declara en
`zero_divisor_fields: ["sanction_base"]`. La evidencia se escribe de dos formas, porque `sanction_base`
es salida del scope y no se puede definir en el escenario de prueba:

- la base a `$0.00` de verdad, en `No_Declaration_Base_Zero` (art. 192) y en `Refunds_Base_Zero` (art.
  193), aseverada como `result.sanction_base = $0.00`, que es el estado en el que el cociente quedaría
  indefinido;
- la incidencia a `0.0`, que es el numerador que se lleva a cero en todos los escenarios sin llevanza
  incorrecta, para que el cociente sea `0` sobre una base positiva y no se invoque la letra b).

Con la base a cero el módulo no divide: el cociente de la incidencia no está definido y el llamador no
puede invocar la letra b) (ADR 003 §3.e.4 y §4.4), de modo que la clase sale del baremo del 192.2. Las
otras dos clases de la lista cerrada de `scripts/check_boundaries.py` no aplican a este ticket: la
interfaz congelada no tiene listas (`empty_and_singleton_list`) ni fechas (`boundary_dates`), y el
backlog solo declara `zero_divisor` y `negative_money`.

## 15. Los porcentajes de multa de cada clase

Los tres porcentajes del texto se publican como fracciones `decimal` (`AGENTS.md` §3 y ADR 003 §3.e.2):
la leve es del 50 por ciento, la grave «del 50 al 100 por ciento» y la muy grave «del 100 al 150 por
ciento». El 100 por ciento queda fijado en las dos direcciones —máximo de la grave y mínimo de la muy
grave— y el importe de la multa lo obtiene el consumidor con un único producto `money * decimal`, sin
que este módulo redondee nada.

| Clase | Mínima | Máxima | Precepto |
| :--- | ---: | ---: | :--- |
| `Minor` | `0.5` | `0.5` | art. 192.2, párrafo cuarto, y 193.2, párrafo cuarto: «multa pecuniaria proporcional del 50 por ciento» |
| `Serious` | `0.5` | `1.0` | art. 192.3, párrafo quinto, y 193.3, párrafo quinto: «del 50 al 100 por ciento» |
| `VerySerious` | `1.0` | `1.5` | art. 192.4, párrafo segundo, y 193.4, párrafo segundo: «del 100 al 150 por ciento» |

## 16. Coherencia del precepto y huecos que estas pruebas no pueden cerrar

Se anotan las tres situaciones que el texto no resuelve, para que la auditoría *streaming* las conozca
antes de cruzar este fichero con la implementación:

1. **Incidencia de la llevanza incorrecta superior al 50 por ciento sin medios fraudulentos.** El
   192.2.b) excluye la leve por encima del 10 por ciento y el 192.3.b) solo alcanza hasta el 50 por
   ciento; por encima no hay clase en el artículo. El art. 184.3.a) 3.º convierte esa incidencia en
   anomalía sustancial (medio fraudulento), de modo que el productor del hecho debe entregar
   `fraudulent_means_used = true` y la clase sale del 192.4. El hueco solo se alcanza con un llamador
   incoherente y este fichero no fija clase para él (ADR 029 §4.2).
2. **Aplicación del art. 27 a la clase y a la base.** El art. 192.1 aparta el tipo, no la escala: este
   fichero espera que la clase y la base sigan publicándose con la regularización en verdadero (ADR 029
   §4.5.3). Si la implementación devolviera la clase del tramo leve o una base recortada cuando
   `infringement_exists` es falso, sería un defecto del módulo y no de la spec.
3. **Base de la sanción nula.** El art. 192.1 describe la infracción sobre «la cuantía de la
   liquidación» o su diferencia, y con base nula no hay cuantía que sancionar; la enumeración
   `LgtInfringementClass` no tiene valor para esa ausencia, así que el fichero espera la clase leve que
   resulta del umbral del 192.2. La puerta de la ausencia de infracción es la regularización del art.
   27, que sí tiene campo.

Ninguna de las tres es una contradicción entre la spec congelada y el texto legal: la spec reproduce los
dos artículos y publica las magnitudes que los preceptos nombran. Quedan anotadas en el cierre JSON del
rol con su severidad.
