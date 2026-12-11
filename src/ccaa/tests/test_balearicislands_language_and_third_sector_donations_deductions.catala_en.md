> Using BalearicIslands_language_and_third_sector_donations_deductions

# Tests de frontera — W2-IB-09. Deducciones por donaciones al fomento de la lengua catalana y a
# entidades del tercer sector (arts. 5 quater y 5 quinquies)

Los umbrales en dinero de los dos artículos se prueban en `u-0.01`, `u` y `u+0.01`: la base máxima
de 165 euros del art. 5 quinquies.1 en 164,99, 165,00 y 165,01 euros, y las dos bases en `$0` y
`$0.01`. Los porcentajes del 15 % (art. 5 quater.1), del 25 % (art. 5 quinquies.1) y del 10 % de la
cuota íntegra (art. 5 quater.1) no son umbrales monetarios de una entrada, sino el tipo aplicable o la
posición del tope: se prueban en el punto en que el tope deja de morder y en los dos valores que lo
cruzan, con una cuota íntegra de 1.400,00, 1.499,90, 1.500,00 y 1.500,10 euros.

Los importes esperados están calculados a mano desde el texto de los dos artículos, sin ejecutar el
módulo. La cadena del art. 5 quater es `min(15 % × donación; 10 % × cuota íntegra autonómica)` y la
del art. 5 quinquies es `25 % × min(donación; 165,00)`, las dos en `decimal` con una sola conversión a
`money` y el resultado acotado en `$0` (ADR 003 §3.d.1 y §4.1). La cuota íntegra autonómica entra como
dato del llamador —es la salida `regional_gross_tax` de `BalearicIslandsGrossTax`, W2-IB-01— porque la
tanda es paralela.

La clase de entrada del ticket —`negative_money`— se cubre con donaciones negativas que dejan la
deducción en `$0` (ADR 003 §4.1 y §4.4) y con una cuota íntegra autonómica negativa, que hace cero el
tope del 10 %; también con una base del art. 5 quinquies negativa, que el suelo de la base lleva a
`$0`. Ninguno de los dos artículos prorratea ni divide, de modo que no hay `zero_divisor` que probar,
y las dos entradas son importes sueltos, no listas ni fechas.

## Artículo 5 quater. Deducción por donaciones al fomento de la lengua catalana

```catala
#[test]
declaration scope Test_W2IB09_Quater_Donacion_Cero:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Donacion_Cero:
  definition result.donations_amount equals $0
  definition result.regional_gross_tax equals $15,000.00
  definition result.requirements_met equals true
  # Donación en `$0`: el 15 % es cero y el tope del 10 % de 15.000,00 euros son 1.500,00, así que la deducción no llega al céntimo.
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Donacion_Un_Centimo:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Donacion_Un_Centimo:
  definition result.donations_amount equals $0.01
  definition result.regional_gross_tax equals $15,000.00
  definition result.requirements_met equals true
  # Un céntimo de donación: el 15 % son 0,0015 euros y la conversión única a `money` los redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Deduccion_Simple:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Deduccion_Simple:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $40,000.00
  definition result.requirements_met equals true
  # 15 % de 1.000,00 son 150,00 euros y el 10 % de 40.000,00 son 4.000,00: el tope no muerde y la deducción son los 150,00 euros del 15 %.
  assertion result.catalan_language_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Tope_Muerde:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Tope_Muerde:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,400.00
  definition result.requirements_met equals true
  # 15 % de 1.000,00 son 150,00 euros, pero el 10 % de una cuota de 1.400,00 son 140,00: el tope recorta la deducción en 10,00 euros.
  assertion result.catalan_language_donations_deduction = $140.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Tope_Umbral_Menos_Un_Centimo:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Tope_Umbral_Menos_Un_Centimo:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,499.90
  definition result.requirements_met equals true
  # u-0,01 del tope: el 10 % de 1.499,90 son 149,99 euros y el 15 % de la donación son 150,00; el tope manda por un céntimo.
  assertion result.catalan_language_donations_deduction = $149.99
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Tope_Umbral_Exacto:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Tope_Umbral_Exacto:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,500.00
  definition result.requirements_met equals true
  # u del tope: el 10 % de 1.500,00 son 150,00 euros, exactamente el 15 % de la donación; las dos ramas coinciden.
  assertion result.catalan_language_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Tope_Umbral_Mas_Un_Centimo:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Tope_Umbral_Mas_Un_Centimo:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals $1,500.10
  definition result.requirements_met equals true
  # u+0,01 del tope: el 10 % de 1.500,10 son 150,01 euros y deja de morder, así que la deducción vuelve a ser el 15 % de la donación.
  assertion result.catalan_language_donations_deduction = $150.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Sin_Certificado:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Sin_Certificado:
  definition result.donations_amount equals $10,000.00
  definition result.regional_gross_tax equals $40,000.00
  definition result.requirements_met equals false
  # Art. 5 quater.2: sin el certificado de la entidad donataria —y, para la letra c), sin la resolución de la consejería competente— no nace el derecho a deducir y la donación no computa.
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Donacion_Negativa:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Donacion_Negativa:
  definition result.donations_amount equals -$500.00
  definition result.regional_gross_tax equals $40,000.00
  definition result.requirements_met equals true
  # Clase `negative_money`: una donación negativa es un dato fuera de dominio del llamador y el suelo en `$0` impide que produzca una minoración (ADR 003 §4.1 y §4.4).
  assertion result.catalan_language_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quater_Cuota_Integra_Negativa:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsCatalanLanguageDonationsDeduction
scope Test_W2IB09_Quater_Cuota_Integra_Negativa:
  definition result.donations_amount equals $1,000.00
  definition result.regional_gross_tax equals -$10,000.00
  definition result.requirements_met equals true
  # Clase `negative_money`: el 10 % de una cuota negativa es negativo y el tope se queda en cero, de modo que el menor de los dos importes es `$0`.
  assertion result.catalan_language_donations_deduction = $0.00
```

