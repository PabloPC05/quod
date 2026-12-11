> Module LaRioja_foster_care_deduction
> Using Fiscal_types

# W2-LR-07 — Deducción por menor en acogimiento familiar de urgencia, temporal o permanente o guarda con fines de adopción (art. 32.4)

Una deducción de cuantía fija por cada menor que conviva con el contribuyente en régimen de
acogimiento familiar de urgencia, temporal o permanente, o en guarda con fines de adopción,
formalizado por el órgano competente en materia de menores de La Rioja. El precepto tiene una
escala de días de tres peldaños —300 euros por menor con 183 días o más de convivencia, 150 euros
por menor si el tiempo de convivencia es inferior a 183 días y superior a 90—, agrupa los
acogimientos cortos cuando ninguno pasa de 90 días, reparte la deducción al 50 % en las
declaraciones individuales y la niega cuando el menor fue adoptado por la misma familia dentro del
período impositivo.

El párrafo cuarto no concede una cantidad por menor a los acogimientos de 90 días o menos: agrupa
sus períodos y permite aplicarle «la deducción correspondiente» a la suma, de modo que el grupo
devenga un solo importe, con los tramos del párrafo tercero aplicados al total. El Manual de Renta
2025 lo confirma con tres ejemplos publicados: tres acogimientos de 40 días dan 150 euros; tres de
70 días, 210 en total, dan 300; y uno de 200 días junto con dos de 60, 120 en total, dan
300 + 150 = 450.

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (norma
`CCAA_LA_RIOJA` del `sources/MANIFEST.json`, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`): líneas 489 a 498, los cinco párrafos del apartado 4 del
artículo 32. La única nota de consolidación cercana —«Se añade por el art. 1.1 de la Ley 9/2025, de
29 de diciembre», línea 443— cierra el apartado 3 del artículo 31 y no alcanza a este apartado, que
no tiene redacción posterior que excluir.

## Artículo 32.4. Deducción por acogimiento familiar de menores

4\. Deducción de 300 euros por cada menor que haya convivido o conviva con el contribuyente dentro del periodo impositivo, en régimen de acogimiento familiar de urgencia, temporal o permanente, o guarda con fines de adopción, formalizado por el órgano judicial o administrativo competente en materia de menores de esta Comunidad Autónoma de La Rioja.

Los contribuyentes con residencia en la Comunidad Autónoma de La Rioja que tengan en su domicilio un menor en régimen de acogimiento familiar de urgencia, temporal o permanente, o guarda con fines de adopción, formalizado por el órgano judicial o administrativo competente de la Comunidad Autónoma de La Rioja, podrán deducir la cantidad de 300 euros por cada uno de dichos menores. Si se optase por declaraciones individuales, cada uno de los contribuyentes con derecho a la deducción se aplicará el 50 % de la misma.

Para tener derecho a esta deducción, los contribuyentes deberán convivir con el menor 183 o más días durante el periodo impositivo. Si el tiempo de convivencia durante el periodo impositivo fuese inferior a 183 días y superior a 90 días, la deducción será de 150 euros por cada menor acogido.

Podrá aplicarse la deducción correspondiente el contribuyente que haya acogido durante el ejercicio a distintos menores, sin que la estancia de ninguno de ellos supere los 90 días, siempre que la suma de los periodos de los distintos acogimientos sí supere, al menos, dicho plazo.

No procederá la deducción por acogimiento familiar cuando se hubiese producido la adopción del menor por la misma familia durante el periodo impositivo.

## Modelo Catala

La `catala-metadata` es la congelada por el Planner para el ticket `W2-LR-07`
(`docs/wave2_backlog/la_rioja.json`, huella
`5cf06ea9966fb8b02cbdb4a00b71048f5444648f5e8d1fdbb888ac938efd7ec3`), copiada completa y sin
cambios. Los tres `internal` que declara son los que el *scope* publica: las cuantías por menor en
`decimal`, los días de los acogimientos cortos y la cuantía del grupo.

```catala-metadata
declaration structure LaRiojaFosterPlacement:
  # Art. 32.4: «300 euros por cada menor siempre que el contribuyente conviva con el menor 183
  # días o más durante el período impositivo» y «150 euros por cada menor, si el tiempo de
  # convivencia ... fuera inferior a 183 días y superior a 90 días». Días de convivencia efectiva
  # en el período impositivo.
  data cohabitation_days content integer
  # «No procederá la deducción por acogimiento familiar cuando se hubiese producido la adopción
  # del menor por la misma familia durante el periodo impositivo».
  data adopted_by_same_family_in_period content boolean

declaration scope LaRiojaFosterCareDeduction:
  # Art. 32.4: un importe por menor. Los acogimientos de 90 días o menos se computan de forma
  # conjunta: «sin que la estancia de ninguno de ellos supere los 90 días, siempre que la suma de
  # los periodos de los distintos acogimientos sí supere, al menos, dicho plazo».
  input foster_placements content list of LaRiojaFosterPlacement
  # «Si se optase por declaraciones individuales, cada uno de los contribuyentes con derecho a la
  # deducción se aplicará el 50 % de la misma».
  input filing_mode content Fiscal_types.FilingMode
  # Contribuyentes con derecho a la deducción sobre los mismos menores. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal individual_placement_amounts content list of decimal
  internal short_stays_total_days content integer
  internal short_stays_amount content decimal
  output foster_care_deduction content money
```

## *Scope* `LaRiojaFosterCareDeduction`

```catala
scope LaRiojaFosterCareDeduction:
  # Contrato de las entradas. `foster_placements` trae un elemento por menor con los dos hechos que
  # el art. 32.4 pone en la mano del llamador: los días de convivencia efectiva dentro del período
  # impositivo y si se produjo la adopción del menor por la misma familia dentro de él. El resto de
  # los requisitos del precepto —régimen de acogimiento de urgencia, temporal o permanente o guarda
  # con fines de adopción «formalizado por el órgano judicial o administrativo competente en materia
  # de menores de esta Comunidad Autónoma de La Rioja» y residencia en La Rioja— entran como hechos
  # ya depurados en la lista (ADR 003 §4.2: lo que no se modela entra como dato del llamador).
  # `filing_mode` es la modalidad de tributación, opción del contribuyente (arts. 83 y 84 LIRPF).
  # `taxpayers_sharing_deduction`, el número de contribuyentes con derecho a la deducción sobre los
  # mismos menores (precondición: >= 1).

  # Art. 32.4, párrafo tercero y ADR 003 §1.1: «300 euros por cada menor ... siempre que el
  # contribuyente conviva con el menor 183 días o más» es `>= 183` —el día exacto devenga los 300
  # euros—, y «150 euros por cada menor, si el tiempo de convivencia en el periodo impositivo fuese
  # inferior a 183 días y superior a 90 días» es `> 90` en la rama que la primera condición deja
  # abierta. El menor adoptado por la misma familia dentro del período no devenga cantidad: «No
  # procederá la deducción por acogimiento familiar cuando se hubiese producido la adopción del
  # menor por la misma familia durante el periodo impositivo». Los acogimientos de 90 días o menos
  # —«sin que la estancia de ninguno de ellos supere los 90 días»— no devengan aquí: los computa el
  # grupo del párrafo cuarto. Las cuantías se arrastran en `decimal` para que la deducción se
  # convierta a `money` una sola vez, al cerrar la cadena (ADR 003 §3.d).
  definition individual_placement_amounts equals
    map each placement among foster_placements to
      (if placement.adopted_by_same_family_in_period then 0.00
       else if placement.cohabitation_days >= 183 then 300.00
       else if placement.cohabitation_days > 90 then 150.00
       else 0.00)

  # Art. 32.4, párrafo cuarto: «Podrá aplicarse la deducción correspondiente el contribuyente que
  # haya acogido durante el ejercicio a distintos menores, sin que la estancia de ninguno de ellos
  # supere los 90 días, siempre que la suma de los periodos de los distintos acogimientos sí supere,
  # al menos, dicho plazo». Suma los días de los acogimientos que no pasan de 90 —condición que la
  # lista ya satisface por construcción, porque el que pasa de 90 devenga su propio tramo arriba— y
  # deja fuera al menor adoptado en el período, que no computa. Un número de días negativo es un dato
  # fuera de dominio y no resta: cada sumando se acota en 0 (ADR 003 §4.1).
  definition short_stays_total_days equals
    Integer.sum of
      (map each placement among foster_placements to
        (if placement.adopted_by_same_family_in_period then 0
         else if placement.cohabitation_days > 90 then 0
         else Integer.max of (placement.cohabitation_days, 0)))

  # Art. 32.4, párrafos tercero y cuarto: el grupo de estancias cortas devenga «la deducción
  # correspondiente» como un solo importe —no uno por menor—, con los tramos del párrafo tercero
  # aplicados a la suma de los períodos: 300 euros si alcanza los 183 días y 150 euros si supera los
  # 90 sin llegar a 183 (los tres ejemplos del Manual: 120 días dan 150 euros, 210 días dan 300 y
  # 200 + 60 + 60 dan 300 + 150). Con 90 días exactos el grupo no devenga nada: el texto exige que
  # la suma «sí supere» el plazo, que es `>` (ADR 003 §1.1).
  definition short_stays_amount equals
    if short_stays_total_days >= 183 then 300.00
    else if short_stays_total_days > 90 then 150.00
    else 0.00

  # Art. 32.4: sin ningún menor que devengue —lista vacía, todos adoptados en el período o todos con
  # una estancia corta que no alcanza el plazo—, la deducción es cero. Es la regla general del
  # *scope*; el derecho es la única `exception` y lleva condición positiva (AGENTS.md §1.2).
  label no_right_to_foster_care_deduction_art_32_4
  definition foster_care_deduction equals $0

  # Art. 32.4 y ADR 003 §3.d: la suma de las cuantías por menor y la del grupo de estancias cortas se
  # prorratea en `decimal` y se convierte a `money` una sola vez, con el suelo en cero de toda
  # deducción en cuota (ADR 003 §4.1). «Si se optase por declaraciones individuales, cada uno de los
  # contribuyentes con derecho a la deducción se aplicará el 50 % de la misma»: la fracción es el
  # reparto por partes iguales entre los contribuyentes con derecho, que en el caso ordinario de dos
  # declarantes es exactamente el 50 % del precepto y en la declaración conjunta no existe (la
  # declaración es una sola). Se acota en [0, 1] y el divisor se blinda con `Integer.max` (ADR 003
  # §3.e.2 y §4.4).
  label foster_care_deduction_art_32_4
  exception no_right_to_foster_care_deduction_art_32_4
  definition foster_care_deduction
  under condition ((Decimal.sum of individual_placement_amounts) + short_stays_amount) > 0.0
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       (((Decimal.sum of individual_placement_amounts) + short_stays_amount)
        * (if filing_mode = Individual
           then Decimal.min of (1.0,
                 1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1))))
           else 1.0)))
```
