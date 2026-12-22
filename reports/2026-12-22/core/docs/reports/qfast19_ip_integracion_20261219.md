# QFAST19-IP — base integrada, parches validados y decisiones A-7/A-9 preparadas

Informe de la rama `fix/qfast19-ip`. **No es un ADR y no ratifica nada.** Recoge lo que se ha integrado
de `origin/fix/qnext19-base` y de `origin/fix/qnext19-ip`, la reejecución de los dos juegos de parches
sobre el `auto/staging` vigente de `dev-machine`, la propuesta de recongelado de las siete
`source_lines` de `W5-IP-03` y el material de decisión de A-7 y A-9 con su cita literal y sus límites.

- **Rama:** `fix/qfast19-ip`, solo local hasta el push final. Base `origin/main` = `45d8f388`.
- **Base integrada:** `origin/fix/qnext19-base` = `58b70335` (*fast-forward* desde `45d8f388`, 5
  commits). Trae la guarda de `wire_wave2.py` y su detección de módulos huérfanos, el fuzz autonómico
  que respeta el contrato del llamador y el triaje de `W2-IB`/`W2-LR`. No se ha reescrito nada de esa
  rama.
- **Staging leído (solo lectura por SSH):** `dev-machine`, `~/actualizar-ramas/quod`, rama
  `auto/staging` = **`a696b155`** («Merge branch 'wave-2c/W5-IP-13/auditor-r2'»). Es la misma punta que
  citaba `fix/qnext19-ip`, así que las medidas son comparables y este informe usa ese SHA.
- **Nada ratificado.** El ADR 063 sigue **Propuesto**; A-7, A-9 y el recongelado de `W5-IP-03` quedan
  como propuesta. `W5-IP-01`, `W5-IP-03`, `W5-IP-04`, `W5-IP-06`, `W5-IP-07`, `W5-IP-08`, `W5-IP-14` y
  `W5-IP-21` siguen bloqueados para `auditado`.

## 1. Qué se ha integrado y qué no

| Origen (`fix/qnext19-ip`) | Contenido | Decisión en esta rama |
| :--- | :--- | :--- |
| `a89cd934` | `W2-LR-14`: módulo y dos ficheros de pruebas alineados con su `catala-metadata` congelada (ADR 009 §7) | **Integrado** como *cherry-pick* `51649aaa`. Verificado: 107/107 en `ocaml`, `python` y `c` |
| `7b402bee` | `wire_wave2.py --register-existing --check` deja de escribir `clerk.toml` | **No se integra: ya está en la base**, con más alcance (§2) |
| `0d521dda` | Informe de los ocho bloqueos de la PR #117 y de los cambios aplicables; ADR 056 | **Integrado en lo documental**; el ADR entra como 063 (§3) y **no** se reclama el 056 |
| `b72d59e1` | ADR 063, parches de la presunción de continuidad y sus informes | **Integrado** (§3), sin el cambio del fragmento congelado (§5) |
| `66378e3d` | Parche de `W5-IP-03` y revalidación de A-7 | **Integrado** (§4) |

El cambio de `docs/wave5_backlog/ip_itsgf.json` que traían `0d521dda` y `b72d59e1` **no se integra**:
el fragmento congelado lo reescribe el Planner y esta rama solo lo propone (§5). Por eso la
`catala_metadata_sha256` de `W5-IP-03` sigue siendo la de `2972dc92…` y `scripts/check_repo.py` está en
verde sin tocar ninguna huella.

## 2. El *wire* no se duplica

`fix/qnext19-base` ya trae la corrección del hallazgo de la PR #117 y con más superficie que la rama
de origen:

| | Base (`7d847816` + `e9cbe4ee`) | `fix/qnext19-ip` (`7b402bee`) |
| :--- | :--- | :--- |
| Firma | `register_existing(root, ccaa, *, check_only=False)` | `register_existing(root, ccaa, *, check=False)` |
| Con `--check` | No escribe y devuelve como error cada registro pendiente | Idéntico |
| Alcance | Además detecta módulos huérfanos (`all_registered_modules`, `unregistered_modules`) al avanzar el target | No lo trae |
| Pruebas | `test_check_registro_es_solo_lectura` y seis más de registro/orfandad | Dos de `--register-existing --check` |

