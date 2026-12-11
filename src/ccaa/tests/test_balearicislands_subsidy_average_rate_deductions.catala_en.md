> Using BalearicIslands_subsidy_average_rate_deductions

# Tests de frontera — W2-IB-06. Deducciones por subvenciones y ayudas mediante el tipo medio de gravamen autonómico

Los tres artículos del ticket —Illes Balears 3 ter, 3 quinquies y 3 sexties— no tienen umbrales en
dinero propios: la deducción es un solo producto del tipo medio de gravamen autonómico por el importe
de la subvención o ayuda integrada en la base liquidable, sin tope en euros ni límite de renta. Las
fronteras del backlog son, por tanto, dos: el suelo `$0` del importe integrado —probado en `$0` y en
`$0.01`— y el 100 % del tipo medio, que se prueba en `0.99`, `1.00` y `1.01` de fracción.

Las clases de entrada del ticket son dos. `negative_money`: un importe integrado negativo es un dato
fuera de dominio del llamador y la deducción, que es una minoración, se acota en `$0` (ADR 003 §4.1).
`zero_divisor`: el tipo medio `Absent` —base liquidable general cero, art. 74.2 LIRPF— deja la
deducción en `$0` sin inventar un tipo (ADR 003 §3.e.4), y el total de ingresos íntegros del
art. 3 quinquies.2 a `$0` deja la parte proporcional en cero sin dividir por cero.

Los importes esperados están calculados a mano desde los tres artículos, sin ejecutar el módulo: cada
uno es un producto único compuesto en `decimal` y convertido a céntimos una sola vez (ADR 003 §3.d.1).

## Artículo 3 ter. Subvenciones por declaración de zona afectada gravemente por una emergencia de protección civil

```catala
#[test]
declaration scope Test_W2IB06_Art3Ter_Tipo_Medio_Absent:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Tipo_Medio_Absent:
  # Sin base liquidable general no hay tipo medio autonómico (art. 74.2 LIRPF, ADR 003 §3.e.4):
  # no hay cuota íntegra autonómica sobre la que la subvención haya tributado y la deducción es $0.
  definition result.subsidy_included_in_regional_general_base equals $12,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.civil_protection_emergency_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Subvencion_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Subvencion_Cero:
  # Frontera del importe integrado en $0: $0.00 × 0,1850 = $0.00.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.civil_protection_emergency_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Subvencion_Un_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Subvencion_Un_Centimo:
  # Frontera del importe integrado en $0.01: 0,01 × 0,1850 = 0,00185 → $0.00 con un solo redondeo.
  definition result.subsidy_included_in_regional_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.civil_protection_emergency_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Subvencion_Negativa:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Subvencion_Negativa:
  # Un importe integrado negativo es un dato fuera de dominio del llamador y la deducción es una
  # minoración que nunca puede ser negativa (ADR 003 §4.1): −370,00 se acota en $0.
  definition result.subsidy_included_in_regional_general_base equals -$2,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.civil_protection_emergency_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Tipo_Medio_Noventa_Y_Nueve:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Tipo_Medio_Noventa_Y_Nueve:
  # Frontera del 100 % del tipo medio, por debajo: 1.000,00 × 0,9900 = 990,00.
  definition result.subsidy_included_in_regional_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.99
  assertion result.civil_protection_emergency_aid_deduction = $990.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Tipo_Medio_Cien:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Tipo_Medio_Cien:
  # Frontera del 100 % del tipo medio, en el límite: el tipo medio igual a la unidad deduce el
  # importe íntegro de la subvención integrada, 1.000,00 × 1,0000 = 1.000,00.
  definition result.subsidy_included_in_regional_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.0
  assertion result.civil_protection_emergency_aid_deduction = $1,000.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Tipo_Medio_Ciento_Uno:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Tipo_Medio_Ciento_Uno:
  # Frontera del 100 % del tipo medio, por encima: la fracción se acota en 1 (ADR 003 §3.e.2) y la
  # deducción no supera el importe íntegro de la ayuda, 1.000,00 y no 1.010,00.
  definition result.subsidy_included_in_regional_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.01
  assertion result.civil_protection_emergency_aid_deduction = $1,000.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Tipo_Medio_Tipico:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Tipo_Medio_Tipico:
  # Un tipo medio autonómico de 0,1850 sobre una subvención de 18.000,00 integrada en la base
  # liquidable: 18.000,00 × 0,1850 = 3.330,00.
  definition result.subsidy_included_in_regional_general_base equals $18,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.civil_protection_emergency_aid_deduction = $3,330.00

#[test]
declaration scope Test_W2IB06_Art3Ter_Mitad_Al_Alza:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Mitad_Al_Alza:
  # 50,00 × 0,0973 = 4,865 exacto: la mitad de un céntimo se redondea al alza en la única conversión
  # a `money` (ADR 003 §3.d.1).
  definition result.subsidy_included_in_regional_general_base equals $50.00
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.civil_protection_emergency_aid_deduction = $4.87
```

