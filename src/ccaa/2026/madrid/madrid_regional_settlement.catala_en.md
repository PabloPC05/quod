> Module Madrid_regional_settlement

# W2-M-18 — Cierre de la comunidad: cuota líquida autonómica y modulación del mínimo personal y familiar (arts. 73, 77 y 56.3 LIRPF)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-18`; artículos: LIRPF 73, LIRPF 77). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope MadridRegionalSettlement:
  # Arts. 73 y 74.1 LIRPF: cuota íntegra autonómica de cada tipo de renta, que
  # calcula Madrid_regional_gross_tax.
  input general_base_regional_gross_tax content money
  input savings_base_regional_gross_tax content money
  # Art. 56.3 LIRPF: mínimo personal y familiar autonómico y estatal.
  input regional_personal_and_family_allowance content money
  input state_personal_and_family_allowance content money
  # Art. 77.1.a) y b) LIRPF: el 50 % de las deducciones de los apartados 2 a 5
  # del art. 68 y el importe de las deducciones autonómicas.
  input article_68_2_to_68_5_deductions content money
  input total_regional_deductions content money
  internal half_of_article_68_2_to_68_5_deductions content decimal
  internal total_deductions_against_regional_gross_tax content decimal
  output regional_general_gross_tax content money
  output regional_savings_gross_tax content money
  output regional_gross_tax content money
  output regional_net_tax_liability content money
  output regional_allowance_adjustment content money
```
