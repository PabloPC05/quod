# Revisión de los ocho bloqueos de la PR #117 contra las fuentes fijadas y los ADR — 2026-12-19

Nota del agente de correcciones de `fix/qfix19-patrimonio`. **No es un ADR y no valida nada.** Revisa
las ocho filas de `docs/reports/triage_w5ip_w2lr_20261219.md` (PR #117) contra el texto fijado, cita
por cita, y separa lo que se ha podido corregir de lo que exige decisión.

Fuentes fijadas consultadas: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (LIP, `IP_19_1991` del
`sources/MANIFEST.json`, commit `979d7f19896992b8cdc3244b906dec39297ad2f0`),
`sources/ip_19_1991/2026/BOE-A-2022-22684.md` (Ley 38/2022, `ITSGF_38_2022`),
`sources/ip_19_1991/2026/BOE-A-1985-12534.md` (Ley 16/1985, ADR 055 §4) y
`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`. ADR leídos: 003 (§3.d, §4.1 a §4.4), 006 (§15), 009
(§4, §6, §7 y Consecuencias), 055 (§2, §3, §4 y §6). Ramas leídas sin escribir en ellas: `origin/main`,
`origin/docs/triage-w5ip-w2lr-20261219`, `origin/feat/wave2b-luffy`, `origin/fix/qfix19-wire`, más
`wave2/W2-LR-14/coder`, `wave2/W2-LR-14/oracle`, `review/luffy-W2-LR-14-coder` y
`review/luffy-W2-LR-14-oracle`.

## 1. Veredicto por bloqueo

| # | Bloqueo del triaje | Veredicto contra el texto | Estado tras esta rama |
| :--- | :--- | :--- | :--- |
| 1 | `W5-IP-01:auditor` — doble cómputo de la presunción del art. 3, párr. 2 | **Confirmado.** LIP línea 118; la presunción dice qué bienes forman parte del patrimonio, no cuánto se suma | Nota del fragmento corregida; módulo corregido y **ejecutado** en copia aislada sobre `auto/staging` `e537d545` (20 de 68 escenarios fallaban, los 68 pasan en `interpret`, `ocaml`, `python` y `c`; `patches/w5ip-2026-12-19/`); ADR 063 §2 propuesto. **Sigue bloqueado** hasta ratificar A-7 |
| 2 | `W5-IP-03:auditor` — supuestos del art. 4.Uno fundidos | **Confirmado y más grave de lo que dice el triaje.** LIP 126-130: además de la antigüedad, la protección es distinta en cada supuesto y el contrato comparte los dos booleanos | Propuesta de `catala-metadata` que separa los cuatro hechos, con `catala typecheck` en verde; **no aplicada**. Recongelado del Planner |
| 3 | `W5-IP-04:oracle` — vía familiar del art. 4.Ocho y divisor ≤ 0 | **Confirmado en las dos partes.** LIP 202 es una condición «al menos en una de las personas del grupo»; LIP 198 no prevé una totalidad de rendimientos ≤ 0 | División indeterminada: la vía familiar es corrección de módulo sin ADR (el contrato ya tiene el hecho); el divisor ≤ 0 va al ADR 063 §4 con tres alternativas. **Bloqueado** |
| 4 | `W5-IP-06:oracle` — deuda del vendedor del art. 8.Dos y hecho de la titularidad | **Confirmado, y con dos citas mal, no una.** LIP 336 impone la deuda al vendedor; LIP 326 es el hecho del párrafo 4 del art. 7 | **18 `source_lines` corregidas** (las dos del triaje y 16 más, §3); propuesta de contrato con `seller_debt_value` y `title_duly_proven`, con `catala typecheck` en verde. Recongelado |
| 5 | `W5-IP-07:oracle` — A-9, el divisor del art. 25.3 | **Confirmado que es la duda; refutado que se cierre con el texto.** LIP 486 no dice sobre qué se mide la proporción | ADR 063 §3 con las tres lecturas y **sin recomendación**. `W5-IP-07` **bloqueado**, y con él la ruta crítica 16-20 y 22-25 |
| 6 | `W5-IP-08:oracle` — valor contable del inmueble afecto | **Confirmado para el valor contable; refutado el «indicador de multipropiedad».** LIP 374 exige el valor del art. 10; LIP 362-366 ya está en el contrato (`timeshare_gives_partial_ownership`, `timeshare_acquisition_price`) | Propuesta aditiva con `business_real_estate_accounting_value`, `catala typecheck` en verde. Recongelado |
| 7 | `W5-IP-14:coder` + `oracle` — la rama del art. 22 y los casos 4.1 a 4.4 | **Confirmado.** LIP 466: «sin perjuicio de lo previsto en el artículo 11» y el contrato ya tiene `rights_affected_to_business` | La rama afecta ya está fijada por cinco casos del Coder (`caf6a112`), comprobados como no vacuos con una mutación sobre copia desechable; el Oracle (`111915d0`) la deja sin aserto a propósito. No hay defecto de cálculo que parchear: falta la enmienda del Planner. **Sin recongelado** |
| 8 | `W2-LR-14:oracle` — base de la letra a) y rama del coder mal apuntada | **Confirmado y con un defecto mayor que el del triaje: el módulo de `main` contradice su `catala-metadata` congelada** | **Corregido y ejecutado**: módulo + dos ficheros de tests contra ADR 009 §7; 107/107 en `ocaml`, `python` y `c`. `python3 scripts/check_repo.py` en verde |

