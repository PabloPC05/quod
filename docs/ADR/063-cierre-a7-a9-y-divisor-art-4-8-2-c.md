# ADR-063: cierre de A-7 y A-9 del ADR 055 y divisor del art. 4.8.Dos.c) — **propuesta**

- **Fecha:** 2026-12-19
- **Estado:** **Propuesto.** No ratificado. Este ADR **no decide**: deja las tres lecturas con su
  cita literal, sus alternativas y sus consecuencias, para que la ratificación cierre la duda. Mientras
  no esté ratificado, `W5-IP-01`, `W5-IP-21` y `W5-IP-07` siguen bloqueados para `auditado` y ningún
  módulo del fragmento puede pasar a `validado_aeat` (`docs/ADR/055` §6 y A-10).
- **Ámbito:** LIP 19/1991, arts. 3 párr. 2, 4.8.Dos.c) y 25.3; Ley 38/2022, art. 3.Tres párr. 2.
  Tickets afectados: `W5-IP-01`, `W5-IP-04`, `W5-IP-07` y `W5-IP-21` (y, por la ruta crítica de
  W5-IP-07, `W5-IP-16` a `W5-IP-20` y `W5-IP-22` a `W5-IP-25`).
- **Fuentes fijadas:** `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (LIP; `IP_19_1991` del
  `sources/MANIFEST.json`, commit `979d7f19896992b8cdc3244b906dec39297ad2f0`) y
  `sources/ip_19_1991/2026/BOE-A-2022-22684.md` (Ley 38/2022, art. 3; `ITSGF_38_2022`). Todas las
  líneas citadas se han leído en esas dos copias fijadas, y son las que se citan abajo.
- **Número:** **063**, y no 056. El 056 está ocupado por
  `docs/ADR/056-linea-lg19-grafo-de-citas-y-remisiones.md` en las ramas `feat/lg19-*` y `feat/inv19-*`
  de `dev-machine`, y por encima de él hay más números tomados en otras líneas de trabajo
  (`057-imputacion-precio-aplazado-art-14-2-d`, `058-guarda-consumidor-w4-is-03`,
  `059-recongelado-w4-is-05-dominio-estrecho`, dos ficheros distintos con el `060`, `061-reverso-…` y
  `062-donacion-genuina-donante-irpf-galicia`). La regla del ADR 055 («el siguiente correlativo por
  encima del máximo de `main` y de `auto/staging`») no basta cuando el trabajo vive en ramas de
  función: el máximo de `main` y `auto/staging` es 055, pero el máximo de todas las refs publicadas es
  **062**, y el propio árbol ya tiene dos `060`. Se reserva el **063**, el primero libre por encima de
  ese máximo. Comprobado el 2026-12-19 con `git ls-tree` sobre todas las refs de `dev-machine` y de
  este checkout.
- **Respaldo:** `docs/ADR/003` §3.d, §4.1 y §4.4; `docs/ADR/055` (A-7 y A-9 siguen abiertas);
  `AGENTS.md` §1.2 (prohibido ocultar conflictos), §5.1 (la `catala-metadata` la congela el Planner)
  y §5.14 (reparar sin debilitar). Revisión que motiva esta propuesta:
  `docs/reports/revision_bloqueos_pr117_20261219.md`.

## 1. Contexto

El ADR 055 cerró A-1, A-2 y A-3 y dejó abiertas A-4 a A-12. De ellas, dos mueven una cifra de la base
del Impuesto sobre el Patrimonio y son la causa de que la auditoría de `W5-IP-01` haya rechazado el
módulo y de que el Oracle de `W5-IP-07` no pueda cerrar el contrato:

- **A-7.** El fragmento publica la presunción de continuidad del art. 3, párr. 2 como dos salidas
  (`presumption_of_continuity` y `presumed_assets_value`) «para que el Integrador elija». El módulo de
  `staging` eligió sumar: `taxable_net_wealth = net_wealth + presumed_assets_value`, y el módulo del
  ITSGF copió la misma suma para el umbral de 3.000.000 de euros.
- **A-9.** El art. 25.3 admite «la parte proporcional de las deudas» cuando la exención es parcial y no
  dice sobre qué magnitud se mide esa proporción. El contrato calcula la proporción sobre el total
  computado y la publica; el Oracle discute si el divisor es el bien financiado.

Y una tercera, que no es del ADR 055 pero bloquea `W5-IP-04`: el art. 4.8.Dos.c) compara la
remuneración de dirección con «la totalidad de los rendimientos empresariales, profesionales y de
trabajo personal» y no dice qué ocurre si esa totalidad es cero o negativa.

## 2. A-7 · la presunción de continuidad no añade importe

**Texto (art. 3, párr. 2 LIP, línea 118):** «Se presumirá que forman parte del patrimonio los bienes y
derechos que hubieran pertenecido al sujeto pasivo en el momento del anterior devengo, salvo prueba de
transmisión o pérdida patrimonial.»

**Texto (art. 3.Tres, párr. 2 de la Ley 38/2022, línea 296):** la misma frase, literalmente igual: «Se
presumirá que forman parte del patrimonio los bienes y derechos que hubieran pertenecido al sujeto
pasivo en el momento del anterior devengo, salvo prueba de transmisión o pérdida patrimonial.»

**Lo que dice y lo que no dice.** La norma presume *qué bienes forman parte del patrimonio*, no *cuánto
se suma a un patrimonio ya calculado*. El patrimonio neto del art. 1.2 (línea 102) es «el conjunto de
bienes y derechos de contenido económico de que sea titular» en el devengo: un bien del devengo
anterior que sigue siendo del sujeto pasivo ya está dentro de `net_wealth`. Por eso el defecto común de
los dos dominios —IP y ITSGF— es de **doble cómputo**: `net_wealth + presumed_assets_value` cuenta dos
veces el mismo bien siempre que la titularidad no haya cambiado, que es precisamente el supuesto en el
que la presunción opera.

**Alternativas.**

| # | Lectura | Efecto en la base | Contrato |
| :--- | :--- | :--- | :--- |
| **A-7.a** *(recomendada)* | La presunción es una regla probatoria de la Administración: se publica la señal (`presumption_of_continuity`, `presumed_assets_value`) y **no** entra en la base del autoliquidado. | `taxable_net_wealth = net_wealth` en los dos dominios. | No cambia: las dos salidas ya existen. **Sin recongelado.** |
| **A-7.b** | La presunción sí entra, pero la entrada se redefine como «bienes y derechos del devengo anterior **que no figuran** en el patrimonio del devengo actual, valorados al devengo actual». | `taxable_net_wealth = net_wealth + presumed_assets_value`, sin doble cómputo. | **Recongelado** de `W5-IP-01` y `W5-IP-21`: el `note` de `prior_accrual_assets_value` cambia y el llamador pasa a tener que calcular la diferencia entre dos inventarios. |

**Recomendación (no ratificada).** A-7.a. Es la lectura que el texto sostiene sin añadir nada: la
presunción no crea un importe, y A-7.b obliga al llamador a reconstruir un inventario del ejercicio
anterior que ningún módulo de la oleada guarda (el propio contrato lo dice: «Exige el histórico del
ejercicio anterior, que ningún módulo de la oleada guarda»). A-7.a deja el importe publicado para que
la Oleada 7 pueda mostrar el riesgo de comprobación sin tocar la cuota.

**Consecuencias por dominio (idénticas).**

```catala
# Ip_taxable_event / Itsgf_taxable_event, con la lectura A-7.a:
definition taxable_net_wealth equals net_wealth
```

- `W5-IP-01`: `taxable_net_wealth` reproduce `net_wealth`; `presumed_assets_value` sigue publicado.
- `W5-IP-21`: igual, y el umbral se compara con ese patrimonio neto:
  `meets_wealth_threshold = taxable_net_wealth > $3,000,000.00` (art. 3.Uno, línea 284: «superior a
  3.000.000 de euros»).
- **Sin recongelado** con A-7.a: ni `catala_metadata` ni `catala_metadata_sha256` cambian. Con A-7.b hay
  recongelado de los dos tickets y hay que rehacer Coder y Oracle de los dos.
- **Bloqueo mientras no se ratifique:** `W5-IP-01` y `W5-IP-21` quedan en `pendiente`; el Oracle puede
  escribir los casos de las dos ramas (con y sin presunción) pero el Auditor no puede declararlos
  `auditado`.

## 3. A-9 · el divisor de la proporción del art. 25.3

**Texto (art. 25.3 LIP, línea 486, añadido por la Ley 6/2000):** «En ningún caso serán objeto de
deducción las deudas contraídas para la adquisición de bienes o derechos exentos. Cuando la exención
sea parcial, será deducible, en su caso, la parte proporcional de las deudas.»

**Lo que dice y lo que no dice.** La primera frase es una prohibición absoluta («en ningún caso») que
alcanza a la deuda de un bien **totalmente** exento. La segunda supone un bien **parcialmente** exento
—el único caso de la LIP es la vivienda habitual hasta 300.000 euros del art. 4.Nueve, línea 212— y
manda deducir «la parte proporcional de las deudas», sin decir respecto de qué se mide la proporción.
El texto tampoco dice si la proporción se aplica por bien o sobre el total del patrimonio.

**Alternativas.**

| # | Divisor de la proporción | Consecuencia | Contrato |
| :--- | :--- | :--- | :--- |
| **A-9.i** *(lo que hace hoy el contrato)* | El total computado del patrimonio (`total_asset_value`, que `IpDeductibleDebts` ya recibe). | Una hipoteca sobre un bien exento en parte se deduce en proporción al peso de su importe exento en el patrimonio, no a la parte exenta del propio bien. | **Se calcula hoy**: es una elección de modelado y el contrato la publica (`exempt_asset_debt_proportion`) para que sea auditable. No tiene cita en el art. 25.3. |
| **A-9.ii** | El valor del bien financiado: la deuda se deduce solo en la parte no exenta del propio bien (fracción exenta / valor del bien). | La deducción se mide bien a bien. | Lectura literal de «la parte proporcional de las deudas» referida a la deuda del bien parcialmente exento. **Necesita recongelado**: el contrato no recibe el valor del bien financiado (`exempt_asset_value` es el importe exento, no el valor del bien), así que hay que añadir una entrada, del tipo `financed_asset_value`. |
| **A-9.iii** | La proporción bien a bien sobre una lista de deudas y de valores de bienes. | Igual que A-9.ii, con reparto explícito por bien. | La misma frase, leída «por bien». **Recongelado** con listas paralelas de deudas y valores. |

**Recomendación (no ratificada).** Ninguna: la duda **no se cierra aquí**. Las tres lecturas caben en
el texto y la elección mueve la base; A-9.i es la única que se calcula con el contrato congelado, y eso
no la hace correcta, solo la hace la que el módulo puede ejecutar hoy. A-9.ii es la lectura que el
Oracle defiende y la que no necesita magnitudes ajenas al precepto, pero exige recongelado. La AEAT no
tiene en `sources/` ningún criterio sobre este divisor y el modelo 714 no es norma consolidada
(ADR 055 §2, «Cautela declarada»), así que ratificar sin ese respaldo sería inventar la interpretación.
**Resultado: `W5-IP-07` bloqueado.**

**Bloqueo.** `W5-IP-07` sigue bloqueado y con él la ruta crítica de `W5-IP-16` a `W5-IP-20` y de
`W5-IP-22` a `W5-IP-25`: sin divisor ratificado no hay `net_wealth` auditable y el límite conjunto del
60 por 100 del art. 31 (ADR 055 §2) se apoya en esa magnitud.

## 4. El divisor del art. 4.8.Dos.c) cuando la totalidad de los rendimientos no es positiva

**Texto (art. 4.8.Dos.c), línea 198):** «Que el sujeto pasivo ejerza efectivamente funciones de
dirección en la entidad, percibiendo por ello una remuneración que represente más del 50 por 100 de la
totalidad de los rendimientos empresariales, profesionales y de trabajo personal.»

**Texto (línea 200):** «A efectos del cálculo anterior, no se computarán entre los rendimientos
empresariales, profesionales y de trabajo personal, los rendimientos de la actividad empresarial a que
se refiere el número uno de este apartado.»

**Texto (línea 202):** «Cuando la participación en la entidad sea conjunta con alguna o algunas personas
a las que se refiere la letra anterior, las funciones de dirección y las remuneraciones derivadas de la
misma deberán de cumplirse al menos en una de las personas del grupo de parentesco, sin perjuicio de
que todas ellas tengan derecho a la exención.»

**El problema.** «Más del 50 por 100 de la totalidad» es un cociente con denominador igual a la suma de
los rendimientos computables. El texto no prevé que esa suma sea cero ni negativa: con cero el cociente
no existe y ninguna remuneración positiva puede superarlo; con una suma negativa, la comparación
`remuneración > 50 % × total` se cumple trivialmente y eximiría justo el caso contrario al que la norma
quiere premiar.

**Alternativas.**

| # | Tratamiento | Fundamento | Coste |
| :--- | :--- | :--- | :--- |
| **A-4.8.c.i** *(recomendada)* | Dato fuera de dominio: el llamador no entrega una totalidad ≤ 0; el contrato lo documenta y el módulo no inventa un resultado. | ADR 003 §4.4: «un dato fuera de dominio […] es un error de quien llama, no un supuesto regulado». | Documentación en el módulo y en el `note` de `business_and_professional_income`; **sin recongelado**. |
| **A-4.8.c.ii** | El requisito no se cumple cuando la totalidad es ≤ 0 (la exención no se aplica). | Lectura prudente: sin base de comparación no hay «más del 50 por 100». | El módulo acota la condición; el Oracle tiene que fijar los dos casos. |
| **A-4.8.c.iii** | Se publica un `optional of decimal` con `Absent` en el cociente y el llamador decide. | ADR 003 §3.e.4, que fija `Absent` para el divisor cero en el tipo medio. | Recongelado: cambia una salida del contrato. |

**Recomendación (no ratificada).** A-4.8.c.i, que es la única que no añade una regla que el texto no
tiene y la que ya usa la casa para los datos fuera de dominio. No se ratifica aquí porque el Auditor
podría sostener A-4.8.c.ii con el argumento de que el requisito es un hecho que hay que cumplir.

**Segundo defecto del mismo artículo, con el texto resuelto.** La vía familiar de la línea 202 no es un
divisor: es una condición disyuntiva («las funciones de dirección y las remuneraciones […] deberán de
cumplirse al menos en una de las personas del grupo de parentesco»). El módulo de `staging` la está
resolviendo sobre el sujeto pasivo y no sobre el grupo. La corrección no necesita ADR: el contrato ya
tiene `family_group_member_directs_and_is_remunerated`, y el módulo debe usarlo como la condición que
basta cuando la participación es conjunta (art. 4.8.Dos.b), línea 196: «o del 20 por 100 conjuntamente
con su cónyuge, ascendientes, descendientes o colaterales de segundo grado»).

## 5. Consecuencias

- **Desbloqueado por este ADR (cuando se ratifique):** `W5-IP-01` y `W5-IP-21` con A-7.a; `W5-IP-04` con
  A-4.8.c.i. `W5-IP-07` **no se desbloquea**: A-9 se deja a propósito sin recomendación (§3).
- **Sigue bloqueado sin decisión:** `W5-IP-03` (recongelado del art. 4.1, sin ADR, ver
  `docs/reports/cambios_aplicables_w5ip_20261219.md`), `W5-IP-06` y `W5-IP-08` (recongelado), `W5-IP-14`
  (enmienda del Planner) y, mientras A-10 no se cierre, todo el `validado_aeat` del fragmento.
- **Sin recongelado** con A-7.a y A-4.8.c.i: las dos lecturas caben en los contratos ya congelados y se
  apoyan en salidas que ya existen. Ningún `catala_metadata_sha256` de `docs/wave5_backlog/ip_itsgf.json`
  cambia por este ADR; A-9.ii o A-9.iii sí obligarían a recongelar `W5-IP-07`.
- **Pruebas que acompañan a la propuesta.** Las tres metadata recongelables propuestas en
  `docs/reports/cambios_aplicables_w5ip_20261219.md` pasan `catala typecheck --language en`
  (Catala 1.3.2 del `flake.nix`). Este ADR no añade umbrales nuevos: el de 3.000.000 de euros y el de
  los 9.040 de La Rioja son los que ya declaran los fragmentos.
