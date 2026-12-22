> Using Aplusmanchadisability

# Pruebas públicas AplusManchaDisability

```catala
#[test]
declaration scope Check_AplusManchaDisability_0:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_0:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 0.0
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $0.00
  assertion result.combined = $1,500.00

#[test]
declaration scope Check_AplusManchaDisability_1:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_1:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 0.3299
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $0.00
  assertion result.combined = $1,500.00

#[test]
declaration scope Check_AplusManchaDisability_2:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_2:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 0.33
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_3:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_3:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 0.3301
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_4:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_4:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 0.6499
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_5:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_5:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 0.65
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_6:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_6:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 0.6501
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_7:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_7:
  definition result.acquisition equals 1
  definition result.disability_kind equals 1
  definition result.degree equals 1.0
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_8:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_8:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 0.0
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $0.00
  assertion result.combined = $1,500.00

#[test]
declaration scope Check_AplusManchaDisability_9:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_9:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 0.3299
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $0.00
  assertion result.combined = $1,500.00

#[test]
declaration scope Check_AplusManchaDisability_10:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_10:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 0.33
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_11:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_11:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 0.3301
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_12:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_12:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 0.6499
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_13:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_13:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 0.65
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_14:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_14:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 0.6501
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_15:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_15:
  definition result.acquisition equals 1
  definition result.disability_kind equals 2
  definition result.degree equals 1.0
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_16:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_16:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 0.0
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $0.00
  assertion result.combined = $1,500.00

#[test]
declaration scope Check_AplusManchaDisability_17:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_17:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 0.3299
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $0.00
  assertion result.combined = $1,500.00

#[test]
declaration scope Check_AplusManchaDisability_18:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_18:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 0.33
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_19:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_19:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 0.3301
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_20:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_20:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 0.6499
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $125,000.00
  assertion result.combined = $126,500.00

#[test]
declaration scope Check_AplusManchaDisability_21:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_21:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 0.65
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_22:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_22:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 0.6501
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_23:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_23:
  definition result.acquisition equals 1
  definition result.disability_kind equals 3
  definition result.degree equals 1.0
  definition result.kinship_reduction equals $1,500.00
  assertion result.reduction = $225,000.00
  assertion result.combined = $226,500.00

#[test]
declaration scope Check_AplusManchaDisability_24:
  output result scope Aplusmanchadisability.AplusManchaDisability

scope Check_AplusManchaDisability_24:
  definition result.acquisition equals 2
  definition result.disability_kind equals 1
  definition result.degree equals 0.7
  definition result.kinship_reduction equals $0.00
  assertion result.reduction = $0.00
  assertion result.combined = $0.00
```
