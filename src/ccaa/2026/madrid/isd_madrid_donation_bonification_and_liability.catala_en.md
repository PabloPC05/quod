> Module Isd_madrid_donation_bonification_and_liability
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

```catala-metadata
# Art. 25, apartado 2, del Decreto Legislativo 1/2010 (Madrid): bonificaciones de la cuota en las
# adquisiciones lucrativas «inter vivos». Madrid no regula deducciones de la cuota del art. 23 de
# la Ley 29/1987: su ventaja es una bonificación que, conforme al art. 48 de la Ley 22/2009, se
# aplica después de la cuota tributaria del art. 24.
declaration scope IsdMadridInterVivosBonification:
  # Art. 25.2.a): «Los sujetos pasivos que realicen adquisiciones lucrativas inter vivos [...]
  # cuya base imponible no supere los 1.000 euros aplicarán una bonificación del 100 por cien de
  # la cuota tributaria derivada de las mismas».
  input taxable_base content money
  # Art. 25.2.a) y 2.b): la bonificación se calcula sobre «la cuota tributaria derivada de las
  # mismas», que es la cuota tributaria del art. 24 y la aporta el *scope* de cierre, para que el
  # porcentaje se aplique una sola vez y sobre un importe ya redondeado al céntimo.
  input tax_liability_before_bonification content money
  # Art. 25.2.b): los grupos I y II aplican una bonificación del 99 por cien y el grupo III del 50
  # por cien; el grupo IV no tiene bonificación en las adquisiciones «inter vivos».
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  # Art. 25.2.b), párrafo segundo: «Cuando el negocio jurídico gratuito e inter vivos sea en
  # metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la
  # Ley 19/1991 [...] la bonificación solo resultará aplicable cuando el origen de los fondos
  # donados esté debidamente justificado, siempre que, además, se haya manifestado en el propio
  # documento en que se formalice la transmisión el origen de dichos fondos».
  input transaction_in_cash_or_article_12_assets content boolean
  input source_of_funds_justified_and_manifested_in_deed content boolean
  # Art. 25.2.b), párrafo tercero: «Será requisito necesario [...] que el negocio jurídico gratuito
  # e inter vivos se formalice en documento público cuando su base imponible sea superior a 10.000
  # euros», para los elementos cuya transmisión gratuita no lo exige por sí misma; el párrafo
  # cuarto excluye la bonificación si la elevación a público es posterior al período voluntario.
  input formalization_in_public_deed_required content boolean
  input donation_formalized_in_public_deed content boolean
  input public_deed_formalized_after_voluntary_period content boolean
  # Art. 25.2.b), párrafo segundo: las bonificaciones alcanzan «exclusivamente [a] la parte de la
  # cuota que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto
  # pasivo». La proporción es un dato del llamador y la fracción se arrastra en `decimal`.
  input proportion_of_assets_declared_in_self_assessment content decimal
  internal eligible_under_small_amount_rule content boolean
  internal group_bonification_rate content decimal
  internal bonification_factor content decimal
  # Art. 25.2.a), párrafo tercero: «Los contribuyentes que apliquen esta bonificación no estarán
  # obligados a presentar autoliquidación por el impuesto», salvo los adquirentes de bienes que
  # deban inscribirse en cualquier registro público.
  internal self_assessment_exempt_under_small_amount_rule content boolean
  output bonification_rate content decimal
  output bonification_amount content money
  output self_assessment_exempt content boolean

declaration scope IsdMadridDonationTaxLiability:
  # Art. 24: cuota tributaria de la donación en Madrid antes de la bonificación del art. 25.2,
  # que llega del módulo de la tarifa y del coeficiente (`W5-ISD-MD-04`).
  input tax_liability_before_bonification content money
  input taxable_base content money
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input transaction_in_cash_or_article_12_assets content boolean
  input source_of_funds_justified_and_manifested_in_deed content boolean
  input formalization_in_public_deed_required content boolean
  input donation_formalized_in_public_deed content boolean
  input public_deed_formalized_after_voluntary_period content boolean
  input proportion_of_assets_declared_in_self_assessment content decimal
  bonification_scope scope IsdMadridInterVivosBonification
  output bonification_rate content decimal
  output bonification_amount content money
  output tax_liability content money
```

## Texto legal literal

###### Artículo 25. Bonificaciones de la cuota.

Serán aplicables las siguientes bonificaciones:

1\. Bonificación en adquisiciones *mortis causa.*

Los sujetos pasivos incluidos en los grupos I y II de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, aplicarán una bonificación del 99 por ciento en la cuota tributaria derivada de adquisiciones mortis causa y de cantidades percibidas por beneficiarios de seguros sobre la vida que se acumulen al resto de bienes y derechos que integren la porción hereditaria del beneficiario.

Los sujetos pasivos incluidos en el grupo III de los previstos en el artículo 20.2.a) indicado en el párrafo anterior, aplicarán una bonificación del 50 por ciento, de la cuota tributaria derivada de las mismas adquisiciones a que se refiere el párrafo anterior. La bonificación a que se refiere este párrafo será aplicable, exclusivamente, sobre la parte de la cuota que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo, considerándose como tales a los que se encuentren incluidos de forma completa en una autoliquidación o declaración presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un requerimiento previo de la Administración tributaria.

2\. Bonificaciones en adquisiciones *inter vivos:*

a) Los sujetos pasivos que realicen adquisiciones lucrativas *inter vivos* procedentes de personas físicas cuya base imponible no supere los 1.000 euros aplicarán una bonificación del 100 por cien de la cuota tributaria derivada de las mismas.

