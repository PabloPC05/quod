> Using Galicia_subsidy_deductions

# Tests de frontera — W2-GA-13. Deducciones por subvenciones y ayudas mediante los tipos medios de gravamen

Los tres apartados del ticket —arts. 5.Dieciséis, 5.Veinticuatro y 5.Veintiséis del Decreto
Legislativo 1/2011— no tienen umbrales en dinero en el backlog: la deducción es un solo producto del
tipo medio general autonómico por el importe de la ayuda que llega a la base liquidable, sin tope ni
porcentaje legal que comparar. Lo que se prueba a los tres es la frontera del importe `$0` (en `$0` y
en `$0.01`), el céntimo que hace redondear la conversión y el dato fuera de dominio que la deducción
no puede convertir en una minoración negativa.

La clase de entrada del ticket es `zero_divisor`, y aquí tiene dos formas: el tipo medio `Absent` —la
base liquidable general es cero, de modo que el cociente del art. 74.2 LIRPF no existe (ADR 003
§3.e.4)— y las bases de la deducción a `$0` y a `$0.01`. El contrato congelado no tiene ningún
divisor propio: el tipo llega ya calculado y el módulo no divide por nada, así que la cobertura es la
de los ceros que pueden llegar al producto.

Los importes esperados están calculados a mano desde los tres apartados, sin ejecutar el módulo: cada
uno es un producto único convertido a céntimos una sola vez (ADR 003 §3.d.1 y §3.e.3) y acotado en
`$0` (ADR 003 §4.1). Los dos casos de mitad exacta de céntimo —`$50.00 × 0,0973 = 4,865` y
`$0.05 × 0,1000 = 0,005`— fijan la mitad al alza en el único redondeo del importe.

## Artículo 5.Dieciséis. Subvenciones por los incendios forestales del Decreto 76/2025

El tipo medio general autonómico por el importe de la ayuda que llega a la base liquidable.

```catala
#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Tipo_Medio_Absent:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Tipo_Medio_Absent:
  # Sin base liquidable general no hay tipo medio general autonómico (art. 74.2 LIRPF, ADR 003
  # §3.e.4): no hay cuota íntegra autonómica que devolver y la deducción es $0.
  definition result.subsidy_deduction_base equals $12,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.forest_fire_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Base_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Base_Cero:
  # $0.00 × 0,0973 = $0.00: ninguna ayuda integrada en la base liquidable no genera deducción.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.forest_fire_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Base_Un_Centimo:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Base_Un_Centimo:
  # $0.01 × 0,0973 = 0,000973 → $0.00 con un solo redondeo al céntimo.
  definition result.subsidy_deduction_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.forest_fire_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Tipo_Medio_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Tipo_Medio_Cero:
  # Un tipo medio de 0,0000 con base positiva tampoco deduce nada: la deducción es el producto.
  definition result.subsidy_deduction_base equals $1,500.00
  definition result.regional_general_average_tax_rate equals Present content 0.0
  assertion result.forest_fire_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Tipo_Medio_0973:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Tipo_Medio_0973:
  # El tipo medio general autonómico de una base liquidable general de 30.000,00 euros es 0,0973
  # (art. 74.2 LIRPF): 30.000,00 × 0,0973 = 2.919,00.
  definition result.subsidy_deduction_base equals $30,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.forest_fire_subsidy_deduction = $2,919.00

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Mitad_Al_Alza:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Mitad_Al_Alza:
  # $50.00 × 0,0973 = 4,865 exacto: la mitad de un céntimo se redondea al alza en la única
  # conversión a `money` (ADR 003 §3.d.1).
  definition result.subsidy_deduction_base equals $50.00
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.forest_fire_subsidy_deduction = $4.87

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Redondeo_Fraccion:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Redondeo_Fraccion:
  # $1,234.56 × 0,2081 = 256,911936 → 256,91: el producto con fracción de céntimo se convierte
  # una sola vez.
  definition result.subsidy_deduction_base equals $1,234.56
  definition result.regional_general_average_tax_rate equals Present content 0.2081
  assertion result.forest_fire_subsidy_deduction = $256.91

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Ayuda_Parcial_En_Base_Liquidable:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Ayuda_Parcial_En_Base_Liquidable:
  # La letra dice «al importe de la subvención en la base liquidable» (y el Manual de la AEAT, «que
  # se integre en la base liquidable»): de una ayuda de 5.000,00 solo 2.500,00 llegan a la base
  # liquidable, y la deducción se calcula sobre esas 2.500,00 → 243,25.
  definition result.subsidy_deduction_base equals $2,500.00
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.forest_fire_subsidy_deduction = $243.25

#[test]
declaration scope Test_W2GA13_Art5Dieciseis_Base_Negativa:
  output result scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction

scope Test_W2GA13_Art5Dieciseis_Base_Negativa:
  # Una base negativa es un dato fuera de dominio del llamador y la deducción es una minoración que
  # nunca puede ser negativa (ADR 003 §4.1): −97,30 se acota en $0.
  definition result.subsidy_deduction_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.forest_fire_subsidy_deduction = $0.00
```

