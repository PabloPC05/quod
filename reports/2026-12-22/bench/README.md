# QuodBench

[Informe local](reports/index.html) · [Matriz de artículos](reports/articles.json) · [Mutaciones](reports/modules.json)

QuodBench compara procesos fiscales mediante JSONL. El núcleo funciona en POSIX con Python 3.13 y la biblioteca estándar. Quod es opcional. El repositorio incluye por separado las pruebas internas de Quod, Catala y quod-loop.

[Dictámenes separados](reports/core-reviews.json) · [Contraauditoría](reports/review.md)

## Comparar sin instalar Quod

```sh
python3 -m rank data/web-2025.jsonl rank/baselines.json rank/law.json --salary-challenge --trusted-manifest-sha256 ca69c5c6da86706e7a0db170ba1e2198a679da98fc1c3f858f16ccd0d9b19cf8 --descriptive
python3 -m unittest test_independent
```

[Contrato y fuentes](rank/README.md) · [Resultados independientes](reports/independent.json) · [Mapa legal del panel](rank/law.json)

El ejemplo usa la huella del [manifiesto archivado](https://github.com/PabloPC05/quod-bench/blob/a2662fb0da3519d7e6587186a4e1dd3fa98b83fe/reports/web-manifest.json). Sin esta huella, la CLI solo informa del diagnóstico. El operador debe verificar la procedencia por separado.

Los dos archivos del núcleo son `rank/__init__.py` y `rank/__main__.py`. Sustituye la lista de procesos y el mapa de campos para evaluar otra muestra. Cada motor recibe únicamente entradas y nombres de campos. Ejecuta solo programas de confianza sobre datos sintéticos. El directorio temporal no impide leer el resto del equipo.

El panel de 2025 y los candidatos de demostración tienen alcance limitado. La ejecución invierte el orden para detectar respuestas inestables. La opción de salarios deriva 256 perfiles inéditos dentro del mismo tramo a partir de cuatro observaciones de Renta WEB. No cuenta estos perfiles como capturas adicionales. Los tiempos incluyen el arranque. Las métricas se desglosan por comunidad y por campo vinculado a un precepto. Esta vinculación no demuestra cobertura completa de un artículo.

### Resultado de referencia

| Variante local | Deltas en 350 campos WEB | Deltas en 1.792 campos derivados | Máximo |
|---|---:|---:|---:|
| Cuota acumulada | 0 | 0 | 0 céntimos |
| Por tramo | 0 | 0 | 0 céntimos |
| Redondeo al final | 2 | 36 | 1 céntimo |

La clasificación usa las cuotas 0545 y 0546 de las capturas externas. Las dos primeras empatan. Los campos derivados quedan fuera de la clasificación. Una discrepancia en esos controles impide aprobar el ensayo global. Estos campos prueban las tasas marginales y el redondeo en intervalos concretos de Madrid y Galicia, sin aportar capturas WEB nuevas. Las tres variantes comparten código. Los resultados no permiten ordenar productos fiscales comerciales.

Las [seis capturas adicionales](reports/reduction.json) prueban los dos lados de tres límites de reducción. Las variantes acertaron los 42 campos. En 192 salarios adicionales sin empate de medio céntimo, las tres variantes coincidieron con el control decimal. Los empates se comprueban por separado en el simulador. La semilla de este ensayo ya es pública y los recuentos de una ejecución nueva pueden variar.

### Regresiones verificadas en el simulador de 2025

Cuatro [capturas de medio céntimo](data/half-cent-v1.jsonl) aportan un contraste adicional para la reducción. En ambas comunidades, con 14.852,02 € de salario el simulador devuelve 5.550,06 € de rendimiento reducido y las tres variantes coinciden. Con 17.673,77 € devuelve 13.309,71 € y las tres calculan un céntimo de más. La diferencia se propaga a la base, sin cambiar las cuotas de estos ejemplos. [Resultados por campo](reports/half-cent.json).

En el primer salario falla el modelo decimal auxiliar que redondea la reducción antes de restarla. En el segundo fallan las variantes que redondean el producto intermedio. Conservamos ambos resultados externos. La discrepancia con un control derivado deja el dictamen inconcluso y requiere comprobar el caso en la fuente.

```sh
python3 -m rank data/half-cent-v1.jsonl rank/baselines.json rank/law.json --manifest reports/half-cent-manifest.json --descriptive
```

### Panel público de regresión v2

La [ejecución conjunta](reports/web-v2.json) conserva las 50 capturas iniciales y suma las diez de regresión. De 420 campos, las variantes de cuota acumulada y por tramo aciertan 416 cada una. La de redondeo final acierta 414. Las diez nuevas capturas se eligieron para investigar límites concretos. Los porcentajes no estiman el rendimiento sobre la población.

```sh
python3 -m rank.public .work/web-v2
python3 -m rank .work/web-v2/cases.jsonl rank/baselines.json rank/law.json --manifest .work/web-v2/manifest.json --descriptive
```

Usa un directorio de salida nuevo. El primer comando verifica las huellas de los paneles y cada captura contra su manifiesto. El segundo admite cualquier lista de candidatos compatible con el contrato.

### Contraste con capturas reservadas

La [reserva de 12 simulaciones adicionales](reports/independent-reserved.json) cubre los mismos dos territorios y concentra salarios en torno a cambios de tramo y de reducción. Los importes de entrada y las salidas individuales permanecen fuera del repositorio. Los tres métodos se ejecutaron sobre las mismas entradas y mantuvieron sus respuestas al invertir el orden.

| Variante | Campos exactos | Perfiles sin diferencias | Error máximo |
|---|---:|---:|---:|
| Cuota acumulada | 79/84 | 10/12 | 1 céntimo |
| Por tramo | 79/84 | 10/12 | 1 céntimo |
| Redondeo al final | 77/84 | 8/12 | 1 céntimo |

En las 24 cuotas principales de la reserva acertaron 23, 23 y 21 respectivamente. Las diferencias afectan al rendimiento reducido, la base y la cuota autonómica. Un mismo error puede propagarse a más de un campo. Este contraste usa perfiles individuales sintéticos de 2025 y no justifica una estimación poblacional. El panel permanece separado de las pruebas de producción de 2026.

## Regresiones durante el desarrollo

Con Python 3.13 y Clerk disponible en el entorno de Quod, ejecuta desde la raíz del banco

```sh
./quodbench check --quod ../quod
./quodbench check --quod ../quod --strict
```

El adaptador admite también la variable `QUOD`. Si falta Clerk intenta usar el entorno Nix local sin red. Copia las fuentes actuales, incluidos cambios sin confirmar, y compila el backend Python en un directorio nuevo. Identifica fuentes y artefactos por SHA-256. El [panel v1](verify/annuities-v1.json) fija 8.000 casos del artículo 64, el protocolo y las desviaciones conocidas. Las expectativas proceden de una interpretación independiente y requieren contraste externo. La [última comprobación](reports/check.json) distingue regresiones, desviaciones conocidas, correcciones y cobertura perdida.

El código 0 indica ausencia de regresiones. El 1 señala diferencias nuevas o cobertura perdida, y con `--strict` también diferencias conocidas. El 2 indica fallo de ejecución o protocolo incompatible. La integración manual en CI utiliza la revisión fijada de Quod y requiere acceso de lectura al repositorio privado.

## Ampliación del panel

`python3 -m verify.nightly` descarga las escalas públicas de Madrid y Galicia, contrasta sus límites con las bases cubiertas y genera [propuestas](reports/proposals.json). El flujo nocturno compara estas propuestas a las 02:27 UTC y avisa mediante un fallo si cambian. Solo publica un resumen de tablas públicas. La cuota previa al mínimo no equivale a la casilla 0546.

Antes de incorporar una regresión, reproduce el fallo con datos sintéticos públicos, conserva fuente, ejercicio, territorio y supuestos, y verifica el resultado en una fuente independiente. Incluye la nueva muestra y su manifiesto en una versión nueva revisable. Mantén fuera de Git las entradas reservadas, incluso si detectaron el fallo.

`python3 -m verify.loop_pilot RUTA_DEL_PILOTO` recalcula las tasas de la cohorte local por separado, excluyendo del éxito automático los cierres posteriores. Requiere validar previamente los registros con el auditor del piloto.

## Verificación interna de Quod

`python3 readiness.py` comprueba la preparación de Quod y quod-loop bajo sus objetivos de 2026. `python3 audit.py` revisa ese conjunto de requisitos. `python3 review_core.py` solicita dictámenes independientes para la herramienta de comparación, el panel y cada variante. Una discrepancia fiscal se atribuye al candidato mientras se investiga la referencia.

## Resultados de la ejecución guardada

**Producción bloqueada.** Las revisiones de Opus sobre versiones anteriores detectaron carencias. Consulta el [análisis](reports/review.md) y los [dictámenes](reports/opus.json).

| Prueba | Resultado | Alcance |
|---|---:|---|
| [Paridad](reports/parity.json) | 110.000 casos sin diferencias | Cuota estatal del IRPF en C, OCaml y Python |
| [Contraste regional](reports/regional.json) | 5.000 perfiles sin diferencias | Mínimo y cuota autonómica de Madrid y Galicia |
| [Recuperación](reports/faults.json) | 256 escenarios | SQLite y referencia Git simulada |
| Validación externa de 2026 | Pendiente | 500 casos AEAT, 5.000 declaraciones WEB y 10.000 hogares HHoT |

Para repetir el contraste regional, ejecuta `python3 regional.py`. Para reconstruir los parámetros desde el [libro de EUROMOD](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2026-09/EUROMOD_policy_parameters_all_J2.54%2B.xlsx), descarga el fichero y ejecuta `python3 regional.py /ruta/al/libro.xlsx | diff - data/parameters.json`. Se verifica la huella del libro. Este contraste parcial no suma casos HHoT.

## Piloto de Renta WEB Open 2025

[50 perfiles sintéticos](data/web-2025.jsonl) · [Resultados por campo](reports/rank-web.json) · [Procedencia](reports/web-manifest.json)

| Método | Campos emitidos | Exactos | Error máximo |
|---|---:|---:|---:|
| Tabla de cuota acumulada | 350/350 | 350 | 0 céntimos |
| Redondeo por tramo | 350/350 | 350 | 0 céntimos |
| Redondeo al final de la escala | 350/350 | 348 | 1 céntimo |
| Quod 2026 | 0/350 | Sin cobertura de 2025 | Sin dato |

Cada comunidad aporta 25 salarios individuales. En Madrid, con salarios de 21.500 y 22.000 euros, redondear al final de la escala da un céntimo menos en 0546. Las tres variantes son cálculos locales. El panel tiene alcance exploratorio, sin comparación entre productos comerciales ni crédito para producción en 2026.

## Comparación entre motores

El [contrato JSONL](rank/README.md) permite incorporar ejecutables locales. El [piloto del manual de 2025](reports/rank-manual.json) y la [repetición interna de 2026](reports/rank-state.json) se publican por separado. Quod solo implementa 2026 en la revisión fijada. Sus tres adaptadores son compilaciones de un mismo motor.

**Hallazgos de 2026.** Tras una primera reserva de 5.632 entradas sin diferencias añadimos un estrato específico de 512 casos al protocolo. En la nueva [prueba ciega](reports/blind.json) hubo 64 diferencias por lenguaje en 6.144 casos, todas en el estrato de anualidades con mínimo agotado. En los [28.000 pares metamórficos](reports/relations.json) hubo seis casos de anualidades con una diferencia de un céntimo, reproducida en los tres lenguajes. Cuando el mínimo cubre toda la base general, redondear las dos fracciones por separado puede dejar un céntimo. La incidencia queda abierta hasta confirmar el tratamiento externo. No se aplica tolerancia para aprobar.

## Reproducción

Con Python 3.13 o superior, desde la raíz, sin dependencias externas para la comprobación de evidencias:

```sh
python3 -m unittest -v
python3 quodbench.py --help
python3 report.py
```

La CI regenera los vectores, verifica los archivos comprimidos, compara las huellas contra la referencia aritmética y comprueba la generación del informe. La ejecución con motores requiere los repositorios vecinos [Quod](reports/quod-revision.txt) y [quod-loop](reports/loop-revision.txt) en las revisiones indicadas, Node con TypeScript y SQLite (probado con 26.13.1), Catala 1.3.2, OCaml con Zarith y GMP. En una copia limpia de QuodBench sin directorio `.work`, con el entorno de Quod:

```sh
nix develop ../quod --command sh scripts/validate.sh
```

Se pueden definir `QUOD` y `QUOD_LOOP` para otras rutas. El script copia las fuentes antes de compilar. Devuelve un código distinto de cero si quedan mutantes sin detectar o módulos pendientes. En macOS, el adaptador de Clang conserva como avisos los diagnósticos de prototipos y valor absoluto del código generado. Se ejecutaron las etapas localmente usando las herramientas instaladas en Nix porque el entorno bloqueó el socket del daemon.

Con los artefactos de esta ejecución:

```sh
python3 quodbench.py engine
python3 parity.py
python3 quodbench.py historical
python3 quodbench.py mutate
python3 module_mutations.py
python3 quodbench.py returns > .work/returns-new.jsonl
python3 quodbench.py compare .work/returns.jsonl .work/returns-new.jsonl
node recovery.mjs 37
```

La última comparación comprueba la repetibilidad. Para un contraste independiente, pasa primero el JSONL del oráculo y después el candidato. Cada fila debe tener un `id` único, `tax`, `year`, `ccaa`, `inputs`, `synthetic=true`, `currency="EUR-cent"` y `boxes` con importes enteros. El CLI no concede crédito oficial por una coincidencia. Rechaza diferencias de población, campos o supuestos. Informa deltas candidato menos referencia. Una transformación externa debe acreditar el origen y mapear cada casilla antes de contabilizarla como oficial.

## Alcance y fuentes

- [Ley 35/2006](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764). La referencia entera de `engine.py` reparte el mínimo y aplica las escalas estatales con redondeo por tramo. Se prueban 6.000 combinaciones alrededor de nueve umbrales y 4.000 transiciones del mínimo entre ambas bases. Los 100.000 restantes usan la semilla 20261222. Se contrastan reparto, no negatividad, cuotas parciales y suma. No se incluyen anualidades.
- [AEAT, ejemplo de Aragón](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/ejemplo-practico-calculo-cuotas-integras-autonomica.html). El control histórico contrasta 214.050, 26.600 y 240.650 céntimos. El [inventario](reports/inventory.json) contiene siete archivos de 2025 y un caso normativo. Ninguno acredita el ejercicio 2026.
- [Simuladores AEAT](https://sede.agenciatributaria.gob.es/Sede/procedimientoini/ZZ08.shtml). `data/returns.jsonl.gz` incluye 2.500 declaraciones individuales por comunidad, Madrid y Galicia, sin personas a cargo ni deducciones. Se usan ingresos netos del trabajo y capital mobiliario, retención sintética del 20 % del primero truncada al céntimo y nacimiento el 1 de enero de 1986. Las demás magnitudes de entrada se dejan a cero. `state` reutiliza las mismas bases. No se suman ambas poblaciones. Faltan 5.000 contrastes externos y el motor de Sociedades.
- [EUROMOD HHoT](https://euromod-web.jrc.ec.europa.eu/sites/default/files/2021-01/EMTN-4.1.pdf) y [Taxing Wages](https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/04/taxing-wages-2026_d1f39986/3a5169ef-en.pdf). Los 10.000 perfiles de `households` combinan adultos, hijos, otros ingresos y ocho salarios entre el 0 y el 200 % del salario medio, con cuatro niveles de segundo salario en parejas. Falta parametrizar el salario español del ejercicio y ejecutar HHoT. No son resultados EUROMOD.
- [TAXSIM-35](https://github.com/PSLmodels/Tax-Calculator/blob/master/taxcalc/validation/taxsim35/README.md) y [TaxCalcBench](https://github.com/column-tax/tax-calc-bench) inspiran la alineación de supuestos y la comparación por campos. [Rattle](https://github.com/anthropics/rattle) inspira la separación de semántica y backends. La coincidencia empírica no constituye una prueba formal.

## Cobertura, mutaciones y reservas

`matrix.py` conserva las referencias y rangos de los planes de Quod. El indicador mide si se ejecutaron pruebas de los módulos asociados. No es un porcentaje de artículos jurídicamente correctos. Los cuatro mutantes dirigidos se registran aparte de las perturbaciones por módulo. El barrido prueba hasta tres posiciones de literal por módulo, al principio, en el centro y al final. No es un catálogo exhaustivo de mutaciones críticas. Se retiró la prueba inyectada de Extremadura. El mutante correspondiente sobrevive en el motor fijado. Las pruebas se ejecutan en copias temporales. En Cantabria cambiar el factor cuando ambas bases son cero parece inobservable. En La Rioja el límite de 452 € parece absorber el aumento de base. Ambos siguen marcados como supervivientes. Las [contrapruebas](reports/countercheck.json) usan 10.512 entradas para Cantabria y 12.001 para La Rioja. Como control, cambian el porcentaje de donación y reducen el límite de base, respectivamente. El informe conserva las diferencias y un ejemplo. Estas contrapruebas no reclasifican los mutantes originales.

`holdout` usa una semilla efímera o lee bytes privados por entrada estándar. Solo emite totales. Para repetir una evaluación ciega, custodia la semilla fuera del repositorio y ejecuta el evaluador en una cuenta aislada de Luna. Esta ejecución no conservó la semilla ni compartió casos. El proceso local por sí solo no garantiza aislamiento frente a otro proceso del mismo usuario.

## Quod-loop

`sh scripts/loop.sh` ejecuta la cola sintética y 256 secuencias de fallos y reintentos inspiradas en [Tear](https://github.com/anomalyco/tear). Usa SQLite en disco, reinicia el integrador y simula la referencia Git. Comprueba el registro pendiente, la evidencia y el estado después de cada reconciliación. Además, [12 interrupciones SIGKILL](reports/hard-faults.json) prueban Git y SQLite en disco, seis antes y seis después de actualizar la referencia. Cada una exige tres recuperaciones idempotentes.

`python3 quodbench.py loop eventos.jsonl` requiere una fila por artículo evaluado con `id`, `article` cualificado por norma, año y territorio, `ms`, `microeur` y booleanos `initial`, `final`, `integrated`, `interrupted`, `recovered`. Los veredictos requieren revisión independiente. El control local exige como mínimo 100 artículos distintos, 98 % integrados y 10 interrupciones, una decisión de diseño para evitar muestras triviales. Usa identificadores como `IRPF:2026:ES:63`. El umbral es 90 % inicial, 98 % final, cero duplicados o errores integrados y recuperación completa con interrupciones observadas. No se dispone de estas evaluaciones de Luna.

## Simuladores de la AEAT

Las CLI de `quod-loop/tools/` operan sobre el ejercicio 2025. En QuodBench se ejecutan sin importar sesiones, ficheros BOE ni datos de personas reales.

```sh
python3 quodbench.py simulators offline
python3 quodbench.py simulators probe
python3 quodbench.py simulators live
```

`offline` prueba ambas CLI con adaptaciones locales con un transporte ZK sintético en memoria. Comprueba la lectura del HTML, la sesión, la edición directa de un importe y la respuesta con y sin caché. Los valores elegidos fuerzan comprobaciones de signo, separador decimal y ceros iniciales. No cubre ventanas modales ni todos los formularios de la sede.

`probe` consulta las páginas de entrada sin enviar declaraciones. `live` requiere red y envía exclusivamente un ejemplo sintético predefinido por simulador, sin caché. Si la página, fecha, comunidad, casilla o importe de entrada no coinciden con el contrato, el control falla. Ninguno de estos modos acredita que el cálculo de 2026 sea correcto. Los registros de sesión y datos identificativos de las CLI se excluyen del informe.

## Auditoría independiente

```sh
python3 audit.py status
python3 audit.py run
```

El comando `run` comprueba primero los requisitos locales con `readiness.py`. Si pasan, exige dos aprobaciones de Opus sobre la misma versión antes de Neon Medium. Cada dictamen usa una sesión nueva, un UUID aleatorio y un directorio temporal vacío. Claude recibe por entrada estándar solo el contrato, el código y los agregados seleccionados. Se excluyen README, informes narrativos y dictámenes. Se desactivan las herramientas, la memoria personalizada y la persistencia de sesión. El resultado debe acreditar el UUID solicitado. Una objeción interrumpe la secuencia. Para investigar defectos sin declarar una versión apta se puede lanzar una ronda aislada con `python3 audit.py opus`. Ante un bloqueo se detiene para contrastar los hallazgos. Los comandos de auditoría envían el código y los informes públicos enumerados en `audit.PUBLIC` al proveedor correspondiente. Los datos comprimidos, la matriz y el HTML se identifican mediante huella. Se excluyen secretos, sesiones, semillas y entradas reservadas. Cada dictamen se vincula a la versión exacta bajo `.work/audits/<huella>/`. El comando `status` solo lee dictámenes locales. No certifica la autenticidad criptográfica de archivos modificados manualmente.

Opus debe identificar el modelo `claude-opus-5-6` en la respuesta. Ante cualquier hallazgo, reproducirlo, registrar el contraanálisis, corregir los defectos confirmados y repetir la auditoría sobre la nueva versión. El comando de Neon Medium usa `agy` y requiere aprobación previa de Opus sobre esa misma huella. Si el proveedor no acredita el modelo o devuelve un formato no reconocido, el proceso falla sin registrar aprobación. El adaptador de Neon queda pendiente de verificación con una sesión disponible.

## Prevención del sobreajuste al benchmark

El generador de `blind.py` consulta únicamente el contrato numérico y las tablas públicas de los artículos 63, 64 y 66. Utiliza cuota acumulada y resto, con Decimal y redondeo de medios céntimos hacia arriba. No usa código, ejemplos, tickets ni resultados del candidato para generar entradas. El ejecutor calcula aparte las huellas de binarios y adaptadores. Las entradas son las dos bases, el mínimo, las anualidades y el indicador de derecho al mínimo por descendientes. Los cinco resultados son mínimo asignado a cada base, ambas cuotas y la suma. No se comunican al candidato los grupos ni los resultados esperados.

En cada ejecución se fijan 512 entradas por grupo y los resultados esperados antes de lanzar los procesos. Se registra su huella. La semilla de la reserva de tres motores se custodia fuera del repositorio en `~/.local/share/quodbench/seeds/` con permisos 0600. Solo se publican las huellas y los agregados en `reports/attempts/`. Se repite con `python3 blind.py HUELLA`. La prueba adicional de 1.000 casos en Python sigue usando semilla efímera. La versión pública del protocolo y los adaptadores son visibles. Es una prueba de caja negra en un mismo equipo, sin aislamiento frente a código malicioso. Los cambios posteriores a conocer un resultado requieren una nueva muestra. Las métricas se separan por grupo, sin promediar fallos ni dar crédito por repetir entradas. Una reserva no se reutiliza para desarrollo.

En macOS `python3 replay.py` repite la última reserva sin generar otra muestra. El [registro](reports/replay.json) verifica que los tres lenguajes reproducen los recuentos por grupo. Se ejecutan desde una copia mínima con un perfil que deniega lectura del repositorio y del directorio personal, escritura, creación de procesos hijos y red. Se comprobó la denegación de lectura de un fichero de prueba junto a las semillas, de blind.py y de una conexión TCP local. La ejecución inicial y la repetición comparten usuario. El perfil no sustituye un entorno externo administrado por otro evaluador.

Los números del motor, la sensibilidad a mutaciones, los contrastes externos y la evaluación de Luna son dimensiones distintas. Las 5.000 declaraciones usan sorteos independientes de las dos rentas y perfiles con una de ellas a cero. No son representativas de la población española. La matriz conserva referencias sin módulo y distingue pruebas ejecutadas de mutantes detectados.

## Evidencias y publicación

`python3 readiness.py` comprueba los umbrales y bloquea la publicación si faltan evidencias. Cada conjunto local en `reports/verified/{aeat,web_open,hhot}/` usa un `index.json` que asocia una huella SHA-256 a `url` y `version`. El archivo `<huella>.json` contiene year, tax, ccaa, inputs, currency, source_id, reviewer, candidate_version, mapping, reference y candidate. Un revisor independiente debe autenticar el original y validar el mapeo antes de incorporarlo. El campo synthetic debe ser verdadero. El índice solo computa si su huella se fijó tras la revisión externa en evidence.REVIEWED. Hoy está vacío. El índice por sí solo no prueba la autenticidad. No versionar información personal. El control de publicación no admite cotejos de otros años ni sustituye la revisión jurídica.

En `simulators offline` y `simulators live` se aplican adaptaciones en una copia temporal de las CLI. Renta identifica la cuota estatal por CINTEST y comprueba el ingreso del resumen. Sociedades distingue las páginas 7 y 14 y continúa sin importar información contable. Los resultados de prueba de 2025 se mantienen separados. El flujo manual de CI requiere acceso de lectura a los repositorios fijados y usa `QUOD_READ_TOKEN` si son privados. La CI de reproducción no acredita una ejecución nueva de los motores.

## Estado y límites

[Contraauditoría](reports/review.md) · [Dictámenes de Opus](reports/opus.json) · [Prueba ciega](reports/blind.json) · [Simulación en vivo](reports/live.json).

La huella de candidato identifica los dos ejecutables nativos, los adaptadores y los módulos generados de Python. El registro local no protege frente a alteración por el propietario. La reserva solo obtiene entradas y salidas del ámbito estatal. Ningún agregado demuestra por sí solo conformidad fiscal. Los dictámenes anteriores están vinculados a sus instantáneas y no son aprobaciones de la versión actual.

El control negativo `python3 overfit.py` compara una tabla de respuestas públicas con otra muestra inédita. No es una prueba de Quod. El primer lote público y la prueba de memorización no deben usarse como único criterio de selección de versiones.
