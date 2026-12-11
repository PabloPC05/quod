> Module Murcia_school_materials_deduction
> Using Fiscal_types

# W2-MU-10 — Deducción por adquisición de material escolar y libros de texto

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-10`; artículos: Murcia 1.Ocho, LIRPF 58). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d1657f29bc3741390ab47e14dfd59d27b5b1d94ee86c57544bb0666e36bd94fa`) al implementar el bloque `catala`.

```catala-metadata
declaration structure MurciaSchoolMaterialsDescendant:
  # Art. 1.Ocho.6: «El importe de la deducción deberá minorarse, por cada descendiente, en
  # la cantidad correspondiente a las becas y ayudas obtenidas en el período impositivo
  # procedentes de la Comunidad Autónoma de la Región de Murcia o de cualquier otra
  # Administración Pública» que cubran esos gastos.
  data scholarship_amount content money

declaration scope MurciaSchoolMaterialsDeduction:
  # Art. 1.Ocho.2: «El importe de la deducción será de 120 euros por cada descendiente».
  # Art. 1.Ocho.5: solo cuentan los descendientes que den derecho al mínimo por
  # descendientes del art. 58 LIRPF. Un elemento por descendiente, porque la minoración por
  # becas es por descendiente (ADR 004 §8).
  input descendants content list of MurciaSchoolMaterialsDescendant
  # Art. 1.Ocho.3: la suma de las bases imponibles no puede superar 20.000 euros en
  # individual y 40.000 en conjunta para las familias no numerosas, ni 33.000 y 53.000 para
  # las familias numerosas.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input large_family_title content boolean
  # Art. 1.Ocho.4: «Cuando exista más de un declarante con derecho a la aplicación de la
  # deducción, el importe de la misma se prorrateará por partes iguales en la declaración de
  # cada uno de ellos». El Manual 2025 añade que si uno de ellos no presenta declaración por
  # no estar obligado, el otro puede aplicarla en su totalidad (duda D-7).
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_per_descendant content money
  internal amount_per_descendant content list of decimal
  internal income_limit_met content boolean
  output school_materials_deduction content money
```
