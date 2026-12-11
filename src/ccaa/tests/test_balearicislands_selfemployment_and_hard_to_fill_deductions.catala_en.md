> Using BalearicIslands_selfemployment_and_hard_to_fill_deductions
> Using Fiscal_types

# Tests de frontera — W2-IB-14. Deducción para el fomento de la autoocupación y por ocupación de
# puestos de trabajo de difícil cobertura (arts. 7 bis y 7 ter)

Los importes esperados están calculados a mano desde el texto del art. 7 bis y del art. 7 ter, sin
ejecutar el módulo. La cadena del art. 7 bis es un importe legal fijo de 1.000 euros condicionado a
los tres requisitos del párrafo segundo y al límite de base imponible del párrafo cuarto. La del
art. 7 ter es `min(40 % × gasto; tope × coeficiente de isla × días de destino ÷ días del período)`,
con el tope de 2.000 o 1.000 euros del apartado 3, el coeficiente de 70 %, 130 % o 100 % del
apartado 5 y una sola conversión a `money` (ADR 003 §3.d.1).

Cada umbral monetario se prueba en `u-0.01`, `u` y `u+0.01`: los límites de base imponible de
33.000,00, 52.800,00 y 84.480,00 euros, los topes de 2.000,00, 1.000,00, 1.400,00, 700,00, 2.600,00
y 1.300,00 euros y el punto en que el 40 % del gasto iguala al tope. El 40 % y el 30 % no son
umbrales monetarios sino el tipo y el ajuste del apartado 5, y se fijan en su valor exacto; «un año»
del art. 7 bis entra como el booleano del llamador y «365 días» como el prorrateo del art. 7 ter.5,
párrafo segundo. El gasto de la deducción del art. 7 ter se prueba en `$0` y en `$0.01`, y la base
imponible en `$0` y `$0.01`.

Las dos clases de entrada del ticket se cubren así: `negative_money`, con bases imponibles y gastos
negativos —la base negativa no supera el límite, el gasto negativo deja la deducción en `$0.00` por
el suelo del ADR 003 §4.1—; y `zero_divisor`, con `period_days` en cero y con `days_at_destination`
en cero, que no dividen por cero por el `Integer.max of (period_days, 1)` y dejan la deducción en
`$0.00`.

## Artículo 7 bis. Deducción para el fomento de la autoocupación

```catala
#[test]
declaration scope Test_W2IB14_7bis_Alta_Primera_Ausente:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Alta_Primera_Ausente:
  definition result.first_time_census_registration equals false
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 7 bis, párrafo primero: sin alta por primera vez en el censo no hay deducción, aunque los demás requisitos se cumplan.
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Actividad_Fuera_De_Baleares:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Actividad_Fuera_De_Baleares:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals false
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 7 bis, párrafo segundo: «serán requisitos necesarios ... que la actividad se desarrolle principalmente en el territorio de la comunidad autónoma de las Illes Balears».
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Permanencia_Menor_De_Un_Anio:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Permanencia_Menor_De_Un_Anio:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals false
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 7 bis, párrafo segundo: «que el contribuyente se mantenga en este censo durante al menos un año desde el alta». El año lo depura el llamador.
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Requisitos_Completos:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Requisitos_Completos:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Art. 7 bis, párrafo primero: con los tres requisitos y la base por debajo del límite, la deducción es la cuantía legal fija de 1.000 euros.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Base_Cero:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Base_Cero:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Base imponible total en `$0`: no supera el límite y la deducción es la cuantía íntegra.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Base_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Base_Un_Centimo:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $0
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  # Base imponible total de un céntimo: sigue por debajo de 33.000 y la deducción es íntegra.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Limite_Individual_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Limite_Individual_Menos_Un_Centimo:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por debajo del límite individual de 33.000 euros.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Limite_Individual_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Limite_Individual_Exacto:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # «No puede superar el importe de 33.000 euros»: la igualdad permite la deducción (máximo inclusivo).
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Limite_Individual_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Limite_Individual_Mas_Un_Centimo:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Un céntimo por encima del límite individual: no hay derecho a la deducción.
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Limite_Conjunto_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Limite_Conjunto_Exacto:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # En tributación conjunta el límite es de 52.800 euros y la igualdad lo cumple.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Limite_Conjunto_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Limite_Conjunto_Mas_Un_Centimo:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Un céntimo por encima del límite conjunto: no hay deducción.
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Base_Superior_Al_Limite_Individual_En_Conjunta:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Base_Superior_Al_Limite_Individual_En_Conjunta:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # 40.000 euros superan el límite individual y no el conjunto: la modalidad de tributación elige el umbral y no lo reparte.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Base_Negativa:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Base_Negativa:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals -$10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  # Una base imponible general negativa es un dato posible (arts. 48 y 49 LIRPF) y no supera el límite: la deducción es íntegra.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Base_Repartida_General_Y_Ahorro:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Base_Repartida_General_Y_Ahorro:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $32,000
  definition result.savings_tax_base equals $1,000.01
  definition result.filing_mode equals Individual
  # El límite se aplica sobre la base imponible total: 32.000 + 1.000,01 = 33.000,01 supera el umbral individual.
  assertion result.selfemployment_startup_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Base_Repartida_Bajo_El_Limite:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Base_Repartida_Bajo_El_Limite:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $32,000
  definition result.savings_tax_base equals $1,000
  definition result.filing_mode equals Individual
  # 32.000 + 1.000 son exactamente el límite individual de 33.000 euros: la deducción se aplica.
  assertion result.selfemployment_startup_deduction = $1,000.00
```

