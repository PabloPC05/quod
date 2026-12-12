> Module Bizkaia_protected_assets_and_rent_deductions
> Using Fiscal_types

# W2-BI-22 — Deducción por aportaciones al patrimonio protegido y por alquiler de vivienda habitual (arts. 85 y 86)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-22`; artículos: Bizkaia 85, Bizkaia 86). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `551e31d684d59fc02f4bbcbd51fd15a3ab33c888c4ca31b89a96309ebda84fd9`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaProtectedAssetsDeduction:
  # Art. 85: 30 % de las aportaciones al patrimonio protegido de la persona con discapacidad,
  # con el límite anual máximo de 3.000 euros.
  input contributions_to_protected_assets content money
  output protected_assets_deduction content money

declaration scope BizkaiaPrimaryResidenceRentDeduction:
  # Art. 86: 20 % con 1.600 euros de límite, o 35 % con 2.800 para los colectivos del apartado 2,
  # con el requisito de base liquidable del apartado 8 y la resta de subvenciones del apartado 3.
  # Art. 86.6: lo que se reparte es la deducción, pero el precepto mantiene «el porcentaje y el
  # límite ... según corresponda a cada uno de ellos»: el coeficiente se aplica a las cantidades
  # satisfechas y cada contribuyente acota después con su límite íntegro (duda D-15).
  input amounts_paid_for_rent content money
  input exempt_subsidies_for_rent content money
  input belongs_to_an_increased_percentage_collective content boolean
  input taxpayer_age content integer
  input disability_level content Fiscal_types.DisabilityLevel
  input general_taxable_base content money
  input savings_taxable_base content money
  # Art. 86.6: proporción de las cantidades satisfechas que corresponde a cada contribuyente.
  input judicially_shared_proration_coefficient content decimal
  output rent_deduction content money
```
