> Module Extremadura_care_deductions
> Using Fiscal_types

# W2-EX-04 — Deducciones por cuidado de familiares con discapacidad y por cuidado de hijos menores de hasta 14 años

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-04`; artículos: Extremadura 5, Extremadura 6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b1b566a815f68b3defdb7c2020168e4ae84620c5b3b6e680d99230849f64f097`) al implementar el bloque `catala`.

```catala-metadata
declaration structure ExtremaduraDisabledRelative:
  # Art. 5.1: ascendiente o descendiente con un grado de discapacidad igual o superior al 65 %,
  # judicialmente incapacitado o con curatela representativa establecida.
  data disability_level content Fiscal_types.DisabilityLevel
  data judicial_incapacitation_or_representative_curatorship content boolean
  # Art. 5.1.a): convivencia ininterrumpida con el contribuyente al menos durante la mitad del
  # período impositivo.
  data cohabitation_at_least_half_period content boolean
  # Art. 5.1.c): renta general y del ahorro del familiar, incluidas las exentas, y ausencia de
  # obligación legal de presentar declaración por el Impuesto sobre el Patrimonio.
  data relative_income content money
  data patrimony_return_filing_obligation content boolean
  # Art. 5.2: evaluado por los servicios sociales y reconocido el derecho a una ayuda a la
  # dependencia que a 31 de diciembre aún no se percibe efectivamente.
  data dependency_assistance_pending_payment content boolean
  # Art. 5.1.a): contribuyentes con derecho a la deducción respecto de una misma persona, entre
  # los que el importe se prorratea por partes iguales.
  data taxpayers_sharing_deduction content integer

declaration scope ExtremaduraDisabledRelativeCareDeduction:
  # Art. 5.1: 150 euros por cada ascendiente o descendiente con discapacidad. Art. 5.2: 220
  # euros cuando se ha reconocido el derecho a una ayuda a la dependencia que aún no se percibe.
  input disabled_relatives content list of ExtremaduraDisabledRelative
  # Art. 5.1.c): doble del indicador público de renta de efectos múltiples del ejercicio,
  # incluidas las rentas exentas (el IPREM no está en sources/: entra como dato del llamador).
  input double_iprem content money
  # Art. 5.1.b) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal income_limit_met content boolean
  internal qualifying_relatives content list of ExtremaduraDisabledRelative
  internal amount_per_relative content list of money
  internal prorated_amounts content list of decimal
  output disabled_relative_care_deduction content money

declaration scope ExtremaduraChildCareDeduction:
  # Art. 6.1: 10 % de las cantidades satisfechas en el período por el cuidado de hijos menores
  # de hasta 14 años inclusive, con el límite máximo de 400 euros por unidad familiar.
  input child_care_expenses content money
  # El límite se agota por la unidad de convivencia: el Manual práctico de Renta 2025 («Por
  # cuidado de hijos menores de hasta 14 años inclusive», ejemplo) prorratea los 400 euros «en
  # función de las cantidades satisfechas por cada uno de los progenitores», así que el scope
  # necesita el gasto del conjunto además del de este declarante.
  input family_unit_child_care_expenses content money
  # Art. 6.1 a) a e): edad de los hijos a la fecha de devengo, alta de ambos progenitores en la
  # Seguridad Social o mutualidad, alta de la persona empleada del hogar o factura de la
  # guardería y derecho al mínimo por descendientes.
  input requirements_met content boolean
  # Art. 6.1.f) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction content money
  internal prorated_maximum_deduction content money
  output child_care_deduction content money
```
