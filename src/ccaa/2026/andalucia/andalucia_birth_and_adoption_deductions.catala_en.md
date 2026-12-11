> Module Andalucia_birth_and_adoption_deductions
> Using Fiscal_types

# W2-AN-04 — Deducciones por nacimiento, adopción, acogimiento familiar y adopción internacional

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-04`; artículos: Andalucía 11, Andalucía 12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `493d02e34ed46a7edd3a9321aebdccb85df08bb6cfb2256f0eaa707fe6f0e409`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaBirthAdoptionOrFosterDeduction:
  # Art. 11.1: 200 euros por cada hijo nacido o adoptado y por cada menor en régimen de
  # acogimiento familiar simple, permanente o preadoptivo, administrativo o judicial. El
  # llamador excluye los supuestos que no dan derecho: ayudas de la Administración
  # vinculadas al acogimiento, convivencia inferior a 90 días y acogimiento preadoptivo
  # con adopción en el período (art. 11.6).
  input qualifying_births_adoptions_or_foster_placements content integer
  # Art. 11.2 y art. 8: 400 euros si el contribuyente reside en un municipio con
  # problemas de despoblación (cifra de población inferior a 3.000 habitantes).
  input municipality_population content integer
  # Art. 11.3: partos, adopciones o acogimientos múltiples; la cuantía correspondiente se
  # incrementa en 200 euros por cada hijo o menor.
  input multiple_birth_adoption_or_foster_placement content boolean
  # Art. 11.4: cuando sean dos los contribuyentes con derecho, partes iguales.
  input taxpayers_sharing_deduction content integer
  internal amount_per_child content money
  internal sharing_share content decimal
  output birth_adoption_or_foster_deduction content money

declaration scope AndaluciaInternationalAdoptionDeduction:
  # Art. 12.1: 600 euros por cada hijo adoptado en el ámbito internacional, en el período
  # en que se inscribe la adopción en el Registro Civil.
  input internationally_adopted_children_count content integer
  # Art. 12.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 12.4: cuando sean dos los contribuyentes con derecho, partes iguales.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output international_adoption_deduction content money
```
