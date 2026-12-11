> Module Asturias_selfemployment_and_transport_deductions
> Using Fiscal_types

# W2-AS-12 — Establecimiento como autónomos y gastos de transporte público en concejos en riesgo de despoblamiento (arts. 14 quinquies y 14 sexies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-12`; artículos: Asturias 14 quinquies, Asturias 14 sexies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `20a4caafb84e258afbddc72be275e5540ef1e783d0261292da3ed5158a28460a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasNewSelfEmploymentDeduction:
  # Art. 14 quinquies.1: 1.000 euros para los contribuyentes que comiencen el ejercicio de
  # una actividad en el Principado como trabajadores autónomos o por cuenta propia, cuando
  # su residencia habitual se ubique en concejos en riesgo de despoblamiento o en crisis
  # demográfica. Art. 14 quinquies.3: se aplica en el período del alta y la situación ha de
  # mantenerse un año, salvo fallecimiento. Art. 14 quinquies.4: no alcanza a quien cesó en
  # la misma actividad en los seis meses anteriores. Art. 14 quinquies.5: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta y, en tributación
  # conjunta, el importe se multiplica por el número de contribuyentes con derecho.
  input entitled_taxpayers content integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  output new_self_employment_deduction content money

declaration scope AsturiasPublicTransportDeduction:
  # Art. 14 sexies.1: el importe de los gastos en abonos de transporte público de carácter
  # unipersonal y nominal, con el límite de 100 euros. El cuarto párrafo del apartado 2
  # multiplica ese límite por el número de contribuyentes con derecho cuando se tributa
  # conjuntamente, siempre con el límite de los gastos efectivos en que se haya incurrido.
  # Art. 14 sexies.2: además, el 10 por ciento de los gastos de transporte de cada
  # descendiente que genere derecho al mínimo por descendientes y curse bachillerato,
  # formación profesional o enseñanzas universitarias fuera del concejo, con el límite de
  # 300 euros. Art. 14 sexies.5: base imponible no superior a 35.000 euros en individual ni
  # a 45.000 en conjunta.
  # Precondición del llamador: `descendants_studying_outside_council_expenses` llega ya
  # atribuido a este contribuyente —el apartado 2 prorratea por partes iguales entre los de
  # idéntico grado de parentesco y atribuye la deducción a los de grado más cercano—, igual
  # que los abonos de los contribuyentes con derecho en el límite de 100 euros.
  input transport_pass_expenses content money
  input entitled_taxpayers content integer
  input descendants_studying_outside_council_expenses content list of money
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal transport_pass_limit content decimal
  internal descendant_increments content list of decimal
  output public_transport_deduction content money
```
