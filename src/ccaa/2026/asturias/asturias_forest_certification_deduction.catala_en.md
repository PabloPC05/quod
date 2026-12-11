> Module Asturias_forest_certification_deduction
> Using Fiscal_types

# W2-AS-17 — Certificación de la gestión forestal sostenible (art. 14)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-17`; artículos: Asturias 14). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `907d5afd65829c0e055996c9f58c3fa8b242d436341c8b3ad3b9e5fd072efe89`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasForestCertificationDeduction:
  # Art. 14.1: 30 por ciento de las cantidades invertidas durante el ejercicio para la
  # obtención de la certificación de la gestión forestal sostenible de la Entidad Solicitante
  # de la Certificación Forestal Regional del Principado o entidad equivalente, por los
  # propietarios de montes ubicados en el territorio de la Comunidad. Art. 14.2: la base
  # incluye todos los costes asociados a la certificación y excluye las subvenciones
  # recibidas para ese fin. Art. 14.3: la deducción se aplica en el ejercicio en que se
  # obtenga la certificación y el importe máximo es de 1.000 euros por contribuyente.
  # Art. 14.4: prorrateo por partes iguales entre los contribuyentes con derecho en relación
  # con los mismos bienes que tributen individualmente.
  input investment_amount content money
  input public_subsidies_for_certification content money
  input taxpayers_sharing_deduction content integer
  internal maximum_deduction_base content decimal
  internal deduction_base content decimal
  internal maximum_deduction content decimal
  internal sharing_share content decimal
  output forest_certification_deduction content money
```
