> Module Andalucia_family_deductions
> Using Fiscal_types

# W2-AN-05 — Deducciones por familia monoparental (con ascendientes mayores de 75 años) y por familia numerosa

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-05`; artículos: Andalucía 13, Andalucía 14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `38478afa06552a0200d1e252a109f03996bd5e3f0b24fbb3ded53ae2bd3b2175`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaSingleParentFamilyDeduction:
  # Arts. 4 y 13.1: 100 euros para las madres o padres de familia monoparental a la
  # fecha de devengo.
  input single_parent_family content boolean
  # Art. 13.1, párrafo segundo: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.2: la deducción se incrementa adicionalmente en 100 euros por cada
  # ascendiente que conviva con la familia monoparental y genere el derecho al mínimo por
  # ascendientes mayores de 75 años (arts. 59 y 61 LIRPF).
  input cohabiting_ascendants_over_75_count content integer
  # Art. 13.3: reglas de prorrateo, convivencia y límites de la normativa estatal
  # (arts. 61 y 82 LIRPF): número de contribuyentes con derecho.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal base_amount content money
  internal ascendants_increment content money
  internal sharing_share content decimal
  output single_parent_family_deduction content money

declaration scope AndaluciaLargeFamilyDeduction:
  # Arts. 5.2 y 14.1: título de familia numerosa vigente a la fecha de devengo y
  # categoría; 200 euros si es general y 400 euros si es especial.
  input large_family_title content boolean
  input large_family_special_category content boolean
  # Art. 14.2: hermanos huérfanos en los supuestos de los párrafos d) y e) del art. 2.2
  # de la Ley 40/2003, de 18 de noviembre.
  input orphan_siblings_in_large_family content boolean
  # Art. 14.3: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 14.4: cuando sean varios los contribuyentes con derecho, partes iguales.
  input taxpayers_sharing_deduction content integer
  internal entitlement_met content boolean
  internal income_limit_met content boolean
  internal base_amount content money
  internal sharing_share content decimal
  output large_family_deduction content money
```
