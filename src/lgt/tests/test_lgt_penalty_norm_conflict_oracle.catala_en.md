> Using Lgt_penalty_norm_conflict
> Using Lgt_penalty_common_rules

# Tests (Oracle) — W6-SAN-06 Infracción en supuestos de conflicto en la aplicación de la norma tributaria (art. 206 bis)

**Oracle ciego.** Ningún valor esperado de este fichero sale de una ejecución del módulo: todos están
deducidos a mano del texto legal fijado, con la aritmética escrita al lado de cada caso (`AGENTS.md`
§2, fila 4, y §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la spec están mal, y se escala en el cierre JSON. La puerta de este fichero es
`clerk typecheck` contra la `catala-metadata` congelada; el `clerk test` de los dos ficheros lo corre
el cruce ciego (`scripts/cross_check_wave2.py`).

Fuente única: `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
`7ad7cc62dd7292a0c49ec52c6a468db4306112ec`): artículo 206 bis en las líneas 4318-4352 y artículo 15
en las líneas 398-412, los dos bloques copiados literalmente en §0.

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`70d3b342d32e7652c9aa71da1146c881f25f7ff54105966025d1e92d09be9ed7`. El contrato tiene un solo
*scope*, `LgtPenaltyNormConflict`, y una sola enumeración, `LgtConflictPenaltySituation` con los
cuatro constructores de las letras del apartado 1. Todos los escenarios de este fichero se declaran
con el prefijo `Test_W6SAN06_` y son `42`.

## 0. Texto fijado que se aplica

```text
###### Artículo 206 bis. Infracción en supuestos de conflicto en la aplicación de la norma tributaria.

1\. Constituye infracción tributaria el incumplimiento de las obligaciones tributarias mediante la realización de actos o negocios cuya regularización se hubiese efectuado mediante la aplicación de lo dispuesto en el artículo 15 de esta Ley y en la que hubiese resultado acreditada cualquiera de las siguientes situaciones:

a) La falta de ingreso dentro del plazo establecido en la normativa de cada tributo de la totalidad o parte de la deuda tributaria.

b) La obtención indebida de una devolución derivada de la normativa de cada tributo.

c) La solicitud indebida de una devolución, beneficio o incentivo fiscal.

d) La determinación o acreditación improcedente de partidas positivas o negativas o créditos tributarios a compensar o deducir en la base o en la cuota de declaraciones futuras, propias o de terceros.

2\. El incumplimiento a que se refiere el apartado anterior constituirá infracción tributaria exclusivamente cuando se acredite la existencia de igualdad sustancial entre el caso objeto de regularización y aquel o aquellos otros supuestos en los que se hubiera establecido criterio administrativo y éste hubiese sido hecho público para general conocimiento antes del inicio del plazo para la presentación de la correspondiente declaración o autoliquidación.

A estos efectos se entenderá por criterio administrativo el establecido por aplicación de lo dispuesto en el apartado 2 del artículo 15 de esta Ley.

Reglamentariamente se regulará la publicidad del criterio administrativo derivado de los informes establecidos en el apartado 2 del artículo 15 de esta Ley.

3\. La infracción tributaria prevista en este artículo será grave.

4\. La sanción consistirá en:

a) Multa pecuniaria proporcional del 50 % de la cuantía no ingresada en el supuesto del apartado 1.a).

b) Multa pecuniaria proporcional del 50 % la cantidad devuelta indebidamente en el supuesto del apartado 1.b).

c) Multa pecuniaria proporcional del 15 % de la cantidad indebidamente solicitada en el supuesto del apartado 1.c).

d) Multa pecuniaria proporcional del 15 % del importe de las cantidades indebidamente determinadas o acreditadas, si se trata de partidas a compensar o deducir en la base imponible, o del 50 % si se trata de partidas a deducir en la cuota o de créditos tributarios aparentes, en el supuesto del apartado 1.d).

5\. Las infracciones y sanciones reguladas en este artículo serán incompatibles con las que corresponderían por las reguladas en los artículos 191, 193, 194 y 195 de esta Ley.

