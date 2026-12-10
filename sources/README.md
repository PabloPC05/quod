# sources/ — BOE consolidado fijado

Texto literal del BOE consolidado, tal como lo publica
[`legalize-dev/legalize-es`](https://github.com/legalize-dev/legalize-es). Nada de este
directorio se edita a mano: es la copia byte a byte de lo que dice el origen y cualquier
retocado rompe la trazabilidad que exige `AGENTS.md` (§1.1).

## Estructura

| Directorio | Qué hay |
| :--- | :--- |
| `sources/lirpf_35_2006/2026/` y `…/2026/pre2027/` | LIRPF y RIRPF de la Oleada 1 y sus instantáneas de 2026 (ver más abajo) |
| `sources/aux/2026/` | normas auxiliares: Código Civil, mecenazgo, planes y fondos de pensiones, dietas y locomoción, vehículo particular e IPREM |
| `sources/aux/2012/` | instantánea de la LIRPF a 31-12-2012 (art. 68.1 antes de la Ley 16/2012) |
| `sources/ccaa/2026/<ccaa>/` | una ley de tributos cedidos por comunidad autónoma de régimen común (15) |

## Fijación

Cada norma está atada a un commit de origen concreto y a su SHA-256, anotados en
`MANIFEST.json`. Nunca a una rama móvil.

```bash
# Fijar o refrescar una norma (resuelve el último commit que tocó el fichero)
scripts/fetch_norm.sh <legalize_path> <local_path> [commit]

# Dar de alta una norma nueva en el MANIFEST y descargarla en el mismo paso
scripts/fetch_norm.sh --add --id CODIGO_CIVIL --boe-id BOE-A-1889-4763 --tax-year 2026 \
  es/df/BOE-A-1889-4763.md sources/aux/2026/BOE-A-1889-4763.md

# Recomprobar que lo descargado sigue coincidiendo con el SHA-256 del MANIFEST
scripts/fetch_norm.sh --verify
```

`--add` escribe la entrada en `MANIFEST.json` antes de descargar, de modo que no hay que editar el
JSON a mano ni depender de que la entrada exista ya; admite además `--ccaa` (normas de
`sources/ccaa/`) y `--title` (título oficial, el mismo que trae el frontmatter del fichero de
legalize-es). Si la entrada ya existe —por `id` o por `local_path`— no la duplica: la reutiliza y
solo rellena los campos vacíos. Los originales de la Oleada 1 se dieron de alta a mano; de la
Fase III en adelante todo pasa por `--add`.

Ejemplo real de la Oleada 1:

```bash
scripts/fetch_norm.sh es/7f/BOE-A-2006-20764.md sources/lirpf_35_2006/2026/BOE-A-2006-20764.md
scripts/fetch_norm.sh es/34/BOE-A-2007-6820.md sources/lirpf_35_2006/2026/BOE-A-2007-6820.md
```

El script es idempotente: si el fichero local ya tiene el SHA-256 del commit fijado no lo
reescribe y el MANIFEST queda intacto.

Instantánea de una redacción histórica: es una entrada más del MANIFEST, con la misma ruta de
legalize-es que la norma vigente y `commit` obligatorio, porque el script no puede adivinar qué
redacción se busca (sin commit resolvería el último del fichero, que ya es la posterior).

```bash
scripts/fetch_norm.sh es/7f/BOE-A-2006-20764.md \
  sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md \
  dd330ae0614f9cf0baed9f67923437b00efbd706
```

El script empareja la entrada por `local_path` y solo recurre a `legalize_path` si ningún destino
coincide, de modo que una instantánea nunca sobrescribe la entrada de la redacción vigente.

## Por qué `es/7f/…` y no `es/BOE-A-2006-20764.md`

legalize-es reparte las normas en subdirectorios con los dos primeros caracteres del SHA-1
de su identificador (`.legalize.yml`: `{directory}/{id_sha1_2}/{identifier}.md`). El patrón
`es/BOE-A-*.md` del `traer_norma.sh` de `lean-ley-espanola` corresponde al layout anterior y
ya no resuelve: devuelve 404.

## Campos del MANIFEST

| Campo | Significado |
| :--- | :--- |
| `id` | identificador de la entrada (`LIRPF_35_2006`, `RIRPF_439_2007`, `LIRPF_35_2006_PRE2027_A`, `CODIGO_CIVIL`, `CCAA_GALICIA`, …) |
| `boe_id` | identificador del BOE de la norma (`BOE-A-2011-18161`, `BOCM-m-2010-90068`, …) |
| `title` | título oficial de la norma, tal como lo publica el BOE (solo en las entradas dadas de alta con `--add`) |
| `tax_year` | ejercicio al que sirve la copia: `2026` para todo lo de esta fase, `2012` en la instantánea de la LIRPF a 31-12-2012 |
| `ccaa` | comunidad autónoma, solo en `sources/ccaa/` (el mismo slug que el directorio) |
| `legalize_path` | ruta del fichero dentro de legalize-es |
| `local_path` | ruta de la copia en este repo |
| `commit` | SHA de 40 hex del commit de origen del fichero |
| `sha256` / `bytes` | huella y tamaño de la copia local |
| `source_updated_at` | `source_updated_at` del frontmatter (última consolidación en el BOE) |
| `source_effective_date` | `last_updated` del frontmatter: entrada en vigor de la redacción incluida |
| `snapshot_of` | solo en `pre2027/`: `id` de la norma de la que la entrada es una instantánea histórica |
| `historical_of` | solo en instantáneas históricas que **no** son la anterior a la reforma de 2027 (hoy, la LIRPF a 31-12-2012): `id` de la norma de la que la entrada es una instantánea |
| `use_for` | solo en instantáneas: preceptos para los que esa versión es la redacción vigente en el ejercicio de `tax_year` |
| `reason` | solo en instantáneas: por qué ese commit aísla la redacción buscada |

`pinned_commit` solo se rellena cuando todas las normas comparten commit. Hoy no ocurre: LIRPF
y RIRPF se fijaron en commits distintos (el último que tocó cada fichero), y sus instantáneas
pre2027 se fijan al commit anterior a la reforma con efectos 2027, así que el commit de origen
vive en el campo `commit` de cada entrada y `pinned_commit` queda en `null`.

## Vigencia: las versiones fijadas incluyen redacciones con efectos 2027-01-01

Comprobado el 2026-12-10 contra el frontmatter y las notas de consolidación del propio texto.
El `main` de legalize-es **ya aplica en el cuerpo** reformas con efectos desde el 1 de enero de
2027, así que estas normas **no son la redacción vigente para el ejercicio 2026** en los
artículos siguientes:

| Norma | Bloques en redacción 2027 | Norma modificadora |
| :--- | :--- | :--- |
| LIRPF | art. 24 (párrafo 1 y 2) | RDL 29/2026, de 6 de octubre (art. 6.3.1); RDL 26/2026, de 29 de septiembre (art. 6.3.1) |
| LIRPF | art. 85 (apartado 1, escala por suma de valores catastrales) | RDL 29/2026 (art. 6.3.2); RDL 26/2026 (art. 6.3.2) |
| LIRPF | art. 101 (apartado 11) | RDL 43/2026, de 24 de noviembre (art. 2.1) |
| LIRPF | disposición adicional 61.ª (20.048,45 → 23.171,89 €) | RDL 38/2026, de 17 de noviembre (art. 5) |
| RIRPF | art. 85 (nuevo apartado 3) | RDL 38/2026 (art. 6) |
| RIRPF | art. 109 (apartado 2) | RDL 43/2026 (art. 2.4) |
| RIRPF | art. 110 (nuevo apartado 5) | RDL 43/2026 (art. 2.5) |
| RIRPF | disposición transitoria 22.ª (nueva, pagos fraccionados 2027) | RDL 43/2026 (art. 2.6) |

Consecuencias para la Oleada 1:

- Los artículos de los arts. 17–20, 48, 50, 57, 63 y 79–81 LIRPF, que son el corte vertical
  del MVP, **no** están afectados por esas reformas.
- Para citar literalmente esos ocho preceptos hay que usar la redacción de `pre2027/`, no la del
  fichero de `2026/`: la de `2026/` es la que entra en vigor el 1 de enero de 2027.

## `pre2027/`: redacción vigente durante 2026 de los preceptos reformados en 2027

Sí existen en legalize-es estados con la redacción de 2026 de estos preceptos: son los commits
**padre inmediato** de la versión fijada en `2026/`. La última consolidación de cada fichero es
justamente la que aplica las reformas con efectos 1 de enero de 2027, así que el commit anterior
tiene el texto vigente durante 2026. Los dos son ficheros completos, sin recortar ni retocar.

| Precepto | Fichero pre2027 | Commit | Reforma con efectos 2027 |
| :--- | :--- | :--- | :--- |
| LIRPF art. 24 | `pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` | `dd330ae0614f` | art. 6.3.1 RDL 29/2026, de 6 de octubre (la modificación gemela del art. 6.3.1 RDL 26/2026 se dejó sin efecto) |
| LIRPF art. 85 (apartado 1) | ídem | `dd330ae0614f` | art. 6.3.2 RDL 29/2026 (y art. 6.3.2 RDL 26/2026, dejado sin efecto) |
| LIRPF art. 101.11 | ídem | `dd330ae0614f` | art. 2.1 RDL 43/2026, de 24 de noviembre |
| LIRPF DA 61.ª | ídem | `dd330ae0614f` | art. 5 RDL 38/2026, de 17 de noviembre |
| RIRPF art. 85 | `pre2027/BOE-A-2007-6820.pre2027-42269705b9fe.md` | `42269705b9fe` | art. 6 RDL 38/2026 (añade el apartado 3 y numera el antiguo 3 como 4) |
| RIRPF art. 109.2 | ídem | `42269705b9fe` | art. 2.4 RDL 43/2026 |
| RIRPF art. 110.5 | ídem | `42269705b9fe` | art. 2.5 RDL 43/2026 |
| RIRPF DT 22.ª | — (no existe antes) | — | art. 2.6 RDL 43/2026: precepto nuevo, sin redacción de 2026 que aislar |

Los SHA-256 y los `id` de cada entrada están en `MANIFEST.json`: `LIRPF_35_2006_PRE2027_A` (que
declara en `use_for` los cuatro preceptos de la LIRPF) y `RIRPF_439_2007_PRE2027_A` (los tres del
RIRPF con redacción anterior).

Cómo se comprobó, precepto por precepto (2026-12-10):

1. El diff completo entre cada instantánea y su versión fijada en `2026/` no toca nada más. En la
   LIRPF cambian solo los arts. 24, 85 y 101 y la DA 61.ª; en el RIRPF, solo los arts. 85, 109 y
   110, además del alta de la DT 22.ª. Ni el art. 7 LIRPF ni el resto del texto se mueven, así
   que no se pierde ninguna reforma ya vigente en 2026.
2. Dentro de cada precepto la única diferencia es la reforma con efectos 2027: el texto operativo
   de la instantánea es el de 2026 (el 2 % del art. 85, los 20.048,45 € de la DA 61.ª, el 70 %
   del art. 109.2 RIRPF…) y todas las notas que aparecen o desaparecen citan efectos 1 de enero de
   2027. Ninguna línea cambiada cita efectos 2026.
3. La nota del Real Decreto-ley 26/2026 que conservan los arts. 24 y 85 LIRPF está expresamente
   dejada sin efecto por la Resolución de 2 de octubre de 2026: es historia textual publicada en
   2026, no Derecho aplicable.

Ambas comprobaciones son reproducibles con `diff` entre la instantánea y el fichero de `2026/`,
porque las dos versiones están fijadas con su commit y su SHA-256.

## Normas auxiliares (`sources/aux/2026/`)

Seis normas que el modelo necesita fuera de la LIRPF y del RIRPF. Todas dadas de alta con
`scripts/fetch_norm.sh --add` y descargadas byte a byte del commit que se indica.

| `id` | Norma | BOE id | Commit | `source_effective_date` |
| :--- | :--- | :--- | :--- | :--- |
| `CODIGO_CIVIL` | Real Decreto de 24 de julio de 1889 por el que se publica el Código Civil | `BOE-A-1889-4763` | `c95157bae0d7` | 2025-04-03 |
| `LEY_49_2002_MECENAZGO` | Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo | `BOE-A-2002-25039` | `3a02d6740880` | 2024-01-01 |
| `RDL_1_2002_PLANES_PENSIONES` | Real Decreto Legislativo 1/2002, de 29 de noviembre, por el que se aprueba el texto refundido de la Ley de Regulación de los Planes y Fondos de Pensiones | `BOE-A-2002-24252` | `38be79828b64` | 2023-01-01 |
| `ORDEN_HFP_792_2023_DIETAS` | Orden HFP/792/2023, de 12 de julio, por la que se revisa la cuantía de las dietas y asignaciones para gastos de locomoción en el IRPF | `BOE-A-2023-16461` | `cb02f50d6938` | 2023-07-17 |
| `ORDEN_HFP_793_2023_VEHICULO` | Orden HFP/793/2023, de 12 de julio, por la que se revisa el importe de la indemnización por uso de vehículo particular | `BOE-A-2023-16462` | `a0bbc237cc95` | 2023-07-18 |
| `LEY_31_2022_IPREM` | Ley 31/2022, de 23 de diciembre, de Presupuestos Generales del Estado para 2023 (DA 90.ª: IPREM), prorrogada para 2026 | `BOE-A-2022-22128` | `abc3bcf5d9f6` | 2027-01-01 |

Ninguna de las seis toca preceptos de 2027 que interesen al modelo, salvo la LPGE (ver «IPREM
2026»); las tres más antiguas (Código Civil, Ley 49/2002, RDL 1/2002) se fijan con su última
consolidación y no necesitan instantánea.

### Las dos órdenes donde el backlog citaba una sola

El backlog de la Fase III pedía «Orden HFP/792/2023 de dietas/kilometraje (`BOE-A-2023-16462`)»,
y ahí hay dos identificadores mezclados. Comprobado contra el sumario del BOE de 17 de julio de 2023
(núm. 169) y contra el frontmatter de cada fichero de legalize-es:

| Orden | Qué regula | BOE id | `legalize_path` |
| :--- | :--- | :--- | :--- |
| HFP/792/2023 | dietas y asignaciones para gastos de locomoción en el IRPF (art. 9.A.2.b y 9.B.1.a RIRPF) | `BOE-A-2023-16461` | `es/aa/BOE-A-2023-16461.md` |
| HFP/793/2023 | indemnización por uso de vehículo particular (art. 18.1 RD 462/2002) | `BOE-A-2023-16462` | `es/55/BOE-A-2023-16462.md` |

Se fijan las dos: el ticket nombra una y da el id de la otra, y el preámbulo de la HFP/792/2023
invoca expresamente la HFP/793/2023. Tres avisos para el Planner:

- El artículo único de la HFP/792/2023 solo fija la cuantía de locomoción (**0,26 €/km**, más peaje
  y aparcamiento justificados). Las cuantías de manutención y estancia están en el art. 9.A.3
  RIRPF, que ya está fijado en `sources/lirpf_35_2006/2026/`; el título de la orden habla de
  «dietas» por la habilitación del art. 9.A.5 RIRPF, no porque las fije.
- La HFP/793/2023 fija **0,26 €/km en automóviles y 0,106 €/km en motocicletas**.
- legalize-es sirve la HFP/792/2023 como `text_state: "as_enacted"` (sin cuerpo consolidado). Si una
  orden posterior hubiera revisado esa cuantía, no estaría en este fichero: hay que comprobarlo
  contra boe.es antes de usarla como texto vigente en 2026.

### IPREM 2026

El IPREM no tiene norma propia: su cuantía la fija cada ley de presupuestos. La última aprobada es
la Ley 31/2022 (LPGE 2023) y **sigue prorrogada en 2026**. No hay LPGE de 2024, 2025 ni 2026 en
legalize-es —se han buscado por título todos los ficheros de `es/` de 2022 a 2026 y la única ley de
presupuestos es la de 2023— y tres actos posteriores del propio repositorio la dan por prorrogada:
la Orden PJC/1174/2024 (`BOE-A-2024-22060`, «… prorrogados para 2024»), la Orden EFD/581/2026
(`BOE-A-2026-12521`, «… prorrogados para los años 2024, 2025 y 2026 …») y la Resolución de 13 de
abril de 2026 de la Secretaría de Estado de Hacienda (`BOE-A-2026-8368`, «… prorrogada para
2026»).

Cuantías de la disposición adicional nonagésima de la Ley 31/2022, vigentes durante 2026: IPREM
diario **20 €**, mensual **600 €**, anual **7.200 €**, y **8.400 €** anuales cuando la norma que se
tome como referencia se refiera al SMI en cómputo anual con pagas extraordinarias.

El fichero entra en vigor el 2027-01-01 porque su última consolidación (commit `abc3bcf5d9f6`,
reforma `BOE-A-2026-24120`) aplica en el cuerpo cambios con efectos 1 de enero de 2027 en el
art. 114 y las secciones 2.ª a 6.ª. La DA 90.ª **no** figura entre los preceptos afectados:
comprobado comparando el bloque completo de esa disposición adicional entre ese commit y su padre
(`4a0c20d0409a…`), idéntico byte a byte. Por eso el IPREM no necesita instantánea `pre2027`.

## Instantánea de la LIRPF a 31-12-2012 (`sources/aux/2012/`)

`LIRPF_35_2006_PRE2013` es la redacción de la LIRPF vigente el 31 de diciembre de 2012: la que
permite citar literalmente el art. 68.1 (deducción por inversión en vivienda habitual, 7,5 % y base
máxima de 9.040 €) antes de que la suprimiera la Ley 16/2012.

- Commit `898f5be7b355ff58902e74227c88805569088a64` (publicado el 2012-10-31, `last_updated`
  2012-10-31), SHA-256 `dde96e230ae816d947ecfbb27808809a49d229e373731ccdb1f8d4f256d1f9b8`.
- Es la **última** consolidación de legalize-es cuya modificación entró en vigor antes de 2013: la
  siguiente, del 2012-12-28, ya aplica en el cuerpo la Ley 16/2012, de 27 de diciembre
  (`BOE-A-2012-15650`), cuya supresión del art. 68.1 tiene efectos 1 de enero de 2013. Esa versión
  sirve como «estado publicado en 2012», pero no como texto vigente a 31-12-2012.
- Matiz comprobado en el `diff` entre las dos versiones: la misma Ley 16/2012 modifica el
  art. 17.5.d) con efectos retroactivos desde el 1 de enero de 2012, así que para ese precepto
  concreto la redacción aplicable al ejercicio 2012 es la del commit posterior. No afecta al uso
  previsto (art. 68.1) y queda anotado para que nadie cite el art. 17.5.d) de esta instantánea como
  texto de 2012.
