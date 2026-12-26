> Using Navarre_taxable_event

# Tests de frontera — W2-NA-01 (arts. 5 y 6)

El art. 6 excluye la renta sujeta al Impuesto sobre Sucesiones y Donaciones. Se comprueba cada rama, así como la clase `negative_money` con importes en `$0`, positivos y negativos.

```catala
#[test]
declaration scope Test_W2NA01_Taxable_Zero:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Taxable_Zero:
  definition result.income_item_amount equals $0.00
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Taxable_Positive:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Taxable_Positive:
  definition result.income_item_amount equals $42.18
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $42.18
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Negative_Money:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Negative_Money:
  definition result.income_item_amount equals -$12.34
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals false
  assertion result.taxable_income_amount = -$12.34
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Not_Subject:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Not_Subject:
  definition result.income_item_amount equals $75.00
  definition result.income_item_class equals AttributedIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $75.00
```
