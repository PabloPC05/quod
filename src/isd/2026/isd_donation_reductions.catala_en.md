> Module Isd_donation_reductions

# W5-ISD-04 — Base liquidable de la donación: reducciones estatales del art. 20 inter vivos y competencia normativa autonómica (art. 48 de la Ley 22/2009)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-04`; artículos: ISD 20, Ley 22/2009 48). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `440116518ce3dd42b151c099df580e8bbde3ed7c43ae3f32d41ac94e11122b34`) al implementar el bloque `catala`.

```catala-metadata
# Art. 20 de la Ley 29/1987 en lo que alcanza a la donación (apartados 1, 5, 6 y 7) y art. 48.1
# de la Ley 22/2009, que reparte la competencia normativa sobre las reducciones entre el Estado
# y las Comunidades Autónomas.
declaration enumeration IsdReductionOrigin:
  -- State
  -- RegionalOwn
  -- RegionalImprovementOfStateReduction

declaration structure IsdDonationReduction:
  data reduction_amount content money
  data reduction_origin content IsdReductionOrigin
  # Art. 48.1.a) de la Ley 22/2009: «Si la actividad de la Comunidad Autónoma consistiese en
  # mejorar una reducción estatal, la reducción mejorada sustituirá, en esa Comunidad Autónoma,
  # a la reducción estatal». Importe de la reducción estatal que esta reducción autonómica
  # sustituye; `Absent` en las reducciones propias y en las estatales.
  data replaced_state_reduction_amount content optional of money

declaration scope IsdFamilyBusinessDonationReduction:
  # Art. 20.6 ISD: «se aplicará una reducción en la base imponible para determinar la liquidable
  # del 95 por 100 del valor de adquisición».
  input donated_business_acquisition_value content money
  # Art. 20.6.a) ISD: «Que el donante tuviese sesenta y cinco o más años o se encontrase en
  # situación de incapacidad permanente, en grado de absoluta o gran invalidez». La edad entra
  # ya calculada con `Fiscal_types.CompletedAge` a la fecha de la donación (ADR 002 y ADR 003
  # §1.3); «sesenta y cinco o más años» es `completed_age >= 65`.
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  # Art. 20.6.b) ISD: dejar de ejercer y de percibir remuneraciones por las funciones de
  # dirección desde el momento de la transmisión.
  input donor_ceased_director_functions_and_remuneration content boolean
  # Art. 20.6.c) ISD: mantener lo adquirido y tener derecho a la exención del Impuesto sobre el
  # Patrimonio durante los diez años siguientes a la escritura pública de donación.
  input donee_keeps_assets_and_wealth_tax_exemption content boolean
  # Art. 20.6 ISD: la exención del apartado octavo del art. 4 de la Ley 19/1991, de 6 de junio,
  # no está fijada en `sources/`: entra como hecho acreditado del llamador (ADR 012).
  input assets_covered_by_wealth_tax_business_exemption content boolean
  internal conditions_met content boolean
  output family_business_reduction_applies content boolean
  output family_business_reduction content money

declaration scope IsdHistoricalHeritageDonationReduction:
  # Art. 20.7 ISD: «La misma reducción en la base imponible regulada en el apartado anterior y
  # con las condiciones señaladas en sus letras a) y c) se aplicará, en caso de donación, a
  # favor del cónyuge, descendientes o adoptados, de los bienes comprendidos en los apartados
  # uno, dos y tres del artículo 4 de la Ley 19/1991 [...] en cuanto integrantes del Patrimonio
  # Histórico Español o del Patrimonio Histórico o Cultural de las Comunidades Autónomas».
  input donated_cultural_assets_value content money
  input donor_completed_age content integer
  input donor_permanent_absolute_or_greater_disability content boolean
  input donee_keeps_assets_and_wealth_tax_exemption content boolean
  input donee_relationship_within_allowed_degrees content boolean
  input assets_covered_by_historical_heritage_protection content boolean
  output historical_heritage_reduction_applies content boolean
  output historical_heritage_reduction content money

declaration scope IsdDonationTaxableBaseReductions:
  # Art. 20.5 ISD: «En las adquisiciones por título de donación o equiparable, si la Comunidad
  # Autónoma no hubiese regulado las reducciones a que se refiere el apartado 1 o no resultase
  # aplicable a los sujetos pasivos la normativa propia de la Comunidad, la base liquidable
  # coincidirá, en todo caso, con la imponible, salvo lo dispuesto en los siguientes apartados
  # y en la disposición final primera».
  input regional_reductions_regulated content boolean
  input regional_regulation_applicable content boolean
  # Art. 20.1 ISD: «Estas reducciones se practicarán por el siguiente orden: en primer lugar,
  # las del Estado y, a continuación, las de las Comunidades Autónomas».
  input taxable_base_before_reductions content money
  input state_reductions content list of IsdDonationReduction
  input regional_reductions content list of IsdDonationReduction
  internal state_reductions_total content money
  internal replaced_state_reductions_total content money
  internal state_reductions_applied content money
  internal regional_reductions_applied content money
  output regional_reductions_apply content boolean
  output taxable_base_after_state_reductions content money
  # Art. 20 ISD: la base liquidable de la donación una vez practicadas las reducciones del
  # Estado y de la Comunidad Autónoma, sin que el texto permita que resulte negativa.
  output taxable_base content money
```