- Se declara con `historical_of` y no con `snapshot_of` porque `scripts/check_legal_text.py`
  interpreta hoy **cualquier** `snapshot_of` como la redacción inmediatamente anterior a la reforma
  con efectos 2027, y marcaría como texto de 2027 todas las líneas de la LIRPF que no estén en una
  instantánea de 2012. Distinguir los dos tipos de instantánea (por `tax_year` o por un campo
  explícito) es trabajo de `F3-05`.

## Leyes autonómicas del tramo autonómico del IRPF (`sources/ccaa/2026/<ccaa>/`)

Una norma por comunidad autónoma de régimen común: la que regula el tramo autonómico del IRPF
(escala, mínimo personal y familiar y deducciones), con el resto de tributos cedidos. Se descarga el
fichero completo, sin recortar. El slug del directorio es el de la columna `ccaa` del MANIFEST.

| CCAA | Norma | BOE id | Commit | `source_updated_at` | `source_effective_date` | Vigencia 2026 / redacción 2027 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Andalucía | Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma de Andalucía | `BOE-A-2021-17915` | `feeb17585f1e` | 2026-01-16 | 2026-01-01 | 2026 sí; sin texto posterior en el cuerpo |
| Aragón | Decreto Legislativo 1/2005, de 26 de septiembre, texto refundido de tributos cedidos | `BOA-d-2005-90006` | `b1bac943f0e5` | 2025-07-17 | 2025-07-08 | 2026 sí; sin texto posterior en el cuerpo |
| Asturias | Decreto Legislativo 2/2014, de 22 de octubre, texto refundido de tributos cedidos por el Estado | `BOE-A-2015-945` | `f5bc52e42410` | 2026-02-09 | 2026-01-01 | 2026 sí; sin texto posterior en el cuerpo |
| Illes Balears | Decreto Legislativo 1/2014, de 6 de junio, texto refundido de tributos cedidos por el Estado | `BOE-A-2014-6925` | `7662a9e5c3e3` | 2026-07-24 | 2026-06-14 | 2026 sí; sin texto posterior en el cuerpo |
| Canarias | Decreto-Legislativo 1/2009, de 21 de abril, texto refundido de tributos cedidos | `BOC-j-2009-90008` | `7951aeec6dd1` | 2026-08-14 | 2026-01-01 | 2026 sí; sin texto posterior en el cuerpo |
| Cantabria | Decreto Legislativo 62/2008, de 19 de junio, texto refundido de la Ley de Medidas Fiscales en materia de Tributos cedidos | `BOCT-c-2008-90028` | `b0a707d5bcda` | 2026-05-14 | 2026-05-01 | 2026 sí; sin texto posterior en el cuerpo |
| Castilla-La Mancha | Ley 8/2013, de 21 de noviembre, de Medidas Tributarias (art. 13 bis: escala autonómica del IRPF) | `BOE-A-2014-1368` | `48d5294f2561` | 2026-11-10 | 2026-03-31 | 2026 sí; sin texto posterior en el cuerpo |
| Castilla y León | Decreto Legislativo 1/2013, de 12 de septiembre, texto refundido de tributos propios y cedidos | `BOCL-h-2013-90254` | `fc8b325b6bc2` | 2024-07-17 | 2024-05-15 | 2026 sí; sin texto posterior en el cuerpo |
| Cataluña | Decreto Legislativo 1/2024, de 12 de marzo, libro sexto del Código tributario de Catalunya | `BOE-A-2024-6951` | `af00db0c3136` | 2026-11-19 | 2027-02-01 | **incluye redacción de 2027**: derogación del art. 684-2 con efectos 1-2-2027 (Ley 11/2026); el IRPF de 2026 no cambia |
| Extremadura | Decreto Legislativo 1/2018, de 10 de abril, texto refundido de tributos cedidos por el Estado | `BOE-A-2018-8159` | `63d32a0bcea7` | 2026-11-12 | 2026-08-05 | 2026 sí; sin texto posterior en el cuerpo |
| Galicia | Decreto Legislativo 1/2011, de 28 de julio, texto refundido de tributos cedidos por el Estado | `BOE-A-2011-18161` | `0cf377100bb1` | 2026-05-04 | 2026-03-27 | 2026 sí; sin texto posterior en el cuerpo |
| Madrid | Decreto Legislativo 1/2010, de 21 de octubre, texto refundido de tributos cedidos por el Estado | `BOCM-m-2010-90068` | `3541f55f01fc` | 2026-08-31 | 2026-07-11 | 2026 sí; sin texto posterior en el cuerpo |
| Murcia | Decreto Legislativo 1/2010, de 5 de noviembre, texto refundido de tributos cedidos | `BOE-A-2011-10542` | `902fb303105f` | 2026-03-17 | 2025-07-25 | 2026 sí; sin texto posterior en el cuerpo |
| La Rioja | Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones legales en materia de impuestos propios y tributos cedidos | `BOE-A-2017-13750` | `6342b51e829d` | 2026-10-29 | 2026-10-29 | 2026 sí; sin texto posterior en el cuerpo |
| Comunitat Valenciana | Ley 13/1997, de 23 de diciembre, por la que se regula el tramo autonómico del IRPF y restantes tributos cedidos | `BOE-A-1998-8202` | `fe91e63d3118` | 2026-09-18 | 2026-08-11 | **el cuerpo es la redacción de 2026 y lleva la de 2027 como nota citada** (ver abajo) |

