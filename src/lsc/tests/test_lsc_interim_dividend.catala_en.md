> Using Lsc_interim_dividend

# Tests (Coder) — W4-LSC-04 Cantidades a cuenta de dividendos (art. 277 LSC)

## 0. Cobertura

`LscInterimDividendMaximum` (art. 277.b)): la resta de las tres deducciones sobre el resultado desde
el cierre, la cuantía máxima en `$0.00`, `$0.01` y `$0.02` —la frontera del umbral `$0.01`—, la
cuantía máxima negativa del arbitraje (`-$100.00` con `$1,000.00`, `$600.00`, `$300.00` y `$200.00`,
ADR 030 §4.2), el resultado desde el cierre consumido (`-$35,000.00`), la reversión de pérdidas
negativas (`-$10,000.00` y `-$0.01`) y la reserva legal más la estatutaria (`$300.00` de dotación,
que es `$200.00` de legal más `$100.00` de estatutaria, ADR 030 §4.3).

`LscInterimDividendRequirement` (art. 277, párrafo introductorio y letras a) y b)): la cantidad igual
al máximo se admite y el exceso empieza en el céntimo siguiente (`$64,999.99`, `$65,000.00`,
`$65,000.01` y `$65,000.02`); la frontera del umbral `$0` con un máximo de `$0.00` en `$0.00`,
`$0.01` y `$0.02`; el máximo negativo con la cantidad en el propio máximo (`-$100.00`, exceso
`$0.00`), un céntimo por encima (`-$99.99`, exceso `$0.01`) y en `$0.00` (exceso `$100.00`); y cada
una de las dos condiciones del acuerdo por separado, con la cantidad respetando el límite.

Cada umbral del backlog se prueba en su frontera: `$0` en `$0.00` y `$0.01`, y `$0.01` en `$0.00`,
`$0.01` y `$0.02`. La clase de borde `negative_money` se cubre con `-$0.01`, `-$5,000.00`,
`-$10,000.00`, `-$15,000.00`, `-$35,000.00`, `-$99.99`, `-$100.00` y `-$100.01`.

## 1. Art. 277.b) — la cuantía máxima, sin suelo

