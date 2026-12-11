> Module Aragon_dependent_care_deduction
> Using Fiscal_types

# W2-AR-04 — Deducción por el cuidado de personas dependientes

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-04`; artículos: Aragón 110-5). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ef1753ea98d7cf6cb3eebf168d9c6f379e2c8e0eab7b6f12b7480c0b65c9cc57`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AragonDependentPerson:
  # Art. 110-5.b): rentas anuales de la persona dependiente, excluidas las exentas (8.000 euros).
  data annual_income_excluding_exempt content money
  # Art. 110-5, párrafo primero: convivencia con el contribuyente al menos durante la mitad del
  # período impositivo, expresada en meses ya contados por el llamador.
  data cohabitation_months content integer
  # Art. 110-5.d): contribuyentes con derecho a la deducción por esa misma persona, que la
  # prorratean por partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonDependentCareDeduction:
  # Art. 110-5: solo llegan las personas dependientes del apartado a) cuya deducción
  # corresponde a este contribuyente tras la prelación por grado de parentesco del apartado d).
  # El importe es por persona: cada una aporta 150 euros (300 con el régimen de fiscalidad
  # diferenciada del art. 160-2.4), prorrateados entre los contribuyentes con derecho a esa
  # persona, y el total es la suma de los sumandos (ADR 006 §1).
  input dependents content list of AragonDependentPerson
  # Art. 110-5.c): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  # Arts. 57 y 58 LIRPF: mínimo del contribuyente y mínimo por descendientes (casillas [0511] y
  # [0513] del Manual).
  input taxpayer_personal_allowance content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 160-2.4: 300 euros con el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal income_limit_met content boolean
  internal deduction_per_dependent content money
  output dependent_care_deduction content money
```
