> Using Isd_andalucia_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-AN-08 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_GroupI:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_GroupI:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_GroupII:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_GroupII:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_GroupIII:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_GroupIII:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_GroupIV:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_GroupIV:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_StateAt:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_StateAt:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_StateAbove:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_StateAbove:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.01
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $0.99

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_Zero:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_Zero:
  definition result.current_tax_exact equals 0.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_Cent:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_Cent:
  definition result.current_tax_exact equals 0.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_SmallAmount:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_SmallAmount:
  definition result.current_tax_exact equals 0.05
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $0.05
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_Unrounded:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_Unrounded:
  definition result.current_tax_exact equals 100.006
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $99.01
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_SubcentTax:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_SubcentTax:
  definition result.current_tax_exact equals 0.4999
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $0.49
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_HalfCentNet:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_HalfCentNet:
  definition result.current_tax_exact equals 0.50
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $0.50
  assertion result.net_tax = $0.01

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_Limited:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_Limited:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $50.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $50.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_Exhausted:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_Exhausted:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $101.00
  definition result.relationship_group equals GroupII
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN08_Coder_InheritanceBonus_NoBonusAfterState:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Coder_InheritanceBonus_NoBonusAfterState:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $75.00
  definition result.relationship_group equals GroupIII
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $25.00
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN08_Coder_InheritanceBonus_StateBelow:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Reject_W8AN08_Coder_InheritanceBonus_StateBelow:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals -$0.01
  definition result.relationship_group equals GroupII

declaration scope Reject_W8AN08_Coder_InheritanceBonus_NegativeTax:
  output result scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Reject_W8AN08_Coder_InheritanceBonus_NegativeTax:
  definition result.current_tax_exact equals -0.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
```
