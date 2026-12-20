# QNEXT19-IP — revisión de la base, W5-IP-03 y revalidación de A-7 contra `auto/staging`

Informe del agente de `fix/qnext19-ip`. **No es un ADR y no ratifica nada.** Recoge la verificación
del texto oficial del BOE por ejercicio, la revisión de la PR #117 y de la rama
`fix/qfix19-patrimonio`, el parche de `W5-IP-03` (la Zona Arqueológica y los cincuenta años) y la
reejecución de A-7 sobre el `auto/staging` actual de `dev-machine`. Las propuestas A-7 y A-9 se
dejan razonadas y **sin ratificar**.

- **Rama:** `fix/qnext19-ip`, solo local hasta el push final; base `origin/main` = `45d8f388`.
- **Base integrada en local:** `origin/fix/qfix19-patrimonio` = `b72d59e1` (4 commits, *fast-forward*
  desde `45d8f388`). Trae el ADR 063 propuesto, los parches de A-7, la revisión de la PR #117 y las
  18 `source_lines` corregidas; no se ha reescrito nada de esa rama.
- **Staging leído (solo lectura por SSH):** `dev-machine`, `~/actualizar-ramas/quod`, rama
  `auto/staging` = **`a696b155`** («Merge branch 'wave-2c/W5-IP-13/auditor-r2'»). El `e537d545` que
  citaba la rama base ya está atrás: `git diff e537d545 a696b155 -- src/ip/2026/ip_taxable_event.catala_en.md
  src/ip/2026/itsgf_taxable_event.catala_en.md src/ip/tests/` sale vacío, así que los ficheros de A-7
  y de W5-IP-03 son los mismos, pero el SHA que se cita aquí es el vigente.

## 1. Revisión de la PR #117 (triaje de escalados, `docs/triage-w5ip-w2lr-20261219`)

Estado leído con `gh`: **abierta**, base `main`, `MERGEABLE`, 1 fichero (`docs/reports/
triage_w5ip_w2lr_20261219.md`), +46 líneas, sin revisión sustantiva (la única reseña es de
`copilot-pull-request-reviewer` y dice que no pudo revisar por cuota). No la he fusionado ni la he
revisado formalmente en GitHub: lo que sigue es la comprobación de sus citas contra el texto fijado.

| # | Bloqueo | Mi veredicto | Comprobación |
| :--- | :--- | :--- | :--- |
| 1 | `W5-IP-01` presunción del art. 3, párr. 2 | **Confirmado** | LIP `:118`: «Se presumirá que **forman parte del patrimonio** los bienes y derechos…»; no ordena sumar un importe. El módulo de `staging` suma (`taxable_net_wealth = net_wealth + presumed_assets_value`) y lo mismo `itsgf_taxable_event`. Medido: 20 escenarios ( §4.5) |
| 2 | `W5-IP-03` supuestos del art. 4.1 fundidos | **Confirmado**, y con dos defectos y no uno | LIP `:126-130`: los párrafos tercero y cuarto tienen condiciones distintas; la metadata congelada comparte un booleano para el supuesto y otro para la protección ( §3) |
| 3 | `W5-IP-04` vía familiar del art. 4.8 y divisor ≤ 0 | **Confirmado en las dos partes** | LIP `:202` es disyuntiva («al menos en una de las personas del grupo»); LIP `:198` no prevé una totalidad ≤ 0 |
| 4 | `W5-IP-06` deuda del vendedor del art. 8.Dos | **Confirmado**; la cita del art. 8.2 es `:336` y la del art. 7 párr. 4, `:326` | LIP `:336`: «…constituyendo dichas cantidades deudas del vendedor…»; la `:338` que citaba el fragmento es ya «### CAPÍTULO IV» |
| 5 | `W5-IP-07` el divisor de A-9 (art. 25.3) | **Confirmado que es una duda abierta**, no un error del Coder | LIP `:486`: «…será deducible, en su caso, la parte proporcional de las deudas», sin decir respecto de qué |
| 6 | `W5-IP-08` valor contable del inmueble afecto | **Confirmado** | LIP `:372` y `:374`: el párrafo segundo remite al art. 10 para los inmuebles afectos; la sustitución exige el valor contable que resta |
| 7 | `W5-IP-14` rama del art. 22 | **Confirmado**: el `$0.00` del afecto es convención, no texto | LIP `:466`: «sin perjuicio de lo previsto en el artículo 11» |
| 8 | `W2-LR-14` base de la letra a) y rama del Coder | **Confirmado en lo esencial por mi cuenta**: el módulo de `main` afirma reproducir la huella `1fca360c…` y la congelada en `docs/wave2_backlog/la_rioja.json` es `0b3a744f…` | Lo demás (sub-scope de la letra a) y el 442,35 € frente a 452,00 €) lo fija la rama base con `clerk test --backend ocaml\|python\|c` = 107/107 |

