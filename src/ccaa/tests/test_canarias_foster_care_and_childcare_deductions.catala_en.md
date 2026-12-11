> Using Canarias_foster_care_and_childcare_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-13. Acogimiento de menores (art. 11 bis) y gastos de custodia en guarderías (art. 12)

Los umbrales del ticket se prueban en sus tres puntos de frontera; en los umbrales en euros, que son
importes de una base o de un tope, los tres puntos son `u - 0,01`, `u` y `u + 0,01`, y el `$0` se
prueba en `$0` y en `$0.01`. En los umbrales que el texto fija en días o en meses (el periodo del
art. 11 bis.1 y los meses del art. 12.3) el punto exacto es el periodo completo y los otros dos son
un día o un mes menos y uno más:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `330,00 €` | art. 11 bis.1, «podrán deducir la cantidad de 330 euros por cada menor» | cuantía por menor de `CanariasFosterCareDeduction` | 330,00 € con la convivencia en la totalidad de los 365 días del periodo y con 366 días (la proporción se acota en 1); el día menos prorrateado da 329,10 € y no hay forma de obtener 329,99 € porque el prorrateo por días de 330 euros nunca cae en ese céntimo |
| `530,00 €` | art. 12.1, «con un máximo de 530 euros anuales por cada descendiente» | tope de cada descendiente de `CanariasChildcareDeduction` | 530,00 € en el tope (5.000,00 € de gasto) y en 2.944,43, 2.944,44 y 2.944,45 € de gasto; el tope es por descendiente: dos descendientes con 5.000,00 € dan 1.060,00 €. Justo por debajo del tope, 2.900,00 € de gasto dan 522,00 €. El céntimo exacto anterior al tope no es observable, porque el 18 % de un gasto en céntimos enteros no produce 529,99 € |
| `46.455,00 €` | art. 12.2, «no hayan obtenido rentas por importe superior a 46.455 euros» | requisito de renta en tributación individual | deducción en 46.454,99 € y en 46.455,00 € exactos; `$0` en 46.455,01 €, y también en 46.455,01 € cuando sale de sumar una base general de 40.000,00 € y una del ahorro de 6.455,01 € |
| `61.770,00 €` | art. 12.2, «si la renta de la unidad familiar no excede de 61.770 euros» | requisito de renta en tributación conjunta | deducción en 61.769,99 € y en 61.770,00 € exactos; `$0` en 61.770,01 €; con 50.000,00 € y conjunta hay deducción, aunque esa misma renta en individual no la daría |
| `18 %` | art. 12.1, «podrán deducirse el 18% de las cantidades satisfechas» | importe de cada descendiente | 180,00 € sobre 1.000,00 € de gasto |
| `tres años` | art. 12.1 y 12.3, «descendientes menores de 3 años» y «en el periodo impositivo en el que el niño cumpla los 3 años» | `months_meeting_requirements` de cada descendiente | 12 meses (periodo completo) dan la cuantía íntegra; 11 meses dan 165,00 € sobre 1.000,00 € de gasto, que es el año en que el niño cumple los 3 años; 0 meses no dan deducción y 13 meses se acotan en el periodo completo |

La edad de tres años y la cualificación del descendiente —progenitor o tutor, tutela o acogimiento no
remunerado, guardería autorizada, factura y número de identificación fiscal de la guardería— son del
llamador (ADR 003 §4.2): la lista de entradas solo lleva descendientes que ya dan derecho a la
deducción en el periodo, así que el umbral de tres años se prueba en los meses computados.

Las bases y los topes se prueban además en `$0` y en `$0.01`: la cuantía por menor del art. 11 bis.1
con 0 días de convivencia es `$0.00` y con 1 día es `$0.90`; el 18 % de `$0` y de `$0.01` de gasto no
llega al céntimo de deducción y las dos salidas quedan en `$0.00`.

Las tres clases de entrada del ticket se cubren así:

