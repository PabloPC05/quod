> Using Navarre_taxable_event

# Tests (Oracle) — W2-NA-01 Hecho imponible, clasificación de la renta y rentas no sujetas (Navarra, arts. 5 y 6)

**Oracle ciego.** Todos los resultados esperados de este fichero están calculados a mano desde el
texto fijado de la Ley Foral del IRPF de Navarra y de la `catala-metadata` congelada en
`docs/wave2_backlog/navarra.json` (huella `dd890db846c610a3a3b30746edad3da0503d9be71a8862eb9c5386cc35de3966`).
No procede de ninguna ejecución del módulo ni de sus tests (`AGENTS.md` §1.9 y §5.2). Si un caso
falla, se escala con el cierre JSON del ticket sin tocar la cifra esperada.

Texto fijado: `sources/ccaa/2026/navarra/BON-n-2008-90013.md` (Decreto Foral Legislativo 4/2008,
commit `5e54720246ed751d514d34ea7335c2b88a78725c`), arts. 5 y 6 (líneas 249-269):

- Art. 5.1: «Constituye el hecho imponible la obtención de renta por el sujeto pasivo.»
- Art. 5.2: componentes de la renta: rendimientos del trabajo (a), del capital (b), de las
  actividades empresariales o profesionales (c), incrementos y disminuciones de patrimonio (d) y
  atribuciones e imputaciones de renta (e). La clasificación viaja como `NavarreIncomeClass` con un
  constructor por letra.
- Art. 6: «No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre
  Sucesiones y Donaciones.»

Reglas de cálculo:

```
  si income_item_subject_to_inheritance_tax = true:      (art. 6)
      income_item_is_taxable     = false
      taxable_income_amount      = $0.00
      non_subject_income_amount  = income_item_amount
  si income_item_subject_to_inheritance_tax = false:     (art. 5.1)
      income_item_is_taxable     = true
      taxable_income_amount      = income_item_amount
      non_subject_income_amount  = $0.00
```

El importe conserva su signo en el concepto al que se imputa: un rendimiento negativo sujeto no se
convierte en cero (las bases y los saldos negativos conservan su signo, convenciones de redondeo
del fragmento), y una renta negativa no sujeta tampoco cambia de signo. La clase de la renta no altera
el resultado del hecho imponible: los cinco componentes del art. 5.2 se prueban por separado.

## Casos

| Caso | Clase (art. 5.2) | Importe | Sujeción ISD (art. 6) | `is_taxable` | Sujeta | No sujeta |
| :--- | :--- | ---: | :--- | :--- | ---: | ---: |
| Empleo | `EmploymentIncome` | $2,500.00 | false | true | $2,500.00 | $0.00 |
| Capital | `CapitalIncome` | $1,200.50 | false | true | $1,200.50 | $0.00 |
| Actividades | `BusinessIncome` | $4,800.00 | false | true | $4,800.00 | $0.00 |
| Variación patrimonial | `CapitalVariation` | $950.25 | false | true | $950.25 | $0.00 |
| Atribución | `AttributedIncome` | $3,333.33 | false | true | $3,333.33 | $0.00 |
| Renta sujeta a ISD | `CapitalVariation` | $50,000.00 | true | false | $0.00 | $50,000.00 |
| Cero sujeto | `EmploymentIncome` | $0.00 | false | true | $0.00 | $0.00 |
| Un céntimo sujeto | `CapitalIncome` | $0.01 | false | true | $0.01 | $0.00 |
| Cero no sujeto | `EmploymentIncome` | $0.00 | true | false | $0.00 | $0.00 |
| Negativo sujeto (`negative_money`) | `BusinessIncome` | -$750.00 | false | true | -$750.00 | $0.00 |
| Negativo no sujeto (`negative_money`) | `CapitalVariation` | -$750.00 | true | false | $0.00 | -$750.00 |

```catala
#[test]
declaration scope TestOracle_Navarre_W2NA01_Employment_Income_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Employment_Income_Taxable:
  # Art. 5.1 y 5.2.a): rendimiento del trabajo sujeto, sin exclusión del art. 6.
  definition result.income_item_amount equals $2,500.00
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $2,500.00
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Capital_Income_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Capital_Income_Taxable:
  # Art. 5.2.b): rendimiento del capital sujeto.
  definition result.income_item_amount equals $1,200.50
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $1,200.50
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Business_Income_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Business_Income_Taxable:
  # Art. 5.2.c): rendimiento de actividades empresariales o profesionales sujeto.
  definition result.income_item_amount equals $4,800.00
  definition result.income_item_class equals BusinessIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $4,800.00
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Capital_Variation_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Capital_Variation_Taxable:
  # Art. 5.2.d): incremento de patrimonio sujeto.
  definition result.income_item_amount equals $950.25
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $950.25
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Attributed_Income_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Attributed_Income_Taxable:
  # Art. 5.2.e): atribución o imputación de renta sujeta.
  definition result.income_item_amount equals $3,333.33
  definition result.income_item_class equals AttributedIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $3,333.33
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Inheritance_Tax_Not_Subject:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Inheritance_Tax_Not_Subject:
  # Art. 6: la renta sujeta a Sucesiones y Donaciones no está sujeta al IRPF.
  definition result.income_item_amount equals $50,000.00
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $50,000.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Zero_Amount_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Zero_Amount_Taxable:
  # Frontera $0.00: importe cero sujeto. Sigue siendo renta del art. 5.1 aunque su cuantía sea 0.
  definition result.income_item_amount equals $0.00
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_One_Cent_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_One_Cent_Taxable:
  # Frontera $0.01: el primer céntimo sujeto se computa íntegro.
  definition result.income_item_amount equals $0.01
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $0.01
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Zero_Not_Subject:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Zero_Not_Subject:
  # Art. 6 con importe cero: no sujeta y sin cuantía en ninguna de las dos magnitudes.
  definition result.income_item_amount equals $0.00
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Negative_Money_Taxable:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Negative_Money_Taxable:
  # Clase negative_money: un rendimiento negativo sujeto conserva su signo (no se acota a 0,00).
  definition result.income_item_amount equals -$750.00
  definition result.income_item_class equals BusinessIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = -$750.00
  assertion result.non_subject_income_amount = $0.00

#[test]
declaration scope TestOracle_Navarre_W2NA01_Negative_Money_Not_Subject:
  output result scope Navarre_taxable_event.NavarreTaxableEvent

scope TestOracle_Navarre_W2NA01_Negative_Money_Not_Subject:
  # Clase negative_money en la exclusión del art. 6: el importe no sujeto conserva su signo.
  definition result.income_item_amount equals -$750.00
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = -$750.00
```