### Desviaciones respecto de los identificadores del backlog

- **Castilla-La Mancha.** El backlog apuntaba a la Ley 18/2010, de 29 de diciembre, por la que se
  aprueba la escala autonómica del IRPF (`BOE-A-2011-2756`). Esa ley está **derogada** desde el
  1 de enero de 2015 por la Ley 9/2014, de 4 de diciembre, y legalize-es la marca
  `status: "repealed"`: no sirve. La escala vigente está en el **art. 13 bis de la Ley 8/2013, de
  21 de noviembre, de Medidas Tributarias de Castilla-La Mancha** (`BOE-A-2014-1368`, `in_force`,
  última consolidación de 2026-03-31), que es lo que se fija.
- **Comunitat Valenciana.** El cuerpo del art. 2 de la Ley 13/1997 es la escala de 2026 (tipos del
  8,8 % al 29,35 %, según el art. 18 de la Ley 5/2026); la escala de 2027 (del 8,7 % al 29,25 %,
  disposición transitoria 3.ª de la misma Ley 5/2026) aparece en el fichero como nota
  «Téngase en cuenta» con el texto citado. **No se puede aislar una instantánea `pre2027`**: las dos
  redacciones entraron en el mismo commit (`fe91e63d3118`), así que el commit anterior es la
  redacción de 2025 y no la de 2026. Quien cite el art. 2 tiene que usar la escala del cuerpo, no la
  de la nota.

