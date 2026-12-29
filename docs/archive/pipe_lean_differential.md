# IR de `lean-ley-espanola` para los Planners y oráculo diferencial automático

> **Experimento archivado.** Los comandos y las cifras corresponden al
> [árbol del ensayo](https://github.com/PabloPC05/quod/tree/731e4e58af828eaa79c069aa2dd43c69f074fb53).
> La [auditoría del 14 de diciembre](../AUDIT_2026-12-14.md) recoge la decisión de excluir Lean
> como oráculo. Las cinco comprobaciones de importes de Quod para `W2-GA-03` y `W2-GA-04` se
> ejecutan en [las pruebas del motor](../../tests/engine/test_irpf_ccaa_deductions.py) con Python y C.

Rama `feat/pipe-lean-differential`. Todo lo que hay aquí vive en `scripts/` y `tests/`: no se ha
tocado `src/`, `clerk.toml`, `docs/wave2_backlog/` ni el backlog. No hay push ni PR.

Clon de referencia de `PabloPC05/lean-ley-espanola`: commit
`0098f402b8937cf627d48d6c9c74fee1de94a5a4` (`--depth 1`, en un `mktemp -d` fuera del repositorio).

| Pieza | Qué hace |
| :--- | :--- |
| [`scripts/extract_lean_ir.py`](https://github.com/PabloPC05/quod/blob/731e4e58af828eaa79c069aa2dd43c69f074fb53/scripts/extract_lean_ir.py) | Lee los módulos Lean y escribe la IR en JSON (escalas, parametrizaciones, `Criterios`, notas jurídicas, mapa de artículos) o los avisos del Planner (`--planner-hints`). |
| [`scripts/tests/test_extract_lean_ir.py`](https://github.com/PabloPC05/quod/blob/731e4e58af828eaa79c069aa2dd43c69f074fb53/scripts/tests/test_extract_lean_ir.py) | 32 casos sobre un repositorio Lean mínimo montado en un directorio temporal: sin red, sin clon, sin `clerk`. |
| [`tests/differential/test_lean_differential.py`](https://github.com/PabloPC05/quod/blob/731e4e58af828eaa79c069aa2dd43c69f074fb53/tests/differential/test_lean_differential.py) | 39 casos de pytest que cruzan Galicia y Madrid contra `_target/python` y clasifican cada diferencia. |
| [`tests/differential/README.md`](https://github.com/PabloPC05/quod/blob/731e4e58af828eaa79c069aa2dd43c69f074fb53/tests/differential/README.md) | Cómo se ejecuta el cruce y qué significa cada clase. |

Reproducción completa:

```bash
TMPD=$(mktemp -d) && git clone --depth 1 https://github.com/PabloPC05/lean-ley-espanola.git \
    "$TMPD/lean-ley-espanola"

python3 scripts/extract_lean_ir.py --lean-repo "$TMPD/lean-ley-espanola" --out /tmp/lean_ir.json
python3 scripts/extract_lean_ir.py --lean-repo "$TMPD/lean-ley-espanola" \
    --planner-hints --ccaa galicia

python3 -m unittest discover -s scripts/tests -v
LD_LIBRARY_PATH= nix develop --command clerk build
QUOD_LEAN_REPO="$TMPD/lean-ley-espanola" python3 -m pytest tests/differential -v
```

---

## 1. La IR: qué se extrae, con qué volumen

Una sola pasada por los 22 módulos de `LeyEspanola/Territorial/` más
`LeyEspanola/IRPF/Minimos.lean` (23 módulos) produce, sobre ese commit:

| Activo | Volumen real | De dónde sale |
| :--- | ---: | :--- |
| Tablas de escala | **19** | 16 `List TramoEscala` del IRPF autonómico, la `List Tramo` del IP valenciano y 2 `List TramoPorBaseImponible` de las deducciones de Murcia |
| Parametrizaciones | **93** (+3 registros de prueba del módulo foral, marcados `prueba: true`) | `def <nombre> : Parametros…` |
| · IRPF | 28 | 18 `ParametrosIRPFAutonomico` y 10 `ParametrosDeduccionesCCAA` |
| · ITPAJD | 15 | 5 + 10 `ParametrosITPAJDAutonomico` |
| · ISD | 22 | 12 `ParametrosISD` y 10 `ParametrosISDResto` |
| · IP | 19 | 9 `ParametrosIP` y 10 `ParametrosIPResto` |
| · Foral | 5 | `ParametrosForales` (Concierto y Convenio) |
| · Otros | 4 | 2 `ParametrosAlquiler` (Cataluña) y 2 `ParametrosIS` (foral) |
| Comunidades del IRPF | **15** | Madrid, Galicia, Cataluña, Andalucía, Valencia, Aragón, Asturias, Cantabria, Castilla y León, La Rioja, Baleares, Canarias, Castilla-La Mancha, Extremadura, Murcia |
| `structure Criterios` | **30** bifurcaciones | todas con `Caso:` y `Fuente:` |
| Notas jurídicas | **279** | 140 `Interpretación`, 124 `Simplificación`, 9 `Laguna`, 4 `Duda`, 1 `Advertencia`, 1 `Fricción` |
| · con `Caso:` | 276 | |
| · con `Fuente:` | 270 | |
| · con URL o huella oficial | 122 | AEAT, ATRIGA, ATC, BOE-A, BOCM, DOGC, DOGV… |
| Artículos formalizados | **167** | citas de notas y criterios |
| Artículos no formalizados | **48** | lista «No formalizado» de 35 entradas, con su motivo |
| Tamaño del JSON | 785 KB | `indent=2`, `sort_keys=True` |

Las **18 parametrizaciones del IRPF sobre 15 comunidades** son el dato que perseguía el encargo:
cinco en `IRPFAutonomico.lean`, seis en `IRPFAutonomicoNorte.lean` (Asturias aparece dos veces: la
normal y la que usa los mínimos estatales), cinco en `IRPFAutonomicoSurEspanaInsular.lean` y dos
variantes de 2025 en `MinimosIRPFGalicia.lean` y `MinimosIRPFMadrid.lean`.

### 1.a Las dos formas de parametrización, y por qué hacía falta una rama nueva

El Spike B solo leía el IRPF autonómico, que el repositorio escribe como **literal de registro**:

```lean
def parametrosMadrid : ParametrosIRPFAutonomico :=
  { comunidad := .madrid
    ejercicio := 2025
    minimoContribuyente := eurosConCentimos 5956 65
    escalaGeneral := escalaAutonomicaMadrid … }
```

El ITPAJD, el ISD y el IP —las Oleadas 4 a 6— usan **instancia de estructura**, sin llaves:

```lean
def galicia : ParametrosITPAJDAutonomico where
  comunidad := .galicia
  tipoGeneralTPO := .fijo 800
  tiposReducidosViviendaHabitual :=
    [{ colectivo := .joven, tipo := .fijo 300, valorMaximoDelInmueble := some (euros 240000) }]
  tipoGeneralAJD := 150
```

Sin esa segunda rama, 73 de las 93 parametrizaciones no se extraían. El analizador que la cubre es
el mismo para las dos formas y reconoce listas `[…]`, tuplas `⟨a, b, c⟩`, registros separados por
coma o por salto de línea, la actualización `{ base with … }` (los dos `parametros…2025` gallegos y
madrileños), `some`/`none`, los cuatro constructores de importe (`euros`, `eurosInt`,
`eurosConCentimos`, `eurosC`) y los nombres de constructor (`.fijo`, `.madrid`).

Tres decisiones del analizador que conviene conocer:

1. **Los importes salen en céntimos** (`{"importe_centimos": 24000000}`), y los tipos de tramo en
   **puntos básicos** (`800` = 8,00 %). Un literal sin constructor se deja como entero y se
   interpreta según el campo: en la tabla del IP, `cuotaAcumulada := 0` son céntimos y
   `tipoRestoPB := 25` son puntos básicos.
2. **Las referencias a otras definiciones no se resuelven a ciegas**: `incrementoMayorDe65 :=
   LeyEspanola.IRPF.Minimos.incrementoMayorDe65` se guarda como `{"referencia": …}` y se lista en
   `referencias`, para que el Planner sepa qué seguir (ADR 003 §4.2: no se inventa una cifra).
3. **Las cuantías escritas con operadores infijos no se evalúan**: la de Canarias
   (`diezPorCientoMas (importeGeneralArt57 + incrementoMayorDe65) - importeGeneralArt57`) se
   transcribe como `{"expresion": …}`. La IR no es un intérprete de Lean y prefiere enseñar la
   fórmula a adivinarla; la parametrización no se pierde.

### 1.b Determinismo

Dos ejecuciones sobre el mismo commit producen el mismo fichero byte a byte (`cmp` idéntico): los
módulos se recorren en orden alfabético, las listas conservan el orden de declaración, los
diccionarios se serializan con `sort_keys=True` y no hay marcas de tiempo ni rutas absolutas en el
JSON (`meta.commit` es el único dato del entorno). El único campo que no es reproducible entre
commits distintos es justamente ese.

### 1.c Lo que la IR no es

No es fuente legal y no sustituye al BOE. Transcribe lo que el repositorio Lean afirma, con su
cita, para que el Planner sepa **qué preguntar**, y su `meta.leyenda` y el aviso de
`--planner-hints` lo dicen en el propio fichero. Todo aviso (`Criterios` y nota) llega con
`citas`, `caso`, `fuente` y `urls` para que el contraste con `sources/` sea mecánico
(AGENTS.md §1.1).

---

## 2. Avisos para el Planner

```bash
python3 scripts/extract_lean_ir.py --lean-repo "$LEAN" --planner-hints --ccaa galicia
python3 scripts/extract_lean_ir.py --lean-repo "$LEAN" --planner-hints --tax itpajd
```

| Filtro | Avisos | Parametrizaciones | No formalizados |
| :--- | ---: | ---: | ---: |
| `--ccaa galicia` | 33 | 6 | 9 |
| `--ccaa madrid` | 29 | 6 | 0 |
| `--tax irpf` | 236 | 28 | 35 |
| `--tax itpajd` | 52 | 15 | 0 |
| `--tax isd` | 18 | 22 | 0 |
| `--tax ip` | 18 | 19 | 0 |
| `--tax foral` | 3 | 5 | 0 |

Un aviso es `{clase, tipo, campo, declaracion, defecto, texto, caso, fuente, citas, urls, ccaa,
ccaa_mencionadas, impuestos, fichero, linea}`: ni una línea sin procedencia.

**La prueba de que esto sirve**: pedir los avisos de Galicia devuelve, entre los 33, exactamente
las dos trampas que costaron `W2-GA-03` y `W2-GA-04`:

| Aviso | Cita | Lo que dice |
| :--- | :--- | :--- |
| `Criterios.incrementoMunicipioPequenoEnPeriodosPosteriores` (`DeduccionesIRPFGalicia.lean:229`) | `[Galicia 5.Dos.1]`, `[Galicia 5.Dos.2]` | el incremento del 20 % **no** alcanza a los dos períodos siguientes; con `Caso:` de 432 € frente a 360 € y `Fuente:` con el manual de la AEAT y la ATRIGA |
| `Criterios.familiaNumerosaRestoSumaCuantiaInicial` (`DeduccionesIRPFGalicia.lean:237`) | `[Galicia 5.Tres.2.b)]`, `[ATRIGA]` | 250 € + 250 € × hijos frente a 250 € × hijos, con `Caso:` de 1.000 €, 750 € y la lectura de la Axencia Tributaria |

Son las mismas dudas que el Planner de la Oleada 2B congeló sin resolver y que el `docs/ADR/004`
tuvo que decidir a posteriori. Con esta herramienta, las dos aparecen en el prompt antes de
congelar la `catala-metadata`, que es lo que pide `AGENTS.md` §5.1.

Fuera del alcance de la Oleada 2, `--tax itpajd` devuelve 52 avisos para las Oleadas 4 a 6: la
diferencia entre escala progresiva y tarifa por escalón (art. 13.Cuatro valenciano), el tope de
valor sobre la base liquidable (art. 10.2 LITPAJD), el destino de vivienda habitual como requisito
de cada tipo y la frontera entre reducciones y bonificaciones de cuota (art. 58 LITPAJD).

---

## 3. El oráculo diferencial

### 3.a Clasificación y umbral

| Clase | Criterio | Lectura |
| :--- | :--- | :--- |
| `EXACT_MATCH` | Δ = 0 céntimos | coincidencia al céntimo |
| `ROUNDING_DIFF` | \|Δ\| ≤ 2 céntimos | truncamiento frente a redondeo: no es divergencia jurídica |
| `LEGAL_DISCREPANCY` | \|Δ\| > 2 céntimos | las dos lecturas del precepto no son la misma |

El umbral no es arbitrario: la IR mide, para cada tabla, la desviación entre la cuota que publica
y la que resulta de su propia aritmética. En las 19 escalas extraídas esa desviación es **0 en 12, 1 en 2** (Aragón y Asturias) **y 2 en 2**
(Madrid y Galicia); la tabla del IP valenciano llega a **4**, porque ahí el truncamiento se acumula
tramo a tramo sobre ocho escalones, y las dos escalas de deducción de Murcia no publican cuotas, de
modo que no hay desviación que medir (`null`). Dos céntimos cubren las escalas del IRPF con holgura y dejan fuera
cualquier desacuerdo de cuantía.

Por eso el cruce de cuotas se hace contra **la cuota publicada** de la tabla (cuota previa del
tramo más el exceso al tipo del tramo), que es el dato del BOE, y no contra la suma tramo a tramo
sin las cuotas publicadas: esa suma acumula el error de truncamiento de cada tramo anterior
—llega a 3 céntimos en Madrid— y convertiría el redondeo en un falso positivo.

### 3.b Resultado: 34 comparaciones

| Bloque | Casos | Exactas | Redondeo | Jurídicas |
| :--- | ---: | ---: | ---: | ---: |
| Cuotas de la escala de Galicia (9 bases) | 9 | 6 | 3 | 0 |
| Cuotas de la escala de Madrid (9 bases) | 9 | 4 | 5 | 0 |
| Mínimo del contribuyente (2 CCAA × 3 edades) | 6 | 6 | 0 | 0 |
| Mínimo por descendientes (2 CCAA × 1–4 hijos) | 8 | 8 | 0 | 0 |
| Discrepancias conocidas de Galicia | 2 | 0 | 0 | 2 |
| **Total** | **34** | **24** | **8** | **2** |

Fuera del barrido, la suite comprueba además el aumento por menor de tres años del art. 58.2 LIRPF
en las dos comunidades: los dos casos son exactos.

Las ocho diferencias de redondeo son **todas de un céntimo** y todas en la cuota íntegra, nunca en
un mínimo ni en una base:

| Caso | Lean | Quod | Δ |
| :--- | ---: | ---: | ---: |
| Galicia, base 13.362,22 € | 1.212,58 € | 1.212,59 € | +0,01 € |
| Galicia, base 19.004,63 € | 1.869,92 € | 1.869,93 € | +0,01 € |
| Galicia, base 30.000,00 € | 3.441,15 € | 3.441,16 € | +0,01 € |
| Madrid, base 21.068,60 € | 2.003,71 € | 2.003,72 € | +0,01 € |
| Madrid, base 30.000,00 € | 3.146,93 € | 3.146,94 € | +0,01 € |
| Madrid, base 35.200,00 € | 3.812,53 € | 3.812,54 € | +0,01 € |
| Madrid, base 60.000,00 € | 8.200,41 € | 8.200,42 € | +0,01 € |
| Madrid, base 100.000,00 € | 16.400,41 € | 16.400,42 € | +0,01 € |

Quod trunca el exceso al céntimo; el repositorio trunca además la cuota acumulada de cada tramo
anterior. No hay nada que decidir: es la diferencia entre `money` redondeado una vez
(ADR 003 §3.d) y una cadena de truncamientos.

### 3.c Las dos discrepancias jurídicas, verificadas

**`W2-GA-03` · art. 5.Dos, incremento del 20 % en los períodos 1 y 2** — 360 € frente a 432 €.

El último párrafo del apartado 1 incrementa la cuantía en un 20 % para quien reside en un municipio
de menos de 5.000 habitantes; el apartado 2 extiende la deducción a los dos períodos siguientes sin
reproducir el incremento. El repositorio concluye que no alcanza a esos períodos
(`incrementoMunicipioPequenoEnPeriodosPosteriores := false`, con el manual de la AEAT y la Axencia
Tributaria de Galicia como fuente) y Quod lo aplica a todos, porque `increment_coefficient` no mira
`periods_since_birth_or_adoption`.

Caso verificado: base imponible menos mínimos de 20.000 €, primer hijo, municipio de 4.000
habitantes, período siguiente al nacimiento → **360 € en el repositorio, 432 € en Quod**. En el
período del nacimiento las dos lecturas coinciden (432 €), y en el tramo superior de la letra a) la
misma divergencia son 300 € frente a 360 €.

**`W2-GA-04` · art. 5.Tres.2.b), familia numerosa de tres hijos** — 1.000 € frente a 500 €.

«Se incrementará en 250 euros adicionales por cada hijo»: el repositorio suma la cuantía de la letra
a) más 250 € por cada hijo (250 + 250 × 3 = 1.000 €), y Quod aplica la decisión de
`docs/ADR/004` §1, 250 € por cada hijo que excede de dos (250 + 250 × 1 = 500 €). La divergencia es
de 500 € y no admite tolerancia: o el ADR se corrige o el repositorio se equivoca. El ADR ya
advierte que la lectura está «pendiente de contraste» con un caso de Renta WEB.

### 3.d Discrepancias nuevas: ninguna

La prueba `test_no_aparece_ninguna_discrepancia_juridica_nueva` recorre las 34 comparaciones y
exige que el conjunto de `LEGAL_DISCREPANCY` sea exactamente el de las dos conocidas. Ni Madrid ni
las escalas ni los mínimos de las dos comunidades producen ninguna: los mínimos del contribuyente
por edad y por descendientes coinciden **al céntimo** en los 14 casos.

Ese es el resultado que importa: la capa paramétrica del IRPF autonómico de Galicia y Madrid está
alineada con el repositorio Lean, y las dos únicas divergencias son decisiones interpretativas ya
documentadas, no errores de transcripción.

---

## 4. Ejecución

```
$ python3 -m unittest discover -s scripts/tests -v
Ran 335 tests … OK          # 32 son de este encargo; el resto, la suite previa

$ QUOD_LEAN_REPO="$TMPD/lean-ley-espanola" python3 -m pytest tests/differential -q
39 passed

$ python3 scripts/extract_lean_ir.py --lean-repo "$TMPD/lean-ley-espanola" --out /tmp/lean_ir.json
escalas 19 · parametrizaciones 93 · criterios 30 · notas 279 · no formalizado 35

$ python3 scripts/check_repo.py
check_repo.py OK: … (18 avisos)
```

Sin `QUOD_LEAN_REPO`, o con un valor que no apunte a un clon, la suite del diferencial se salta
entera con `pytest.skip` (1 skipped): el CI no necesita clonar Lean. Sin `_target/python` pasa lo
mismo, con el mensaje que dice qué `clerk build` ejecutar.

---

## 5. Coste y mantenimiento

- **El JSON es grande** (785 KB) porque lleva 279 notas con su texto íntegro. Un Planner consume
  `--planner-hints` filtrado (33 avisos para Galicia, 60 KB), no la IR completa.
- **Si el repositorio Lean cambia una cifra**, el extractor la recoge y el diferencial la denuncia
  en la siguiente ejecución. Los valores del lado Lean nunca se copian a mano en los tests: se leen
  de la IR.
- **Si el repositorio Lean cambia de forma** (un `structure Criterios` con otro nombre, un
  constructor de importe nuevo), el extractor lo tolera sin romper: lo que no entiende lo deja como
  `expresion` o lo omite, y el recuento del `resumen` se mueve. Un cambio en
  `CONSTRUCTORES_IMPORTE` o en las cabeceras de `DEFINICION` es lo único que exige tocar código.
- **El acoplamiento con Quod es mínimo**: el diferencial usa `tests/fuzzing/_bridge.py`, que ya
  existía para el fuzzing, y las llamadas a los *scope* están en funciones `quod_*` de una línea
  por campo. Un *scope* renombrado rompe una prueba con un mensaje que lo nombra.

---

## 6. Veredicto

1. **La IR es reutilizable de producción.** 93 parametrizaciones, 17 escalas, 30 criterios y 279
   notas con cita, caso y fuente, en un JSON determinista que cualquier Planner lee como lista de
   avisos. La rama `where` era imprescindible: sin ella se perdían el ITPAJD, el ISD y el IP
   completos, que son justo las Oleadas 4 a 6.
2. **Los avisos habrían adelantado el trabajo de la Oleada 2B.** Las dos trampas de Galicia que
   acabaron en `W2-GA-03`, `W2-GA-04` y `docs/ADR/004` están en el prompt del Planner con su
   `Caso:` numérico y su `Fuente:`.
3. **El diferencial funciona y discrimina.** 34 comparaciones: 24 al céntimo, 8 con un céntimo de
   truncamiento y 2 jurídicas. La separación entre redondeo y discrepancia es real, no un umbral
   cosmético.
4. **Queda una decisión abierta, y es de negocio, no de código.** `W2-GA-03`: si la lectura de la
   Axencia Tributaria de Galicia —que el repositorio Lean recoge— es la correcta, Quod está
   concediendo 72 € de más por hijo en los dos períodos siguientes al nacimiento, pero solo a
   residentes en municipios de menos de 5.000 habitantes. Merece su propio `docs/ADR/`, con la
   misma estructura que el 004, antes de que la Oleada 2 cierre la comunidad.
5. **`W2-GA-04` sigue abierta en el ADR y el diferencial la deja a la vista.** El repositorio y
   Quod leen la letra b) de forma distinta y ninguna de las dos lecturas está contrastada con un
   caso de Renta WEB; el contraste es la tarea pendiente, no el código.
