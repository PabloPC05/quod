> Module Valencia_school_materials_deduction
> Using Fiscal_types

# W2-CV-16 — Deducción por adquisición de material escolar (art. 4.Uno.v)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-16`; artículos: Valencia 4.Uno.v). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a17de683a44e5bdd5653d1caa056924cff0e1129e8e9b76f95fcf11441d48ccf`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaSchoolMaterialsDeduction:
  # Art. 4.Uno.v): «110 euros por hijo o hija o persona acogida o con delegación de guarda con
  # fines de adopción que, a la fecha del devengo del impuesto, se encuentre escolarizada en
  # educación primaria, educación secundaria obligatoria o en unidades de educación especial en un
  # centro público o privado concertado».
  input eligible_children_count content integer
  # Requisito 2: «Que el contribuyente se encuentre en situación de desempleo e inscrito como
  # demandante de empleo en un servicio público de empleo». «Cuando los padres, acogedores o
  # guardadores vivan juntos esta circunstancia podrá cumplirse por su pareja».
  input unemployed_and_registered content boolean
  # «El importe de esta deducción se prorrateará por el número de días del periodo impositivo en
  # los que se cumpla el requisito del anterior apartado 2». Precondición: > 0.
  input days_meeting_unemployment_requirement content integer
  input period_days content integer
  # «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción, su
  # importe se prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal sharing_share content decimal
  internal unemployment_days_share content decimal
  output school_materials_deduction content money
```