6\. En los supuestos regulados en este artículo resultará de aplicación lo dispuesto en el artículo 188 de esta Ley.

  <small>Se añade por el art. único.35 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#aunico](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>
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

## 1. Las cinco salidas y cómo se leen en el texto

| Salida | Precepto | Lectura que fija este fichero |
| :--- | :--- | :--- |
| `infringement_class` | 206 bis.3 | «La infracción tributaria prevista en este artículo **será grave**»: siempre `Serious`, sin condición y sin gradación, en las cuatro letras del apartado 1. |
| `sanction_base` | 206 bis.4 | La magnitud que nombra cada letra del apartado 1 tal como la entrega el llamador: «la cuantía no ingresada» (a), «la cantidad devuelta indebidamente» (b), «la cantidad indebidamente solicitada» (c) e «el importe de las cantidades indebidamente determinadas o acreditadas» (d). Sin prorrateo, sin suma y sin segunda conversión. |
| `penalty_percentage` | 206 bis.4 | Fracción `decimal`: `0.50` en a), `0.50` en b), `0.15` en c), `0.15` en d) si las partidas van «a compensar o deducir en la base imponible» y `0.50` si van «a deducir en la cuota o [son] créditos tributarios aparentes». |
| `incompatible_with_articles_191_193_194_195_penalties` | 206 bis.5 | «serán incompatibles con las que corresponderían por las reguladas en los artículos 191, 193, 194 y 195»: constante `true`. El precepto no nombra el art. 192 y el módulo no extiende la lista (art. 14 LGT: prohibición de la analogía). |
| `article_188_reductions_apply` | 206 bis.6 | «resultará de aplicación lo dispuesto en el artículo 188»: constante `true`, sin condiciones. La reducción la calcula `W6-SAN-07`; aquí solo se publica que procede. |

Las tres primeras dependen de la cuantía y de la letra; las dos últimas son mandatos sin excepción y
este fichero los fija en todos los casos, también en los del §9.

**El porcentaje es una fracción, no un porcentaje en tanto por ciento.** El fragmento congelado lo
declara `decimal` y su `rounding_notes` lo dice: «se publican como fracciones `decimal`; el importe lo
obtiene el consumidor con un único producto `money * decimal`» (ADR 003 §3.c.1 y §3.e.2). Por eso los
casos afirman `0.50` y `0.15`, y la columna «multa que resulta al consumidor» de las tablas es solo
documentación del producto único que el módulo **no** calcula.

**Los umbrales del ticket, 15 % y 50 %.** No son umbrales de comparación: ninguna entrada se compara
contra ellos, son las fracciones fijas del art. 206 bis.4. Su frontera es el literal exacto —`0.15` y
`0.50`, sin céntimo de tolerancia porque son `decimal` y no `money`—, y su evidencia es que la
fracción no se mueve con la cuantía: barrido de la cuantía en `$0.00`, `$0.01`, un importe con céntimos
y un importe negativo en cada una de las cuatro letras, más la misma cuantía de `$42.00` en las cuatro
(§6), donde solo cambia la letra.

**El signo de la base.** `sanction_base` devuelve la magnitud del apartado 1 con el signo con que llega:
un importe negativo **no** se acota en `$0` (ADR 023 §2: «un gasto, una base o un sumando de la base
negativos conservan su signo»; ADR 003 §4.1 reserva el suelo `$0` para las deducciones en cuota y para
cada sumando de la base, que no es este caso). El art. 206 bis no acota nada en `$0` en ninguna de sus
letras. Los casos `*_MinusOneCent` y `*_Negative` de los §§2 a 5 fijan esa lectura.

**La puerta del tipo (§9).** El apartado 2 dice que el incumplimiento «constituirá infracción
tributaria **exclusivamente** cuando se acredite» la igualdad sustancial con el criterio administrativo
publicado antes del plazo, y el apartado 1 exige que la regularización se hubiese efectuado «mediante la
aplicación de lo dispuesto en el artículo 15». Son tres hechos conjuntos —el `internal
regularisation_requirements_met` de la spec— y sin ellos no hay «sanción» a la que el apartado 4 pueda
dar base: los casos del §9 afirman `sanction_base = $0.00` con independencia de la cuantía entregada.

