> Module Isd_madrid_cash_donation_reduction
> Using Isd_state_tariff_and_tax

# W5-ISD-MD-02 — Reducción propia madrileña del 100 % de las donaciones en metálico con destino tasado y límite de 250.000 euros

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones_madrid.json`, ticket `W5-ISD-MD-02`; artículos: Madrid 22 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d8af8316fa4e00ab6475ff456ac478a8be961a7cc402bc721d498f5a946a18af`) al implementar el bloque `catala`.

```catala-metadata
# Art. 22 bis del Decreto Legislativo 1/2010 (Madrid): reducción propia del 100 por cien de las
# donaciones en metálico destinadas a vivienda habitual, a acciones o participaciones del art. 15
# o a una actividad económica del donatario, con el límite de 250.000 euros. Es reducción propia
# de la Comunidad en el sentido del art. 48.1.a) de la Ley 22/2009: se aplica después de las
# estatales y no sustituye a ninguna, y se declara con el título que le da el propio texto.
declaration scope IsdMadridCashDonationReduction:
  # Art. 22 bis.Uno: «una reducción del 100 por cien de la donación recibida, con el límite máximo
  # de 250.000 euros». El importe donado es el valor de los bienes adquiridos del art. 9.1.b) de
  # la Ley 29/1987, que la donación en metálico no minora con cargas ni deudas.
  input donation_amount content money
  # Art. 22 bis.Uno: «en las que el donatario esté incluido en los grupos I o II de parentesco de
  # los previstos en el artículo 20.2.a) [...] o sea un colateral de segundo grado por
  # consanguinidad del donante». El colateral de segundo grado es un grupo III del art. 20.2.a):
  # el texto lo admite por su grado y no por su grupo, y por eso entra como hecho aparte.
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  input donee_is_second_degree_collateral_by_consanguinity content boolean
  # Art. 22 bis.Uno, párrafo segundo: «se computarán todas las donaciones efectuadas por el mismo
  # donante al mismo donatario en los tres años anteriores al momento del devengo [...] de forma
  # que no podrá superarse el límite de reducción establecido por el conjunto de todas las
  # donaciones computables».
  input previous_reductions_to_same_donee_amount content money
  # Art. 22 bis.Dos: el importe donado debe destinarse «en el plazo de un año desde la donación» a
  # la adquisición de vivienda habitual, de acciones y participaciones del art. 15 o de bienes,
  # servicios y derechos afectos a una empresa individual o negocio profesional del donatario.
  input donation_destined_to_eligible_purpose_within_one_year content boolean
  # Art. 22 bis.Tres: «en el documento en que se formalice la donación deberá manifestarse el
  # destino de las cantidades donadas», y la donación debe formalizarse en documento público
  # cuando su base imponible supere 10.000 euros.
  input destination_manifested_in_donation_deed content boolean
  input donation_formalized_in_public_deed content boolean
  # Art. 22 bis.Tres, párrafo tercero: «no será aplicable la reducción cuando la formalización en
  # documento público se realice con posterioridad a la finalización del correspondiente periodo
  # voluntario de declaración».
  input public_deed_formalized_after_voluntary_period content boolean
  internal eligible_donee content boolean
  internal formal_requirements_met content boolean
  internal reduction_headroom content money
  output cash_donation_reduction_applies content boolean
  output cash_donation_reduction content money
```
