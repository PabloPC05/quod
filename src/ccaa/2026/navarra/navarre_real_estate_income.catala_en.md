> Module Navarre_real_estate_income

# W2-NA-10 — Capital inmobiliario: rendimiento íntegro, neto, reducciones y usufructo (arts. 24, 25 y 26)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-10`; artículos: CCAA_NAVARRA 24, CCAA_NAVARRA 25, CCAA_NAVARRA 26). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a81f87257ec405b3c829b1f7a68d4d7a24c4debb7885b9f8ed31aa1536287c72`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreRealEstateIncome:
  # Art. 24: todo lo satisfecho por el arrendatario, excluido el IVA.
  input rent_amount content money
  input amounts_paid_by_tenant content money
  input vat_amount content money
  # Art. 25.1: gastos necesarios y deterioro, sin que el total exceda de los rendimientos
  # íntegros de cada bien; el exceso se deduce en los cuatro años siguientes.
  input necessary_expenses content money
  input depreciation content money
  input excess_expenses_from_prior_years content money
  # Art. 25.2: 70 % si el arrendamiento está intermediado por la sociedad pública, 90 % en
  # zona de mercado residencial tensionado y 50 % en vivienda permanente tensionada.
  input housing_intermediated_by_public_company content boolean
  input tensioned_residential_market_zone content boolean
  input permanent_housing_lease content boolean
  # Art. 25.3: reducción del 30 % por irregularidad, con el tope de 300.000 euros.
  input irregular_rental_income content money
  input income_collected_in_installments content boolean
  # Art. 26: usufructo a favor de cónyuge, pareja estable o parientes hasta tercer grado.
  input usufruct_value_for_inheritance_tax content money
  input related_party_degree content integer
  internal gross_amount content decimal
  internal housing_reduction_rate content decimal
  internal irregular_reduction content decimal
  output gross_rental_income content money
  output net_real_estate_income content money
  output excess_expenses_to_carry_forward content money
```
