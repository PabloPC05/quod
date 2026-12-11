> Module Valencia_electric_vehicle_deduction
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículo 4.Uno.y). Deducción por adquisición de vehículos eléctricos nuevos

Deducción de la cuota íntegra autonómica valenciana por las cantidades destinadas durante el período
impositivo a la adquisición de vehículos nuevos de las categorías incluidas en la Orden 5/2020, de 8
de junio. El contribuyente deduce el 10 por 100 de lo destinado a la adquisición, con la base acotada
por el importe máximo subvencionable de cada tipo de vehículo incrementado en un 10 por 100 y
excluida la parte financiada con subvenciones o ayudas públicas, siempre que la suma de su base
liquidable general y de la base liquidable del ahorro no supere el perímetro de renta del párrafo
primero del apartado cuatro del artículo cuarto. La deducción se practica, como mucho, por la
adquisición de un único vehículo en el período impositivo.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`): líneas 632 a 636 para la letra y). Las notas de
consolidación del artículo no alcanzan a esta letra, así que no hay redacción posterior que excluir
(`AGENTS.md` §5.10).

## Artículo 4.Uno.y) — adquisición de vehículos eléctricos nuevos

y) El 10 % de las cantidades destinadas por el contribuyente durante el periodo impositivo a la adquisición de vehículos nuevos pertenecientes a las categorías incluidas en la Orden 5/2020, de 8 de junio, de la Conselleria de Política Territorial, Obras Públicas y Movilidad, por la cual se aprueban las bases reguladoras para el otorgamiento de subvenciones para la adquisición o electrificación de bicicletas urbanas y vehículos eléctricos de movilidad personal siempre que la suma de su base liquidable general y de su base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

La base máxima de la deducción estará constituida por el importe máximo subvencionable para cada tipo de vehículo, de acuerdo con la mencionada Orden 5/2020, de 8 de junio, incrementado en un 10 %, del que se excluirá la parte de la adquisición financiada con subvenciones o ayudas públicas.

Por periodo impositivo cada contribuyente podrá deducirse las cantidades destinadas a la adquisición de un único vehículo.

## Artículo 4.Cuatro, párrafo primero — perímetro de renta de la letra y)

La letra y) está en la enumeración cerrada del párrafo primero del apartado cuatro: la suma de la base
liquidable general y de la base liquidable del ahorro no puede superar 30.000 euros en tributación
individual ni 47.000 en conjunta. El módulo no recibe esas bases: el hecho entra como
`general_income_limit_met`, que publica el ticket W2-CV-03.

Cuatro. A los efectos de lo dispuesto en los subapartados 1 y 2 del párrafo primero de la letra a), en el párrafo primero de la letra b), en el párrafo primero de la letra c), en el párrafo primero de la letra d), cuando el contribuyente pertenezca a una familia numerosa o monoparental de categoría general; en el punto 2 del párrafo segundo de la letra e), en el punto 3 del párrafo segundo de la letra f), en el párrafo primero de la letra g), en el párrafo primero de la letra h), en el párrafo sexto de la letra i), en el segundo párrafo de las letras k) y l), en el punto 4.º del párrafo segundo de la letra n), en el punto 3.º del párrafo segundo de la letra ñ), el cuarto párrafo de la letra u, en el punto 3 del párrafo segundo de la letra v), en el párrafo segundo de la letra w), en el párrafo primero de la letra y) y en el párrafo segundo de la letra Ab del apartado uno del artículo cuarto de esta ley la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a 47.000 euros, en tributación conjunta.

## Artículo 4.Cinco, apartado 1 — minoración proporcional del importe

El coeficiente de este apartado se aplica a «los importes y límites de deducción». La letra y) es una
deducción de cuantía fija a efectos de la minoración (ADR 005 §12): el coeficiente multiplica el
importe que resulta del 10 por 100, sin tocar la base máxima legal. El módulo recibe el coeficiente ya
calculado en `deduction_amount_coefficient`, del ticket W2-CV-03, y no rehace la fórmula del apartado.

Cinco. 1. En los supuestos a los que se refiere el párrafo primero del apartado cuatro de este artículo, los importes y límites de deducción se aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta.

## Decisiones de modelado

1. **El 10 por 100 se aplica sobre la base acotada.** La deducción es el 10 por 100 de las cantidades
   destinadas a la adquisición, pero la base no puede superar la base máxima legal. La base efectiva
   es, por tanto, `min(vehicle_amount, maximum_deductible_base)` y la deducción el 10 por 100 de ese
   mínimo.
2. **La base máxima es un dato del llamador.** «La base máxima de la deducción estará constituida por
   el importe máximo subvencionable para cada tipo de vehículo, de acuerdo con la mencionada Orden
   5/2020 ... incrementado en un 10 %»: el importe por tipo de vehículo no está en el BOE y lo aporta
   el llamador en `maximum_subsidised_amount`. El módulo solo aplica el incremento del 10 por 100 y
   excluye la parte financiada con subvenciones.
3. **La subvención pública se excluye de la base máxima.** «Del que se excluirá la parte de la
   adquisición financiada con subvenciones o ayudas públicas»: la base máxima es
   `maximum_subsidised_amount × 1,10 − public_subsidy_amount`, acotada en cero. Una subvención mayor
   que el máximo subvencionable incrementado deja la base en cero y no hay deducción.
4. **Un único vehículo por período.** «Por periodo impositivo cada contribuyente podrá deducirse las
   cantidades destinadas a la adquisición de un único vehículo»: el `scope` recibe el importe de un
   solo vehículo. Si el contribuyente adquirió varios, el llamador entrega el del vehículo que
   devenga la deducción y no suma los demás.
5. **El coeficiente minora el importe, no la base.** ADR 005 §12 clasifica la letra y) entre las
   deducciones de cuantía fija: el coeficiente del art. 4.Cinco multiplica el importe resultante del
   10 por 100 y no la base máxima. El coeficiente no se rehace aquí; llega del ticket W2-CV-03.
6. **Redondeo único (ADR 003 §3.d.1).** La base máxima se compone en `decimal` —el incremento del 10
   por 100 y la exclusión de la subvención— y se convierte a `money` una sola vez. El 10 por 100, el
   mínimo contra la base y el coeficiente se arrastran también en `decimal` y la salida se convierte
   a `money` una sola vez. Nunca hay dos productos ni dos divisiones encadenados sobre `money`.
7. **Deducción nunca negativa (ADR 003 §4.1).** Un importe destinado, una base máxima o un coeficiente
   negativos están fuera de dominio y la salida se queda en cero: una deducción en cuota es una
   minoración y su importe no es negativo.
8. **El requisito de renta entra como hecho del llamador.** El perímetro del art. 4.Cuatro, párrafo
   primero, llega resuelto en `general_income_limit_met`; sin él no hay deducción aunque la
   adquisición y la base estén completas.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-19`, huella `007435b3387abc12f6b674ad788a71e840d63bfb55572fd617425ba3a278c608`) se
