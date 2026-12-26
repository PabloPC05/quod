> Using Navarre_income_estimation

# Tests (Oracle) — W2-NA-03 Estimación de rentas y operaciones vinculadas (Navarra, arts. 8 y 9)

**Oracle ciego.** Todos los resultados esperados de este fichero están calculados a mano desde el
texto fijado de la Ley Foral del IRPF de Navarra y de la `catala-metadata` congelada en
`docs/wave2_backlog/navarra.json` (huella `d74865da081a35df090fa7c23c20c5867b28df0505f2282ea1527cf8d02b4946`).
No procede de ninguna ejecución del módulo ni de sus tests (`AGENTS.md` §1.9 y §5.2). Si un caso
falla, se escala con el cierre JSON del ticket sin tocar la cifra esperada.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (Decreto Foral Legislativo 4/2008,
commit `5e54720246ed751d514d34ea7335c2b88a78725c`), arts. 8 y 9 (líneas 469-487):

- Art. 8.1: «Se presumirán retribuidas por su valor en el mercado, salvo prueba en contrario, las
  prestaciones de bienes, derechos o servicios susceptibles de generar rendimientos del trabajo o
  del capital. Se entenderá por valor normal en el mercado la contraprestación que se acordaría
  entre sujetos independientes para tales prestaciones.» La renta presunta es la mayor entre lo
  declarado y el valor de mercado: la presunción eleva la contraprestación hasta el valor normal,
  nunca la reduce por debajo de lo efectivamente declarado.
- Art. 8.2: «tratándose de préstamos y, en general, de la cesión a terceros de capitales propios,
  la contraprestación se estimará aplicando el tipo de interés legal del dinero que se halle en
  vigor el último día del período impositivo.» El interés estimado es el mayor entre el interés
  devengado y el que resulta del tipo legal, para no reducir una contraprestación ya superior.
- Art. 9: remisión en bloque al art. 28 de la Ley Foral 26/2016 del Impuesto sobre Sociedades
  (duda D-2 del fragmento, `needs_adr: true`): el módulo no reimplementa la norma remitida y
  publica la diferencia entre el valor de mercado y el importe de la operación.

Reglas de cálculo:

  deemed_income             = max(declared_consideration ; market_value)
  interés_legal             = loan_principal × legal_interest_rate      (en decimal, un solo redondeo)
  estimated_loan_interest   = max(loan_accrued_interest ; interés_legal)
  related_party_adjustment  = arm_length_value − related_party_transaction_amount

El producto del tipo legal se compone en `decimal` y se convierte a `money` una sola vez
(ADR 003 §3.d.1); los casos evitan las mitades exactas de céntimo. La diferencia del art. 9
conserva su signo: si el valor de mercado es inferior al importe de la operación, el ajuste es
negativo.

## Casos

| Caso | Declarado | Valor de mercado | `deemed_income` |
| :--- | ---: | ---: | ---: |
| Declarado por debajo | $1,000.00 | $1,500.00 | $1,500.00 |
| Declarado por encima | $2,000.00 | $1,500.00 | $2,000.00 |
| Iguales | $1,500.00 | $1,500.00 | $1,500.00 |
| Cero | $0.00 | $0.00 | $0.00 |
| `negative_money` | -$1,000.00 | $2,000.00 | $2,000.00 |

| Caso | Principal | Tipo legal | Interés devengado | `estimated_loan_interest` |
| :--- | ---: | ---: | ---: | ---: |
| Tipo legal superior | $10,000.00 | 0.0325 | $200.00 | $325.00 |
| Interés devengado superior | $10,000.00 | 0.0325 | $500.00 | $500.00 |
| Redondeo a un solo paso | $1,234.56 | 0.0325 | $0.00 | $40.12 |
| Principal cero | $0.00 | 0.0325 | $100.00 | $100.00 |
| `negative_money` en devengado | $10,000.00 | 0.0325 | -$100.00 | $325.00 |

Cálculo del redondeo: $1,234.56 × 0,0325 = $40.1232 → $40.12 (el céntimo más próximo, alejándose de
cero, `Fiscal_types` §4.2).

