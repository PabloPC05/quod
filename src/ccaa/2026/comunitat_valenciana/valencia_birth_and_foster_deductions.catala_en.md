> Module Valencia_birth_and_foster_deductions
> Using Fiscal_types

# W2-CV-04 — Deducciones por nacimiento, adopción, acogimiento y delegación de guarda (art. 4.Uno.a)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-04`; artículos: Valencia 4.Uno.a). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e0804731bcd070e143f397b44e896531f87a2cee1b325e9bbe272932dcebc77f`) al implementar el bloque `catala`.

```catala-metadata
declaration structure ValenciaFosteredMinor:
  # Art. 4.Uno.a).2: acogimiento familiar en cualquiera de sus modalidades o delegación de guarda
  # con fines de adopción. `days_in_period` son los días de la situación dentro del período
  # impositivo, que prorratean la cantidad cuando la duración es inferior a la del período.
  data days_in_period content integer
  data kept_more_than_183_days content boolean
  data adopted_within_period content boolean
  data position_among_fostered_minors content integer

declaration scope ValenciaBirthOrAdoptionDeduction:
  # Art. 4.Uno.a).1: «600 euros si se trata del primero», «750 euros si se trata del segundo»,
  # «900 euros si se trata del tercero y sucesivos», «por cada hijo o hija nacido o adoptado» y
  # «Esta deducción podrá ser aplicada también en los dos ejercicios posteriores al del
  # nacimiento o adopción». 0 es el período del nacimiento o adopción; 1 y 2, los dos siguientes.
  input periods_since_birth_or_adoption content integer
  input child_position_among_qualifying_children content integer
  input general_income_limit_met content boolean
  # Art. 4.Cinco.1: el importe se multiplica por la minoración proporcional.
  input deduction_amount_coefficient content decimal
  # «Cuando más de un contribuyente declarante tenga derecho a la aplicación de las deducciones
  # a las que se refiere esta letra a), su importe respectivo se prorrateará entre ellos por
  # partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money

declaration scope ValenciaFosterCareDeduction:
  # Art. 4.Uno.a).2: 600, 750 y 900 euros según la posición del menor acogido o guardado; «Para
  # que puedan aplicarse los importes de las letras b) y c) anteriores será necesario que la
  # primera y sucesivas personas computadas hayan permanecido acogidas o guardadas por el
  # contribuyente durante más de ciento ochenta y tres días del período impositivo».
  input fostered_minors content list of ValenciaFosteredMinor
  # «se prorrateará dicha cantidad en función del número de días de duración dentro del período
  # impositivo». Precondición: > 0.
  input period_days content integer
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  internal fostered_minor_amounts content list of decimal
  output foster_care_deduction content money
```
