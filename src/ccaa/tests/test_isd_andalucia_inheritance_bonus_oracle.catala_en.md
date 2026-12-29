> Using Isd_andalucia_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-AN-08 · Oracle · Sucesiones · bonificación

Ley 5/2021, art. 39 y ADR 083 §§1 y 3. La cuota exacta está expresada en euros.
El seguro y las equiparaciones ya están comprendidos en la cuota y el grupo.

```catala
#[test]
declaration scope Test_W8AN08_Eligibility_Oracle:
  insurance scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  spouse scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  equivalent scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  third scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  fourth scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Eligibility_Oracle:
  definition insurance.current_tax_exact equals 100.0
  definition insurance.state_deductions equals $0.00
  definition insurance.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion insurance.regional_bonus_amount = $99.00
  assertion insurance.net_tax = $1.00

  definition spouse.current_tax_exact equals 100.0
  definition spouse.state_deductions equals $0.00
  definition spouse.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion spouse.regional_bonus_amount = $99.00
  assertion spouse.net_tax = $1.00

  definition equivalent.current_tax_exact equals 100.0
  definition equivalent.state_deductions equals $0.00
  definition equivalent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion equivalent.regional_bonus_amount = $99.00
  assertion equivalent.net_tax = $1.00

  definition third.current_tax_exact equals 100.0
  definition third.state_deductions equals $0.00
  definition third.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion third.regional_bonus_amount = $0.00
  assertion third.net_tax = $100.00

  definition fourth.current_tax_exact equals 100.0
  definition fourth.state_deductions equals $0.00
  definition fourth.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion fourth.regional_bonus_amount = $0.00
  assertion fourth.net_tax = $100.00
```

Sobre 100 €, el 99 % son 99 €. El saldo tras deducciones limita el beneficio.
Una corrección de −0,01 € sobre la deducción total deja un céntimo disponible.

```catala
#[test]
declaration scope Test_W8AN08_Deductions_Oracle:
  small scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  limit scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  capped scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  one_cent_left scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  exhausted scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  excess scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  third scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Deductions_Oracle:
  definition small.current_tax_exact equals 100.0
  definition small.state_deductions equals $0.75
  definition small.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion small.regional_bonus_amount = $99.00
  assertion small.net_tax = $0.25

  definition limit.current_tax_exact equals 100.0
  definition limit.state_deductions equals $1.00
  definition limit.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion limit.regional_bonus_amount = $99.00
  assertion limit.net_tax = $0.00

  definition capped.current_tax_exact equals 100.0
  definition capped.state_deductions equals $20.00
  definition capped.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion capped.regional_bonus_amount = $80.00
  assertion capped.net_tax = $0.00

  definition one_cent_left.current_tax_exact equals 100.0
  definition one_cent_left.state_deductions equals ($100.00 + (-$0.01))
  definition one_cent_left.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion one_cent_left.regional_bonus_amount = $0.01
  assertion one_cent_left.net_tax = $0.00

  definition exhausted.current_tax_exact equals 100.0
  definition exhausted.state_deductions equals $100.00
  definition exhausted.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion exhausted.regional_bonus_amount = $0.00
  assertion exhausted.net_tax = $0.00

  definition excess.current_tax_exact equals 100.0
  definition excess.state_deductions equals $100.01
  definition excess.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion excess.regional_bonus_amount = $0.00
  assertion excess.net_tax = $0.00

  definition third.current_tax_exact equals 100.0
  definition third.state_deductions equals $20.00
  definition third.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion third.regional_bonus_amount = $0.00
  assertion third.net_tax = $80.00
```

Con 0,50 € se presentan por separado 0,495 € y 0,005 €. Con 1,005 € la
bonificación exacta es 0,99495 €, antes de redondear la cuota de partida.

```catala
#[test]
declaration scope Test_W8AN08_Rounding_Oracle:
  zero scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  cent scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  half scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  rate_below scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  rate_at scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  rate_above scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  fraction scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus
  unrounded scope Isd_andalucia_inheritance_bonus.IsdAndaluciaInheritanceBonus

scope Test_W8AN08_Rounding_Oracle:
  definition zero.current_tax_exact equals 0.0
  definition zero.state_deductions equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion zero.regional_bonus_amount = $0.00
  assertion zero.net_tax = $0.00

  definition cent.current_tax_exact equals 0.01
  definition cent.state_deductions equals $0.00
  definition cent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion cent.regional_bonus_amount = $0.01
  assertion cent.net_tax = $0.00

  definition half.current_tax_exact equals 0.50
  definition half.state_deductions equals $0.00
  definition half.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion half.regional_bonus_amount = $0.50
  assertion half.net_tax = $0.01

  definition rate_below.current_tax_exact equals 99.99
  definition rate_below.state_deductions equals $0.00
  definition rate_below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion rate_below.regional_bonus_amount = $98.99
  assertion rate_below.net_tax = $1.00

  definition rate_at.current_tax_exact equals 100.0
  definition rate_at.state_deductions equals $0.00
  definition rate_at.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion rate_at.regional_bonus_amount = $99.00
  assertion rate_at.net_tax = $1.00

  definition rate_above.current_tax_exact equals 100.01
  definition rate_above.state_deductions equals $0.00
  definition rate_above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion rate_above.regional_bonus_amount = $99.01
  assertion rate_above.net_tax = $1.00

  definition fraction.current_tax_exact equals 1.005
  definition fraction.state_deductions equals $0.00
  definition fraction.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion fraction.regional_bonus_amount = $0.99
  assertion fraction.net_tax = $0.01

  definition unrounded.current_tax_exact equals 1.005
  definition unrounded.state_deductions equals $0.00
  definition unrounded.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion unrounded.regional_bonus_amount = $0.00
  assertion unrounded.net_tax = $1.01
```
