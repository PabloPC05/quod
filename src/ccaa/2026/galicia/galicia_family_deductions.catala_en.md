> Module Galicia_family_deductions

# W2-GA-04 — Deducción para familias con hijos e hijas y deducción por acogimiento

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-04`; artículos: Galicia 5.Tres, Galicia 5.Cuatro). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `204b1a5b7428fcb9975bfa4ece7d8b7f4651b589c312ff6bc543a374a9f8b103`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaChildrenFamilyDeduction:
  # Art. 5.Tres.1: «tenga dos descendientes que generen a su favor el derecho a la
  # aplicación del correspondiente mínimo por descendientes».
  input descendants_generating_allowance content integer
  # Art. 5.Tres.2: título de familia numerosa y su categoría especial.
  input large_family_title content boolean
  input large_family_special_category content boolean
  input qualifying_children_count content integer
  # Art. 5.Tres.1 y 2, párrafos segundos: «un grado de discapacidad igual o superior al
  # 65 %».
  input taxpayer_or_descendant_disability_at_least_65 content boolean
  # Art. 5.Tres.3: «su importe será prorrateado entre ellos por partes iguales».
  input taxpayers_sharing_deduction content integer
  # Lectura de la letra b) del número 2: la deducción de familia numerosa de tres o más
  # hijos es 250 euros más 250 por cada hijo. Queda como duda abierta del fragmento.
  internal disability_coefficient content decimal
  internal sharing_share content decimal
  # El apartado 4 declara incompatibles entre sí las deducciones de este apartado: se
  # calculan las dos y el llamador entrega $0 en la que no aplique (art. 77.1.b).
  output two_descendants_family_deduction content money
  output large_family_deduction content money

declaration scope GaliciaFosterCareDeduction:
  # Art. 5.Cuatro: «la cantidad de 300 euros por cada menor en régimen de acogimiento
  # familiar simple, permanente, provisional o preadoptivo, administrativo o judicial».
  input fostered_minors_count content integer
  # Art. 5.Cuatro, párrafo segundo: el acogimiento preadoptivo no da derecho cuando se
  # produce la adopción del menor durante el período impositivo.
  input adoption_of_fostered_minor_in_period content boolean
  # Art. 5.Cuatro, párrafo tercero: prorrateo «por partes iguales» entre los cónyuges o
  # miembros de la pareja de hecho en declaración individual.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output foster_care_deduction content money
```