## 2. Lo que he corregido y ejecutado

1. **`W2-LR-14` (bloqueo 8).** El módulo de `main`
   (`src/ccaa/2026/la_rioja/larioja_transitional_home_deductions.catala_en.md`) declaraba
   `state_home_investment_deduction_base` en el *scope* de rehabilitación y minoraba en él los 9.040
   euros. La `catala-metadata` congelada de `docs/wave2_backlog/la_rioja.json` **no** declara esa
   entrada para la letra a) —su nota remite a ADR 009 §7, «el precepto la ciñe a las deducciones de las
   letras b) y c)»— y su huella es `0b3a744f…`, no la `1fca360c…` que el módulo decía reproducir. El
   defecto cambiaba la cuota: 442,35 € en vez de los 452,00 € del caso de control del ADR. Corregido el
   módulo (metadata congelada pegada tal cual, `maximum_base = $9,040.00` en la letra a), prosa y
   decisiones 4 y 5 separadas por letras), y puestos al día los dos ficheros de tests: la frontera de
   la letra a) se mide sobre la cantidad satisfecha y la de la letra b) sigue sobre la base estatal. Las
   doce expectativas afectadas se recalcularon a mano desde el ADR y se comprobaron con el intérprete.
2. **`wire_wave2.py --register-existing --check` (guarda).** La rama de `--register-existing` se resolvía
   antes de mirar `--check` y escribía `clerk.toml` en un checkout ajeno. Ahora `--check` no escribe y
   devuelve error con los módulos que faltarían registrar; dos tests nuevos en
   `scripts/tests/test_wire_wave2.py`.
3. **`source_lines` de `docs/wave5_backlog/ip_itsgf.json`.** 18 citas corregidas contra la copia fijada
   (tabla completa en `docs/reports/cambios_aplicables_w5ip_20261219.md` §1). Las del triaje eran
   `W5-IP-06` (`:338` → `:336`); las otras 16 afectan a `W5-IP-02`, `W5-IP-03`, `W5-IP-04` y `W5-IP-05`,
   que citaban notas de consolidación `<small>` y apartados contiguos en lugar del precepto, y a
   `W5-IP-22` y `W5-IP-24` (una línea de menos en cada remisión).
4. **Notas del fragmento sobre la presunción.** `W5-IP-01` decía que «la lectura literal suma los bienes
   no probados al patrimonio» y sus `rounding_notes` describían `taxable_net_wealth` como la suma de dos
   `money`: eso era la licencia con la que el Coder sumó. Sustituido por la lectura que el texto
   sostiene y por la advertencia equivalente en `W5-IP-21` (art. 3.Tres, párr. 2 de la Ley 38/2022,
   línea 296, es la misma frase). La decisión sigue en el ADR 063 §2.
5. **`docs/SYMBOLS_INDEX.md`** regenerado tras el cambio de símbolos de `W2-LR-14`.
6. **El doble cómputo de la presunción (bloqueo 1), ejecutado.** Con acceso de solo lectura a
   `dev-machine` (`BatchMode=yes`, `StrictHostKeyChecking=yes`) se leyeron los módulos y las pruebas de
   `auto/staging` = `e537d545` con `git show` selectivo, y se compuso una copia aislada fuera del
   repositorio con esos 19 módulos de `ip_2026`. Sobre ella: los dos módulos pasan de
   `taxable_net_wealth = net_wealth + presumed_assets_value` a `taxable_net_wealth = net_wealth`; con
   las pruebas de la serie, **antes 48/68 y después 68/68** en `interpret`, `ocaml`, `python` y `c`. Los
   veinte escenarios que fallaban, con su valor obtenido y el esperado, están en
   `patches/w5ip-2026-12-19/README.md` §4. La rama `auto/staging` no se ha modificado y su árbol no se
   ha republicado; el parche se aplica solo a un árbol que lleve esos módulos.