La prueba de la base cubre el mismo contrato que las dos de la rama de origen —con algo pendiente
devuelve 1 y no toca el fichero; con todo registrado devuelve 0 sin escribirlo— y el conjunto pasa
**76/76** (`python3 -m unittest discover -s scripts/tests -p test_wire_wave2.py`). Integrar las dos
versiones habría duplicado la rama del CLI con dos nombres de parámetro para el mismo guardas, así que
se conserva la de la base, que es la más completa, y no se pierde cobertura.

## 3. ADR: se conserva el 063 y no se renumera ningún ADR ajeno

El ADR llega numerado como **063** desde `b72d59e1`. La comprobación, repetida aquí sobre las refs
publicadas:

- El máximo de `main` y de `auto/staging` es **055**.
- En las refs publicadas están tomados el **056** (`docs/ADR/056-linea-lg19-grafo-de-citas-y-remisiones.md`,
  ramas `feat/lg19-*` y `feat/inv19-*`), el **057** (imputación del precio aplazado), el **058**
  (guarda del consumidor), el **059** (dominio estrecho), **dos ficheros distintos con el 060**, el
  **061** (`pazos/cont-isd02-reverso`) y el **062** (`pazos/night-staging-20261216`).
- El 063 solo aparece en `fix/qfix19-patrimonio` y en `fix/qnext19-ip`, con el mismo contenido.

Esta rama **no** crea el `docs/ADR/056-…` que el primer commit de origen añadía y renombraba después:
el 056 no se reclama en ningún momento de su historia y ningún ADR de otra rama cambia de número. El
único fichero de ADR que entra es `docs/ADR/063-cierre-a7-a9-y-divisor-art-4-8-2-c.md`, con su estado
**Propuesto** intacto.

### 3.1 Erratas de cita detectadas en los documentos importados (no se corrigen aquí)

Las dejo anotadas en vez de reescribir documentos de otra rama; las tres son de cita, no de criterio:

| Documento | Dice | El texto fijado dice |
| :--- | :--- | :--- |
| `docs/ADR/063` §2 | umbral `$3,000,000.00` en «art. 3.Uno, línea 284» | La frase «un patrimonio neto superior a 3.000.000 de euros» está en `sources/ip_19_1991/2026/BOE-A-2022-22684.md:294` (art. 3.**Tres**, hecho imponible). La `:284` es el art. 3.Uno, naturaleza y objeto |
| `patches/w5ip-2026-12-19/README.md` §2 | «art. 3.Uno y 3.Tres […] líneas 288 y 296» | La `:288` es «Dos. Ámbito territorial»; las correctas son `:284` (Uno) y `:294` (Tres), con la presunción en `:296` |
| `docs/ADR/063` §3 | «el único caso de exención parcial de la LIP es la vivienda habitual» | Hay dos: la vivienda habitual con tope (`:212`) **y** las participaciones del art. 4.8.Dos, cuya exención «sólo alcanzará […] en la parte que corresponda a la proporción» (`:204`). Importa para A-9 (§6.2) |

## 4. Validación en copia staging (`a696b155`)

**Cómo se compuso la copia.** Fuera del repositorio, en `/tmp`, con `git archive a696b155 src/core
src/ip` extraído por SSH de solo lectura (`BatchMode=yes`, `StrictHostKeyChecking=yes`), un
`clerk.toml` mínimo (dos targets: `core` con `Fiscal_types` y `Fiscal_math`, e `ip_2026` con los 19
módulos que declara el staging) y `scripts/clerk_slot.sh` con una plaza. Catala 1.3.2 del `flake.nix`,
un backend por ejecución y un solo proceso pesado a la vez. `--backend all` no se usa: compila `java` y
falla en `_build/libcatala/java`, que es un problema de este equipo.

**Los parches son los del repositorio**: SHA-256 comprobados contra su README antes de aplicarlos
(`29c439c0…` y `e703db88…` para `W5-IP-03`; `a5dd10e1…` y `d785ff8b…` para la presunción).

### 4.1 `W5-IP-03` — separar Zona Arqueológica de Sitio o Conjunto Histórico

