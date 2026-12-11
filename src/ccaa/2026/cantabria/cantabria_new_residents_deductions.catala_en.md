> Module Cantabria_new_residents_deductions
> Using Fiscal_types

# W2-CB-16 — Deducción por inversiones de nuevos contribuyentes procedentes del extranjero y deducción por gastos de desplazamiento de nuevos residentes (arts. 2.15 y 2.16)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-16`; artículos: Cantabria 2.15, Cantabria 2.16). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7dd29a1d6e09319f3fb325339242b5f0e682eccfbf741c7e492ad391843f585d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaForeignNewTaxpayerInvestmentDeduction:
  # Art. 2.15.1: «podrán aplicar una deducción del 20 % del valor de adquisición, incluyendo los
  # gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido
  # satisfechos por el adquirente», en bienes inmuebles no destinados a vivienda o vivienda
  # turística y en determinados valores. Redacción del art. 2.Cinco de la Ley 5/2026.
  input acquired_assets_value content money
  # Art. 2.15.2 y 2.15.4: requisitos del contribuyente —no residente que adquiere la condición de
  # contribuyente del IRPF en Cantabria desde el 1 de enero de 2025, sin residencia en España en
  # los cinco años anteriores, con mantenimiento de la condición y de la inversión durante seis
  # años— y de la inversión, acreditados.
  input requirements_met content boolean
  internal deduction_amount content decimal
  output foreign_new_taxpayer_investment_deduction content money

declaration scope CantabriaNewResidentRelocationDeduction:
  # Art. 2.16.4.a): «Con carácter general, el 10 por 100 de los gastos que se generen para el
  # contribuyente como consecuencia del traslado de su domicilio fiscal a Cantabria con un máximo
  # anual de 1000 euros»; letra b): «Cuando el traslado sea por motivos laborales [...] el 25 por
  # 100 % de los gastos [...] hasta un máximo de 1500 euros».
  input relocation_expenses_paid content money
  input relocation_for_employment_reasons content boolean
  # Art. 2.16.1: traslado desde otra Comunidad Autónoma —o desde Ceuta y Melilla, no desde el
  # extranjero—, sin residencia en Cantabria en los cuatro años anteriores y con mantenimiento de
  # la residencia tres años, acreditados.
  input requirements_met content boolean
  internal applicable_percentage content decimal
  internal applicable_cap content money
  internal deduction_before_cap content decimal
  output new_resident_relocation_deduction content money
```
