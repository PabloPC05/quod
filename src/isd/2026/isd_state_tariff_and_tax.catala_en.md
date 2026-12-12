> Module Isd_state_tariff_and_tax
> Using Fiscal_math

# W5-ISD-05 — Tarifa estatal de la donación (art. 21) y cuantía tributaria por coeficiente multiplicador del patrimonio preexistente (art. 22)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-05`; artículos: ISD 21, ISD 22). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`af8e352715fb84997a6ab7d472c68b971dbfcdc3d5d90d218961f3076aa4e394`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
# Arts. 21 y 22 de la Ley 29/1987: tarifa estatal de la donación y cuantía tributaria por
# aplicación del coeficiente multiplicador del patrimonio preexistente.
declaration enumeration IsdRelationshipGroup:
  -- GroupI
  -- GroupII
  -- GroupIII
  -- GroupIV

declaration scope IsdStateTariff:
  input taxable_base content money
  # Art. 21.1 ISD: la escala aprobada por la Comunidad Autónoma. Art. 21.2 ISD: «Si la
  # Comunidad Autónoma no hubiese aprobado la escala [...] o si aquélla no hubiese asumido
  # competencias normativas en materia de Impuesto sobre Sucesiones y Donaciones o no resultase
  # aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable será
  # gravada a los tipos que se indican en la siguiente escala».
  input regional_scale_approved content boolean
  input regional_regulation_applicable content boolean
  # Art. 21.3 ISD: «En el caso de obligación real de contribuir, la tarifa aplicable será la
  # establecida en el apartado anterior. La misma tarifa será aplicable [...] en los casos de
  # donación de bienes inmuebles situados en el extranjero o cuando el sujeto pasivo o el
  # causante fuesen no residentes en territorio español».
  input real_obligation_to_contribute content boolean
  input real_estate_located_abroad content boolean
  input taxpayer_or_donor_not_resident content boolean
  internal state_tariff_applies content boolean
  # [sub-scope de la spec congelada; lo declara el Coder] scale_scope scope Fiscal_math.ProgressiveScale
  # La tabla del art. 21.2, transcrita literalmente por el Coder en el cuerpo del módulo: es la
  # que alimenta `scale_scope`.
  output state_scale content list of Fiscal_math.ScaleBracket
  output gross_tax content money

declaration scope IsdMultiplierCoefficient:
  # Art. 22.2 ISD: «establecidos en función del patrimonio preexistente del contribuyente y del
  # grupo, según el grado de parentesco, señalado en el artículo 20». El grupo es un hecho de
  # parentesco que el llamador acredita (ADR 003 §4.2), no un dato que este scope deduzca.
  input relationship_group content IsdRelationshipGroup
  input preexisting_wealth content money
  # Art. 22.1 y 22.2 ISD: coeficientes y cuantías aprobados por la Comunidad Autónoma; si no lo
  # están o su normativa no resulta aplicable, rige la tabla estatal.
  input regional_coefficients_approved content boolean
  input regional_regulation_applicable content boolean
  input gross_tax content money
  internal coefficient_scale_applies content boolean
  internal applicable_coefficient content decimal
  internal previous_coefficient content decimal
  internal preexisting_wealth_tier_ceiling content money
  internal multiplier_difference content money
  internal preexisting_wealth_difference content money
  internal excess_amount content money
  output multiplier_coefficient content decimal
  output tax_with_multiplier content money
  output excess_reduction content money
  output tax_liability content money
```