## Artículo 5 quinquies. Deducción por donaciones a entidades del tercer sector

```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Base_Cero:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Base_Cero:
  definition result.donations_amount equals $0
  definition result.certificate_available equals true
  # Base en `$0`: el 25 % es cero y la deducción no llega al céntimo.
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Base_Un_Centimo:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Base_Un_Centimo:
  definition result.donations_amount equals $0.01
  definition result.certificate_available equals true
  # Un céntimo de donación: el 25 % son 0,0025 euros y la conversión única a `money` los redondea a 0,00 (ADR 003 §3.d.1).
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Deduccion_Simple:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Deduccion_Simple:
  definition result.donations_amount equals $100.00
  definition result.certificate_available equals true
  # Donación por debajo de la base máxima: el 25 % de 100,00 son 25,00 euros.
  assertion result.third_sector_donations_deduction = $25.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Base_Maxima_Menos_Un_Centimo:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Base_Maxima_Menos_Un_Centimo:
  definition result.donations_amount equals $164.99
  definition result.certificate_available equals true
  # u-0,01 de la base máxima: el 25 % de 164,99 son 41,2475 euros, que la conversión única redondea a 41,25.
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Base_Maxima_Exacta:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Base_Maxima_Exacta:
  definition result.donations_amount equals $165.00
  definition result.certificate_available equals true
  # u de la base máxima: la donación agota la base de 165,00 euros y el 25 % son los 41,25 euros máximos del precepto.
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Base_Maxima_Mas_Un_Centimo:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Base_Maxima_Mas_Un_Centimo:
  definition result.donations_amount equals $165.01
  definition result.certificate_available equals true
  # u+0,01 de la base máxima: el céntimo que excede los 165,00 euros queda fuera de la base y la deducción sigue siendo 41,25.
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Base_Acotada_En_El_Tope:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Base_Acotada_En_El_Tope:
  definition result.donations_amount equals $1,000.00
  definition result.certificate_available equals true
  # El tope es de base, no de cuota: 1.000,00 euros de donación se acotan en 165,00 y la deducción son 41,25 euros, no 165,00 euros ni el 25 % de 1.000,00.
  assertion result.third_sector_donations_deduction = $41.25
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Sin_Certificado:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Sin_Certificado:
  definition result.donations_amount equals $165.00
  definition result.certificate_available equals false
  # Art. 5 quinquies.2: sin el certificado de la entidad beneficiaria la efectividad de la donación no se acredita y la deducción es nula.
  assertion result.third_sector_donations_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2IB09_Quinquies_Donacion_Negativa:
  output result scope BalearicIslands_language_and_third_sector_donations_deductions.BalearicIslandsThirdSectorDonationsDeduction
scope Test_W2IB09_Quinquies_Donacion_Negativa:
  definition result.donations_amount equals -$500.00
  definition result.certificate_available equals true
  # Clase `negative_money`: la base se acota en 0,0 por abajo y la deducción en `$0`, así que una donación negativa no produce minoración (ADR 003 §4.1 y §4.4).
  assertion result.third_sector_donations_deduction = $0.00
```
