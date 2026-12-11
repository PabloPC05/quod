> Module LaRioja_patronage_and_heritage_deductions
> Using Fiscal_types

# W2-LR-11 — Deducciones por mecenazgo y por el patrimonio histórico, con su límite conjunto y el del 30 % (art. 32.14, 32.15 y 32.16)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-11`; artículos: La Rioja 32.14, La Rioja 32.15, La Rioja 32.16). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `43958b51ac61c02680493ef9c7cedb425bbbba1159acdc3db55c3a8415fe86e7`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaPatronageDonationsDeduction:
  # Art. 32.14.a): «una deducción del 15 % de las cantidades donadas durante el ejercicio para la
  # promoción y estímulo de las actividades previstas en el artículo 1 de la Ley 3/2021, de 28 de
  # abril, de Mecenazgo de la Comunidad Autónoma de La Rioja, y recogidas en la Estrategia
  # Regional de Mecenazgo». Art. 32.14.b): «una deducción del 15 % de las cantidades donadas ...
  # para la investigación, conservación, restauración, rehabilitación, consolidación, difusión,
  # exposición y adquisición de bienes ubicados en el territorio de la Comunidad Autónoma de La
  # Rioja».
  input promotion_donations content money
  input heritage_donations content money
  # Art. 32.14.c): «Las deducciones previstas en las letras a) y b) de este apartado 14 tendrán un
  # límite conjunto de 500 euros anuales».
  internal promotion_donation_amount content decimal
  internal heritage_donation_amount content decimal
  internal joint_limit content money
  output promotion_donations_deduction content money
  output heritage_patronage_donations_deduction content money

declaration scope LaRiojaCulturalCompaniesDonationsDeduction:
  # Art. 32.14.d): «una deducción del 20 % de las cantidades donadas durante el ejercicio a
  # empresas culturales con fondos propios inferiores a 300.000 euros con domicilio fiscal en el
  # territorio de la Comunidad Autónoma de La Rioja»; «El límite de la deducción aplicable por
  # contribuyente será de 500 euros anuales».
  input donations_to_cultural_companies content money
  output cultural_companies_donations_deduction content money

declaration scope LaRiojaAuthorsCulturalGoodsDonationDeduction:
  # Art. 32.14.e): «Los autores y creadores de bienes culturales y sus herederos podrán deducirse
  # el 20 % del importe a que ascienda la valoración de los bienes culturales de calidad
  # garantizada que sean donados, o sobre los que se constituya un derecho real de usufructo o
  # depósito temporal sin contraprestación en favor de las instituciones culturales de la
  # Comunidad Autónoma de La Rioja»; límite de 500 euros anuales por contribuyente.
  input cultural_goods_valuation content money
  output authors_cultural_goods_donation_deduction content money

declaration scope LaRiojaHeritageConservationDeduction:
  # Art. 32.15: «una deducción del 15 % de las cantidades destinadas a investigación,
  # conservación, restauración, rehabilitación o consolidación de bienes que sean de su
  # titularidad en propiedad o en usufructo, que formen parte del patrimonio histórico de La
  # Rioja y que estén inscritos en el Registro General del Patrimonio Cultural, Histórico y
  # Artístico de La Rioja»; «El límite de la deducción aplicable por contribuyente será de 500
  # euros anuales».
  input conservation_amounts content money
  output heritage_conservation_deduction content money

declaration scope LaRiojaPatronageDeductionsLimit:
  # Art. 32.14.g): «La suma de las deducciones de este apartado 14 no podrá exceder, en ningún
  # caso, el límite del 30 % de la cuota íntegra autonómica del sujeto pasivo». Art. 32.16: «La
  # cuota líquida autonómica no podrá arrojar un resultado negativo como consecuencia del
  # resultado de las operaciones derivadas de la aplicación de las deducciones recogidas en los
  # apartados 14 y 15 de este artículo».
  input regional_gross_tax content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68».
  input article_68_2_to_68_5_deductions content money
  # Las demás deducciones autonómicas del ejercicio, ya resueltas por el llamador.
  input other_regional_deductions content list of money
  # Las deducciones de los apartados 14 y 15 que el contribuyente aplica; el tope del 30 % y el
  # suelo de la cuota líquida se aplican a esta lista.
  input patronage_and_heritage_deductions content list of money
  internal half_of_article_68_2_to_68_5_deductions content decimal
  internal available_net_tax_liability content decimal
  internal total_before_limit content decimal
  internal thirty_percent_limit content money
  output patronage_and_heritage_deductions_total content money
  output patronage_deductions_limit content money
```