| Caso | Importe operación | Valor de mercado | `related_party_adjustment` |
| :--- | ---: | ---: | ---: |
| Infravalorada | $10,000.00 | $12,500.00 | $2,500.00 |
| Sobrevalorada | $15,000.00 | $12,000.00 | -$3,000.00 |
| Iguales | $10,000.00 | $10,000.00 | $0.00 |
| `negative_money` en la operación base | $10,000.00 | $12,500.00 | $2,500.00 |

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Deemed_Declared_Below_Market:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Deemed_Declared_Below_Market:
  # Art. 8.1: declarado $1,000.00 < valor de mercado $1,500.00 -> se presume retribuida por $1,500.00.
  definition result.declared_consideration equals $1,000.00
  definition result.market_value equals $1,500.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $1,500.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Deemed_Declared_Above_Market:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Deemed_Declared_Above_Market:
  # Art. 8.1: la presunción no rebaja la contraprestación declarada de $2,000.00.
  definition result.declared_consideration equals $2,000.00
  definition result.market_value equals $1,500.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $2,000.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Deemed_Equal_Consideration_And_Market:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Deemed_Equal_Consideration_And_Market:
  # Art. 8.1: contraprestación igual al valor normal en el mercado: $1,500.00.
  definition result.declared_consideration equals $1,500.00
  definition result.market_value equals $1,500.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $1,500.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Deemed_Zero:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Deemed_Zero:
  # Frontera $0.00: todas las magnitudes a cero.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Loan_Legal_Interest_Higher:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Loan_Legal_Interest_Higher:
  # Art. 8.2: $10,000.00 × 0,0325 = $325.00 > $200.00 devengados -> contraprestación $325.00.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $10,000.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $200.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $325.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Loan_Accrued_Interest_Higher:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Loan_Accrued_Interest_Higher:
  # Art. 8.2: el interés devengado de $500.00 supera los $325.00 del tipo legal y se conserva.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $10,000.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $500.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $500.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Loan_Single_Rounding:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Loan_Single_Rounding:
  # Art. 8.2 y ADR 003 §3.d.1: $1,234.56 × 0,0325 = $40.1232 -> un solo redondeo a $40.12.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $1,234.56
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $40.12
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Loan_Zero_Principal:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Loan_Zero_Principal:
  # Art. 8.2 con principal cero: el tipo legal no genera interés y sobrevive el devengado de $100.00.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $100.00
  definition result.related_party_transaction_amount equals $0.00
  definition result.arm_length_value equals $0.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $100.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Related_Party_Positive:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Related_Party_Positive:
  # Art. 9: diferencia valor de mercado $12,500.00 − importe $10,000.00 = $2,500.00.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $10,000.00
  definition result.arm_length_value equals $12,500.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = $2,500.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Related_Party_Negative:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Related_Party_Negative:
  # Art. 9: diferencia valor de mercado $12,000.00 − importe $15,000.00 = -$3,000.00, con su signo.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $15,000.00
  definition result.arm_length_value equals $12,000.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = -$3,000.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Related_Party_Equal:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Related_Party_Equal:
  # Art. 9: importe de la operación igual al valor de mercado: ajuste $0.00.
  definition result.declared_consideration equals $0.00
  definition result.market_value equals $0.00
  definition result.loan_principal equals $0.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals $0.00
  definition result.related_party_transaction_amount equals $10,000.00
  definition result.arm_length_value equals $10,000.00
  assertion result.deemed_income = $0.00
  assertion result.estimated_loan_interest = $0.00
  assertion result.related_party_adjustment = $0.00
```

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA03_Negative_Money_Inputs:
  output result scope Navarre_income_estimation.NavarreDeemedIncome
scope TestOracle_Navarre_W2NA03_Negative_Money_Inputs:
  # Clase negative_money: entradas negativas fuera de dominio; la presunción de mercado
  # ($2,000.00 > -$1,000.00), el tipo legal ($325.00 > -$100.00) y la diferencia del art. 9
  # ($12,500.00 − $10,000.00 = $2,500.00) no se contaminan con el signo negativo.
  definition result.declared_consideration equals -$1,000.00
  definition result.market_value equals $2,000.00
  definition result.loan_principal equals $10,000.00
  definition result.legal_interest_rate equals 0.0325
  definition result.loan_accrued_interest equals -$100.00
  definition result.related_party_transaction_amount equals $10,000.00
  definition result.arm_length_value equals $12,500.00
  assertion result.deemed_income = $2,000.00
  assertion result.estimated_loan_interest = $325.00
  assertion result.related_party_adjustment = $2,500.00
```
