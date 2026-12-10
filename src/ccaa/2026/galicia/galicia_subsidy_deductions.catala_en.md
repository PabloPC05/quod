> Module Galicia_subsidy_deductions

# W2-GA-13 — Deducción de subvenciones por incendios forestales, ELA y talidomida mediante los tipos medios de gravamen

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-13`; artículos: Galicia 5.Dieciséis, Galicia 5.Veinticuatro, Galicia 5.Veintiséis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `1cf13a01026435fb611f5774bd70a98e5090efdb8b40fc8b87c89131c91c4225`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaForestFireSubsidyDeduction:
  # Art. 5.Dieciséis: subvenciones del Decreto 76/2025 por los incendios forestales de
  # 2025 integradas en la base imponible general.
  input subsidy_deduction_base content money
  # Art. 5.Dieciséis, párrafo segundo: «el resultado de aplicar los tipos medios de
  # gravamen al importe de la subvención en la base liquidable». El tipo que corresponde
  # es el general autonómico (Galicia_scale, art. 74.2 LIRPF).
  input regional_general_average_tax_rate content optional of decimal
  output forest_fire_subsidy_deduction content money

declaration scope GaliciaAlsSubsidyDeduction:
  # Art. 5.Veinticuatro: ayudas públicas a personas con diagnóstico de esclerosis lateral
  # amiotrófica o con sus fenotipos, integradas en la base imponible general.
  input subsidy_deduction_base content money
  # Art. 5.Veinticuatro: «aplicar los tipos medios de gravamen al importe de la subvención
  # o ayuda pública en la base liquidable» (tipo medio general autonómico).
  input regional_general_average_tax_rate content optional of decimal
  output als_subsidy_deduction content money

declaration scope GaliciaThalidomideAidDeduction:
  # Art. 5.Veintiséis: ayuda pública a las personas afectadas por la talidomida en España
  # durante el período 1950-1985, integrada en la base imponible general.
  input subsidy_deduction_base content money
  # Art. 5.Veintiséis: «aplicar los tipos medios de gravamen al importe de la ayuda
  # pública en la base liquidable» (tipo medio general autonómico).
  input regional_general_average_tax_rate content optional of decimal
  output thalidomide_aid_deduction content money
```
