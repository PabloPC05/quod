> Module Extremadura_patronage_donations_deduction

# W2-EX-11 — Deducción por donaciones a entidades culturales y artísticas y para patrocinio a deportistas

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-11`; artículos: Extremadura 11 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `c128551657d227d5e1e199d146fc10dc855c1d98a7571c84b3c502b0d3fb22d3`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraCulturalAndSportsPatronageDeduction:
  # Art. 11 quinquies.1: 20 % de las cantidades donadas en el ejercicio a entidades con domicilio
  # fiscal en Extremadura que desarrollen actividades culturales, artísticas o de promoción del
  # patrimonio cultural extremeño.
  input cultural_entity_donations content money
  # Art. 11 quinquies.2: 20 % de las cantidades donadas para patrocinar a deportistas con
  # domicilio fiscal en Extremadura.
  input sports_sponsorship_donations content money
  # Art. 11 quinquies.4 y 5: donaciones puras, simples e irrevocables formalizadas por escrito y
  # no realizadas por socios, partícipes o familiares de los beneficiarios.
  input requirements_met content boolean
  internal coefficient content decimal
  # Art. 11 quinquies.3: «El importe máximo de las deducciones no podrá superar los 500 euros
  # anuales por contribuyente», límite conjunto para las dos deducciones del artículo (Manual
  # práctico de Renta 2025: «Se trata de un límite máximo conjunto para las 2 deducciones
  # anteriores»).
  internal maximum_deduction content money
  output cultural_and_sports_patronage_deduction content money
```
