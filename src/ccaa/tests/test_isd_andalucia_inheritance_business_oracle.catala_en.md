> Using Isd_andalucia_inheritance_business
> Using Isd_state_tariff_and_tax

# W8-AN-03 · Oracle · Sucesiones · empresa y participaciones

Ley 5/2021, arts. 30 y 31 y ADR 083 §§2–3. Para la vía familiar se aporta el
grupo del adquirente. En la vía laboral se acredita la situación del
adquirente del grupo IV. Los derechos y bienes comunes entran por su valor individual.

La actividad familiar acreditada sustituye al titular jubilado o incapacitado.
En el último neto, una deuda de un céntimo reduce 1,01 € a 1,00 €.

```catala
#[test]
declaration scope Test_W8AN03_Activity_Oracle:
  zero scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  cent scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  common_assets scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  bare_ownership scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  inactive scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  replacement scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  no_replacement scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  relative_only scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  rate_below scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  rate_at scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  rate_above scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  net_of_debt scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_Activity_Oracle:
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition zero.current_service_contract equals false
  definition zero.service_years equals 0
  definition zero.management_duties_proven equals false
  definition zero.management_years equals 0
  definition zero.retention_met equals true
  definition zero.net_business_value equals $0.00
  definition zero.transferor_active_and_paid equals true
  definition zero.retired_or_incapacitated equals false
  definition zero.qualifying_relative_active_and_paid equals false
  assertion zero.family_business_reduction = $0.00

  definition cent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cent.current_service_contract equals false
  definition cent.service_years equals 0
  definition cent.management_duties_proven equals false
  definition cent.management_years equals 0
  definition cent.retention_met equals true
  definition cent.net_business_value equals $0.01
  definition cent.transferor_active_and_paid equals true
  definition cent.retired_or_incapacitated equals false
  definition cent.qualifying_relative_active_and_paid equals false
  assertion cent.family_business_reduction = $0.01

  definition common_assets.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition common_assets.current_service_contract equals false
  definition common_assets.service_years equals 0
  definition common_assets.management_duties_proven equals false
  definition common_assets.management_years equals 0
  definition common_assets.retention_met equals true
  definition common_assets.net_business_value equals $10,000.00
  definition common_assets.transferor_active_and_paid equals true
  definition common_assets.retired_or_incapacitated equals false
  definition common_assets.qualifying_relative_active_and_paid equals false
  assertion common_assets.family_business_reduction = $9,900.00

  definition bare_ownership.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition bare_ownership.current_service_contract equals false
  definition bare_ownership.service_years equals 0
  definition bare_ownership.management_duties_proven equals false
  definition bare_ownership.management_years equals 0
  definition bare_ownership.retention_met equals true
  definition bare_ownership.net_business_value equals $10,000.00
  definition bare_ownership.transferor_active_and_paid equals true
  definition bare_ownership.retired_or_incapacitated equals false
  definition bare_ownership.qualifying_relative_active_and_paid equals false
  assertion bare_ownership.family_business_reduction = $9,900.00

  definition inactive.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition inactive.current_service_contract equals false
  definition inactive.service_years equals 0
  definition inactive.management_duties_proven equals false
  definition inactive.management_years equals 0
  definition inactive.retention_met equals true
  definition inactive.net_business_value equals $10,000.00
  definition inactive.transferor_active_and_paid equals false
  definition inactive.retired_or_incapacitated equals false
  definition inactive.qualifying_relative_active_and_paid equals false
  assertion inactive.family_business_reduction = $0.00

  definition replacement.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition replacement.current_service_contract equals false
  definition replacement.service_years equals 0
  definition replacement.management_duties_proven equals false
  definition replacement.management_years equals 0
  definition replacement.retention_met equals true
  definition replacement.net_business_value equals $10,000.00
  definition replacement.transferor_active_and_paid equals false
  definition replacement.retired_or_incapacitated equals true
  definition replacement.qualifying_relative_active_and_paid equals true
  assertion replacement.family_business_reduction = $9,900.00

  definition no_replacement.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition no_replacement.current_service_contract equals false
  definition no_replacement.service_years equals 0
  definition no_replacement.management_duties_proven equals false
  definition no_replacement.management_years equals 0
  definition no_replacement.retention_met equals true
  definition no_replacement.net_business_value equals $10,000.00
  definition no_replacement.transferor_active_and_paid equals false
  definition no_replacement.retired_or_incapacitated equals true
  definition no_replacement.qualifying_relative_active_and_paid equals false
  assertion no_replacement.family_business_reduction = $0.00

  definition relative_only.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition relative_only.current_service_contract equals false
  definition relative_only.service_years equals 0
  definition relative_only.management_duties_proven equals false
  definition relative_only.management_years equals 0
  definition relative_only.retention_met equals true
  definition relative_only.net_business_value equals $10,000.00
  definition relative_only.transferor_active_and_paid equals false
  definition relative_only.retired_or_incapacitated equals false
  definition relative_only.qualifying_relative_active_and_paid equals true
  assertion relative_only.family_business_reduction = $0.00

  definition rate_below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition rate_below.current_service_contract equals false
  definition rate_below.service_years equals 0
  definition rate_below.management_duties_proven equals false
  definition rate_below.management_years equals 0
  definition rate_below.retention_met equals true
  definition rate_below.net_business_value equals $99.99
  definition rate_below.transferor_active_and_paid equals true
  definition rate_below.retired_or_incapacitated equals false
  definition rate_below.qualifying_relative_active_and_paid equals false
  assertion rate_below.family_business_reduction = $98.99

  definition rate_at.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition rate_at.current_service_contract equals false
  definition rate_at.service_years equals 0
  definition rate_at.management_duties_proven equals false
  definition rate_at.management_years equals 0
  definition rate_at.retention_met equals true
  definition rate_at.net_business_value equals $100.00
  definition rate_at.transferor_active_and_paid equals true
  definition rate_at.retired_or_incapacitated equals false
  definition rate_at.qualifying_relative_active_and_paid equals false
  assertion rate_at.family_business_reduction = $99.00

  definition rate_above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition rate_above.current_service_contract equals false
  definition rate_above.service_years equals 0
  definition rate_above.management_duties_proven equals false
  definition rate_above.management_years equals 0
  definition rate_above.retention_met equals true
  definition rate_above.net_business_value equals $100.01
  definition rate_above.transferor_active_and_paid equals true
  definition rate_above.retired_or_incapacitated equals false
  definition rate_above.qualifying_relative_active_and_paid equals false
  assertion rate_above.family_business_reduction = $99.01

  definition net_of_debt.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition net_of_debt.current_service_contract equals false
  definition net_of_debt.service_years equals 0
  definition net_of_debt.management_duties_proven equals false
  definition net_of_debt.management_years equals 0
  definition net_of_debt.retention_met equals true
  definition net_of_debt.net_business_value equals ($1.01 + (-$0.01))
  definition net_of_debt.transferor_active_and_paid equals true
  definition net_of_debt.retired_or_incapacitated equals false
  definition net_of_debt.qualifying_relative_active_and_paid equals false
  assertion net_of_debt.family_business_reduction = $0.99
```