Lo que la PR #117 **no** dice y conviene leer con la rama base delante: sus ocho filas son un
triaje, no ocho correcciones. Tres de ellas (1, 2 y 8) ya tienen parche o medida en
`fix/qfix19-patrimonio` y en esta rama; las demás siguen bloqueadas por decisión (A-9, A-7) o por
recongelado del Planner (3, 4, 6, 7). Y la advertencia de su §1 sobre
`wire_wave2.py --register-existing --check` escribiendo `clerk.toml` está corregida en la rama
base (`7b402bee`, con dos tests nuevos).

## 2. Revisión de `fix/qfix19-patrimonio` (rama base integrada)

Cuatro commits, `45d8f388..b72d59e1`. Lo que he comprobado:

- **`a89cd934` (W2-LR-14).** El defecto es real y está en `main`: el módulo declara
  `state_home_investment_deduction_base` en el scope de rehabilitación y minora ahí los 9.040 €,
  contra la metadata congelada (`0b3a744f…`) y contra ADR 009 §7. La rama reescribe módulo y dos
  ficheros de pruebas y declara 107/107 en tres backends. **No lo he reejecutado** (está fuera del
  alcance IP/ITSGF de esta tarea y su verificación es de la rama que lo hizo); lo que sí he
  comprobado es que `python3 scripts/check_repo.py` sigue en verde con ese cambio dentro.
- **`7b402bee` (guarda de `wire_wave2.py`).** Cambio de 14 líneas más 21 de tests. No lo he
  reejecutado; su test es unitario y no toca el modelo.
- **`0d521dda` y `b72d59e1` (documentación y parches de A-7).** Los he usado como base: las 18
  `source_lines` que traen son las que he verificado contra el fichero fijado (§1), y los dos
  parches de la presunción son los que he reejecutado contra `a696b155` (§4). Sus SHA-256 coinciden
  con los que declara su README (`a5dd10e1…` y `d785ff8b…`).

Nada de esa rama se ha modificado aquí, y el ADR 063 que trae sigue **Propuesto**: esta rama no lo
ratifica ni lo duplica ( §6).

## 3. W5-IP-03: el rechazo del Auditor y el parche

El rechazo está en `wave-2c/W5-IP-03/auditor` = `229be1e1`,
`docs/ticket_reports/W5-IP-03__auditor.json`: dos dudas de severidad `alta` con `needs_adr: true` y
una tercera de módulo huérfano. Las dos primeras son del texto:

1. `ip_exempt_assets.catala_en.md:215` exige los cincuenta años **también** dentro de la Zona
   Arqueológica. El párrafo tercero (LIP `:128`) no pide antigüedad: pide la protección del art. 20
   de la Ley 16/1985. Caso del Auditor: inmueble inscrito, en Zona Arqueológica, protegido por el
   planeamiento y con 30 años → el BOE lo exime y el módulo devolvía `$0.00`.
2. La misma línea usa la protección del planeamiento como bastante **en un Sitio o Conjunto
   Histórico**, donde el párrafo cuarto (LIP `:130`) exige el Catálogo del art. 86 «como objeto de
   protección integral». Caso: 60 años, en el planeamiento y no en el Catálogo → el módulo eximía
   entero y el BOE no.

