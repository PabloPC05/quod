> Module Lis_net_tax
> Using Lis_gross_tax
> Using Lis_taxable_base

# Cuota líquida ordinaria del Impuesto sobre Sociedades: el art. 30.2 sin bonificaciones ni deducciones

Este módulo transcribe el art. 30.2 de la LIS y publica la **cuota líquida ordinaria** en un único
escenario: aquel en el que el llamador acredita que sobre la cuota íntegra **no procede ninguna
bonificación ni deducción** de la normativa del Impuesto. Fuera de ese escenario no hay cifra: el
estado lo dice y la cuota líquida queda `Absent`. No es un adaptador que aproxime el art. 30.2; es el
caso nulo del artículo, con su acreditación declarada por el llamador.

No transcribe ningún otro precepto: la cuota íntegra sale de `Lis_gross_tax` (art. 30.1, W4-IS-30), la
base de `Lis_taxable_base` (art. 10, W4-IS-07) y el tipo de `Lis_tax_rate` (art. 29, W4-IS-06), y este
módulo no recalcula ninguna de las tres.

La cuota **líquida** no es la cuota del Impuesto sobre Sociedades a ingresar: después vienen la
tributación mínima del art. 30 bis, la cuota diferencial y los pagos a cuenta, que ningún *scope*
publica. Publicar la líquida ordinaria como cuota final sería inventar el resto de la cadena.

| Paso | Precepto | Módulo invocado |
| :--- | :--- | :--- |
| Base imponible | Arts. 10.1 y 10.3 | `LisTaxableBase` (W4-IS-07) |
| Tipo de gravamen y escala | Art. 29.1 y DT 44.ª.2 | `LisTaxRate` (W4-IS-06) |
| Cuota íntegra | Art. 30.1 | `LisGrossTax` (W4-IS-30) |
| Bonificaciones y deducciones | Art. 30.2 | fuera de alcance: solo se admite el caso acreditado nulo |
| Cuota líquida ordinaria | Art. 30.2 | este módulo, con el suelo del «en ningún caso podrá ser negativa» |
| Cuota líquida mínima | Art. 30 bis | fuera de alcance: se declara con estado |
| Cuota diferencial y pagos a cuenta | Arts. 40 y 41 y art. 17 | fuera de alcance |

## 1. Artículo 30, apartado 2, del texto fijado