Grupo IV con contrato vigente y gestión continuada. Se varía un requisito cada vez.

```catala
#[test]
declaration scope Test_W8AN03_BusinessEmployment_Oracle:
  no_contract scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  no_duties scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  new_hire scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  service_4 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  both_minima scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  service_6 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  management_2 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  management_4 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_BusinessEmployment_Oracle:
  definition no_contract.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition no_contract.current_service_contract equals false
  definition no_contract.service_years equals 5
  definition no_contract.management_duties_proven equals true
  definition no_contract.management_years equals 3
  definition no_contract.retention_met equals true
  definition no_contract.net_business_value equals $10,000.00
  definition no_contract.transferor_active_and_paid equals true
  definition no_contract.retired_or_incapacitated equals false
  definition no_contract.qualifying_relative_active_and_paid equals false
  assertion no_contract.family_business_reduction = $0.00

  definition no_duties.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition no_duties.current_service_contract equals true
  definition no_duties.service_years equals 5
  definition no_duties.management_duties_proven equals false
  definition no_duties.management_years equals 0
  definition no_duties.retention_met equals true
  definition no_duties.net_business_value equals $10,000.00
  definition no_duties.transferor_active_and_paid equals true
  definition no_duties.retired_or_incapacitated equals false
  definition no_duties.qualifying_relative_active_and_paid equals false
  assertion no_duties.family_business_reduction = $0.00

  definition new_hire.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition new_hire.current_service_contract equals true
  definition new_hire.service_years equals 0
  definition new_hire.management_duties_proven equals false
  definition new_hire.management_years equals 0
  definition new_hire.retention_met equals true
  definition new_hire.net_business_value equals $10,000.00
  definition new_hire.transferor_active_and_paid equals true
  definition new_hire.retired_or_incapacitated equals false
  definition new_hire.qualifying_relative_active_and_paid equals false
  assertion new_hire.family_business_reduction = $0.00

  definition service_4.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition service_4.current_service_contract equals true
  definition service_4.service_years equals 4
  definition service_4.management_duties_proven equals true
  definition service_4.management_years equals 3
  definition service_4.retention_met equals true
  definition service_4.net_business_value equals $10,000.00
  definition service_4.transferor_active_and_paid equals true
  definition service_4.retired_or_incapacitated equals false
  definition service_4.qualifying_relative_active_and_paid equals false
  assertion service_4.family_business_reduction = $0.00

  definition both_minima.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition both_minima.current_service_contract equals true
  definition both_minima.service_years equals 5
  definition both_minima.management_duties_proven equals true
  definition both_minima.management_years equals 3
  definition both_minima.retention_met equals true
  definition both_minima.net_business_value equals $10,000.00
  definition both_minima.transferor_active_and_paid equals true
  definition both_minima.retired_or_incapacitated equals false
  definition both_minima.qualifying_relative_active_and_paid equals false
  assertion both_minima.family_business_reduction = $9,900.00

  definition service_6.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition service_6.current_service_contract equals true
  definition service_6.service_years equals 6
  definition service_6.management_duties_proven equals true
  definition service_6.management_years equals 3
  definition service_6.retention_met equals true
  definition service_6.net_business_value equals $10,000.00
  definition service_6.transferor_active_and_paid equals true
  definition service_6.retired_or_incapacitated equals false
  definition service_6.qualifying_relative_active_and_paid equals false
  assertion service_6.family_business_reduction = $9,900.00

  definition management_2.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition management_2.current_service_contract equals true
  definition management_2.service_years equals 5
  definition management_2.management_duties_proven equals true
  definition management_2.management_years equals 2
  definition management_2.retention_met equals true
  definition management_2.net_business_value equals $10,000.00
  definition management_2.transferor_active_and_paid equals true
  definition management_2.retired_or_incapacitated equals false
  definition management_2.qualifying_relative_active_and_paid equals false
  assertion management_2.family_business_reduction = $0.00

  definition management_4.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition management_4.current_service_contract equals true
  definition management_4.service_years equals 5
  definition management_4.management_duties_proven equals true
  definition management_4.management_years equals 4
  definition management_4.retention_met equals true
  definition management_4.net_business_value equals $10,000.00
  definition management_4.transferor_active_and_paid equals true
  definition management_4.retired_or_incapacitated equals false
  definition management_4.qualifying_relative_active_and_paid equals false
  assertion management_4.family_business_reduction = $9,900.00
```

