> Module Andalucia_legal_defence_and_donations_deductions
> Using Fiscal_types

# W2-AN-10 — Deducciones por gastos de defensa jurídica de la relación laboral y por donativos con finalidad ecológica

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-10`; artículos: Andalucía 21, Andalucía 22). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `27cf1848d071a7836269292e9c3912278962162e3e0faa408473adaf7cb226f8`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaLegalDefenceExpensesDeduction:
  # Art. 21.1: importe satisfecho en concepto de gastos de defensa jurídica derivados de
  # la relación laboral en procedimientos judiciales de despido, extinción de contrato y
  # reclamación de cantidades, con el límite de 200 euros.
  input legal_defence_expenses content money
  internal maximum_deduction content money
  output legal_defence_expenses_deduction content money

declaration scope AndaluciaEcologicalDonationsDeduction:
  # Art. 22.1: 10 % de las cantidades donadas en el período a las entidades públicas
  # dependientes de la Comunidad Autónoma de Andalucía o de corporaciones locales
  # andaluzas y a las entidades sin fines lucrativos y beneficiarias del mecenazgo cuya
  # finalidad exclusiva sea la defensa del medio ambiente.
  input ecological_donations_amount content money
  # Art. 22.2: el límite de deducción aplicable será de 150 euros.
  internal coefficient content decimal
  internal maximum_deduction content money
  output ecological_donations_deduction content money
```
