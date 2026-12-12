> Using Navarre_taxable_event

# Tests de frontera — W2-NA-01. Hecho imponible, clasificación de la renta y rentas no sujetas

El art. 5.1 fija el hecho imponible en «la obtención de renta por el sujeto pasivo» y el art. 6
aparta de la sujeción la renta sujeta al Impuesto sobre Sucesiones y Donaciones. Ninguno de los dos
preceptos establece un umbral en euros, así que el ticket no declara `boundary_thresholds`: lo que se
prueba son los extremos del importe (`$0`, `$0.01` y un importe negativo) y las dos ramas del hecho
acreditado del art. 6.

La clase de entrada del ticket, `negative_money`, se cubre con una disminución de patrimonio del
art. 5.2.d): una renta negativa es una renta legalmente posible y el módulo la conserva con su signo,
sin acotarla en `$0` (ADR 003 §4.1: el suelo se reserva a las deducciones en cuota).

Los cinco constructores de `NavarreIncomeClass` se prueban uno por uno para acreditar que la
clasificación del art. 5.2 no altera la sujeción: las cinco letras son renta del sujeto pasivo.

Los importes esperados están calculados a mano desde los arts. 5 y 6 de la Ley Foral (texto
consolidado de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`), sin ejecutar el módulo.

## Art. 5.1: renta obtenida y renta de importe cero

```catala
#[test]
declaration scope Test_W2NA01_Renta_Cero_Imponible:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Renta_Cero_Imponible:
  definition result.income_item_amount equals $0
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  # Una renta de cero euros no contradice el hecho imponible del art. 5.1: el importe entra en la
  # parte sujeta y no hay nada que publicar como no sujeto.
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Renta_De_Un_Centimo_Imponible:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Renta_De_Un_Centimo_Imponible:
  definition result.income_item_amount equals $0.01
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  # El primer céntimo de renta ya es renta obtenida (art. 5.1): entra entero y sin redondeo.
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $0.01
  assertion result.non_subject_income_amount = $0.00
```

## Art. 5.2: los cinco componentes de la renta

```catala
#[test]
declaration scope Test_W2NA01_Rendimientos_Del_Trabajo_Imponibles:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Rendimientos_Del_Trabajo_Imponibles:
  definition result.income_item_amount equals $1,000.00
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  # Art. 5.2.a): «Los rendimientos del trabajo» son renta del sujeto pasivo.
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_W2NA01_Rendimientos_Del_Capital_Imponibles:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Rendimientos_Del_Capital_Imponibles:
  definition result.income_item_amount equals $2,000.00
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  # Art. 5.2.b): «Los rendimientos del capital» son renta del sujeto pasivo.
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $2,000.00
```

```catala
#[test]
declaration scope Test_W2NA01_Rendimientos_De_Actividades_Imponibles:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Rendimientos_De_Actividades_Imponibles:
  definition result.income_item_amount equals $3,000.00
  definition result.income_item_class equals BusinessIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  # Art. 5.2.c): «Los rendimientos de las actividades empresariales o profesionales».
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA01_Incremento_De_Patrimonio_Imponible:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Incremento_De_Patrimonio_Imponible:
  definition result.income_item_amount equals $4,000.00
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals false
  # Art. 5.2.d): «Los incrementos y disminuciones de patrimonio», aquí en su rama positiva.
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $4,000.00
```

```catala
#[test]
declaration scope Test_W2NA01_Atribuciones_De_Renta_Imponibles:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Atribuciones_De_Renta_Imponibles:
  definition result.income_item_amount equals $5,000.00
  definition result.income_item_class equals AttributedIncome
  definition result.income_item_subject_to_inheritance_tax equals false
  # Art. 5.2.e): «Las atribuciones e imputaciones de renta».
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = $5,000.00
```

## Art. 6: rentas no sujetas

```catala
#[test]
declaration scope Test_W2NA01_Renta_Sujeta_A_Sucesiones_No_Sujeta:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Renta_Sujeta_A_Sucesiones_No_Sujeta:
  definition result.income_item_amount equals $1,000.00
  definition result.income_item_class equals CapitalIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  # Art. 6: «No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre
  # Sucesiones y Donaciones». El importe no computa aquí y se publica entero como no sujeto.
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_W2NA01_Renta_No_Sujeta_De_Un_Centimo:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Renta_No_Sujeta_De_Un_Centimo:
  definition result.income_item_amount equals $0.01
  definition result.income_item_class equals AttributedIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  # Art. 6 sin importe mínimo: un céntimo sujeto al impuesto sucesorio tampoco computa aquí.
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.01
```

```catala
#[test]
declaration scope Test_W2NA01_Renta_No_Sujeta_De_Importe_Cero:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Renta_No_Sujeta_De_Importe_Cero:
  definition result.income_item_amount equals $0
  definition result.income_item_class equals EmploymentIncome
  definition result.income_item_subject_to_inheritance_tax equals true
  # El hecho acreditado del art. 6 no tiene importe mínimo: con renta cero las dos salidas son cero
  # y la clasificación de no sujeta se mantiene.
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = $0.00
```

## `negative_money`: disminución de patrimonio

```catala
#[test]
declaration scope Test_W2NA01_Disminucion_De_Patrimonio_Conserva_El_Signo:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Disminucion_De_Patrimonio_Conserva_El_Signo:
  definition result.income_item_amount equals -$1,234.56
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals false
  # Art. 5.2.d) incluye «las disminuciones de patrimonio»: la renta negativa es renta del sujeto
  # pasivo y el módulo la devuelve con su signo, sin acotarla en $0 (ADR 003 §4.1).
  assertion result.income_item_is_taxable = true
  assertion result.taxable_income_amount = -$1,234.56
  assertion result.non_subject_income_amount = $0.00
```

```catala
#[test]
declaration scope Test_W2NA01_Disminucion_No_Sujeta_Conserva_El_Signo:
  output result scope Navarre_taxable_event.NavarreTaxableEvent
scope Test_W2NA01_Disminucion_No_Sujeta_Conserva_El_Signo:
  definition result.income_item_amount equals -$1,234.56
  definition result.income_item_class equals CapitalVariation
  definition result.income_item_subject_to_inheritance_tax equals true
  # Art. 6 sobre una disminución de patrimonio: no computa en este impuesto y la salida no sujeta
  # conserva el importe negativo íntegro.
  assertion result.income_item_is_taxable = false
  assertion result.taxable_income_amount = $0.00
  assertion result.non_subject_income_amount = -$1,234.56
```