La tercera (módulo huérfano en `clerk.toml`) **está resuelta en `a696b155`**: el target `ip_2026`
declara `Ip_exempt_assets` desde `e537d545`. No hay cableado que rehacer aquí.

El parche está en [`patches/qnext19-ip/`](../../patches/qnext19-ip/README.md): aplica la
`catala-metadata` recongelable que ya proponía `docs/reports/cambios_aplicables_w5ip_20261219.md`
§3.1 (huella `61c4de3a…`, con la salvedad del salto de línea final que el README detalla), separa
los dos supuestos y migra las pruebas. **Ejecutado en copia aislada: 55/55 antes y 62/62 después en
`interpret`, `ocaml`, `python` y `c`**, con cinco casos nuevos del Coder y dos del Oracle; dos
mutaciones sobre copias desechables tumban exactamente los casos que fijan cada defecto. El detalle,
los SHA-256 de los parches y el delta del contrato (`-2` entradas, `+4` entradas, 25 `input`) están
en el README de los parches y no se repiten aquí.

## 4. Revalidación de A-7 (IP/ITSGF) contra `auto/staging` `a696b155`

Lo que se revalida es la presunción de continuidad del art. 3, párr. 2 de la LIP (`:118`) y su
gemela del art. 3.Tres, párr. 2 de la Ley 38/2022, con los dos parches de
`patches/w5ip-2026-12-19/`.

### 4.1 Hallazgo: en `staging` las pruebas están verdes porque esperan la suma

Con el módulo de `staging` (`taxable_net_wealth = net_wealth + presumed_assets_value`) y **sus**
pruebas, la tanda pasa **60/60** en `interpret`. Es decir: el verde de `staging` no dice nada sobre
el art. 3, porque las expectativas del propio fichero codifican el doble cómputo. La comprobación
tiene sentido solo con las pruebas de la serie, que recalculan las expectativas desde el texto.

### 4.2 Medición

| Momento | `interpret` | `ocaml` | `python` | `c` |
| :--- | :--- | :--- | :--- | :--- |
| Módulos de `a696b155` + pruebas de la serie (parche 02) | 48 / 68 (**20 fallos**) | — | — | — |
| Módulos con el parche 01 + pruebas de la serie | **68 / 68** | **68 / 68** | **68 / 68** | **68 / 68** |

Los 20 escenarios que fallan son exactamente los que lista
`patches/w5ip-2026-12-19/README.md` §4.1, con los mismos nombres y los mismos importes; lo he
comprobado uno a uno con la salida de `clerk test` (los tres del Coder de `test_ip_taxable_event`,
los cuatro del Coder de `test_itsgf_taxable_event` y los trece del Oracle). Conclusión: **la medida de
la rama base se reproduce íntegra sobre el `staging` actual**; el avance de `staging` (`a696b155`)
no ha tocado esos ficheros.

### 4.3 Lo que esto no cambia

A-7 sigue **abierta**: los parches no deciden el uso que el Integrador haga de
`presumed_assets_value`, solo dejan de sumarlo a la base. `W5-IP-01` y `W5-IP-21` siguen bloqueados
para `auditado` hasta que se ratifique ( §6).

## 5. Textos oficiales del BOE por ejercicio: enlaces y pasajes

Comprobado contra el BOE consolidado (fuentes oficiales), además de contra las copias fijadas en
`sources/`, que coinciden literalmente.

### 5.1 Ley 19/1991 del Impuesto sobre el Patrimonio

- Enlace: <https://www.boe.es/buscar/act.php?id=BOE-A-1991-14392> (BOE núm. 136, de 07/06/1991;
  «Última actualización publicada el 28/12/2023»).
- Pasaje (art. 4, párrafos segundo a cuarto): «No obstante, en el supuesto de Zonas Arqueológicas y
  Sitios o Conjuntos Históricos, la exención no alcanzará a cualesquiera clase de bienes inmuebles
  ubicados dentro del perímetro de delimitación, sino, exclusivamente, a los que reúnan las
  siguientes condiciones: En Zonas Arqueológicas, los incluidos como objeto de especial protección
  en el instrumento de planeamiento urbanístico a que se refiere el artículo 20 de la Ley 16/1985,
  de 25 de junio. En Sitios o Conjuntos Históricos los que cuenten con una antigüedad igual o
  superior a cincuenta años y estén incluidos en el Catálogo previsto en el artículo 86 del
  Reglamento de Planeamiento Urbanístico como objeto de protección integral en los términos
  previstos en el artículo 21 de la Ley 16/1985, de 25 de junio.»