## 2. Art. 206 bis.1.a) y 4.a): 50 % de la cuantía no ingresada

«Multa pecuniaria proporcional del 50 % de la cuantía no ingresada en el supuesto del apartado 1.a)».
La base es la cuantía que el llamador entrega como no ingresada; la fracción, `0.50`.

| Caso | `amount` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | ---: | ---: | :--- | ---: |
| `A_Zero` | `$0.00` | `$0.00` | `0.50` | `Serious` | `$0.00` |
| `A_OneCent` | `$0.01` | `$0.01` | `0.50` | `Serious` | `$0.01` |
| `A_Typical` | `$12,345.67` | `$12,345.67` | `0.50` | `Serious` | `$6,172.84` |
| `A_MinusOneCent` | `-$0.01` | `-$0.01` | `0.50` | `Serious` | `-$0.01` |
| `A_Negative` | `-$1,234.56` | `-$1,234.56` | `0.50` | `Serious` | `-$617.28` |
| `A_Large` | `$999,999.99` | `$999,999.99` | `0.50` | `Serious` | `$500,000.00` |

Cálculo a mano de la columna de la multa (documentación, no salida del módulo): `$0.00 * 0.50 =
$0.00`; `$0.01 * 0.50 = $0.005`, que redondea a `$0.01` (el céntimo se aleja de cero, `docs/CATALA_1X_SPEC.md`
§2); `$12,345.67 * 0.50 = $6,172.835`, que redondea a `$6,172.84`; `-$0.01 * 0.50 = -$0.005`, que
redondea a `-$0.01`; `-$1,234.56 * 0.50 = -$617.28`; `$999,999.99 * 0.50 = $499,999.995`, que redondea a
`$500,000.00`.

```catala
#[test]
declaration scope Test_W6SAN06_A_Zero:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_A_Zero:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_A_OneCent:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_A_OneCent:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.01
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_A_Typical:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_A_Typical:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $12,345.67
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $12,345.67
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_A_MinusOneCent:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_A_MinusOneCent:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$0.01
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = -$0.01
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_A_Negative:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_A_Negative:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$1,234.56
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = -$1,234.56
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_A_Large:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_A_Large:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $999,999.99
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $999,999.99
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


## 3. Art. 206 bis.1.b) y 4.b): 50 % de la cantidad devuelta indebidamente

«Multa pecuniaria proporcional del 50 % la cantidad devuelta indebidamente en el supuesto del apartado
1.b)» —el BOE omite la preposición «de» y así se copia arriba—. Misma fracción que la letra a), pero la
base es la cantidad **devuelta** indebidamente, no la no ingresada.

| Caso | `amount` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | ---: | ---: | :--- | ---: |
| `B_Zero` | `$0.00` | `$0.00` | `0.50` | `Serious` | `$0.00` |
| `B_OneCent` | `$0.01` | `$0.01` | `0.50` | `Serious` | `$0.01` |
| `B_Typical` | `$3,456.78` | `$3,456.78` | `0.50` | `Serious` | `$1,728.39` |
| `B_Negative` | `-$3,456.78` | `-$3,456.78` | `0.50` | `Serious` | `-$1,728.39` |

Cálculo a mano de la multa: `$0.01 * 0.50 = $0.005` → `$0.01`; `$3,456.78 * 0.50 = $1,728.39`;
`-$3,456.78 * 0.50 = -$1,728.39`. El caso `B_Zero` es el umbral `$0.00` del importe por el lado de la
devolución: la base es `$0.00` y la fracción sigue siendo `0.50`, porque el apartado 4 no condiciona la
fracción al tamaño de la base.

```catala
#[test]
declaration scope Test_W6SAN06_B_Zero:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_B_Zero:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_B_OneCent:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_B_OneCent:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.01
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_B_Typical:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_B_Typical:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $3,456.78
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $3,456.78
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_B_Negative:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_B_Negative:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$3,456.78
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = -$3,456.78
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


## 4. Art. 206 bis.1.c) y 4.c): 15 % de la cantidad indebidamente solicitada