| Momento | `interpret` | `ocaml` | `python` | `c` |
| :--- | ---: | ---: | ---: | ---: |
| Antes (módulo y pruebas de `a696b155`) | **55 / 55** | — | — | — |
| Después (parches 01 y 02) | **62 / 62** | **62 / 62** | **62 / 62** | **62 / 62** |

Los 55 casos de staging siguen todos; no se ha borrado ni relajado ninguno.

**Que las pruebas discriminan** (dos mutaciones sobre copias desechables, `interpret`):

| Mutación | Resultado |
| :--- | :--- |
| Volver a exigir los 50 años en la Zona Arqueológica (`… and site_asset_age_years >= 50`) | **3 fallos / 59 verdes**: `Test_Art4_1_Zona_Arqueologica_Protegida_10_Anios`, `Test_Art4_1_Zona_Arqueologica_Protegida_Sin_Antiguedad`, `Test_Ip_Exempt_Art_4_1_Archaeological_Zone_Ten_Years_Exempt` |
| Aceptar el planeamiento como protección del Sitio (`protected_integral… or protected_as_special…`) | **1 fallo / 61 verdes**: `Test_Art4_1_Sitio_Planeamiento_Sin_Catalogo_No_Exento` |

Cada mutación reproduce exactamente el defecto que rechazó el Auditor y solo tumba los casos que lo
fijan.

### 4.2 A-7 — la presunción de continuidad no se suma (IP e ITSGF)

| Momento | `interpret` | `ocaml` | `python` | `c` |
| :--- | ---: | ---: | ---: | ---: |
| Módulo y pruebas de `a696b155` | **60 / 60** | — | — | — |
| Módulo de staging + pruebas de la serie (parche 02) | **48 / 68** (20 fallos) | — | — | — |
| Módulo con el parche 01 + pruebas de la serie | **68 / 68** | **68 / 68** | **68 / 68** | **68 / 68** |

Los 20 escenarios que fallan son, uno a uno y con los mismos nombres, los que lista
`patches/w5ip-2026-12-19/README.md` §4.1: tres del Coder de `test_ip_taxable_event`, cuatro del Coder
de `test_itsgf_taxable_event` y trece del Oracle de los dos módulos. El hallazgo del §4.1 del informe
de origen se sostiene sobre el staging actual: **el verde de `staging` con sus propias pruebas no dice
nada del art. 3**, porque esas expectativas codifican la suma.

## 5. Recongelado propuesto de las siete `source_lines` de `W5-IP-03`

`W5-IP-03` (`Ip_exempt_assets`) declara **siete** `source_lines` —las de los apartados Uno a Siete del
art. 4, que es justo el artículo del recongelado—, y las siete citas congeladas no apuntan al texto
fijado: la `sources/ip_19_1991/2026/BOE-A-1991-14392.md` de este repositorio (SHA-256
`b5eace46e20d67279bcf7dcf919e8d2e7a6871d8027706769608787454df5f15`, 818 líneas, `MANIFEST` commit
`979d7f19896992b8cdc3244b906dec39297ad2f0`) no ha cambiado desde que se congeló la spec, así que el
desfase es de la cita, no del texto.

`W5-IP-10` tiene otras siete (arts. 15 y 16) y no forma parte de esta propuesta; sí conviene anotar
que su `no_cotizados_art_16_1` (`:412-418`) incluye la primera línea del 16.2, que es la `:418`: el
rango correcto termina en `:416`.

**Propuesta: sustituir las siete entradas `tickets[W5-IP-03].source_lines` por estas.** Cada rango se
ha comprobado contra el fichero: la primera y la última línea son las del apartado, y la siguiente es
un blanco o el apartado siguiente.

