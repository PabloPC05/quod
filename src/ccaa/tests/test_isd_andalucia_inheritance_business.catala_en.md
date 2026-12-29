> Using Isd_andalucia_inheritance_business
> Using Isd_state_tariff_and_tax

# W8-AN-03 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_ValueAt:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_ValueAt:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $0.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_ValueAbove:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_ValueAbove:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $0.01
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.01

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_GroupI:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_GroupI:
  definition result.relationship_group equals GroupI
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_GroupII:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_GroupII:
  definition result.relationship_group equals GroupII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_GroupIII:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_GroupIII:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_GroupIV:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_GroupIV:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Retention0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Retention0:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 0 >= 3
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Retention2:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Retention2:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 2 >= 3
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Retention3:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Retention3:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 3 >= 3
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Retention4:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Retention4:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 4 >= 3
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Service0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Service0:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 0
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Service4:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Service4:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 4
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Service5:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Service5:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Service6:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Service6:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 6
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Management0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Management0:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Management2:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Management2:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 2
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Management3:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Management3:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Management4:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Management4:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Lapsed:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Lapsed:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals false
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Unproven:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Unproven:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals false
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_ValueAt:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_ValueAt:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_ValueAbove:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_ValueAbove:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $0.01
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.01

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_GroupI:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_GroupI:
  definition result.relationship_group equals GroupI
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_GroupII:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_GroupII:
  definition result.relationship_group equals GroupII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_GroupIII:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_GroupIII:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_GroupIV:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_GroupIV:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Retention0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Retention0:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 0 >= 3
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Retention2:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Retention2:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 2 >= 3
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Retention3:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Retention3:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 3 >= 3
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Retention4:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Retention4:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals 4 >= 3
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Service0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Service0:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 0
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Service4:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Service4:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 4
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Service5:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Service5:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Service6:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Service6:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 6
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Management0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Management0:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Management2:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Management2:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 2
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Management3:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Management3:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Management4:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Management4:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Lapsed:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Lapsed:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals false
  definition result.service_years equals 5
  definition result.management_duties_proven equals true
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Unproven:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Unproven:
  definition result.relationship_group equals GroupIV
  definition result.current_service_contract equals true
  definition result.service_years equals 5
  definition result.management_duties_proven equals false
  definition result.management_years equals 3
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Inactive:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Inactive:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals false
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals true
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_RetiredWithoutSubstitute:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_RetiredWithoutSubstitute:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals true
  definition result.qualifying_relative_active_and_paid equals false
  assertion result.family_business_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceBusiness_Substitute:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Coder_InheritanceBusiness_Substitute:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals false
  definition result.retired_or_incapacitated equals true
  definition result.qualifying_relative_active_and_paid equals true
  assertion result.family_business_reduction = $99.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_IndividualZero:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_IndividualZero:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0%
  definition result.family_share equals 0%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_IndividualBelow:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_IndividualBelow:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 4.99%
  definition result.family_share equals 4.99%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_IndividualAt:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_IndividualAt:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_IndividualAbove:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_IndividualAbove:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5.01%
  definition result.family_share equals 5.01%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_FamilyZero:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_FamilyZero:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0%
  definition result.family_share equals 0%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_FamilyBelow:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_FamilyBelow:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0%
  definition result.family_share equals 19.99%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_FamilyAt:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_FamilyAt:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0%
  definition result.family_share equals 20%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_FamilyAbove:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_FamilyAbove:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0%
  definition result.family_share equals 20.01%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree0:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 4%
  definition result.family_share equals if 0 <= 6 then 20% else 4%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree5:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree5:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 4%
  definition result.family_share equals if 5 <= 6 then 20% else 4%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree6:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree6:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 4%
  definition result.family_share equals if 6 <= 6 then 20% else 4%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree7:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_RelativeDegree7:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 4%
  definition result.family_share equals if 7 <= 6 then 20% else 4%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_ProfitYear0:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_ProfitYear0:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 0 <= 10 then $10 else $0
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_ProfitYear9:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_ProfitYear9:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 9 <= 10 then $10 else $0
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_ProfitYear10:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_ProfitYear10:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 10 <= 10 then $10 else $0
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_ProfitYear11:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_ProfitYear11:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 11 <= 10 then $10 else $0
  assertion result.share_reduction = $59.40

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeZero:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeZero:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 0% >= 90% then $10 else $0
  assertion result.share_reduction = $59.40

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeBelow:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeBelow:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 89.99% >= 90% then $10 else $0
  assertion result.share_reduction = $59.40

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeAt:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeAt:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 90% >= 90% then $10 else $0
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeAbove:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_EconomicIncomeAbove:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals if 90.01% >= 90% then $10 else $0
  assertion result.share_reduction = $69.30

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Unpaid:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Unpaid:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals false
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_Passive:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_Passive:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals false
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_SingleRounding:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_SingleRounding:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $0.99
  definition result.necessary_assets equals $50.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $0.00
  assertion result.share_reduction = $0.49

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_NoShares:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_NoShares:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $0.00
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $0.00
  assertion result.share_reduction = $0.00

#[test]
declaration scope Test_W8AN03_Coder_InheritanceShares_FullEquity:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Coder_InheritanceShares_FullEquity:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $70.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
  assertion result.share_reduction = $99.00
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN03_Coder_InheritanceBusiness_ValueBelow:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Reject_W8AN03_Coder_InheritanceBusiness_ValueBelow:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals -$0.01
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false

declaration scope Reject_W8AN03_Coder_InheritanceBusiness_NegativeSeniority:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Reject_W8AN03_Coder_InheritanceBusiness_NegativeSeniority:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals -1
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.net_business_value equals $100.00
  definition result.transferor_active_and_paid equals true
  definition result.retired_or_incapacitated equals false
  definition result.qualifying_relative_active_and_paid equals false

declaration scope Reject_W8AN03_Coder_InheritanceShares_ValueBelow:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Reject_W8AN03_Coder_InheritanceShares_ValueBelow:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals -$0.01
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00

declaration scope Reject_W8AN03_Coder_InheritanceShares_NegativeSeniority:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Reject_W8AN03_Coder_InheritanceShares_NegativeSeniority:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals -1
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00

declaration scope Reject_W8AN03_Coder_InheritanceShares_ZeroEquity:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Reject_W8AN03_Coder_InheritanceShares_ZeroEquity:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00

declaration scope Reject_W8AN03_Coder_InheritanceShares_ExcessFraction:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Reject_W8AN03_Coder_InheritanceShares_ExcessFraction:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $69.99
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00

declaration scope Reject_W8AN03_Coder_InheritanceShares_NegativeFraction:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Reject_W8AN03_Coder_InheritanceShares_NegativeFraction:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $80.01
  definition result.net_equity equals $100.00
  definition result.individual_share equals 5%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00

declaration scope Reject_W8AN03_Coder_InheritanceShares_OutsideDomain:
  output result scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Reject_W8AN03_Coder_InheritanceShares_OutsideDomain:
  definition result.relationship_group equals GroupIII
  definition result.current_service_contract equals false
  definition result.service_years equals 0
  definition result.management_duties_proven equals false
  definition result.management_years equals 0
  definition result.retention_met equals true
  definition result.share_value equals $100.00
  definition result.necessary_assets equals $70.00
  definition result.activity_debts equals $10.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 100.01%
  definition result.family_share equals 5%
  definition result.paid_family_management equals true
  definition result.non_passive_entity equals true
  definition result.qualifying_financial_assets equals $10.00
```
