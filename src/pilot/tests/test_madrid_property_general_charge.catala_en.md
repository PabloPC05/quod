> Using Madrid_property_general_charge

# Pruebas de CCAA_MADRID:2026:art-28 y su composición

```catala
#[test]
declaration scope Test_MadridPropertyGeneralCharge_1:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_1:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_2:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_2:
  definition result.property_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_3:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_3:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_4:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_4:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals true
  definition result.habitual_home equals true
  definition result.previous_home_owned equals true
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_5:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_5:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals true
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_6:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_6:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals true
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_7:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_7:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_8:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_8:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals false
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_9:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_9:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_10:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_10:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_11:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_11:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals false
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_12:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_12:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_13:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_13:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_14:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_14:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Absent
  assertion result.general_charge = Absent

#[test]
declaration scope Test_MadridPropertyGeneralCharge_15:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_15:
  definition result.property_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals true
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Absent
  assertion result.general_charge = Absent

#[test]
declaration scope Test_MadridPropertyGeneralCharge_16:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_16:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals true
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Absent
  assertion result.general_charge = Absent

#[test]
declaration scope Test_MadridPropertyGeneralCharge_17:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_17:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals true
  definition result.habitual_home equals true
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Absent
  assertion result.general_charge = Absent

#[test]
declaration scope Test_MadridPropertyGeneralCharge_18:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_18:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals true
  definition result.habitual_home equals true
  definition result.previous_home_owned equals true
  definition result.sold_within_two_years equals true
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Absent
  assertion result.general_charge = Absent

#[test]
declaration scope Test_MadridPropertyGeneralCharge_19:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_19:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals true
  definition result.habitual_home equals true
  definition result.previous_home_owned equals true
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals true
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Absent
  assertion result.general_charge = Absent

#[test]
declaration scope Test_MadridPropertyGeneralCharge_20:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_20:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Absent
  assertion result.general_charge = Absent

#[test]
declaration scope Test_MadridPropertyGeneralCharge_21:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_21:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $0.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $0.00
```

## Fronteras independientes de cada excepción

```catala
#[test]
declaration scope Test_MadridPropertyGeneralCharge_22:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_22:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals true
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_23:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_23:
  definition result.property_transfer equals true
  definition result.right_creation equals false
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals true
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_24:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_24:
  definition result.property_transfer equals false
  definition result.right_creation equals true
  definition result.right_assignment equals false
  definition result.security_right equals false
  definition result.documented_large_family equals true
  definition result.habitual_home equals true
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals false
  definition result.eligible_company equals false
  definition result.resale_inventory equals false
  definition result.principal_real_estate_activity equals false
  definition result.public_resale_document equals false
  definition result.resale_taxable equals false
  definition result.all_resold_within_three_years equals false
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00

#[test]
declaration scope Test_MadridPropertyGeneralCharge_25:
  output result scope Madrid_property_general_charge.MadridPropertyGeneralCharge

scope Test_MadridPropertyGeneralCharge_25:
  definition result.property_transfer equals false
  definition result.right_creation equals false
  definition result.right_assignment equals true
  definition result.security_right equals false
  definition result.documented_large_family equals false
  definition result.habitual_home equals false
  definition result.previous_home_owned equals false
  definition result.sold_within_two_years equals false
  definition result.adjoining_union equals false
  definition result.housing_and_annexes equals true
  definition result.eligible_company equals true
  definition result.resale_inventory equals true
  definition result.principal_real_estate_activity equals true
  definition result.public_resale_document equals true
  definition result.resale_taxable equals true
  definition result.all_resold_within_three_years equals true
  definition result.judicial_auction equals false
  definition result.excluded_securities equals false
  definition result.taxable_base equals $10,000.00
  assertion result.general_rate = Present content 0.06
  assertion result.general_charge = Present content $600.00
```
