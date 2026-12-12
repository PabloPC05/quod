> Module Bizkaia_taxable_base
> Using Fiscal_types

# W2-BI-15 — Base liquidable general y del ahorro, compensación de bases negativas y pensiones compensatorias (arts. 67, 68 y 69)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-15`; artículos: Bizkaia 67, Bizkaia 68, Bizkaia 69). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `bafadd8b92183b8558641995ae42768986c7095014c1f9e707967f5f62dae76b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaTaxableBase:
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 69: pensiones compensatorias y anualidades por alimentos satisfechas por decisión
  # judicial, distintas de las fijadas en favor de los hijos.
  input compensatory_pension_and_alimony_payments content money
  input payer_and_recipient_live_together content boolean
  # Arts. 70 a 72: reducciones por sistemas de previsión social, ya acotadas por sus límites.
  input social_security_reduction content money
  input disabled_person_reduction content money
  # Art. 73: reducción por tributación conjunta.
  input joint_filing_reduction content money
  # Art. 68: bases liquidables generales negativas de los cuatro ejercicios siguientes.
  input prior_years_negative_general_taxable_base content money
  internal alimony_reduction_in_general_base content money
  internal alimony_reduction_remainder content money
  output general_taxable_base content money
  output savings_taxable_base content money
```