## Artículo 3 quinquies. Subvenciones para paliar el impacto de la guerra en Oriente Medio durante 2026

El apartado 2 cambia la base cuando la ayuda forma parte de rendimientos de actividades económicas:
la parte proporcional del rendimiento neto reducido que corresponde a la ayuda. El cociente entre la
ayuda y el total de ingresos íntegros entra como `subsidy_share_of_gross_income`, acotado en `[0, 1]`,
y el total de ingresos íntegros es su denominador. Los casos del apartado 1 se prueban con
`includes_business_income` a `false`.

```catala
#[test]
declaration scope Test_W2IB06_Art3Ter_Redondeo_Fraccion:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsCivilProtectionEmergencyAidDeduction

scope Test_W2IB06_Art3Ter_Redondeo_Fraccion:
  # 1.234,56 × 0,2081 = 256,911936 → 256,91: el producto con fracción de céntimo se convierte una
  # sola vez.
  definition result.subsidy_included_in_regional_general_base equals $1,234.56
  definition result.regional_general_average_tax_rate equals Present content 0.2081
  assertion result.civil_protection_emergency_aid_deduction = $256.91

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Apartado_Uno_Ayuda_Directa:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Apartado_Uno_Ayuda_Directa:
  # Apartado 1: la ayuda no forma parte de rendimientos de actividades económicas y la base es el
  # importe íntegro integrado, 6.000,00 × 0,1850 = 1.110,00.
  definition result.subsidy_included_in_regional_general_base equals $6,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals false
  definition result.business_net_income equals $0.00
  definition result.subsidy_share_of_gross_income equals 0.0
  definition result.total_gross_income equals $0.00
  assertion result.middle_east_war_aid_deduction = $1,110.00

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Apartado_Uno_Ayuda_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Apartado_Uno_Ayuda_Cero:
  # Frontera del importe integrado en $0: ninguna ayuda integrada en la base liquidable no genera
  # deducción.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals false
  definition result.business_net_income equals $0.00
  definition result.subsidy_share_of_gross_income equals 0.0
  definition result.total_gross_income equals $0.00
  assertion result.middle_east_war_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Apartado_Uno_Ayuda_Un_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Apartado_Uno_Ayuda_Un_Centimo:
  # Frontera del importe integrado en $0.01: 0,01 × 0,1850 = 0,00185 → $0.00.
  definition result.subsidy_included_in_regional_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals false
  definition result.business_net_income equals $0.00
  definition result.subsidy_share_of_gross_income equals 0.0
  definition result.total_gross_income equals $0.00
  assertion result.middle_east_war_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Actividad_Economica:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Actividad_Economica:
  # Apartado 2: la ayuda de 20.000,00 es el 25 % de los 80.000,00 de ingresos íntegros, de modo que
  # la parte proporcional del rendimiento neto reducido de 30.000,00 es 7.500,00, y 7.500,00 × 0,1850
  # = 1.387,50.
  definition result.subsidy_included_in_regional_general_base equals $20,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals true
  definition result.business_net_income equals $30,000.00
  definition result.subsidy_share_of_gross_income equals 0.25
  definition result.total_gross_income equals $80,000.00
  assertion result.middle_east_war_aid_deduction = $1,387.50

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Parte_Proporcional_Noventa_Y_Nueve:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Parte_Proporcional_Noventa_Y_Nueve:
  # Frontera del 100 % de la parte proporcional, por debajo: 10.000,00 × 0,9900 = 9.900,00 y
  # 9.900,00 × 0,1850 = 1.831,50.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals true
  definition result.business_net_income equals $10,000.00
  definition result.subsidy_share_of_gross_income equals 0.99
  definition result.total_gross_income equals $40,000.00
  assertion result.middle_east_war_aid_deduction = $1,831.50

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Parte_Proporcional_Cien:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Parte_Proporcional_Cien:
  # Frontera del 100 % de la parte proporcional, en el límite: toda la ayuda es ingresos íntegros,
  # la base es el rendimiento neto reducido entero y 10.000,00 × 0,1850 = 1.850,00.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals true
  definition result.business_net_income equals $10,000.00
  definition result.subsidy_share_of_gross_income equals 1.0
  definition result.total_gross_income equals $40,000.00
  assertion result.middle_east_war_aid_deduction = $1,850.00

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Parte_Proporcional_Ciento_Uno:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Parte_Proporcional_Ciento_Uno:
  # Frontera del 100 % de la parte proporcional, por encima: la fracción se acota en 1
  # (ADR 003 §3.e.2) y la base no supera el rendimiento neto reducido, 1.850,00 y no 1.868,50.
  definition result.subsidy_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals true
  definition result.business_net_income equals $10,000.00
  definition result.subsidy_share_of_gross_income equals 1.01
  definition result.total_gross_income equals $40,000.00
  assertion result.middle_east_war_aid_deduction = $1,850.00

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Ingresos_Integros_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Ingresos_Integros_Cero:
  # El denominador de la parte proporcional vale cero: sin ingresos íntegros no hay parte del
  # rendimiento neto reducido que atribuir a la ayuda (`zero_divisor_fields`) y la base es cero, sin
  # dividir por cero.
  definition result.subsidy_included_in_regional_general_base equals $20,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals true
  definition result.business_net_income equals $30,000.00
  definition result.subsidy_share_of_gross_income equals 0.25
  definition result.total_gross_income equals $0.00
  assertion result.middle_east_war_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Quinquies_Tipo_Medio_Absent:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Tipo_Medio_Absent:
  # Tipo medio `Absent` (base liquidable general cero, ADR 003 §3.e.4) con actividad económica: la
  # deducción es $0 aunque la parte proporcional sea positiva.
  definition result.subsidy_included_in_regional_general_base equals $20,000.00
  definition result.regional_general_average_tax_rate equals Absent
  definition result.includes_business_income equals true
  definition result.business_net_income equals $30,000.00
  definition result.subsidy_share_of_gross_income equals 0.25
  definition result.total_gross_income equals $80,000.00
  assertion result.middle_east_war_aid_deduction = $0.00
```