```catala
#[test]
declaration scope Test_Art277b_Maximo_Basico:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Maximo_Basico:
  # Art. 277.b): 100,000.00 - (10,000.00 + 5,000.00 + 20,000.00) = 65,000.00.
  definition result.results_since_last_financial_year_end equals $100,000.00
  definition result.prior_years_losses equals $10,000.00
  definition result.mandatory_reserve_endowment equals $5,000.00
  definition result.estimated_tax_payable equals $20,000.00
  assertion result.interim_dividend_maximum = $65,000.00
```
```catala
#[test]
declaration scope Test_Art277b_Sin_Deducciones:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Sin_Deducciones:
  # Art. 277.b) en el $0.00 de las tres deducciones: 100,000.00 - 0.00 = 100,000.00.
  definition result.results_since_last_financial_year_end equals $100,000.00
  definition result.prior_years_losses equals $0.00
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = $100,000.00
```
```catala
#[test]
declaration scope Test_Art277b_Maximo_En_Cero:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Maximo_En_Cero:
  # Art. 277.b) y umbral de $0: el resultado desde el cierre queda íntegramente consumido por las
  # deducciones y la cuantía máxima es 0.00, sin suelo que la desplace.
  definition result.results_since_last_financial_year_end equals $300.00
  definition result.prior_years_losses equals $200.00
  definition result.mandatory_reserve_endowment equals $100.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = $0.00
```
```catala
#[test]
declaration scope Test_Art277b_Maximo_Un_Centimo:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Maximo_Un_Centimo:
  # Art. 277.b) y umbral de $0.01: un céntimo de resultado libre deja 0.01 distribuible.
  definition result.results_since_last_financial_year_end equals $300.01
  definition result.prior_years_losses equals $200.00
  definition result.mandatory_reserve_endowment equals $100.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = $0.01
```
```catala
#[test]
declaration scope Test_Art277b_Maximo_Dos_Centimos:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Maximo_Dos_Centimos:
  # Art. 277.b) y umbral de $0.01 un céntimo por encima: 300.02 - 300.00 = 0.02.
  definition result.results_since_last_financial_year_end equals $300.02
  definition result.prior_years_losses equals $200.00
  definition result.mandatory_reserve_endowment equals $100.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = $0.02
```
```catala
#[test]
declaration scope Test_Art277b_Maximo_Negativo_Arbitraje:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Maximo_Negativo_Arbitraje:
  # Art. 277.b) y ADR 030 §4.2: 1,000.00 - (600.00 + 300.00 + 200.00) = -100.00. La cuantía no se
  # acota en $0 y se publica con su signo, porque dice al llamador cuánto falta.
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $600.00
  definition result.mandatory_reserve_endowment equals $300.00
  definition result.estimated_tax_payable equals $200.00
  assertion result.interim_dividend_maximum = -$100.00
```
```catala
#[test]
declaration scope Test_Art277b_Resultado_Cero:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Resultado_Cero:
  # Art. 277.b) en el $0.00 del resultado desde el cierre: 0.00 - 35,000.00 = -35,000.00, signo que
  # se conserva (ADR 030 §4.2).
  definition result.results_since_last_financial_year_end equals $0.00
  definition result.prior_years_losses equals $10,000.00
  definition result.mandatory_reserve_endowment equals $5,000.00
  definition result.estimated_tax_payable equals $20,000.00
  assertion result.interim_dividend_maximum = -$35,000.00
```
```catala
#[test]
declaration scope Test_Art277b_Perdidas_Negativas:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Perdidas_Negativas:
  # Art. 277.b), ADR 023 §2 y ADR 030 §0.3: una pérdida de ejercicios anteriores negativa
  # (reversión) minora la deducción y sube el máximo: 100,000.00 - (-10,000.00 + 5,000.00 +
  # 20,000.00) = 85,000.00.
  definition result.results_since_last_financial_year_end equals $100,000.00
  definition result.prior_years_losses equals -$10,000.00
  definition result.mandatory_reserve_endowment equals $5,000.00
  definition result.estimated_tax_payable equals $20,000.00
  assertion result.interim_dividend_maximum = $85,000.00
```
```catala
#[test]
declaration scope Test_Art277b_Perdidas_Negativas_Un_Centimo:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Perdidas_Negativas_Un_Centimo:
  # Art. 277.b) y ADR 023 §2 en el céntimo: una reversión de -0.01 sube el máximo a 100,000.01 sin
  # acotar el sustraendo en $0.
  definition result.results_since_last_financial_year_end equals $100,000.00
  definition result.prior_years_losses equals -$0.01
  definition result.mandatory_reserve_endowment equals $0.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = $100,000.01
```
```catala
#[test]
declaration scope Test_Art277b_Reserva_Legal_Y_Estatutaria:
  output result scope Lsc_interim_dividend.LscInterimDividendMaximum

scope Test_Art277b_Reserva_Legal_Y_Estatutaria:
  # Art. 277.b) y ADR 030 §4.3: «las reservas obligatorias por ley o por disposición estatutaria»
  # entran sumadas; con la legal sola (200.00) el máximo sería 800.00 y con las dos (200.00 +
  # 100.00) es 700.00.
  definition result.results_since_last_financial_year_end equals $1,000.00
  definition result.prior_years_losses equals $0.00
  definition result.mandatory_reserve_endowment equals $300.00
  definition result.estimated_tax_payable equals $0.00
  assertion result.interim_dividend_maximum = $700.00
```

## 2. Art. 277 — las condiciones del acuerdo y el exceso

```catala
#[test]
declaration scope Test_Art277_Admisible_En_El_Maximo:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Admisible_En_El_Maximo:
  # Art. 277.b) y ADR 003 §1.1: «no podrá exceder» es `<=`, de modo que la cantidad igual al máximo
  # se admite y el exceso es 0.00.
  definition result.interim_dividend_amount equals $65,000.00
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```
```catala
#[test]
declaration scope Test_Art277_Exceso_Un_Centimo:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Exceso_Un_Centimo:
  # Art. 277.b): 65,000.01 - 65,000.00 = 0.01 y la distribución no es admisible aunque las dos
  # condiciones del acuerdo se cumplan.
  definition result.interim_dividend_amount equals $65,000.01
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.01
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Exceso_Dos_Centimos:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Exceso_Dos_Centimos:
  # Art. 277.b) un céntimo por encima del umbral de $0.01: 65,000.02 - 65,000.00 = 0.02.
  definition result.interim_dividend_amount equals $65,000.02
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.02
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Por_Debajo_Un_Centimo:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Por_Debajo_Un_Centimo:
  # Art. 277.b) y ADR 030 §0.3: un céntimo por debajo del máximo se admite y el exceso se acota en
  # $0.00, porque un exceso negativo es una contradicción en los términos.
  definition result.interim_dividend_amount equals $64,999.99
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```
```catala
#[test]
declaration scope Test_Art277_Maximo_Cero_Cantidad_Cero:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Maximo_Cero_Cantidad_Cero:
  # Art. 277.b) y umbral de $0 en $0.00: sin resultado libre, una cantidad a cuenta de 0.00 no
  # excede el máximo de 0.00.
  definition result.interim_dividend_amount equals $0.00
  definition result.interim_dividend_maximum equals $0.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```
