> Using Isd_la_rioja_relationship

# W8-LR-01 · ISD 2026 · La Rioja · Equiparación de parejas

La convivencia estable de dos años exige inscripción en La Rioja o un registro análogo, incluso extranjero. El expediente acredita el registro y los años inmediatamente anteriores al devengo.

```catala
#[test]
declaration scope Test_W8LR01_Registered0Years_Oracle:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner
scope Test_W8LR01_Registered0Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 0
  assertion result.equivalent_spouse = false
```

```catala
#[test]
declaration scope Test_W8LR01_Registered1Years_Oracle:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner
scope Test_W8LR01_Registered1Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 1
  assertion result.equivalent_spouse = false
```

```catala
#[test]
declaration scope Test_W8LR01_Registered2Years_Oracle:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner
scope Test_W8LR01_Registered2Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 2
  assertion result.equivalent_spouse = true
```

```catala
#[test]
declaration scope Test_W8LR01_Registered3Years_Oracle:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner
scope Test_W8LR01_Registered3Years_Oracle:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 3
  assertion result.equivalent_spouse = true
```

```catala
#[test]
declaration scope Test_W8LR01_Unregistered_Oracle:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner
scope Test_W8LR01_Unregistered_Oracle:
  definition result.registered_partnership equals false
  definition result.cohabitation_years equals 3
  assertion result.equivalent_spouse = false
```
