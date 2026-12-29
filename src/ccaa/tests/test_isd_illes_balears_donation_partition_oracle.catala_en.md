> Using Isd_illes_balears_donation_partition
> Using Isd_state_tariff_and_tax

# W8-IB-20 · ISD 2026 · Illes Balears · Donaciones · exceso en partición hereditaria

Art. 45 quater. Se aísla el exceso gratuito de adjudicación. La reducción lo absorbe íntegramente en los grupos I a III cuando hay acuerdo y el caudal no permite compensarlo.

```catala
#[test]
declaration scope Test_IB20_Negative_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_Negative_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.excess_value equals -$0.01
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB20_Zero_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_Zero_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.excess_value equals $0.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB20_Cent_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_Cent_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.excess_value equals $0.01
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.01
  assertion result.partition_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_IB20_GroupI_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_GroupI_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.excess_value equals $7,500.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $7,500.00
  assertion result.partition_reduction_exact = 7500.0
```

```catala
#[test]
declaration scope Test_IB20_GroupII_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_GroupII_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.excess_value equals $7,500.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $7,500.00
  assertion result.partition_reduction_exact = 7500.0
```

```catala
#[test]
declaration scope Test_IB20_GroupIII_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_GroupIII_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.excess_value equals $7,500.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $7,500.00
  assertion result.partition_reduction_exact = 7500.0
```

```catala
#[test]
declaration scope Test_IB20_GroupIV_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_GroupIV_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.excess_value equals $7,500.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB20_DivisibleMovable_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_DivisibleMovable_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.excess_value equals $7,500.00
  definition result.immovable_or_indivisible equals false
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB20_Disagreement_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_Disagreement_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.excess_value equals $7,500.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals false
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB20_Compensable_Oracle:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_IB20_Compensable_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.excess_value equals $7,500.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals true
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0
```
