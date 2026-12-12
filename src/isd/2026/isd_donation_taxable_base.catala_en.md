> Module Isd_donation_taxable_base

# W5-ISD-03 — Base imponible de la donación: valor de los bienes, valor de referencia de los inmuebles, cargas y deudas deducibles

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-03`; artículos: ISD 9, ISD 16, ISD 17). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `450a6a729683a65edc43a3b70e8f0025c9054c345124b4ca3d599050da30e116`) al implementar el bloque `catala`.

```catala-metadata
# Art. 9.1.b) de la Ley 29/1987 (base imponible de la donación), con las reglas de valoración
# de los apartados 2 y 3 y los dos preceptos que fijan qué cargas y deudas se deducen de ella
# (arts. 16 y 17).
declaration scope IsdDonationAssetValue:
  # Art. 9.2 ISD: «se considerará valor de los bienes y derechos su valor de mercado. No
  # obstante, si el valor declarado por los interesados es superior al valor de mercado, esa
  # magnitud se tomará como base imponible». El valor de mercado entra como dato del llamador:
  # el texto no fija reglas de valoración propias para la donación.
  input market_value content money
  input declared_value content optional of money
  # Art. 9.3 ISD: «En el caso de los bienes inmuebles, su valor será el valor de referencia
  # previsto en la normativa reguladora del catastro inmobiliario, a la fecha de devengo del
  # impuesto». Cuando no exista o no pueda certificarse, la base es «la mayor de las siguientes
  # magnitudes: el valor declarado por los interesados o el valor de mercado».
  input assets_are_real_estate content boolean
  input cadastral_reference_value content optional of money
  internal reference_value_certifiable content boolean
  output asset_value content money

declaration scope IsdDonationDeductibleAmounts:
  # Art. 16 ISD: «En las donaciones y demás transmisiones lucrativas "inter vivos"
  # equiparables, del valor de los bienes y derechos adquiridos se deducirán las cargas que
  # reúnan los requisitos establecidos en el artículo 12 de esta Ley».
  input charges_amount content money
  input charges_meet_article_12_requirements content boolean
  # Art. 17 ISD: «sólo serán deducibles las deudas que estuviesen garantizadas con derechos
  # reales que recaigan sobre los mismos bienes transmitidos, en el caso de que el adquirente
  # haya asumido fehacientemente la obligación de pagar la deuda garantizada».
  input debts_amount content money
  input debts_secured_by_real_rights_on_donated_assets content boolean
  input donee_feasibly_assumed_debt_payment content boolean
  output deductible_charges content money
  output deductible_debts content money
  # Art. 17, párrafo segundo ISD: si el adquirente no asume la deuda, «no será deducible el
  # importe de la deuda, sin perjuicio del derecho del adquirente a la devolución de la porción
  # de la cuota tributaria correspondiente a dicho importe». La devolución exige la cuota, así
  # que el scope publica el importe afectado y no la calcula.
  output non_deductible_debt_amount content money

declaration scope IsdDonationTaxableBase:
  input asset_value content money
  input deductible_charges content money
  input deductible_debts content money
  internal net_value content money
  # Art. 9.1.b) ISD: «el valor neto de los bienes y derechos adquiridos, entendiéndose como tal
  # el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles».
  output taxable_base content money
```
