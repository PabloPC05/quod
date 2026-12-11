> Module CastileAndLeon_large_family_deduction
> Using Fiscal_types
> Using Minimo_personal

# W2-CL-03 — Deducción por familia numerosa, con el incremento por discapacidad y el prorrateo del art. 10

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-03`; artículos: Castilla y León 3, Castilla y León 10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `09de8f777f154067fda631db4154d3f57ea0126dcfea18f0045dfbadc84f792d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileAndLeonLargeFamilyDeduction:
  # Art. 3.1 y art. 10.2.a): la condición de familia numerosa conforme a la Ley 40/2003 y su
  # documento acreditativo (art. 10.4.a) son hechos acreditados del llamador.
  input large_family_title content boolean
  # Art. 3.1.b), c) y d) y art. 10.2.b): descendientes que den derecho a la aplicación del
  # mínimo por descendiente.
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  # Art. 3.2: cónyuge o descendiente con grado de discapacidad igual o superior al 65 %.
  input spouse_disability_level content Fiscal_types.DisabilityLevel
  # Art. 10.3.a): cuando exista más de un contribuyente con derecho, el importe se
  # prorratea por partes iguales en la declaración de cada uno de ellos.
  input taxpayers_sharing_deduction content integer
  internal descendants_count content integer
  internal base_amount content money
  internal disability_increase content money
  internal sharing_share content decimal
  output large_family_deduction content money
```
