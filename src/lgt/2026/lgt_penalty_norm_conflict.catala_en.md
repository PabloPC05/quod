> Module Lgt_penalty_norm_conflict
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-06 — Infracción en supuestos de conflicto en la aplicación de la norma tributaria (art. 206 bis)

Modela la infracción que la Ley 34/2015 añadió al título IV de la Ley 58/2003 para las
regularizaciones practicadas por la vía del conflicto en la aplicación de la norma tributaria del
art. 15: el tipo de las cuatro situaciones del apartado 1, los dos requisitos del apartado 2, la
clase del apartado 3 y los porcentajes del apartado 4, junto con la incompatibilidad del
apartado 5 y la remisión del apartado 6 al art. 188.

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), entrada `LGT_58_2003` del
`sources/MANIFEST.json`: los arts. 15 y 206 bis. Las notas `<small>` de consolidación se copian sin
el `>` inicial, que en Catala es una directiva de módulo.

## Alcance del módulo

- `LgtConflictPenaltySituation` — art. 206 bis.1, letras a) a d): las cuatro situaciones típicas del
  incumplimiento, que la enumeración nombra una a una porque cada una lleva su propio porcentaje en
  el apartado 4.
- `LgtPenaltyNormConflict` — arts. 206 bis.1 a 206 bis.6: la conjunción del tipo, la clase de la
  infracción, la base de la sanción y el porcentaje aplicable, con las dos remisiones de los
  apartados 5 y 6 publicadas como booleanos.

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 15.1.a) y b): la definición del conflicto —actos artificiosos o impropios y ausencia de
  efectos relevantes distintos del ahorro fiscal— es el supuesto que regulariza
  `Lgt_qualification_abuse_and_simulation` (`W6-SAN-01`); aquí entra ya declarado y con el informe
  previo favorable de la Comisión consultiva del art. 15.2 incorporado (ADR 019 §3, decisión 4).
- Art. 206 bis.2, párrafos segundo y tercero: la definición del criterio administrativo y la
  publicidad que se regulará reglamentariamente no añaden un hecho nuevo al tipo; los dos hechos que
  el párrafo primero exige entran por separado del llamador.
- Arts. 191, 193, 194 y 195: la sanción de los preceptos tipificadores desplazados por el art. 206
  bis.5 es de los tickets `W6-SAN-03` a `W6-SAN-05`; este módulo solo publica la incompatibilidad.
- Art. 188: la reducción por conformidad y por pago se cuantifica en `W6-SAN-07`; el apartado 6 solo
  publica que procede.

## 1. Conflicto en la aplicación de la norma tributaria (art. 15)

###### Artículo 15. Conflicto en la aplicación de la norma tributaria.

1\. Se entenderá que existe conflicto en la aplicación de la norma tributaria cuando se evite total o parcialmente la realización del hecho imponible o se minore la base o la deuda tributaria mediante actos o negocios en los que concurran las siguientes circunstancias:

a) Que, individualmente considerados o en su conjunto, sean notoriamente artificiosos o impropios para la consecución del resultado obtenido.

b) Que de su utilización no resulten efectos jurídicos o económicos relevantes, distintos del ahorro fiscal y de los efectos que se hubieran obtenido con los actos o negocios usuales o propios.

2\. Para que la Administración tributaria pueda declarar el conflicto en la aplicación de la norma tributaria será necesario el previo informe favorable de la Comisión consultiva a que se refiere el artículo 159 de esta ley.

3\. En las liquidaciones que se realicen como resultado de lo dispuesto en este artículo se exigirá el tributo aplicando la norma que hubiera correspondido a los actos o negocios usuales o propios o eliminando las ventajas fiscales obtenidas, y se liquidarán intereses de demora.

<small>Se modifica el apartado 3 por el art. único.3 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#aunico](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>

<small>Téngase en cuenta para su aplicación la disposición transitoria única.1 de la citada Ley.</small>

- **Modelado.** El art. 15 se transcribe porque el art. 206 bis.1 lo nombra como el cauce de la
  regularización que la infracción presupone, y porque el art. 206 bis.2 remite a su apartado 2 para
  definir el criterio administrativo. La declaración del conflicto no se modela aquí: la publica
  `Lgt_qualification_abuse_and_simulation` (`W6-SAN-01`) y entra como hecho del llamador.

## 2. Infracción en supuestos de conflicto en la aplicación de la norma tributaria (art. 206 bis)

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

- **Modelado.** El apartado 1 describe el hecho típico con dos piezas: la regularización por la vía
  del art. 15 —hecho del llamador `regularisation_under_article_15`, que publica `W6-SAN-01`— y una
  de las cuatro situaciones de las letras a) a d), que entra como constructor de
  `LgtConflictPenaltySituation`. La enumeración no duplica la de partidas del art. 195 (`W6-SAN-05`).
- **Modelado.** El apartado 2 no es una excusa sino un requisito del tipo: el incumplimiento
  «constituirá infracción tributaria **exclusivamente** cuando» concurran la igualdad sustancial con
  un criterio administrativo y su publicación antes del inicio del plazo de presentación. Los dos
  hechos entran por separado del llamador y se conjuntan con el del art. 15 en el `internal`
  `regularisation_requirements_met`, para que el auditor vea las tres piezas y la existencia de la
  infracción se publique en una sola (ADR 019 §3, decisión 4).
