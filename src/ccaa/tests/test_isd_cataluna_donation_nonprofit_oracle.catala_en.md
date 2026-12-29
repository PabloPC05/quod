> Using Isd_cataluna_donation_nonprofit

# W8-CT-30 · ISD 2026 · Cataluña · Donaciones · entidades sin ánimo de lucro · Oracle

El documento bilateral se otorga dentro de un mes. La aplicación del dinero recibido por el donatario se cuenta desde ese documento. La prórroga justificada añade seis meses. La reversión pactada requiere prueba.

```catala

#[test]
declaration scope Test_W8CT30_gift_amount_0_below_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_gift_amount_0_below_Oracle:
  definition result.gift_amount equals -$0.01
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_gift_amount_0_at_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_gift_amount_0_at_Oracle:
  definition result.gift_amount equals $0.00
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_gift_amount_0_above_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_gift_amount_0_above_Oracle:
  definition result.gift_amount equals $0.01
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.01)
  assertion (result.nonprofit_reduction_exact = 0.0095)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_registration_years_zero_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_registration_years_zero_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 0
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_registration_years_below_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_registration_years_below_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 1
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_registration_years_at_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_registration_years_at_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_registration_years_above_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_registration_years_above_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 3
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_general_interest_entity_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_general_interest_entity_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals false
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_excluded_entity_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_excluded_entity_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals true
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_real_estate_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_real_estate_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals true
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_operating_since_creation_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_operating_since_creation_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals false
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_accounts_current_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_accounts_current_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals false
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals true
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_mandatory_contents_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_mandatory_contents_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals false
  definition result.money_gift equals true
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals true
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_recipient_transfer_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_recipient_transfer_fails_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.recipient_transfer equals false
  definition result.purpose_met equals true
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_purpose_met_fails_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_purpose_met_fails_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.purpose_met equals false
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_direct_to_creditor_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_direct_to_creditor_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.direct_creditor_transfer equals true
  definition result.recipient_transfer equals false
  definition result.purpose_met equals true
  definition result.application_date equals Absent
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_movable_asset_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_movable_asset_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.general_interest_entity equals true
  definition result.excluded_entity equals false
  definition result.real_estate equals false
  definition result.registration_years equals 2
  definition result.operating_since_creation equals true
  definition result.accounts_current equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.document_date equals |2026-02-28|
  definition result.mandatory_contents equals true
  definition result.money_gift equals false
  definition result.direct_creditor_transfer equals false
  definition result.recipient_transfer equals false
  definition result.purpose_met equals true
  definition result.application_date equals Absent
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_same_day_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_same_day_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-01-31|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_document_at_deadline_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_document_at_deadline_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-07-01|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_document_day_before_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_document_day_before_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-07-01|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_document_day_after_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_document_day_after_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-07-01|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_apply_day_before_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_apply_day_before_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-08-27|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_apply_day_after_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_apply_day_after_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-08-29|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_extension_before_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_extension_before_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2027-02-27|
  definition result.extension_justified equals true
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_extension_at_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_extension_at_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2027-02-28|
  definition result.extension_justified equals true
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_extension_after_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_extension_after_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2027-03-01|
  definition result.extension_justified equals true
  definition result.return_clause equals false
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $0.00)
  assertion (result.nonprofit_reduction_exact = 0.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_agreed_and_proven_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_agreed_and_proven_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals true
  definition result.proven_return equals $150.00
  assertion (result.rectification_available = true)

#[test]
declaration scope Test_W8CT30_unproven_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_unproven_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals true
  definition result.proven_return equals $0.00
  assertion (result.nonprofit_reduction = $950.00)
  assertion (result.nonprofit_reduction_exact = 950.0)
  assertion (result.rectification_available = false)

#[test]
declaration scope Test_W8CT30_no_clause_Oracle:
  result scope Isd_cataluna_donation_nonprofit.CataloniaIsdDonationNonprofit

scope Test_W8CT30_no_clause_Oracle:
  definition result.gift_amount equals $1,000.00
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
  definition result.application_date equals Present content |2026-08-28|
  definition result.extension_justified equals false
  definition result.return_clause equals false
  definition result.proven_return equals $150.00
  assertion (result.rectification_available = false)
```
