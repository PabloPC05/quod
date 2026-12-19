# W5-IP-03 — la Zona Arqueológica no exige la antigüedad de cincuenta años

Serie de dos parches reproducibles y las pruebas que los respaldan, verificados en una copia aislada
construida con los módulos reales de `auto/staging` de `dev-machine` (`a696b155`). Ningún módulo de
este repositorio cambia con ellos: los ficheros que tocan viven en `auto/staging`, no en `main`.

Complementa a `patches/w5ip-2026-12-19/` (la presunción de continuidad, A-7) y **no** la sustituye.

## 1. Qué se entrega

| Fichero | Contenido |
| :--- | :--- |
| `01-w5ip03-modulo-zonas-arqueologicas.patch` | `src/ip/2026/ip_exempt_assets.catala_en.md`: `catala-metadata` recongelable con los cuatro hechos del art. 4.1 y `historical_heritage_exempt_value` con los dos supuestos separados |
| `02-w5ip03-tests-zonas-arqueologicas.patch` | `src/ip/tests/test_ip_exempt_assets.catala_en.md` y `…_oracle.catala_en.md`: migración al contrato nuevo, cinco casos nuevos del Coder y dos del Oracle |

Aplícalos en orden sobre un árbol que lleve los módulos de `auto/staging` `a696b155` (los de
`e537d545` son idénticos en estos ficheros: `git diff e537d545 a696b155 -- src/ip/…` sale vacío):

```bash
cd <árbol con los módulos de staging>
patch -p1 --dry-run < 01-w5ip03-modulo-zonas-arqueologicas.patch
patch -p1 < 01-w5ip03-modulo-zonas-arqueologicas.patch
patch -p1 < 02-w5ip03-tests-zonas-arqueologicas.patch
```

SHA-256 de los dos ficheros:

```text
29c439c0aa5393147394e82269660664114f0c2694b453a73ea9a8de1e08f128  01-w5ip03-modulo-zonas-arqueologicas.patch
e703db88140f30cbe80400211c271a28923538c95c515b7ee1878c803fd061ae  02-w5ip03-tests-zonas-arqueologicas.patch
```

## 2. El defecto, con el texto delante

**Texto (art. 4.1, párrafos segundo a cuarto LIP, `sources/ip_19_1991/2026/BOE-A-1991-14392.md:126` a
`:130`).** «No obstante, en el supuesto de Zonas Arqueológicas y Sitios o Conjuntos Históricos, la
exención no alcanzará a cualesquiera clase de bienes inmuebles ubicados dentro del perímetro de
delimitación, sino, exclusivamente, a los que reúnan las siguientes condiciones: En Zonas
Arqueológicas, los incluidos como objeto de especial protección en el instrumento de planeamiento
urbanístico a que se refiere el artículo 20 de la Ley 16/1985, de 25 de junio. En Sitios o Conjuntos
Históricos los que cuenten con una antigüedad igual o superior a cincuenta años y estén incluidos en
el Catálogo previsto en el artículo 86 del Reglamento de Planeamiento Urbanístico como objeto de
protección integral en los términos previstos en el artículo 21 de la Ley 16/1985, de 25 de junio.»

La `catala-metadata` congelada (`catala_metadata_sha256` `2972dc92…`) declara **una** entrada para
los dos supuestos y **otra** para las dos protecciones:

- `within_archaeological_zone_or_historic_site` — funde Zona Arqueológica y Sitio o Conjunto
  Histórico, que el texto trata en dos párrafos con condiciones distintas.
- `protected_by_urban_planning_or_catalogue` — funde la protección del planeamiento (art. 20 de la
  Ley 16/1985, párrafo tercero) con la del Catálogo del art. 86 del Reglamento de Planeamiento
  Urbanístico (párrafo cuarto).

Con esas dos entradas, el módulo de `staging` (`ip_exempt_assets.catala_en.md:214`, escueto en el
`if`) exige las dos cosas en los dos supuestos:

```catala
      ((not (within_archaeological_zone_or_historic_site)) or
       (protected_by_urban_planning_or_catalogue and site_asset_age_years >= 50))
```

