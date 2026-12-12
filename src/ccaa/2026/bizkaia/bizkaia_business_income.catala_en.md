> Module Bizkaia_business_income
> Using Fiscal_types

# W2-BI-05 — Actividades económicas: reglas generales, rentas irregulares, reducción por inicio y elementos afectos (arts. 25 y 26)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-05`; artículos: Bizkaia 25, Bizkaia 26). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `ece4ff791770dfd6c8da9d38e4d4c0b95470583080da7432f69b90036e55798d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaBusinessIncome:
  # Art. 25.1.b): modalidad simplificada si el volumen de operaciones del año anterior no supera
  # 600.000 euros (no se aplica a las actividades agrícolas, ganaderas, forestales y de pesca).
  input volume_of_operations_previous_year content money
  input primary_sector_activity content boolean
  # Art. 25.4: rentas irregulares de la actividad, 60 % / 50 % y tope de 300.000 euros anuales.
  input business_income_items content list of BizkaiaBusinessIncomeItem
  # Art. 25.5: reducción por inicio de actividad, 10 % y 15 % si es mujer.
  input taxpayer_is_woman content boolean
  input first_positive_period_ordinal content integer
  input more_than_half_of_income_from_former_employer content boolean
  internal irregular_business_share content decimal
  internal taxable_business_income content money
  output net_business_income content money
  output simplified_modality_applicable content boolean

declaration enumeration BizkaiaBusinessIncomeKind:
  -- OrdinaryBusinessIncome
  -- IrregularBusinessIncome

declaration structure BizkaiaBusinessIncomeItem:
  data kind content BizkaiaBusinessIncomeKind
  data net_amount content money
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean

declaration scope BizkaiaAffectedAssets:
  # Art. 26.4: la desafectación no altera el patrimonio y fija los valores del art. 26.4.a) y b);
  # art. 26.5: los tres años de permanencia para la afectación y la desafectación.
  input asset_acquisition_value content money
  input accumulated_depreciation content money
  input normal_estimation_modality content boolean
  input years_since_affectation content integer
  input reinvested_in_new_assets content boolean
  output asset_book_value content money
```