```catala
#[test]
declaration scope Test_Art277_Maximo_Cero_Un_Centimo:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Maximo_Cero_Un_Centimo:
  # Art. 277.b) y umbral de $0.01 contra un máximo de $0.00: el primer céntimo ya excede.
  definition result.interim_dividend_amount equals $0.01
  definition result.interim_dividend_maximum equals $0.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.01
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Maximo_Cero_Dos_Centimos:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Maximo_Cero_Dos_Centimos:
  # Art. 277.b) un céntimo por encima del umbral de $0.01 contra un máximo de $0.00: exceso 0.02.
  definition result.interim_dividend_amount equals $0.02
  definition result.interim_dividend_maximum equals $0.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.02
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Maximo_Negativo_Cantidad_Cero:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Maximo_Negativo_Cantidad_Cero:
  # Art. 277.b), ADR 030 §4.2 y §4.3.1: con un máximo de -100.00 ninguna cantidad cabe, y una de
  # 0.00 excede en todo el máximo; es la aritmética literal de «no podrá exceder».
  definition result.interim_dividend_amount equals $0.00
  definition result.interim_dividend_maximum equals -$100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $100.00
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Maximo_Negativo_Cantidad_Igual_Al_Maximo:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Maximo_Negativo_Cantidad_Igual_Al_Maximo:
  # Art. 277.b) y ADR 030 §4.2: la cantidad igual al máximo negativo (-100.00) no excede y el
  # exceso es 0.00; el suelo del exceso no se alcanza nunca con un máximo negativo.
  definition result.interim_dividend_amount equals -$100.00
  definition result.interim_dividend_maximum equals -$100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```
```catala
#[test]
declaration scope Test_Art277_Maximo_Negativo_Cantidad_Un_Centimo_Menos:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Maximo_Negativo_Cantidad_Un_Centimo_Menos:
  # Art. 277.b) y ADR 030 §4.2: el céntimo que separa «no exceder» de exceder con un máximo
  # negativo: -99.99 - (-100.00) = 0.01 y la distribución no es admisible.
  definition result.interim_dividend_amount equals -$99.99
  definition result.interim_dividend_maximum equals -$100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.01
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Maximo_Negativo_Cantidad_Un_Centimo_Mas:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Maximo_Negativo_Cantidad_Un_Centimo_Mas:
  # Art. 277.b): un céntimo por debajo del máximo negativo (-100.01) no excede y el exceso se acota
  # en 0.00.
  definition result.interim_dividend_amount equals -$100.01
  definition result.interim_dividend_maximum equals -$100.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```
```catala
#[test]
declaration scope Test_Art277_Sin_Acuerdo:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Sin_Acuerdo:
  # Art. 277, párrafo introductorio: sin acuerdo de la junta general ni de los administradores la
  # distribución no es admisible, aunque la cantidad respete el límite y haya liquidez.
  definition result.interim_dividend_amount equals $10,000.00
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals false
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Sin_Estado_De_Liquidez:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Sin_Estado_De_Liquidez:
  # Art. 277.a): sin el estado contable que ponga de manifiesto liquidez suficiente la distribución
  # no es admisible, aunque haya acuerdo y la cantidad respete el límite.
  definition result.interim_dividend_amount equals $10,000.00
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals false
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Sin_Acuerdo_Ni_Liquidez:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Sin_Acuerdo_Ni_Liquidez:
  # Art. 277, párrafo introductorio y letra a): las condiciones se exigen a la vez y ninguna se
  # presume; sin las dos, la distribución no es admisible.
  definition result.interim_dividend_amount equals $10,000.00
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals false
  definition result.sufficient_liquidity_statement equals false
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = false
```
```catala
#[test]
declaration scope Test_Art277_Cantidad_Negativa:
  output result scope Lsc_interim_dividend.LscInterimDividendRequirement

scope Test_Art277_Cantidad_Negativa:
  # ADR 003 §4.4 y ADR 030 §0.3: una cantidad a cuenta negativa es un dato fuera de dominio del
  # llamador (el art. 277 regula una distribución, no una aportación). El módulo no la corrige: no
  # excede el máximo y el exceso se queda en 0.00.
  definition result.interim_dividend_amount equals -$5,000.00
  definition result.interim_dividend_maximum equals $65,000.00
  definition result.agreed_by_general_meeting_or_directors equals true
  definition result.sufficient_liquidity_statement equals true
  assertion result.interim_dividend_excess = $0.00
  assertion result.interim_dividend_admissible = true
```
