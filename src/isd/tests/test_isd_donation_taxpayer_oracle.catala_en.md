> Using Isd_donation_taxpayer

# Tests (Oracle) — W5-ISD-02 Sujeto pasivo de la donación y presunciones de transmisión lucrativa

Casos del **Oracle ciego**: cada valor esperado está deducido a mano del texto legal fijado y de la
`catala-metadata` congelada, nunca de una ejecución ni del módulo del Coder (`AGENTS.md` §5.2).
Fuente única: `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
`ecc4d995586c21893790b4a1b83594d88cdb9b58`) [ISD_29_1987]. La interfaz que se prueba es la
`catala-metadata` congelada por el Planner, en su versión recongelada tras el arbitraje de
`docs/ADR/031-arbitraje-isd-donaciones.md`, con huella
`6e2fd256ca7de9114f600460b762567481837c54b3972ab56c2aa8877ad8a2c0`.

## Texto fijado de los preceptos que se prueban

Artículo 5 (líneas 146-154), el sujeto pasivo:

```text
###### Artículo 5. Sujetos pasivos.

Estarán obligados al pago del Impuesto a título de contribuyentes, cuando sean personas físicas:

a) En las adquisiciones «mortis causa», los causahabientes.

b) En las donaciones y demás transmisiones lucrativas «inter vivos» equiparables, el donatario o el favorecido por ellas.

c) En los seguros sobre la vida, los beneficiarios.
```

Artículo 4 (líneas 134-140), las presunciones de hecho imponible:

```text
###### Artículo 4. Presunciones de hechos imponibles.

1\. Se presumirá la existencia de una transmisión lucrativa cuando de los registros fiscales o de los datos que obren en la Administración resultare la disminución del patrimonio de una persona y simultáneamente o con posterioridad, pero siempre dentro del plazo de prescripción del artículo 25, el incremento patrimonial correspondiente en el cónyuge, descendientes, herederos o legatarios.

2\. En las adquisiciones a título oneroso realizadas por los ascendientes como representantes de los descendientes menores de edad, se presumirá la existencia de una transmisión lucrativa a favor de éstos por el valor de los bienes o derechos transmitidos, a menos que se pruebe la previa existencia de bienes o medios suficientes del menor para realizarla y su aplicación a este fin.

3\. Las presunciones a que se refieren los números anteriores se pondrán en conocimiento de los interesados para que puedan formular cuantas alegaciones y pruebas estimen convenientes a su derecho, antes de girar las liquidaciones correspondientes.
```

Artículo 25 (líneas 585-589), al que el art. 4.1 remite el plazo de prescripción:

```text
###### Artículo 25. Prescripción.

