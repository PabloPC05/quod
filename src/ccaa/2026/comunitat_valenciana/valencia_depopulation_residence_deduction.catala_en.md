> Module Valencia_depopulation_residence_deduction
> Using Fiscal_types

# W2-CV-21 — Deducción por residir en municipio en riesgo de despoblamiento (art. 4.Uno.aa y 4.Sexto)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-21`; artículos: Valencia 4.Uno.aa, Valencia 4.Sexto). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e53c76dbd73a0259647641baffd07e9388d20be0f749524a67f08057e0dd0417`) al implementar el bloque `catala`.

```catala-metadata
declaration structure ValenciaDepopulationDescendant:
  # Art. 4.Uno.aa), párrafo segundo: «Cuando dos o más contribuyentes tengan derecho a la
  # aplicación del mínimo por descendientes por una misma persona estos importes adicionales se
  # prorratearán entre ellos por partes iguales». Precondición: >= 1.
  data taxpayers_sharing_increment content integer

declaration scope ValenciaDepopulationResidenceDeduction:
  # Art. 4.Uno.aa): «Por residir habitualmente en un municipio en riesgo de despoblamiento: 330
  # euros» y «El importe anterior se incrementará en 132, 198 o 264 euros en el caso de que el
  # contribuyente tenga derecho a la aplicación del mínimo por descendientes ... por una, dos o
  # tres o más personas, respectivamente».
  input resident_in_depopulation_risk_municipality content boolean
  # Los descendientes que dan derecho al mínimo, cada uno con el número de contribuyentes con
  # derecho a ese mínimo. El incremento es ÚNICO por tramo (132, 198 o 264 euros, que no se
  # acumulan entre sí) y lo que se reparte es el escalón que aporta cada descendiente: 132 euros el
  # primero, 66 el segundo y 66 el tercero, y 0 del cuarto en adelante porque el tramo de tres o
  # más personas ya vale 264 euros. La lista llega ordenada de MENOR a MAYOR número de
  # contribuyentes con derecho, para que el escalón mayor recaiga en el descendiente menos
  # compartido: es el reparto del ejemplo del Manual de Renta 2025, «330 + 132 + [(198 − 132) ÷ 2]
  # = 495» (ADR 005 §14).
  input descendants content list of ValenciaDepopulationDescendant
  # Art. 4.Sexto: «para que un municipio sea considerado en riesgo de despoblamiento deberá ser
  # beneficiario del Fondo de Cooperación Municipal para la lucha contra el despoblamiento ... en
  # el ejercicio presupuestario en el que se produzca el devengo del impuesto, o en el anterior».
  input municipality_beneficiary_of_depopulation_fund content boolean
  # Suma de los escalones ya repartidos, en `decimal`, con un único redondeo al final.
  internal descendant_increment content decimal
  # La cuantía fija y su incremento se publican por separado porque la incompatibilidad con las
  # letras a), b) y c) alcanza solo al incremento (art. 4.Uno.aa, párrafo segundo).
  output depopulation_residence_deduction content money
  output depopulation_descendant_increment content money
```
