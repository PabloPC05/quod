> Using Isd_illes_balears_donation_partition
> Using Isd_state_tariff_and_tax

# W8-IB-20 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB20_Zero:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_Zero:
  definition result.relationship_group equals GroupIII
  definition result.excess_value equals $0.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB20_Below:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_Below:
  definition result.relationship_group equals GroupIII
  definition result.excess_value equals -$0.01
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB20_Above:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_Above:
  definition result.relationship_group equals GroupIII
  definition result.excess_value equals $0.01
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.01
  assertion result.partition_reduction_exact = 0.01

#[test]
declaration scope Test_W8IB20_GroupI:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_GroupI:
  definition result.relationship_group equals GroupI
  definition result.excess_value equals $100.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $100.00
  assertion result.partition_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB20_GroupII:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_GroupII:
  definition result.relationship_group equals GroupII
  definition result.excess_value equals $100.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $100.00
  assertion result.partition_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB20_GroupIII:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_GroupIII:
  definition result.relationship_group equals GroupIII
  definition result.excess_value equals $100.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $100.00
  assertion result.partition_reduction_exact = 100.0

#[test]
declaration scope Test_W8IB20_GroupIV:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_GroupIV:
  definition result.relationship_group equals GroupIV
  definition result.excess_value equals $100.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB20_Divisible:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_Divisible:
  definition result.relationship_group equals GroupIII
  definition result.excess_value equals $100.00
  definition result.immovable_or_indivisible equals false
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB20_NoAgreement:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_NoAgreement:
  definition result.relationship_group equals GroupIII
  definition result.excess_value equals $100.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals false
  definition result.compensable_in_estate equals false
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB20_Compensable:
  output result scope Isd_illes_balears_donation_partition.BalearicIslandsIsdDonationPartition

scope Test_W8IB20_Compensable:
  definition result.relationship_group equals GroupIII
  definition result.excess_value equals $100.00
  definition result.immovable_or_indivisible equals true
  definition result.agreed_partition equals true
  definition result.compensable_in_estate equals true
  assertion result.partition_reduction = $0.00
  assertion result.partition_reduction_exact = 0.0
```
