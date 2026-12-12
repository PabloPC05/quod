> Module Navarre_taxable_event

# W2-NA-01 — Hecho imponible, clasificación de la renta y rentas no sujetas (arts. 5 y 6)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-01`; artículos: CCAA_NAVARRA 5, CCAA_NAVARRA 6). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `dd890db846c610a3a3b30746edad3da0503d9be71a8862eb9c5386cc35de3966`) al implementar el bloque `catala`.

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