## Artículo 3 sexties. Ayudas a las personas afectadas por la talidomida en España (1950-1985)

```catala
#[test]
declaration scope Test_W2IB06_Art3Quinquies_Rendimiento_Neto_Negativo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsMiddleEastWarAidDeduction

scope Test_W2IB06_Art3Quinquies_Rendimiento_Neto_Negativo:
  # Un rendimiento neto reducido negativo da una base de −2.500,00 y una deducción de −462,50, que
  # se acota en $0 (ADR 003 §4.1): una minoración no puede ser negativa.
  definition result.subsidy_included_in_regional_general_base equals $20,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  definition result.includes_business_income equals true
  definition result.business_net_income equals -$10,000.00
  definition result.subsidy_share_of_gross_income equals 0.25
  definition result.total_gross_income equals $80,000.00
  assertion result.middle_east_war_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Tipo_Medio_Absent:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Tipo_Medio_Absent:
  # Sin base liquidable general no hay tipo medio autonómico (ADR 003 §3.e.4) y la ayuda no deduce
  # nada.
  definition result.aid_included_in_regional_general_base equals $40,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.thalidomide_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Ayuda_Cero:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Ayuda_Cero:
  # Frontera del importe integrado en $0: $0.00 × 0,1850 = $0.00.
  definition result.aid_included_in_regional_general_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.thalidomide_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Ayuda_Un_Centimo:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Ayuda_Un_Centimo:
  # Frontera del importe integrado en $0.01: 0,01 × 0,1850 = 0,00185 → $0.00.
  definition result.aid_included_in_regional_general_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.thalidomide_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Ayuda_Negativa:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Ayuda_Negativa:
  # Una ayuda negativa es un dato fuera de dominio del llamador y la deducción se acota en $0
  # (ADR 003 §4.1): −462,50 → $0.00.
  definition result.aid_included_in_regional_general_base equals -$2,500.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.thalidomide_aid_deduction = $0.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Tipo_Medio_Noventa_Y_Nueve:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Tipo_Medio_Noventa_Y_Nueve:
  # Frontera del 100 % del tipo medio, por debajo: 1.000,00 × 0,9900 = 990,00.
  definition result.aid_included_in_regional_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.99
  assertion result.thalidomide_aid_deduction = $990.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Tipo_Medio_Cien:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Tipo_Medio_Cien:
  # Frontera del 100 % del tipo medio, en el límite: el tipo medio igual a la unidad deduce el
  # importe íntegro de la ayuda, 1.000,00 × 1,0000 = 1.000,00.
  definition result.aid_included_in_regional_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.0
  assertion result.thalidomide_aid_deduction = $1,000.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Tipo_Medio_Ciento_Uno:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Tipo_Medio_Ciento_Uno:
  # Frontera del 100 % del tipo medio, por encima: la fracción se acota en 1 (ADR 003 §3.e.2) y la
  # deducción no supera el importe íntegro de la ayuda, 1.000,00 y no 1.010,00.
  definition result.aid_included_in_regional_general_base equals $1,000.00
  definition result.regional_general_average_tax_rate equals Present content 1.01
  assertion result.thalidomide_aid_deduction = $1,000.00

#[test]
declaration scope Test_W2IB06_Art3Sexties_Ayuda_Tipica:
  output result scope BalearicIslands_subsidy_average_rate_deductions.BalearicIslandsThalidomideAidDeduction

scope Test_W2IB06_Art3Sexties_Ayuda_Tipica:
  # Una ayuda de 9.000,00 integrada en la base liquidable al tipo medio autonómico de 0,1850:
  # 9.000,00 × 0,1850 = 1.665,00.
  definition result.aid_included_in_regional_general_base equals $9,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1850
  assertion result.thalidomide_aid_deduction = $1,665.00
```