«Multa pecuniaria proporcional del 15 % de la cantidad indebidamente solicitada en el supuesto del
apartado 1.c)». Fracción `0.15`, la mitad que las dos anteriores: una petición indebida que no llega a
devolverse se castiga al 15 %, no al 50 %. Es el umbral del 15 % del ticket, y el caso
`Same_Amount_Refund_Obtained_Fifty` del §6 lo compara con la letra b) sobre la misma cuantía.

| Caso | `amount` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | ---: | ---: | :--- | ---: |
| `C_Zero` | `$0.00` | `$0.00` | `0.15` | `Serious` | `$0.00` |
| `C_OneCent` | `$0.01` | `$0.01` | `0.15` | `Serious` | `$0.00` |
| `C_Typical` | `$3,456.78` | `$3,456.78` | `0.15` | `Serious` | `$518.52` |
| `C_Negative` | `-$3,456.78` | `-$3,456.78` | `0.15` | `Serious` | `-$518.52` |

Cálculo a mano de la multa: `$0.00 * 0.15 = $0.00`; `$0.01 * 0.15 = $0.0015` → `$0.00` (el céntimo
no llega a medio céntimo: `0.15` céntimos redondean a `0.00`); `$3,456.78 * 0.15 = $518.517` →
`$518.52`; `-$3,456.78 * 0.15 = -$518.517` → `-$518.52`.

```catala
#[test]
declaration scope Test_W6SAN06_C_Zero:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_C_Zero:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_C_OneCent:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_C_OneCent:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.01
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_C_Typical:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_C_Typical:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $3,456.78
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $3,456.78
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_C_Negative:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_C_Negative:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$3,456.78
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = -$3,456.78
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


## 5. Art. 206 bis.1.d) y 4.d): 15 % en la base imponible y 50 % en la cuota

La letra d) del apartado 1 tipifica «la determinación o acreditación improcedente de partidas positivas
o negativas o créditos tributarios a compensar o deducir en la base o en la cuota de declaraciones
futuras, propias o de terceros», y su multa del apartado 4.d) es una u otra según dónde se compensen o
deduzcan las partidas: «del 15 % del importe de las cantidades indebidamente determinadas o acreditadas,
si se trata de partidas a compensar o deducir en la base imponible, o del 50 % si se trata de partidas a
deducir en la cuota o de créditos tributarios aparentes». La entrada `improper_items_relate_to_taxable_base`
es ese hecho: `true` = partidas en la base imponible, `false` = partidas en la cuota o créditos
tributarios aparentes.

### 5.1. Partidas a compensar o deducir en la base imponible: 15 %

| Caso | `amount` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | ---: | ---: | :--- | ---: |
| `D_Base_Zero` | `$0.00` | `$0.00` | `0.15` | `Serious` | `$0.00` |
| `D_Base_OneCent` | `$0.01` | `$0.01` | `0.15` | `Serious` | `$0.00` |
| `D_Base_Typical` | `$8,765.43` | `$8,765.43` | `0.15` | `Serious` | `$1,314.81` |
| `D_Base_Negative` | `-$8,765.43` | `-$8,765.43` | `0.15` | `Serious` | `-$1,314.81` |

Cálculo a mano de la multa: `$0.00 * 0.15 = $0.00`; `$0.01 * 0.15 = $0.0015` → `$0.00`;
`$8,765.43 * 0.15 = $1,314.8145` → `$1,314.81`; `-$8,765.43 * 0.15 = -$1,314.8145` → `-$1,314.81`.

```catala
#[test]
declaration scope Test_W6SAN06_D_Base_Zero:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Base_Zero:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_D_Base_OneCent:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Base_OneCent:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.01
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_D_Base_Typical:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Base_Typical:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $8,765.43
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $8,765.43
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_D_Base_Negative:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Base_Negative:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$8,765.43
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = -$8,765.43
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


### 5.2. Partidas a deducir en la cuota o créditos tributarios aparentes: 50 %

