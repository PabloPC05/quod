> Using Isd_cataluna_donation_nonprofit

# W8-CT-30 — Pruebas del Coder

```catala
#[test]
declaration scope Ct30Value0Below:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Value0Below:
  definition result.gift_amount equals -$0.01
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.00

#[test]
declaration scope Ct30Value0At:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Value0At:
  definition result.gift_amount equals $0.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.00

#[test]
declaration scope Ct30Value0Above:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Value0Above:
  definition result.gift_amount equals $0.01
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.01
  assertion result.nonprofit_reduction_exact = 0.0095

#[test]
declaration scope Ct30RegistrationYears2Below:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30RegistrationYears2Below:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 1
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30RegistrationYears2At:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30RegistrationYears2At:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30RegistrationYears2Above:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30RegistrationYears2Above:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 3
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30DocumentDateBefore:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30DocumentDateBefore:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-27|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30DocumentDateAt:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30DocumentDateAt:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30DocumentDateAfter:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30DocumentDateAfter:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-03-01|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30ApplicationDateBefore:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30ApplicationDateBefore:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-30|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30ApplicationDateAt:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30ApplicationDateAt:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30ApplicationDateAfter:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30ApplicationDateAfter:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-01|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30ExtendedApplicationDateBefore:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30ExtendedApplicationDateBefore:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2027-01-30|
  definition result.extension_justified equals true
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30ExtendedApplicationDateAt:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30ExtendedApplicationDateAt:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2027-01-31|
  definition result.extension_justified equals true
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30ExtendedApplicationDateAfter:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30ExtendedApplicationDateAfter:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2027-02-01|
  definition result.extension_justified equals true
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30NoPayment:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30NoPayment:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals false
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30NoApplication:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30NoApplication:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Absent
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30Creditor:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Creditor:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals true
  definition result.recipient_transfer equals false
  definition result.purpose_met equals true
  definition result.application_date equals Absent
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30Goods:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Goods:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals false
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals false
  definition result.purpose_met equals true
  definition result.application_date equals Absent
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0

#[test]
declaration scope Ct30Excluded:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Excluded:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals true
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30Property:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Property:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals true
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30Inactive:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Inactive:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals false
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30Accounts:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Accounts:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals false
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30Incomplete:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Incomplete:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals false
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30Misuse:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Misuse:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals false
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $0.00
  assertion result.nonprofit_reduction_exact = 0.0

#[test]
declaration scope Ct30Return:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Return:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals true
  definition result.proven_return equals $10.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0
  assertion result.rectification_available = true

#[test]
declaration scope Ct30NoClause:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30NoClause:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $10.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0
  assertion result.rectification_available = false

#[test]
declaration scope Ct30NoProof:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30NoProof:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals true
  definition result.proven_return equals $0.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0
  assertion result.rectification_available = false

#[test]
declaration scope Ct30Excess:
  output result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Ct30Excess:
  definition result.gift_amount equals $100.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-01-31|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-07-31|
  definition result.extension_justified equals false
  definition result.return_clause equals true
  definition result.proven_return equals $101.00
  assertion result.nonprofit_reduction = $95.00
  assertion result.nonprofit_reduction_exact = 95.0
  assertion result.rectification_available = false
```