Texto literal copiado sin modificar de `sources/lis_27_2014/2026/BOE-A-2014-12328.md` (Ley 27/2014,
de 27 de noviembre, del Impuesto sobre Sociedades, BOE-A-2014-12328, texto consolidado fijado en
`sources/MANIFEST.json` con el commit `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), línea 1640:

###### 2\. Sobre la cuota íntegra se aplicarán las bonificaciones y deducciones que procedan previstas en la normativa del Impuesto dando lugar a la cuota líquida del mismo que, en ningún caso, podrá ser negativa.

Y el mismo fichero, líneas 1644 a 1650, para el precepto que queda fuera de alcance y se declara:

###### Artículo 30 bis. Tributación mínima.

1\. En el caso de contribuyentes cuyo importe neto de la cifra de negocios sea al menos de 20 millones de euros durante los 12 meses anteriores a la fecha en que se inicie el período impositivo o que tributen en el régimen de consolidación fiscal regulado en el capítulo VI del título VII de esta ley, con independencia de su importe neto de la cifra de negocios, la cuota líquida no podrá ser inferior al resultado de aplicar el 15 por ciento a la base imponible, minorada o incrementada, en su caso y según corresponda, por las cantidades derivadas del artículo 105 de esta ley y minorada en la Reserva por Inversiones regulada en el artículo 27 de la Ley 19/1994, de 6 de julio, de modificación del Régimen Económico y Fiscal de Canarias. Dicha cuota tendrá el carácter de cuota líquida mínima.

Lo dispuesto en el párrafo anterior no será de aplicación a los contribuyentes que tributen a los tipos de gravamen previstos en los apartados 3, 4 y 5 del artículo 29 de esta ley ni a las entidades de la Ley 11/2009, de 26 de octubre, por la que se regulan las Sociedades Anónimas Cotizadas de Inversión en el Mercado Inmobiliario.

A los efectos de determinar la cuota líquida mínima a la que se refiere el primer párrafo de éste apartado, el porcentaje señalado en el mismo será el 10 por ciento en las entidades de nueva creación que tributen al tipo del 15 por ciento según lo dispuesto en el apartado 1 del artículo 29 de esta ley, y el 18 por ciento si se trata de entidades que tributen al tipo de gravamen previsto en el primer párrafo del apartado 6 del artículo 29 de esta ley.

## 2. Contrato

```catala-metadata
declaration enumeration LisNetTaxAdjustmentsCertification:
  # Art. 30.2: el llamador acredita que sobre esta cuota íntegra no procede ninguna bonificación ni
  # deducción de la normativa del Impuesto. Es una acreditación explícita del hecho, no el valor por
  # defecto: sin ella el *scope* no publica cuota líquida.
  -- NetTaxAdjustmentsCertifiedNil
  # Art. 30.2: procede alguna bonificación o deducción, o no consta que no proceda ninguna. La cuota
  # líquida exige aplicarlas y este módulo no las modela ni las estima.
  -- NetTaxAdjustmentsPresentOrNotCertified

declaration enumeration LisNetTaxStatus:
  # Art. 30.2: hay cuota líquida ordinaria publicable. La cuota íntegra del art. 30.1 está
  # determinada, el llamador acredita el caso nulo de bonificaciones y deducciones y la entidad no
  # está obligada a la tributación mínima del art. 30 bis.
  -- NetTaxDetermined
  # Art. 30.1 y 30.2: la cuota íntegra no se publica (base no determinada, base negativa, art. 105 o
  # régimen de tipos indeterminado). El art. 30.2 opera sobre una cuota íntegra que no existe, así
  # que no hay cuota líquida que calcular.
  -- GrossTaxNotDetermined
  # Art. 30.2: hay bonificaciones o deducciones aplicables, o su ausencia no consta. La cuota
  # líquida exige aplicarlas y este módulo no las modela: no se publica cifra.
  -- NetTaxAdjustmentsPresent
  # Art. 30 bis: la entidad está obligada a la tributación mínima, que opera sobre la cuota líquida
  # y la eleva hasta la cuota líquida mínima. Este módulo no modela el art. 30 bis y no publica la
  # líquida ordinaria como si fuera la cuota líquida del ejercicio.
  -- Article30BisNotModeled
  # Prelación cuando coinciden varios bloqueos, que es el orden del propio artículo: primero la cuota
  # íntegra del art. 30.1 —sobre una cuota que no existe no hay bonificación ni deducción que
  # aplicar—, después la acreditación del caso nulo del art. 30.2 y por último la tributación mínima
  # del art. 30 bis, que compara una cuota líquida ya calculada. Los tres desenlaces no entregan
  # importe; el orden solo decide qué estado se nombra.

declaration structure LisNetTaxOutcome:
  # Art. 30.2: `net_tax` es `Absent` en todo estado distinto del determinado. No hay campo de cuota
  # diferencial ni de pagos a cuenta: la líquida ordinaria no es la cuota a ingresar.
  data net_tax_status content LisNetTaxStatus
  data net_tax content optional of money

declaration scope LisNetTax:
  # Cuota íntegra (W4-IS-30): las trece entradas del `scope` del art. 30.1, tal cual. El módulo no
  # recalcula la base, ni la escala, ni el tipo, ni la cuota íntegra.
  input accounting_result content money
  input tax_adjustments content list of Lis_taxable_base.LisTaxAdjustment
  input adjustments_certification content Lis_taxable_base.LisAdjustmentsCertification
  input prior_period_loss_offset content money
  input loss_offset_limit_certification content Lis_taxable_base.LisLossOffsetLimitCertification
  input net_turnover_previous_period content money
  input entity_meets_article_101 content boolean
  input entity_is_newly_created content boolean
  input positive_base_period_ordinal_as_new_entity content integer
  input entity_is_asset_holding_entity content boolean
  input tax_period_days content integer
  input entity_applies_article_105 content boolean
  # Art. 30.2: acreditación del caso nulo de bonificaciones y deducciones. Hecho del llamador: el
  # módulo no deduce su ausencia de la falta de datos.
  input net_tax_adjustments_certification content LisNetTaxAdjustmentsCertification
  # Art. 30 bis: hecho del llamador de que la entidad está obligada a la tributación mínima. Es un
  # hecho de la entidad, no un importe: el módulo no aplica el porcentaje del art. 30 bis.
  input entity_subject_to_article_30_bis content boolean
  internal gross_tax_status content Lis_gross_tax.LisGrossTaxStatus
  internal gross_tax_amount content optional of money
  internal net_tax_status content LisNetTaxStatus
  internal net_tax_amount content optional of money
  gross_scope scope Lis_gross_tax.LisGrossTax
  output outcome content LisNetTaxOutcome
```

## 3. Implementación

```catala
scope LisNetTax:
  # Art. 30.1: la cuota íntegra entra por el `scope` de su ticket, sin recalcular nada.
  definition gross_scope.accounting_result equals accounting_result
  definition gross_scope.tax_adjustments equals tax_adjustments
  definition gross_scope.adjustments_certification equals adjustments_certification
  definition gross_scope.prior_period_loss_offset equals prior_period_loss_offset
  definition gross_scope.loss_offset_limit_certification equals loss_offset_limit_certification
  definition gross_scope.net_turnover_previous_period equals net_turnover_previous_period
  definition gross_scope.entity_meets_article_101 equals entity_meets_article_101
  definition gross_scope.entity_is_newly_created equals entity_is_newly_created
  definition gross_scope.positive_base_period_ordinal_as_new_entity equals
    positive_base_period_ordinal_as_new_entity
  definition gross_scope.entity_is_asset_holding_entity equals entity_is_asset_holding_entity
  definition gross_scope.tax_period_days equals tax_period_days
  definition gross_scope.entity_applies_article_105 equals entity_applies_article_105

  # Arts. 30.1 y 30.2: lo que publica el `scope` de la cuota íntegra, leído tal cual. La base
  # negativa, la base no determinada, el art. 105 y el régimen de tipos indeterminado llegan como el
  # estado del art. 30.1 y este módulo no los reinterpreta.
  definition gross_tax_status equals gross_scope.outcome.gross_tax_status
  definition gross_tax_amount equals gross_scope.outcome.gross_tax

  # Art. 30.2: estado de la cuota líquida. Se comprueba primero la cuota íntegra —sobre una cuota que
  # no existe no hay bonificación ni deducción que aplicar—, después la acreditación del caso nulo y
  # por último la tributación mínima, que opera sobre la líquida y la sustituye.
  definition net_tax_status equals
    if gross_tax_status = GrossTaxDetermined then
      if net_tax_adjustments_certification = NetTaxAdjustmentsPresentOrNotCertified then
        NetTaxAdjustmentsPresent
      else if entity_subject_to_article_30_bis then Article30BisNotModeled
      else NetTaxDetermined
    else GrossTaxNotDetermined

  # Art. 30.2: «sobre la cuota íntegra se aplicarán las bonificaciones y deducciones que procedan
  # [...] que, en ningún caso, podrá ser negativa». En el caso acreditado nulo no hay minoración que
  # aplicar, así que la líquida es la íntegra, y el suelo del artículo se transcribe como suelo: una
  # cuota líquida negativa no se publica nunca.
  definition net_tax_amount equals
    if net_tax_status = NetTaxDetermined then
      match gross_tax_amount with pattern
      -- Absent: Absent
      -- Present content gross: Present content (if gross < $0.00 then $0.00 else gross)
    else Absent

  definition outcome equals
    LisNetTaxOutcome {
      -- net_tax_status: net_tax_status
      -- net_tax: net_tax_amount
    }
```

## 4. Decisiones de modelado

1. **Un solo escenario, y acreditado.** El art. 30.2 no admite una cuota líquida sin bonificaciones ni
   deducciones salvo que no proceda ninguna. Por eso la entrada
   `net_tax_adjustments_certification` es una enumeración de dos constructores y no un `boolean`: el
   llamador declara el caso nulo o declara que hay ajustes (o que no consta), y el valor por defecto
   es la segunda rama. No hay ningún constructor «no lo sé, pon cero».

2. **Sin importes de bonificaciones ni deducciones, ni siquiera como entrada.** El módulo no recibe
   ninguna cuota de bonificación, ni de deducción por doble imposición, ni base de deducción. Si la
   recibiera tendría que sumarlas y restarlas, que es modelar el art. 30.2 entero sin sus módulos.
   Aquí solo se transcribe el caso nulo.

3. **El suelo del artículo se modela, no se omite.** «En ningún caso podrá ser negativa» es una regla
   del apartado 2 y se aplica en el único punto donde la líquida se construye. Con la cuota íntegra del
   art. 30.1 —que nunca es negativa cuando está determinada— el suelo no cambia ninguna cifra
   publicada; está para que la líquida de este módulo no pueda ser negativa ni por un contrato roto.

4. **La cuota íntegra no determinada no se sustituye.** Con `GrossTaxNotDetermined` no hay cifra: ni
   `$0.00` de relleno ni la íntegra que el `scope` no publicó. Los cuatro estados del art. 30.1 (base
   no determinada, base negativa, art. 105 y régimen de tipos indeterminado) se propagan como uno solo
   porque el art. 30.2 no distingue entre ellos: en los cuatro falta la cuota sobre la que opera. La
   distinción sigue disponible en `LisGrossTax`.

5. **La base negativa sigue siendo un estado con nombre.** Este módulo no la convierte en una líquida
   de `$0.00`: llega como `GrossTaxNotDetermined` y el consumidor que necesite saber si la base fue
   negativa lo lee del estado de `Lis_gross_tax`, que es donde el art. 30.1 lo declara (ADR 053 §4).

6. **El art. 30 bis se declara, no se modela.** La tributación mínima eleva la cuota líquida hasta la
   cuota líquida mínima y se calcula sobre la base imponible con sus propios porcentajes, escalas y
   excepciones. Con `entity_subject_to_article_30_bis` cierto, el estado es `Article30BisNotModeled` y
   no hay cifra: la líquida ordinaria de este módulo no es la cuota líquida del ejercicio y no se
   publica como si lo fuera. El hecho es de la entidad y lo declara el llamador a partir de la cifra
   de negocios y del régimen de consolidación del párrafo primero del art. 30 bis.

7. **La líquida no es la cuota a ingresar.** Después del art. 30.2 vienen la cuota diferencial, las
   retenciones, los ingresos a cuenta y los pagos fraccionados (arts. 17, 40 y 41 y el título VI). Nada
   de eso se modela aquí ni se resta: un consumidor que publique la cuota líquida como carga del
   ejercicio está publicando una magnitud intermedia, y el nombre de la salida (`net_tax`) lo dice.

8. **Un solo redondeo.** El módulo no hace aritmética: copia la cuota íntegra que ya publicó
   `Lis_gross_tax` con su redondeo único (ADR 003 §3.d). Aplicar una minoración nula no redondea dos
   veces porque no hay producto ni división.

9. **Períodos y regímenes.** El prorrateo del art. 29.1, párrafo segundo, y la DT 44.ª.2 lo aplica
   `LisTaxRate` antes de publicar los tramos, y el art. 105 y el régimen de tipos se declaran en
   `Lis_gross_tax`. Este módulo no recibe el año ni la fecha de cierre: con la cuota íntegra que
   recibe, aplica el art. 30.2.

## 5. Fuera de alcance

- Las bonificaciones y deducciones de la normativa del Impuesto que el art. 30.2 manda aplicar, y con
  ellas cualquier cuota líquida distinta de la del caso acreditado nulo.
- La cuota líquida mínima y la tributación mínima del art. 30 bis, declaradas con estado.
- La cuota diferencial, las retenciones, los ingresos a cuenta, los pagos fraccionados y las
  deducciones por doble imposición internacional y interna.
- La determinación de la base imponible, del régimen de tipos y de la cuota íntegra: son los contratos
  de `Lis_taxable_base`, `Lis_tax_rate` y `Lis_gross_tax`.