| Caso | `amount` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | ---: | ---: | :--- | ---: |
| `D_Quota_OneCent` | `$0.01` | `$0.01` | `0.50` | `Serious` | `$0.01` |
| `D_Quota_Typical` | `$8,765.43` | `$8,765.43` | `0.50` | `Serious` | `$4,382.72` |
| `D_Quota_Negative` | `-$8,765.43` | `-$8,765.43` | `0.50` | `Serious` | `-$4,382.72` |
| `D_Quota_Large` | `$999,999.99` | `$999,999.99` | `0.50` | `Serious` | `$500,000.00` |

Cálculo a mano de la multa: `$0.01 * 0.50 = $0.005` → `$0.01`; `$8,765.43 * 0.50 = $4,382.715` →
`$4,382.72`; `-$8,765.43 * 0.50 = -$4,382.715` → `-$4,382.72`; `$999,999.99 * 0.50 = $499,999.995` →
`$500,000.00`. La base es la misma que en 5.1 a igual cuantía: la letra d) no cambia el importe por el
que se multiplica, solo la fracción.

```catala
#[test]
declaration scope Test_W6SAN06_D_Quota_OneCent:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Quota_OneCent:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $0.01
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $0.01
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_D_Quota_Typical:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Quota_Typical:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $8,765.43
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $8,765.43
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_D_Quota_Negative:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Quota_Negative:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals -$8,765.43
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = -$8,765.43
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_D_Quota_Large:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_D_Quota_Large:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $999,999.99
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $999,999.99
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


## 6. El porcentaje depende de la letra, no de la cuantía

Misma cuantía de `$42.00` en las cuatro letras (y en las dos ramas de la letra d). El art. 206 bis.4 no
liga la fracción al tamaño de la base en ningún caso, y el apartado 1 separa cuatro supuestos con dos
fracciones distintas. `$42.00 * 0.50 = $21.00` y `$42.00 * 0.15 = $6.30`.

| Caso | `amount` | `improper_items_relate_to_taxable_base` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | :---: | ---: | ---: | :--- | ---: |
| `Same_Amount_Failure_Fifty` | `$42.00` | `false` | `$42.00` | `0.50` | `Serious` | `$21.00` |
| `Same_Amount_Refund_Obtained_Fifty` | `$42.00` | `false` | `$42.00` | `0.50` | `Serious` | `$21.00` |
| `Same_Amount_Requested_Fifteen` | `$42.00` | `false` | `$42.00` | `0.15` | `Serious` | `$6.30` |
| `Same_Amount_Items_Base_Fifteen` | `$42.00` | `true` | `$42.00` | `0.15` | `Serious` | `$6.30` |
| `Same_Amount_Items_Quota_Fifty` | `$42.00` | `false` | `$42.00` | `0.50` | `Serious` | `$21.00` |

```catala
#[test]
declaration scope Test_W6SAN06_Same_Amount_Failure_Fifty:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Same_Amount_Failure_Fifty:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $42.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $42.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Same_Amount_Refund_Obtained_Fifty:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Same_Amount_Refund_Obtained_Fifty:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $42.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $42.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Same_Amount_Requested_Fifteen:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Same_Amount_Requested_Fifteen:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $42.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $42.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Same_Amount_Items_Base_Fifteen:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Same_Amount_Items_Base_Fifteen:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $42.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $42.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Same_Amount_Items_Quota_Fifty:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Same_Amount_Items_Quota_Fifty:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $42.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $42.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


## 7. `improper_items_relate_to_taxable_base` solo pesa en la letra d)

Las letras a), b) y c) del apartado 4 tienen una fracción única y no miran el tipo de partida; solo la
letra d) la hace depender de si las partidas van a la base imponible o a la cuota. El llamador puede
entregar la bandera en cualquiera de sus dos valores en las letras a) a c), y la fracción no se mueve:
`$2,000.00 * 0.50 = $1,000.00` y `$2,000.00 * 0.15 = $300.00`.

