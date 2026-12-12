# ADR-010: Se congela la Oleada 2C y se formaliza la carga fiscal total (4B y 5B antes que 5A)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (decisión de Pablo, ejecutada por el Opus integrador)
- **Ámbito:** Oleada 2C (regímenes forales), Bloque 0 (correcciones de `Capital_gains_rules`),
  Oleadas 4B (Impuesto sobre Sociedades) y 5B (ISD, solo donaciones) y contrato de `engine/`
  (Oleada 7).
- **Relacionados:** ADR 003 (convenciones), ADR 011 (dudas del Planner de Sociedades), ADR 012
  (dudas del Planner del ISD-donaciones), `docs/PLAN.md` §2 (Oleadas 2, 4, 5 y 7).

## Contexto

La Oleada 7 promete minimizar la **carga fiscal total** (todos los impuestos afectados más las
cotizaciones), no el IRPF aislado. Hoy el motor no puede cumplirlo por dos motivos:

1. **Faltan los impuestos que forman su función objetivo.** El IRPF estatal y el de régimen común
   están formalizados; el Impuesto sobre Sociedades, el ISD y las cotizaciones, no. Las palancas
   de mayor valor de la Oleada 7 (nómina frente a dividendos en una SL, donar en vida, venta de
   participaciones entre partes vinculadas) cruzan precisamente esos impuestos.
2. **Dos reglas del núcleo están incompletas** en `Capital_gains_rules` (art. 37.1.b) LIRPF). Falta
   la simetría del adquirente y el contrato de entradas omite «que corresponda a los valores
   transmitidos». Con esas dos lagunas, una transmisión de participaciones no cotizadas por debajo
   del suelo se lee como neutra en la carga conjunta, y no lo es.

Seguir ampliando la capa territorial (Navarra y Bizkaia) no acerca el motor a esa función objetivo.

## Decisión

### 1. La Oleada 2C se congela

No se encolan tickets nuevos de la 2C ni de ninguna otra comunidad. Lo que está en vuelo se para
con su estado guardado y no se relanza sin un ADR que descongele la oleada.

**Parada ejecutada el 2026-12-12 (≈14:32 UTC):**

- **Proceso confirmado antes de pararlo.**
  - `_target/wave2c_watch.pid` contenía `998216`, el `MainPID` de la unidad systemd de usuario
    transitoria `quod-wave2c-watch`.
  - Ese PID corría
    `python3 scripts/run_wave2_queue.py --cache-nix-env tasks run --confirm --watch --max-workers 9
    --task-timeout 1800 --idle-timeout 300 --auto-push`, lanzado con `systemd-run --user`.
  - `_target/wave2c_scheduler.lock` es el fichero de `flock` del almacén de tareas (0 bytes). No
    es un proceso y no quedó ningún titular después de la parada.
- **Se paró con `SIGINT`** (`systemctl --user kill -s SIGINT quod-wave2c-watch`) y no con
  `SIGTERM`.
  - Así el bucle guarda el estado y espera a que termine el `merge_worker`, que fusiona en serie
    y empuja a `origin`. No queda ninguna fusión a medias.
  - La unidad quedó `inactive` y el log termina con «tasks: interrumpido; el estado queda en disco».
- **Agentes en vuelo.** Se interrumpieron los 9 hilos de T3 de las tareas `RUNNING` (todas de
  Navarra): `W2-NA-03:coder`, `W2-NA-09:oracle`, `W2-NA-10:oracle`, `W2-NA-32:coder`,
  `W2-NA-33:coder`, `W2-NA-33:oracle`, `W2-NA-34:coder`, `W2-NA-34:oracle` y `W2-NA-35:coder`.
  - Como el `interrupt` de T3 no cerraba los procesos `vibe-acp`, se terminaron con `SIGTERM` los
    18 cuyo directorio de trabajo estaba en el pool `~/actualizar-ramas/quod-pool/wt-2c-*`.
  - De esos 18, 9 eran los activos y 9 eran huérfanos de *timeouts* anteriores que seguían
    compilando.
  - No se tocó ningún otro proceso de agente de la máquina (los de otras rutas son ajenos a la
    cola).
- **Estado guardado.**
  - En `_target/wave_2c_dev.json`, las tareas interrumpidas pasan de `RUNNING` a `READY` con una
    nota en su historial; nada se relanza porque no hay scheduler.
  - Recuento final: `MERGED` 91, `VERIFYING` 50, `BLOCKED` 66, `READY` 51 y `ESCALATED` 7.
  - `_target/wave2c_status.json` lleva un bloque `congelada` con el motivo, el proceso parado, las
    tareas interrumpidas (rama, worktree e hilo) y la regla de reanudación.