Permanencia acreditada al transmitir a los cero, dos, tres o cuatro años y
dispensa por muerte anterior al vencimiento.

```catala
#[test]
declaration scope Test_W8AN03_BusinessRetention_Oracle:
  immediate_sale scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  year_2 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  year_3 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  year_4 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness
  early_death scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceBusiness

scope Test_W8AN03_BusinessRetention_Oracle:
  definition immediate_sale.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition immediate_sale.current_service_contract equals false
  definition immediate_sale.service_years equals 0
  definition immediate_sale.management_duties_proven equals false
  definition immediate_sale.management_years equals 0
  definition immediate_sale.retention_met equals false
  definition immediate_sale.net_business_value equals $10,000.00
  definition immediate_sale.transferor_active_and_paid equals true
  definition immediate_sale.retired_or_incapacitated equals false
  definition immediate_sale.qualifying_relative_active_and_paid equals false
  assertion immediate_sale.family_business_reduction = $0.00

  definition year_2.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_2.current_service_contract equals false
  definition year_2.service_years equals 0
  definition year_2.management_duties_proven equals false
  definition year_2.management_years equals 0
  definition year_2.retention_met equals false
  definition year_2.net_business_value equals $10,000.00
  definition year_2.transferor_active_and_paid equals true
  definition year_2.retired_or_incapacitated equals false
  definition year_2.qualifying_relative_active_and_paid equals false
  assertion year_2.family_business_reduction = $0.00

  definition year_3.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_3.current_service_contract equals false
  definition year_3.service_years equals 0
  definition year_3.management_duties_proven equals false
  definition year_3.management_years equals 0
  definition year_3.retention_met equals true
  definition year_3.net_business_value equals $10,000.00
  definition year_3.transferor_active_and_paid equals true
  definition year_3.retired_or_incapacitated equals false
  definition year_3.qualifying_relative_active_and_paid equals false
  assertion year_3.family_business_reduction = $9,900.00

  definition year_4.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_4.current_service_contract equals false
  definition year_4.service_years equals 0
  definition year_4.management_duties_proven equals false
  definition year_4.management_years equals 0
  definition year_4.retention_met equals true
  definition year_4.net_business_value equals $10,000.00
  definition year_4.transferor_active_and_paid equals true
  definition year_4.retired_or_incapacitated equals false
  definition year_4.qualifying_relative_active_and_paid equals false
  assertion year_4.family_business_reduction = $9,900.00

  definition early_death.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition early_death.current_service_contract equals false
  definition early_death.service_years equals 0
  definition early_death.management_duties_proven equals false
  definition early_death.management_years equals 0
  definition early_death.retention_met equals true
  definition early_death.net_business_value equals $10,000.00
  definition early_death.transferor_active_and_paid equals true
  definition early_death.retired_or_incapacitated equals false
  definition early_death.qualifying_relative_active_and_paid equals false
  assertion early_death.family_business_reduction = $9,900.00
```

Grupo IV con contrato vigente y gestión continuada. Se varía un requisito cada vez.

