> Module Murcia_single_parent_family_deduction
> Using Fiscal_types

# W2-MU-14 — Deducción por familia monoparental (Murcia)

Decreto Legislativo 1/2010, de 5 de noviembre, por el que se aprueba el Texto Refundido de las
disposiciones legales vigentes en la Región de Murcia en materia de tributos cedidos
(`CCAA_MURCIA` del `sources/MANIFEST.json`, `BOE-A-2011-10542`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`). Texto literal copiado sin modificar de
`sources/ccaa/2026/murcia/BOE-A-2011-10542.md`, líneas 503 a 522: el art. 1.Dieciséis completo.
La norma no trae ninguna nota `<small>` de consolidación en este tramo, así que no hay nada que
excluir y el artículo se copia byte a byte.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-14`, huella
`4560e72ca35d6aad7c7a9e6d44a609436b154f261777d36e9c93d1da401b5ba4`) y se reproduce aquí sin
cambios:

```catala-metadata
declaration scope MurciaSingleParentFamilyDeduction:
  # Art. 1.Dieciséis.1: «Podrá aplicar una deducción de 303 euros sobre la cuota autonómica
  # del impuesto todo contribuyente que tenga a su cargo descendientes», siempre que no
  # conviva con otra persona ajena a ellos salvo ascendientes con derecho al mínimo por
  # ascendientes (hecho acreditado del llamador).
  input single_parent_family content boolean
  # Art. 1.Dieciséis.2: los descendientes no pueden tener rentas anuales, excluidas las
  # exentas, superiores a 8.000 euros (hecho acreditado del llamador).
  input dependent_descendants_income_limit_met content boolean
  # Art. 1.Dieciséis.5: «No tendrán derecho a esta deducción los contribuyentes cuya suma de
  # base imponible y anualidades por alimentos exentas excedan de 35.240 euros».
  input general_tax_base content money
  input savings_tax_base content money
  input exempt_food_annuities content money
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output single_parent_family_deduction content money
```

Decisiones de modelado que la letra del precepto no cierra y que se aplican aquí:

1. **La deducción es una cuantía única de 303 euros, no una cuantía por descendiente.** El
   apartado 1 dice «una deducción de 303 euros» sobre «todo contribuyente que tenga a su cargo
   descendientes», y solo el apartado 2 se ocupa de qué se entiende por descendiente: el número de
   descendientes no multiplica el importe, y por eso el *scope* no recibe la lista. Es una cuantía
   fija en `money` —`maximum_deduction`— y no hay producto ni prorrateo que redondear (ADR 003
   §3.d; `rounding_notes` del backlog).

2. **El requisito del apartado 1 es un hecho acreditado del llamador.** «Siempre que no conviva con
   cualquier otra persona ajena a los citados descendientes, salvo que se trate de ascendientes que
   generen el derecho a la aplicación del mínimo por ascendientes» no se puede reconstruir con datos
   del *scope* y entra como `single_parent_family` (ADR 003 §4.2): es el llamador quien califica la
   unidad familiar y quien decide si los ascendientes concurrentes generan el mínimo estatal del
   art. 59 LIRPF.

3. **Los límites de renta de los descendientes (apartados 2, 3 y 4) también son del llamador.** Las
   letras a) y b) del apartado 2 ponen el techo de 8.000 euros en las rentas anuales del descendiente
   excluidas las exentas; el apartado 3 asimila a descendientes las personas vinculadas por tutela y
   acogimiento; y el apartado 4 conserva el derecho cuando convive un descendiente sin derecho a
   deducción cuyas rentas no sean superiores a 8.000 euros. Ninguno de los tres apartados cambia el
   importe de la deducción, solo su procedencia, así que se condensan en el booleano
   `dependent_descendants_income_limit_met`, que el llamador entrega ya depurado (ADR 003 §4.2). El
   techo de 8.000 euros es una frontera del ticket y se documenta como tal en los tests.

4. **Los 183 días del apartado 6 son la regla de cómputo de la convivencia, no un dato del
   *scope*.** «Se entenderá que ha existido convivencia cuando tal situación se haya producido
   durante al menos 183 días al año» resuelve el supuesto de alteración de la situación familiar y
   alimenta la calificación que el llamador hace en `single_parent_family`; el *scope* no reconstruye
   el cómputo de días porque no recibe fechas ni días de convivencia. Es la segunda frontera del
   ticket y se documenta en los tests.

5. **El límite del apartado 5 se mide sobre la suma de las dos bases imponibles más las anualidades
   por alimentos exentas.** El precepto dice «cuya suma de base imponible y anualidades por alimentos
   exentas excedan de 35.240 euros»: entran la base imponible general, la del ahorro y las
   anualidades exentas percibidas por los hijos que conviven y dan derecho a la deducción (nota del
   backlog). Las tres son importes que se suman y se comparan con otro importe, así que la
   comparación se hace en `money` (ADR 003 §3.b) y una base imponible negativa se conserva con su
   signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma se cumple igual y no se recorta.

6. **«Excedan de 35.240 euros» es `>`, así que el límite se cumple con `<=` (ADR 003 §1.1).** El
   importe exacto de 35.240,00 euros conserva el derecho a la deducción y el céntimo siguiente lo
   retira. El límite es único: el apartado 5 no lo dobla en tributación conjunta ni lo modula por
   modalidad, y la `catala-metadata` congelada no recibe `filing_mode`.