- **Nada borrado.**
  - Se conservan las ramas `wave-2c/*` con trabajo entregado o fusionado, entre ellas
    `wave-2c/navarra` y `wave-2c/bizkaia`.
  - Se conservan los worktrees del pool, con su trabajo sin *commit* tal como quedó.
  - No se ha tocado `src/ccaa/2026/` de ninguna comunidad cerrada.
- **Colisión de numeración.** La rama congelada `wave-2c/bizkaia` contiene un
  `docs/ADR/010-dudas-bizkaia-oleada-2c.md` que nunca llegó a `main`. Al integrar esa rama se
  renumera al siguiente número libre; este ADR conserva el 010 en `main`.

### 2. Orden nuevo: 4B y 5B por delante de 5A

El Impuesto sobre Sociedades (4B) y el ISD en su parte de donaciones (5B) pasan por delante del
Impuesto sobre el Patrimonio y el ITSGF (5A). El motivo es la función objetivo de la Oleada 7, no
el interés de una comunidad concreta: son los dos impuestos que cruzan las palancas de mayor
efecto sobre la carga total. La 4A (RETA y retenciones) y la 4C (IVA) siguen como estaban.

El trabajo se ordena en cuatro bloques:

| Bloque | Contenido | Código | Estado al cerrar el encargo |
| :--- | :--- | :--- | :--- |
| 0 | B0-A y B0-B en `Capital_gains_rules` | Catala (único bloque con código Catala) | ver `docs/reports/cierre_reordenacion_010.md` |
| 1 | Sociedades (LIS 27/2014): norma fijada, ADR 011, fragmento `wave: 4` | No | spec congelada, `pendiente` |
| 2 | ISD, solo donaciones: norma fijada, ADR 012, fragmento `wave: 5` | No | spec congelada, `pendiente` |
| 3 | Contrato de la carga total y esquema de su informe (`engine/total_burden.py`) | Python de contrato, sin *solver* | contrato y tests |

### 3. Bloques 1 y 2 — Sociedades e ISD-donaciones sin Catala

Cada uno deja:

- su norma fijada en `sources/` con commit, SHA-256 y bytes en `sources/MANIFEST.json`;
- un ADR de ambigüedades (011 y 012);
- un fragmento de backlog con la `catala-metadata` congelada y su SHA-256
  (`docs/wave4_backlog/sociedades.json`, `wave: 4`; `docs/wave5_backlog/isd_donaciones.json`,
  `wave: 5`);
- filas `pendiente` en `docs/COVERAGE.md`;
- propuestas de glosario en `docs/glossary_proposals/`;
- cierres del Planner.

Lo hacen Planners DeepSeek y lo revisa el integrador. El alcance y lo que queda fuera están en
cada ADR.

### 4. Bloque 0 — dos correcciones del núcleo

Los dos tickets tienen spec congelada en `docs/bloque0_backlog.json`, con la declaración de
`CapitalGainOrLoss` y su SHA-256, y siguen el flujo de `AGENTS.md` §2: Coder, Oracle ciego, cuatro
puntos de frontera `0`, `u-0.01`, `u` y `u+0.01`, y cierres JSON. Van en un fichero aparte de
`docs/WAVE1_BACKLOG.json` porque enmiendan el módulo de W1-08, y `check_repo.py` prohíbe que dos
tickets del mismo backlog compartan módulo.

#### 4.1. B0-A: simetría del art. 37.1.b), párrafo quinto

«El valor de transmisión así calculado se tendrá en cuenta para determinar el valor de
adquisición de los valores o participaciones que corresponda al adquirente.»

`CapitalGainOrLoss` publica `acquirer_acquisition_amount : optional of money`:

- **`Present`** del valor bruto de transmisión en la transmisión onerosa de valores no admitidos.
  - Es el valor bruto, es decir, el mayor del importe real y del suelo, **antes** de restar los
    gastos y tributos del transmitente.
  - Se ancla con el label `art_37_1_b_acquirer_acquisition_value`, excepción de
    `art_37_1_b_acquirer_not_applicable`.
- **`Absent`** en cualquier otro supuesto.

Lecturas fijadas:

- **«Así calculado» es el valor que fija la letra b)**, no el valor neto del art. 35.2, párrafo
  primero. Los gastos del transmitente los soporta el transmitente y no forman parte de lo que
  adquiere el comprador.
- **Con prueba de partes independientes** no hay suelo del 37.1.b). Se publica el mismo valor bruto
  que usa el módulo, que conserva el suelo general del valor normal de mercado del art. 35.2.
- **La salida no altera la ganancia del transmitente.** Es el dato que el llamador entrega como
  `acquisition_amount` del adquirente en su propio `CapitalGainOrLoss` (art. 35.1.a).
  Encadenarla es trabajo del puente de la Oleada 3, no de este módulo.

#### 4.2. B0-B: «que corresponda a los valores transmitidos»

