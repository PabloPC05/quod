> Using Isd_transfer_and_taxable_event

# Tests (Coder) — W5-ISD-01 Calificación de la entrega (art. 618 y 619 CC) y hecho imponible de la donación (art. 3 ISD)

El ticket no declara umbrales de frontera ni clases de entrada en el backlog (`boundary_thresholds` y
`edge_classes` vacíos): el módulo no calcula importes, solo califica hechos y publica booleanos y una
enumeración. Los casos que siguen cubren los cuatro supuestos del ADR 012 §2, las seis filas del orden
de calificación del ADR 024 §6 y la exclusión de las personas jurídicas del art. 3.2 ISD.

| Caso | `transfer_nature` | ISD | IRPF del perceptor | IRPF del donante |
| :--- | :--- | :--- | :--- | :--- |
| Donación de 20.000 € en metálico (art. 618 CC) | `LucrativeInterVivos` | sí | no | sí |
| Donación de empresa del art. 20.6 ISD | `LucrativeInterVivos` | sí | no | no |
| Pago de 20.000 € por servicios con deuda exigible (art. 619 CC) | `PayableServicePayment` | no | sí | no |
| Méritos o servicios no exigibles (art. 619 CC) | `RemuneratoryInterVivos` | sí | no | sí |
| Donación modal del art. 619 CC, segunda parte | `LucrativeInterVivos` | sí | no | sí |
| Entrega gratuita sin liberalidad ni aceptación (art. 3.1.b ISD) | `OtherGratuitousInterVivos` | sí | no | sí |
| Contraprestación onerosa (art. 3.1.b ISD, «a título gratuito») | `OnerousTransmission` | no | sí | no |
| Herencia o seguro sobre la vida (art. 3.1.a y 3.1.c ISD) | `SuccessionOrLifeInsurance` | sí | no | no |

## 1. `IsdTransferClassification` — las seis naturalezas del ADR 024 §6

### 1.1 Donación del art. 618 CC

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article618_CashDonation:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article618_CashDonation:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article618_FamilyBusinessDonation:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article618_FamilyBusinessDonation:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

### 1.2 Donación por méritos o servicios sin deuda exigible (art. 619 CC, primera parte)

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article619_MeritWithoutPayableDebt:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article619_MeritWithoutPayableDebt:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = RemuneratoryInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

### 1.3 Servicios que sí son deuda exigible (art. 619 CC, «siempre que no constituyan deudas exigibles»)

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article619_PayableServicePayment:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article619_PayableServicePayment:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = PayableServicePayment
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article619_PayableServiceAndOnerousConsideration:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article619_PayableServiceAndOnerousConsideration:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = PayableServicePayment
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

### 1.4 Donación modal: gravamen inferior al valor de lo donado (art. 619 CC, segunda parte)

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article619_ChargeBelowValue:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article619_ChargeBelowValue:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = LucrativeInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article619_ChargeBelowValueWithoutAcceptance:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article619_ChargeBelowValueWithoutAcceptance:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdTransferClassification_Article619_MeritWithoutAcceptance:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Article619_MeritWithoutAcceptance:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

### 1.5 Cláusula residual del art. 3.1.b) ISD: entrega gratuita que no es donación

```catala
#[test]
declaration scope Test_IsdTransferClassification_ResidualGratuitousWithoutLiberalityOrAcceptance:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_ResidualGratuitousWithoutLiberalityOrAcceptance:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdTransferClassification_ResidualGratuitousFamilyBusinessDonation:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_ResidualGratuitousFamilyBusinessDonation:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = OtherGratuitousInterVivos
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

### 1.6 Contraprestación onerosa (art. 3.1.b ISD, «a título gratuito»)

```catala
#[test]
declaration scope Test_IsdTransferClassification_OnerousTransmission:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_OnerousTransmission:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals false
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = OnerousTransmission
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.donee_income_subject_to_personal_income_tax = true
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

### 1.7 Título sucesorio o seguro sobre la vida (art. 3.1.a y 3.1.c ISD)

```catala
#[test]
declaration scope Test_IsdTransferClassification_Succession:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_Succession:
  definition result.liberality_proven equals false
  definition result.donee_acceptance_proven equals false
  definition result.merit_or_service_rendered_to_donor equals false
  definition result.service_constitutes_payable_debt equals false
  definition result.donee_bears_charge_below_value equals false
  definition result.onerous_consideration_paid equals false
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals false
  assertion result.transfer_nature = SuccessionOrLifeInsurance
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

```catala
#[test]
declaration scope Test_IsdTransferClassification_SuccessionPrevailsOverOnerousConsideration:
  output result scope Isd_transfer_and_taxable_event.IsdTransferClassification

scope Test_IsdTransferClassification_SuccessionPrevailsOverOnerousConsideration:
  definition result.liberality_proven equals true
  definition result.donee_acceptance_proven equals true
  definition result.merit_or_service_rendered_to_donor equals true
  definition result.service_constitutes_payable_debt equals true
  definition result.donee_bears_charge_below_value equals true
  definition result.onerous_consideration_paid equals true
  definition result.title_is_succession_or_life_insurance equals true
  definition result.assets_covered_by_article_20_6 equals true
  assertion result.transfer_nature = SuccessionOrLifeInsurance
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.donee_income_subject_to_personal_income_tax = false
  assertion result.donor_capital_gain_subject_to_personal_income_tax = false
```

## 2. `IsdDonationTaxableEvent` — hecho imponible del art. 3.1 y exclusión del art. 3.2

```catala
#[test]
declaration scope Test_IsdDonationTaxableEvent_PhysicalPersonDonation:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_IsdDonationTaxableEvent_PhysicalPersonDonation:
  definition result.transfer_nature equals LucrativeInterVivos
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = true
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_IsdDonationTaxableEvent_LegalPersonDonation:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_IsdDonationTaxableEvent_LegalPersonDonation:
  definition result.transfer_nature equals LucrativeInterVivos
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdDonationTaxableEvent_LegalPersonRemuneratoryDonation:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_IsdDonationTaxableEvent_LegalPersonRemuneratoryDonation:
  definition result.transfer_nature equals RemuneratoryInterVivos
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdDonationTaxableEvent_LegalPersonResidualGratuitous:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_IsdDonationTaxableEvent_LegalPersonResidualGratuitous:
  definition result.transfer_nature equals OtherGratuitousInterVivos
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdDonationTaxableEvent_LegalPersonSuccession:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_IsdDonationTaxableEvent_LegalPersonSuccession:
  definition result.transfer_nature equals SuccessionOrLifeInsurance
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = true
```

```catala
#[test]
declaration scope Test_IsdDonationTaxableEvent_LegalPersonPayableServicePayment:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_IsdDonationTaxableEvent_LegalPersonPayableServicePayment:
  definition result.transfer_nature equals PayableServicePayment
  definition result.recipient_is_legal_person equals true
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = false
```

```catala
#[test]
declaration scope Test_IsdDonationTaxableEvent_PhysicalPersonOnerousTransmission:
  output result scope Isd_transfer_and_taxable_event.IsdDonationTaxableEvent

scope Test_IsdDonationTaxableEvent_PhysicalPersonOnerousTransmission:
  definition result.transfer_nature equals OnerousTransmission
  definition result.recipient_is_legal_person equals false
  assertion result.subject_to_inheritance_and_gift_tax = false
  assertion result.subject_to_corporate_income_tax = false
```
