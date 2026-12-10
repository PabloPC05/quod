> Module Madrid_disability_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-M-04 — Mínimo por discapacidad del contribuyente, ascendientes y descendientes (art. 2 quater)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-04`; artículos: CCAA_MADRID 2 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope MadridDisabilityAllowance:
  # Art. 2 quater a) y b): 3.219,81 euros anuales, 9.659,44 euros desde el 65 %
  # y un aumento de 3.219,81 euros por gastos de asistencia.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input taxpayer_requires_assistance_or_reduced_mobility content boolean
  # Art. 2 quater c) y d): por cada ascendiente o descendiente con discapacidad.
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal taxpayer_amount content decimal
  internal taxpayer_assistance_increase content decimal
  internal relative_amounts content list of decimal
  output regional_disability_allowance content money
```
