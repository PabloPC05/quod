> Module Test_ip_asset_attribution_oracle
> Using Ip_asset_attribution

```catala
#[test]
declaration scope Test_ShareZero_Oracle:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_ShareZero_Oracle:
  definition result.asset_value equals $100
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 0.0
  definition result.registral_title_holder_is_taxpayer equals true
  assertion result.attributed_share = 0.5
  assertion result.attributed_value = $50

#[test]
declaration scope Test_ShareBelow_Oracle:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_ShareBelow_Oracle:
  definition result.asset_value equals $100
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 0.49
  definition result.registral_title_holder_is_taxpayer equals true
  assertion result.attributed_share = 0.49
  assertion result.attributed_value = $49

#[test]
declaration scope Test_ShareAt_Oracle:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_ShareAt_Oracle:
  definition result.asset_value equals $100
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 0.50
  definition result.registral_title_holder_is_taxpayer equals true
  assertion result.attributed_share = 0.50
  assertion result.attributed_value = $50

#[test]
declaration scope Test_ShareAbove_Oracle:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_ShareAbove_Oracle:
  definition result.asset_value equals $100
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 0.51
  definition result.registral_title_holder_is_taxpayer equals true
  assertion result.attributed_share = 0.51
  assertion result.attributed_value = $51

#[test]
declaration scope Test_ShareSpecified_Oracle:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_ShareSpecified_Oracle:
  definition result.asset_value equals $100
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 0.25
  definition result.registral_title_holder_is_taxpayer equals false
  assertion result.attributed_share = 0.25
  assertion result.attributed_value = $25

#[test]
declaration scope Test_DeferredPrice_Oracle:
  output result scope Ip_asset_attribution.IpDeferredPriceAllocation

scope Test_DeferredPrice_Oracle:
  definition result.asset_value equals $1200
  definition result.deferred_consideration_value equals $300
  definition result.sale_with_reserved_domain equals false
  definition result.amounts_paid_by_buyer_before_accrual equals $0
  assertion result.buyer_asset_value = $1200
  assertion result.buyer_debt_value = $300
  assertion result.seller_right_value = $300
  assertion result.seller_asset_value = $0

#[test]
declaration scope Test_ReservedDomain_Oracle:
  output result scope Ip_asset_attribution.IpDeferredPriceAllocation

scope Test_ReservedDomain_Oracle:
  definition result.asset_value equals $1200
  definition result.deferred_consideration_value equals $0
  definition result.sale_with_reserved_domain equals true
  definition result.amounts_paid_by_buyer_before_accrual equals $250
  assertion result.buyer_asset_value = $0
  assertion result.buyer_debt_value = $0
  assertion result.seller_right_value = $250
  assertion result.seller_asset_value = $1200
```
