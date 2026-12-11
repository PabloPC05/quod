> Module Andalucia_education_deduction
> Using Fiscal_types

# W2-AN-06 — Deducción por gastos educativos de idiomas e informática

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-06`; artículos: Andalucía 15). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `69dd1ecaa044a308ad124a38416851cd69d0eef14802f31c8416f0701b124587`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AndaluciaEducationExpensesDeduction:
  # Art. 15.1: 15 % de las cantidades satisfechas en el período por gastos de enseñanza
  # escolar o extraescolar de idiomas, de informática o de ambas, con un máximo de 150
  # euros anuales por cada descendiente. Un elemento por descendiente con derecho al
  # mínimo por descendientes (art. 15.3) y por el gasto que este declarante ha satisfecho
  # (art. 15.5), porque el tope es por descendiente (ADR 004 §8).
  input descendant_education_expenses content list of money
  # Art. 15.4: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction_per_descendant content money
  # Cada sumando se acota en $0 y en su tope antes de sumar (ADR 003 §4.1 y §3.d.1).
  internal deduction_per_descendant content list of money
  output education_expenses_deduction content money
```