## Artículo 7 ter. Deducción por ocupación de puestos de trabajo de difícil cobertura

```catala
#[test]
declaration scope Test_W2IB14_7ter_Gasto_Cero:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Gasto_Cero:
  definition result.eligible_expenses equals $0
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Gasto de la deducción en `$0`: el 40 % es cero y la deducción no llega al céntimo.
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Gasto_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Gasto_Un_Centimo:
  definition result.eligible_expenses equals $0.01
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # El 40 % de un céntimo son 0,004 euros, que la conversión única a `money` lleva a 0,00 (ADR 003 §3.d.1).
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Treinta_Por_Ciento_Por_Debajo_Del_Tope:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Treinta_Por_Ciento_Por_Debajo_Del_Tope:
  definition result.eligible_expenses equals $1,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.1: el 40 % de 1.000 euros son 400, muy por debajo del tope de 2.000.
  assertion result.hard_to_fill_post_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Tope_Dos_Mil_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Tope_Dos_Mil_Menos_Un_Centimo:
  definition result.eligible_expenses equals $4,999.97
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # El 40 % de 4.999,97 son 1.999,988: un céntimo decimal por debajo del tope de 2.000 euros, que no corta nada.
  assertion result.hard_to_fill_post_deduction = $1,999.99
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Tope_Dos_Mil_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Tope_Dos_Mil_Exacto:
  definition result.eligible_expenses equals $5,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # El 40 % de 5.000 euros son exactamente el tope de 2.000 euros del art. 7 ter.3, párrafo primero.
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Tope_Dos_Mil_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Tope_Dos_Mil_Mas_Un_Centimo:
  definition result.eligible_expenses equals $5,000.03
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # El 40 % de 5.000,03 son 2.000,012, que en `money` es $2,000.01 — el primer céntimo por encima del tope de 2.000 euros — y el tope lo deja en 2.000,00.
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Limite_Dos_Mil_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Limite_Dos_Mil_Menos_Un_Centimo:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $32,999.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Un céntimo por debajo de 33.000 euros: tope de 2.000 euros y el 40 % de 10.000 (4.000) queda cortado.
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Limite_Mil_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Limite_Mil_Mas_Un_Centimo:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Un céntimo por encima de 33.000 euros: el tope baja al escalón de 1.000 euros y el 40 % de 10.000 se queda en 1.000.
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Individual_Limite_Mil_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Individual_Limite_Mil_Exacto:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # En individual el escalón de 1.000 euros alcanza hasta 52.800: la igualdad mantiene el tope.
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Individual_Limite_Mil_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Individual_Limite_Mil_Mas_Un_Centimo:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $52,800.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Por encima de 52.800 euros en individual el apartado 3 no fija tope alguno: no hay deducción.
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Conjunta_Tope_Dos_Mil_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Conjunta_Tope_Dos_Mil_Exacto:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $52,800
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # En conjunta 52.800 euros es el límite del tope de 2.000 euros, no del de 1.000.
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Conjunta_Tope_Mil_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Conjunta_Tope_Mil_Exacto:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $84,480
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # En conjunta el escalón de 1.000 euros llega hasta 84.480: la igualdad mantiene el tope.
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Conjunta_Tope_Mil_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Conjunta_Tope_Mil_Mas_Un_Centimo:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $84,480.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Por encima de 84.480 euros en conjunta el apartado 3 no fija tope: no hay deducción.
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Exacto:
  definition result.eligible_expenses equals $5,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el tope de 2.000 euros se reduce un 30 % y queda en 1.400 para el destino en Mallorca.
  assertion result.hard_to_fill_post_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Mas_Un_Centimo:
  definition result.eligible_expenses equals $5,000
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Con base por encima de 33.000 el escalón de 1.000 se reduce un 30 % y deja 700 euros en Mallorca.
  assertion result.hard_to_fill_post_deduction = $700.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Mallorca_Tope_Setecientos_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Mallorca_Tope_Setecientos_Menos_Un_Centimo:
  definition result.eligible_expenses equals $1,749.97
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # El 40 % de 1.749,97 son 699,988: un céntimo decimal por debajo del tope de 700 euros de Mallorca.
  assertion result.hard_to_fill_post_deduction = $699.99
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Formentera_Tope_Dos_Mil_Seiscientos_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Formentera_Tope_Dos_Mil_Seiscientos_Exacto:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el tope de 2.000 euros se incrementa un 30 % y queda en 2.600 para el destino en Formentera.
  assertion result.hard_to_fill_post_deduction = $2,600.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Formentera_Tope_Mil_Trescientos_Exacto:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Formentera_Tope_Mil_Trescientos_Exacto:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Con base por encima de 33.000 el escalón de 1.000 se incrementa un 30 % y deja 1.300 euros en Formentera.
  assertion result.hard_to_fill_post_deduction = $1,300.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Formentera_Tope_Trececientos_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Formentera_Tope_Trececientos_Menos_Un_Centimo:
  definition result.eligible_expenses equals $3,249.97
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # El 40 % de 3.249,97 son 1.299,988: un céntimo decimal por debajo del tope de 1.300 de Formentera.
  assertion result.hard_to_fill_post_deduction = $1,299.99
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Otro_Destino_Sin_Ajuste_De_Treinta_Por_Ciento:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Otro_Destino_Sin_Ajuste_De_Treinta_Por_Ciento:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Fuera de Mallorca y Formentera el apartado 5 no ajusta el tope: sigue en 2.000 euros y corta el 40 % de 10.000.
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Prorrateo_Formentera_182_De_366:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Prorrateo_Formentera_182_De_366:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 182
  definition result.period_days equals 366
  # Art. 7 ter.5, párrafo segundo: 2.000 × 1,3 × 182/366 = 1.292,8961…, que la conversión única a `money` redondea a 1.292,90.
  assertion result.hard_to_fill_post_deduction = $1,292.90
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Prorrateo_Mallorca_182_De_365:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Prorrateo_Mallorca_182_De_365:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 182
  definition result.period_days equals 365
  # 2.000 × 0,7 × 182/365 = 698,0821…, que se redondea una sola vez a 698,08.
  assertion result.hard_to_fill_post_deduction = $698.08
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Prorrateo_Trescientos_Sesenta_Y_Cinco_De_366:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Prorrateo_Trescientos_Sesenta_Y_Cinco_De_366:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 366
  # 365 días de destino sobre los 366 del período: 2.000 × 365/366 = 1.994,5355…, que redondea a 1.994,54.
  assertion result.hard_to_fill_post_deduction = $1,994.54
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Prorrateo_Anio_Completo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Prorrateo_Anio_Completo:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 366
  definition result.period_days equals 366
  # Un año completo de destino: la fracción vale la unidad y el tope no se prorratea (2.600 euros).
  assertion result.hard_to_fill_post_deduction = $2,600.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Dias_De_Mas_Que_El_Periodo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Dias_De_Mas_Que_El_Periodo:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 400
  definition result.period_days equals 365
  # Una fracción de destino superior a la unidad se acota en `[0, 1]` (ADR 003 §3.e.2): el tope es el íntegro de 2.000 euros.
  assertion result.hard_to_fill_post_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Zero_Divisor_Periodo_Cero:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Zero_Divisor_Periodo_Cero:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 0
  definition result.period_days equals 0
  # Clase de entrada `zero_divisor`: `Integer.max of (period_days, 1)` evita el cociente por cero y el tope prorrateado queda en 0.
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Zero_Divisor_Sin_Dias_De_Destino:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Zero_Divisor_Sin_Dias_De_Destino:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 0
  definition result.period_days equals 365
  # Sin días de destino no hay prorrateo que aplicar: la fracción es cero y la deducción también.
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Dias_Negativos:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Dias_Negativos:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $33,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals -10
  definition result.period_days equals 365
  # Un número de días negativo es un dato fuera de dominio: la fracción se acota en `[0, 1]` y la deducción queda en cero.
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Gasto_Negativo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Gasto_Negativo:
  definition result.eligible_expenses equals -$1,000
  definition result.general_tax_base equals $20,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Clase de entrada `negative_money`: un gasto negativo deja la deducción en 0,00 por el suelo del ADR 003 §4.1, sin devolver un importe negativo.
  assertion result.hard_to_fill_post_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Negativa:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Negativa:
  definition result.eligible_expenses equals $1,000
  definition result.general_tax_base equals -$10,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Una base imponible negativa no supera ninguno de los límites del apartado 3: tope de 2.000 y deducción del 40 % de 1.000.
  assertion result.hard_to_fill_post_deduction = $400.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Repartida_General_Y_Ahorro:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Repartida_General_Y_Ahorro:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Los dos umbrales del apartado 3 se aplican sobre la base imponible total: 30.000 + 3.000,01 = 33.000,01 baja el tope a 1.000.
  assertion result.hard_to_fill_post_deduction = $1,000.00
```

