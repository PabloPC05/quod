> Using Canarias_relocation_and_unemployment_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-16 Deducciones por traslado de residencia entre islas y por contribuyentes desempleados

Cada umbral del BOE se prueba en sus dos lados y en el céntimo que lo desplaza (`u - 0,01`, `u`,
`u + 0,01`), y cada importe que puede quedar a cero se prueba en `$0` y en `$0.01`, como fija el
protocolo de la Oleada 2.

- **Art. 8.1 y 8.2 (`$300.00`):** 300 euros es la cuantía legal, no un umbral que se compare, así que
  se prueba como importe —con un contribuyente y con dos— y su frontera se ejercita por el lado del
  tope del art. 8.1, que sí es una comparación: cuota de 299,99, 300,00 y 300,01 euros.
- **Art. 8.4 (`$46,455.00` y `$61,770.00`):** «no hayan obtenido rentas … por importe superior a» es
  `<=` (ADR 003 §1.1), de modo que el importe exacto conserva el derecho y el céntimo siguiente lo
  pierde. Los dos umbrales se prueban en individual y en conjunta, y la renta se mide sobre la suma
  de las dos bases (art. 17 del texto refundido).
- **Art. 16 bis (`$120.00`):** 120 euros es la cuantía legal, no un umbral, y el precepto no la
  compara con nada; se prueba con un contribuyente y con dos.
- **Art. 16 bis, guion primero (seis meses):** «más de seis meses» es `> 6` sobre un número entero de
  meses: se prueban 5, 6 y 7.
- **Art. 16 bis, guion segundo (`$15,876.00` y `$22,000.00`):** el extremo inferior es estricto
  («superior a») y el superior entra en el derecho («igual o inferior a»); se prueban los dos en sus
  tres puntos, y el tramo no se dobla en conjunta, que es lo que dice el precepto.
- **Art. 16 bis, guion tercero (`$1,600.00`):** «no podrá superar» es `<=`; se prueba en 1.599,99,
  1.600,00 y 1.600,01.
- **Clase `negative_money`:** cantidades negativas fuera de dominio. Un número negativo de
  contribuyentes deja las dos deducciones en `$0` (ADR 003 §4.1); una cuota negativa deja el tope del
  art. 8.1 en `$0`; y una base negativa del guion tercero del art. 16 bis sí cumple el requisito, que
  es lo que dice «no podrá superar» (decisión 10 del módulo).
- **Clase `zero_divisor`:** no hay ninguna división en los dos *scope*; el cero del ticket es el del
  número de contribuyentes con derecho —`zero_divisor_fields: ["contributor"]`— y se prueba en 0, que
  deja la deducción en `$0.00`, y en el valor inmediatamente superior, que concede la cuantía íntegra.
- **Clase `boundary_dates`:** el período impositivo del ejercicio es el del devengo —último día del
  período, `|2026-12-31|` para 2026 (art. 61.3.ª LIRPF y ADR 003 §2.4)—, pero ninguno de los dos
  *scope* recibe fechas ni las comprueba (decisión 13 del módulo): no hay aquí una frontera de fechas
  que probar.

Los tres `internal` de la spec congelada (`income_limit_met`, `unemployment_period_met` e
`income_conditions_met`) no son salidas del *scope* y no se pueden aseverar desde el test: cada
frontera se fija por el importe de la deducción, que pasa de `$0.00` a la cuantía legal al cruzar el
umbral, o por el tope del art. 8.1, que es el que recorta el importe.

## Artículo 8 — traslado de residencia entre islas