## Artículo 5.Veinticuatro. Ayudas a personas con diagnóstico de esclerosis lateral amiotrófica o con sus fenotipos

La misma mecánica, sobre la ayuda destinada a las personas con ELA o con sus fenotipos.

```catala
#[test]
declaration scope Test_W2GA13_Art5Veinticuatro_Tipo_Medio_Absent:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction

scope Test_W2GA13_Art5Veinticuatro_Tipo_Medio_Absent:
  # Sin tipo medio general autonómico no hay cuota que devolver: $0 aunque la ayuda exista.
  definition result.subsidy_deduction_base equals $8,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Veinticuatro_Base_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction

scope Test_W2GA13_Art5Veinticuatro_Base_Cero:
  # $0.00 × 0,2081 = $0.00.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.2081
  assertion result.als_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Veinticuatro_Base_Un_Centimo:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction

scope Test_W2GA13_Art5Veinticuatro_Base_Un_Centimo:
  # $0.01 × 0,2081 = 0,002081 → $0.00.
  definition result.subsidy_deduction_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.2081
  assertion result.als_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Veinticuatro_Tipo_Medio_2081:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction

scope Test_W2GA13_Art5Veinticuatro_Tipo_Medio_2081:
  # El tipo medio general autonómico máximo de la escala gallega es 0,2081: 40.000,00 × 0,2081 =
  # 8.324,00.
  definition result.subsidy_deduction_base equals $40,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.2081
  assertion result.als_subsidy_deduction = $8,324.00

#[test]
declaration scope Test_W2GA13_Art5Veinticuatro_Mitad_Al_Alza:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction

scope Test_W2GA13_Art5Veinticuatro_Mitad_Al_Alza:
  # $0.05 × 0,1000 = 0,005 exacto: la mitad de un céntimo se redondea al alza → $0.01.
  definition result.subsidy_deduction_base equals $0.05
  definition result.regional_general_average_tax_rate equals Present content 0.1000
  assertion result.als_subsidy_deduction = $0.01

#[test]
declaration scope Test_W2GA13_Art5Veinticuatro_Redondeo_Fraccion:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction

scope Test_W2GA13_Art5Veinticuatro_Redondeo_Fraccion:
  # $12,345.67 × 0,0973 = 1.201,233691 → 1.201,23 con un solo redondeo.
  definition result.subsidy_deduction_base equals $12,345.67
  definition result.regional_general_average_tax_rate equals Present content 0.0973
  assertion result.als_subsidy_deduction = $1,201.23

#[test]
declaration scope Test_W2GA13_Art5Veinticuatro_Base_Negativa:
  output result scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction

scope Test_W2GA13_Art5Veinticuatro_Base_Negativa:
  # Dato fuera de dominio: la deducción se acota en $0 (ADR 003 §4.1).
  definition result.subsidy_deduction_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.2081
  assertion result.als_subsidy_deduction = $0.00
```

