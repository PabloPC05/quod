# Hallazgo `W1-18` — la reducción del 60 % de Ceuta y Melilla alcanza a rentas que no la tienen

- **Fecha:** 2026-12-15
- **Órgano:** revisión de la tanda W4-SS / W4-PF (`docs/AUDIT_W4_SS_PF_2026-12-15.md` §7)
- **Módulo afectado:** `Withholdings` (`src/lirpf/2026/withholdings.catala_en.md`), ticket `W1-18`,
  `auditado` desde el cierre de la Oleada 1
- **Estado:** **registrado y no corregido.** La corrección va en rama y PR propias. Esta tanda no
  toca `src/lirpf/2026/withholdings.catala_en.md`, ni sus tests, ni su cierre de auditoría.

## 1. Qué se ha observado

`withholdings.catala_en.md:573-575` compone el tipo como

```catala
definition withholding_rate equals
  if ceuta_or_melilla_reduction_applies then statutory_rate * 40% else statutory_rate
```

y `statutory_rate_is_ceuta_reducible` (`:550-560`) devuelve `true` para diez clases de renta, entre
ellas las tres que no tienen reducción en el texto fijado:

| Clase (`WithholdingIncomeClass`) | Tipo de partida | ¿Está la reducción en el texto? |
| :--- | :--- | :--- |
| `AgriculturalOrLivestockActivity` | 2 % (1 % engorde de porcino y avicultura) | **no** |
| `ForestryActivity` | 2 % | **no** |
| `BusinessActivityUnderObjectiveEstimation` | 1 % | **no** |

Las demás clases marcadas sí la tienen, cada una en su precepto: rendimientos del trabajo
(`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:2447`, art. 80.2 RIRPF, con sus números 3.º a 5.º del
apartado 1), actividades profesionales (`:3013`, art. 95.1 RIRPF, y LIRPF art. 101.5.a) en
`…pre2027…:3849`), capital mobiliario (`:2875`, art. 90.2 RIRPF, con la salvedad del §5.1 de este
documento) y arrendamiento de inmuebles urbanos (`:3160`, art. 100 RIRPF).

## 2. Texto fijado

LIRPF art. 101.5 (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:3843-3851`), literal:

```text
5. Los porcentajes de las retenciones e ingresos a cuenta sobre los rendimientos derivados de
actividades económicas serán:

a) El 15 por ciento, en el caso de los rendimientos de actividades profesionales establecidos en vía
reglamentaria.

No obstante, se aplicará el porcentaje del 7 por ciento sobre los rendimientos de actividades
profesionales que se establezcan reglamentariamente.

Estos porcentajes se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la
deducción en la cuota prevista en el artículo 68.4 de esta Ley.