7. **Regla base de importe cero y excepción positiva (AGENTS.md §1.2).** La deducción se modela con
   una regla base de `$0` —el supuesto en que falta la condición de familia monoparental, las rentas
   de los descendientes superan el techo o la suma del apartado 5 excede el límite— y la concesión
   como excepción de la anterior bajo la condición positiva conjunta de los tres requisitos. No
   aparece ningún `not` en `under condition`.

8. **Suelo en `$0` (ADR 003 §4.1).** La deducción es una minoración de la cuota íntegra autonómica y
   su importe nunca es negativo; `Money.max of $0, maximum_deduction` lo garantiza con la cuantía
   legal, que además es positiva por construcción.

## Artículo 1.Dieciséis. Deducción por familia monoparental.

Dieciséis. Deducción por familia monoparental.

1\. Podrá aplicar una deducción de 303 euros sobre la cuota autonómica del impuesto todo contribuyente que tenga a su cargo descendientes, siempre que no conviva con cualquier otra persona ajena a los citados descendientes, salvo que se trate de ascendientes que generen el derecho a la aplicación del mínimo por ascendientes establecido en el artículo 59 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

2\. Se considerarán descendientes a los efectos de la presente deducción:

a) Los hijos menores de edad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

b) Los hijos mayores de edad con discapacidad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

c) Los descendientes a que se refieren las letras a) y b) anteriores que, sin convivir con el contribuyente, dependan económicamente de él y estén internados en centros especializados.

3\. Se asimilarán a descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación aplicable.

4\. En caso de convivencia con descendientes que no den derecho a deducción, no se perderá el derecho a la misma siempre y cuando las rentas anuales del descendiente, excluidas las exentas, no sean superiores a 8.000 euros.

5\. No tendrán derecho a esta deducción los contribuyentes cuya suma de base imponible y anualidades por alimentos exentas excedan de 35.240 euros. Las anualidades por alimentos exentas que hay computar son las percibidas por los hijos que convivan y den derecho a aplicar la deducción al contribuyente.

6\. Cuando a lo largo del ejercicio se lleve a cabo una alteración de la situación familiar por cualquier causa, a efectos de aplicación de la deducción, se entenderá que ha existido convivencia cuando tal situación se haya producido durante al menos 183 días al año.

El apartado 1 concede una deducción única de 303 euros al contribuyente con descendientes a su cargo
que no convive con otras personas ajenas a ellos, con la salvedad de los ascendientes que generan el
mínimo estatal del art. 59 LIRPF; el apartado 2 define qué descendientes cuentan, con el techo de
8.000 euros de rentas anuales; el apartado 3 asimila la tutela y el acogimiento; el apartado 4
conserva el derecho pese a la convivencia con descendientes que no lo generan; el apartado 5 somete
el derecho a que la suma de la base imponible y las anualidades por alimentos exentas no exceda de
35.240 euros; y el apartado 6 fija en 183 días al año el cómputo de la convivencia cuando la
situación familiar se altera dentro del ejercicio.

```catala
scope MurciaSingleParentFamilyDeduction:
  # Art. 1.Dieciséis.5: «No tendrán derecho a esta deducción los contribuyentes cuya suma de base
  # imponible y anualidades por alimentos exentas excedan de 35.240 euros», siendo las anualidades
  # computables «las percibidas por los hijos que convivan y den derecho a aplicar la deducción». La
  # suma de los tres importes se compara en `money` contra `money` (ADR 003 §3.b) y una base
  # imponible negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1). «Excedan
  # de» es `>` (ADR 003 §1.1), así que el derecho se conserva con `<=`: 35.240,00 euros exactos dan
  # la deducción y 35.240,01 la retiran. El límite es único y no se dobla en tributación conjunta.
  definition income_limit_met equals
    (general_tax_base + savings_tax_base + exempt_food_annuities) <= $35,240.00

  # Art. 1.Dieciséis.1: «Podrá aplicar una deducción de 303 euros sobre la cuota autonómica del
  # impuesto». Es una cuantía legal única, no una cuantía por descendiente, y entra como importe en
  # `money`: no hay producto, división ni prorrateo que redondear (ADR 003 §3.d).
  definition maximum_deduction equals $303.00

  # Art. 1.Dieciséis.1, 2 y 5: sin la condición de familia monoparental del apartado 1, con rentas
  # de los descendientes por encima del techo del apartado 2 (o del apartado 4) o con la suma del
  # apartado 5 por encima de 35.240 euros, no hay derecho a la deducción. Es la regla base del
  # importe y la concede la excepción positiva de abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_single_parent_family_deduction_art_1_dieciteis
  definition single_parent_family_deduction equals $0

  # Art. 1.Dieciséis.1, 2 y 5: la cuantía de 303 euros cuando concurren los tres requisitos —familia
  # monoparental, descendientes dentro del techo de rentas y suma de bases y anualidades exentas sin
  # exceder el límite—. La deducción es una minoración de la cuota íntegra autonómica y su importe
  # nunca es negativo (ADR 003 §4.1).
  label single_parent_family_deduction_art_1_dieciteis_1
  exception no_right_to_single_parent_family_deduction_art_1_dieciteis
  definition single_parent_family_deduction
  under condition
    single_parent_family
    and dependent_descendants_income_limit_met
    and income_limit_met
  consequence equals Money.max of $0, maximum_deduction
```
