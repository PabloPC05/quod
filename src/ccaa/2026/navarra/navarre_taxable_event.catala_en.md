> Module Navarre_taxable_event

# W2-NA-01 — Hecho imponible, clasificación de la renta y rentas no sujetas (arts. 5 y 6)

Hecho imponible, clasificación de la renta y rentas no sujetas de los artículos 5 y 6 del texto foral.

Texto legal copiado literalmente de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`. Se omiten únicamente las notas editoriales de consolidación, que no forman parte del articulado.

```catala-metadata
declaration enumeration NavarreIncomeClass:
  # Art. 5.2: los cinco componentes de la renta del sujeto pasivo.
  -- EmploymentIncome
  -- CapitalIncome
  -- BusinessIncome
  -- CapitalVariation
  -- AttributedIncome

declaration scope NavarreTaxableEvent:
  # Art. 5.1: la renta se clasifica por su origen o fuente en los cinco componentes del
  # hecho imponible (trabajo, capital, actividades, variaciones patrimoniales y
  # atribuciones e imputaciones de renta).
  input income_item_amount content money
  input income_item_class content NavarreIncomeClass
  # Art. 6: no está sujeta la renta que lo esté al Impuesto sobre Sucesiones y Donaciones.
  input income_item_subject_to_inheritance_tax content boolean
  output income_item_is_taxable content boolean
  output taxable_income_amount content money
  output non_subject_income_amount content money
```

###### Artículo 5. Hecho imponible.

1\. Constituye el hecho imponible la obtención de renta por el sujeto pasivo.

La renta se entenderá obtenida en función del origen o fuente de la misma cualquiera que sea, en su caso, el régimen económico del matrimonio.

2\. Componen la renta del sujeto pasivo:

a) Los rendimientos del trabajo.

b) Los rendimientos del capital.

c) Los rendimientos de las actividades empresariales o profesionales.

d) Los incrementos y disminuciones de patrimonio.

e) Las atribuciones e imputaciones de renta.

###### Artículo 6. Rentas no sujetas.

No estará sujeta a este impuesto la renta que se encuentre sujeta al Impuesto sobre Sucesiones y Donaciones.

```catala
scope NavarreTaxableEvent:
  # Art. 5: la obtención de renta es el hecho imponible general.
  label taxable_classification_art_5
  definition income_item_is_taxable equals
    match income_item_class with pattern
    -- EmploymentIncome: true
    -- CapitalIncome: true
    -- BusinessIncome: true
    -- CapitalVariation: true
    -- AttributedIncome: true

  label taxable_amount_art_5
  definition taxable_income_amount equals income_item_amount

  label non_subject_amount_default_art_5
  definition non_subject_income_amount equals $0.00

  # Art. 6: la renta sujeta al Impuesto sobre Sucesiones y Donaciones queda fuera del IRPF.
  label non_subject_classification_art_6
  exception taxable_classification_art_5
  definition income_item_is_taxable
  under condition income_item_subject_to_inheritance_tax
  consequence equals false

  label non_subject_taxable_amount_art_6
  exception taxable_amount_art_5
  definition taxable_income_amount
  under condition income_item_subject_to_inheritance_tax
  consequence equals $0.00

  label non_subject_amount_art_6
  exception non_subject_amount_default_art_5
  definition non_subject_income_amount
  under condition income_item_subject_to_inheritance_tax
  consequence equals income_item_amount

```