- Pasaje (art. 3, párr. 2): «Se presumirá que forman parte del patrimonio los bienes y derechos que
  hubieran pertenecido al sujeto pasivo en el momento del anterior devengo, salvo prueba de
  transmisión o pérdida patrimonial.»
- **Por ejercicio.** El selector de redacción del BOE da el original de 07/06/1991 y la redacción
  vigente del 28/12/2023. He descargado las dos
  (`…&p=19910607&tn=1` y `…&p=20231228&tn=1`) y los párrafos segundo a cuarto del art. 4.1 son
  **idénticos carácter a carácter** en ambas; las notas de consolidación del art. 4 solo registran
  modificaciones de los apartados 5, 7, 8, 8.2 y 9, ninguna del apartado 1. Es decir: la regla que
  nos ocupa —los cincuenta años solo en Sitios o Conjuntos, y las Zonas Arqueológicas con la
  protección del planeamiento— no ha cambiado en ningún ejercicio desde 1991. El `MANIFEST` fija
  `tax_year: 2026`, `source_effective_date: 2023-12-29`, y `sources/` **no** guarda instantáneas por
  año de la LIP: la comprobación por ejercicio se ha hecho sobre las redacciones del BOE, no sobre
  ficheros adicionales.

### 5.2 Ley 38/2022 (ITSGF), art. 3

- Enlace: <https://www.boe.es/buscar/act.php?id=BOE-A-2022-22684> (BOE núm. 311, de 28/12/2022;
  «Última actualización publicada el 21/12/2024»).
- Pasaje (art. 3.Tres): «Constituirá el hecho imponible del impuesto la titularidad por el sujeto
  pasivo en el momento del devengo de un patrimonio neto superior a 3.000.000 de euros. Se presumirá
  que forman parte del patrimonio los bienes y derechos que hubieran pertenecido al sujeto pasivo en
  el momento del anterior devengo, salvo prueba de transmisión o pérdida patrimonial.»
- **Vigencia por ejercicio.** El art. 3.Veintiocho dice «Este impuesto será aplicable en los dos
  primeros ejercicios en los que se devengue a partir de la fecha de su entrada en vigor»; el BOE
  añade la nota «Se prorroga la aplicación del impuesto regulado en este artículo, en tanto no se
  produzca la revisión de la tributación patrimonial en el contexto de la reforma del sistema de
  financiación autonómica, de conformidad con la disposición adicional 5.2 del Real Decreto-ley
  8/2023, de 27 de diciembre». Para 2026 el impuesto está vigente por esa prórroga (duda A-11 del
  ADR 055, con el texto delante).

### 5.3 Ley 16/1985 del Patrimonio Histórico Español, art. 26.4

- Enlace: <https://www.boe.es/buscar/act.php?id=BOE-A-1985-12534>.
- Pasaje: «Los propietarios o poseedores de los bienes muebles que reúnan el valor y características
  que se señalen **reglamentariamente** quedan obligados a comunicar a la Administración competente
  la existencia de estos objetos, antes de proceder a su venta o transmisión a terceros.»
- **Consecuencia.** Confirma la decisión A-3 del ADR 055 §4: el art. 26.4 no fija la cuantía a la que
  remite el art. 4.3 de la LIP, así que el umbral sigue entrando como hecho ya calificado por el
  llamador. El reglamento que lo desarrolla no está en `sources/` y no lo he buscado fuera de las
  fuentes fijadas: inventar la cifra sería peor que dejarla abierta.

Las tres comprobaciones se han hecho sobre el texto del BOE descargado y sobre las copias fijadas
(`sources/ip_19_1991/2026/BOE-A-1991-14392.md`, `BOE-A-2022-22684.md`, `BOE-A-1985-12534.md`), y
los pasajes coinciden sin diferencias de redacción.