```catala
#[test]
declaration scope Test_W2CA16_Art8_Zero_Contributors:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Zero_Contributors:
  # Clase `zero_divisor`: el número de contribuyentes que trasladan su residencia es el cero del
  # ticket (`zero_divisor_fields: ["contributor"]`). Sin contribuyentes con derecho no hay cuantía
  # que multiplicar y la deducción es `$0.00`. El período del devengo es `|2026-12-31|` (art. 61.3.ª
  # LIRPF y ADR 003 §2.4), que el *scope* no recibe (decisión 13 del módulo).
  definition result.relocating_contributors_count equals 0
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_One_Contributor:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_One_Contributor:
  # Art. 8.1: con un contribuyente que traslada su residencia y una cuota procedente de rendimientos
  # del trabajo y de actividades económicas que no recorta, la deducción es la cuantía legal, 300,00
  # euros.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Count_Minus_One:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Count_Minus_One:
  # Clase `negative_money`: un número negativo de contribuyentes es un dato fuera de dominio y no
  # tiene encaje legal; se acota en 0 antes de multiplicar y la deducción queda en `$0.00`
  # (ADR 003 §4.1).
  definition result.relocating_contributors_count equals -1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Two_Contributors_Joint:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Two_Contributors_Joint:
  # Art. 8.2: en tributación conjunta la deducción de 300 euros «se aplicará … a cada uno de los
  # contribuyentes que traslade su residencia», de modo que dos contribuyentes con derecho dan
  # 600,00 euros.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Two_Contributors_Quota_Limit_Binds:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Two_Contributors_Quota_Limit_Binds:
  # Art. 8.1 y 8.2: el límite de la parte autonómica de la cuota íntegra procedente de rendimientos
  # del trabajo y de actividades económicas recae sobre el importe total, que en conjunta se calcula
  # de forma conjunta para todos los contribuyentes con derecho (decisión 4 del módulo): con cuota de
  # 400,00 los 600,00 de los dos contribuyentes quedan recortados a 400,00.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $400.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Quota_Limit_Below_Cent:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Quota_Limit_Below_Cent:
  # Frontera del tope del art. 8.1 por su lado inferior: con cuota de 299,99 euros manda el tope y no
  # la cuantía de 300,00.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $299.99
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Quota_Limit_Exactly:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Quota_Limit_Exactly:
  # Frontera del tope del art. 8.1 en su importe exacto: con cuota de 300,00 euros la deducción no se
  # recorta, porque el precepto limita con «con el límite de» y el importe que lo alcanza no lo
  # supera.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $300.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Quota_Limit_Above_Cent:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Quota_Limit_Above_Cent:
  # Frontera del tope del art. 8.1 un céntimo por encima: con cuota de 300,01 euros el tope ya no
  # muerde y la deducción es la cuantía legal íntegra. Con la cuantía de 300,00 euros, que es exacta,
  # el único paso a `money` no tiene fracción de céntimo que redondear (ADR 003 §3.d).
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $300.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Quota_Limit_Zero:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Quota_Limit_Zero:
  # El importe `$0` del tope, probado en `$0`: sin cuota procedente de rendimientos del trabajo y de
  # actividades económicas no hay nada que minorar y la deducción queda en `$0.00`.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Quota_Limit_One_Cent:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Quota_Limit_One_Cent:
  # El importe `$0` del tope, probado en `$0.01`: un solo céntimo de cuota limita la deducción a ese
  # céntimo.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Quota_Limit_Negative:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Quota_Limit_Negative:
  # Clase `negative_money`: una cuota negativa es un dato fuera de dominio; el tope es una minoración
  # y se acota en `$0` (ADR 003 §4.1), de modo que no puede dejar una deducción negativa.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals -$1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Individual_Below:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Individual_Below:
  # Art. 8.4, lado de dentro del umbral de 46.455,00 euros en tributación individual: 46.454,99 dan
  # derecho («por importe superior a» es `>`, ADR 003 §1.1).
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Individual_Exactly:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Individual_Exactly:
  # Art. 8.4: 46.455,00 euros exactos no son «por importe superior a 46.455 euros» y conservan el
  # derecho a la deducción.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Individual_Above:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Individual_Above:
  # Art. 8.4: 46.455,01 euros son rentas por importe superior al umbral y excluyen de la deducción.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Individual_Joint_Threshold_Does_Not_Apply:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Individual_Joint_Threshold_Does_Not_Apply:
  # Art. 8.4: el umbral de 61.770 euros es el de la tributación conjunta y no alcanza a quien tributa
  # individualmente: 61.770,00 euros en individual quedan fuera del derecho.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Joint_Below:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Joint_Below:
  # Art. 8.4, umbral de 61.770,00 euros en tributación conjunta por su lado de dentro: 61.769,99 dan
  # derecho a la cuantía de cada contribuyente.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Joint_Exactly:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Joint_Exactly:
  # Art. 8.4: 61.770,00 euros exactos en tributación conjunta no superan el umbral de la unidad
  # familiar y conservan el derecho.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Joint_Above:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Joint_Above:
  # Art. 8.4: 61.770,01 euros en tributación conjunta superan el umbral de la unidad familiar.
  definition result.relocating_contributors_count equals 2
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Sums_Both_Bases_Above:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Sums_Both_Bases_Above:
  # Art. 8.4 con el art. 17 del texto refundido: la renta es la base imponible general más la del
  # ahorro, y son las dos juntas las que superan 46.455,00 euros (40.000,00 + 6.455,01).
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.01
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art8_Income_Sums_Both_Bases_Exactly:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasIslandRelocationDeduction
scope Test_W2CA16_Art8_Income_Sums_Both_Bases_Exactly:
  # Art. 8.4 con el art. 17: la suma de las dos bases es exactamente el umbral (40.000,00 + 6.455,00 =
  # 46.455,00) y el derecho se conserva.
  definition result.relocating_contributors_count equals 1
  definition result.regional_gross_tax_from_employment_and_business_income equals $10,000.00
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  assertion result.island_relocation_deduction = $300.00
```

