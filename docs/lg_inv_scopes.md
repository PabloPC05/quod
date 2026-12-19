# Cruce de scopes y unidades normativas (`scripts/lg_inv_scopes.py`, línea INV19)

`scripts/lg_inv_scopes.py` cruza tres inventarios que hasta ahora se leían por separado —el índice de
símbolos, el código Catala real y los preceptos fijados en `sources/`— y **separa tres ejes que no son
lo mismo**:

| Eje | Qué afirma | De dónde sale | Qué **no** demuestra |
| :--- | :--- | :--- | :--- |
| `cita` | el módulo menciona el precepto y la cita se resuelve a una norma fijada | aristas `cita` del grafo de `lg_grafo.py` | que el scope implemente ese precepto |
| `implementacion` | el scope tiene cuerpo en el código (`scope X:` con reglas `definition`) | `src/…catala_en.md` | que el cuerpo sea correcto |
| `validacion` | hay fila de `docs/COVERAGE.md` **que nombra ese artículo** (el test se informa al lado, no se suma) | `docs/COVERAGE.md` y aristas `cubre` | que la AEAT lo haya validado |

Ningún total de este script suma los tres ejes en un «cubierto». Un vínculo con `cita` y sin
`implementacion` es una promesa; con `implementacion` y sin `cita`, un scope huérfano de norma; con los
dos y sin `validacion`, código sin puerta. El nivel de cada vínculo se publica con ese nombre
(`cita`, `cita_cuerpo`, `cita_cuerpo_validacion`).

No se reimplementa nada de la línea LG19: el registro de fuentes, el índice de `src/` y la resolución
de citas son los de `normative_impact.py` y `lg_grafo.py`. No edita `sources/` ni `src/`, no modela
Derecho y no sustituye a la revisión del rol 3 (`AGENTS.md` §2).

## Estado del repositorio al escribir esto (2026-12-19)

Reproducible con `python3 scripts/lg_inv_scopes.py medir --summary` (≈60–100 s en frío; el grafo de
la línea LG19 se construye entero).

| Magnitud | Total |
| :--- | ---: |
| Scopes declarados en el código | 798 |
| Scopes en `docs/SYMBOLS_INDEX.md` | 798 |
| Con cuerpo (`scope` con reglas) | 720 |
| Declarados sin cuerpo (esqueleto) | 78 |
| Con cita resuelta a una unidad | 712 |
| Sin cita propia y con unidad heredada de sus sub-scopes | 0 |
| Sin ninguna unidad (ni propia ni heredada) | 86 |
| Con test que los ejercita | 653 |
| Módulos de `src/` sin registrar en `clerk.toml` | 0 |

| Vínculos scope ↔ unidad | Total |
| :--- | ---: |
| Vínculos (pares distintos) | 1 865 |
| Ocurrencias de cita que los sostienen | 4 803 |
| Nivel `cita` (sin cuerpo) | 112 |
| Nivel `cita_cuerpo` (sin validación) | 1 699 |
| Nivel `cita_cuerpo_validacion` | 54 |
| Con revisión pedida | 269 |
| Sin test que los ejercite | 112 |

| Clase | Eventos |
| :--- | ---: |
| Huérfano `scope_sin_cuerpo` | 78 |
| Huérfano `scope_sin_unidad` | 86 |
| Huérfano `unidad_sin_scope` (LIRPF) | 98 |
| Ambigüedad `cita_sin_resolver` | 863 |
| Ambigüedad `misma_clave_en_dos_normas` | 68 |

El cruce recorre 44 fuentes fijadas (40 normas canónicas, 6 979 preceptos), 402 filas de cobertura
(381 módulos) y el grafo de 29 617 aristas con 6 819 vínculos que `lg_grafo.py` deja sin resolver. Una
pasada emite 3 118 eventos: 1 865 de vínculo, 931 de ambigüedad, 262 de huérfano, 59 de medición y 1 de
resumen.

## Contrato de eventos de la línea INV19

`run(root: pathlib.Path, events: list[dict]) -> list[dict]`, offline y determinista. Los ocho campos son
los del evento LG19:

| Campo | Contenido |
| :--- | :--- |
| `kind` | `"inv_scopes"` |
| `boe_id` | identificador BOE de la fuente de la unidad, o `null` |
| `article` | precepto **sin** la norma (`art-24`, `da-61`), o `null` |
| `tax_year` | ejercicio de la fuente (`int`) o `null` |
| `source_commit` | commit fijado de la fuente en `sources/MANIFEST.json`, o `null` |
| `evidence` | cadenas `fichero:línea …` con el hecho que sostiene el evento |
| `review_required` | `true` si falta cuerpo, falta fila de cobertura o la cita pide revisión |
| `payload` | objeto; `payload.tipo` dice qué es |