| Clave | Ahora | Propuesta | Primera línea / última línea |
| :--- | :--- | :--- | :--- |
| `patrimonio_historico_espanol_art_4_1` | `:122-132` | **`:122-130`** | «Estarán exentos de este Impuesto:» / «En Sitios o Conjuntos Históricos los que cuenten con una antigüedad igual o superior a cincuenta años…» |
| `patrimonio_historico_ccaa_art_4_2` | `:134-134` | **`:132-132`** | «Dos. Los bienes integrantes del Patrimonio Histórico de las Comunidades Autónomas…» |
| `objetos_de_arte_art_4_3` | `:136-148` | **`:134-140`** | «Tres. Los objetos de arte y antigüedades cuyo valor sea inferior…» / «b) La obra propia de los artistas mientras permanezca en el patrimonio del autor.» |
| `ajuar_domestico_art_4_4` | `:150-150` | **`:142-142`** | «Cuatro. El ajuar doméstico…» |
| `prevision_social_art_4_5` | `:152-168` | **`:144-156`** | «Cinco. Los derechos de contenido económico en los siguientes instrumentos:» / «f) Los derechos de contenido económico derivados de las aportaciones a productos paneuropeos de pensiones individuales…» |
| `propiedad_intelectual_e_industrial_art_4_6` | `:170-170` | **`:158-158`** | «Seis. Los derechos derivados de la propiedad intelectual o industrial…» |
| `valores_no_residentes_art_4_7` | `:172-172` | **`:160-160`** | «Siete. Los valores cuyos rendimientos estén exentos…» |

Bloque listo para pegar en el fragmento:

```json
"source_lines": {
  "patrimonio_historico_espanol_art_4_1": "sources/ip_19_1991/2026/BOE-A-1991-14392.md:122-130",
  "patrimonio_historico_ccaa_art_4_2": "sources/ip_19_1991/2026/BOE-A-1991-14392.md:132-132",
  "objetos_de_arte_art_4_3": "sources/ip_19_1991/2026/BOE-A-1991-14392.md:134-140",
  "ajuar_domestico_art_4_4": "sources/ip_19_1991/2026/BOE-A-1991-14392.md:142-142",
  "prevision_social_art_4_5": "sources/ip_19_1991/2026/BOE-A-1991-14392.md:144-156",
  "propiedad_intelectual_e_industrial_art_4_6": "sources/ip_19_1991/2026/BOE-A-1991-14392.md:158-158",
  "valores_no_residentes_art_4_7": "sources/ip_19_1991/2026/BOE-A-1991-14392.md:160-160"
}
```

**El mismo defecto afecta a once citas más de otros tickets del fragmento.** No forman parte de este
recongelado, pero vienen del mismo desfase y conviene que el Planner las corrija en la misma pasada:

| Ticket | Clave | Ahora | Propuesta |
| :--- | :--- | :--- | :--- |
| `W5-IP-02` | `sujeto_pasivo_art_5_1` | `:246-262` | `:246-256` |
| `W5-IP-02` | `residencia_art_5_2` | `:264-264` | `:258-258` |
| `W5-IP-02` | `representantes_art_5_3` | `:266-266` | `:260-260` |
| `W5-IP-04` | `bienes_afectos_art_4_8_1` | `:174-180` | `:162-166` |
| `W5-IP-04` | `participaciones_art_4_8_2` | `:182-216` | `:168-204` |
| `W5-IP-04` | `desarrollo_reglamentario_art_4_8_3` | `:218-222` | `:206-210` |
| `W5-IP-05` | `vivienda_habitual_art_4_9` | `:224-226` | `:212-212` |
| `W5-IP-06` | `precio_aplazado_art_8_1` | `:330-336` | `:330-334` |
| `W5-IP-06` | `reserva_de_dominio_art_8_2` | `:338-338` | `:336-336` |
| `W5-IP-22` | `base_imponible_3_8` | `:312-316` | `:312-318` |
| `W5-IP-24` | `limite_3_12` | `:335-340` | `:335-341` |

Las ocho citas de la LIP se han comprobado contra `BOE-A-1991-14392.md`; las tres del ITSGF, contra
`sources/ip_19_1991/2026/BOE-A-2022-22684.md` (SHA-256 `c490cf14…`, 940 líneas), donde `:318` es el
3.Ocho.3 (reglas del capítulo IV de la LIP) y `:341` el 3.Doce.2 (unidad familiar).

### 5.1 Paquete completo del recongelado de `W5-IP-03` (para el Planner)

El recongelado no es solo de citas: el contrato del art. 4.1 está fundido y el parche validado en §4.1
lo separa. Lo que cambia, y lo que queda igual:

