> Module Murcia_housing_deductions
> Using Fiscal_types

# W2-MU-02 — Deducciones por adquisición de vivienda habitual: jóvenes de hasta 40 años y familias numerosas

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-02`; artículos: Murcia 1.Uno, Murcia 1.Quince). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `fdc3180f9fb7c16201e6a255e58debcf9f08f39b816a3a53fb9358a9e28003f5`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration MurciaLargeFamilyCategory:
  -- General
  -- Special

declaration scope MurciaHousingInvestmentDeduction:
  # Art. 1.Uno.1: «una deducción por inversión en vivienda habitual del 5 por 100 sobre la
  # base de deducción», con residencia habitual en la Región de Murcia, edad igual o
  # inferior a 40 años en el momento del devengo y base imponible inferior a 40.000 euros,
  # siempre que la base imponible del ahorro no supere los 1.800 euros.
  input housing_investment_amounts content money
  # Art. 1.Uno.6: la base máxima es el «importe anual establecido como límite para la
  # deducción de vivienda habitual contemplada en la normativa estatal» (9.040 euros, el
  # límite del art. 68.1 LIRPF en la redacción vigente a 31 de diciembre de 2012, Manual
  # 2025, duda D-14) minorado en las cantidades que constituyan base de la deducción
  # estatal, sin que la diferencia pueda ser negativa.
  input state_housing_deduction_base content money
  # Art. 1.Uno.1 y art. 61.3.ª LIRPF: la edad se mide en la fecha de devengo. El llamador
  # entrega la fecha de nacimiento de quien cumple el requisito.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 1.Uno.1: bases imponibles general y del ahorro para el doble límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 1.Uno.6, párrafo segundo: el importe de la deducción no podrá superar los 300
  # euros anuales, «tanto en tributación individual como en conjunta» (Manual 2025).
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction_base content money
  internal maximum_deduction content money
  internal coefficient content decimal
  output housing_investment_deduction content money

declaration scope MurciaLargeFamilyHousingDeduction:
  # Art. 1.Quince.1: deducción del 10 por 100 de la cantidad destinada a la adquisición de
  # una nueva vivienda habitual para las familias numerosas de categoría general y del 15
  # por 100 para las de categoría especial.
  input housing_acquisition_amounts content money
  input large_family_category content MurciaLargeFamilyCategory
  # Art. 1.Quince.2: «La base máxima de la deducción es de 5.000 euros anuales».
  # Art. 1.Quince.3: se puede aplicar «por un período máximo de quince años»; el período es
  # precondición del llamador y no se modela.
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output large_family_housing_deduction content money
```