## 6. A-7 y A-9: propuestas razonadas, **sin ratificar**

El ADR 063 (`docs/ADR/063-cierre-a7-a9-y-divisor-art-4-8-2-c.md`, en la rama base) deja las
alternativas y sus consecuencias de contrato. Aquí no se reproduce —sería duplicar el ADR— sino que
se deja constancia de la posición de esta rama, **que no ratifica nada**.

### 6.1 A-7 — la presunción de continuidad no añade importe (coincide con el ADR 063 §2, sin ratificar)

**Lectura propuesta: A-7.a.** `taxable_net_wealth = net_wealth` en los dos dominios; la presunción se
publica como señal (`presumption_of_continuity`, `presumed_assets_value`) y no entra en la base.

Razonamiento:

1. El art. 3, párr. 2 afirma la **pertenencia** («forman parte del patrimonio»), no una adición. Los
   bienes que forman parte del patrimonio neto del párrafo primero ya están en `net_wealth`; sumarlos
   cuenta dos veces el mismo bien.
2. La presunción opera justo cuando la titularidad **no** ha cambiado (no hay prueba de transmisión
   o pérdida): el supuesto en el que el bien está en los dos inventarios. Es una regla de carga de la
   prueba dirigida a la Administración, no una magnitud del autoliquidado.
3. A-7.b (sumar solo lo que «no figura» en el patrimonio actual) obliga al llamador a reconstruir un
   inventario del ejercicio anterior que ningún módulo de la oleada guarda, y exige recongelar
   `W5-IP-01` y `W5-IP-21`.
4. Evidencia de ejecución: §4.2. Con A-7.a, 68/68 en cuatro backends; con la suma, 20 escenarios en
   rojo.

**Estado.** Sin ratificar. `W5-IP-01` y `W5-IP-21` siguen bloqueados para `auditado`; el parche no
declara la lectura canónica, solo evita el doble cómputo.

### 6.2 A-9 — el divisor de la proporción del art. 25.3 (propuesta distinta de la del contrato actual)

**Texto (art. 25.3 LIP, `:486`, añadido por la Ley 6/2000).** «En ningún caso serán objeto de
deducción las deudas contraídas para la adquisición de bienes o derechos exentos. Cuando la exención
sea parcial, será deducible, en su caso, la parte proporcional de las deudas.»

**Lo que he comprobado.** La primera frase es una prohibición absoluta sobre la deuda del bien
exento; la segunda habla de «la parte proporcional de las deudas» del bien **parcialmente** exento y
no dice respecto de qué se mide. El único caso de exención parcial de la LIP es la vivienda habitual
hasta 300.000 euros (art. 4.Nueve, `:212`).

**Lectura que propongo: A-9.ii, la proporción se mide sobre el bien financiado.** La deuda de un bien
parcialmente exento se deduce en la fracción **no exenta** de ese bien:

```text
deducible = deuda × (valor_del_bien − importe_exento) / valor_del_bien
```

Razonamiento:

1. Las dos frases hablan de las mismas deudas: la primera las excluye cuando el bien está exento del
   todo; la segunda, cuando lo está en parte, permite deducir «la parte proporcional». La
   proporcionalidad natural es la del propio bien financiado, no la del patrimonio entero.
2. La lectura del contrato actual (A-9.i, proporción sobre el total computado del patrimonio)
   **puede contradecir la primera frase**: con un patrimonio de 1.000.000 y 100.000 exentos, una
   deuda de 200.000 contraída para adquirir un bien **totalmente** exento se deduciría 20.000, que es
   justo lo que el «en ningún caso» prohíbe. Una lectura que permite vulnerar la prohibición absoluta
   no es sostenible.
3. A-9.iii (listas paralelas de deudas y valores) es la misma lectura con más contrato del necesario
   para el único supuesto parcial que la LIP regula.

**Coste.** A-9.ii exige recongelar `W5-IP-07` y añadir una entrada con el valor del bien financiado
(el contrato actual recibe el importe exento, no el valor del bien). A-9.i es la única que se calcula
hoy con el contrato congelado, y eso no la hace correcta, solo ejecutable.