- `negative_money`: un gasto de custodia negativo es un dato fuera de dominio del llamador y se acota
  en `$0` antes del porcentaje (ADR 003 §4.1), y un número de días o de meses negativo se acota en
  cero a través de la proporción en `[0, 1]`.
- `zero_divisor`: `taxpayers_sharing_deduction` en `0` —el divisor del reparto por partes iguales de
  los arts. 11 bis.3 y 12.3, campo `fostered` del ticket— se blinda con `Integer.max of (…, 1)` en
  los dos *scope* y la cuantía íntegra se conserva.
- `empty_and_singleton_list`: las dos listas de entrada, vacía y con un solo elemento.

Los importes esperados están calculados a mano desde los dos artículos, con una sola conversión a
`money` por menor o descendiente (ADR 003 §3.c.1 y §3.d.1): art. 11 bis, `330 × min(1; días ÷ 365) ÷
cotitulares`; art. 12, `min(18 % × gasto; 530) × meses ÷ 12 ÷ cotitulares`, y cero si no se cumple el
requisito de renta del art. 12.2.

## 1. Artículo 11 bis — 330 euros por menor y periodo completo (art. 11 bis.1)

```catala
#[test]
declaration scope Test_W2CA13_Art11bis_Cuantia_Integra:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Cuantia_Integra:
  # Un menor con convivencia en la totalidad del periodo impositivo y un solo contribuyente con
  # derecho: 330,00 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $330.00
  assertion result.foster_care_deduction > $329.99
  assertion result.foster_care_deduction < $330.01

#[test]
declaration scope Test_W2CA13_Art11bis_Frontera_Inferior_Un_Dia_Menos:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Frontera_Inferior_Un_Dia_Menos:
  # Frontera `u - 1 día`: 364 días de convivencia sobre 365; 330 × 364 ÷ 365 = 329,0958... ->
  # 329,10 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 364
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $329.10

#[test]
declaration scope Test_W2CA13_Art11bis_Frontera_Superior_Ano_Bisiesto:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Frontera_Superior_Ano_Bisiesto:
  # Frontera `u + 1 día`: 366 días de convivencia; la proporción se acota en 1 y la cuantía sigue
  # siendo 330,00 euros, nunca superior a los 330 euros del precepto.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 366
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $330.00

#[test]
declaration scope Test_W2CA13_Art11bis_Cero_Dias:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Cero_Dias:
  # `$0` de convivencia: 0 días no devengan cuantía alguna.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 0
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $0.00

#[test]
declaration scope Test_W2CA13_Art11bis_Un_Dia:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Un_Dia:
  # Un día de convivencia: 330 ÷ 365 = 0,9041... -> 0,90 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 1
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $0.90

#[test]
declaration scope Test_W2CA13_Art11bis_Dias_Negativos:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Dias_Negativos:
  # Clase `negative_money`: un número de días negativo es un dato fuera de dominio del llamador; la
  # proporción se acota en `[0, 1]` y la cuantía en `$0` (ADR 003 §4.1).
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: -30
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $0.00
```

## 2. Artículo 11 bis — prorrateo por días reales de convivencia (art. 11 bis.1)

```catala
#[test]
declaration scope Test_W2CA13_Art11bis_Mitad_Del_Periodo_182_Dias:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Mitad_Del_Periodo_182_Dias:
  # 182 de los 365 días: 330 × 182 ÷ 365 = 164,5479... -> 164,55 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 182
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $164.55

#[test]
declaration scope Test_W2CA13_Art11bis_Mitad_Del_Periodo_183_Dias:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Mitad_Del_Periodo_183_Dias:
  # 183 de los 365 días: 330 × 183 ÷ 365 = 165,4520... -> 165,45 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 183
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $165.45

#[test]
declaration scope Test_W2CA13_Art11bis_Dos_Menores:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Dos_Menores:
  # Dos menores con convivencia completa: 330,00 + 330,00 = 660,00 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 };
      Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $660.00
```

