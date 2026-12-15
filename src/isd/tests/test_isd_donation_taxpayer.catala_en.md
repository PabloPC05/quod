> Using Isd_donation_taxpayer

# Tests (Coder) — W5-ISD-02 Sujeto pasivo de la donación y presunciones de transmisión lucrativa

Cubre el sujeto pasivo del art. 5.b) de la Ley 29/1987, las dos presunciones de transmisión
lucrativa del art. 4.1 y 4.2, la excepción probatoria del art. 4.2 («a menos que se pruebe»), el
importe presumido del art. 4.2 y el trámite de audiencia del art. 4.3. Cubre también la no sujeción
del art. 3.2 del adquirente persona jurídica, que tiene valor propio en `IsdDonationTaxpayerKind`
desde el recongelado del `ADR 042` §1, y que la base presumida no se publica sobre un adquirente no
sujeto (`ADR 042` §1.3).

Umbral: el backlog declara `$0` para el valor de los bienes o derechos transmitidos, que es el
suelo de la magnitud y no una acotación del precepto. Se prueba en `$0` y en `$0.01`; su punto
inferior sería un importe negativo, que aquí no es una base deducible sino un dato fuera de dominio
del llamador (`ADR 003` §4.4), y se prueba aparte con `-$1,234.56` para dejar fijado que el módulo
conserva el signo y no lo recorta a cero (`ADR 003` §4.1).

Clases de entrada: `negative_money`, con el valor transmitido negativo de
`Test_Art4_2_Base_Negativa_Fuera_De_Dominio`. El ticket no declara las demás clases cerradas.

## 1. Art. 5.b) — el contribuyente es el donatario o el favorecido

```catala
#[test]
declaration scope Test_Art5_Donatario_Persona_Fisica:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art5_Donatario_Persona_Fisica:
  # Donación sin ninguna de las presunciones del art. 4: el contribuyente es el donatario
  # (art. 5.b) y el valor transmitido no cuantifica ninguna presunción.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = true
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.presumption_duly_communicated = true

#[test]
declaration scope Test_Art5_Adquirente_Persona_Juridica:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art5_Adquirente_Persona_Juridica:
  # Art. 5: la obligación «a título de contribuyentes, cuando sean personas físicas». Con una
  # persona jurídica no hay contribuyente por este impuesto y el incremento «no está sujeto»
  # (art. 3.2 ISD): la salida publica la no sujeción, no una categoría de contribuyente falsa
  # (ADR 042 §1).
  definition result.recipient_is_physical_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = false
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent

#[test]
declaration scope Test_Art3_2_Persona_Juridica_Con_Hechos_Del_Art4_2:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art3_2_Persona_Juridica_Con_Hechos_Del_Art4_2:
  # Art. 3.2 frente al art. 4.2: aunque concurran los hechos de la presunción —adquisición onerosa
  # del ascendiente como representante de un menor, sin la prueba que la rebate—, un incremento
  # obtenido por una persona jurídica «no está sujeto a este impuesto» y no hay contribuyente del
  # art. 5.b). La no sujeción se declara antes que la presunción, de modo que `taxpayer_kind` no
  # levanta un conflicto: la presunción se publica como hecho y el sujeto sigue sin existir
  # (ADR 042 §1).
  definition result.recipient_is_physical_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $120,000.00
  assertion result.taxpayer_kind = LegalEntityNotSubjectArticle3Two
  assertion result.obligation_to_pay_tax = false
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumption_duly_communicated = true
  # El art. 4.2 cuantifica la presunción «a favor de éstos», los descendientes menores, y aquí el
  # adquirente es una persona jurídica: la base no se publica como consumible sobre un patrimonio no
  # sujeto (art. 3.2), de modo que la salida es `Absent` y la no sujeción no se convierte en una
  # donación gratuita por defecto (ADR 042 §1.3).
  assertion result.presumed_taxable_base = Absent
```

## 2. Art. 4.1 — disminución de patrimonio con incremento del relacionado dentro del plazo