```catala
#[test]
declaration scope Test_W8AN03_SharesEmployment_Oracle:
  no_contract scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  no_duties scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  new_hire scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  service_4 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  both_minima scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  service_6 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  management_2 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  management_4 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_SharesEmployment_Oracle:
  definition no_contract.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition no_contract.current_service_contract equals false
  definition no_contract.service_years equals 5
  definition no_contract.management_duties_proven equals true
  definition no_contract.management_years equals 3
  definition no_contract.retention_met equals true
  definition no_contract.share_value equals $10,000.00
  definition no_contract.necessary_assets equals $600.00
  definition no_contract.activity_debts equals $100.00
  definition no_contract.net_equity equals $1,000.00
  definition no_contract.individual_share equals 0.05
  definition no_contract.family_share equals 0.10
  definition no_contract.paid_family_management equals true
  definition no_contract.non_passive_entity equals true
  definition no_contract.qualifying_financial_assets equals $50.00
  assertion no_contract.share_reduction = $0.00

  definition no_duties.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition no_duties.current_service_contract equals true
  definition no_duties.service_years equals 5
  definition no_duties.management_duties_proven equals false
  definition no_duties.management_years equals 0
  definition no_duties.retention_met equals true
  definition no_duties.share_value equals $10,000.00
  definition no_duties.necessary_assets equals $600.00
  definition no_duties.activity_debts equals $100.00
  definition no_duties.net_equity equals $1,000.00
  definition no_duties.individual_share equals 0.05
  definition no_duties.family_share equals 0.10
  definition no_duties.paid_family_management equals true
  definition no_duties.non_passive_entity equals true
  definition no_duties.qualifying_financial_assets equals $50.00
  assertion no_duties.share_reduction = $0.00

  definition new_hire.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition new_hire.current_service_contract equals true
  definition new_hire.service_years equals 0
  definition new_hire.management_duties_proven equals false
  definition new_hire.management_years equals 0
  definition new_hire.retention_met equals true
  definition new_hire.share_value equals $10,000.00
  definition new_hire.necessary_assets equals $600.00
  definition new_hire.activity_debts equals $100.00
  definition new_hire.net_equity equals $1,000.00
  definition new_hire.individual_share equals 0.05
  definition new_hire.family_share equals 0.10
  definition new_hire.paid_family_management equals true
  definition new_hire.non_passive_entity equals true
  definition new_hire.qualifying_financial_assets equals $50.00
  assertion new_hire.share_reduction = $0.00

  definition service_4.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition service_4.current_service_contract equals true
  definition service_4.service_years equals 4
  definition service_4.management_duties_proven equals true
  definition service_4.management_years equals 3
  definition service_4.retention_met equals true
  definition service_4.share_value equals $10,000.00
  definition service_4.necessary_assets equals $600.00
  definition service_4.activity_debts equals $100.00
  definition service_4.net_equity equals $1,000.00
  definition service_4.individual_share equals 0.05
  definition service_4.family_share equals 0.10
  definition service_4.paid_family_management equals true
  definition service_4.non_passive_entity equals true
  definition service_4.qualifying_financial_assets equals $50.00
  assertion service_4.share_reduction = $0.00

  definition both_minima.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition both_minima.current_service_contract equals true
  definition both_minima.service_years equals 5
  definition both_minima.management_duties_proven equals true
  definition both_minima.management_years equals 3
  definition both_minima.retention_met equals true
  definition both_minima.share_value equals $10,000.00
  definition both_minima.necessary_assets equals $600.00
  definition both_minima.activity_debts equals $100.00
  definition both_minima.net_equity equals $1,000.00
  definition both_minima.individual_share equals 0.05
  definition both_minima.family_share equals 0.10
  definition both_minima.paid_family_management equals true
  definition both_minima.non_passive_entity equals true
  definition both_minima.qualifying_financial_assets equals $50.00
  assertion both_minima.share_reduction = $5,445.00

  definition service_6.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition service_6.current_service_contract equals true
  definition service_6.service_years equals 6
  definition service_6.management_duties_proven equals true
  definition service_6.management_years equals 3
  definition service_6.retention_met equals true
  definition service_6.share_value equals $10,000.00
  definition service_6.necessary_assets equals $600.00
  definition service_6.activity_debts equals $100.00
  definition service_6.net_equity equals $1,000.00
  definition service_6.individual_share equals 0.05
  definition service_6.family_share equals 0.10
  definition service_6.paid_family_management equals true
  definition service_6.non_passive_entity equals true
  definition service_6.qualifying_financial_assets equals $50.00
  assertion service_6.share_reduction = $5,445.00

  definition management_2.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition management_2.current_service_contract equals true
  definition management_2.service_years equals 5
  definition management_2.management_duties_proven equals true
  definition management_2.management_years equals 2
  definition management_2.retention_met equals true
  definition management_2.share_value equals $10,000.00
  definition management_2.necessary_assets equals $600.00
  definition management_2.activity_debts equals $100.00
  definition management_2.net_equity equals $1,000.00
  definition management_2.individual_share equals 0.05
  definition management_2.family_share equals 0.10
  definition management_2.paid_family_management equals true
  definition management_2.non_passive_entity equals true
  definition management_2.qualifying_financial_assets equals $50.00
  assertion management_2.share_reduction = $0.00

  definition management_4.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition management_4.current_service_contract equals true
  definition management_4.service_years equals 5
  definition management_4.management_duties_proven equals true
  definition management_4.management_years equals 4
  definition management_4.retention_met equals true
  definition management_4.share_value equals $10,000.00
  definition management_4.necessary_assets equals $600.00
  definition management_4.activity_debts equals $100.00
  definition management_4.net_equity equals $1,000.00
  definition management_4.individual_share equals 0.05
  definition management_4.family_share equals 0.10
  definition management_4.paid_family_management equals true
  definition management_4.non_passive_entity equals true
  definition management_4.qualifying_financial_assets equals $50.00
  assertion management_4.share_reduction = $5,445.00
```

Permanencia acreditada al transmitir a los cero, dos, tres o cuatro años y
dispensa por muerte anterior al vencimiento.

```catala
#[test]
declaration scope Test_W8AN03_SharesRetention_Oracle:
  immediate_sale scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  year_2 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  year_3 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  year_4 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  early_death scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_SharesRetention_Oracle:
  definition immediate_sale.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition immediate_sale.current_service_contract equals false
  definition immediate_sale.service_years equals 0
  definition immediate_sale.management_duties_proven equals false
  definition immediate_sale.management_years equals 0
  definition immediate_sale.retention_met equals false
  definition immediate_sale.share_value equals $10,000.00
  definition immediate_sale.necessary_assets equals $600.00
  definition immediate_sale.activity_debts equals $100.00
  definition immediate_sale.net_equity equals $1,000.00
  definition immediate_sale.individual_share equals 0.05
  definition immediate_sale.family_share equals 0.10
  definition immediate_sale.paid_family_management equals true
  definition immediate_sale.non_passive_entity equals true
  definition immediate_sale.qualifying_financial_assets equals $50.00
  assertion immediate_sale.share_reduction = $0.00

  definition year_2.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_2.current_service_contract equals false
  definition year_2.service_years equals 0
  definition year_2.management_duties_proven equals false
  definition year_2.management_years equals 0
  definition year_2.retention_met equals false
  definition year_2.share_value equals $10,000.00
  definition year_2.necessary_assets equals $600.00
  definition year_2.activity_debts equals $100.00
  definition year_2.net_equity equals $1,000.00
  definition year_2.individual_share equals 0.05
  definition year_2.family_share equals 0.10
  definition year_2.paid_family_management equals true
  definition year_2.non_passive_entity equals true
  definition year_2.qualifying_financial_assets equals $50.00
  assertion year_2.share_reduction = $0.00

  definition year_3.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_3.current_service_contract equals false
  definition year_3.service_years equals 0
  definition year_3.management_duties_proven equals false
  definition year_3.management_years equals 0
  definition year_3.retention_met equals true
  definition year_3.share_value equals $10,000.00
  definition year_3.necessary_assets equals $600.00
  definition year_3.activity_debts equals $100.00
  definition year_3.net_equity equals $1,000.00
  definition year_3.individual_share equals 0.05
  definition year_3.family_share equals 0.10
  definition year_3.paid_family_management equals true
  definition year_3.non_passive_entity equals true
  definition year_3.qualifying_financial_assets equals $50.00
  assertion year_3.share_reduction = $5,445.00

  definition year_4.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_4.current_service_contract equals false
  definition year_4.service_years equals 0
  definition year_4.management_duties_proven equals false
  definition year_4.management_years equals 0
  definition year_4.retention_met equals true
  definition year_4.share_value equals $10,000.00
  definition year_4.necessary_assets equals $600.00
  definition year_4.activity_debts equals $100.00
  definition year_4.net_equity equals $1,000.00
  definition year_4.individual_share equals 0.05
  definition year_4.family_share equals 0.10
  definition year_4.paid_family_management equals true
  definition year_4.non_passive_entity equals true
  definition year_4.qualifying_financial_assets equals $50.00
  assertion year_4.share_reduction = $5,445.00

  definition early_death.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition early_death.current_service_contract equals false
  definition early_death.service_years equals 0
  definition early_death.management_duties_proven equals false
  definition early_death.management_years equals 0
  definition early_death.retention_met equals true
  definition early_death.share_value equals $10,000.00
  definition early_death.necessary_assets equals $600.00
  definition early_death.activity_debts equals $100.00
  definition early_death.net_equity equals $1,000.00
  definition early_death.individual_share equals 0.05
  definition early_death.family_share equals 0.10
  definition early_death.paid_family_management equals true
  definition early_death.non_passive_entity equals true
  definition early_death.qualifying_financial_assets equals $50.00
  assertion early_death.share_reduction = $5,445.00
```