b) El 2 por ciento en el caso de rendimientos procedentes de actividades agrícolas o ganaderas, salvo
en el caso de las actividades ganaderas de engorde de porcino y avicultura, en que se aplicará el 1 por
ciento.
```

El párrafo de la reducción está **dentro de la letra a)** y su «Estos porcentajes» remite a los dos
porcentajes que esa letra acaba de fijar: 15 y 7. La letra b) no tiene cláusula de reducción.

RIRPF, en el mismo sentido y con tres apartados distintos:

- art. 95.1, párrafo final (`:3013`): «Estos porcentajes se reducirán en un 60 por ciento cuando los
  rendimientos tengan derecho a la deducción en la cuota prevista en el artículo 68.4 …», tras fijar
  el 15 % y el 7 % de las actividades profesionales;
- art. 95.4 (`:3031-3049`), agrícolas y ganaderas: 1 % y 2 %, **sin** párrafo de reducción;
- art. 95.5 (`:3051`), forestales: 2 %, **sin** párrafo de reducción;
- art. 95.6 (`:3053` y siguientes), estimación objetiva: 1 %, **sin** párrafo de reducción.

Dos textos independientes —la ley y su reglamento— coinciden: la reducción se enuncia para las rentas
que la tienen y no se enuncia para estas tres clases.

## 3. Efecto numérico

Con `income_obtained_in_ceuta_or_melilla_with_deduction = true` y una base de retención de
$1.000,00:

| Clase | Tipo del texto | Tipo que publica hoy el módulo | Diferencia en la retención |
| :--- | ---: | ---: | ---: |
| Agrícola o ganadera (restantes casos) | 2 % → $20.00 | 2 % × 40 % = 0,8 % → $8.00 | −$12.00 |
| Agrícola o ganadera (engorde porcino/avicultura) | 1 % → $10.00 | 0,4 % → $4.00 | −$6.00 |
| Forestal | 2 % → $20.00 | 0,8 % → $8.00 | −$12.00 |
| Estimación objetiva | 1 % → $10.00 | 0,4 % → $4.00 | −$6.00 |

La retención practicada sería inferior a la legal en las cuatro filas. No afecta a las rentas
profesionales, del trabajo, del capital mobiliario ni al arrendamiento urbano, donde la reducción sí
existe.

## 4. Lo que **no** se hace en esta tanda

- No se modifica `withholdings.catala_en.md`, ni `src/lirpf/tests/test_withholdings*.catala_en.md`, ni
  `docs/ticket_reports/W1-18__auditor.json`.
- No se toca la fila de `W1-18` en `docs/COVERAGE.md`: sigue `auditado`, y este documento es una
  enmienda pendiente, no un cambio de estado unilateral.
- No se reescribe ningún Coder ni Oracle de la Oleada 4A para compensar el defecto: `W4-PF-04` y
  `W4-PF-05` siguen bloqueados por sus propias dudas, y su prosa cita la reducción donde el texto no
  la pone (ver §6).

## 5. Plan de corrección, en rama y PR propias

1. **ADR del Planner (bloqueante).** Confirmar la lectura literal de §2 —la reducción de la letra a)
   no alcanza a la letra b) ni a los arts. 95.4 a 95.6 RIRPF— y fijar el criterio para las tres
   clases. Si el Planner concluyera lo contrario, el ADR debe explicar por qué «Estos porcentajes»
   incluye los de la letra b) pese a la colocación del párrafo.
2. **Código.** En `statutory_rate_is_ceuta_reducible`, pasar a `false` las tres clases
   (`AgriculturalOrLivestockActivity`, `ForestryActivity`, `BusinessActivityUnderObjectiveEstimation`),
   sin tocar el resto de la tabla ni el `* 40%`.
3. **Tests.** Añadir los cuatro casos de §3 al fichero del Coder y al del Oracle: la misma base de
   $1.000,00 con `income_obtained_in_ceuta_or_melilla_with_deduction = true` y
   `false`, para cada clase corregida, de modo que el caso discrimine (con el defecto, la retención es
   $8.00 o $4.00; sin él, $20.00 o $10.00).
4. **Puertas.** `clerk typecheck` global, `clerk test --backend interpret|ocaml|python|c` del target
   `lirpf_2026` (los 1.084 casos de la Oleada 1 más los nuevos), `check_boundaries.py`,
   `check_repo.py`, `check_contracts.py` y `collect_reports.py --strict`.
5. **Cierre de auditoría nuevo.** El cierre actual de `W1-18` no acredita código modificado
   (AGENTS.md §5.7 y ADR 036 §3.3): hace falta un cierre posterior al cambio, con la duda de §6
   resuelta o registrada.
6. **Documentación.** Actualizar la nota de `W4-PF-04` (`src/lirpf/2026/pf_farming_forestry_and_objective_withholding.catala_en.md:62-63`
   y `:112-113`), que atribuye la reducción a los arts. 101.5 LIRPF y 95.1 RIRPF para las clases
   agrícolas, y este documento, que pasa a histórico.

## 6. Dudas que el ADR debe resolver

1. **`MovableCapitalIncome`.** El módulo aplica la reducción a todo el capital mobiliario, pero el
   art. 90.2 RIRPF la limita a «rendimientos … procedentes de sociedades a que se refiere la letra h)
   del número 3.º» del art. 68.4 (`:2875`). El contrato no distingue ese subconjunto: o se documenta
   que la entrada `income_obtained_in_ceuta_or_melilla_with_deduction` ya lo presume, o se añade el
   matiz. Severidad `media`, `needs_adr: true`.
2. **Alcance de la corrección.** Si el ADR confirma §2, el cambio es de tres ramas del `match` y no
   altera ninguna otra clase; conviene dejarlo escrito para que el cierre de auditoría no tenga que
   reabrir el resto de la tabla.
3. **Rentas del trabajo de la letra h).** El art. 80.2 RIRPF remite a los números 3.º, 4.º y 5.º del
   art. 80.1; el módulo marca además `EmploymentBoardMembership` (número 3.º), que sí está cubierto.
   No hay defecto aquí, pero el ADR debe dejarlo dicho porque la tabla se toca en el mismo `match`.

## 7. Límites

No es una validación ante la AEAT, ni un cambio de estado de `W1-18`, ni una auditoría nueva del
módulo: es el registro del caso y su plan. Las cifras de §3 son aritmética sobre el texto fijado, no
contraste con Renta WEB Open.