| Caso | `amount` | `improper_items_relate_to_taxable_base` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | :---: | ---: | ---: | :--- | ---: |
| `Flag_True_Failure_Fifty` | `$2,000.00` | `true` | `$2,000.00` | `0.50` | `Serious` | `$1,000.00` |
| `Flag_False_Failure_Fifty` | `$2,000.00` | `false` | `$2,000.00` | `0.50` | `Serious` | `$1,000.00` |
| `Flag_True_Refund_Obtained_Fifty` | `$2,000.00` | `true` | `$2,000.00` | `0.50` | `Serious` | `$1,000.00` |
| `Flag_True_Requested_Fifteen` | `$2,000.00` | `true` | `$2,000.00` | `0.15` | `Serious` | `$300.00` |
| `Flag_False_Requested_Fifteen` | `$2,000.00` | `false` | `$2,000.00` | `0.15` | `Serious` | `$300.00` |

```catala
#[test]
declaration scope Test_W6SAN06_Flag_True_Failure_Fifty:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Flag_True_Failure_Fifty:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $2,000.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $2,000.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Flag_False_Failure_Fifty:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Flag_False_Failure_Fifty:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $2,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $2,000.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Flag_True_Refund_Obtained_Fifty:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Flag_True_Refund_Obtained_Fifty:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $2,000.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $2,000.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Flag_True_Requested_Fifteen:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Flag_True_Requested_Fifteen:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $2,000.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $2,000.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Flag_False_Requested_Fifteen:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Flag_False_Requested_Fifteen:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $2,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $2,000.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


## 8. Art. 206 bis.3: la clase es grave en las cuatro letras

«La infracción tributaria prevista en este artículo será grave.»: la clase no depende de la letra, ni de
la cuantía, ni del tipo de partida. Se fija con los cinco casos de control, que además comprueban las
otras dos salidas constantes (apartados 5 y 6) en la misma sesión.

| Caso | `amount` | `improper_items_relate_to_taxable_base` | `sanction_base` | `penalty_percentage` | `infringement_class` | (multa que resulta al consumidor) |
| :--- | ---: | :---: | ---: | ---: | :--- | ---: |
| `Class_Failure` | `$700.00` | `false` | `$700.00` | `0.50` | `Serious` | `$350.00` |
| `Class_Refund_Obtained` | `$700.00` | `false` | `$700.00` | `0.50` | `Serious` | `$350.00` |
| `Class_Refund_Requested` | `$700.00` | `false` | `$700.00` | `0.15` | `Serious` | `$105.00` |
| `Class_Items_Base` | `$700.00` | `true` | `$700.00` | `0.15` | `Serious` | `$105.00` |
| `Class_Items_Quota` | `$700.00` | `false` | `$700.00` | `0.50` | `Serious` | `$350.00` |

```catala
#[test]
declaration scope Test_W6SAN06_Class_Failure:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Class_Failure:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $700.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $700.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Class_Refund_Obtained:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Class_Refund_Obtained:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundObtained
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $700.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $700.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Class_Refund_Requested:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Class_Refund_Requested:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperRefundRequested
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $700.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $700.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Class_Items_Base:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Class_Items_Base:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $700.00
  definition result.improper_items_relate_to_taxable_base equals true
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $700.00
  assertion result.penalty_percentage = 0.15
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```

```catala
#[test]
declaration scope Test_W6SAN06_Class_Items_Quota:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Class_Items_Quota:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $700.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.infringement_class = Serious
  assertion result.sanction_base = $700.00
  assertion result.penalty_percentage = 0.50
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.article_188_reductions_apply = true
```


## 9. Art. 206 bis.1 y .2: sin los tres hechos no hay infracción ni base de la sanción

El apartado 1 exige que la regularización se hubiese efectuado «mediante la aplicación de lo dispuesto en
el artículo 15» y que se hubiese acreditado una de las cuatro situaciones; el apartado 2 exige además,
«exclusivamente», la igualdad sustancial con un criterio administrativo hecho público «antes del inicio
del plazo para la presentación de la correspondiente declaración o autoliquidación». Faltando cualquiera
de los tres hechos no hay infracción del art. 206 bis, y sin infracción no hay «sanción» a la que el
apartado 4 pueda señalar base: `sanction_base` es `$0.00` en los cinco casos, también con cuantía
negativa y en la rama de la cuota.

| Caso | `regularisation_under_article_15` | `substantially_identical_case_to_administrative_criterion` | `administrative_criterion_published_before_filing_deadline` | `situation` | `amount` | `sanction_base` |
| :--- | :---: | :---: | :---: | :---: | ---: | ---: |
| `No_Article_15` | `false` | `true` | `true` | 1.a) | `$1,000.00` | `$0.00` |
| `No_Substantial_Equality` | `true` | `false` | `true` | 1.a) | `$1,000.00` | `$0.00` |
| `Criterion_After_Deadline` | `true` | `true` | `false` | 1.a) | `$1,000.00` | `$0.00` |
| `No_Requirements_At_All` | `false` | `false` | `false` | 1.a) | `$1,000.00` | `$0.00` |
| `No_Requirements_Items_Quota_Negative` | `false` | `false` | `false` | 1.d) | `-$1,234.56` | `$0.00` |

Estos casos **no** afirman `penalty_percentage` ni `infringement_class`: la spec congelada no dice qué
publican esas dos salidas cuando el tipo no se cumple, y el art. 206 bis no lo resuelve —el apartado 3
califica «la infracción prevista en este artículo», que en esta rama no existe, y la enumeración
`LgtInfringementClass` no tiene un constructor para «ninguna»—. Se deja abierto en el cierre JSON en
lugar de convertir una conjetura en un rojo del cruce ciego.

```catala
#[test]
declaration scope Test_W6SAN06_No_Article_15:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_No_Article_15:
  definition result.regularisation_under_article_15 equals false
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $1,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.sanction_base = $0.00
```

```catala
#[test]
declaration scope Test_W6SAN06_No_Substantial_Equality:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_No_Substantial_Equality:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals false
  definition result.administrative_criterion_published_before_filing_deadline equals true
  definition result.amount equals $1,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.sanction_base = $0.00