- **Modelado.** El apartado 3 califica la infracción como grave sin excepciones ni umbrales:
  `infringement_class` se publica con el constructor `Serious` de `LgtInfringementClass`, la
  enumeración única de la oleada que declara `Lgt_penalty_common_rules` (AGENTS.md §1.3 y ADR 019
  §2).
- **Modelado.** El apartado 4 fija la base de la sanción en «la cuantía no ingresada» (letra a),
  «la cantidad devuelta indebidamente» (letra b), «la cantidad indebidamente solicitada» (letra c) y
  «el importe de las cantidades indebidamente determinadas o acreditadas» (letra d): una sola
  magnitud, sin prorrateo ni suma, que llega ya cuantificada en `amount` y no se vuelve a redondear
  (ADR 003 §3.d). Sin la conjunción del tipo no hay cuantía que sancionar y la base es `$0`.
- **Modelado.** El apartado 4 publica los porcentajes como fracciones `decimal` —50 por ciento en
  a) y b), 15 por ciento en c) y, en d), 15 por ciento si las partidas son de base y 50 por ciento si
  son de cuota o créditos tributarios aparentes— y el importe de la multa lo obtiene el consumidor
  con un único producto `money * decimal` (ADR 003 §3.c.1 y §3.e.2). El módulo no multiplica aquí:
  una segunda operación sobre `money` redondearía dos veces (ADR 003 §3.d). La letra d) distingue
  las dos clases de partidas con el hecho `improper_items_relate_to_taxable_base`, porque importar
  la enumeración del art. 195 sería un `> Using` de un módulo de la misma tanda.
- **Modelado.** El apartado 5 no admite acumulación: la incompatibilidad se publica como salida
  booleana constante y no se extiende al art. 192, que el precepto no nombra (art. 14: prohibición
  de la analogía). El apartado 6 publica que la reducción del art. 188 procede, sin cuantificarla.
- **Modelado.** Un `amount` negativo no se recorta: no es una deducción en cuota sino la magnitud
  que nombra el precepto, y ADR 023 §2 manda conservar el signo de una base negativa en lugar de
  inventar un suelo que el texto no fija (ADR 003 §4.1).

## 3. Contrato de las entradas y de las salidas

Cada entrada lleva su contrato en el comentario `-- campo: valor` del bloque `catala`, junto a la
cita del precepto del que procede. Las cinco salidas del módulo son:

| Salida | Precepto | Significado |
| :--- | :--- | :--- |
| `infringement_class` | art. 206 bis.3 | la infracción es grave |
| `sanction_base` | art. 206 bis.1 y 4 | la cuantía que nombra la letra concurrente, `$0` sin tipo |
| `penalty_percentage` | art. 206 bis.4 | el porcentaje de la letra concurrente, como fracción |
| `incompatible_with_articles_191_193_194_195_penalties` | art. 206 bis.5 | no se acumula con esas sanciones |
| `article_188_reductions_apply` | art. 206 bis.6 | procede la reducción del art. 188 |

```catala-metadata
declaration enumeration LgtConflictPenaltySituation:
  # Art. 206 bis.1 LGT, letras a) a d).
  -- FailureToPay
  -- ImproperRefundObtained
  -- ImproperRefundRequested
  -- ImproperItemsDetermined

declaration scope LgtPenaltyNormConflict:
  # Art. 206 bis LGT: infracción en supuestos de conflicto en la aplicación de la norma tributaria.
  input regularisation_under_article_15 content boolean
  input situation content LgtConflictPenaltySituation
  input substantially_identical_case_to_administrative_criterion content boolean
  input administrative_criterion_published_before_filing_deadline content boolean
  input amount content money
  input improper_items_relate_to_taxable_base content boolean
  internal regularisation_requirements_met content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output penalty_percentage content decimal
  output incompatible_with_articles_191_193_194_195_penalties content boolean
  output article_188_reductions_apply content boolean
```

