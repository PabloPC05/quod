> Module Murcia_transitional_housing_deductions
> Using Fiscal_types

# W2-MU-03 — Régimen transitorio de la deducción autonómica por inversión en vivienda habitual

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-03`; artículos: Murcia DT única, LIRPF 68.1, LIRPF 78). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8420064c201655a6005e4c3309c15f54b998023e0166b44de1df1b913a7454d0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaTransitionalHousingDeduction:
  # Disposición transitoria única.1: los contribuyentes que aplicaron las deducciones
  # autonómicas por adquisición o rehabilitación de vivienda habitual de los ejercicios
  # 1998, 1999 y 2000 «podrán aplicar una deducción del 2% de las cantidades satisfechas en
  # el ejercicio», que «será del 3% en el caso de contribuyentes cuya base imponible
  # general menos el mínimo personal y familiar sea inferior a 24.200 euros, siempre que la
  # base imponible del ahorro no supere 1.800 euros».
  input housing_investment_amounts content money
  input general_tax_base content money
  input savings_tax_base content money
  # Casilla [0519] de la declaración: mínimo personal y familiar del contribuyente.
  input state_personal_and_family_allowance content money
  # Disposición transitoria única.1: «siempre que, en el primer caso, se trate de viviendas
  # de nueva construcción» (hecho acreditado del llamador).
  input new_construction_housing content boolean
  internal general_base_after_allowance content money
  internal increased_rate_applies content boolean
  internal coefficient content decimal
  output transitional_housing_deduction content money

declaration scope MurciaPre2013HousingDeduction:
  # Disposición transitoria única.4: «La aplicación del tramo autonómico de la deducción por
  # inversión en vivienda habitual para los contribuyentes que hubiesen invertido en ésta
  # con anterioridad a 1 de enero de 2013, se realizará en los términos y condiciones que
  # establezca la normativa estatal reguladora del régimen transitorio aplicable a la citada
  # deducción». El tramo autonómico es el del art. 78 de la LIRPF en la redacción vigente a
  # 31 de diciembre de 2012 (instantánea LIRPF_35_2006_PRE2013): «Si la Comunidad Autónoma
  # no hubiese aprobado los porcentajes a que se refiere el apartado anterior, serán de
  # aplicación los siguientes: a) Con carácter general el 7,5 por ciento». El texto fijado de
  # Murcia no aprueba un porcentaje del tramo: la deducción del art. 1.Uno es propia y tiene
  # otros requisitos, así que rige el tipo subsidiario del art. 78.2.a) (ADR 006 §8).
  input housing_investment_amounts content money
  # Art. 68.1.1.º LIRPF en la redacción vigente a 31 de diciembre de 2012: «La base máxima
  # de esta deducción será de 9.040 euros anuales».
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output pre2013_housing_deduction content money
```
