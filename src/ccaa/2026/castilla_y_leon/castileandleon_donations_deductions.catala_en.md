> Module CastileAndLeon_donations_deductions
> Using Fiscal_types

# W2-CL-13 — Deducciones por donaciones a espacios naturales, a fundaciones de Castilla y León y para el fomento de la investigación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-13`; artículos: Castilla y León 9.d), Castilla y León 9.e), Castilla y León 9.f)). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6644a72c98c2050bc6211853a48535ea0dea8136c51e8c156289281775289c94`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonNaturalSpaceDonationDeduction:
  # Art. 9.d): 15 % de las cantidades donadas para la recuperación, conservación o mejora de
  # espacios naturales y lugares integrados en la Red Natura 2000 a favor de las
  # administraciones públicas y de las entidades o instituciones dependientes de las mismas.
  input donated_amounts content money
  input donation_requirements_met content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output natural_space_donation_deduction content money

declaration scope CastileAndLeonFoundationDonationDeduction:
  # Art. 9.e): 15 % de las cantidades donadas a fundaciones inscritas en el Registro de
  # Fundaciones de Castilla y León en cuyos estatutos se prevea la realización de actividades
  # culturales, asistenciales o ecológicas.
  input donated_amounts content money
  # Art. 9.e) y art. 10.4.b): justificación documental conforme al art. 24 de la Ley 49/2002.
  input donation_requirements_met content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output foundation_donation_deduction content money

declaration scope CastileAndLeonResearchDonationDeduction:
  # Art. 9.f): 15 % de las cantidades donadas a las universidades públicas de la Comunidad y a
  # las fundaciones e instituciones cuya actividad principal sea la investigación, el
  # desarrollo y la innovación empresarial, para la financiación de proyectos desarrollados en
  # Castilla y León. El art. 10.1 excluye esta letra del límite de renta.
  input donated_amounts content money
  input donation_requirements_met content boolean
  internal coefficient content decimal
  output research_donation_deduction content money
```