reproduce completa y sin cambios:

```catala-metadata
declaration scope ValenciaElectricVehicleDeduction:
  # Art. 4.Uno.y): «El 10 % de las cantidades destinadas por el contribuyente durante el periodo
  # impositivo a la adquisición de vehículos nuevos pertenecientes a las categorías incluidas en
  # la Orden 5/2020, de 8 de junio».
  input vehicle_amount content money
  # «La base máxima de la deducción estará constituida por el importe máximo subvencionable para
  # cada tipo de vehículo, de acuerdo con la mencionada Orden 5/2020 ... incrementado en un 10 %,
  # del que se excluirá la parte de la adquisición financiada con subvenciones o ayudas públicas».
  input maximum_subsidised_amount content money
  input public_subsidy_amount content money
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal maximum_deductible_base content money
  output electric_vehicle_deduction content money
```

## Reglas del `scope`

La salida es una cuantía de la cuota íntegra autonómica y nunca es negativa. La regla general es el
caso sin deducción —requisito de renta del art. 4.Cuatro, párrafo primero, no cumplido— y el derecho
es su única `exception`, con condición positiva: no hay aquí una regla que niegue a otra ni un
`Conflict` que silenciar (`AGENTS.md` §1.2).

```catala
scope ValenciaElectricVehicleDeduction:
  # Art. 4.Uno.y): «La base máxima de la deducción estará constituida por el importe máximo
  # subvencionable ... incrementado en un 10 %, del que se excluirá la parte de la adquisición
  # financiada con subvenciones o ayudas públicas». La cadena se compone en `decimal` —el incremento
  # del 10 por 100 y la exclusión de la subvención— y se convierte a `money` una sola vez
  # (ADR 003 §3.d.1). El suelo en cero cubre una subvención mayor que la base máxima y un importe
  # subvencionable negativo, fuera de dominio (ADR 003 §4.1).
  definition maximum_deductible_base equals
    $1.00 * (Decimal.max of 0.0,
      ((decimal of maximum_subsidised_amount) * 1.10
       - (decimal of public_subsidy_amount)))

  # Art. 4.Uno.y), párrafo primero, y art. 4.Cuatro, párrafo primero: sin cumplir el perímetro de
  # renta no hay deducción. Es la regla general del `scope`; el derecho es la única `exception` y
  # lleva condición positiva (AGENTS.md §1.2).
  label requirements_of_article_4_uno_y_not_met
  definition electric_vehicle_deduction equals $0

  # Art. 4.Uno.y) y ADR 005 §12: el 10 por 100 se aplica sobre la base acotada —el mínimo entre el
  # importe destinado al vehículo y la base máxima— y el coeficiente del art. 4.Cinco multiplica el
  # importe, porque la letra y) es una deducción de cuantía fija a efectos de la minoración. Todo se
  # arrastra en `decimal` y la conversión a `money` es única (ADR 003 §3.d.1). El suelo en cero cubre
  # un importe destinado o un coeficiente negativos, fuera de dominio, y garantiza que la deducción no
  # sea negativa (ADR 003 §4.1).
  label electric_vehicle_deduction_art_4_uno_y
  exception requirements_of_article_4_uno_y_not_met
  definition electric_vehicle_deduction
  under condition general_income_limit_met
  consequence equals
    $1.00 * (Decimal.max of 0.0,
      (0.10
       * (decimal of (Money.min of (vehicle_amount, maximum_deductible_base)))
       * deduction_amount_coefficient))
```