`payload.tipo`:

| `tipo` | `payload` |
| :--- | :--- |
| `vinculo` | `source_id`, `norma`, `unit_path`, `unidad`, `scope`, `module`, `file`, `nivel`, `cita` (`modo`, `confianza`, `apariciones`, `apartado_estado`), `implementacion` (`cuerpo`, `reglas`, `linea`), `validacion` (`estado_unidad`, `estado_modulo`, `tests`) |
| `huerfano` | `clase`, `scope`, `file`, `linea`, `unidad`, `detalle`, más `source_id` y `unit_path` |
| `ambiguo` | lo mismo que `huerfano`, con la clase de la ambigüedad |
| `medicion` | `seccion`, `metrica`, `valor` (y `norma` en el bloque de IRPF) |
| `resumen` | `schema`, `metricas`, `eventos_de_entrada` |

Dos claves del `payload` merecen decirse:

- **`source_id` es la fuente que resolvió la cita, instantánea incluida**; `payload.norma` es la norma
  canónica (`snapshot_of`), y es la que agrupa las métricas. Un `art. 24` de la LIRPF citado contra
  `LIRPF_35_2006_PRE2027_A` cuenta una vez para `LIRPF_35_2006`, no dos.
- **`unit_path` es la lista de apartados y letras** de la cita: `art. 24.1.a` → `["1", "a"]`, `art. 25`
  → `[]`, `art. 101.11` → `["11"]`. El grafo de LG19 solo conserva el primer segmento en `apartado`; la
  letra se recupera del texto literal de la cita con el mismo analizador de `normative_impact.py`, sin
  volver a resolverla.

La historia de entrada se acepta por contrato y **no se lee**: esta etapa mide el corpus del
repositorio, no encadena cambios. `payload.eventos_de_entrada` dice cuántos llegaron, para que el
integrador lo pueda comprobar.

## Cómo se hace el cruce

### Índice de símbolos

Se lee la tabla alfabética de `docs/SYMBOLS_INDEX.md` (`| \`Scope\` | scope | \`Módulo\` | \`ruta\` |`) y
el total que el propio fichero declara. Las filas `structure` y `enumeration` no son scopes. Si el
total del encabezado no casa con sus filas, o un módulo aparece en dos rutas, se anota un aviso: el
cruce sigue y lo dice, no lo tapa.

### Código real

Del índice de `lg_grafo.py`/`normative_impact.py` sale la lista de `declaration scope`; del texto del
módulo sale lo que ese índice no guarda:

| Lo que se lee | Dónde | Para qué |
| :--- | :--- | :--- |
| `declaration scope X:` | bloque `catala-metadata` | el scope existe y está declarado |
| `scope X:` | bloque `catala` | el scope tiene cuerpo |
| `definition y …` | dentro del cuerpo | el cuerpo tiene reglas |
| `campo scope Modulo.Scope` | `catala-metadata` | el scope se compone de otros (herencia) |

Estados de cuerpo: `implementado`, `cuerpo_sin_reglas`, `declarado_sin_cuerpo` y
`cuerpo_sin_declaracion` (un `scope X:` sin su `declaration`, que es un fallo del módulo).

### Unidades normativas

La unidad es un precepto de una fuente fijada: `LIRPF_35_2006#art-24` más su `unit_path`. Las claves
las produce el analizador de `normative_impact.py`, así que el vocabulario es el del BOE consolidado
(artículos, disposiciones adicionales, transitorias, derogatorias y finales; `bis`, `ter`, `quater`).

### Validación

`docs/COVERAGE.md` tiene dos formas de tabla y las dos se leen:

| Forma | Estado por unidad | Estado de módulo |
| :--- | :--- | :--- |
| `| Norma | Artículo | Descripción | Módulo | Estado |` | sí: el artículo se abre con el analizador de citas (`Arts. 22–24` → `art-22`, `art-23`, `art-24`) | sí |
| `| Ticket | Módulo Catala | Archivo | Estado |` (esqueletos) | **no**: la fila no nombra artículos | sí |

Esa diferencia es la que hace honesto el eje: **el estado de un módulo no se extrapola a sus
artículos**. Hoy solo la tabla de la Oleada 1 nombra artículos (81 pares ruta↔precepto con estado); por
eso 1 811 de los 1 865 vínculos salen «sin validación», y eso significa «no hay fila que lo valide»,
no «la validación ha fallado».

## Vínculos comprobables