De ahí los dos defectos que el Auditor de `wave-2c/W5-IP-03/auditor` (`229be1e1`,
`docs/ticket_reports/W5-IP-03__auditor.json`) rechazó, los dos con severidad `alta`:

1. **La antigüedad se exige también en la Zona Arqueológica.** Un inmueble inscrito, dentro del
   perímetro de una Zona Arqueológica, incluido como objeto de especial protección en el
   planeamiento y con 30 años —o 10— de antigüedad: el BOE lo declara exento y el módulo devuelve
   `$0.00`. La expectativa contraria estaba fijada en `Test_Art4_1_Zona_49_Anios` (`$0.00`) y en
   `Test_Ip_Exempt_Art_4_1_Site_Age_Forty_Nine_Not_Exempt`.
2. **En un Sitio o Conjunto Histórico basta el planeamiento.** El párrafo cuarto pide el Catálogo
   del art. 86 «como objeto de protección integral», no el instrumento de planeamiento del art. 20:
   con la entrada fundida, un inmueble de 60 años incluido en el planeamiento pero **no** en el
   Catálogo se eximía entero y el BOE no lo exime.

El texto es inequívoco en los dos puntos, así que la corrección es de **contrato** (recongelado del
Planner) y no de interpretación: no hace falta un ADR nuevo, que es lo que también dice la fila de
`W5-IP-03` en `docs/reports/triage_w5ip_w2lr_20261219.md` §3. El `needs_adr: true` del Auditor sigue
siendo su registro de duda hasta que el Planner recongele; esta serie no lo cierra.

## 3. De dónde sale la `catala-metadata` propuesta

El texto es, literalmente, el del §3.1 de `docs/reports/cambios_aplicables_w5ip_20261219.md` (huella
publicada allí `61c4de3a549601fcffdbf12a33433ef69c77e5e8286e4aaaacdb22cef6a83bb8`). Esta serie no
propone un contrato distinto: aplica ese, y añade lo que faltaba —el módulo y las pruebas.

**Cuidado con la huella al recongelar.** `61c4de3a…` es el SHA-256 del texto **sin** el salto de
línea final; el bloque tal y como va en el módulo (con el salto que precede a la cerca) da
`f8e7f8442e90abfbd6fec2f7048010bef579e8d68d7e84221534c26516417f05`. `scripts/check_repo.py`
(`frozen_sha_problem`) hashea la cadena exacta del `catala_metadata` del fragmento, y la congelada
hoy (`2972dc92…`) incluye ese salto final. Al recongelar, o se deja el texto sin el salto final y se
declara `61c4de3a…`, o se deja con él y se declara `f8e7f844…`; declarar `61c4de3a…` con el salto
dentro rompe la puerta.

### 3.1 Delta del contrato

| Operación | Nombre | Tipo |
| :--- | :--- | :--- |
| **Sale** | `within_archaeological_zone_or_historic_site` | `boolean` |
| **Sale** | `protected_by_urban_planning_or_catalogue` | `boolean` |
| **Entra** | `within_archaeological_zone` | `boolean` |
| **Entra** | `within_historic_site` | `boolean` |
| **Entra** | `protected_as_special_object_in_urban_planning` | `boolean` |
| **Entra** | `protected_integral_in_historic_site_catalogue` | `boolean` |
| Se queda | `site_asset_age_years` | `integer` (solo se usa en el Sitio o Conjunto) |

El scope pasa de 23 `input`, 3 `internal` y 1 `output` a **25 `input`**, 3 `internal` y 1 `output`.
`exempt_assets_value` no cambia de nombre, tipo ni papel, y `boundary_thresholds` sigue siendo
`["50 años", "3 años"]`: lo único que cambia es a qué supuesto se ata el umbral de 50.

En `docs/wave5_backlog/ip_itsgf.json`, el recongelado tiene que tocar:

- `tickets[W5-IP-03].catala_metadata` y `catala_metadata_sha256` (la huella, con la salvedad del
  salto de línea del §3).
