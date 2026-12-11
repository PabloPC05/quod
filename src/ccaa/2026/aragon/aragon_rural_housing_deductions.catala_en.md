> Module Aragon_rural_housing_deductions
> Using Fiscal_types

# W2-AR-06 — Deducciones por vivienda habitual de víctimas del terrorismo y en núcleos rurales o análogos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-06`; artículos: Aragón 110-7, Aragón 110-10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `98e2b1365179646d384030b5f407920a84229f99b10be936bf5770f3c9938e58`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AragonTerrorismVictimHousingDeduction:
  # Art. 110-7.1: 3 % de las cantidades satisfechas por la adquisición de una vivienda nueva
  # situada en Aragón, acogida a protección pública y destinada a primera residencia habitual.
  input eligible_housing_purchase_amount content money
  # Art. 110-7.1: condición de víctima del terrorismo o, en su defecto y por ese orden, cónyuge,
  # pareja de hecho o hijos convivientes, y destino a primera residencia habitual.
  input victim_or_preferential_claimant content boolean
  input protected_new_housing_for_primary_residence content boolean
  # Art. 110-7.2: la «base de deducción y su límite máximo» son los del art. 68.1 LIRPF vigente
  # a 31 de diciembre de 2012: base máxima de 9.040 euros anuales.
  internal coefficient content decimal
  internal maximum_deduction_base content money
  internal eligible_base content money
  output terrorism_victim_housing_deduction content money

declaration scope AragonRuralHousingDeduction:
  # Art. 110-10.1: 5 % de las cantidades satisfechas por la adquisición o rehabilitación de la
  # vivienda habitual en núcleos rurales o análogos.
  input eligible_housing_amount content money
  # Art. 110-10.1.a): residencia habitual en Aragón y menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 110-10.1.b) y c): primera vivienda y vivienda situada en el municipio, entidad local
  # menor o entidad singular de población que cumple el requisito.
  input first_home content boolean
  input located_in_rural_nucleus content boolean
  # Art. 110-10.1.d): suma de las bases imponibles general y del ahorro menos el mínimo por
  # contribuyente y el mínimo por descendientes.
  input general_tax_base content money
  input savings_tax_base content money
  input taxpayer_personal_allowance content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 160-2.5: el porcentaje pasa al 7,5 por 100 con el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction_base content money
  internal eligible_base content money
  output rural_housing_deduction content money
```
