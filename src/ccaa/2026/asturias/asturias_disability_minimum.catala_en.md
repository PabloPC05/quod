> Module Asturias_disability_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-AS-04 — Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quinquies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-04`; artículos: Asturias 2 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `53c874f6834f2f39cb80419c935a4b4d8875edd32916155887f1492c2f2fc177`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasDisabilityMinimum:
  # Art. 2 quinquies.1: el mínimo por discapacidad es la suma del mínimo por discapacidad
  # del contribuyente y del de ascendientes y descendientes. Art. 2 quinquies.2: 3.300 euros
  # anuales, 9.900 desde el 65 por ciento, y 3.300 euros más en concepto de gastos de
  # asistencia. Art. 2 quinquies.3: las mismas cuantías por cada ascendiente o descendiente
  # con discapacidad que genere derecho al mínimo de los arts. 58 y 59 LIRPF. Art. 2
  # quinquies.4: es persona con discapacidad quien acredita un grado igual o superior al
  # 33 por ciento, que es `Fiscal_types.DisabilityLevel` distinto de `None`.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_requires_assistance_or_reduced_mobility content boolean
  # Precondición del llamador: las listas llegan ya filtradas por los arts. 2 ter y 2
  # quater —solo quienes generan derecho al mínimo por descendientes o ascendientes—, que
  # es lo que exige el art. 2 quinquies.3.
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal taxpayer_amount content decimal
  internal taxpayer_assistance_increase content decimal
  internal relative_amounts content list of decimal
  output regional_disability_allowance content money
```
