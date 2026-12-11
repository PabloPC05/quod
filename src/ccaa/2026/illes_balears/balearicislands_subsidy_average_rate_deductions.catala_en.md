> Module BalearicIslands_subsidy_average_rate_deductions
> Using Fiscal_types

# W2-IB-06 — Deducciones por subvenciones y ayudas integradas en la base imponible general que se neutralizan con el tipo medio de gravamen autonómico

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-06`; artículos: Illes Balears 3 ter, Illes Balears 3 quinquies, Illes Balears 3 sexties). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f983817baa1f108040ca2992ba0598942fd5742b13dc3198678d7341eb06d43f`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsCivilProtectionEmergencyAidDeduction:
  # Art. 3 ter, párrafo primero: contribuyentes «que integren en la base imponible general
  # rendimientos correspondientes a subvenciones o ayudas públicas otorgadas por la comunidad
  # autónoma de las Illes Balears por razón de daños que lleven causa de emergencias ... hayan
  # sido declaradas por el Consejo de Ministros como zonas afectadas gravemente por una
  # emergencia de protección civil».
  input subsidy_included_in_regional_general_base content money
  # Art. 3 ter, párrafo segundo: «El importe de esta deducción será el resultado de aplicar el
  # tipo mediano de gravamen al importe de la subvención en la base liquidable». El Manual de
  # la AEAT lee «el tipo medio de gravamen»; entra como `optional of decimal` la salida
  # `regional_general_average_tax_rate` de BalearicIslandsGeneralScale (W2-IB-01), con
  # `Absent` cuando la base liquidable general es cero (ADR 003 §3.e.4).
  input regional_general_average_tax_rate content optional of decimal
  internal applicable_average_tax_rate content decimal
  output civil_protection_emergency_aid_deduction content money

declaration scope BalearicIslandsMiddleEastWarAidDeduction:
  # Art. 3 quinquies.1: «Los contribuyentes que integren en la base imponible general ... el
  # importe correspondiente a subvenciones o ayudas otorgadas por la Comunidad Autónoma de las
  # Illes Balears que tengan por objeto paliar el impacto provocado por la guerra en Oriente
  # Medio durante el año 2026 pueden aplicar una deducción en la cuota íntegra autonómica».
  input subsidy_included_in_regional_general_base content money
  # Art. 3 quinquies.1, párrafo segundo: «el resultado de aplicar el tipo medio de gravamen
  # autonómico sobre el importe de la subvención o ayuda integrado en la base liquidable
  # autonómica».
  input regional_general_average_tax_rate content optional of decimal
  # Art. 3 quinquies.2: si la ayuda forma parte de los rendimientos de actividades económicas,
  # la base es «la parte proporcional del rendimiento neto reducido que corresponda a la ayuda
  # o subvención respecto del total de ingresos íntegros».
  input includes_business_income content boolean
  input business_net_income content money
  input subsidy_share_of_gross_income content decimal
  # Total de ingresos íntegros de la actividad: denominador de la parte proporcional
  # (`zero_divisor_fields`).
  input total_gross_income content money
  internal applicable_average_tax_rate content decimal
  internal proportional_business_income content decimal
  internal deduction_base content decimal
  output middle_east_war_aid_deduction content money

declaration scope BalearicIslandsThalidomideAidDeduction:
  # Art. 3 sexties: «cuando el contribuyente integre en la base imponible general del impuesto
  # el importe correspondiente a la ayuda pública destinada a las personas afectadas por la
  # talidomida en España durante el periodo 1950-1985, podrá aplicar una deducción en la cuota
  # íntegra autonómica, consistente en el importe resultante de aplicar el tipo medio de
  # gravamen al importe de la ayuda pública a la base liquidable».
  input aid_included_in_regional_general_base content money
  input regional_general_average_tax_rate content optional of decimal
  internal applicable_average_tax_rate content decimal
  output thalidomide_aid_deduction content money
```