- **`catala_metadata`**: el texto del §3.1 de `docs/reports/cambios_aplicables_w5ip_20261219.md`.
  Comprobado: 4.395 caracteres, **25 `input`** (entran `within_archaeological_zone`,
  `within_historic_site`, `protected_as_special_object_in_urban_planning` y
  `protected_integral_in_historic_site_catalogue`; salen
  `within_archaeological_zone_or_historic_site` y `protected_by_urban_planning_or_catalogue`), 3
  `internal` y 1 `output`. `catala typecheck --language en` en verde con Catala 1.3.2.
- **`catala_metadata_sha256`**: hay que elegir **una** de las dos huellas, según el salto de línea
  final que se deje dentro del texto:
  - texto sin el salto final: `61c4de3a549601fcffdbf12a33433ef69c77e5e8286e4aaaacdb22cef6a83bb8`;
  - texto con el salto final: `f8e7f8442e90abfbd6fec2f7048010bef579e8d68d7e84221534c26516417f05`.

  La congelada hoy (`2972dc92ce53a0ba2a8219888fe9d53aac4a5d191b36097c92f027ff15212e04`) incluye el
  salto final, así que la opción menos sorprendente es la segunda. `scripts/check_repo.py`
  (`frozen_sha_problem`) hashea la cadena exacta: declarar `61c4de3a…` con el salto dentro rompe la
  puerta.
- **`consumes`**: salen las dos entradas fundidas y entran las cuatro nuevas, con la misma forma
  (`scope`, `name`, `type`, `from: null`, `status: "pending"`, `note` con el párrafo del que sale cada
  hecho).
- **`notes`**: la nota del art. 4.1 ya describe la separación; conviene añadir que la Zona
  Arqueológica no exige antigüedad.
- **`produces`**: no cambia. **`edge_classes`**: sigue vacío con `edge_classes_strict: true`.
  **`boundary_thresholds`**: siguen `["50 años", "3 años"]`; lo que cambia es a qué supuesto se ata el
  de 50.

## 6. Decisiones A-7 y A-9 preparadas (sin ratificar)

Fuentes fijadas y oficiales usadas en este apartado:

| Norma | Fichero fijado | SHA-256 | BOE consolidado |
| :--- | :--- | :--- | :--- |
| Ley 19/1991 (LIP) | `sources/ip_19_1991/2026/BOE-A-1991-14392.md` | `b5eace46…` | <https://www.boe.es/buscar/act.php?id=BOE-A-1991-14392> |
| Ley 38/2022 (ITSGF) | `sources/ip_19_1991/2026/BOE-A-2022-22684.md` | `c490cf14…` | <https://www.boe.es/buscar/act.php?id=BOE-A-2022-22684> |
| Ley 16/1985 (PHE) | `sources/ip_19_1991/2026/BOE-A-1985-12534.md` | `8776b47a…` | <https://www.boe.es/buscar/act.php?id=BOE-A-1985-12534> |

### 6.1 A-7 · la presunción de continuidad no añade importe

**Texto.** LIP art. 3, párr. 2 (`:118`): «Se presumirá que forman parte del patrimonio los bienes y
derechos que hubieran pertenecido al sujeto pasivo en el momento del anterior devengo, salvo prueba de
transmisión o pérdida patrimonial.» Ley 38/2022, art. 3.Tres, párr. 2 (`:296`): la misma frase,
literalmente igual. Contraste que fija la magnitud: LIP art. 1.2 (`:102`) define el patrimonio neto como
«el conjunto de bienes y derechos de contenido económico de que sea titular» en el devengo, y el
ITSGF compara ese patrimonio con el umbral de «3.000.000 de euros» en su art. 3.Tres (`:294`).

**Lo que se decide.** Si `presumed_assets_value` entra en `taxable_net_wealth`.

| Alternativa | Efecto | Contrato |
| :--- | :--- | :--- |
| **A-7.a** *(recomendada)* | La presunción se publica como señal y no entra en la base: `taxable_net_wealth = net_wealth` en los dos dominios | **Sin recongelado** |
| **A-7.b** | Entra solo lo que «no figura» en el patrimonio actual, valorado al devengo | Recongelado de `W5-IP-01` y `W5-IP-21`; el llamador debe reconstruir dos inventarios que ningún módulo guarda |