El 5 % individual y el 20 % conjunto son vías alternativas. La parte computable
vale 10.000 × (600 − 100 + 50) / 1.000 = 5.500 €. Su 99 % son 5.445 €.

```catala
#[test]
declaration scope Test_W8AN03_Capital_Oracle:
  none_held scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  individual_below scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  individual_at scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  individual_above scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  family_below scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  family_at scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  family_above scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  both scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_Capital_Oracle:
  definition none_held.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition none_held.current_service_contract equals false
  definition none_held.service_years equals 0
  definition none_held.management_duties_proven equals false
  definition none_held.management_years equals 0
  definition none_held.retention_met equals true
  definition none_held.share_value equals $10,000.00
  definition none_held.necessary_assets equals $600.00
  definition none_held.activity_debts equals $100.00
  definition none_held.net_equity equals $1,000.00
  definition none_held.individual_share equals 0.0
  definition none_held.family_share equals 0.0
  definition none_held.paid_family_management equals true
  definition none_held.non_passive_entity equals true
  definition none_held.qualifying_financial_assets equals $50.00
  assertion none_held.share_reduction = $0.00

  definition individual_below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition individual_below.current_service_contract equals false
  definition individual_below.service_years equals 0
  definition individual_below.management_duties_proven equals false
  definition individual_below.management_years equals 0
  definition individual_below.retention_met equals true
  definition individual_below.share_value equals $10,000.00
  definition individual_below.necessary_assets equals $600.00
  definition individual_below.activity_debts equals $100.00
  definition individual_below.net_equity equals $1,000.00
  definition individual_below.individual_share equals 0.0499
  definition individual_below.family_share equals 0.10
  definition individual_below.paid_family_management equals true
  definition individual_below.non_passive_entity equals true
  definition individual_below.qualifying_financial_assets equals $50.00
  assertion individual_below.share_reduction = $0.00

  definition individual_at.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition individual_at.current_service_contract equals false
  definition individual_at.service_years equals 0
  definition individual_at.management_duties_proven equals false
  definition individual_at.management_years equals 0
  definition individual_at.retention_met equals true
  definition individual_at.share_value equals $10,000.00
  definition individual_at.necessary_assets equals $600.00
  definition individual_at.activity_debts equals $100.00
  definition individual_at.net_equity equals $1,000.00
  definition individual_at.individual_share equals 0.05
  definition individual_at.family_share equals 0.10
  definition individual_at.paid_family_management equals true
  definition individual_at.non_passive_entity equals true
  definition individual_at.qualifying_financial_assets equals $50.00
  assertion individual_at.share_reduction = $5,445.00

  definition individual_above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition individual_above.current_service_contract equals false
  definition individual_above.service_years equals 0
  definition individual_above.management_duties_proven equals false
  definition individual_above.management_years equals 0
  definition individual_above.retention_met equals true
  definition individual_above.share_value equals $10,000.00
  definition individual_above.necessary_assets equals $600.00
  definition individual_above.activity_debts equals $100.00
  definition individual_above.net_equity equals $1,000.00
  definition individual_above.individual_share equals 0.0501
  definition individual_above.family_share equals 0.10
  definition individual_above.paid_family_management equals true
  definition individual_above.non_passive_entity equals true
  definition individual_above.qualifying_financial_assets equals $50.00
  assertion individual_above.share_reduction = $5,445.00

  definition family_below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition family_below.current_service_contract equals false
  definition family_below.service_years equals 0
  definition family_below.management_duties_proven equals false
  definition family_below.management_years equals 0
  definition family_below.retention_met equals true
  definition family_below.share_value equals $10,000.00
  definition family_below.necessary_assets equals $600.00
  definition family_below.activity_debts equals $100.00
  definition family_below.net_equity equals $1,000.00
  definition family_below.individual_share equals 0.04
  definition family_below.family_share equals 0.1999
  definition family_below.paid_family_management equals true
  definition family_below.non_passive_entity equals true
  definition family_below.qualifying_financial_assets equals $50.00
  assertion family_below.share_reduction = $0.00

  definition family_at.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition family_at.current_service_contract equals false
  definition family_at.service_years equals 0
  definition family_at.management_duties_proven equals false
  definition family_at.management_years equals 0
  definition family_at.retention_met equals true
  definition family_at.share_value equals $10,000.00
  definition family_at.necessary_assets equals $600.00
  definition family_at.activity_debts equals $100.00
  definition family_at.net_equity equals $1,000.00
  definition family_at.individual_share equals 0.04
  definition family_at.family_share equals 0.20
  definition family_at.paid_family_management equals true
  definition family_at.non_passive_entity equals true
  definition family_at.qualifying_financial_assets equals $50.00
  assertion family_at.share_reduction = $5,445.00

  definition family_above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition family_above.current_service_contract equals false
  definition family_above.service_years equals 0
  definition family_above.management_duties_proven equals false
  definition family_above.management_years equals 0
  definition family_above.retention_met equals true
  definition family_above.share_value equals $10,000.00
  definition family_above.necessary_assets equals $600.00
  definition family_above.activity_debts equals $100.00
  definition family_above.net_equity equals $1,000.00
  definition family_above.individual_share equals 0.04
  definition family_above.family_share equals 0.2001
  definition family_above.paid_family_management equals true
  definition family_above.non_passive_entity equals true
  definition family_above.qualifying_financial_assets equals $50.00
  assertion family_above.share_reduction = $5,445.00

  definition both.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition both.current_service_contract equals false
  definition both.service_years equals 0
  definition both.management_duties_proven equals false
  definition both.management_years equals 0
  definition both.retention_met equals true
  definition both.share_value equals $10,000.00
  definition both.necessary_assets equals $600.00
  definition both.activity_debts equals $100.00
  definition both.net_equity equals $1,000.00
  definition both.individual_share equals 0.05
  definition both.family_share equals 0.20
  definition both.paid_family_management equals true
  definition both.non_passive_entity equals true
  definition both.qualifying_financial_assets equals $50.00
  assertion both.share_reduction = $5,445.00
```

