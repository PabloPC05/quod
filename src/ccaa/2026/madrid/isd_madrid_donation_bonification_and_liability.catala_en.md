> Module Isd_madrid_donation_bonification_and_liability
> Using Isd_state_tariff_and_tax

# W5-ISD-MD-05 — Bonificaciones madrileñas de la cuota en las adquisiciones lucrativas inter vivos y cierre de la cuota tributaria de la donación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones_madrid.json`, ticket `W5-ISD-MD-05`; artículos: Madrid 25.Dos). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`0edaf47493591fa24d28b49a13cd345f7bb2a7b1c60ad44894901886d419e278`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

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
  # [sub-scope de la spec congelada; lo declara el Coder] bonification_scope scope IsdMadridInterVivosBonification
  output bonification_rate content decimal
  output bonification_amount content money
  output tax_liability content money
```
