> Module Isd_donation_taxpayer

# W5-ISD-02 — Sujeto pasivo de la donación y presunciones de transmisión lucrativa

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-02`; artículos: ISD 4, ISD 5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ba6689ea9e62464eef158b1e6c9ebf205024eb314801d6a760c86d7936cb20ba`) al implementar el bloque `catala`.

```catala-metadata
# Art. 5.b) de la Ley 29/1987: el contribuyente de la donación es el donatario. El art. 4
# añade dos presunciones de transmisión lucrativa que desplazan o confirman ese sujeto pasivo.
declaration enumeration IsdDonationTaxpayerKind:
  -- DoneeOrFavouredParty
  -- MinorDescendantUnderArticle4Two

declaration scope IsdDonationTaxpayer:
  # Art. 5 ISD: «Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean
  # personas físicas: [...] b) En las donaciones y demás transmisiones lucrativas «inter vivos»
  # equiparables, el donatario o el favorecido por ellas».
  input recipient_is_physical_person content boolean
  # Art. 4.1 ISD: «Se presumirá la existencia de una transmisión lucrativa cuando de los
  # registros fiscales o de los datos que obren en la Administración resultare la disminución
  # del patrimonio de una persona y simultáneamente o con posterioridad, pero siempre dentro
  # del plazo de prescripción del artículo 25, el incremento patrimonial correspondiente en el
  # cónyuge, descendientes, herederos o legatarios».
  input wealth_decrease_recorded_by_administration content boolean
  input related_party_wealth_increase_within_prescription content boolean
  # Art. 4.2 ISD: adquisiciones a título oneroso de los ascendientes como representantes de los
  # descendientes menores de edad, «a menos que se pruebe la previa existencia de bienes o
  # medios suficientes del menor para realizarla y su aplicación a este fin».
  input onerous_acquisition_by_ascendant_as_minor_representative content boolean
  input minor_had_sufficient_prior_means_and_applied_them content boolean
  # Art. 4.3 ISD: «Las presunciones a que se refieren los números anteriores se pondrán en
  # conocimiento de los interesados para que puedan formular cuantas alegaciones y pruebas
  # estimen convenientes a su derecho, antes de girar las liquidaciones correspondientes».
  input presumption_communicated_before_liquidation content boolean
  # Art. 4.2 ISD: la presunción alcanza al «valor de los bienes o derechos transmitidos».
  input transferred_assets_and_rights_value content money
  internal article_4_1_presumption_applies content boolean
  internal article_4_2_presumption_applies content boolean
  output taxpayer_kind content IsdDonationTaxpayerKind
  output obligation_to_pay_tax content boolean
  output presumption_of_lucrative_transmission content boolean
  output presumed_taxable_base content optional of money
  output presumption_duly_communicated content boolean
```
