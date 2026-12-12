> Module Bizkaia_real_estate_income
> Using Fiscal_types

# W2-BI-07 — Capital inmobiliario: rendimiento íntegro, neto y bonificación por cada inmueble (arts. 30, 31 y 32)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-07`; artículos: Bizkaia 30, Bizkaia 31, Bizkaia 32). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `69dd7a468e275a8a6b042cd530754fad353ee40288ccc0de365076b11c497b6e`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaRealEstateUse:
  -- HousingNotInProgrammes
  -- HousingUnderUrbanLeaseAct
  -- HousingInPublicProgrammes
  -- HousingInTensionedMarketArea
  -- OtherRealEstate

declaration structure BizkaiaRealEstateItem:
  # Art. 30: rendimientos íntegros de cada inmueble; art. 32: gastos deducibles del apartado que
  # corresponda. Las subvenciones exentas se restan de la base en los apartados 1 a 5.
  data use content BizkaiaRealEstateUse
  data gross_income content money
  data financing_expenses content money
  data exempt_subsidies content money
  data credit_insurance_premiums content money
  data necessary_expenses content money
  data deterioration content money

declaration scope BizkaiaRealEstateIncome:
  # Art. 30.1 y 30.3: rendimientos irregulares del capital inmobiliario, 60 % / 50 %, tope de
  # 300.000 euros anuales y rentas de derechos reales de uso siempre al 100 %.
  input irregular_real_estate_items content list of BizkaiaRealEstateIncomeItem
  input real_estate_items content list of BizkaiaRealEstateItem
  internal irregular_real_estate_share content decimal
  output net_real_estate_income content money
  output real_estate_bonification content money

declaration enumeration BizkaiaRealEstateIncomeKind:
  -- OrdinaryRealEstateIncome
  -- IrregularRealEstateIncome
  -- RealRightOfUseIncome

declaration structure BizkaiaRealEstateIncomeItem:
  data kind content BizkaiaRealEstateIncomeKind
  data gross_amount content money
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean
```
