> Module LaRioja_rural_and_disability_works_deductions
> Using Fiscal_types

# W2-LR-15 — Deducciones transitorias por segunda vivienda en el medio rural y por obras de adecuación de la vivienda habitual para personas con discapacidad (DT 1.ª c y d, DT 2.ª)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-15`; artículos: La Rioja DT 1.ª c), La Rioja DT 1.ª d), La Rioja DT 2.ª). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5b97abd21b77ff8dfc1448ddb767fb92b6d8000e21645ca6e6657c2b18a4071b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaRuralSecondHomeDeduction:
  # Disposición transitoria primera c) de la Ley 10/2017: «podrán deducir el 8 % de las cantidades
  # invertidas durante el ejercicio para tal fin, con el límite anual de 450,76 euros. De esta
  # deducción solo podrá beneficiarse una única vivienda distinta de la habitual por
  # contribuyente».
  input amounts_invested content money
  # Disposición transitoria segunda 2: «La base máxima anual de las deducciones autonómicas para
  # adquisición de vivienda y de segunda vivienda en el medio rural, reguladas en las letras b) y
  # c) de la disposición transitoria primera, vendrá constituida por el importe resultante de
  # minorar la cantidad de 9.040 euros en aquellas cantidades que constituyan para el
  # contribuyente la base de la deducción por inversión en vivienda habitual contemplada en la
  # disposición transitoria decimoctava de la Ley 35/2006».
  input state_home_investment_deduction_base content money
  internal maximum_base content money
  internal deduction_base content money
  output rural_second_home_deduction content money

declaration scope LaRiojaDisabilityHomeWorksDeduction:
  # Disposición transitoria primera d): «Las personas con discapacidad con residencia habitual ...
  # podrán deducir el 15 % de las cantidades satisfechas en obras de adecuación de aquella
  # vivienda que, radicando en la Comunidad Autónoma de La Rioja, constituya o vaya a constituir
  # su residencia habitual».
  input amounts_satisfied content money
  # Disposición transitoria segunda 3: «La base máxima anual conjunta de las deducciones por
  # rehabilitación de vivienda habitual y por obras de adecuación de vivienda habitual para
  # personas con discapacidad, reguladas en las letras a) y d) de la disposición transitoria
  # primera, se establece en 9.040 euros»: base ya consumida por la letra a) (W2-LR-14).
  input transitional_rehabilitation_deduction_base content money
  internal maximum_base content money
  internal deduction_base content money
  output disability_home_works_deduction content money
```
