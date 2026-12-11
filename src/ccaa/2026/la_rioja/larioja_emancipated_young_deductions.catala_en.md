> Module LaRioja_emancipated_young_deductions
> Using Fiscal_types

# W2-LR-09 — Deducciones por acceso a Internet y por suministro de luz y gas de los jóvenes emancipados (art. 32.9 y 32.10)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-09`; artículos: La Rioja 32.9, La Rioja 32.10). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4c4a295748efe5cf37149fb2f0f7e142c95197f030560abb89630e9545daf4a4`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaInternetAccessDeduction:
  # Art. 32.9 de la Ley 10/2017: «podrán practicar una deducción del 30 % del importe de los
  # gastos anuales facturados y pagados a las empresas suministradoras»; «La deducción se
  # ampliará hasta el 40 % para aquellos contribuyentes jóvenes que constituyan unidades
  # familiares monoparentales o tengan su residencia habitual en un municipio de los relacionados
  # en el anexo I de la presente ley».
  input annual_expenses content money
  # «tendrá la consideración de joven aquel contribuyente que no haya cumplido los 36 años de edad
  # a la finalización del periodo impositivo». Art. 61.3.ª LIRPF: la edad se determina a la fecha
  # de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Unidad familiar monoparental del art. 82.1.2.º LIRPF y residencia en un municipio del anexo I.
  input single_parent_family_unit content boolean
  input resident_in_small_municipality content boolean
  # «En el caso de que convivan en la misma vivienda habitual más de un contribuyente con derecho
  # a la deducción, la misma será prorrateada entre todos ellos». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Art. 32.9, párrafo penúltimo: el límite de base liquidable de la letra común (W2-LR-03).
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  internal applicable_rate content decimal
  # Porcentaje y prorrateo en `decimal`, con un único redondeo al final.
  internal deduction_before_proration content decimal
  output internet_access_deduction content money

declaration scope LaRiojaUtilitiesDeduction:
  # Art. 32.10: «podrán practicar una deducción del 15 % del importe de los gastos anuales
  # facturados y pagados a las empresas suministradoras»; «La deducción se ampliará al 20 % para
  # aquellos contribuyentes jóvenes que tengan su residencia habitual en un municipio de los
  # relacionados en el anexo I de la presente ley»; «La deducción se ampliará al 25 % para
  # contribuyentes jóvenes que constituyan unidades familiares monoparentales».
  input annual_expenses content money
  input taxpayer_birth_date content date
  input accrual_date content date
  input single_parent_family_unit content boolean
  input resident_in_small_municipality content boolean
  # «En el caso de que convivan en la misma vivienda habitual más de un contribuyente con derecho
  # a la deducción, la misma será prorrateada entre todos ellos». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Art. 32.10, párrafo penúltimo: el mismo límite de base liquidable (W2-LR-03).
  input income_limit_met content boolean
  internal young_taxpayer content boolean
  # ADR 006 §10: las ampliaciones al 20 % y al 25 % sustituyen al 15 % y no se acumulan; si
  # concurren las dos circunstancias, el tipo aplicable es el 25 %.
  internal applicable_rate content decimal
  internal deduction_before_proration content decimal
  output utilities_deduction content money
```