**Evidencia de ejecución (§4.2).** Con la suma, 20 escenarios en rojo sobre el staging actual; sin
ella, 68/68 en `interpret`, `ocaml`, `python` y `c`. El caso que discrimina es
`Test_Art3_Presuncion_Sin_Prueba`: `net_wealth = $100,000.00` y `prior_accrual_assets_value =
$40,000.00` devuelven `$140,000.00` con la suma y `$100,000.00` con el texto.

**Razonamiento.** La presunción afirma la **pertenencia** («forman parte del patrimonio»), no una
adición, y opera justo cuando la titularidad no ha cambiado —el supuesto en que el bien está en los dos
inventarios—. Sumarlo computa dos veces el mismo bien y, en el ITSGF, mueve la sujeción, porque el
umbral se mide sobre esa magnitud.

**Límites.** No hay criterio administrativo fijado en `sources/` y el modelo 714 no es norma
consolidada (ADR 055 §2). A-7 no se ratifica aquí: el parche no decide el uso que el Integrador haga de
`presumed_assets_value`, solo deja de sumarlo.

### 6.2 A-9 · el divisor de la proporción del art. 25.3

**Texto.** art. 25.3 LIP (`:486`, añadido por la Ley 6/2000): «En ningún caso serán objeto de deducción
las deudas contraídas para la adquisición de bienes o derechos exentos. Cuando la exención sea parcial,
será deducible, en su caso, la parte proporcional de las deudas.»

**Los dos supuestos de exención parcial de la LIP** (la precisión que falta en el ADR 063 §3):

1. **Vivienda habitual con tope** — art. 4.Nueve (`:212`): «hasta un importe máximo de 300.000 euros».
   Con un valor superior, la exención es parcial en la parte que excede.
2. **Participaciones en entidades** — art. 4.8.Dos, párrafo final (`:204`): «La exención sólo alcanzará
   al valor de las participaciones […] en la parte que corresponda a la proporción existente entre los
   activos necesarios para el ejercicio de la actividad empresarial o profesional, **minorados en el
   importe de las deudas derivadas de la misma**, y el valor del patrimonio neto de la entidad».

El segundo caso ya resta las deudas dentro de su propia proporción, de modo que el trabajo que le queda
a la segunda frase del art. 25.3 es el del primer caso: la vivienda habitual exenta en parte. Eso
refuerza que la proporción se mida **bien a bien** y no sobre el total del patrimonio.

| Alternativa | Divisor | Consecuencia |
| :--- | :--- | :--- |
| A-9.i *(lo que ejecuta hoy el contrato)* | El total computado del patrimonio (`total_asset_value`) | Una deuda contraída para un bien **totalmente** exento se deduce igualmente si hay bienes parcialmente exentos en el patrimonio: contradice el «en ningún caso» |
| **A-9.ii** | El valor del bien financiado: `deuda × (valor − importe exento) / valor` | Lectura literal de «la parte proporcional de las deudas». **Necesita recongelado** de `W5-IP-07`: el contrato recibe el importe exento, no el valor del bien |
| A-9.iii | Listas paralelas de deudas y valores por bien | Igual que A-9.ii con más contrato del necesario para el único supuesto que la LIP regula |

**Ejemplo numérico del defecto de A-9.i.** Patrimonio computado 1.000.000, de los cuales 100.000 exentos
por la vivienda habitual; deuda de 200.000 contraída para adquirir un bien **totalmente** exento: la
proporción sobre el total deduce 20.000, que es exactamente lo que la primera frase prohíbe.

**Límites.** La LIP no dice respecto de qué se mide la proporción y no hay criterio de la AEAT en
`sources/`; el modelo 714 no está y no se usa (ADR 055 §2). A-9 **no se cierra aquí**: la elección mueve
la base y el coste de A-9.ii es recongelar `W5-IP-07` con una entrada nueva (del tipo
`financed_asset_value`). Con `W5-IP-07` bloqueado siguen bloqueados `W5-IP-16` a `W5-IP-20` y `W5-IP-22`
a `W5-IP-25`.

