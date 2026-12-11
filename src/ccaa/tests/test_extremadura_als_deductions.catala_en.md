> Using Extremadura_als_deductions

# Tests de frontera — W2-EX-13. Deducciones por las ayudas a enfermos de ELA y para los enfermos de
# ELA y sus familiares

Los dos artículos del ticket no tienen umbrales en dinero en el backlog. El art. 11 septies es un solo
producto del tipo medio general autonómico por la cuantía de la ayuda que llega a la base liquidable,
sin tope ni porcentaje legal que comparar; el art. 11 octies es una cuantía fija de 4.000 euros por
persona diagnosticada con el prorrateo del apartado 3. Lo que se prueba es la frontera del importe `$0`
(en `$0` y en `$0.01`), el céntimo que hace redondear la conversión, el prorrateo por partes iguales y
los datos fuera de dominio que ninguna de las dos deducciones puede convertir en una minoración
negativa.

Las clases de entrada del ticket son `negative_money` y `zero_divisor`. La primera se cubre con una
cuantía de ayuda negativa; la segunda, con el tipo medio `Absent` —la base liquidable general es cero y
el cociente del art. 74.2 LIRPF no existe (ADR 003 §3.e.4)—, con las cuantías de la ayuda en `$0` y
`$0.01`, y con los dos números de cotitulares del art. 11 octies.3 a cero, que el módulo blinda con
`Integer.max of (…, 1)` antes de dividir.

Los importes esperados están calculados a mano desde los dos artículos, sin ejecutar el módulo: el del
art. 11 septies es un producto único convertido a céntimos una sola vez (ADR 003 §3.d.1 y §3.e.3) y
acotado en `$0` (ADR 003 §4.1); el del art. 11 octies se compone en `decimal` —cuantía completa más las
fracciones de prorrateo— y se convierte a `money` una sola vez por concepto (ADR 003 §3.c.1). El caso de
control del ADR 007 §1 es 6.000,00 × 0,1046 = 627,60, y el de la fracción de céntimo,
4.738,55 × 0,1046 = 495,6523… → 495,65.

## Artículo 11 septies. Deducción por las ayudas a los enfermos de esclerosis lateral amiotrófica

El tipo medio general autonómico del art. 74.2 LIRPF por la cuantía de la ayuda que se integra en la
base liquidable.

```catala
#[test]
declaration scope Test_W2EX13_Art11Septies_Tipo_Medio_Absent:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Tipo_Medio_Absent:
  # Sin base liquidable general no hay tipo medio general autonómico (art. 74.2 LIRPF, ADR 003
  # §3.e.4): no hay cuota íntegra autonómica que devolver y la deducción es $0.
  definition result.als_subsidy_in_taxable_base equals $6,000.00
  definition result.regional_general_average_tax_rate equals Absent
  assertion result.als_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2EX13_Art11Septies_Base_Cero:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Base_Cero:
  # $0.00 × 0,1046 = $0.00: una ayuda que no se integra en la base liquidable no genera deducción.
  definition result.als_subsidy_in_taxable_base equals $0.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2EX13_Art11Septies_Base_Un_Centimo:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Base_Un_Centimo:
  # $0.01 × 0,1046 = 0,001046 → $0.00 con un solo redondeo al céntimo.
  definition result.als_subsidy_in_taxable_base equals $0.01
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2EX13_Art11Septies_Caso_Control_ADR_007:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Caso_Control_ADR_007:
  # Caso de control del ADR 007 §1: 6.000,00 × 0,1046 = 627,60. Bajo la lectura «estado + autonomía»
  # (0,1046 + 0,1490 = 0,2508) la deducción sería 1.504,80, de modo que el caso discrimina las dos
  # lecturas.
  definition result.als_subsidy_in_taxable_base equals $6,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $627.60

#[test]
declaration scope Test_W2EX13_Art11Septies_Fraccion_De_Centimo:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Fraccion_De_Centimo:
  # Caso de control del ADR 007 §1 para el redondeo único: 4.738,55 × 0,1046 = 495,65233 → 495,65.
  definition result.als_subsidy_in_taxable_base equals $4,738.55
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $495.65

#[test]
declaration scope Test_W2EX13_Art11Septies_Mitad_Al_Alza:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Mitad_Al_Alza:
  # 25,00 × 0,1046 = 2,615 exacto: la mitad de un céntimo se redondea al alza en la única conversión
  # a `money` (ADR 003 §3.d.1).
  definition result.als_subsidy_in_taxable_base equals $25.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $2.62

#[test]
declaration scope Test_W2EX13_Art11Septies_Tipo_Medio_Cero:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Tipo_Medio_Cero:
  # Un tipo medio de 0,0000 con base positiva tampoco deduce nada: la deducción es el producto.
  definition result.als_subsidy_in_taxable_base equals $2,500.00
  definition result.regional_general_average_tax_rate equals Present content 0.0
  assertion result.als_subsidy_deduction = $0.00

#[test]
declaration scope Test_W2EX13_Art11Septies_Base_Negativa:
  output result scope Extremadura_als_deductions.ExtremaduraAlsSubsidyDeduction

scope Test_W2EX13_Art11Septies_Base_Negativa:
  # Una cuantía de ayuda negativa es un dato fuera de dominio del llamador y la deducción es una
  # minoración que nunca puede ser negativa (ADR 003 §4.1): −104,60 se acota en $0.
  definition result.als_subsidy_in_taxable_base equals -$1,000.00
  definition result.regional_general_average_tax_rate equals Present content 0.1046
  assertion result.als_subsidy_deduction = $0.00
```