```

```catala
#[test]
declaration scope Test_W6SAN06_Criterion_After_Deadline:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_Criterion_After_Deadline:
  definition result.regularisation_under_article_15 equals true
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals true
  definition result.administrative_criterion_published_before_filing_deadline equals false
  definition result.amount equals $1,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.sanction_base = $0.00
```

```catala
#[test]
declaration scope Test_W6SAN06_No_Requirements_At_All:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_No_Requirements_At_All:
  definition result.regularisation_under_article_15 equals false
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.FailureToPay
  definition result.substantially_identical_case_to_administrative_criterion equals false
  definition result.administrative_criterion_published_before_filing_deadline equals false
  definition result.amount equals $1,000.00
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.sanction_base = $0.00
```

```catala
#[test]
declaration scope Test_W6SAN06_No_Requirements_Items_Quota_Negative:
  output result scope Lgt_penalty_norm_conflict.LgtPenaltyNormConflict

scope Test_W6SAN06_No_Requirements_Items_Quota_Negative:
  definition result.regularisation_under_article_15 equals false
  definition result.situation equals Lgt_penalty_norm_conflict.LgtConflictPenaltySituation.ImproperItemsDetermined
  definition result.substantially_identical_case_to_administrative_criterion equals false
  definition result.administrative_criterion_published_before_filing_deadline equals false
  definition result.amount equals -$1,234.56
  definition result.improper_items_relate_to_taxable_base equals false
  assertion result.incompatible_with_articles_191_193_194_195_penalties = true
  assertion result.sanction_base = $0.00