1\. La prescripción se aplicará de acuerdo con lo previsto en los artículos 64 y siguientes de la Ley General Tributaria.
```

Artículo 9.1.b) (línea 198), la base imponible de la donación a la que remite la presunción del
art. 4.1 cuando esta no fija importe:

```text
b) En las donaciones y demás transmisiones lucrativas ''inter vivos'' equiparables, el valor neto de los bienes y derechos adquiridos, entendiéndose como tal el valor de los bienes y derechos minorado por las cargas y deudas que fueren deducibles.
```

## Reglas deducidas del texto (cada una con su caso)

| Regla | Deducción | Casos |
| :--- | :--- | :--- |
| R1 | Art. 5: la obligación de pago existe «cuando sean personas físicas», y el art. 1 limita el tributo a «los incrementos patrimoniales obtenidos a título lucrativo por personas físicas». Luego `obligation_to_pay_tax` es verdadera si y solo si `recipient_is_physical_person`. | 1, 2, 3 |
| R2 | Art. 4.1: la presunción exige **dos** hechos, la disminución del patrimonio registrada por la Administración **y** el incremento correspondiente en cónyuge, descendientes, herederos o legatarios, «siempre dentro del plazo de prescripción del artículo 25». Faltando cualquiera de los dos no hay presunción. | 4, 5, 6, 7 |
| R3 | Art. 4.2: la presunción exige la adquisición onerosa del ascendiente como representante del descendiente menor de edad **y** que no se pruebe «la previa existencia de bienes o medios suficientes del menor para realizarla y su aplicación a este fin» (la excepción va en el propio precepto: «a menos que»). | 8, 9, 10 |
| R4 | `presumption_of_lucrative_transmission` es la disyunción de R2 y R3: el art. 4 numera dos presunciones autónomas del mismo hecho imponible. | 4, 8, 11 |
| R5 | `presumed_taxable_base`: de los dos números del art. 4 solo el segundo cuantifica la adquisición —«se presumirá la existencia de una transmisión lucrativa a favor de éstos por el valor de los bienes o derechos transmitidos» (`:138`)—, mientras que el primero presume «la existencia de una transmisión lucrativa» y no fija importe (`:136`); con la del art. 4.1 la base se determina por el art. 9.1.b) (`:198`), que es otra magnitud. Así: con la presunción del 4.2, `Present` de ese valor; sin ninguna presunción **y con la del 4.1 sola**, `Absent` (ADR 031 §1.1; `Absent` y no `$0`, porque un cero afirmaría una presunción de base nula, ADR 012 §4.2). | 4, 8, 9, 10, 11, 14, 15, 16, 17 |
| R6 | `taxpayer_kind`: el art. 4.2 presume la transmisión «a favor de éstos», es decir, del descendiente menor, y el art. 5.b) hace contribuyente al «favorecido por ellas»; por eso, cuando la presunción del 4.2 se cumple, la clase es `MinorDescendantUnderArticle4Two`, y en otro caso la del donatario del art. 5.b), `DoneeOrFavouredParty`. | 1, 8, 9, 10, 11 |
| R7 | Art. 4.3: el trámite de audiencia se refiere a «las presunciones a que se refieren los números anteriores» y se publica tal cual llega en `presumption_duly_communicated`; no condiciona la obligación de pago. | 12, 13 |

Los umbrales del ticket son un solo importe, `$0`, y la clase de entrada declarada es
`negative_money`. No hay edades, porcentajes, escalas, divisores, listas ni fechas en la
`catala-metadata` de este *scope*, así que las fronteras que se prueban son las del importe: `$0`,
`$0.01` (el punto superior de `$0`) y un importe negativo literal.

## 1. Artículo 5 — quién es el contribuyente de la donación

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art5_Physical_Donee_No_Presumption:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art5_Physical_Donee_No_Presumption:
  # Art. 5, párrafo primero y letra b): «Estarán obligados al pago del Impuesto a título de
  # contribuyentes, cuando sean personas físicas: [...] b) En las donaciones [...] el donatario
  # o el favorecido por ellas». Donatario persona física y ningún dato del art. 4: no hay
  # presunción (R2 y R3 no se cumplen) y la base presumida no existe.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = true
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art5_Legal_Person_Donee:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art5_Legal_Person_Donee:
  # Art. 5: la obligación de pago se limita a «cuando sean personas físicas», y el art. 1 ciñe
  # el tributo a «los incrementos patrimoniales obtenidos a título lucrativo por personas
  # físicas» (el art. 3.2 remite a las personas jurídicas al Impuesto sobre Sociedades). Con un
  # donatario que no es persona física no hay obligación de pago.
  definition result.recipient_is_physical_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.obligation_to_pay_tax = false
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art5_Legal_Person_Under_Article4Two:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art5_Legal_Person_Under_Article4Two:
  # La presunción del art. 4.2 no levanta el límite subjetivo del art. 5: aunque la adquisición
  # onerosa del ascendiente se presuma transmisión lucrativa, el destinatario que no es persona
  # física no está obligado al pago (arts. 1 y 5, y art. 3.2 para la persona jurídica).
  definition result.recipient_is_physical_person equals false
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.obligation_to_pay_tax = false
```