## 3. Artículo 11 bis.2 — la adopción en el periodo impositivo (art. 11 bis.2)

```catala
#[test]
declaration scope Test_W2CA13_Art11bis_Adopcion_En_El_Periodo:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Adopcion_En_El_Periodo:
  # «No dará lugar a esta deducción cuando la adopción del menor se produzca durante el periodo
  # impositivo»: la cuantía del menor adoptado es cero.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: true
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $0.00

#[test]
declaration scope Test_W2CA13_Art11bis_Adopcion_De_Uno_De_Dos_Menores:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Adopcion_De_Uno_De_Dos_Menores:
  # La adopción anula la cuantía del menor adoptado y no la de los demás: solo suman los 330,00
  # euros del menor que sigue en acogimiento.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: true
      -- taxpayers_sharing_deduction: 1 };
      Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 1 } ]
  assertion result.foster_care_deduction = $330.00
```

## 4. Artículo 11 bis.3 — prorrateo entre contribuyentes (art. 11 bis.3)

```catala
#[test]
declaration scope Test_W2CA13_Art11bis_Prorrateo_Dos_Contribuyentes:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Prorrateo_Dos_Contribuyentes:
  # «por partes iguales» entre dos contribuyentes con derecho: 330,00 ÷ 2 = 165,00 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 2 } ]
  assertion result.foster_care_deduction = $165.00

#[test]
declaration scope Test_W2CA13_Art11bis_Prorrateo_Tres_Contribuyentes:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Prorrateo_Tres_Contribuyentes:
  # Tres contribuyentes con derecho: 330,00 ÷ 3 = 110,00 euros.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 3 } ]
  assertion result.foster_care_deduction = $110.00

#[test]
declaration scope Test_W2CA13_Art11bis_Prorrateo_Divisor_Cero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Prorrateo_Divisor_Cero:
  # Clase `zero_divisor`: cero contribuyentes con derecho es un dato fuera de dominio; el divisor
  # se blinda con `Integer.max of (…, 1)` y la cuantía íntegra se conserva.
  definition result.fostered_minors equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasFosteredMinor {
      -- foster_care_days_in_period: 365
      -- adopted_within_period: false
      -- taxpayers_sharing_deduction: 0 } ]
  assertion result.foster_care_deduction = $330.00

#[test]
declaration scope Test_W2CA13_Art11bis_Lista_Vacia:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasFosterCareDeduction

scope Test_W2CA13_Art11bis_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin menores en acogimiento no hay deducción.
  definition result.fostered_minors equals []
  assertion result.foster_care_deduction = $0.00
```

## 5. Artículo 12.1 — el 18 % y el tope de 530 euros por descendiente (art. 12.1)

