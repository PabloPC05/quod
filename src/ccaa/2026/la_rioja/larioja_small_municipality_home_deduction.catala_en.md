> Module LaRioja_small_municipality_home_deduction
> Using Fiscal_types

# W2-LR-05 — Deducción por adquisición, construcción o rehabilitación de vivienda habitual en pequeños municipios (art. 32.2)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-05`; artículos: La Rioja 32.2). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e7798ab82d35250896233a2b05154256c5eed8a6c96090ce088af016197ddeaf`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaSmallMunicipalityHomeDeduction:
  # Art. 32.2 de la Ley 10/2017: «Los contribuyentes con residencia habitual, a efectos
  # fiscales, en la Comunidad Autónoma de La Rioja que hubieran adquirido, rehabilitado o
  # iniciado la construcción de su vivienda habitual a partir del 1 de enero de 2017 en los
  # pequeños municipios que se detallan en el anexo I de esta ley podrán deducir el 5 % de las
  # cantidades satisfechas para ello en el presente ejercicio, con el límite máximo de 452 euros
  # por declaración. La base máxima de esta deducción será de 9.040 euros».
  # Cantidades satisfechas en el ejercicio, ya atribuidas y no subvencionadas. Los requisitos de
  # residencia, municipio del anexo I, fecha de adquisición, concepto de vivienda habitual y
  # aumento del patrimonio comprobado son hechos del llamador.
  input amounts_satisfied content money
  internal maximum_base content money
  internal deduction_base content money
  output small_municipality_home_deduction content money
```