## Artículo 5.Veintiséis. Ayudas a las personas afectadas por la talidomida entre 1950 y 1985

La misma mecánica, sobre la ayuda a las personas afectadas por la talidomida.

```catala
#[test]
declaration scope Test_W2GA13_Art5Veintiseis_Tipo_Medio_Absent:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction

scope Test_W2GA13_Art5Veintiseis_Tipo_Medio_Absent:
  # Sin tipo medio general autonómico la deducción es $0.
  definition result.subsidy_deduction_base equals $6,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.thalidomide_aid_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Veintiseis_Base_Cero:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction

scope Test_W2GA13_Art5Veintiseis_Base_Cero:
  # $0.00 × 0,1094 = $0.00.
  definition result.subsidy_deduction_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1094
  assertion result.thalidomide_aid_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Veintiseis_Base_Un_Centimo:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction

scope Test_W2GA13_Art5Veintiseis_Base_Un_Centimo:
  # $0.01 × 0,1094 = 0,001094 → $0.00.
  definition result.subsidy_deduction_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1094
  assertion result.thalidomide_aid_deduction = $0.00

#[test]
declaration scope Test_W2GA13_Art5Veintiseis_Redondeo_Fraccion:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction

scope Test_W2GA13_Art5Veintiseis_Redondeo_Fraccion:
  # $21,543.21 × 0,1094 = 2.356,827174 → 2.356,83 con un solo redondeo al céntimo.
  definition result.subsidy_deduction_base equals $21,543.21
  definition result.regional_general_average_tax_rate equals Present content 0.1094
  assertion result.thalidomide_aid_deduction = $2,356.83

#[test]
declaration scope Test_W2GA13_Art5Veintiseis_Base_999_99:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction

scope Test_W2GA13_Art5Veintiseis_Base_999_99:
  # $999.99 × 0,1094 = 109,398906 → 109,40: el céntimo sube aunque la base esté por debajo de mil.
  definition result.subsidy_deduction_base equals $999.99
  definition result.regional_general_average_tax_rate equals Present content 0.1094
  assertion result.thalidomide_aid_deduction = $109.40

#[test]
declaration scope Test_W2GA13_Art5Veintiseis_Base_Negativa:
  output result scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction

scope Test_W2GA13_Art5Veintiseis_Base_Negativa:
  # Dato fuera de dominio: la deducción se acota en $0 (ADR 003 §4.1).
  definition result.subsidy_deduction_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1094
  assertion result.thalidomide_aid_deduction = $0.00
```

## Los tres apartados comparten la mecánica

Un mismo tipo medio y un mismo importe de ayuda dan el mismo resultado en los tres `scope`, que es lo
que el artículo describe: un solo producto con un solo redondeo.

```catala
#[test]
declaration scope Test_W2GA13_Los_Tres_Apartados_Misma_Mecanica:
  output forest_fire scope Galicia_subsidy_deductions.GaliciaForestFireSubsidyDeduction
  output als scope Galicia_subsidy_deductions.GaliciaAlsSubsidyDeduction
  output thalidomide scope Galicia_subsidy_deductions.GaliciaThalidomideAidDeduction

scope Test_W2GA13_Los_Tres_Apartados_Misma_Mecanica:
  # $25,000.00 × 0,1234 = 3.085,00 en los tres apartados.
  definition forest_fire.subsidy_deduction_base equals $25,000.00
  definition forest_fire.regional_general_average_tax_rate equals Present content 0.1234
  definition als.subsidy_deduction_base equals $25,000.00
  definition als.regional_general_average_tax_rate equals Present content 0.1234
  definition thalidomide.subsidy_deduction_base equals $25,000.00
  definition thalidomide.regional_general_average_tax_rate equals Present content 0.1234
  assertion forest_fire.forest_fire_subsidy_deduction = $3,085.00
  assertion als.als_subsidy_deduction = $3,085.00
  assertion thalidomide.thalidomide_aid_deduction = $3,085.00
```