Un vínculo es comprobable cuando las tres cosas se pueden ir a mirar: la cita con su línea, el cuerpo
del scope con la suya y la fila de cobertura con su estado. Ejemplo del corpus actual
(`python3 scripts/lg_inv_scopes.py cruzar --max-events 1` da esta forma):

```
kind: inv_scopes
article: art-11        boe_id: BOE-A-2021-17915     tax_year: 2026
source_commit: feeb17585f1e3df312b83aae43ad8f81ce6f41f2
evidence: src/ccaa/2026/andalucia/andalucia_birth_and_adoption_deductions.catala_en.md:22
          cita «Art. 11.1» (fuente_unica_del_precepto)
payload:  tipo=vinculo  source_id=CCAA_ANDALUCIA  unit_path=["1"]  norma=CCAA_ANDALUCIA
          scope=Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
          nivel=cita_cuerpo
          cita: modo=fuente_unica_del_precepto  apartado_estado=existe  apariciones=2
          implementacion: cuerpo=implementado  reglas=5  linea=21
          validacion: estado_unidad=[]  estado_modulo=[auditado]  tests=[2 ficheros]
```

Cómo se resolvieron los 1 865 vínculos, por modo de `lg_grafo.py`:

| Modo | Vínculos |
| :--- | ---: |
| `fuente_unica_del_precepto` | 932 |
| `alias` | 770 |
| `norma_en_la_seccion` | 70 |
| `ambito_del_modulo` | 57 |
| `precepto_transcrito` | 31 |
| `apartado_en_el_texto` | 5 |

Además hay **5 399 citas a nivel de módulo** (pares fichero↔unidad citados antes de la primera
declaración): se cuentan aparte y **no se atribuyen a ningún scope**, porque el módulo no dice cuál lo
implementa.

## Huérfanos

Seis clases, todas comprobables en el diff o en el fichero:

| Clase | Qué es | Ahora |
| :--- | :--- | ---: |
| `scope_sin_cuerpo` | `declaration scope` sin bloque `scope` con reglas | 78 |
| `scope_sin_reglas` | bloque `scope` sin ninguna `definition` | 0 |
| `scope_sin_unidad` | ni cita propia ni unidad heredada de sus sub-scopes | 86 |
| `scope_fuera_del_indice` | existe en el código y no en `docs/SYMBOLS_INDEX.md` | 0 |
| `scope_fantasma_en_el_indice` | el índice lo publica y el código no lo declara | 0 |
| `modulo_sin_registro` | el módulo no está en los `modules` de `clerk.toml` | 0 |
| `unidad_sin_scope` | precepto fijado que ningún scope cita (medido sobre las fuentes pedidas) | 98 |
| `cuerpo_sin_declaracion` | `scope X:` sin su `declaration scope` | 0 |
| `scope_desconocido` | una cita apunta a un scope que no existe | 0 |

El índice y el código están en paz (798 = 798, cero fantasma, cero fuera del índice) y todos los
módulos están cableados en `clerk.toml`. Los dos huérfanos que existen son de fondo:

- **78 esqueletos**: módulos con la `catala-metadata` congelada y sin cuerpo, por ejemplo
  `Valencia_tax_liability.ValenciaTaxLiability` y los cuatro scopes de ISD de Madrid
  (`IsdMadridCashDonationReduction`, `IsdMadridInterVivosBonification`, …).
- **86 scopes sin norma propia ni heredada**, por ejemplo `GaliciaPersonalAndFamilyAllowance`,
  `AndaluciaPersonalAndFamilyAllowance` y `Fiscal_math.ProgressiveScale`. Los dos primeros suman
  importes que reciben por `input` (no componen sub-scopes), así que no citan precepto; el tercero es
  infraestructura aritmética. El cruce no los llama «no conformes»: los llama «sin norma que auditar».

**Herencia de unidades.** 15 scopes del corpus heredan 80 unidades de los sub-scopes que componen
(`AndaluciaTaxLiability`, `CastileAndLeonTaxLiability`, …). La herencia es transitiva, corta los ciclos
con un conjunto de visitados y se informa **aparte**: heredar no es citar, y no se emite como vínculo
propio. Hoy no hay ningún scope cuya única norma sea heredada (`con_unidad_heredada` = 0), así que los
86 de arriba no se rescatan por esta vía.

## Ambigüedades

| Clase | Qué es | Ahora |
| :--- | :--- | ---: |
| `cita_sin_resolver` | una cita de un módulo que no se puede atribuir a una norma (`fuente_ambigua`, `sin_fuente`, `evidencia_en_conflicto`), con el scope que la contiene | 863 |
| `misma_clave_en_dos_normas` | un mismo scope cita la misma clave y la atribución cae en dos normas distintas | 68 |
| `cobertura_divergente` | `docs/COVERAGE.md` declara dos estados distintos para la misma ruta y precepto | 0 |

