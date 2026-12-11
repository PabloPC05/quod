> Module CastileLaMancha_rural_residence_deduction
> Using Fiscal_types

# W2-CM-10 — Deducción por residencia habitual en zonas rurales (art. 12 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-10`; artículos: Castilla-La Mancha 12 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7b9713bb87c5b15bf05f5b0a2cd2532b3433ab2f85b9bf4bbab8b9903fb5b36e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaRuralResidenceDeduction:
  # Art. 12 bis.1: la deducción es un porcentaje de la cuota íntegra autonómica que depende de la
  # zona de despoblación y de la población del municipio de residencia habitual (padrón a 1 de
  # enero del año de devengo, párrafo final del art. 9.2 por remisión del art. 12 bis).
  input municipality_population content integer
  # Art. 12 bis.1.a) a c): zonas de intensa despoblación y de extrema despoblación (art. 12 de la
  # Ley 2/2021) y zonas en riesgo de despoblación (art. 13 de la misma ley). Exactamente una de
  # las tres es cierta: la clasificación es del llamador.
  input intense_depopulation_zone content boolean
  input extreme_depopulation_zone content boolean
  input depopulation_risk_zone content boolean
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se aplica el porcentaje (Manual de
  # Renta 2025: «El 20 por 100 de la cuota íntegra autonómica, si el municipio tiene una
  # población inferior a 2.000 habitantes»).
  input regional_gross_tax content money
  # Manual de Renta 2025: en tributación conjunta, cuando un cónyuge reside en una zona que
  # origina derecho y el otro no, o cuando residen en zonas rurales diferentes, la deducción es
  # la suma de las que correspondan a cada contribuyente. $0 cuando ambos residen en la misma
  # zona, porque entonces la deducción se calcula una sola vez sobre la cuota de la declaración.
  input joint_filing_other_spouse_deduction content money
  internal deduction_percentage content decimal
  internal own_deduction content money
  output rural_residence_deduction content money
```
