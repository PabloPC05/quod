> Module Navarre_care_deduction
> Using Fiscal_types

# W2-NA-31 — Deducción por cuidado de descendientes, ascendientes y personas discapacitadas (art. 62.9.c)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-31`; artículos: CCAA_NAVARRA 62.9.c). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `514e7f102f1c81d933254e542832f751289d09680ad8970d9a379a047e1dfcd9`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreCareContributionsDeduction:
  # Art. 62.9.c): 75 por 100 de las cotizaciones a la Seguridad Social a cargo de la persona
  # empleadora de personas que trabajen en el hogar familiar.
  input employer_social_security_contributions content money
  # Art. 62.9.c).a’): descendientes menores de dieciséis años.
  input cared_person_completed_age content integer
  input cared_person_is_descendant content boolean
  # Art. 62.9.c).b’): personas que generen el mínimo familiar de las letras a’) o c’).
  input cared_person_gives_right_to_family_minimum content boolean
  # Art. 62.9.c), párrafo segundo: cuidado del propio sujeto pasivo desde 65 años o con
  # discapacidad igual o superior al 65 por 100.
  input taxpayer_completed_age content integer
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  internal care_rate content decimal
  output care_deduction content money
  output cared_person_qualifies content boolean
```
