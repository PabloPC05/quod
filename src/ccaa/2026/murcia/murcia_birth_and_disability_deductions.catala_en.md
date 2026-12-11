> Module Murcia_birth_and_disability_deductions
> Using Fiscal_types

# W2-MU-11 — Deducciones por nacimiento o adopción y para contribuyentes con discapacidad

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-11`; artículos: Murcia 1.Nueve, Murcia 1.Diez). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c1120387b034bfe9b4de120a1b83e7b691288c2757cb8692dea7c6e9bda27f23`) al implementar el bloque `catala`.

```catala-metadata
declaration scope MurciaBirthOrAdoptionDeduction:
  # Art. 1.Nueve.1: «100 euros si se trata del primer hijo», «200 euros si se trata del
  # segundo hijo» y «300 euros si se trata del tercer hijo o sucesivos», por cada hijo
  # nacido o adoptado en el período impositivo. El orden es el del número de hijos
  # preexistentes (art. 1.Nueve.4 y Manual 2025).
  input child_birth_order content integer
  # Art. 1.Nueve.2: «la suma de la base imponible general y de la base imponible del ahorro
  # no supere la cantidad de 30.000 euros, en declaraciones individuales, y 50.000 euros en
  # declaraciones conjuntas».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Nueve.3: el importe «se practicará por mitad en la declaración de cada uno de los
  # progenitores o adoptantes, salvo que estos tributen presentando una única declaración
  # conjunta». El Manual 2025 precisa que si uno de ellos no cumple el límite de base
  # imponible, el importe íntegro lo aplica el otro (duda D-4): el número de declarantes con
  # derecho lo aporta el llamador.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output birth_or_adoption_deduction content money

declaration scope MurciaTaxpayerDisabilityDeduction:
  # Art. 1.Diez.1: «Los contribuyentes que tengan acreditado un grado de discapacidad igual
  # o superior al 33 % tendrán derecho a aplicar [...] una deducción de 150 euros».
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 1.Diez.2: «cuando la suma de las bases imponibles general y del ahorro no sea
  # superior a 40.000 euros, ya sea tributación individual o conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output taxpayer_disability_deduction content money
```