```


## 10. Cobertura de umbrales y de clases de entrada

| Umbral del backlog | Artículo | Puntos probados | Casos |
| :--- | :--- | :--- | :--- |
| `$0.00` (frontera inferior de la cuantía) | 206 bis.4 (la base de la sanción de las cuatro letras) | `$0.00` exacto, `$0.01`, `$12,345.67`, `$42.00`, `$999,999.99` y, por el lado negativo, `-$0.01`, `-$1,234.56`, `-$3,456.78` y `-$8,765.43` | `A_Zero`, `A_OneCent`, `A_Typical`, `A_Large`, `A_MinusOneCent`, `A_Negative`, `B_Zero`, `B_OneCent`, `B_Typical`, `B_Negative`, `C_Zero`, `C_OneCent`, `C_Typical`, `C_Negative`, `D_Base_Zero`, `D_Base_OneCent`, `D_Base_Typical`, `D_Base_Negative`, `D_Quota_OneCent`, `D_Quota_Typical`, `D_Quota_Negative`, `D_Quota_Large` |
| `15 %` | 206 bis.4.c) y 4.d) (partidas a compensar o deducir en la base imponible) | literal exacto `0.15` en 14 casos, con la cuantía en `$0.00`, `$0.01`, `$3,456.78`, `-$3,456.78`, `$8,765.43`, `-$8,765.43`, `$42.00`, `$2,000.00`, `$700.00` | `C_Zero`, `C_OneCent`, `C_Typical`, `C_Negative`, `D_Base_Zero`, `D_Base_OneCent`, `D_Base_Typical`, `D_Base_Negative`, `Same_Amount_Requested_Fifteen`, `Same_Amount_Items_Base_Fifteen`, `Flag_True_Requested_Fifteen`, `Flag_False_Requested_Fifteen`, `Class_Refund_Requested`, `Class_Items_Base` |
| `50 %` | 206 bis.4.a), 4.b) y 4.d) (partidas a deducir en la cuota o créditos tributarios aparentes) | literal exacto `0.50` en 23 casos, con la cuantía en `$0.00`, `$0.01`, `$12,345.67`, `-$0.01`, `-$1,234.56`, `$999,999.99`, `$3,456.78`, `-$3,456.78`, `$8,765.43`, `-$8,765.43`, `$42.00`, `$2,000.00`, `$700.00` | `A_Zero`, `A_OneCent`, `A_Typical`, `A_MinusOneCent`, `A_Negative`, `A_Large`, `B_OneCent`, `B_Zero`, `B_Typical`, `B_Negative`, `D_Quota_OneCent`, `D_Quota_Typical`, `D_Quota_Negative`, `D_Quota_Large`, `Same_Amount_Failure_Fifty`, `Same_Amount_Refund_Obtained_Fifty`, `Same_Amount_Items_Quota_Fifty`, `Flag_True_Failure_Fifty`, `Flag_False_Failure_Fifty`, `Flag_True_Refund_Obtained_Fifty`, `Class_Failure`, `Class_Refund_Obtained`, `Class_Items_Quota` |

Los dos umbrales en porcentaje no son umbrales de comparación (no hay ninguna entrada que se compare
contra el 15 % ni contra el 50 %), así que su frontera es el literal exacto de la fracción y no admite
`u - 0.01` ni `u + 0.01`: `0.1499` y `0.1501` no son salidas que el texto autorice en ningún caso. La
evidencia que este fichero da es el literal exacto en las dos fracciones y el barrido de la cuantía
alrededor de `$0.00` con la fracción inmóvil.

La clase de entrada declarada por el ticket queda cubierta así:

- `negative_money`: importes negativos literales `-$0.01`, `-$1,234.56`, `-$3,456.78` y `-$8,765.43`, en
  los casos `A_MinusOneCent`, `A_Negative`, `B_Negative`, `C_Negative`, `D_Base_Negative`,
  `D_Quota_Negative` y `No_Requirements_Items_Quota_Negative`.

El contrato no declara listas, ni divisores, ni fechas, así que las clases `empty_and_singleton_list`,
`zero_divisor` y `boundary_dates` no tienen aquí ningún campo sobre el que ejercerse y el ticket no las
exige.

## 11. Lo que este fichero no puede probar

- El `internal regularisation_requirements_met` no es accesible desde un *scope* de prueba: su
  conjunción se prueba por su efecto en `sanction_base` (§9), no por su valor.
- El importe de la multa no es una salida del contrato: el módulo publica la base y la fracción y el
  consumidor multiplica una sola vez. Las columnas «multa que resulta al consumidor» de las tablas son
  aritmética de contraste para el auditor, no aserciones.
- La reducción del art. 188 que el apartado 6 manda aplicar se calcula en `W6-SAN-07`; aquí solo se fija
  que procede.
- El efecto de la incompatibilidad del apartado 5 sobre la sanción de los arts. 191, 193, 194 y 195 —cuál
  de las dos se aplica en la liquidación— es del integrador, no de este módulo: el art. 206 bis.5 solo
  declara que no se acumulan, y eso es lo que fija esta salida constante.