## Fronteras de los cuatro topes del apartado 5 y de los tres límites de renta

Cada tope del art. 7 ter.5 es un máximo, así que por encima de él el importe no crece: el punto
`u + 0,01` de cada tope se prueba con el gasto cuyo 40 % ya lo rebasa —`2,5 × u + 0,02` euros, cuyo
40 % son `u` + 0,008, es decir `u` + 0,01 redondeado a céntimos— y con la aserción en el tope. El
punto `u - 0,01` sale del gasto que deja el 40 % un céntimo decimal por debajo, y el `u` exacto está
en los casos de cada tope. Los tres límites de renta se prueban en el céntimo que aún cabe dentro
del límite.

```catala
#[test]
declaration scope Test_W2IB14_7ter_Tope_Mil_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Tope_Mil_Menos_Un_Centimo:
  definition result.eligible_expenses equals $2,499.98
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.3, párrafo segundo: el 40 % de 2.499,98 son 999,992, un céntimo decimal por debajo del tope de 1.000 euros del segundo escalón.
  assertion result.hard_to_fill_post_deduction = $999.99
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Menos_Un_Centimo:
  definition result.eligible_expenses equals $3,499.98
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el 40 % de 3.499,98 son 1.399,992, un céntimo decimal por debajo de los 1.400 euros del tope de Mallorca.
  assertion result.hard_to_fill_post_deduction = $1,399.99
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Sobre_El_Tope:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Mallorca_Tope_Mil_Cuatrocientos_Sobre_El_Tope:
  definition result.eligible_expenses equals $3,500.02
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el 40 % de 3.500,02 son 1.400,008, que en `money` es $1,400.01 — el primer céntimo por encima de los 2.000 × 0,7 del tope de Mallorca — y el tope lo deja en 1.400,00.
  assertion result.hard_to_fill_post_deduction = $1,400.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Mallorca_Tope_Setecientos_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Mallorca_Tope_Setecientos_Mas_Un_Centimo:
  definition result.eligible_expenses equals $1,750.02
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Mallorca
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el 40 % de 1.750,02 son 700,008, que en `money` es $700.01 — el primer céntimo por encima de los 1.000 × 0,7 del tope de Mallorca — y el tope lo deja en 700,00.
  assertion result.hard_to_fill_post_deduction = $700.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Formentera_Tope_Dos_Mil_Seiscientos_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Formentera_Tope_Dos_Mil_Seiscientos_Menos_Un_Centimo:
  definition result.eligible_expenses equals $6,499.98
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el 40 % de 6.499,98 son 2.599,992, un céntimo decimal por debajo de los 2.600 euros del tope de Formentera.
  assertion result.hard_to_fill_post_deduction = $2,599.99
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Formentera_Tope_Dos_Mil_Seiscientos_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Formentera_Tope_Dos_Mil_Seiscientos_Mas_Un_Centimo:
  definition result.eligible_expenses equals $6,500.02
  definition result.general_tax_base equals $30,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el 40 % de 6.500,02 son 2.600,008, que en `money` es $2,600.01 — el primer céntimo por encima de los 2.000 × 1,3 del tope de Formentera — y el tope lo deja en 2.600,00.
  assertion result.hard_to_fill_post_deduction = $2,600.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Formentera_Tope_Mil_Trescientos_Mas_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Formentera_Tope_Mil_Trescientos_Mas_Un_Centimo:
  definition result.eligible_expenses equals $3,250.02
  definition result.general_tax_base equals $40,000
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  definition result.destination_island equals Formentera
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.5: el 40 % de 3.250,02 son 1.300,008, que en `money` es $1,300.01 — el primer céntimo por encima de los 1.000 × 1,3 del tope de Formentera — y el tope lo deja en 1.300,00.
  assertion result.hard_to_fill_post_deduction = $1,300.00
```
```catala
#[test]
declaration scope Test_W2IB14_7bis_Limite_Conjunto_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsSelfEmploymentStartupDeduction
scope Test_W2IB14_7bis_Limite_Conjunto_Menos_Un_Centimo:
  definition result.first_time_census_registration equals true
  definition result.activity_mainly_in_the_balearic_islands equals true
  definition result.remains_in_census_at_least_one_year equals true
  definition result.general_tax_base equals $52,799.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  # Art. 7 bis, párrafo cuarto: 52.799,99 es el céntimo que aún cabe bajo el límite de 52.800 euros en tributación conjunta.
  assertion result.selfemployment_startup_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_W2IB14_7ter_Base_Conjunta_Limite_Mil_Menos_Un_Centimo:
  output result scope BalearicIslands_selfemployment_and_hard_to_fill_deductions.BalearicIslandsHardToFillPostDeduction
scope Test_W2IB14_7ter_Base_Conjunta_Limite_Mil_Menos_Un_Centimo:
  definition result.eligible_expenses equals $10,000
  definition result.general_tax_base equals $84,479.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  definition result.destination_island equals OtherIsland
  definition result.days_at_destination equals 365
  definition result.period_days equals 365
  # Art. 7 ter.3, párrafo segundo: 84.479,99 no supera el techo de 84.480 euros en conjunta, así que el tope de 1.000 euros sigue vigente y el 40 % del gasto (4.000) no manda.
  assertion result.hard_to_fill_post_deduction = $1,000.00
```