Ejemplos reales:

- `src/lirpf/2026/business_direct_estimation.catala_en.md:83`, «artículo 16.2»: el apartado solo existe
  en la LIRPF y la sección presenta el RIRPF. `lg_grafo.py` la deja sin resolver
  (`evidencia_en_conflicto`) y el cruce informa el scope que la contiene sin elegir norma.
- `src/lgt/2026/lgt_voluntary_period_deadlines.catala_en.md:101`, «art. 62.2»: el precepto transcrito es
  de la LGT y la sección nombra el Reglamento General de Recaudación.
- **68 scopes de comunidades autónomas** citan un artículo que existe en la ley autonómica y en la
  LIRPF (por ejemplo `Andalucia_care_deductions.AndaluciaDisabledPersonAssistanceDeduction` con el
  `art. 18`, o `Andalucia_housing_deductions.AndaluciaPrimaryResidenceInvestmentDeduction` con el
  `art. 9`): la atribución del mismo precepto cae en `CCAA_ANDALUCIA#art-18` y en `LIRPF_35_2006#art-18`.
  No se desempata: se publica.

Las citas sin resolver de un **test** o de un ADR **no** son ambigüedades de scope: se quedan en
`lg_grafo.py` (`graph.unresolved`, 6 819 en total), porque un fichero de tests no declara scopes.

## Métricas IRPF

El cruce mide por defecto las unidades de la LIRPF (`--fuente` lo cambia y es repetible):

| Norma | Preceptos | Con scope | Sin scope | Scopes con unidad | Vínculos | Con cuerpo | Validados |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `LIRPF_35_2006` (BOE-A-2006-20764, 2026, `688dc20…`) | 227 | 129 | 98 | 179 | 634 | 626 | 48 |

Lectura de esas cifras:

- **El 57 % de los preceptos de la LIRPF tiene algún scope que lo cita** (129 de 227) y 101 módulos
  citan la norma. Los 634 vínculos se reparten en 8 de nivel `cita`, 578 `cita_cuerpo` y 48
  `cita_cuerpo_validacion`: el cuerpo está en el 99 %, la validación por artículo en el 7,6 %.
- **98 preceptos de la LIRPF no los cita ningún scope**: por ejemplo `art-40`, `art-94`, `art-98`,
  `art-61-bis`, `art-80-bis`, `art-95-bis`, `art-95-ter` y las disposiciones adicionales `DA 1`,
  `DA 12`, `DA 13`, `DA 14` y `DA 16`. Están fijadas en `sources/` (con su commit) y sin modelo.
- La LIRPF se cita contra tres entradas del `MANIFEST` (`LIRPF_35_2006`, su instantánea `pre2027` del
  art. 24/85/101.11 y la histórica `pre2013`); agrupadas por `snapshot_of`/`historical_of`, el art. 24
  cuenta una vez.
- **Las filas con rango se abren**: `Arts. 22–24` da estado a `art-22`, `art-23` y `art-24`, y sin
  abrirlas se perdería la mayor parte de la cobertura por unidad del corpus (diez de las veintidós
  filas de la Oleada 1 usan rango, y la del art. 24 no lo nombra suelto). Hoy no hay ninguna ruta con
  dos estados distintos para el mismo precepto (`cobertura_divergente` = 0); el mecanismo está fijado
  en los tests con un caso sintético.
- En todo el corpus, **54 vínculos tienen fila que los valide**: 48 de la LIRPF y 6 del RIRPF (la fila
  de retenciones nombra a la vez «Arts. 99–101 LIRPF; 74–112 RIRPF» y esas claves son del reglamento).
  El resto de los 1 865 vínculos no tiene fila por artículo, solo estado de módulo.

## Comandos

```bash
python3 scripts/lg_inv_scopes.py cruzar                    # JSON con todos los eventos del cruce
python3 scripts/lg_inv_scopes.py cruzar --max-events 50     # recorte del JSON, declarado
python3 scripts/lg_inv_scopes.py cruzar --summary           # el cruce en Markdown
python3 scripts/lg_inv_scopes.py medir                      # métricas por eje, en JSON
python3 scripts/lg_inv_scopes.py medir --summary            # las métricas, en Markdown
python3 scripts/lg_inv_scopes.py medir --fuente LIRPF_35_2006 --fuente RIRPF_439_2007
python3 scripts/lg_inv_scopes.py cruzar --strict            # sale 1 si hay huérfanos o ambigüedades
```

