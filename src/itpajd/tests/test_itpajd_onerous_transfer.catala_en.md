> Using Itpajd_onerous_transfer

# W7-ITP-01 · Coder · ADR 079

```catala
#[test]
declaration scope Test_ITP1_ReferenceBelow:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_ReferenceBelow:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Present content ($99,999.99)
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $100,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $100,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $6,000.00

#[test]
declaration scope Test_ITP1_ReferenceAt:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_ReferenceAt:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Present content ($100,000.00)
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $100,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $100,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $6,000.00

#[test]
declaration scope Test_ITP1_ReferenceAbove:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_ReferenceAbove:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Present content ($100,000.01)
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $100,000.01
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $100,000.01
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $6,000.00

#[test]
declaration scope Test_ITP1_Declaration:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_Declaration:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Present content ($250,000)
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Present content ($150,000)
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $250,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $250,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $15,000.00

#[test]
declaration scope Test_ITP1_MarketWithoutCertificate:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_MarketWithoutCertificate:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $12,000.00

#[test]
declaration scope Test_ITP1_HigherPrice:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_HigherPrice:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $250,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $250,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $250,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $15,000.00

#[test]
declaration scope Test_ITP1_Charges:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_Charges:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $10,000.25
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $189,999.75
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $11,399.99

#[test]
declaration scope Test_ITP1_FullCharges:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_FullCharges:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $200,000.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_Business:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_Business:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = false
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_NonOnerous:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_NonOnerous:
  definition result.onerous_inter_vivos_transfer equals false
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = false
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_VatWaiver:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_VatWaiver:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals true
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = false
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_VatExemption:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_VatExemption:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals true
  definition result.effective_vat_exemption equals true
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $12,000.00

#[test]
declaration scope Test_ITP1_MovableVatExemption:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_MovableVatExemption:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals true
  definition result.effective_vat_exemption equals true
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = false
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_BusinessEstate:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_BusinessEstate:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals true
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $12,000.00

#[test]
declaration scope Test_ITP1_BusinessMovable:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_BusinessMovable:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals true
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals true
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = false
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_Exempt:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_Exempt:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals true
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_Movable:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_Movable:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.04
  assertion result.tax_liability = $8,000.00

#[test]
declaration scope Test_ITP1_RegionalRate0:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate0:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.0)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_RegionalRate1:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate1:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.0399)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.0399
  assertion result.tax_liability = $7,980.00

#[test]
declaration scope Test_ITP1_RegionalRate2:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate2:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.04)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.04
  assertion result.tax_liability = $8,000.00

#[test]
declaration scope Test_ITP1_RegionalRate3:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate3:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.0401)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.0401
  assertion result.tax_liability = $8,020.00

#[test]
declaration scope Test_ITP1_RegionalRate4:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate4:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.0599)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.0599
  assertion result.tax_liability = $11,980.00

#[test]
declaration scope Test_ITP1_RegionalRate5:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate5:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.06)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $12,000.00

#[test]
declaration scope Test_ITP1_RegionalRate6:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate6:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.0601)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.0601
  assertion result.tax_liability = $12,020.00

#[test]
declaration scope Test_ITP1_RegionalRate7:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_RegionalRate7:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Present content (0.08)
  assertion result.asset_value = $200,000.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $200,000.00
  assertion result.applicable_rate = 0.08
  assertion result.tax_liability = $16,000.00

#[test]
declaration scope Test_ITP1_PriceAt:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_PriceAt:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $0
  definition result.declared_value equals Absent
  definition result.agreed_price equals $0.00
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $0.00
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $0.00
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_ITP1_PriceAbove:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Test_ITP1_PriceAbove:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $0
  definition result.declared_value equals Absent
  definition result.agreed_price equals $0.01
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0.00
  definition result.regional_rate equals Absent
  assertion result.asset_value = $0.01
  assertion result.subject_to_tpo = true
  assertion result.taxable_base = $0.01
  assertion result.applicable_rate = 0.06
  assertion result.tax_liability = $0.00
```

## Precondiciones · ADR 079 §1

Cada caso de rechazo se ejecuta por separado con `clerk run -s Reject_…` y debe fallar por aserción.

```catala
declaration scope Reject_ITP1_NegativePrice:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Reject_ITP1_NegativePrice:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals -$0.01
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0
  definition result.regional_rate equals Absent

declaration scope Reject_ITP1_ExcessCharges:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Reject_ITP1_ExcessCharges:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $200,000.01
  definition result.regional_rate equals Absent

declaration scope Reject_ITP1_VatExemptionWithoutVat:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Reject_ITP1_VatExemptionWithoutVat:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals true
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0
  definition result.regional_rate equals Absent

declaration scope Reject_ITP1_ReferenceMovable:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Reject_ITP1_ReferenceMovable:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals false
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Present content ($1)
  definition result.deductible_charges equals $0
  definition result.regional_rate equals Absent

declaration scope Reject_ITP1_NegativeRate:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Reject_ITP1_NegativeRate:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0
  definition result.regional_rate equals Present content (-0.01)

declaration scope Reject_ITP1_ExcessRate:
  output result scope Itpajd_onerous_transfer.ItpajdOnerousTransfer

scope Reject_ITP1_ExcessRate:
  definition result.onerous_inter_vivos_transfer equals true
  definition result.assets_are_real_estate equals true
  definition result.transfer_in_business_activity equals false
  definition result.subject_to_vat equals false
  definition result.effective_vat_exemption equals false
  definition result.non_taxable_business_transfer equals false
  definition result.tpo_exemption_applies equals false
  definition result.market_value equals $200,000
  definition result.declared_value equals Absent
  definition result.agreed_price equals $100,000
  definition result.cadastral_reference_value equals Absent
  definition result.deductible_charges equals $0
  definition result.regional_rate equals Present content (1.01)
```