## 2. Artículo 4.1 — disminución de patrimonio e incremento en el círculo de parientes

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_Applies:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_Applies:
  # Art. 4.1: «cuando de los registros fiscales o de los datos que obren en la Administración
  # resultare la disminución del patrimonio de una persona y simultáneamente o con
  # posterioridad, pero siempre dentro del plazo de prescripción del artículo 25, el incremento
  # patrimonial correspondiente en el cónyuge, descendientes, herederos o legatarios». Se dan los
  # dos hechos: hay presunción de transmisión lucrativa. Lo presumido es el título, no el sujeto
  # pasivo: el contribuyente sigue siendo el donatario o favorecido del art. 5.b) (ADR 012 §4.1).
  # La base presumida es `Absent` y no un importe: este apartado presume «la existencia de una
  # transmisión lucrativa» (`:136`) y no fija cuantía, y el único importe que el art. 4 cuantifica
  # es el del apartado 2, «por el valor de los bienes o derechos transmitidos» (`:138`), que es el
  # del supuesto del ascendiente representante del menor y no el de este. Trasladar aquí el valor
  # de `transferred_assets_and_rights_value` —100.000,00, que el llamador entrega como valor de lo
  # transmitido— sería convertir el importe del 4.2 en el del 4.1. Con esta presunción la base
  # imponible se determina por el art. 9.1.b) (`:198`), «el valor neto de los bienes y derechos
  # adquiridos [...] minorado por las cargas y deudas que fueren deducibles», que es otra magnitud
  # y no la publica este *scope* (ADR 031 §1.1; el comentario de la `catala-metadata` cita §2.1, que
  # en el ADR trata de otro ticket, `W5-ISD-03`).
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.presumed_taxable_base = Absent
  assertion result.obligation_to_pay_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_Outside_Prescription:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_Outside_Prescription:
  # Art. 4.1: el incremento del pariente solo sirve si llega «siempre dentro del plazo de
  # prescripción del artículo 25». Fuera de ese plazo no hay presunción: la conjunción del
  # precepto falla por el segundo hecho.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.obligation_to_pay_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_No_Decrease_Recorded:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_No_Decrease_Recorded:
  # Art. 4.1: la primera mitad de la conjunción es que «resultare la disminución del patrimonio
  # de una persona»; sin ese dato administrativo no se presume nada aunque haya incremento en el
  # pariente. La fuente del hecho es el registro de la Administración y no la declaración.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  # Falta la presunción, no la donación: el donatario sigue siendo persona física y el art. 5.b)
  # le obliga al pago de la donación declarada del art. 3.1.b).
  assertion result.obligation_to_pay_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_1_Neither:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_1_Neither:
  # Art. 4.1 sin ninguno de sus dos hechos: caso base de la conjunción, que es la donación
  # declarada del art. 3.1.b) y no la presunta. Los hechos son los mismos que en el primer caso
  # del art. 5, así que la obligación de pago y la clase tienen que salir iguales: es el control
  # de que la falta de presunción no altera al contribuyente del art. 5.b).
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.obligation_to_pay_tax = true
```

## 3. Artículo 4.2 — adquisición onerosa del ascendiente en nombre del menor

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_2_Applies:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_2_Applies:
  # Art. 4.2: «En las adquisiciones a título oneroso realizadas por los ascendientes como
  # representantes de los descendientes menores de edad, se presumirá la existencia de una
  # transmisión lucrativa a favor de éstos por el valor de los bienes o derechos transmitidos».
  # Se cumple el supuesto y no se ha probado la excepción: hay presunción, la base presumida es
  # el valor transmitido (250.000,00, tal cual lo entrega el llamador: el precepto no manda
  # operación alguna sobre él) y la clase es la del descendiente menor, «a favor de éstos».
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = MinorDescendantUnderArticle4Two
  assertion result.presumed_taxable_base = Present content $250,000.00
  assertion result.obligation_to_pay_tax = true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_2_Rebutted_By_Minor_Means:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_2_Rebutted_By_Minor_Means:
  # Art. 4.2, excepción del propio precepto: «a menos que se pruebe la previa existencia de
  # bienes o medios suficientes del menor para realizarla y su aplicación a este fin». Probada
  # la excepción no hay presunción y no hay base presumida; la clase vuelve a la del art. 5.b).
  # Este caso no asevera `obligation_to_pay_tax` a propósito (ADR 031 §1.4.2). `obligation_to_pay_tax`
  # publica el requisito de la letra b) del art. 5 —que el perceptor sea persona física— sobre una
  # entrega que el llamador ya calificó como donación o transmisión lucrativa equiparable, y no
  # reclasifica la entrega ni niega la obligación en el vértice en que la presunción del art. 4
  # queda rebatida (ADR 031 §2.2): rebatida la presunción, lo que no hay es hecho presunto, no una
  # recalificación de la entrega, que es materia del llamador (`W5-ISD-01`).
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals true
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.taxpayer_kind = DoneeOrFavouredParty
  assertion result.presumed_taxable_base = Absent
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_2_Not_Onerous_Acquisition:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_2_Not_Onerous_Acquisition:
  # Art. 4.2: el supuesto exige una «adquisición a título oneroso» del ascendiente que actúe
  # «como representante» de un descendiente menor de edad. Sin ese supuesto la excepción del
  # menor no tiene nada que rebatir y no se presume transmisión lucrativa.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
  assertion result.taxpayer_kind = DoneeOrFavouredParty
```

