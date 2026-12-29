> Using Isd_comunitat_valenciana_multiplier
> Using Isd_state_tariff_and_tax

# W8-CV-08 · Oracle · 12

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier1Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier1Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier1At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier1At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier1Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier1Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $525.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier2Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier2Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $525.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier2At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier2At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $525.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier2Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier2Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $550.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier3Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier3Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $550.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier3At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier3At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $550.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupITier3Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupITier3Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,200.00
  assertion result.tax_liability = $600.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier1Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier1Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier1At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier1At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier1Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier1Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $525.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier2Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier2Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $525.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier2At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier2At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $1,050.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,050.00
  assertion result.tax_liability = $525.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier2Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier2Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $550.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier3Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier3Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $550.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier3At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier3At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $1,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,100.00
  assertion result.tax_liability = $550.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIITier3Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIITier3Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $1,200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,200.00
  assertion result.tax_liability = $600.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier1Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier1Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $794.10
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier1At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier1At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $794.10
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier1Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier1Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,667.60
  assertion result.tax_liability = $833.80
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier2Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier2Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,667.60
  assertion result.tax_liability = $833.80
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier2At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier2At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $1,667.60
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,667.60
  assertion result.tax_liability = $833.80
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier2Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier2Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,747.10
  assertion result.tax_liability = $873.55
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier3Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier3Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,747.10
  assertion result.tax_liability = $873.55
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier3At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier3At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $1,747.10
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,747.10
  assertion result.tax_liability = $873.55
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIIITier3Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIIITier3Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $1,905.90
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,905.90
  assertion result.tax_liability = $952.95
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier1Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier1Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,000.00
  assertion result.tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier1At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier1At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $2,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,000.00
  assertion result.tax_liability = $1,000.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier1Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier1Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,100.00
  assertion result.tax_liability = $1,050.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier2Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier2Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,100.00
  assertion result.tax_liability = $1,050.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier2At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier2At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $2,100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,100.00
  assertion result.tax_liability = $1,050.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier2Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier2Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $2,200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,200.00
  assertion result.tax_liability = $1,100.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier3Below_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier3Below_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $2,200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,200.00
  assertion result.tax_liability = $1,100.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier3At_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier3At_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $2,200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,200.00
  assertion result.tax_liability = $1,100.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_GroupIVTier3Above_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_GroupIVTier3Above_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $2,400.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $2,400.00
  assertion result.tax_liability = $1,200.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_WealthBelowZero_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_WealthBelowZero_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals -$0.01
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_WealthAtZero_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_WealthAtZero_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_WealthAboveZero_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_WealthAboveZero_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.01
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $500.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_Empty_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_Empty_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $0.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $0.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_PreviousOnly_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_PreviousOnly_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $1,000.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,000.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_Isd_CV08_Full_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_Full_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.gross_tax equals $1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $1,588.20
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $1,588.20
  assertion result.tax_liability = $1,588.20
```

0,03 × 1,5882 × 1/2 = 0,023823.

```catala
#[test]
declaration scope Test_Isd_CV08_SingleRounding_Oracle:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope Test_Isd_CV08_SingleRounding_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $2.00
  definition result.gross_tax equals $0.03
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $0.05
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $0.05
  assertion result.tax_liability = $0.02
```
