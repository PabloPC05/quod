> Module Valencia_cultural_patronage_donations
> Using Fiscal_types

# W2-CV-14 — Donaciones al fomento del valenciano y al mecenazgo cultural, científico o deportivo, y tope del 30 % de la base liquidable (art. 4.Uno.r, 4.Uno.s, 4.Dos)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-14`; artículos: Valencia 4.Uno.r, Valencia 4.Uno.s, Valencia 4.Dos). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `52380d8a5374df8830b9745fee9124b01d4670e363dc2f044e5a90b00c4bb6ea`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaValencianLanguageDonationsDeduction:
  # Art. 4.Uno.r): «el 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto
  # del importe de las donaciones de importes dinerarios ... en favor de las siguientes
  # entidades» que fomentan el valenciano.
  input donation_amount content money
  input donations_base_limit content money
  internal deductible_donation content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output valencian_language_donations_deduction content money

declaration scope ValenciaCulturalPatronageDonationsDeduction:
  # Art. 4.Uno.s).1: «una deducción del 25 por ciento de las cuantías en que se valoren las
  # donaciones o los préstamos de uso o comodato efectuadas a proyectos o actividades culturales,
  # científicas o deportivas no profesionales declarados o considerados de interés social».
  input donation_or_loan_value content money
  # «No obstante, en el caso de que el contribuyente se aplique la deducción prevista en la letra
  # a) del apartado 3 del artículo 68 de la Ley 35/2006 ... los primeros 250 euros del valor de la
  # donación disfrutarán de una deducción del 20 por ciento».
  input state_article_68_3_a_deduction_applied content boolean
  # Número 3: «El valor determinado de acuerdo con lo dispuesto en el apartado anterior, tendrá
  # como límite máximo el valor normal en el mercado del bien o derecho transmitido».
  input arms_length_market_value content money
  input donations_base_limit content money
  internal deductible_value content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output cultural_patronage_donations_deduction content money

declaration scope ValenciaDonationsBaseLimit:
  # Art. 4.Dos, segundo inciso: «la base de las deducciones a las que se refieren los números 2 y
  # 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por
  # cien de la base liquidable del contribuyente».
  input general_taxable_base content money
  input savings_taxable_base content money
  internal combined_taxable_base content decimal
  output donations_base_limit content money
```