## 3. Lo que está preparado y **no** se ha ejecutado

Los módulos de `W5-IP` **no existen en `main`**: los nueve ficheros de `src/ip/2026/` son esqueletos de
`scripts/wire_wave2.py` sin código efectivo (`check_repo.py` avisa de los 25 tickets sin módulo), y el
`auto/staging` que el triaje cita vive en `dev-machine` (`e537d545`), no en una rama de `origin`. Por
eso los cambios de módulo se entregan como parches y no como ficheros de `src/`: un
`test_*.catala_en.md` que use un módulo inexistente rompe el target `ip_2026` de `clerk.toml`, y un
módulo de prueba sería un módulo huérfano (AGENTS §1.5). Lo que sigue **sin ejecutarse**:

- Los recongelados de contrato de `W5-IP-03`, `W5-IP-06` y `W5-IP-08`
  (`docs/reports/cambios_aplicables_w5ip_20261219.md` §3) y la enmienda de `W5-IP-14` (§4): dependen del
  Planner y no se pueden probar sin escribir el fragmento.
- **El doble cómputo de la presunción sí se ha ejecutado** en copia aislada (§2.6): parches
  `patches/w5ip-2026-12-19/01-…` y `02-…`, con 68/68 en cuatro backends. Ejecutado no es ratificado:
  A-7 sigue abierta (ADR 063 §2) y los dos tickets siguen bloqueados para `auditado`.
- Las tres `catala-metadata` propuestas (W5-IP-03, W5-IP-06, W5-IP-08) **sí** se han pasado por
  `catala typecheck --language en` con Catala 1.3.2 del `flake.nix`, y las tres compilan. No se han
  escrito en el fragmento: recongelar es del Planner y `check_repo.py` comprueba la huella.

## 4. Lo que queda bloqueado

- **`W5-IP-07` (ruta crítica).** A-9 no se cierra con el texto: ni el art. 25.3 (línea 486) ni ninguna
  otra línea de la LIP fijan la magnitud sobre la que se mide «la parte proporcional de las deudas», y
  la AEAT no tiene criterio fijado en `sources/` (el modelo 714 no es norma consolidada, ADR 055 §2).
  El ADR 063 §3 deja las tres lecturas con su coste de contrato y **no recomienda**. Con `W5-IP-07`
  bloqueado siguen bloqueados `W5-IP-16` a `W5-IP-20` y `W5-IP-22` a `W5-IP-25`, porque
  `IpTaxableEvent` e `ItsgfNetTaxableBase` consumen su `net_wealth`.
- **`W5-IP-01` y `W5-IP-21`** hasta ratificar A-7 (ADR 063 §2). Las notas del fragmento ya no permiten
  la suma, pero el contrato publica el importe y la lectura canónica no está ratificada.
- **`W5-IP-03`, `W5-IP-04`, `W5-IP-06`, `W5-IP-08`, `W5-IP-14`.** Los cuatro primeros necesitan
  recongelado del Planner (con o sin ADR: `W5-IP-03` y `W5-IP-06`/`W5-IP-08` no requieren ADR, el texto
  es inequívoco; `W5-IP-04` sí, por el divisor). `W5-IP-14` no necesita recongelado: necesita que el
  Planner escriba la regla y que el Oracle reponga los casos.
- **Nada del fragmento puede pasar a `validado_aeat`** mientras A-10 (capa territorial del IP) siga
  abierta, tal como dice el ADR 055 §6. Esta rama no cambia eso y no lo promete.

## 5. Navarra: qué tickets están realmente desbloqueables

No entra en los ocho bloqueos, pero se ha revisado `docs/wave2_backlog/navarra.json` (45 tickets,
`W2-NA-01` a `W2-NA-45`, ninguno con módulo en `src/`) y `docs/ADR/ADR_2C_navarra_bizkaia.md` (30 dudas,
19 de severidad alta, las 30 con `needs_adr: true`). Las dudas no se enlazan por ticket sino por
artículo, así que el reparto se ha hecho por intersección de `articles`. Resultado, con las dos clases de
bloqueo que el usuario pidió distinguir:

