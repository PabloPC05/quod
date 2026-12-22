> Using Fifty_farmgift

```catala
#[test]
declaration scope OracleFiftyFarmGiftCase1:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase1:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $12,222.21

#[test]
declaration scope OracleFiftyFarmGiftCase2:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase2:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase3:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase3:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals false
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase4:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase4:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals false
  definition result.national_requirements equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase5:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase5:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase6:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase6:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase7:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase7:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.local_farm_or_usufruct equals false
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase8:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase8:
  definition result.qualifying_value equals $12,345.67
  definition result.qualifying_relative equals false
  definition result.local_farm_or_usufruct equals false
  definition result.national_requirements equals false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase9:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase9:
  definition result.qualifying_value equals $0.00
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.00

#[test]
declaration scope OracleFiftyFarmGiftCase10:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase10:
  definition result.qualifying_value equals $0.01
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.01

#[test]
declaration scope OracleFiftyFarmGiftCase11:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase11:
  definition result.qualifying_value equals $0.49
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.49

#[test]
declaration scope OracleFiftyFarmGiftCase12:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase12:
  definition result.qualifying_value equals $0.50
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyFarmGiftCase13:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase13:
  definition result.qualifying_value equals $0.51
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.50

#[test]
declaration scope OracleFiftyFarmGiftCase14:
  result scope Fifty_farmgift.FiftyFarmGift

scope OracleFiftyFarmGiftCase14:
  definition result.qualifying_value equals $100.00
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $99.00

```
