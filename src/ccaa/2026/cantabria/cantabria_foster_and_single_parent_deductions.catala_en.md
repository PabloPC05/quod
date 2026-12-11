> Module Cantabria_foster_and_single_parent_deductions
> Using Fiscal_types

# W2-CB-05 — Deducción por acogimiento familiar de menores y deducción para familias monoparentales (arts. 2.5 y 2.9)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-05`; artículos: Cantabria 2.5, Cantabria 2.9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `87b4e79671b41897d4eb898ce311fd2edac98f3e003a58760dd571eded56daa0`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaFosterCareDeduction:
  # Art. 2.5: «podrán deducir: a) 240 euros con carácter general, o b) el resultado de multiplicar
  # 240 euros por el número máximo de menores que haya acogido de forma simultánea en el periodo
  # impositivo. En todo caso, la cuantía de la deducción no podrá superar 1.200 euros». La letra
  # b) con un solo menor coincide con la letra a), así que la cuantía es 240 euros por menor
  # simultáneo con el tope de 1.200.
  input maximum_simultaneous_fostered_minors content integer
  # Art. 2.5: «el importe de la deducción se prorrateará por partes iguales en la declaración de
  # cada uno de ellos si optaran por tributación individual». Fracción acotada en [0, 1].
  input prorated_share content decimal
  internal deduction_amount content decimal
  output foster_care_deduction content money

declaration scope CantabriaSingleParentFamilyDeduction:
  # Art. 2.9: «El titular de familia monoparental podrá deducirse 200 euros anuales en su
  # declaración del IRPF, siempre que la base liquidable del periodo impositivo después de las
  # reducciones por mínimo personal y familiar sea inferior a 31.485 euros».
  input single_parent_family_holder content boolean
  # Art. 2.9 y Manual 2025: base liquidable general más base liquidable del ahorro menos el mínimo
  # personal y familiar. El límite es único: no se dobla en tributación conjunta.
  input taxpayer_income_minus_allowance content money
  internal income_limit_met content boolean
  output single_parent_family_deduction content money
```
