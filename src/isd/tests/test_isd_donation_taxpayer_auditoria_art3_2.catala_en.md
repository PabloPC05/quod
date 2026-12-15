> Using Isd_donation_taxpayer
> Using Isd_transfer_and_taxable_event
> Using Isd_state_tariff_and_tax
> Using Galicia_isd_ordinary_liquidation

# Tests (auditoría independiente de `W5-ISD-02`) — hallazgo H1: el reverso de «persona física» ocupa el lugar del art. 3.2

Evidencia del hallazgo H1 de la auditoría independiente de `W5-ISD-02` y del adaptador
`Galicia_isd_ordinary_liquidation`. **Este fichero no declara conformidad alguna con la AEAT ni
convalida el comportamiento que caracteriza**: fija, en verde, lo que el módulo publica hoy para el
desenlace que el texto fijado no concede, y su par de casos gemelos es la prueba de que el contrato
no puede distinguir dos clases de perceptor que la ley separa. Cuando el contrato del sujeto pasivo
reciba el hecho del art. 3.2 como hecho propio —y no como el reverso de `recipient_is_physical_person`—
estas aserciones se invierten y el ente sin personalidad jurídica deja de obtener un desenlace.

## 1. Lo que dice el texto fijado

- **Art. 3.2 ISD:** «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por
  **personas jurídicas**, no están sujetos a este impuesto y se someterán al Impuesto sobre
  Sociedades» (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:130`).
- **Art. 5 ISD:** «Estarán obligados al pago del Impuesto a título de contribuyentes, **cuando sean
  personas físicas** [...] b) En las donaciones y demás transmisiones lucrativas «inter vivos»
  equiparables, el donatario o el favorecido por ellas» (`:148`, `:152`).
- **Art. 35.4 LGT:** «Tendrán la consideración de obligados tributarios, **en las leyes en que así se
  establezca**, las **herencias yacentes, comunidades de bienes** y demás entidades que, **carentes
  de personalidad jurídica**, constituyan una unidad económica o un patrimonio separado susceptibles
  de imposición» (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:780`).

Una comunidad de bienes o una herencia yacente no es persona física ni es persona jurídica. El
art. 3.2 no la nombra, de modo que de él no se sigue la no sujeción; el art. 5 no la resuelve por su
nombre; y la LGT solo la declara obligada tributaria «en las leyes en que así se establezca», con un
reglamento del ISD —el RD 1629/1991— que no está fijado en `sources/`. Para esa clase, el texto
fijado no da un desenlace determinado: da una pregunta abierta. El contrato de `IsdDonationTaxpayer`
solo recibe `recipient_is_physical_person`, así que el único valor disponible para ella es `false`,
que es el mismo que declara una sociedad, y el módulo responde con un desenlace cerrado.

## 2. H1.1 — Comunidad de bienes donataria: el módulo afirma la no sujeción del art. 3.2

```catala
#[test]
declaration scope Test_H1_1_Comunidad_De_Bienes_Afirma_El_Art3_2:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_H1_1_Comunidad_De_Bienes_Afirma_El_Art3_2:
  # Hechos: comunidad de bienes donataria de un solar, sin personalidad jurídica (LGT art. 35.4). No
  # es persona física, así que el contrato solo puede declararla con este booleano en falso.
  definition result.recipient_is_physical_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  # Lo que el módulo publica hoy: la no sujeción del art. 3.2 —un precepto que habla solo de
  # «personas jurídicas»— y ninguna obligación de pago. Es un desenlace determinado para una clase
  # que el texto fijado no resuelve (hallazgo H1).
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = false
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

## 3. H1.2 — La misma clase, en el adaptador de la misma cadena: indeterminado

```catala
#[test]
declaration scope Test_H1_2_Misma_Clase_En_El_Adaptador_Indeterminada:
  output result scope Galicia_isd_ordinary_liquidation.GaliciaIsdOrdinaryLiquidation

scope Test_H1_2_Misma_Clase_En_El_Adaptador_Indeterminada:
  # Los mismos hechos de perceptor que H1.1 —`recipient_is_legal_person` y
  # `recipient_is_physical_person` en falso— sobre una donación genuina con los requisitos de la
  # calificación acreditados. El adaptador no la trata como sociedad ni le presupone contribuyente:
  # publica `Indeterminate` y ninguna magnitud consumible, que es lo que la auditoría considera
  # honesto para esta clase.
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  definition result.recipient_is_legal_person equals false
  definition result.recipient_is_physical_person equals false
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.regional_reductions_regulated equals true
  definition result.regional_regulation_applicable equals true
  definition result.state_reductions equals []
  definition result.regional_reductions equals []
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.regional_scale_approved equals true
  definition result.regional_coefficients_approved equals true
  definition result.real_obligation_to_contribute equals false
  definition result.real_estate_located_abroad equals false
  definition result.taxpayer_or_donor_not_resident equals false
  definition result.donation_formalized_in_public_deed equals true
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.liquidation_status = Indeterminate
  assertion result.taxable_base = Absent
  assertion result.taxable_base_after_reductions = Absent
  assertion result.tariff_origin = Absent
  assertion result.gross_tax = Absent
  assertion result.multiplier_coefficient = Absent
  assertion result.tax_liability = Absent
```

## 4. H1.3 — Una sociedad real tiene exactamente el mismo contrato

```catala
#[test]
declaration scope Test_H1_3_Sociedad_Real_Mismo_Contrato:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_H1_3_Sociedad_Real_Mismo_Contrato:
  # Una sociedad limitada donataria —persona jurídica del art. 3.2— declara los mismos siete hechos
  # que H1.1, con los mismos valores. Que los dos casos sean indistinguibles para el módulo es el
  # hallazgo: la no sujeción es correcta aquí y la misma salida es una afirmación no sostenida en
  # H1.1, sin que el contrato tenga un hecho con el que separarlas.
  definition result.recipient_is_physical_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = false
```

## 5. Control — la persona física donataria sigue siendo el contribuyente del art. 5.b)

```catala
#[test]
declaration scope Test_H1_4_Persona_Fisica_Donataria_Control:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_H1_4_Persona_Fisica_Donataria_Control:
  # Art. 5.b) ISD: el donatario persona física es el contribuyente. Este caso no discute el
  # hallazgo: fija que la rama que sí tiene precepto sigue publicando lo que el texto concede.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = true
  assertion result.presumed_taxable_base = Absent
```

## 6. Cómo se cierra el hallazgo

El test no propone una fórmula: la corrección es de contrato y pide, como mínimo, un hecho propio del
art. 3.2 (`recipient_is_legal_person`, tal como ya lo recibe `Galicia_isd_ordinary_liquidation`) y un
desenlace para la clase que no es ni persona física ni persona jurídica. Mientras el contrato no lo
tenga, `IsdDonationTaxpayer` publica un estado determinado donde el texto fijado no lo concede, y por
eso `W5-ISD-02` no puede pasar a `auditado`. Todos los hechos de estos casos son sintéticos: no hay
datos de personas ni liquidaciones reales.
