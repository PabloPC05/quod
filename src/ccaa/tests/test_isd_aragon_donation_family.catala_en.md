> Using Isd_aragon_donation_family

# W8-AR-16 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdDonationFamily_Base0Zero:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base0Zero:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Base0Below:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base0Below:
  definition result.taxable_base equals -$0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Base0At:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base0At:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Base0Above:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base0Above:
  definition result.taxable_base equals $0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.01
  assertion result.first_home_reduction_exact = 0.01

#[test]
declaration scope Test_AragonIsdDonationFamily_WealthZero:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_WealthZero:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_FamilyZero:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_FamilyZero:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_WealthBelow:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_WealthBelow:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $99,999.99
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_FamilyBelow:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_FamilyBelow:
  definition result.taxable_base equals $99,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $99,999.99
  assertion result.family_reduction_exact = 99999.99
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_WealthAt:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_WealthAt:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_FamilyAt:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_FamilyAt:
  definition result.taxable_base equals $100,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_WealthAbove:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_WealthAbove:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $100,000.01
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_FamilyAbove:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_FamilyAbove:
  definition result.taxable_base equals $100,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Base300000Zero:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base300000Zero:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Base300000Below:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base300000Below:
  definition result.taxable_base equals $299,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $299,999.99
  assertion result.first_home_reduction_exact = 299999.99

#[test]
declaration scope Test_AragonIsdDonationFamily_Base300000At:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base300000At:
  definition result.taxable_base equals $300,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Base300000Above:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Base300000Above:
  definition result.taxable_base equals $300,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Purchase20250130:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Purchase20250130:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2025-01-30|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Purchase20250131:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Purchase20250131:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2025-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Purchase20250201:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Purchase20250201:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2025-02-01|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Purchase20260131:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Purchase20260131:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Purchase20270130:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Purchase20270130:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2027-01-30|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Purchase20270131:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Purchase20270131:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2027-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Purchase20270201:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Purchase20270201:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2027-02-01|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Retention0:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Retention0:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_History0:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_History0:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $90,000.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $210,000.00
  assertion result.first_home_reduction_exact = 210000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Retention4:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Retention4:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_History4:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_History4:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $90,000.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $210,000.00
  assertion result.first_home_reduction_exact = 210000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Retention5:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Retention5:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_History5:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_History5:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $90,000.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $210,000.00
  assertion result.first_home_reduction_exact = 210000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Retention6:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Retention6:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_History6:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_History6:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_FamilyFirst:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_FamilyFirst:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals false
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_SmallHomeFirst:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_SmallHomeFirst:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $30,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $70,000.00
  assertion result.family_reduction_exact = 70000.0
  assertion result.first_home_reduction = $30,000.00
  assertion result.first_home_reduction_exact = 30000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_OtherRelief:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_OtherRelief:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $50,000.00
  definition result.other_current_reductions equals $20,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals false
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $30,000.00
  assertion result.family_reduction_exact = 30000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Balance:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Balance:
  definition result.taxable_base equals $80,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $10,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $30,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $40,000.00
  assertion result.family_reduction_exact = 40000.0
  assertion result.first_home_reduction = $30,000.00
  assertion result.first_home_reduction_exact = 30000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Spouse:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Spouse:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals false
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Partner:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Partner:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals true
  definition result.child_or_orphaned_grandchild equals false
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Late:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Late:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Property:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Property:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2023-01-01|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Replacement:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Replacement:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals true
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0

#[test]
declaration scope Test_AragonIsdDonationFamily_Outside:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_Outside:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals true
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationFamily_NoVulnerability:
  output result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamily_NoVulnerability:
  definition result.taxable_base equals $400,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $400,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-01-31|
  definition result.purchase_date equals |2026-01-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals true
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```
