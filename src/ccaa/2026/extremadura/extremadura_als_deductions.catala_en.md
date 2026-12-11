> Module Extremadura_als_deductions
> Using Fiscal_types

# W2-EX-13 — Deducciones por ayudas a enfermos de ELA y para los enfermos de ELA y sus familiares

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-13`; artículos: Extremadura 11 septies, Extremadura 11 octies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b08f99c10cf6da61b4b7b0a85a30f4f9322f5b4dcc9c3aa42fcfec72424cb9d7`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraAlsSubsidyDeduction:
  # Art. 11 septies: deducción del importe que resulte de aplicar los tipos medios de gravamen a
  # la cuantía de la subvención o ayuda pública de la Comunidad Autónoma de Extremadura a
  # enfermos de esclerosis lateral amiotrófica que se integre en la base liquidable.
  input als_subsidy_in_taxable_base content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, como fracción en [0, 1] y
  # `Absent` si la base liquidable general es cero (ADR 003 §3.e.2 y §3.e.4).
  input regional_general_average_tax_rate content optional of decimal
  output als_subsidy_deduction content money

declaration scope ExtremaduraAlsPatientAndFamilyDeduction:
  # Art. 11 octies.1: 4.000 euros para los contribuyentes diagnosticados con esclerosis lateral
  # amiotrófica, sin prorrateo (Manual práctico de Renta 2025: «en todo caso, sin prorrateo»).
  input taxpayer_diagnosed_with_als content boolean
  # Art. 11 octies.2: la misma deducción para el cónyuge o pareja de hecho diagnosticado que
  # conviva con el contribuyente o esté a su cargo, y para el descendiente o ascendiente
  # diagnosticado que dé derecho al mínimo por descendiente o ascendiente.
  input spouse_or_partner_diagnosed_with_als content boolean
  input descendant_or_ascendant_diagnosed_with_als content boolean
  # Art. 11 octies.3: cuando sean varios los contribuyentes con derecho respecto de una misma
  # persona, el importe se prorratea entre ellos por partes iguales.
  input taxpayers_sharing_spouse_deduction content integer
  input taxpayers_sharing_relative_deduction content integer
  internal amount_per_diagnosed_person content money
  internal spouse_or_partner_share content decimal
  internal relative_share content decimal
  output als_patient_and_family_deduction content money
```