## 7. Pruebas ejecutadas

| Tanda | Comando | Resultado |
| :--- | :--- | :--- |
| Estructura del repositorio | `python3 scripts/check_repo.py` | **OK** (152 avisos, los mismos que la base; ninguno nuevo) |
| Tipado global | `clerk typecheck` | **Typechecking successful!** |
| Pruebas de los scripts | `python3 -m unittest discover -s scripts/tests` | 1126 pruebas: **4 fallos y 7 errores idénticos** en la exportación limpia de la base (§7.1) |
| Guarda del *wire* | `python3 -m unittest discover -s scripts/tests -p test_wire_wave2.py` | **76/76 OK** |
| W2-LR-14 | `clerk test` de los dos ficheros | **107/107** en `ocaml`, `python` y `c` |
| `W5-IP-03` en copia staging | `clerk test` de los dos ficheros | **55/55** antes; **62/62** después en los cuatro backends |
| A-7 en copia staging | `clerk test` de los cuatro ficheros | **60/60** staging; **48/68** con las pruebas de la serie; **68/68** con el parche, en los cuatro backends |

No se ha lanzado fuzzing ni el piloto completo: la instrucción era pruebas focalizadas y un solo
proceso pesado a la vez, y así se ha hecho (`scripts/clerk_slot.sh`, con la memoria del equipo entre el
57 % y el 59 % libre).

### 7.1 Los fallos de `unittest` son del entorno, no de la rama

Los mismos cuatro fallos y siete errores salen en una exportación limpia de
`origin/fix/qnext19-base` sin ningún cambio:

- `test_clerk_slot` (3): no hay `flock` funcional en macOS.
- `test_wave2c_scheduler.test_default_pool_dir_al_lado_del_repo` (1): directorio de plazas del sistema.
- `test_aeat_evidence_registry` (7): `Path.relative_to` falla porque `tmpdir` resuelve a `/var/…` y el
  árbol a `/private/var/…`.

## 8. Límites

- **No se ha tocado `main`, `auto/staging`, la cola real, ninguna otra rama, credenciales ni servicios.**
  El único efecto externo es el push normal de esta rama a `origin`, sin `force`.
- **`auto/staging` se ha leído, nunca escrito:** SSH con `BatchMode=yes` y `StrictHostKeyChecking=yes`,
  solo `git rev-parse`, `git log`, `git ls-tree`, `git show` y `git archive`.
- **La copia de verificación no es un checkout:** no se ha ejecutado `check_repo.py` sobre ella, que se
  ejecutó sobre este repositorio.
- **`--backend all` no es utilizable en este equipo** (compila `java`); los cuatro backends restantes se
  ejecutaron uno a uno.
- **El fragmento congelado no se ha modificado.** Las siete citas y las once del anexo están
  propuestas, no aplicadas; hasta que el Planner recongele, la huella de `W5-IP-03` sigue siendo
  `2972dc92…` y el módulo no existe todavía en `src/`: los 25 tickets del fragmento siguen sin fichero
  en el árbol, como avisa `check_repo.py`.
- **Nada está ratificado.** El ADR 063 sigue **Propuesto**; los ocho tickets bloqueados siguen
  bloqueados para `auditado`, y ningún módulo del fragmento puede pasar a `validado_aeat` mientras A-10
  (capa territorial del IP) siga abierta (ADR 055 §6).
- **Pendiente del Planner:** el recongelado de `W5-IP-03` del §5.1 con la decisión de la huella, las
  dieciocho citas del §5, y decidir A-7 y A-9.
- **Pendiente del Oracle:** ratificar o rehacer los dos casos nuevos de
  `test_ip_exempt_assets_oracle.catala_en.md`; esta rama los entrega como propuesta, no como auditoría.
- **Pendiente del Auditor:** reevaluar `W5-IP-03` con el módulo parcheado; sus dos dudas de severidad
  alta tienen hoy un caso que las fija y un módulo que las cumple, pero el cierre es suyo.
- **La PR #117 sigue abierta y sin revisión sustantiva.** Este informe no la aprueba ni la modifica.
