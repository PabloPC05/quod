> Module CastileAndLeon_heritage_deductions
> Using Fiscal_types

# W2-CL-12 — Deducciones por inversión en el patrimonio histórico, cultural y natural y por donaciones para su recuperación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-12`; artículos: Castilla y León 9.a), Castilla y León 9.b), Castilla y León 9.c)). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `65f0fb6b5ed9b7892acca1c742a9cf8f670b6655827f85028f05c491407df213`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonHeritageInvestmentDeduction:
  # Art. 9.a) y b): 15 % de las cantidades destinadas por los titulares de bienes inmuebles a
  # su restauración, rehabilitación o reparación, y por los titulares de bienes naturales a su
  # recuperación en espacios naturales y lugares de la Red Natura 2000.
  input heritage_investment_amounts content money
  # Art. 9.a) y b): inscripción en el Registro de Bienes de Interés Cultural o en el catálogo
  # equivalente y autorización o informe favorable del órgano competente. Son hechos
  # acreditados del llamador.
  input property_registered_or_declared content boolean
  input works_authorised_by_competent_body content boolean
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output heritage_investment_deduction content money

declaration scope CastileAndLeonHeritageDonationDeduction:
  # Art. 9.c): 15 % de las cantidades donadas para la rehabilitación o conservación de bienes
  # del patrimonio histórico o cultural a favor de las administraciones públicas, la Iglesia
  # Católica y las confesiones con acuerdos de cooperación y las fundaciones o asociaciones
  # del art. 9.c) tercer guion.
  input donated_amounts content money
  # Art. 9.c) y art. 10.4.b): justificación documental conforme al art. 24 de la Ley 49/2002.
  input donation_requirements_met content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output heritage_donation_deduction content money
```