- `tickets[W5-IP-03].consumes`: las dos entradas viejas salen y las cuatro nuevas entran, con la
  misma forma (`scope`, `name`, `type`, `from: null`, `status: "pending"`, `note` con el párrafo del
  art. 4.1 del que sale cada hecho). `site_asset_age_years` se queda y su nota precisa que solo se
  computa en el Sitio o Conjunto.
- `tickets[W5-IP-03].notes`: la segunda nota («El art. 4.1 tiene cuatro párrafos con condiciones
  distintas…») ya describe la separación; conviene añadir que la Zona Arqueológica no exige
  antigüedad.
- `tickets[W5-IP-03].source_lines.patrimonio_historico_espanol_art_4_1` pasa de `:122-132` a
  `:122-130` (la 132 es ya el apartado Dos): es la corrección que
  `docs/reports/cambios_aplicables_w5ip_20261219.md` §1 ya tiene aplicada en la rama base.

`produces` no cambia. `edge_classes` sigue vacío y `edge_classes_strict: true` se mantiene.

## 4. Las pruebas: antes y después, y que no son vacuas

Comando (una sola copia aislada, fuera del repositorio, con los módulos del `staging`):

```bash
LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk test --backend interpret --color=never \
  src/ip/tests/test_ip_exempt_assets.catala_en.md \
  src/ip/tests/test_ip_exempt_assets_oracle.catala_en.md
```

| Momento | `interpret` | `ocaml` | `python` | `c` |
| :--- | :--- | :--- | :--- | :--- |
| Antes (módulo y pruebas de `a696b155`) | 55 / 55 | — | — | — |
| Después (parches 01 y 02) | **62 / 62** | **62 / 62** | **62 / 62** | **62 / 62** |

`--backend all` no sirve en este equipo (incluye `java` y falla al compilar el runtime de Catala:
`FAILED: _build/libcatala/java/…`); los cuatro backends restantes se ejecutaron uno a uno, con un
solo proceso pesado a la vez.

Los 55 casos de `staging` siguen todos: no se ha borrado, comentado ni relajado ninguno. Lo que
cambia es cómo se declaran las entradas —cada caso define las cuatro nuevas en lugar de las dos
viejas— y el nombre de cuatro casos del Coder, que eran ambiguos y ahora dicen qué supuesto fijan:

| Antes | Ahora | Por qué |
| :--- | :--- | :--- |
| `Test_Art4_1_Zona_49_Anios` | `Test_Art4_1_Sitio_49_Anios` | eran Sitios: su expectativa (`$0.00` a 49 años) solo se sostiene en el párrafo cuarto |
| `Test_Art4_1_Zona_50_Anios` | `Test_Art4_1_Sitio_50_Anios` | idem, frontera exacta |
| `Test_Art4_1_Zona_51_Anios` | `Test_Art4_1_Sitio_51_Anios` | idem, un año por encima |
| `Test_Art4_1_Zona_Sin_Proteccion` | `Test_Art4_1_Sitio_Sin_Proteccion_Integral` | el caso era «sin protección en el Catálogo», que es el párrafo cuarto |

Casos nuevos del Coder (5, de 24 a 29):

| Caso | Entradas | Esperado | Qué fija |
| :--- | :--- | ---: | :--- |
| `Test_Art4_1_Zona_Arqueologica_Protegida_10_Anios` | zona, protección urbanística, 10 años | `$100,000.00` | **la regresión del rechazo**: en la Zona Arqueológica la antigüedad no se exige |
| `Test_Art4_1_Zona_Arqueologica_Protegida_Sin_Antiguedad` | zona, protección urbanística, 0 años | `$100,000.00` | el umbral de 50 no se aplica aquí en absoluto |
| `Test_Art4_1_Zona_Arqueologica_Sin_Proteccion` | zona, sin protección, 60 años | `$0.00` | la antigüedad no sustituye a la protección del art. 20 |
| `Test_Art4_1_Sitio_50_Anios_Sin_Proteccion_Integral` | sitio, 50 años, sin Catálogo | `$0.00` | 50 años no bastan sin «protección integral» |
| `Test_Art4_1_Sitio_Planeamiento_Sin_Catalogo_No_Exento` | sitio, planeamiento, sin Catálogo, 60 años | `$0.00` | **la segunda duda del Auditor**: el planeamiento del art. 20 no sustituye al Catálogo del art. 86 |