## 4. Concurrencia de las dos presunciones — la del 4.2 prevalece en la clase

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Both_Presumptions:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Both_Presumptions:
  # Los dos apartados del art. 4 pueden cumplirse a la vez: el 4.1 presume la existencia de la
  # transmisión lucrativa y el 4.2 la presume, además, «a favor» del descendiente menor por el
  # valor de lo transmitido. Como el 4.2 nombra al favorecido y el art. 5.b) hace contribuyente
  # al favorecido, la clase es la del menor y la base es el valor del apartado 2, que es el único
  # importe que la ley cuantifica.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $250,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.taxpayer_kind = MinorDescendantUnderArticle4Two
  assertion result.presumed_taxable_base = Present content $250,000.00
  assertion result.obligation_to_pay_tax = true
```

## 5. Artículo 4.3 — publicidad de la presunción antes de girar la liquidación

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_3_Communicated:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_3_Communicated:
  # Art. 4.3: «Las presunciones [...] se pondrán en conocimiento de los interesados para que
  # puedan formular cuantas alegaciones y pruebas estimen convenientes a su derecho, antes de
  # girar las liquidaciones correspondientes». Hay presunción y el trámite se ha cumplido: la
  # salida lo refleja.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_duly_communicated = true
  assertion result.presumption_of_lucrative_transmission = true
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Art4_3_Not_Communicated:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Art4_3_Not_Communicated:
  # Art. 4.3 es un trámite y no un supuesto del tributo (ADR 012 §4.4): la liquidación girada sin
  # oír al interesado queda denunciada en `presumption_duly_communicated`, pero la presunción y la
  # obligación de pago se mantienen. Es el llamador quien rechaza la liquidación con ese dato.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals true
  definition result.related_party_wealth_increase_within_prescription equals true
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $100,000.00
  assertion result.presumption_duly_communicated = false
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.obligation_to_pay_tax = true
```

## 6. El importe presumido — frontera en $0, un céntimo y el signo negativo

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_Zero:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_Zero:
  # Umbral $0: la presunción del art. 4.2 se cumple y el valor transmitido es cero. El precepto
  # cuantifica la presunción «por el valor de los bienes o derechos transmitidos», así que la
  # base presumida es 0,00 y no `Absent`: la presunción existe, lo que vale cero es lo
  # transmitido (ADR 012 §4.2, que reserva `Absent` para la ausencia de presunción).
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content $0
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_One_Cent:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_One_Cent:
  # Umbral $0, punto superior: un céntimo. El importe de la presunción no se redondea ni se
  # acota (ADR 003 §3.d y §4.1): se publica el valor recibido tal cual.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals $0.01
  assertion result.presumed_taxable_base = Present content $0.01
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_Negative:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_Negative:
  # `negative_money`. Auto de instrucción: un valor negativo de los bienes transmitidos. El
  # art. 4.2 no acota el importe a $0 —fija la presunción «por el valor de los bienes o derechos
  # transmitidos»— y ADR 003 §4.1 prohíbe recortar donde la ley no lo manda: el signo se conserva
  # y se ve, porque un valor negativo es un dato fuera de dominio del llamador (ADR 003 §4.4) y
  # enmascararlo ocultaría el error. La presunción, en cambio, no depende del signo.
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals true
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals true
  definition result.transferred_assets_and_rights_value equals -$1,000.00
  assertion result.presumption_of_lucrative_transmission = true
  assertion result.presumed_taxable_base = Present content -$1,000.00
