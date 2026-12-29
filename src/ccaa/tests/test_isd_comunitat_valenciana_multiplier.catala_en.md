> Using Isd_comunitat_valenciana_multiplier
> Using Isd_state_tariff_and_tax

# W8-CV-08 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCV8GroupIWealth0Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth0Below:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals -$0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth0Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth0Exact:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth0Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth0Above:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth390657_87Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth390657_87Below:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth390657_87Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth390657_87Exact:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth390657_87Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth390657_87Above:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $105.00
  assertion result.tax_liability = $35.00
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth1965309_58Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth1965309_58Below:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $105.00
  assertion result.tax_liability = $35.00
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth1965309_58Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth1965309_58Exact:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $105.00
  assertion result.tax_liability = $35.00
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth1965309_58Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth1965309_58Above:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $110.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $110.00
  assertion result.tax_liability = $36.67
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth3936629_28Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth3936629_28Below:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $110.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $110.00
  assertion result.tax_liability = $36.67
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth3936629_28Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth3936629_28Exact:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $110.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $110.00
  assertion result.tax_liability = $36.67
```

```catala
#[test]
declaration scope CoderCV8GroupIWealth3936629_28Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIWealth3936629_28Above:
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $120.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $120.00
  assertion result.tax_liability = $40.00
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth0Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth0Below:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals -$0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth0Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth0Exact:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth0Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth0Above:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth390657_87Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth390657_87Below:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth390657_87Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth390657_87Exact:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_with_multiplier = $100.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $100.00
  assertion result.tax_liability = $33.33
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth390657_87Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth390657_87Above:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $105.00
  assertion result.tax_liability = $35.00
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth1965309_58Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth1965309_58Below:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $105.00
  assertion result.tax_liability = $35.00
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth1965309_58Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth1965309_58Exact:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.tax_with_multiplier = $105.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $105.00
  assertion result.tax_liability = $35.00
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth1965309_58Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth1965309_58Above:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $110.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $110.00
  assertion result.tax_liability = $36.67
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth3936629_28Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth3936629_28Below:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $110.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $110.00
  assertion result.tax_liability = $36.67
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth3936629_28Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth3936629_28Exact:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_with_multiplier = $110.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $110.00
  assertion result.tax_liability = $36.67
```

```catala
#[test]
declaration scope CoderCV8GroupIIWealth3936629_28Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIWealth3936629_28Above:
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_with_multiplier = $120.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $120.00
  assertion result.tax_liability = $40.00
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth0Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth0Below:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals -$0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $158.82
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $158.82
  assertion result.tax_liability = $52.94
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth0Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth0Exact:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $158.82
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $158.82
  assertion result.tax_liability = $52.94
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth0Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth0Above:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $158.82
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $158.82
  assertion result.tax_liability = $52.94
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth390657_87Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth390657_87Below:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $158.82
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $158.82
  assertion result.tax_liability = $52.94
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth390657_87Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth390657_87Exact:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_with_multiplier = $158.82
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $158.82
  assertion result.tax_liability = $52.94
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth390657_87Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth390657_87Above:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $166.76
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $166.76
  assertion result.tax_liability = $55.59
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth1965309_58Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth1965309_58Below:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $166.76
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $166.76
  assertion result.tax_liability = $55.59
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth1965309_58Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth1965309_58Exact:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_with_multiplier = $166.76
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $166.76
  assertion result.tax_liability = $55.59
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth1965309_58Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth1965309_58Above:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $174.71
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $174.71
  assertion result.tax_liability = $58.24
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth3936629_28Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth3936629_28Below:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $174.71
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $174.71
  assertion result.tax_liability = $58.24
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth3936629_28Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth3936629_28Exact:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_with_multiplier = $174.71
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $174.71
  assertion result.tax_liability = $58.24
```

```catala
#[test]
declaration scope CoderCV8GroupIIIWealth3936629_28Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIIIWealth3936629_28Above:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_with_multiplier = $190.59
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $190.59
  assertion result.tax_liability = $63.53
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth0Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth0Below:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals -$0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $200.00
  assertion result.tax_liability = $66.67
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth0Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth0Exact:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $200.00
  assertion result.tax_liability = $66.67
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth0Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth0Above:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.01
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $200.00
  assertion result.tax_liability = $66.67
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth390657_87Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth390657_87Below:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $390,657.86
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $200.00
  assertion result.tax_liability = $66.67
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth390657_87Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth390657_87Exact:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $390,657.87
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_with_multiplier = $200.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $200.00
  assertion result.tax_liability = $66.67
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth390657_87Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth390657_87Above:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $390,657.88
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $210.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $210.00
  assertion result.tax_liability = $70.00
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth1965309_58Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth1965309_58Below:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $1,965,309.57
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $210.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $210.00
  assertion result.tax_liability = $70.00
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth1965309_58Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth1965309_58Exact:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $1,965,309.58
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.tax_with_multiplier = $210.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $210.00
  assertion result.tax_liability = $70.00
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth1965309_58Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth1965309_58Above:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $1,965,309.59
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $220.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $220.00
  assertion result.tax_liability = $73.33
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth3936629_28Below:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth3936629_28Below:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $3,936,629.27
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $220.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $220.00
  assertion result.tax_liability = $73.33
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth3936629_28Exact:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth3936629_28Exact:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $3,936,629.28
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.tax_with_multiplier = $220.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $220.00
  assertion result.tax_liability = $73.33
```

```catala
#[test]
declaration scope CoderCV8GroupIVWealth3936629_28Above:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8GroupIVWealth3936629_28Above:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $3,936,629.29
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $100.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.tax_with_multiplier = $240.00
  assertion result.excess_reduction = $0.00
  assertion result.theoretical_tax_liability = $240.00
  assertion result.tax_liability = $80.00
```

```catala
#[test]
declaration scope CoderCV8ZeroBase:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8ZeroBase:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $1.00
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope CoderCV8NegativeTax:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8NegativeTax:
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $1.00
  definition result.gross_tax equals -$0.01
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope CoderCV8SingleRounding:
  output result scope Isd_comunitat_valenciana_multiplier.IsdComunitatValencianaMultiplier

scope CoderCV8SingleRounding:
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.reduced_taxable_base equals $3.00
  definition result.theoretical_taxable_base equals $4.00
  definition result.gross_tax equals $0.01
  assertion result.theoretical_tax_liability = $0.02
  assertion result.tax_liability = $0.01
```
