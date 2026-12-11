> Module LaRioja_agrarian_and_celiac_deductions
> Using Fiscal_types

# W2-LR-13 — Deducción por cuotas a organizaciones profesionales agrarias y por enfermedad celíaca diagnosticada (art. 32.19 y 32.20)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-13`; artículos: La Rioja 32.19, La Rioja 32.20). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `a3feeffc6709dc127a31546a29ee91d14b64be13aea5261976f19d2402fb866a`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LaRiojaCeliacFamilyMember:
  # Art. 32.20.a) y b): una entrada por cada persona integrante de la unidad familiar con
  # enfermedad celíaca diagnosticada, con la condición acreditada por el certificado médico de la
  # letra d).
  data celiac_condition_certified content boolean
  # Art. 32.20.c): «Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción
  # por razón de una misma persona, su importe se distribuirá por partes iguales». Precondición:
  # >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope LaRiojaAgrarianFeesDeduction:
  # Art. 32.19 de la Ley 10/2017: «las cantidades abonadas ... en concepto de cuotas, ya sean de
  # inscripción, periódicas o extraordinarias, podrán ser deducidas de la cuota íntegra
  # autonómica del impuesto con el límite de 100 euros anuales».
  input fees_paid content money
  # «En el supuesto de tributación conjunta, la cuantía de 100 euros de deducción podrá aplicarse
  # por cada uno de los contribuyentes que cumplan los requisitos establecidos en este artículo
  # para su disfrute». Precondición: >= 1.
  input contributors_meeting_requirements content integer
  internal deduction_limit content money
  output agrarian_fees_deduction content money

declaration scope LaRiojaCeliacDeduction:
  # Art. 32.20.a): «una deducción de 250 euros por cada persona integrante de su unidad familiar
  # que tenga enfermedad celiaca diagnosticada».
  input family_members content list of LaRiojaCeliacFamilyMember
  internal member_amounts content list of decimal
  output celiac_deduction content money
```
