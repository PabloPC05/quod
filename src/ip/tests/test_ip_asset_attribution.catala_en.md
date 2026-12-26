> Using Ip_asset_attribution

# Tests (Coder) — W5-IP-06 — Titularidad de los elementos patrimoniales, bienes gananciales y adquisiciones con precio aplazado o reserva de dominio

```catala
#[test]
declaration scope Test_Marriage_Share_Below:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_Marriage_Share_Below:
  definition result.asset_value equals $100.00
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 49.99%
  definition result.registral_title_holder_is_taxpayer equals false
  assertion result.attributed_share = 49.99%

#[test]
declaration scope Test_Marriage_Share_At:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_Marriage_Share_At:
  definition result.asset_value equals $100.00
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 50%
  definition result.registral_title_holder_is_taxpayer equals false
  assertion result.attributed_share = 50%

#[test]
declaration scope Test_Marriage_Share_Above:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_Marriage_Share_Above:
  definition result.asset_value equals $100.00
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 50.01%
  definition result.registral_title_holder_is_taxpayer equals false
  assertion result.attributed_share = 50.01%

#[test]
declaration scope Test_Marriage_Share_Zero:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_Marriage_Share_Zero:
  definition result.asset_value equals $100.00
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 0.0
  definition result.registral_title_holder_is_taxpayer equals false
  assertion result.attributed_share = 50%

#[test]
declaration scope Test_Zero_Divisor_Fallback:
  output result scope Ip_asset_attribution.IpAssetAttribution

scope Test_Zero_Divisor_Fallback:
  definition result.asset_value equals $100.00
  definition result.asset_is_common_to_spouses equals true
  definition result.proven_marriage_share equals 0.0
  definition result.registral_title_holder_is_taxpayer equals false
  assertion result.attributed_value = $50.00

#[test]
declaration scope Test_Deferred_Price:
  output result scope Ip_asset_attribution.IpDeferredPriceAllocation

scope Test_Deferred_Price:
  definition result.asset_value equals $100.00
  definition result.deferred_consideration_value equals $30.00
  definition result.sale_with_reserved_domain equals false
  definition result.amounts_paid_by_buyer_before_accrual equals $10.00
  assertion result.buyer_asset_value = $100.00
  assertion result.buyer_debt_value = $30.00
  assertion result.seller_right_value = $30.00

#[test]
declaration scope Test_Reserved_Domain:
  output result scope Ip_asset_attribution.IpDeferredPriceAllocation

scope Test_Reserved_Domain:
  definition result.asset_value equals $100.00
  definition result.deferred_consideration_value equals $30.00
  definition result.sale_with_reserved_domain equals true
  definition result.amounts_paid_by_buyer_before_accrual equals $10.00
  assertion result.seller_asset_value = $100.00
  assertion result.seller_right_value = $10.00
  assertion result.buyer_asset_value = $0.00

```
