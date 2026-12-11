> Module Cantabria_donations_deduction
> Using Fiscal_types

# W2-CB-11 — Deducción por donativos a fundaciones, al Fondo Cantabria Coopera y a asociaciones de apoyo a personas con discapacidad (art. 2.4)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-11`; artículos: Cantabria 2.4). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7b3d7b4a02a3ffb1cc38c0fd2a3962bccdcd379f4a96b8c898fb9a54723c419e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaDonationsDeduction:
  # Art. 2.4: «podrán deducir el 15 por 100 de las cantidades donadas a fundaciones domiciliadas
  # en la Comunidad Autónoma de Cantabria [...] De igual manera, los contribuyentes podrán deducir
  # el 12 por cien de las cantidades que donen al Fondo Cantabria Coopera» y «el 15 por 100 de las
  # cantidades donadas a asociaciones domiciliadas en la Comunidad Autónoma de Cantabria [...] cuyo
  # objeto sea el apoyo a personas con discapacidad».
  input foundation_and_association_donation_base content money
  input fondo_cantabria_coopera_donation_base content money
  # Art. 2.4, párrafo tercero: «La suma de la base de esta deducción y la base de las deducciones a
  # las que se refieren los apartados 3 y 5 del artículo 68 de la Ley 35/2006 [...] no podrá
  # exceder del 10 por 100 de la base liquidable del contribuyente». El llamador entrega el margen
  # que deja el 10 % después de las deducciones estatales (Manual 2025: «únicamente podrá aplicarse
  # esta deducción autonómica por el importe de los donativos con derecho a la misma que no supere
  # la cuantía que, en su caso, reste del citado límite tras practicar las deducciones generales»).
  input donations_base_limit content money
  internal total_donation_base content money
  internal eligible_donation_base content money
  internal allocation_factor content decimal
  internal deduction_amount content decimal
  output donations_deduction content money
```
