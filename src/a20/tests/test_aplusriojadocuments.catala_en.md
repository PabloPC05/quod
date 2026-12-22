> Using Aplusriojadocuments

# Pruebas públicas AplusRiojaDocuments

```catala
#[test]
declaration scope Check_AplusRiojaDocuments_0:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_0:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_1:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_1:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 2
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_2:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_2:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 3
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_3:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_3:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_4:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_4:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 2
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_5:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_5:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 3
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_6:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_6:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_7:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_7:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 2
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_8:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_8:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 3
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_9:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_9:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_10:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_10:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 2
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_11:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_11:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 3
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_12:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_12:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_13:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_13:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 2
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_14:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_14:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 3
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_15:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_15:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_16:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_16:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 2
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_17:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_17:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 3
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_18:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_18:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 1
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_19:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_19:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_20:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_20:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 3
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_21:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_21:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_22:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_22:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_23:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_23:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 3
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_24:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_24:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 1
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_25:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_25:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_26:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_26:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 3
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_27:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_27:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 1
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_28:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_28:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_29:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_29:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 3
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_30:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_30:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 1
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_31:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_31:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.01
  assertion result.total = $15.00

#[test]
declaration scope Check_AplusRiojaDocuments_32:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_32:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 3
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_33:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_33:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 1
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_34:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_34:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 2
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_35:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_35:
  definition result.first_copy equals true
  definition result.document equals 2
  definition result.object_kind equals 3
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_36:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_36:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 1
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_37:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_37:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 2
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_38:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_38:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 3
  definition result.registry equals 0
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_39:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_39:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_40:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_40:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 2
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_41:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_41:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 3
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_42:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_42:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 1
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_43:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_43:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 2
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_44:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_44:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 3
  definition result.registry equals 2
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_45:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_45:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 1
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_46:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_46:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 2
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_47:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_47:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 3
  definition result.registry equals 3
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_48:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_48:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 1
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_49:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_49:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 2
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_50:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_50:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 3
  definition result.registry equals 4
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_51:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_51:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 1
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_52:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_52:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 2
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_53:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_53:
  definition result.first_copy equals true
  definition result.document equals 3
  definition result.object_kind equals 3
  definition result.registry equals 5
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_54:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_54:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 1
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_55:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_55:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 2
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_56:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_56:
  definition result.first_copy equals true
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 3
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00

#[test]
declaration scope Check_AplusRiojaDocuments_57:
  output result scope Aplusriojadocuments.AplusRiojaDocuments

scope Check_AplusRiojaDocuments_57:
  definition result.first_copy equals false
  definition result.document equals 1
  definition result.object_kind equals 1
  definition result.registry equals 1
  definition result.other_tax equals 0
  definition result.taxable_base equals $1,000.00
  definition result.fixed_charge equals $5.00
  assertion result.variable_rate = 0.0
  assertion result.total = $5.00
```