```catala
scope LgtPenaltyNormConflict:
  # Contrato del llamador (art. 206 bis.1): el incumplimiento se produce «mediante la realización
  # de actos o negocios cuya regularización se hubiese efectuado mediante la aplicación de lo
  # dispuesto en el artículo 15 de esta Ley».
  # -- regularisation_under_article_15: la Administración ha regularizado el caso por la vía del
  #    art. 15, con el previo informe favorable de la Comisión consultiva del art. 15.2 ya
  #    incorporado; lo publica `Lgt_qualification_abuse_and_simulation` (W6-SAN-01).
  # Contrato del llamador (art. 206 bis.1, letras a) a d)): «y en la que hubiese resultado
  # acreditada cualquiera de las siguientes situaciones».
  # -- situation: constructor que identifica cuál de las cuatro situaciones concurre.
  # Contrato del llamador (art. 206 bis.2): «cuando se acredite la existencia de igualdad
  # sustancial entre el caso objeto de regularización y aquel o aquellos otros supuestos en los que
  # se hubiera establecido criterio administrativo».
  # -- substantially_identical_case_to_administrative_criterion: concurre esa igualdad sustancial.
  # Contrato del llamador (art. 206 bis.2): «y éste hubiese sido hecho público para general
  # conocimiento antes del inicio del plazo para la presentación de la correspondiente declaración o
  # autoliquidación».
  # -- administrative_criterion_published_before_filing_deadline: el criterio administrativo estaba
  #    publicado antes de ese inicio de plazo, que fecha el Planner de deuda (W6-LGT-*); aquí entra
  #    el hecho ya contrastado.
  # Contrato del llamador (art. 206 bis.4): «la cuantía no ingresada» (letra a), «la cantidad
  # devuelta indebidamente» (letra b), «la cantidad indebidamente solicitada» (letra c) y «el
  # importe de las cantidades indebidamente determinadas o acreditadas» (letra d).
  # -- amount: esa cuantía, ya cuantificada por la regularización; es un importe legal en `money` y
  #    no se vuelve a redondear.
  # Contrato del llamador (art. 206 bis.4.d): las partidas improcedentes son «a compensar o deducir
  # en la base imponible» o «a deducir en la cuota o de créditos tributarios aparentes».
  # -- improper_items_relate_to_taxable_base: las partidas de la letra d) son de base imponible (15
  #    por ciento); en caso contrario son de cuota o créditos tributarios aparentes (50 por ciento).
  #    Solo se lee con el constructor `ImproperItemsDetermined`.

  # Art. 206 bis.1 y 206 bis.2: el tipo exige las tres piezas a la vez, porque el apartado 2 impone
  # las dos suyas «exclusivamente». Se publica como `internal` para que la conjunción quede a la
  # vista del auditor y la existencia de la infracción no se repita en tres salidas públicas (ADR
  # 019 §3, decisión 4).
  definition regularisation_requirements_met equals
    regularisation_under_article_15
      and substantially_identical_case_to_administrative_criterion
      and administrative_criterion_published_before_filing_deadline

  # Art. 206 bis.3: «La infracción tributaria prevista en este artículo será grave». El precepto no
  # admite otra clase ni la hace depender de ningún dato del llamador, así que la clase se publica
  # constante; la existencia de la infracción la publican las salidas de importe y de tipo, que
  # valen `$0` y `0.0` cuando la conjunción del tipo no concurre.
  definition infringement_class equals Serious

  # Art. 206 bis.1 y 206 bis.2: sin la conjunción del tipo no hay infracción ni cuantía que
  # sancionar, y la base de la sanción es `$0`. La regla general se escribe primero y la
  # excepción con el hecho positivo del tipo, no con una condición negativa (AGENTS.md §1.2).
  label art_206_bis_4_base_de_la_sancion
  definition sanction_base equals $0

  # Art. 206 bis.1 y 206 bis.4: con el tipo acreditado, la base es la cuantía que nombra la letra
  # concurrente, tal cual y sin prorrateo ni suma. No se acota en `$0`: el precepto no fija ese suelo
  # para una cuantía y ADR 023 §2 manda conservar el signo de una base negativa.
  exception art_206_bis_4_base_de_la_sancion
  definition sanction_base
  under condition regularisation_requirements_met
  consequence equals amount

  # Art. 206 bis.4: los porcentajes del precepto, como fracciones `decimal` para que el consumidor
  # haga un único producto `money * decimal` (ADR 003 §3.c.1 y §3.e.2). El 50 por ciento de las
  # letras a) y b), el 15 por ciento de la letra c) y, en la letra d), el 15 por ciento de las
  # partidas de base imponible y el 50 por ciento de las de cuota y de los créditos tributarios
  # aparentes. La fracción es un dato de la letra y no del caso, así que se publica siempre la que
  # corresponde a la situación: no se sustituye por `0.0` cuando el tipo no concurre, porque eso
  # afirmaría un porcentaje que el precepto no fija. Quien no es infractor lo publica la base, que
  # vale `$0`, y el importe de la multa sale `$0` con el producto del consumidor.
  definition penalty_percentage equals
    match situation with pattern
    -- FailureToPay: 50%
    -- ImproperRefundObtained: 50%
    -- ImproperRefundRequested: 15%
    -- ImproperItemsDetermined:
      if improper_items_relate_to_taxable_base then 15% else 50%

  # Art. 206 bis.5: «Las infracciones y sanciones reguladas en este artículo serán incompatibles con
  # las que corresponderían por las reguladas en los artículos 191, 193, 194 y 195 de esta Ley». El
  # precepto no admite acumulación, así que se publica constante. El art. 192 no se nombra y el
  # módulo no lo añade (art. 14: prohibición de la analogía).
  definition incompatible_with_articles_191_193_194_195_penalties equals true

  # Art. 206 bis.6: «En los supuestos regulados en este artículo resultará de aplicación lo
  # dispuesto en el artículo 188 de esta Ley». El módulo publica que procede; la cuantifica
  # `W6-SAN-07`.
  definition article_188_reductions_apply equals true
```
