> Module Navarre_scale
> Using Fiscal_math

# W2-NA-26 — Cuota íntegra: escalas general y del ahorro, y anualidades por alimentos (arts. 58, 59 y 60)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-26`; artículos: CCAA_NAVARRA 58, CCAA_NAVARRA 59, CCAA_NAVARRA 60). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 6 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`26c92b8430784ff4d825cb61409d0ea4fffcee0835211bf8c91a4d5d8321ec8b`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope NavarreGeneralScale:
  # Art. 59.1: escala general de once tramos, de 4.458 a 334.344 euros.
  input general_taxable_base content money
  # Art. 59.3: anualidades por alimentos a los hijos por decisión judicial o escritura notarial,
  # con la escala aplicada separadamente y el límite de 6.000 euros por hijo (8.000 si el hijo
  # tiene una discapacidad igual o superior al 33 por 100).
  input alimentary_annuities_to_children content money
  input shared_custody content boolean
  input child_has_disability_at_least_33 content boolean
  input annuity_justified_by_bank_document content boolean
  # [sub-scope de la spec congelada; lo declara el Coder] base_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] annuities_scale scope Fiscal_math.ProgressiveScale
  # [sub-scope de la spec congelada; lo declara el Coder] remaining_base_scale scope Fiscal_math.ProgressiveScale
  internal annuities_limit content decimal
  output general_scale_brackets content list of Fiscal_math.ScaleBracket
  output general_gross_tax content money
  # Art. 59.2: tipo medio de gravamen, como fracción y con dos decimales de porcentaje.
  output general_average_tax_rate content optional of decimal

declaration scope NavarreSavingsScale:
  # Art. 60: escala del ahorro de seis tramos, de 6.000 a 300.000 euros.
  input savings_taxable_base content money
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scale scope Fiscal_math.ProgressiveScale
  output savings_scale_brackets content list of Fiscal_math.ScaleBracket
  output savings_gross_tax content money

declaration scope NavarreGrossTax:
  # Art. 58: la cuota íntegra es la suma de las cuotas de los arts. 59 y 60.
  # [sub-scope de la spec congelada; lo declara el Coder] general_scope scope NavarreGeneralScale
  # [sub-scope de la spec congelada; lo declara el Coder] savings_scope scope NavarreSavingsScale
  output gross_tax content money
```