```catala
#[test]
declaration scope Test_Art4_1_Los_Dos_Hechos_Concurrentes:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_1_Los_Dos_Hechos_Concurrentes:
  # Art. 4.1: la disminución acreditada por la Administración y el incremento patrimonial del
  # cónyuge, descendientes, herederos o legatarios dentro del plazo del art. 25. La presunción
  # existe, pero el apartado 1 no cuantifica la adquisición (`:136`): la base imponible se
  # determina por el art. 9.1.b) como en cualquier otra donación, así que el importe presumido es
  # `Absent` y no el valor transmitido del apartado 2 (`:138`; ADR 031 §1.1).
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $100,000
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = true
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Absent
  assertion result.presumption_duly_communicated = true

#[test]
declaration scope Test_Art4_1_Sin_Disminucion_Acreditada:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_1_Sin_Disminucion_Acreditada:
  # Art. 4.1: sin «la disminución del patrimonio de una persona» en los registros o datos de la
  # Administración no hay presunción aunque el relacionado se haya enriquecido.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.taxpayer_kind = DoneeOrFavouredParty

#[test]
declaration scope Test_Art4_1_Incremento_Fuera_Del_Plazo_Art_25:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_1_Incremento_Fuera_Del_Plazo_Art_25:
  # Art. 4.1: el incremento del relacionado solo presume si ocurre «siempre dentro del plazo de
  # prescripción del artículo 25».
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

## 3. Art. 4.2 — adquisición onerosa del ascendiente en representación del menor

```catala
#[test]
declaration scope Test_Art4_2_Menor_Representado:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_2_Menor_Representado:
  # Art. 4.2: la adquisición onerosa del ascendiente en representación del descendiente menor
  # presume la transmisión lucrativa «a favor de éstos» y el sujeto pasivo pasa a ser el menor.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.50
  assertion result.taxpayer_kind = MinorDescendantUnderArticle4Two
  assertion result.obligation_to_pay_tax = true
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content $250,000.50
  assertion result.presumption_duly_communicated = true

#[test]
declaration scope Test_Art4_2_Prueba_De_Medios_Del_Menor:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_2_Prueba_De_Medios_Del_Menor:
  # Art. 4.2, excepción: «a menos que se pruebe la previa existencia de bienes o medios
  # suficientes del menor para realizarla y su aplicación a este fin». La presunción decae y el
  # contribuyente vuelve a ser el de la regla general del art. 5.b).
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals true
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $250,000.50
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent

#[test]
declaration scope Test_Art4_2_Sin_Adquisicion_Onerosa_Del_Ascendiente:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_2_Sin_Adquisicion_Onerosa_Del_Ascendiente:
  # Art. 4.2: sin la adquisición onerosa del ascendiente en representación del menor no hay
  # presunción, aunque el menor no tenga bienes propios.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $250,000.50
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.taxpayer_kind = DoneeOrFavouredParty

#[test]
declaration scope Test_Art4_2_Base_Cero:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_2_Base_Cero:
  # Frontera inferior del valor transmitido: `$0` es el suelo de la magnitud (el backlog declara
  # el umbral `$0`), y la presunción existe con valor cero en lugar de devolver `Absent`.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content $0

#[test]
declaration scope Test_Art4_2_Base_Un_Centimo:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_2_Base_Un_Centimo:
  # `$0 + 0.01` del umbral `$0`: el importe presumido conserva el céntimo.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $0.01
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content $0.01

#[test]
declaration scope Test_Art4_2_Base_Negativa_Fuera_De_Dominio:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_2_Base_Negativa_Fuera_De_Dominio:
  # Clase de entrada `negative_money`. El art. 4.2 no acota el valor a cero, así que el módulo no
  # lo recorta (ADR 003 §4.1): un valor negativo es un dato fuera de dominio del llamador
  # (ADR 003 §4.4) y se publica con su signo, sin enmascararlo.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals -$1,234.56
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content -$1,234.56

#[test]
declaration scope Test_Art4_1_Y_Art4_2_Concurrentes:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_1_Y_Art4_2_Concurrentes:
  # Las dos presunciones del art. 4 pueden concurrir: la del apartado 2 fija el sujeto pasivo en el
  # menor y el importe presumido es el valor de los bienes o derechos transmitidos.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $80,000
  assertion result.taxpayer_kind = MinorDescendantUnderArticle4Two
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content $80,000
```

## 4. Art. 4.3 — puesta en conocimiento antes de girar la liquidación

```catala
#[test]
declaration scope Test_Art4_3_Presuncion_Comunicada:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_3_Presuncion_Comunicada:
  # Art. 4.3: la presunción se puso en conocimiento del interesado antes de girar la liquidación.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $30,000
  assertion result.presumption_duly_communicated = true

#[test]
declaration scope Test_Art4_3_Presuncion_Sin_Comunicar:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_3_Presuncion_Sin_Comunicar:
  # Art. 4.3: existe presunción y no se comunicó antes de la liquidación; el llamador puede
  # rechazar la liquidación con esta salida.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $30,000
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumption_duly_communicated = false

#[test]
declaration scope Test_Art4_3_Sin_Presuncion_No_Hay_Tramite:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer

scope Test_Art4_3_Sin_Presuncion_No_Hay_Tramite:
  # Art. 4.3: el trámite se refiere a «las presunciones a que se refieren los números
  # anteriores»; sin presunción no hay nada que poner en conocimiento.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $30,000
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumption_duly_communicated = true
```