El expediente incorpora al 4 % del titular un 16 % colateral en quinto y sexto
grado. En séptimo lo excluye de la fracción conjunta.

```catala
#[test]
declaration scope Test_W8AN03_FamilyPerimeter_Oracle:
  degree_5 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  degree_6 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  degree_7 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_FamilyPerimeter_Oracle:
  definition degree_5.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition degree_5.current_service_contract equals false
  definition degree_5.service_years equals 0
  definition degree_5.management_duties_proven equals false
  definition degree_5.management_years equals 0
  definition degree_5.retention_met equals true
  definition degree_5.share_value equals $10,000.00
  definition degree_5.necessary_assets equals $600.00
  definition degree_5.activity_debts equals $100.00
  definition degree_5.net_equity equals $1,000.00
  definition degree_5.individual_share equals 0.04
  definition degree_5.family_share equals 0.20
  definition degree_5.paid_family_management equals true
  definition degree_5.non_passive_entity equals true
  definition degree_5.qualifying_financial_assets equals $50.00
  assertion degree_5.share_reduction = $5,445.00

  definition degree_6.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition degree_6.current_service_contract equals false
  definition degree_6.service_years equals 0
  definition degree_6.management_duties_proven equals false
  definition degree_6.management_years equals 0
  definition degree_6.retention_met equals true
  definition degree_6.share_value equals $10,000.00
  definition degree_6.necessary_assets equals $600.00
  definition degree_6.activity_debts equals $100.00
  definition degree_6.net_equity equals $1,000.00
  definition degree_6.individual_share equals 0.04
  definition degree_6.family_share equals 0.20
  definition degree_6.paid_family_management equals true
  definition degree_6.non_passive_entity equals true
  definition degree_6.qualifying_financial_assets equals $50.00
  assertion degree_6.share_reduction = $5,445.00

  definition degree_7.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition degree_7.current_service_contract equals false
  definition degree_7.service_years equals 0
  definition degree_7.management_duties_proven equals false
  definition degree_7.management_years equals 0
  definition degree_7.retention_met equals true
  definition degree_7.share_value equals $10,000.00
  definition degree_7.necessary_assets equals $600.00
  definition degree_7.activity_debts equals $100.00
  definition degree_7.net_equity equals $1,000.00
  definition degree_7.individual_share equals 0.04
  definition degree_7.family_share equals 0.04
  definition degree_7.paid_family_management equals true
  definition degree_7.non_passive_entity equals true
  definition degree_7.qualifying_financial_assets equals $50.00
  assertion degree_7.share_reduction = $0.00
```

El expediente aporta 50 € de tesorería admisible o cero. Se consideran el ejercicio
actual y los anteriores 9, 10 y 11, y dividendos con ingresos económicos del 0 %,
89,99 %, 90 % y 90,01 %. Sin tesorería, la mitad de 10.000 € da 4.950 € al 99 %.

