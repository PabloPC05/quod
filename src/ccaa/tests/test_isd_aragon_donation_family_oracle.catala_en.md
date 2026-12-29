> Using Isd_aragon_donation_family

# W8-AR-16 · ISD 2026 · Aragón · Donaciones · familia y primera vivienda · Oracle

Se prueban la reducción familiar y la de vivienda en ambos órdenes, con consumo único de las reducciones de cualquier donante en cinco años. En dinero se examinan los dos extremos de los doce meses y en reposición se exige vulnerabilidad y vivienda aragonesa.

## Reducción familiar, parentesco y consumo previo

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyNegative_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyNegative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyZero_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyCent_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.01
  assertion result.family_reduction_exact = 0.01
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyBelow_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyBelow_Oracle:
  definition result.taxable_base equals $99,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $99,999.99
  assertion result.family_reduction_exact = 99999.99
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyEqual_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyEqual_Oracle:
  definition result.taxable_base equals $100,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyAbove_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyAbove_Oracle:
  definition result.taxable_base equals $100,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilySpouse_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilySpouse_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals false
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyPartner_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyPartner_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals true
  definition result.child_or_orphaned_grandchild equals false
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyNoLink_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyNoLink_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals false
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyHistory_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyHistory_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $30,000.00
  definition result.other_current_reductions equals $5,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $65,000.00
  assertion result.family_reduction_exact = 65000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyHistoryExhausted_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyHistoryExhausted_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $100,000.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $0.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

## Tope de vivienda y patrimonio preexistente

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyHomeBelow_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyHomeBelow_Oracle:
  definition result.taxable_base equals $299,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $299,999.99
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $299,999.99
  assertion result.first_home_reduction_exact = 299999.99
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyHomeEqual_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyHomeEqual_Oracle:
  definition result.taxable_base equals $300,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $300,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyHomeAbove_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyHomeAbove_Oracle:
  definition result.taxable_base equals $300,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $300,000.01
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyWealthZero_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyWealthZero_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyWealthBelow_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyWealthBelow_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $99,999.99
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyWealthEqual_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyWealthEqual_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyWealthAbove_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyWealthAbove_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $100,000.01
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyLateFiling_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyLateFiling_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyNotRetained_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyNotRetained_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals false
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilySpouseOnly_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilySpouseOnly_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals false
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

## Compra anterior o posterior y entrega directa del inmueble

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyTooEarly_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyTooEarly_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2025-03-30|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyEarlierLimit_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyEarlierLimit_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2025-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyEarlierInside_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyEarlierInside_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2025-04-01|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyLaterInside_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyLaterInside_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2027-03-30|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyLaterLimit_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyLaterLimit_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2027-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyTooLate_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyTooLate_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2027-04-01|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyInKind_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyInKind_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2024-02-29|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyReplacement_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyReplacement_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals true
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $300,000.00
  assertion result.first_home_reduction_exact = 300000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyOutsideAragon_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyOutsideAragon_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals true
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyNoVulnerability_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyNoVulnerability_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals false
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals true
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $0.00
  assertion result.first_home_reduction_exact = 0.0
```

## Orden de aplicación y saldo compartido

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyCurrentReductionsOnly_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyCurrentReductionsOnly_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $5,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $295,000.00
  assertion result.first_home_reduction_exact = 295000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyFamilyFirst_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyFamilyFirst_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals false
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $100,000.00
  assertion result.family_reduction_exact = 100000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyPartialHome_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyPartialHome_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $60,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $40,000.00
  assertion result.family_reduction_exact = 40000.0
  assertion result.first_home_reduction = $60,000.00
  assertion result.first_home_reduction_exact = 60000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyHomeFirstHistory_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyHomeFirstHistory_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $30,000.00
  definition result.other_current_reductions equals $5,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $265,000.00
  assertion result.first_home_reduction_exact = 265000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyFamilyFirstHistory_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyFamilyFirstHistory_Oracle:
  definition result.taxable_base equals $350,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $30,000.00
  definition result.other_current_reductions equals $5,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $350,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals false
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $65,000.00
  assertion result.family_reduction_exact = 65000.0
  assertion result.first_home_reduction = $200,000.00
  assertion result.first_home_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationFamilyNoDoubleUse_Oracle:
  result scope Isd_aragon_donation_family.AragonIsdDonationFamily

scope Test_AragonIsdDonationFamilyNoDoubleUse_Oracle:
  definition result.taxable_base equals $75,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.child_or_orphaned_grandchild equals true
  definition result.timely_filing equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.other_current_reductions equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.eligible_home_amount equals $75,000.00
  definition result.first_home_in_aragon equals true
  definition result.vulnerable_child_after_foreclosure equals false
  definition result.cash_gift equals true
  definition result.accrual_date equals |2026-03-31|
  definition result.purchase_date equals |2026-03-31|
  definition result.home_retained equals true
  definition result.home_elected_first equals true
  definition result.replacement_in_aragon equals false
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0
  assertion result.first_home_reduction = $75,000.00
  assertion result.first_home_reduction_exact = 75000.0
```