**Lo que no puedo afirmar.** El modelo 714 no es norma consolidada y no está en `sources/` (ADR 055
§2); no hay criterio administrativo fijado en el árbol. Por eso esta propuesta **no se ratifica**
aquí: `W5-IP-07` sigue bloqueado y con él la ruta crítica `W5-IP-16` a `W5-IP-20` y `W5-IP-22` a
`W5-IP-25`.

## 7. Pruebas ejecutadas

Todo en copias aisladas fuera del repositorio, con los módulos de `a696b155` extraídos por
`git show`, un `clerk.toml` mínimo y `scripts/clerk_slot.sh` (una plaza, un proceso pesado a la vez).

| Tanda | Copia | Resultado |
| :--- | :--- | :--- |
| W5-IP-03 antes (módulo y pruebas de `staging`) | `ip_exempt_assets` | 55/55 `interpret` |
| W5-IP-03 después (parches 01 y 02) | idem | **62/62** en `interpret`, `ocaml`, `python` y `c` |
| W5-IP-03 mutación «50 años también en la zona» | copia desechable | 3 fallos (los 3 casos de la zona), 58 verdes |
| W5-IP-03 mutación «planeamiento vale en el sitio» | copia desechable | 1 fallo (`…_Sitio_Planeamiento_Sin_Catalogo_No_Exento`), 61 verdes |
| A-7 antes, pruebas de `staging` | `ip_taxable_event`, `itsgf_taxable_event` | 60/60 `interpret` (las pruebas esperan la suma) |
| A-7 antes, pruebas de la serie | idem | 48/68 `interpret` (20 fallos) |
| A-7 después (parche 01 + 02) | idem | **68/68** en `interpret`, `ocaml`, `python` y `c` |

`--backend all` no es utilizable en este equipo (compila `java` y falla en `_build/libcatala/java`);
los cuatro backends se ejecutaron por separado. No se ha lanzado ninguna tanda de fuzzing ni el
piloto completo.

En la rama, `python3 scripts/check_repo.py` en verde (no hay módulos nuevos ni `catala-metadata`
tocadas: los parches viven en `patches/`, no en `src/`).

## 8. Límites y pendientes

- **No se ha tocado `main`, `auto/staging`, la cola ni ninguna otra rama.** El único efecto externo
  es el push de esta rama a `origin`; no se ha abierto ni modificado ninguna PR y no se ha aprobado
  ningún ADR.
- **`auto/staging` se ha leído, nunca escrito:** SSH con `BatchMode=yes` y `StrictHostKeyChecking=yes`,
  solo `git show`/`git diff`/`git rev-parse` sobre `~/actualizar-ramas/quod`.
- **Nada está ratificado.** A-7 y A-9 quedan como propuestas razonadas; el ADR 063 sigue
  **Propuesto**; `W5-IP-01`, `W5-IP-03`, `W5-IP-04`, `W5-IP-06`, `W5-IP-07`, `W5-IP-08`, `W5-IP-14` y
  `W5-IP-21` siguen bloqueados para `auditado`, y ningún módulo del fragmento puede pasar a
  `validado_aeat` mientras A-10 (capa territorial del IP) siga abierta (ADR 055 §6).
- **Pendiente del Planner:** recongelar `W5-IP-03` con la `catala-metadata` del §3.1 (y decidir la
  huella con o sin salto de línea final, §3 del README de los parches); decidir A-7 y A-9; las 18
  `source_lines` ya están corregidas en la base integrada.
- **Pendiente del Oracle:** ratificar o rehacer los dos casos nuevos de
  `test_ip_exempt_assets_oracle.catala_en.md`; esta rama los entrega como propuesta y no como
  auditoría.
- **Pendiente del Auditor:** reevaluar `W5-IP-03` con el módulo parcheado; sus dos dudas de
  severidad alta tienen hoy un caso de prueba que las fija y un módulo que las cumple, pero el
  cierre es suyo.
- **Pendiente de la PR #117:** sigue abierta y sin revisión sustantiva. Este informe no la aprueba.