## Vigencia 2026 frente a redacción 2027: método y resultado

Mismo criterio que en la Oleada 1, aplicado a las 15 normas autonómicas y a las 6 auxiliares:

1. Se mira el `Effective-Date` del último commit que tocó cada fichero en legalize-es. Si es
   posterior al 2026-12-31, el cuerpo incluye texto que no está en vigor durante 2026.
2. Se buscan en el cuerpo las notas de consolidación con efectos en 2027 (`grep` de «efectos …
   de 2027» y de «desde el 1 de enero de 2027»), para no fiarse solo del frontmatter.
3. Si aparece texto con efectos 2027, se decide si afecta al IRPF y si existe un commit que aísle la
   redacción de 2026 (el padre inmediato de la reforma).

Resultado: **13 de las 15** normas autonómicas se fijan con su redacción de 2026 sin más.
Solo dos llevan texto de 2027 en el fichero, ninguna en la escala del IRPF de 2026:

| Norma | Texto con efectos 2027 en el fichero | ¿Instantánea `pre2027`? |
| :--- | :--- | :--- |
| Cataluña (`BOE-A-2024-6951`) | Derogación del art. 684-2 y añadidos de la Ley 11/2026 con efectos 1-2-2027; las deducciones del IRPF catalán añadidas por esa ley (arts. 612-13 a 612-15) sí están en el cuerpo y rigen desde 2026-07-14 | No: la única diferencia del commit de 2027 es el art. 684-2 (no IRPF) y el commit padre ya no aislaría nada que interese |
| Comunitat Valenciana (`BOE-A-1998-8202`) | Escala del IRPF de 2027 y otras redacciones de 1-6-2027, como notas citadas | No: misma ley y mismo commit que la redacción de 2026 (Ley 5/2026) |

