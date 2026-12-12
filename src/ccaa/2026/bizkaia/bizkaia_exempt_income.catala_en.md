> Module Bizkaia_exempt_income
> Using Fiscal_types

# W2-BI-02 — Rentas exentas: cuantías y límites de los números del art. 9 (art. 9)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-02`; artículos: Bizkaia 9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `82dc079afae13ec83780d032866f7cd29d5346ed9f543ca0fdff122aca336a69`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaExemptIncomeKind:
  -- SeveranceIndemnity
  -- DamagesIndemnityInsurance
  -- WorkPerformedAbroad
  -- DividendsAndProfitShares
  -- LifeAnnuityOver65
  -- OtherExemptIncome

declaration structure BizkaiaExemptIncomeItem:
  # Art. 9.37: importe destinado a constituir la renta vitalicia asegurada; el resto del campo se
  # ignora en las demás clases (art. 9.5, 9.7, 9.17 y 9.24 no prorratean por este dato).
  data kind content BizkaiaExemptIncomeKind
  data gross_amount content money
  data amount_destined_to_life_annuity content money

declaration scope BizkaiaExemptIncome:
  # Art. 9.7: la cuantía exenta se eleva a 200.000 euros si la lesión inhabilita para cualquier
  # ocupación y a 300.000 si además se necesita asistencia de otra persona.
  input permanently_unable_for_any_occupation content boolean
  input needs_assistance_of_another_person content boolean
  input exempt_income_items content list of BizkaiaExemptIncomeItem
  internal damages_insurance_limit content money
  output total_exempt_amount content money
  output taxable_excess content money
```