## Artículo 16 bis — contribuyentes desempleados

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Qualifying:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Qualifying:
  # Art. 16 bis: un contribuyente que cumple los tres guiones percibe la cuantía de 120,00 euros. El
  # período del devengo es `|2026-12-31|` (art. 61.3.ª LIRPF y ADR 003 §2.4), que el *scope* no
  # recibe (decisión 13 del módulo).
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
  assertion result.unemployed_deduction > $119.99
  assertion result.unemployed_deduction < $120.01
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Zero_Contributors:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Zero_Contributors:
  # Clase `zero_divisor`: el cero del ticket es el del número de contribuyentes desempleados
  # (`zero_divisor_fields: ["contributor"]`). Sin contribuyentes en la situación de desempleo no hay
  # cuantía que multiplicar.
  definition result.unemployed_contributors_count equals 0
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Two_Contributors_Joint:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Two_Contributors_Joint:
  # Art. 16 bis, con el Manual de Renta 2025: en tributación conjunta la deducción la aplica «cada
  # uno de los contribuyentes integrados en la unidad familiar que se encuentre en la indicada
  # situación de desempleo», de modo que dos contribuyentes dan 240,00 euros. El tramo de
  # rendimientos íntegros del trabajo es el mismo en conjunta y no se dobla.
  definition result.unemployed_contributors_count equals 2
  definition result.legal_unemployment_months equals 12
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $240.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Count_Minus_One:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Count_Minus_One:
  # Clase `negative_money`: un número negativo de contribuyentes es un dato fuera de dominio; se
  # acota en 0 antes de multiplicar y la deducción queda en `$0.00` (ADR 003 §4.1).
  definition result.unemployed_contributors_count equals -1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Months_Five:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Months_Five:
  # Art. 16 bis, guion primero: cinco meses de desempleo no son «más de seis meses».
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 5
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Months_Six:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Months_Six:
  # Art. 16 bis, guion primero: «durante más de seis meses» es `> 6`, de modo que seis meses exactos
  # no alcanzan el requisito y el mes séptimo sí (ADR 003 §1.2.4, rango de enteros).
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 6
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Months_Seven:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Months_Seven:
  # Art. 16 bis, guion primero, lado de dentro: siete meses de desempleo ya son «más de seis meses».
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Below_Lower_Bound:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Below_Lower_Bound:
  # Art. 16 bis, guion segundo: «superior a 15.876 euros» es `>`, así que 15.875,99 quedan fuera del
  # tramo.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $15,875.99
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Lower_Bound_Exactly:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Lower_Bound_Exactly:
  # Art. 16 bis, guion segundo: 15.876,00 euros exactos no son «superior a 15.876 euros» y no abren
  # el tramo.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $15,876.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Above_Lower_Bound:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Above_Lower_Bound:
  # Art. 16 bis, guion segundo, lado de dentro del extremo inferior: 15.876,01 euros ya son
  # «superior a 15.876 euros».
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $15,876.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Below_Upper_Bound:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Below_Upper_Bound:
  # Art. 16 bis, guion segundo, lado de dentro del extremo superior: 21.999,99 euros siguen «igual o
  # inferior a 22.000 euros».
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $21,999.99
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Upper_Bound_Exactly:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Upper_Bound_Exactly:
  # Art. 16 bis, guion segundo: 22.000,00 euros exactos son «igual o inferior a 22.000 euros» y
  # entran en el tramo.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $22,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Above_Upper_Bound:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Above_Upper_Bound:
  # Art. 16 bis, guion segundo: 22.000,01 euros superan el extremo superior del tramo y excluyen de
  # la deducción.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $22,000.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Zero:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Zero:
  # El importe `$0` de los rendimientos íntegros del trabajo, probado en `$0`: sin rendimientos no
  # se entra en el tramo del guion segundo, que exige más de 15.876 euros.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $0.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_One_Cent:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_One_Cent:
  # El importe `$0` de los rendimientos íntegros del trabajo, probado en `$0.01`: un céntimo sigue
  # muy por debajo del extremo inferior del tramo.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $0.01
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Gross_Negative:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Gross_Negative:
  # Clase `negative_money`: unos rendimientos íntegros del trabajo negativos son un dato fuera de
  # dominio y no alcanzan el tramo del guion segundo.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals -$5,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Base_Below_Bound:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Base_Below_Bound:
  # Art. 16 bis, guion tercero: la base general más la del ahorro, excluida la parte de los
  # rendimientos del trabajo, es de 1.599,99 euros y no supera los 1.600 del precepto.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $20,000.00 + $1,599.99
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $20,000.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Base_Upper_Bound_Exactly:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Base_Upper_Bound_Exactly:
  # Art. 16 bis, guion tercero: «no podrá superar la cantidad de 1.600 euros» es `<=`, así que una
  # base de 1.600,00 euros exactos conserva el derecho (ADR 003 §1.1).
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $20,000.00 + $1,600.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $20,000.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Base_Above_Bound:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Base_Above_Bound:
  # Art. 16 bis, guion tercero: 1.600,01 euros de base superan la cantidad del precepto.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $20,000.00 + $1,600.01
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $20,000.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Base_Sums_Both_Bases_And_Savings_Exceeds:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Base_Sums_Both_Bases_And_Savings_Exceeds:
  # Art. 16 bis, guion tercero: la base del requisito suma la base imponible general y la del ahorro
  # (1.000,00 + 600,01 = 1.600,01, ya sin la parte de los rendimientos del trabajo, que es 0,00) y
  # supera la cantidad de 1.600 euros.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $600.01
  definition result.employment_income_in_tax_base equals $0.00
  assertion result.unemployed_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Base_Zero:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Base_Zero:
  # El importe `$0` de la base del guion tercero, probado en `$0`: sin rentas distintas de las del
  # trabajo, el requisito se cumple.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $20,000.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Base_One_Cent:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Base_One_Cent:
  # El importe `$0` de la base del guion tercero, probado en `$0.01`: un céntimo de renta distinta
  # de la del trabajo sigue sin superar la cantidad de 1.600 euros.
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $20,000.00
  assertion result.unemployed_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA16_Art16bis_Base_Negative:
  output result scope Canarias_relocation_and_unemployment_deductions.CanariasUnemployedDeduction
scope Test_W2CA16_Art16bis_Base_Negative:
  # Clase `negative_money`: la base del guion tercero se resta en `money` y puede ser negativa. Una
  # base negativa cumple «no podrá superar la cantidad de 1.600 euros» y recortarla falsearía la
  # comparación (decisión 10 del módulo, ADR 003 §4.1).
  definition result.unemployed_contributors_count equals 1
  definition result.legal_unemployment_months equals 7
  definition result.gross_employment_income equals $20,000.00
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.employment_income_in_tax_base equals $2,000.00
  assertion result.unemployed_deduction = $120.00
```