## Artículo 11 octies. Deducción para los enfermos de esclerosis lateral amiotrófica y sus familiares

La cuantía completa del apartado 1 —sin prorrateo— más la parte que corresponda de las cuantías del
apartado 2, divididas por partes iguales entre los contribuyentes con derecho respecto de una misma
persona (apartado 3).

```catala
#[test]
declaration scope Test_W2EX13_Art11Octies_Sin_Diagnostico:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Sin_Diagnostico:
  # Sin diagnóstico propio, ni del cónyuge o pareja de hecho, ni del descendiente o ascendiente, no
  # hay derecho a la deducción de los apartados 1 y 2.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $0.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Contribuyente_Diagnosticado:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Contribuyente_Diagnosticado:
  # Art. 11 octies.1: 4.000 euros para el contribuyente diagnosticado, sin prorrateo aunque el
  # llamador declare cotitulares.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 3
  definition result.taxpayers_sharing_relative_deduction equals 2
  assertion result.als_patient_and_family_deduction = $4,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Conyuge_Un_Cotitular:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Conyuge_Un_Cotitular:
  # Art. 11 octies.2.a) con un solo contribuyente con derecho: 4.000,00 / 1 = 4.000,00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $4,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Conyuge_Dos_Cotitulares:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Conyuge_Dos_Cotitulares:
  # Art. 11 octies.3: 4.000,00 / 2 = 2.000,00 por partes iguales.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 2
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $2,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Conyuge_Tres_Cotitulares:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Conyuge_Tres_Cotitulares:
  # 4.000,00 / 3 = 1.333,3333… → 1.333,33 con un solo redondeo al céntimo.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 3
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $1,333.33

#[test]
declaration scope Test_W2EX13_Art11Octies_Conyuge_Seis_Cotitulares:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Conyuge_Seis_Cotitulares:
  # 4.000,00 / 6 = 666,6666… → 666,67: la fracción sube al alza en el único redondeo.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 6
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $666.67

#[test]
declaration scope Test_W2EX13_Art11Octies_Descendiente_Cuatro_Cotitulares:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Descendiente_Cuatro_Cotitulares:
  # Art. 11 octies.2.b): 4.000,00 / 4 = 1.000,00 por el descendiente o ascendiente diagnosticado que
  # da derecho al mínimo por descendiente o ascendiente.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 4
  assertion result.als_patient_and_family_deduction = $1,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Ascendiente_Siete_Cotitulares:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Ascendiente_Siete_Cotitulares:
  # 4.000,00 / 7 = 571,4285… → 571,43 con un solo redondeo.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 7
  assertion result.als_patient_and_family_deduction = $571.43

#[test]
declaration scope Test_W2EX13_Art11Octies_Contribuyente_Y_Conyuge:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Contribuyente_Y_Conyuge:
  # El apartado 2 dice «también podrán aplicar esta misma deducción», de modo que los dos supuestos son
  # compatibles: 4.000,00 sin prorrateo por el diagnóstico propio + 4.000,00 / 2 = 2.000,00 por el
  # cónyuge diagnosticado = 6.000,00.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 2
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $6,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Conyuge_Y_Familiar:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Conyuge_Y_Familiar:
  # 4.000,00 / 2 = 2.000,00 por el cónyuge + 4.000,00 / 4 = 1.000,00 por el descendiente = 3.000,00:
  # cada cuantía se prorratea con su propio número de cotitulares (apartado 3).
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 2
  definition result.taxpayers_sharing_relative_deduction equals 4
  assertion result.als_patient_and_family_deduction = $3,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Contribuyente_Conyuge_Y_Familiar:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Contribuyente_Conyuge_Y_Familiar:
  # 4.000,00 (sin prorrateo) + 2.000,00 + 1.000,00 = 7.000,00: la cadena se compone en `decimal` y se
  # convierte a `money` una sola vez.
  definition result.taxpayer_diagnosed_with_als equals true
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 2
  definition result.taxpayers_sharing_relative_deduction equals 4
  assertion result.als_patient_and_family_deduction = $7,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Cero_Cotitulares_Conyuge:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Cero_Cotitulares_Conyuge:
  # Dato fuera de contrato (el número de cotitulares es un entero mayor o igual que uno, ADR 003
  # §4.4): el divisor se blinda con `Integer.max of (…, 1)` y la cuantía no se divide por cero.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals true
  definition result.descendant_or_ascendant_diagnosed_with_als equals false
  definition result.taxpayers_sharing_spouse_deduction equals 0
  definition result.taxpayers_sharing_relative_deduction equals 1
  assertion result.als_patient_and_family_deduction = $4,000.00

#[test]
declaration scope Test_W2EX13_Art11Octies_Cero_Cotitulares_Familiar:
  output result scope Extremadura_als_deductions.ExtremaduraAlsPatientAndFamilyDeduction

scope Test_W2EX13_Art11Octies_Cero_Cotitulares_Familiar:
  # El mismo blindaje en el divisor del descendiente o ascendiente: 4.000,00 / 1 = 4.000,00.
  definition result.taxpayer_diagnosed_with_als equals false
  definition result.spouse_or_partner_diagnosed_with_als equals false
  definition result.descendant_or_ascendant_diagnosed_with_als equals true
  definition result.taxpayers_sharing_spouse_deduction equals 1
  definition result.taxpayers_sharing_relative_deduction equals 0
  assertion result.als_patient_and_family_deduction = $4,000.00
```
