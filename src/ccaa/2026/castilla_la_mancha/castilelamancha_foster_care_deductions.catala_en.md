> Module CastileLaMancha_foster_care_deductions
> Using Fiscal_types

# W2-CM-05 — Deducciones por acogimiento familiar no remunerado de menores y de mayores de 65 años o discapacitados (arts. 7 y 8)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_la_mancha.json`, ticket `W2-CM-05`; artículos: Castilla-La Mancha 7, Castilla-La Mancha 8). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `0efbadf32535f725c63d7a269cfb94d767d5d46bc4d7d8478f94a3940786fc39`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CastileLaManchaFosterCareDeduction:
  # Art. 7.1: por cada menor en régimen de acogimiento familiar no remunerado temporal,
  # permanente o por delegación de guarda para la convivencia preadoptiva, por acuerdo
  # administrativo o judicial, que conviva con el contribuyente durante más de 183 días del
  # período impositivo: 500 euros el primer menor y 600 euros el segundo y sucesivos.
  input fostered_minors content integer
  # Art. 7.5.a): la suma de la base imponible general y la del ahorro no superior a 12.500 euros
  # en tributación individual o a 25.000 euros en tributación conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 7.4: el importe se prorratea por partes iguales en la declaración de cada cónyuge o
  # miembro de la pareja de hecho si optaran por tributación individual.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal first_minor_amount content money
  internal following_minors_amount content money
  internal sharing_share content decimal
  internal foster_care_amount content money
  output foster_care_deduction content money

declaration scope CastileLaManchaElderlyFosterCareDeduction:
  # Art. 8.1: 600 euros por cada persona mayor de 65 años o con un grado de discapacidad
  # acreditado igual o superior al 33 por ciento que conviva con el contribuyente durante más
  # de 183 días al año en régimen de acogimiento sin contraprestación, cuando por ello no se
  # hayan obtenido ayudas o subvenciones de la Comunidad Autónoma.
  input fostered_persons_over_65_or_disabled content integer
  # Art. 8.4.a): la suma de la base imponible general y la del ahorro no superior a 12.500 euros
  # en tributación individual o a 25.000 euros en tributación conjunta.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 8.3: cuando la persona acogida genere el derecho para más de un contribuyente, el
  # importe se prorratea por partes iguales en la declaración de cada uno de ellos si optaran
  # por tributación individual.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal per_person_amount content money
  internal sharing_share content decimal
  internal elderly_foster_care_amount content money
  output elderly_foster_care_deduction content money
```
