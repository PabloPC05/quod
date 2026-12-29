> Using Isd_la_rioja_relationship

# W8-LR-01 · Pruebas del Coder · ISD 2026 · La Rioja · Equiparación de parejas

```catala
#[test]
declaration scope Test_W8LR01_Coder_Years0:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner

scope Test_W8LR01_Coder_Years0:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 0
  assertion result.equivalent_spouse = false

#[test]
declaration scope Test_W8LR01_Coder_Years1:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner

scope Test_W8LR01_Coder_Years1:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 1
  assertion result.equivalent_spouse = false

#[test]
declaration scope Test_W8LR01_Coder_Years2:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner

scope Test_W8LR01_Coder_Years2:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 2
  assertion result.equivalent_spouse = true

#[test]
declaration scope Test_W8LR01_Coder_Years3:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner

scope Test_W8LR01_Coder_Years3:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals 3
  assertion result.equivalent_spouse = true

#[test]
declaration scope Test_W8LR01_Coder_Unregistered:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner

scope Test_W8LR01_Coder_Unregistered:
  definition result.registered_partnership equals false
  definition result.cohabitation_years equals 2
  assertion result.equivalent_spouse = false
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8LR01_Coder_NegativeYears:
  output result scope Isd_la_rioja_relationship.IsdLaRiojaRegisteredPartner

scope Reject_W8LR01_Coder_NegativeYears:
  definition result.registered_partnership equals true
  definition result.cohabitation_years equals -1
```