A efectos de la aplicación del límite indicado en el párrafo anterior, se computarán todos los negocios lucrativos *inter vivos* efectuados por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo, de forma que no podrá aplicarse la bonificación una vez superado el límite establecido por el conjunto de todas las adquisiciones lucrativas *inter vivos* computables.

Los contribuyentes que apliquen esta bonificación no estarán obligados a presentar autoliquidación por el impuesto. No obstante, mantendrán la obligación de presentar la autoliquidación los adquirentes de bienes que deban ser objeto de inscripción en cualquier registro público.

b) En las adquisiciones inter vivos, los sujetos pasivos incluidos en los grupos I y II de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, aplicarán una bonificación del 99 por ciento en la cuota tributaria derivada de las mismas.

Los sujetos pasivos incluidos en el grupo III de los previstos en el artículo 20.2.a) indicado en el párrafo anterior aplicarán una bonificación del 50 por ciento en la cuota tributaria derivada de las mismas adquisiciones a que se refiere el párrafo anterior.

Las bonificaciones a que se refiere este apartado 2.b) del presente artículo serán aplicables, exclusivamente, sobre la parte de la cuota que proporcionalmente corresponda a los bienes y derechos declarados por el sujeto pasivo, considerándose como tales a los que se encuentren incluidos de forma completa en una autoliquidación o declaración presentada dentro del plazo voluntario o fuera de este sin que se haya efectuado un requerimiento previo de la Administración tributaria. Cuando el negocio jurídico gratuito e inter vivos sea en metálico o en cualquiera de los bienes o derechos contemplados en el artículo 12 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, la bonificación solo resultará aplicable cuando el origen de los fondos donados esté debidamente justificado, siempre que, además, se haya manifestado en el propio documento en que se formalice la transmisión el origen de dichos fondos.

Será requisito necesario para la aplicación de estas bonificaciones previstas en el apartado 2.b), en relación a los elementos patrimoniales cuyas transmisiones a título gratuito no requieren para su eficacia el otorgamiento de documento público, que el negocio jurídico gratuito e inter vivos se formalice en documento público cuando su base imponible sea superior a 10.000 euros o su contravalor en moneda extranjera. A estos efectos, se computarán todos los negocios jurídicos gratuitos e inter vivos efectuados por el mismo donante al mismo donatario en los tres años anteriores al momento del devengo.

En los supuestos de elevación a público de documentos privados que documenten la adquisición, no serán aplicables las bonificaciones previstas en este apartado 2.b) cuando la formalización en documento público se realice con posterioridad a la finalización del correspondiente periodo voluntario de declaración»





#### Sección 4ª. Normas comunes

```catala
scope IsdMadridInterVivosBonification:
  # ADR 069: the frozen interface has no input for registrable public-register assets. The caller
  # must treat this exemption as applicable only when the donated asset is not registrable.
  # For the three-year rule in art. 25.2.a), taxable_base is the aggregate base of all
  # computable acquisitions from this donor to this donee, including the current acquisition.
  definition eligible_under_small_amount_rule equals
    taxable_base <= $1,000.00

  definition group_bonification_rate equals
    match relationship_group with pattern
    -- GroupI: 99%
    -- GroupII: 99%
    -- GroupIII: 50%
    -- GroupIV: 0%

  definition bonification_factor equals
    if eligible_under_small_amount_rule then 100%
    else group_bonification_rate

  definition bonification_rate equals
    if eligible_under_small_amount_rule then bonification_factor
    else if (transaction_in_cash_or_article_12_assets
          and not source_of_funds_justified_and_manifested_in_deed)
      or (formalization_in_public_deed_required and not donation_formalized_in_public_deed)
      or public_deed_formalized_after_voluntary_period
    then 0%
    else group_bonification_rate

  definition bonification_amount equals
    $1.00 * (decimal of (Money.max of $0.00, tax_liability_before_bonification)
      * bonification_rate * Decimal.max of 0.00, proportion_of_assets_declared_in_self_assessment)

  definition self_assessment_exempt_under_small_amount_rule equals eligible_under_small_amount_rule
  definition self_assessment_exempt equals self_assessment_exempt_under_small_amount_rule

scope IsdMadridDonationTaxLiability:
  definition bonification_scope.taxable_base equals taxable_base
  definition bonification_scope.tax_liability_before_bonification equals tax_liability_before_bonification
  definition bonification_scope.relationship_group equals relationship_group
  definition bonification_scope.transaction_in_cash_or_article_12_assets equals transaction_in_cash_or_article_12_assets
  definition bonification_scope.source_of_funds_justified_and_manifested_in_deed equals source_of_funds_justified_and_manifested_in_deed
  definition bonification_scope.formalization_in_public_deed_required equals formalization_in_public_deed_required
  definition bonification_scope.donation_formalized_in_public_deed equals donation_formalized_in_public_deed
  definition bonification_scope.public_deed_formalized_after_voluntary_period equals public_deed_formalized_after_voluntary_period
  definition bonification_scope.proportion_of_assets_declared_in_self_assessment equals proportion_of_assets_declared_in_self_assessment
  definition bonification_rate equals bonification_scope.bonification_rate
  definition bonification_amount equals bonification_scope.bonification_amount
  definition tax_liability equals Money.max of $0.00, ((Money.max of $0.00, tax_liability_before_bonification) - bonification_amount)
```
