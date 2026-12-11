> Module Cantabria_depopulation_relocation_deductions
> Using Fiscal_types

# W2-CB-14 — Deducciones por traslado de residencia y por traslado por razón de estudios a municipios en riesgo de despoblamiento (arts. 2.11.3 y 2.11.4)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-14`; artículos: Cantabria 2.11.3, Cantabria 2.11.4). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `37449a8d1883da3ec2b30cc0140cc11266e06e153c2ee54e5932202f9677db55`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaDepopulationRelocationDeduction:
  # Art. 2.11.3: «El contribuyente podrá deducirse 500 euros en el periodo impositivo en el que se
  # produzca el cambio de residencia y en el siguiente», cuando el traslado a un municipio
  # afectado por riesgo de despoblamiento venga motivado por una actividad laboral por cuenta
  # ajena o propia.
  input moved_to_depopulation_municipality_for_work content boolean
  # Art. 2.11.3, párrafo final: «la deducción de 500 euros se aplicará [...] por cada uno de los
  # contribuyentes que traslade su residencia» en tributación conjunta.
  input relocating_contributors content integer
  # Art. 2.11.3: «El importe de la deducción no podrá exceder de la parte autonómica de la cuota
  # íntegra procedente de los rendimientos del trabajo y de actividades económicas del ejercicio».
  # El Manual 2025 precisa que en declaración conjunta el límite «es único para la declaración en
  # su conjunto [...] y se aplicará al importe total de la deducción (1.000 euros)».
  input regional_gross_tax_from_employment_and_business_income content money
  internal deduction_before_limit content money
  output depopulation_relocation_deduction content money

declaration scope CantabriaDepopulationStudiesDeduction:
  # Art. 2.11.4: «El contribuyente con residencia habitual en municipios afectados por riesgo de
  # despoblamiento podrá deducirse 200 euros por cada hijo estudiante menor de 25 años, que no
  # tenga rentas anuales iguales o superiores a 8.000 euros, que curse estudios de bachillerato,
  # formación profesional o enseñanzas universitarias fuera del municipio».
  input eligible_studying_children content integer
  # Art. 2.11.4: «En el caso de tributación individual esta deducción se prorrateará por mitad a
  # cada progenitor». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal deduction_amount content decimal
  output depopulation_studies_deduction content money
```