`--root` apunta a otro checkout (los tests lo usan) y `--cache` reutiliza `_target/lg_inv_scopes/`
(estado derivado, ya ignorado por git; sin `--cache` no se escribe nada). Códigos de salida: `0`
correcto, `1` con `--strict` y algún huérfano o ambigüedad, `2` error de uso de `argparse`.

## Límites conocidos

- **Citar no es implementar, implementar no es validar.** El cruce mide las tres cosas por separado y no
  demuestra que un cuerpo sea correcto, ni que la redacción sea la vigente, ni que la AEAT haya
  validado nada: eso es la revisión del rol 3 (`AGENTS.md` §2) y la Wave Gate (§3).
- **Una fila que mezcla dos normas** (`| LIRPF / RIRPF | … |`) atribuye sus claves al módulo por
  número, sin mirar la norma: si las dos normas compartieran número (un `art. 4` de cada una) el estado
  se leería para las dos. Hoy no pasa (las claves en juego son 74 a 120 del RIRPF y 99 a 101 de la
  LIRPF), pero es un límite de la tabla de cobertura, no del script.
- **La validación por unidad casi no existe en el corpus.** Solo la tabla de la Oleada 1 de
  `docs/COVERAGE.md` nombra el artículo (81 pares ruta↔precepto con estado); las demás tablas dan
  estado de módulo. Un `cita_cuerpo` sin validación dice «no hay fila que lo valide», no «falló».
- **Un estado de módulo no se extrapola a sus artículos.** Es la decisión que hace que 1 811 vínculos
  salgan sin validación; heredarla daría una cifra bonita y falsa.
- **Las citas de cabecera no se atribuyen.** 5 399 pares fichero↔unidad se citan antes de la primera
  declaración: cuentan como cita del módulo, no del scope. Un scope «sin unidad» puede estar descrito
  en la cabecera de su módulo; el cruce no lo adivina.
- **`unidad_sin_scope` solo se mide sobre las fuentes pedidas** (por defecto la LIRPF). No es una
  afirmación de cobertura sobre las 40 normas: 6 979 preceptos están fijados y medir los 44 ficheros en
  cada pasada multiplicaría los eventos sin aportar al ticket.
- **El `unit_path` llega hasta donde la cita lo dice.** Si el texto de la cita no se puede reanalizar,
  se queda en el primer segmento que el grafo ya conocía: nunca se inventa la letra.
- **La herencia es de composición, no de vocabulario.** Un scope que usa `Fiscal_types.money` no hereda
  nada; solo cuenta `campo scope Modulo.Scope`. Un scope que recibe importes por `input` no hereda.
- **Los ordinales no interpretables y los preceptos de otra norma** (`precepto_no_indexado`,
  2 285 en el corpus) no son ambigüedades de scope: el cruce solo informa `fuente_ambigua`,
  `sin_fuente` y `evidencia_en_conflicto`. El resto se queda donde `lg_grafo.py` lo deja.
- **Rendimiento**: 60–100 s en frío (el grafo de LG19 es el coste), 3 118 eventos por pasada. No está
  enganchado a `check_repo.py`: es una herramienta de auditoría, no una puerta.
- **Nada de esto se commitea como estado**: sin caché no escribe nada; con `--cache` escribe en
  `_target/lg_inv_scopes/`. La versión de verdad es el commit de legalize-es y el SHA-256 del
  `MANIFEST`.

## Tests

```bash
python3 tests/normative/test_lg_inv_scopes.py                        # 63 tests, sin red y sin Catala
python3 -m unittest discover -s tests/normative -p "test_lg_*.py"    # la línea entera
```

Construyen un repo mínimo con dos normas y una instantánea `use_for`, cinco módulos (uno con cuerpo y
cita, uno esqueleto, uno con dos lecturas del mismo precepto, uno con una cita indecidible y uno
agregador con un ciclo de sub-scopes), dos ficheros de test, un `MANIFEST`, un `clerk.toml`, un índice
con un scope fantasma y una cobertura con fila de artículo, fila de esqueleto y rangos. Fijan: la
lectura de cada formato, los cuatro estados de cuerpo, la resolución por instantánea y el agrupamiento por norma
canónica, el `unit_path` con letra, los tres niveles sin sumarse, la validación que no se hereda del
módulo, las seis clases de huérfano, las tres de ambigüedad, la herencia de sub-scopes con ciclo, el
contrato de eventos (`null` donde falta el dato, `article` sin norma, evidencia con fichero:línea), la
determinación, la no mutación de la entrada y los códigos y recortes de la CLI.