```catala
#[test]
declaration scope Test_W2CA13_Art12_Dieciocho_Por_Ciento:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Dieciocho_Por_Ciento:
  # «el 18% de las cantidades satisfechas»: 18 % × 1.000,00 = 180,00 euros, por debajo del tope y
  # con el periodo completo y un solo contribuyente.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Tope_Por_Descendiente:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Tope_Por_Descendiente:
  # «con un máximo de 530 euros anuales por cada descendiente»: el 18 % de 5.000,00 son 900,00 y la
  # cuantía se queda en el tope.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $5,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00

#[test]
declaration scope Test_W2CA13_Art12_Tope_Frontera_Inferior:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Tope_Frontera_Inferior:
  # Frontera `u - 0,01` del tope: 18 % × 2.944,39 = 529,9902, que queda en 529,99 euros, el céntimo
  # inmediatamente inferior al máximo de 530 euros por descendiente.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $2,944.39
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $529.99

#[test]
declaration scope Test_W2CA13_Art12_Tope_En_El_Umbral:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Tope_En_El_Umbral:
  # Frontera `u`: 18 % × 2.944,44 = 529,9992, que redondea a 530,00.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $2,944.44
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00

#[test]
declaration scope Test_W2CA13_Art12_Tope_Frontera_Superior:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Tope_Frontera_Superior:
  # Frontera `u + 0,01` del tope: 18 % × 2.944,45 = 530,001 y el tope muerde: 530,00 euros, nunca
  # 530,01.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $2,944.45
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $530.00
  assertion result.childcare_deduction < $530.01

#[test]
declaration scope Test_W2CA13_Art12_Justo_Por_Debajo_Del_Tope:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Justo_Por_Debajo_Del_Tope:
  # 18 % × 2.900,00 = 522,00 euros: el tope no se alcanza.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $2,900.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $522.00

#[test]
declaration scope Test_W2CA13_Art12_Tope_De_Cada_Descendiente:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Tope_De_Cada_Descendiente:
  # El tope se agota por descendiente y no por declaración: dos descendientes con 5.000,00 euros de
  # gasto dan 530,00 + 530,00 = 1.060,00 euros.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $5,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 };
      Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $5,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $1,060.00

#[test]
declaration scope Test_W2CA13_Art12_Dos_Descendientes:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Dos_Descendientes:
  # Dos descendientes con 1.000,00 euros cada uno: 180,00 + 180,00 = 360,00 euros.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 };
      Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $360.00
```

## 6. Artículo 12.1 — gasto en `$0`, en `$0.01` y gasto negativo (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_W2CA13_Art12_Gasto_Cero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Gasto_Cero:
  # `$0` de gasto: sin cantidad satisfecha no hay deducción.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $0
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2CA13_Art12_Gasto_Un_Centimo:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Gasto_Un_Centimo:
  # `$0.01` de gasto: el 18 % de un céntimo es 0,0018 y no llega al céntimo de deducción.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $0.01
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2CA13_Art12_Gasto_Negativo:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Gasto_Negativo:
  # Clase `negative_money`: un gasto negativo es un dato fuera de dominio y la deducción en cuota no
  # puede ser negativa (ADR 003 §4.1).
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: -$1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

## 7. Artículo 12.3 — proporción por meses y reparto entre contribuyentes (art. 12.3)

```catala
#[test]
declaration scope Test_W2CA13_Art12_Meses_Once_Ano_De_Los_Tres:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Meses_Once_Ano_De_Los_Tres:
  # El año en que el niño cumple los 3 años con once meses de requisitos: 180,00 × 11 ÷ 12 = 165,00
  # euros. La cuantía y el tope se prorratean por el mismo factor.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 11
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $165.00

#[test]
declaration scope Test_W2CA13_Art12_Meses_Uno:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Meses_Uno:
  # Un solo mes de requisitos: 180,00 ÷ 12 = 15,00 euros.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 1
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $15.00

#[test]
declaration scope Test_W2CA13_Art12_Meses_Cero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Meses_Cero:
  # Ningún mes de requisitos: no hay proporción del periodo que aplicar y la deducción es cero.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 0
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2CA13_Art12_Meses_Trece_Acotados:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Meses_Trece_Acotados:
  # Trece meses es un dato fuera de dominio: la proporción se acota en 1 y la cuantía no supera los
  # 180,00 euros del periodo completo.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 13
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Meses_Negativos:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Meses_Negativos:
  # Clase `negative_money`: un número de meses negativo se acota en `[0, 1]` y no resta.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: -3
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2CA13_Art12_Prorrateo_Dos_Contribuyentes:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Prorrateo_Dos_Contribuyentes:
  # «su importe se prorrateará entre ellos por partes iguales»: 180,00 ÷ 2 = 90,00 euros.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 2 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $90.00

#[test]
declaration scope Test_W2CA13_Art12_Prorrateo_Divisor_Cero:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Prorrateo_Divisor_Cero:
  # Clase `zero_divisor`: el divisor se blinda con `Integer.max of (…, 1)` y la cuantía íntegra se
  # conserva.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 0 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Meses_Y_Prorrateo_Combinados:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Meses_Y_Prorrateo_Combinados:
  # Seis meses y dos contribuyentes con 5.000,00 euros de gasto: el tope de 530,00 × 6 ÷ 12 ÷ 2 =
  # 132,50 euros.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $5,000.00
      -- months_meeting_requirements: 6
      -- taxpayers_sharing_deduction: 2 } ]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $132.50

#[test]
declaration scope Test_W2CA13_Art12_Lista_Vacia:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes no hay deducción.
  definition result.childcare_expenses equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

## 8. Artículo 12.2 — requisito de renta en tributación individual (46.455 euros)

```catala
#[test]
declaration scope Test_W2CA13_Art12_Renta_Individual_Frontera_Inferior:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Individual_Frontera_Inferior:
  # Frontera `u - 0,01`: renta de 46.454,99 euros, por debajo del límite; la deducción se practica
  # íntegra.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Renta_Individual_En_El_Umbral:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Individual_En_El_Umbral:
  # Frontera `u`: 46.455,00 euros exactos. «No superior a» es una cota cerrada (ADR 003 §1.1) y la
  # deducción se practica.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Renta_Individual_Frontera_Superior:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Individual_Frontera_Superior:
  # Frontera `u + 0,01`: 46.455,01 euros; el requisito del art. 12.2 no se cumple y no se practica
  # deducción alguna.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