Casos nuevos del Oracle (2, de 31 a 33): `Test_Ip_Exempt_Art_4_1_Archaeological_Zone_Ten_Years_Exempt`
(`$1,000.00` con 10 años y protección urbanística) y
`Test_Ip_Exempt_Art_4_1_Archaeological_Zone_Without_Protection_Not_Exempt` (`$0.00` con 60 años y sin
protección). Los dos están deducidos del texto y no de una ejecución del módulo, pero **el fichero
del Oracle es del Oracle**: esta serie los entrega como propuesta para el recongelado y la
ratificación de ese rol, no como auditoría. El §«Duda abierta» del fichero se sustituye por la
descripción del contrato propuesto, y la cita del art. 4.1 pasa a `:122-130`.

### 4.1 Que no son vacuas

Dos mutaciones sobre copias desechables (no sobre la copia de verificación):

| Mutación | Resultado |
| :--- | :--- |
| Exigir otra vez los 50 años en la Zona Arqueológica (`… and site_asset_age_years >= 50`) | **3 fallos**: `Test_Art4_1_Zona_Arqueologica_Protegida_10_Anios`, `Test_Art4_1_Zona_Arqueologica_Protegida_Sin_Antiguedad` y `Test_Ip_Exempt_Art_4_1_Archaeological_Zone_Ten_Years_Exempt`; los otros 59 pasan |
| Aceptar el planeamiento como protección del Sitio (`protected_integral… or protected_as_special…`) | **1 fallo**: `Test_Art4_1_Sitio_Planeamiento_Sin_Catalogo_No_Exento` (`$100,000.00 ≠ $0.00`); los otros 61 pasan |

Cada mutación reproduce exactamente el defecto que el Auditor describió, y solo tumba los casos que
lo fijan: las pruebas discriminan.

## 5. `clerk.toml` y el módulo huérfano

La tercera duda del Auditor (`Ip_exempt_assets` sin registrar en el target `ip_2026`, módulo
huérfano) **está resuelta en `staging` `a696b155`**: el target de `clerk.toml:57-60` declara los 19
módulos de `src/ip/2026/`, `Ip_exempt_assets` incluido (lo registró `e537d545`, «fix(clerk):
registrar Ip_assessment_regime y Ip_rights_and_options en ip_2026»). Esta serie no toca `clerk.toml`
ni `wire_wave2.py`: no hay cableado que duplicar.

## 6. Límites de esta verificación

- **No está recongelado, ni auditado, ni ratificado.** La `catala-metadata` del fragmento sigue
  siendo la de `2972dc92…`; el parche solo deja listo el módulo y las pruebas para cuando el Planner
  recongele. Mientras tanto `W5-IP-03` sigue en `pendiente` y el Auditor no puede cerrarlo.
- **La copia de verificación no es el árbol de `dev-machine`.** Se compuso con `git show` selectivo
  de `a696b155` en un temporal de este equipo, con un `clerk.toml` mínimo para cinco módulos
  (`Fiscal_types`, `Ip_exempt_assets`, `Ip_taxable_event`, `Ip_taxpayer`, `Itsgf_taxable_event`) y
  solo los tests de esos módulos. No se ejecutó `check_repo.py` sobre ella: no es un checkout.
- **`auto/staging` no se ha tocado** ni su árbol se ha republicado. Los parches se aplican solo a un
  árbol que lleve esos módulos; no se han probado contra `main` (donde el módulo es un esqueleto de
  `wire_wave2.py`) ni contra otra versión de `staging`.
- **El módulo del Oracle no es mío.** El fichero `…_oracle.catala_en.md` se migra para que compile y
  se le añaden dos casos propuestos; su contenido definitivo lo fija el Oracle tras el recongelado.
- **`A-10` sigue abierta** (capa territorial del IP): aunque se ratifique el contrato, ningún módulo
  del fragmento, este incluido, puede pasar a `validado_aeat` (ADR 055 §6).
