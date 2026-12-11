> Module Murcia_working_women_deduction
> Using Fiscal_types

# W2-MU-15 — Deducción autonómica para mujeres trabajadoras por hijos menores de 18 años y personas dependientes

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-15`; artículos: Murcia 1.Catorce). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7190b2bb869763d9849260f288e0c55cb5e4c782a2eabf949e5e5e80b4c19a70`) al implementar el bloque `catala`.

```catala-metadata
declaration structure MurciaWorkingWomanChild:
  # Art. 1.Catorce.1: el importe depende del orden del hijo menor de 18 años; el Manual 2025
  # precisa que «el número de orden de los hijos y/o descendientes vendrá determinado por su
  # fecha de nacimiento, computándose todos ellos con independencia de que generen derecho a
  # la deducción o no».
  data birth_order content integer
  # Art. 1.Catorce.4: «El importe de la deducción por hijo a cargo se calculará de forma
  # proporcional al número de días trabajados». El denominador es el número de días del
  # período impositivo (365 en 2026, 366 en un año bisiesto) y lo aporta el llamador; los días
  # de alta parcial cuentan enteros (ADR 006 §7).
  data days_worked content integer

declaration scope MurciaWorkingWomenDeduction:
  # Art. 1.Catorce.1: «300 euros si se trata del primer hijo», «350 euros si se trata del
  # segundo hijo», «400 euros si se trata del tercer hijo o sucesivos» y «400 euros por
  # persona dependiente a su cargo».
  input entitled_children content list of MurciaWorkingWomanChild
  input dependent_persons_count content integer
  input days_in_tax_period content integer
  # Art. 1.Catorce.2: la suma de las bases imponibles no puede superar 20.000 euros en
  # declaraciones individuales ni 40.000 en declaraciones conjuntas.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Catorce.3 y 5: persona dependiente (ascendiente mayor de 75 años o ascendiente o
  # descendiente con discapacidad igual o superior al 65 por 100) que conviva más de 183
  # días y que no dé derecho a más de una de las cuantías del apartado 1 (hecho acreditado
  # del llamador).
  input requirements_met content boolean
  # ADR 006 §7: el prorrateo por días trabajados alcanza a todas las cuantías del apartado 1,
  # también a los 400 euros por persona dependiente a cargo, porque el Manual de Renta 2025 lo
  # dice así: `factor = días trabajados ÷ días del período`, en `decimal`.
  internal apportionment_factor content decimal
  internal amount_per_child content list of decimal
  internal dependent_person_amount content decimal
  internal income_limit_met content boolean
  output working_women_deduction content money
```