## 9. Artículo 12.2 — la renta es la base general más la del ahorro

```catala
#[test]
declaration scope Test_W2CA13_Art12_Renta_Suma_De_Las_Dos_Bases:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Suma_De_Las_Dos_Bases:
  # 40.000,00 + 6.455,01 = 46.455,01 euros: cada base por separado queda por debajo del umbral y la
  # suma lo supera, así que el requisito del art. 12.2 no se cumple.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

## 10. Artículo 12.2 — requisito de renta en tributación conjunta (61.770 euros)

```catala
#[test]
declaration scope Test_W2CA13_Art12_Renta_Conjunta_Frontera_Inferior:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Conjunta_Frontera_Inferior:
  # Frontera `u - 0,01`: 61.769,99 euros de renta de la unidad familiar.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Renta_Conjunta_En_El_Umbral:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Conjunta_En_El_Umbral:
  # Frontera `u`: 61.770,00 euros exactos. «No excede de» es una cota cerrada (ADR 003 §1.1) y el
  # requisito se entiende cumplido.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Renta_Conjunta_Frontera_Superior:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Conjunta_Frontera_Superior:
  # Frontera `u + 0,01`: 61.770,01 euros; no hay deducción.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00

#[test]
declaration scope Test_W2CA13_Art12_Renta_Conjunta_Entre_Los_Dos_Umbrales:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Conjunta_Entre_Los_Dos_Umbrales:
  # 30.000,00 + 20.000,00 = 50.000,00 euros: por encima de los 46.455 euros del contribuyente
  # individual y por debajo de los 61.770 de la unidad familiar, así que en conjunta hay deducción.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $180.00

#[test]
declaration scope Test_W2CA13_Art12_Renta_Individual_Entre_Los_Dos_Umbrales:
  output result scope Canarias_foster_care_and_childcare_deductions.CanariasChildcareDeduction

scope Test_W2CA13_Art12_Renta_Individual_Entre_Los_Dos_Umbrales:
  # La misma renta de 50.000,00 euros en tributación individual supera los 46.455 euros del art.
  # 12.2 y no da derecho a la deducción.
  definition result.childcare_expenses equals
    [ Canarias_foster_care_and_childcare_deductions.CanariasChildcareExpense {
      -- deductible_expenses: $1,000.00
      -- months_meeting_requirements: 12
      -- taxpayers_sharing_deduction: 1 } ]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```