```

```catala
#[test]
declaration scope Test_W5ISD02_Oracle_Value_Zero_Without_Presumption:
  output result scope Isd_donation_taxpayer.IsdDonationTaxpayer
scope Test_W5ISD02_Oracle_Value_Zero_Without_Presumption:
  # La otra mitad de la frontera $0: con el importe a cero pero sin presunción, la base presumida
  # es `Absent` y no `Present content $0` (ADR 012 §4.2). Es la pareja del caso del umbral y lo
  # que distingue «no hay presunción» de «la presunción vale cero».
  definition result.recipient_is_physical_person equals true
  definition result.wealth_decrease_recorded_by_administration equals false
  definition result.related_party_wealth_increase_within_prescription equals false
  definition result.onerous_acquisition_by_ascendant_as_minor_representative equals false
  definition result.minor_had_sufficient_prior_means_and_applied_them equals false
  definition result.presumption_communicated_before_liquidation equals false
  definition result.transferred_assets_and_rights_value equals $0
  assertion result.presumption_of_lucrative_transmission = false
  assertion result.presumed_taxable_base = Absent
```

## Cobertura y límites de este fichero

- **Frontera del único umbral (`$0`):** casos del importe cero, del céntimo y del cero sin
  presunción; el punto inferior del umbral es un importe negativo, que se prueba además por la
  clase `negative_money`.
- **Clases de entrada:** `negative_money` declarada y con evidencia literal (`-$1,000.00`). Las
  clases `zero_divisor`, `empty_and_singleton_list` y `boundary_dates` no se declaran en el
  ticket y no tendrían sujeto en esta `catala-metadata`: el *scope* no tiene divisores, ni listas,
  ni fechas.
- **Escala del impuesto y «cuota íntegra» del BOE:** fuera de este ticket. La tarifa estatal y sus
  coeficientes son el objeto de los módulos `Isd_state_tariff_and_tax` de la misma oleada, y el
  art. 4 no contiene tramos. Duplicarlos aquí rompería el contrato de un artículo por ticket
  (`AGENTS.md` §5.3).
- **Artículo 25:** el plazo de prescripción se remite a los «artículos 64 y siguientes de la Ley
  General Tributaria», que no está en `sources/`; entra ya valorado en
  `related_party_wealth_increase_within_prescription` (ADR 012 §4.5) y por eso el único caso que
  se prueba es su ausencia (caso «Outside_Prescription»).
- **`presumed_taxable_base`:** `Present` solo en la rama del art. 4.2 (valor transmitido, con su
  frontera de `$0`, `$0.01` y el negativo) y `Absent` en todas las demás, incluida la del art. 4.1
  sola («Applies»), que presume el título sin fijar cuantía (`:136` frente a `:138`) y deja la base
  al art. 9.1.b) (`:198`) (ADR 031 §1.1).
- **`obligation_to_pay_tax`:** se asevera en todos los casos en que los hechos describen una
  donación o una adquisición onerosa ya calificada (persona física destinataria ⇒ obligación, por
  el art. 5.b); se asevera `false` en los dos casos de destinatario que no es persona física. La
  única excepción es el caso del art. 4.2 rebatido, deliberadamente no aseverado (ADR 031 §1.4.2):
  la salida publica el requisito de la letra b) sobre una entrega que ya viene calificada del
  llamador y no niega la obligación en el vértice en que una presunción queda rebatida
  (ADR 031 §2.2), así que ese vértice no es un valor deducible del texto sino el reflejo de una
  precondición del llamador.