```catala
#[test]
declaration scope Test_W8AN03_FinancialAssets_Oracle:
  current_year scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  year_9 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  year_10 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  year_11 scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  no_revenue scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  revenue_below scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  revenue_at scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  revenue_above scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_FinancialAssets_Oracle:
  definition current_year.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition current_year.current_service_contract equals false
  definition current_year.service_years equals 0
  definition current_year.management_duties_proven equals false
  definition current_year.management_years equals 0
  definition current_year.retention_met equals true
  definition current_year.share_value equals $10,000.00
  definition current_year.necessary_assets equals $600.00
  definition current_year.activity_debts equals $100.00
  definition current_year.net_equity equals $1,000.00
  definition current_year.individual_share equals 0.05
  definition current_year.family_share equals 0.10
  definition current_year.paid_family_management equals true
  definition current_year.non_passive_entity equals true
  definition current_year.qualifying_financial_assets equals $50.00
  assertion current_year.share_reduction = $5,445.00

  definition year_9.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_9.current_service_contract equals false
  definition year_9.service_years equals 0
  definition year_9.management_duties_proven equals false
  definition year_9.management_years equals 0
  definition year_9.retention_met equals true
  definition year_9.share_value equals $10,000.00
  definition year_9.necessary_assets equals $600.00
  definition year_9.activity_debts equals $100.00
  definition year_9.net_equity equals $1,000.00
  definition year_9.individual_share equals 0.05
  definition year_9.family_share equals 0.10
  definition year_9.paid_family_management equals true
  definition year_9.non_passive_entity equals true
  definition year_9.qualifying_financial_assets equals $50.00
  assertion year_9.share_reduction = $5,445.00

  definition year_10.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_10.current_service_contract equals false
  definition year_10.service_years equals 0
  definition year_10.management_duties_proven equals false
  definition year_10.management_years equals 0
  definition year_10.retention_met equals true
  definition year_10.share_value equals $10,000.00
  definition year_10.necessary_assets equals $600.00
  definition year_10.activity_debts equals $100.00
  definition year_10.net_equity equals $1,000.00
  definition year_10.individual_share equals 0.05
  definition year_10.family_share equals 0.10
  definition year_10.paid_family_management equals true
  definition year_10.non_passive_entity equals true
  definition year_10.qualifying_financial_assets equals $50.00
  assertion year_10.share_reduction = $5,445.00

  definition year_11.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition year_11.current_service_contract equals false
  definition year_11.service_years equals 0
  definition year_11.management_duties_proven equals false
  definition year_11.management_years equals 0
  definition year_11.retention_met equals true
  definition year_11.share_value equals $10,000.00
  definition year_11.necessary_assets equals $600.00
  definition year_11.activity_debts equals $100.00
  definition year_11.net_equity equals $1,000.00
  definition year_11.individual_share equals 0.05
  definition year_11.family_share equals 0.10
  definition year_11.paid_family_management equals true
  definition year_11.non_passive_entity equals true
  definition year_11.qualifying_financial_assets equals $0.00
  assertion year_11.share_reduction = $4,950.00

  definition no_revenue.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition no_revenue.current_service_contract equals false
  definition no_revenue.service_years equals 0
  definition no_revenue.management_duties_proven equals false
  definition no_revenue.management_years equals 0
  definition no_revenue.retention_met equals true
  definition no_revenue.share_value equals $10,000.00
  definition no_revenue.necessary_assets equals $600.00
  definition no_revenue.activity_debts equals $100.00
  definition no_revenue.net_equity equals $1,000.00
  definition no_revenue.individual_share equals 0.05
  definition no_revenue.family_share equals 0.10
  definition no_revenue.paid_family_management equals true
  definition no_revenue.non_passive_entity equals true
  definition no_revenue.qualifying_financial_assets equals $0.00
  assertion no_revenue.share_reduction = $4,950.00

  definition revenue_below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition revenue_below.current_service_contract equals false
  definition revenue_below.service_years equals 0
  definition revenue_below.management_duties_proven equals false
  definition revenue_below.management_years equals 0
  definition revenue_below.retention_met equals true
  definition revenue_below.share_value equals $10,000.00
  definition revenue_below.necessary_assets equals $600.00
  definition revenue_below.activity_debts equals $100.00
  definition revenue_below.net_equity equals $1,000.00
  definition revenue_below.individual_share equals 0.05
  definition revenue_below.family_share equals 0.10
  definition revenue_below.paid_family_management equals true
  definition revenue_below.non_passive_entity equals true
  definition revenue_below.qualifying_financial_assets equals $0.00
  assertion revenue_below.share_reduction = $4,950.00

  definition revenue_at.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition revenue_at.current_service_contract equals false
  definition revenue_at.service_years equals 0
  definition revenue_at.management_duties_proven equals false
  definition revenue_at.management_years equals 0
  definition revenue_at.retention_met equals true
  definition revenue_at.share_value equals $10,000.00
  definition revenue_at.necessary_assets equals $600.00
  definition revenue_at.activity_debts equals $100.00
  definition revenue_at.net_equity equals $1,000.00
  definition revenue_at.individual_share equals 0.05
  definition revenue_at.family_share equals 0.10
  definition revenue_at.paid_family_management equals true
  definition revenue_at.non_passive_entity equals true
  definition revenue_at.qualifying_financial_assets equals $50.00
  assertion revenue_at.share_reduction = $5,445.00

  definition revenue_above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition revenue_above.current_service_contract equals false
  definition revenue_above.service_years equals 0
  definition revenue_above.management_duties_proven equals false
  definition revenue_above.management_years equals 0
  definition revenue_above.retention_met equals true
  definition revenue_above.share_value equals $10,000.00
  definition revenue_above.necessary_assets equals $600.00
  definition revenue_above.activity_debts equals $100.00
  definition revenue_above.net_equity equals $1,000.00
  definition revenue_above.individual_share equals 0.05
  definition revenue_above.family_share equals 0.10
  definition revenue_above.paid_family_management equals true
  definition revenue_above.non_passive_entity equals true
  definition revenue_above.qualifying_financial_assets equals $50.00
  assertion revenue_above.share_reduction = $5,445.00
```