Las descripciones de `net_equity_value` y `three_year_average_results` dicen ahora que son la parte
que corresponde a los valores transmitidos y que el llamador las prorratea. Hay un test de
frontera sobre el prorrateo: el 10 % de una sociedad con 1.000.000,00 de patrimonio neto, en
`0`, `99.999,99`, `100.000,00` y `100.000,01`. Hay también dos casos que documentan el error
silencioso: con el total de la sociedad, el resultado es el mismo con precios de 100.000,00 y de
900.000,00. La entrada nueva del glosario está en `docs/GLOSSARY.md`, en los campos de
`CapitalGainOrLoss`.

**Objeción documentada.** El párrafo tercero dice literalmente «que corresponda a los valores
transmitidos»; el cuarto (capitalización del promedio de resultados) no lo repite. Se aplica la
misma proporción a los dos por coherencia interna del suelo: un suelo que compara el patrimonio de
la parte transmitida con los beneficios de toda la sociedad mezcla magnitudes de distinto objeto y
haría el segundo término dominante para cualquier participación pequeña. Es una lectura sistemática,
no literal. El módulo no la impone (recibe el dato ya prorrateado) y la deja escrita en el contrato
para que el llamador la aplique; si una consulta vinculante de la DGT la contradice, se documenta
en un ADR y solo cambia la descripción de la entrada.

### 5. Criterios de aceptación

`python3 scripts/check_repo.py` y `python3 scripts/collect_reports.py --strict` en verde;
`clerk typecheck` global en verde; `clerk test` en `ocaml`, `python` y `c` de los módulos tocados;
ningún fichero nuevo en `src/ccaa/2026/`; todo lo formalizado con ruta y SHA-256 en el
`MANIFEST`; ningún proceso de la 2C encolando. El resultado se registra en
`docs/reports/cierre_reordenacion_010.md`.

### 6. Bloque 3 — la carga total sin mentir

`engine/total_burden.py` y `engine/schema/total_burden_report.schema.json` fijan el contrato de la
función objetivo y de su informe. No hay *solver*.

- **Nueve términos obligatorios** en cada escenario: IRPF estatal, IRPF autonómico, cotizaciones,
  IVA, Sociedades, IP/ITSGF, ISD, ITPAJD y tributos locales. Lo que no se cuantifica entra como
  `fuera_de_alcance`; no se omite.
- **Tres procedencias:**
  - `catala`: solo para impuestos con módulos implementados y validados al céntimo, es decir,
    fila `validado_aeat` y casos de contraste citados.
  - `parametrico`: con el tipo de parámetro declarado, su valor, su unidad y su fuente.
  - `fuera_de_alcance`: sin importe, con motivo, y nunca se suma.
- **Mientras 4B y 5B no estén implementadas**, Sociedades, ISD y cotizaciones solo pueden ser
  `parametrico` o `fuera_de_alcance`. `validate_term` rechaza un `catala` en cualquier impuesto que
  no esté en `CATALA_AVAILABLE`.
- **El informe rechaza:**
  - una recomendación cuya diferencia de carga dependa de términos de más de una procedencia sin
    el desglose por procedencia (`provenance_breakdown_shown`);
  - una recomendación que mueva un término `fuera_de_alcance` sin declararlo en
    `affected_out_of_scope`.

## Choques con `AGENTS.md` y cómo se resuelven

- **Bloque 0 lo codifica el integrador.** `AGENTS.md` §2 separa Coder y Oracle, pero no dice quién
  es el Coder. El Coder fue el integrador; el Oracle fue un agente DeepSeek que no vio el código y
  solo recibió la spec congelada y el texto del BOE. Gana `AGENTS.md`: el cruce ciego se mantiene.
- **«Único bloque con código».** El Bloque 3 contiene Python, pero es el contrato y su validador,
  no el optimizador. No hay Catala fuera del Bloque 0.
- **Fuentes.** La LIS y la Ley 29/1987 se toman del BOE consolidado (`legalize-es`), conforme a
  `AGENTS.md` §4.1. El Reglamento del Impuesto sobre Sociedades (RD 634/2015) y el del ISD (RD
  1629/1991) no están en `legalize-es`, así que sus remisiones se modelan como entradas del
  llamador (ADR 011 y 012).

## Consecuencias

- `docs/PLAN.md` registra la congelación de la 2C y el nuevo orden (4B y 5B antes que 5A) sin
  reescribir lo ya hecho.
- Para pasar a `auditado`, cada bloque necesita lo que enumera el documento de cierre
  `docs/reports/cierre_reordenacion_010.md`.
- La 2C solo se reanuda con un ADR posterior. Para reanudarla, se relanza el scheduler y retoma el
  almacén `_target/wave_2c_dev.json` tal como quedó.
