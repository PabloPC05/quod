> Using Aplusriojadocuments

```catala
#[test]
declaration scope Oracle_AplusRiojaDocuments_1:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_1:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_2:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_2:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 1
  definition result.other_tax equals 4
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_3:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_3:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_4:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_4:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 2
  definition result.other_tax equals 4
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_5:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_5:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_6:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_6:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 3
  definition result.other_tax equals 4
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_7:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_7:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_8:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_8:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 4
  definition result.other_tax equals 4
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $1.54

#[test]
declaration scope Oracle_AplusRiojaDocuments_9:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_9:
  definition result.first_copy equals false
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_10:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_10:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_11:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_11:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 3
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_12:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_12:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_13:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_13:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_14:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_14:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 1
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_15:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_15:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 2
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_16:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_16:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 3
  definition result.taxable_base equals $123.50
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0000
  assertion result.total = $0.30

#[test]
declaration scope Oracle_AplusRiojaDocuments_17:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Oracle_AplusRiojaDocuments_17:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $0.00
  definition result.fixed_charge equals $0.30
  assertion result.variable_rate = 0.0100
  assertion result.total = $0.30
```