**Desbloqueables ya, como raíz (23 tickets).** No tienen ninguna duda asociada ni dependencia previa:
`W2-NA-01`, `W2-NA-02`, `W2-NA-07`, `W2-NA-09`, `W2-NA-10`, `W2-NA-11`, `W2-NA-14`, `W2-NA-16`,
`W2-NA-18`, `W2-NA-19`, `W2-NA-22`, `W2-NA-23`, `W2-NA-30`, `W2-NA-31`, `W2-NA-32`, `W2-NA-33`,
`W2-NA-34`, `W2-NA-40`, `W2-NA-41`, `W2-NA-42`, `W2-NA-43`, `W2-NA-44` y `W2-NA-45`.

**Desbloqueables en cadena, cuando su productor esté entregado (6 tickets).** Tampoco tienen dudas
propias, pero su `depends_on`/`consumes` apunta a un ticket de la lista anterior: `W2-NA-06` ←
`W2-NA-07`; `W2-NA-08` ← `W2-NA-06`; `W2-NA-12` ← `W2-NA-11`; `W2-NA-15` ← `W2-NA-14`; `W2-NA-17` ←
`W2-NA-18`; `W2-NA-20` ← `W2-NA-17`.

**Bloqueados por una duda propia (8 tickets).** Cuatro por una duda de severidad **alta**: `W2-NA-03`
(D-2, remisión al art. 28 de la Ley Foral 26/2016), `W2-NA-24` (D-9, régimen de desplazados y remisión
al IRNR), `W2-NA-27` (D-12, si el 20 % del art. 62.2 sustituye o suma al 15 %) y `W2-NA-35` (D-19,
porcentaje de la DT decimoquinta con el art. 62.1 derogado). Y cuatro por una duda de severidad
media o baja que también lleva `needs_adr`: `W2-NA-04` (D-3, «paraíso fiscal» y los cuatro periodos),
`W2-NA-13` (D-5, titularidad del art. 23 y remisión al art. 7.º de la Ley Foral 13/1992), `W2-NA-29`
(D-14, si el límite de 600 euros es por sujeto pasivo o por declaración) y `W2-NA-36` (D-15, qué IPREM
se toma).

**Bloqueados por arrastre de un productor bloqueado (8 tickets).** `W2-NA-21` ← `W2-NA-04`;
`W2-NA-05` ← `W2-NA-21`; `W2-NA-25` ← `W2-NA-05`; `W2-NA-26` ← `W2-NA-25`; `W2-NA-28` ← `W2-NA-26`;
`W2-NA-37` ← `W2-NA-27`, `-29`, `-35` y `-36`; `W2-NA-38` ← `W2-NA-37`; `W2-NA-39` ← `W2-NA-25`.

**Lectura práctica.** La cadena de la cuota (05 → 25 → 26 → 37 → 38) está tapada por arriba: `W2-NA-37`
consume cuatro tickets con duda y `W2-NA-05` arrastra el bloqueo de `W2-NA-04`. Lo que sí se puede
sembrar sin tocar el ADR 2C son las 23 raíces y, detrás, las seis de la cadena corta, que son las que
desbloquean `W2-NA-36` y la mitad baja de `W2-NA-37`. Cinco de las dudas que bloquean (D-3, D-5, D-14,
D-15 y D-19) son de modelo o de fuente ausente, no de interpretación: se cierran fijando la norma o
declarando el hecho del llamador, sin ADR nuevo.

## 6. Límites de esta revisión

- **No se ha tocado `auto/staging` ni ninguna otra rama.** Todo el trabajo está en
  `fix/qfix19-patrimonio`; los cambios de terceros de las ramas leídas se preservan.
- **No se ha sembrado ninguna cola** (`run_wave2_queue.py` no se ha ejecutado) ni se ha reencolado
  ninguna tarea: los reintentos siguen pendientes de quien los lanza.
- **No se ha modificado ningún texto legal** ni ninguna entrada de `sources/MANIFEST.json`.
- **No se ha dado nada por validado.** Los módulos de `W5-IP` siguen en `pendiente` en
  `docs/COVERAGE.md`; `W2-LR-14` sigue como estaba en la matriz y sus cierres de rol siguen siendo los
  antiguos: los tienen que rehacer el Coder y el Oracle con la spec ya correcta.
- **No se ha reescrito ningún cierre de rol** (`docs/ticket_reports/`): los de `W2-LR-14` describen la
  fórmula anterior y quedan obsoletos, que es justo el reintento que el triaje pide.
