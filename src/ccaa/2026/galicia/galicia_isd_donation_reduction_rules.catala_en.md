> Module Galicia_isd_donation_reduction_rules

# W5-ISD-GA-01 — Reducciones gallegas de la donación: naturaleza propia, incompatibilidades y base sobre la que se aplica el porcentaje

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-GA-01`; artículos: Galicia 8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0d7f379bed754d6dc2d04b273b048a877c5acc84dc6d19a7f5a7b68dee14a971`) al implementar el bloque `catala`.

```catala-metadata
# Art. 8, apartados Uno y Dos, del Decreto Legislativo 1/2011 (Galicia): naturaleza propia de
# las reducciones de la donación, incompatibilidades y base sobre la que se aplica el porcentaje.
declaration scope GaliciaIsdDonationReductionRules:
  # Art. 8.Uno: «Las reducciones contempladas en este artículo son propias de la comunidad
  # autónoma, siendo incompatibles, para una misma adquisición, entre sí y con la aplicación de
  # las reducciones reguladas en la Ley 29/1987, de 18 de diciembre, del impuesto sobre
  # sucesiones y donaciones, o con las consideradas en leyes especiales en relación con este
  # impuesto siempre que hubiesen sido establecidas en consideración a la naturaleza del bien
  # objeto de aquellas».
  input state_reduction_based_on_asset_nature content boolean
  # Art. 8.Dos.1: «Las reducciones contempladas en este artículo no se aplicarán de oficio,
  # habiendo de solicitarse por el sujeto pasivo/contribuyente conforme a lo establecido en el
  # artículo 23 de la presente ley».
  input reduction_requested_by_taxpayer content boolean
  # Art. 8.Dos.2: «El porcentaje de reducción se aplicará sobre el resultado de deducir del
  # valor del bien o derecho el importe de las cargas y gravámenes que contempla el artículo 12
  # de la Ley 29/1987 [...] así como la parte proporcional del importe de las deudas que sean
  # deducibles de acuerdo con el artículo 17 de la misma ley».
  input asset_or_right_value content money
  input charges_and_encumbrances_amount content money
  input proportional_deductible_debts_amount content money
  internal reduction_base_before_floor content money
  output regional_reductions_available content boolean
  output reduction_base content money
```