En las 13 restantes el `Effective-Date` más reciente es de 2026 o anterior y no hay ninguna nota con
efectos 2027 (las coincidencias de `2027` en `BOE-A-2014-6925` son parte del identificador
`BOE-A-2022-20278`, no fechas de efectos).

Deuda para `F3-05`: en Cataluña y en la Comunitat Valenciana la redacción de 2027 no se puede
detectar con `check_legal_text.py`, porque en el primer caso el commit de 2027 solo cambia un
precepto ajeno al IRPF y en el segundo las dos redacciones comparten commit. El texto de 2027 de la
Comunitat Valenciana va en una nota «Téngase en cuenta» con la redacción citada completa, así que
conviene que la comprobación marque como sospechosa cualquier línea que aparezca **dentro** de una
nota de ese tipo, además de las que solo existan en el fichero vigente.

## Lo que legalize-es no tiene (y por tanto no se fija)

- **Ley 9/2008, de 4 de diciembre, de medidas en materia de tributos cedidos de Castilla-La Mancha**:
  no está en el repositorio. La cita su propia Ley 2/2012 (`BOE-A-2012-10757`) y la Ley 18/2010 la
  nombra con el id `BOE-A-2009-8667`, pero ni ese fichero ni ningún otro de `es-cm/` de 2009
  corresponde a ella. Consecuencia: las **deducciones autonómicas** de Castilla-La Mancha no se
  pueden citar todavía; la escala, el mínimo por descendientes y los demás preceptos del art. 13 bis
  sí, porque viven en la Ley 8/2013.
