> Module CastileLaMancha_birth_and_family_deductions
> Using Fiscal_types

# W2-CM-02 — Deducciones por nacimiento o adopción, familia numerosa y familia monoparental (arts. 1, 2 y 2 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-02`; artículos: Castilla-La Mancha 1, Castilla-La Mancha 2, Castilla-La Mancha 2 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2695798a531a78e794625bc05bec1183f01de9b525849b05c6b30c82b0dd972b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaBirthOrAdoptionDeduction:
  # Art. 1: por los hijos nacidos o adoptados en el período impositivo que generen el derecho
  # al mínimo por descendientes (arts. 58 y 61 LIRPF), 100 euros por un parto o adopción de un
  # hijo, 500 por dos hijos y 900 por tres o más. Lo que genera el derecho es el número de
  # hijos de cada parto y no el total de nacimientos del ejercicio (Manual de Renta 2025).
  input children_per_birth content list of integer
  # Art. 13.2: «la suma de la base imponible general y la del ahorro, casillas [0435] y [0460]
  # del contribuyente, no supere: 27.000 euros en tributación individual; 36.000 euros en
  # tributación conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: cuando otro contribuyente con derecho sobre los mismos
  # descendientes no cumpla el requisito del art. 13.2, «el importe de la deducción para los
  # demás contribuyentes quedará reducido a la proporción que resulte de la aplicación de las
  # normas para el prorrateo del mínimo por descendientes» (art. 61.1.ª LIRPF: partes iguales).
  # Fracción en [0, 1]; por defecto 1.
  input proration_share content decimal
  internal income_limit_met content boolean
  internal amount_per_birth content money
  internal birth_deduction_before_sharing content money
  output birth_or_adoption_deduction content money

declaration scope CastileLaManchaLargeFamilyDeduction:
  # Art. 2.1: título de familia numerosa vigente a la fecha de devengo (Ley 40/2003): 200 euros
  # en categoría general y 400 euros en categoría especial.
  input large_family_title content boolean
  input large_family_special_category content boolean
  # Art. 2.2: 300 y 900 euros, respectivamente, cuando algún cónyuge o descendiente al que sea
  # de aplicación el mínimo personal y familiar tenga acreditado un grado de discapacidad igual
  # o superior al 65 por ciento y genere el derecho al mínimo por discapacidad (art. 60 LIRPF).
  input family_member_with_disability_at_least_65 content boolean
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo por descendientes.
  input proration_share content decimal
  internal income_limit_met content boolean
  internal large_family_amount content money
  output large_family_deduction content money

declaration scope CastileLaManchaSingleParentFamilyDeduction:
  # Art. 2 bis.1: 200 euros para el padre o la madre que a la fecha de devengo forme parte de
  # una familia monoparental en el sentido del apartado 2 (hijas e hijos menores de edad, o
  # mayores con medidas de apoyo, que convivan y dependan económicamente de forma exclusiva,
  # con derecho a la totalidad del mínimo por descendientes y sin anualidades por alimentos) y
  # que no incurra en la exclusión del apartado 3.
  input single_parent_family content boolean
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo por descendientes.
  input proration_share content decimal
  internal income_limit_met content boolean
  internal single_parent_amount content money
  output single_parent_family_deduction content money
```