Sin participaciones ni patrimonio no procede el cociente. En el último caso
0,51 × 0,5 × 0,99 = 0,25245 €, con un único redondeo.

```catala
#[test]
declaration scope Test_W8AN03_ShareValue_Oracle:
  no_shares scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  cent scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  unpaid scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  passive scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  fully_affected scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  no_net_assets scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares
  one_rounding scope Isd_andalucia_inheritance_business.IsdAndaluciaInheritanceShares

scope Test_W8AN03_ShareValue_Oracle:
  definition no_shares.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition no_shares.current_service_contract equals false
  definition no_shares.service_years equals 0
  definition no_shares.management_duties_proven equals false
  definition no_shares.management_years equals 0
  definition no_shares.retention_met equals true
  definition no_shares.share_value equals $0.00
  definition no_shares.necessary_assets equals $0.00
  definition no_shares.activity_debts equals $0.00
  definition no_shares.net_equity equals $0.00
  definition no_shares.individual_share equals 0.0
  definition no_shares.family_share equals 0.0
  definition no_shares.paid_family_management equals false
  definition no_shares.non_passive_entity equals false
  definition no_shares.qualifying_financial_assets equals $0.00
  assertion no_shares.share_reduction = $0.00

  definition cent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cent.current_service_contract equals false
  definition cent.service_years equals 0
  definition cent.management_duties_proven equals false
  definition cent.management_years equals 0
  definition cent.retention_met equals true
  definition cent.share_value equals $0.01
  definition cent.necessary_assets equals $600.00
  definition cent.activity_debts equals $100.00
  definition cent.net_equity equals $1,000.00
  definition cent.individual_share equals 0.05
  definition cent.family_share equals 0.10
  definition cent.paid_family_management equals true
  definition cent.non_passive_entity equals true
  definition cent.qualifying_financial_assets equals $50.00
  assertion cent.share_reduction = $0.01

  definition unpaid.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition unpaid.current_service_contract equals false
  definition unpaid.service_years equals 0
  definition unpaid.management_duties_proven equals false
  definition unpaid.management_years equals 0
  definition unpaid.retention_met equals true
  definition unpaid.share_value equals $10,000.00
  definition unpaid.necessary_assets equals $600.00
  definition unpaid.activity_debts equals $100.00
  definition unpaid.net_equity equals $1,000.00
  definition unpaid.individual_share equals 0.05
  definition unpaid.family_share equals 0.10
  definition unpaid.paid_family_management equals false
  definition unpaid.non_passive_entity equals true
  definition unpaid.qualifying_financial_assets equals $50.00
  assertion unpaid.share_reduction = $0.00

  definition passive.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition passive.current_service_contract equals false
  definition passive.service_years equals 0
  definition passive.management_duties_proven equals false
  definition passive.management_years equals 0
  definition passive.retention_met equals true
  definition passive.share_value equals $10,000.00
  definition passive.necessary_assets equals $600.00
  definition passive.activity_debts equals $100.00
  definition passive.net_equity equals $1,000.00
  definition passive.individual_share equals 0.05
  definition passive.family_share equals 0.10
  definition passive.paid_family_management equals true
  definition passive.non_passive_entity equals false
  definition passive.qualifying_financial_assets equals $50.00
  assertion passive.share_reduction = $0.00

  definition fully_affected.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition fully_affected.current_service_contract equals false
  definition fully_affected.service_years equals 0
  definition fully_affected.management_duties_proven equals false
  definition fully_affected.management_years equals 0
  definition fully_affected.retention_met equals true
  definition fully_affected.share_value equals $10,000.00
  definition fully_affected.necessary_assets equals $1,000.00
  definition fully_affected.activity_debts equals $0.00
  definition fully_affected.net_equity equals $1,000.00
  definition fully_affected.individual_share equals 0.05
  definition fully_affected.family_share equals 0.10
  definition fully_affected.paid_family_management equals true
  definition fully_affected.non_passive_entity equals true
  definition fully_affected.qualifying_financial_assets equals $0.00
  assertion fully_affected.share_reduction = $9,900.00

  definition no_net_assets.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition no_net_assets.current_service_contract equals false
  definition no_net_assets.service_years equals 0
  definition no_net_assets.management_duties_proven equals false
  definition no_net_assets.management_years equals 0
  definition no_net_assets.retention_met equals true
  definition no_net_assets.share_value equals $10,000.00
  definition no_net_assets.necessary_assets equals $100.00
  definition no_net_assets.activity_debts equals $100.00
  definition no_net_assets.net_equity equals $1,000.00
  definition no_net_assets.individual_share equals 0.05
  definition no_net_assets.family_share equals 0.10
  definition no_net_assets.paid_family_management equals true
  definition no_net_assets.non_passive_entity equals true
  definition no_net_assets.qualifying_financial_assets equals $0.00
  assertion no_net_assets.share_reduction = $0.00

  definition one_rounding.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition one_rounding.current_service_contract equals false
  definition one_rounding.service_years equals 0
  definition one_rounding.management_duties_proven equals false
  definition one_rounding.management_years equals 0
  definition one_rounding.retention_met equals true
  definition one_rounding.share_value equals $0.51
  definition one_rounding.necessary_assets equals $600.00
  definition one_rounding.activity_debts equals $100.00
  definition one_rounding.net_equity equals $1,000.00
  definition one_rounding.individual_share equals 0.05
  definition one_rounding.family_share equals 0.10
  definition one_rounding.paid_family_management equals true
  definition one_rounding.non_passive_entity equals true
  definition one_rounding.qualifying_financial_assets equals $0.00
  assertion one_rounding.share_reduction = $0.25
```