- **Los cuatro regímenes forales** (Navarra, Bizkaia, Gipuzkoa y Álava) están en legalize-es
  (`es-nc/`, `es-pv/`), pero quedan **fuera del Alcance A** por decisión cerrada: ticket dedicado
  justo antes de la Oleada 2C.
- **Normas sin cuerpo consolidado.** legalize-es publica algunos actos como `as_enacted` (el texto
  original, sin reformas incorporadas). Hoy afecta a la Orden HFP/792/2023, ya comentada arriba.

## Coste de la comprobación de texto legal

`scripts/check_legal_text.py` indexa un párrafo por línea de cada fichero del MANIFEST, así que su
coste crece con `sources/`. Medido en este worktree el 2026-12-10, con el mismo módulo de la
Oleada 1:

| Estado de `sources/` | Ficheros | Tiempo | Pico de memoria |
| :--- | :--- | :--- | :--- |
| Antes de la Fase III (LIRPF, RIRPF y sus dos `pre2027`) | 4 | 4,3 s | 61 MB |
| Después (más 6 auxiliares, 15 autonómicas y la instantánea de 2012) | 26 | 4,5-4,8 s (7,0 s la primera pasada, con la caché fría) | 172 MB |

El tiempo apenas se mueve —el índice invertido por palabra descarta candidatos antes de comparar y
solo se recorre lo que el módulo cita— pero el pico de memoria se multiplica por casi tres, porque
el índice guarda una entrada por línea de cada norma fijada. `F3-05` debería volver a medirlo al
enganchar `sources/ccaa/` y `sources/aux/` en `check_contracts.py` y decidir si conviene cachear el
índice, acotarlo por norma o filtrar por palabras poco frecuentes.

## Licencia y atribución

Datos reutilizados del BOE conforme a la Resolución de 27 de junio de 2024. Texto consolidado
de carácter meramente informativo. Atribución: Agencia Estatal Boletín Oficial del Estado
(https://www.boe.es).
