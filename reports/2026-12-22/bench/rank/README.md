# Comparar motores fiscales

Desde la raíz, ejecuta las comparaciones de 2025 sin conexión.

```sh
python3 quodbench.py rank data/manual-2025.jsonl rank/engines.json --descriptive
python3 -m rank.pilot
```

Para comparar las compilaciones de Quod en 2026, genera los binarios según el README principal y ejecuta estos comandos.

```sh
gzip -dc data/state.jsonl.gz >.work/state.jsonl
python3 quodbench.py rank .work/state.jsonl rank/engines.json --descriptive
```

## Contrato de ejecución

En la CLI autónoma cada entrada del [archivo de motores](baselines.json) asigna un nombre a un objeto con command, years, regions, tax y dependencies para registrar las huellas de los artefactos usados en el ejercicio compatible. Usa únicamente ejecutables de confianza. Cada proceso arranca una vez en un directorio temporal con PATH y HOME. Conserva acceso al sistema de archivos y a la red. Solo se admiten muestras públicas sintéticas. Para un motor remoto haría falta un adaptador autorizado aparte.

El proceso recibe por stdin una línea JSON por caso con año, impuesto, territorio, supuestos, unidad y campos solicitados. Las respuestas esperadas se omiten.

```json
{"id":"a","tax":"IRPF","year":2025,"ccaa":"Madrid","currency":"EUR-cent","synthetic":true,"inputs":{"wage":3000025,"filing":"individual","birth":"1990-01-01"},"requested":["0545","0546"]}
```

En stdout debe devolver exactamente una línea por identificador. Los importes se expresan en céntimos enteros. Cada campo debe aparecer una sola vez.

```json
{"id":"a","boxes":{"0545":275554},"unsupported":["0546"]}
```

Para evaluar una salida congelada usa `python3 quodbench.py compare referencia.jsonl respuestas.jsonl --partial`. Por defecto, tanto rank como compare --partial devuelven un código de error ante discrepancias o cobertura incompleta. Con --descriptive el comando rank solo devuelve error si falla la ejecución de un motor. El informe conserva passed=false si faltan casillas o hay diferencias entre los motores aplicables. Un ejercicio fuera del ámbito declarado recibe not_applicable sin lanzar el proceso. Si ninguno es aplicable, la validación falla. El modo estricto original sigue exigiendo las mismas casillas y supuestos.

## Lectura de resultados

El orden autónomo asigna un punto por acierto exacto y resta un punto por error en las casillas principales de primary (0545 y 0546). Una abstención aporta cero. A igualdad de puntos se favorecen menos errores y luego menor error absoluto medio. Esta ponderación es una elección metodológica, sin calibración de impacto económico. Se excluyen del orden los motores sin cobertura y las ejecuciones inválidas. Los campos ausentes sin aviso invalidan el lote. Las magnitudes deben ser enteras con valor absoluto inferior a 2⁶³. Los puestos compartidos figuran en ranks y ties. La lista order solo ordena alfabéticamente dentro de cada empate. Los motores que cambian al invertir las entradas quedan fuera de la clasificación del núcleo autónomo. Se muestran aparte coincidencia exacta y tolerancia de un céntimo sobre emitidas, MAE, MaxAE y deltas firmados. El tiempo por caso es el del lote completo dividido por su tamaño e incluye arranque y transporte. No equivale al tiempo aislado de cálculo.

## Fuentes de 2025

- [Anualidades](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/especialidades-determinacion-cuota-integra-estatal-autonomica/anualidades-alimentos-favor-hijos/ejemplo-anualidades-alimentos-favor-hijos.html) y [compensación del ahorro](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c12-integracion-compensacion-rentas/caso-practico.html) del Manual de la AEAT. Se transcriben solo magnitudes y campos aplicables. El segundo caso se limita al ahorro de régimen común.
- Tres variantes locales comparten la [reducción del trabajo](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c03-rendimientos-trabajo/rendimiento-neto-trabajo-integrar-base-imponible/fase-3-determinacion-rendimiento-neto-reducido.html) y las escalas de [Madrid](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/gravamen-base-liquidable-general/gravamen-autonomico/comunidad-madrid.html) y [Galicia](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/c15-calculo-impuesto-determinacion-cuotas-integras/gravamen-base-liquidable-general/gravamen-autonomico/comunidad-autonoma-galicia.html). Una usa cuota acumulada y resto, otra redondea cada tramo y la tercera conserva fracciones hasta sumar todos los tramos. Esta última se añadió como control exploratorio tras obtener los perfiles de Madrid. No representan productos de terceros.
- Renta WEB Open recibe solo salario bruto en 0003, perfil individual ficticio sin hijos y sin cotizaciones declaradas. El panel de 25 salarios por comunidad concentra casos cerca de cambios de tramo y de reducción. Del resumen se extraen neto, reducido, base general gravada, dos mínimos y cuotas [0545 y 0546](https://sede.agenciatributaria.gob.es/static_files/Sede/Actualidad/Notas_prensa/2026/PRESENTACION_CAMPANA_DE_RENTA_Y_PATRIMONIO_2025.pdf#page=25).

La recaptura requiere la revisión fijada de quod-loop y acceso a la red. Usa una carpeta nueva. El segundo comando consolida los resultados para compararlos sin sobrescribir la muestra almacenada.

```sh
python3 -m rank.capture .work/pilot-new
python3 -m rank.pilot .work/pilot-new >.work/recaptured.jsonl
diff -u data/web-2025.jsonl .work/recaptured.jsonl
```

## Pruebas públicas de anualidades

```sh
python3 -m rank.annuities >.work/annuities.jsonl
python3 quodbench.py rank .work/annuities.jsonl rank/engines.json --descriptive
```

[Resultados del panel](../reports/rank-annuities.json). Los 8.000 casos proceden de las relaciones metamórficas públicas. Son los mismos ejemplos vistos por otro comparador. La referencia usa la interpretación local del [artículo 64](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#a64). Las seis discrepancias afectan a la cuota general y al total, lo que produce doce deltas por backend. La tolerancia de un céntimo ocultaría todos esos deltas. El indicador principal conserva la igualdad exacta.

[El manifiesto](../reports/web-manifest.json) conserva la huella de cada registro normalizado y su hora local de guardado expresada en UTC. Se reconstruyó desde los ficheros de captura y la CLI fijada. No contiene respuestas en bruto ni acredita por sí solo la autenticidad del servidor. Para generar otro desde un checkout limpio de la revisión fijada usa `python3 -m rank.manifest .work/pilot-new ../quod-loop`.

## Uso autónomo y generalización

`python3 -m rank referencia.jsonl motores.json mapa.json` solo necesita la biblioteca estándar y los ejecutables elegidos. El mapa identifica el impuesto y el año y vincula cada casilla a un precepto. Se exige un único impuesto y ejercicio por panel. Los perfiles duplicados, los supuestos incompatibles y los campos sin asignar se rechazan. El segundo pase invierte el orden y compara respuestas normalizadas por identificador. Es una comprobación de estabilidad frente al orden, sin garantía estadística de determinismo.

El modo `--salary-challenge` es específico del panel de salarios 2025. En cada comunidad se toman como anclas los salarios 30.000,25 y 50.000 euros. Para cada ancla se eligen 64 desplazamientos distintos de hasta 5.000 euros, con precisión de un céntimo. Las bases se mantienen dentro del mismo tramo de la [escala estatal](https://sede.agenciatributaria.gob.es/static_files/Sede/Biblioteca/Manual/Practicos/IRPF/IRPF-2025/ManualRenta2025Parte1_es_es.pdf#page=942) y de las escalas territoriales enlazadas arriba. Se calcula la variación como la diferencia entre el importe redondeado en cada punto y el importe redondeado en el ancla, medidos desde el origen del tramo. Así se conserva el residuo del redondeo del ancla. Se evitan los salarios públicos y se emiten identificadores aleatorios. Los resultados esperados se derivan de las anclas, sin reutilizar el código de los candidatos.

El panel se genera en memoria y se anuncia su huella antes de la ejecución. Al terminar los dos pases el informe publica la semilla de este panel sintético, que queda retirado de futuras evaluaciones ciegas. Usa `--replay reports/independent.json` en lugar de `--salary-challenge` para regenerarlo. Se verifica el compromiso antes de lanzar los candidatos. Las reservas privadas del protocolo interno de Quod se administran por separado y sus semillas no se publican. Los cálculos de demostración comparten código y no constituyen una clasificación de motores comerciales. La comprobación de procesos locales presupone ejecutables de confianza.


El compromiso incluye la configuración, los archivos declarados, los intérpretes, el mapa legal, la plataforma y el código evaluador. La repetición exacta requiere las mismas huellas. Un cambio de máquina o de intérprete puede exigir otra ejecución. El manifiesto de dependencias lo declara el operador. No identifica bibliotecas que este omita. La etiqueta replay y la huella del informe origen permiten distinguir la repetición de la primera ejecución.

La opción `--timing` descarta un calentamiento y cronometra nueve procesos por tamaño rotando el orden de los candidatos para uno, la mitad y el total de casos del panel principal. Se publican mediana y desviación absoluta mediana. Todas las mediciones incluyen arranque y transporte. Se comparan tamaños idénticos. No se estiman tiempos internos del cálculo fiscal.

Para una comprobación privada, `python3 -m rank.reserve DIRECTORIO` utiliza la CLI adaptada para obtener doce respuestas nuevas de Renta WEB Open en torno a cambios de reducción y de tramo. Elige un directorio restringido fuera del repositorio. Usa el archivo manifest.private creado junto a las capturas. Con --manifest-only se puede reconstruir el inventario en un directorio que ya tenga reserved.jsonl y no tenga manifest.private. Usa el fichero reserved.jsonl como referencia con `--reserved --public-panel data/web-2025.jsonl --manifest RUTA_PRIVADA` para suprimir los deltas individuales. Los paneles públicos conocidos se indican repitiendo --public-panel. El validador rechaza coincidencias de impuesto, ejercicio, territorio y supuestos. Solo puede detectar solapamientos con las muestras proporcionadas. Procesa estas entradas solo con motores locales de confianza y mantén los resultados individuales fuera del repositorio. Un lote reservado no se publica ni se utiliza para afinar candidatos.


El mapa de legislación autónomo declara tax, year, regions, fields, primary, source y reference_kind. Las categorías de referencia son external_capture, manual y derived. La categoría declarada debe corroborarse aparte. El modo manual sin acreditación externa solo ofrece diagnóstico. El informe de un panel derived es diagnóstico. No tiene orden ni veredicto fiscal. El control de igualdad completa en paneles externos sigue considerando todas las casillas. La medición por campo y el número de casos completamente exactos se publican junto al resultado principal.

Para verificar la reconstrucción del panel sin exigir los binarios originales añade `--reconstruct-only` a `--replay informes.json`. La verificación cubre la huella de los datos. No ejecuta los candidatos ni demuestra la procedencia del informe.


La modalidad external_capture requiere un manifiesto de capturas. De forma predeterminada se utiliza [web-manifest.json](../reports/web-manifest.json). Para otro panel, proporciona su propio manifiesto con --manifest. Debe declarar year, source y un diccionario captures por identificador con normalized_sha256, calculado sobre la fila JSON con claves ordenadas, formato predeterminado de json.dumps y salto de línea final. El cotejo de huellas comprueba integridad local, sin certificar el origen frente a una modificación coordinada de datos y metadatos.

Cada candidato recibe solo los perfiles de su ámbito territorial. Las filas fuera de su ámbito siguen en el denominador como no soportadas. En sistemas POSIX se inicia una sesión de procesos por candidato y se termina el grupo en caso de timeout. Este mecanismo no impide que un programa hostil se separe del grupo.


Al combinar `--salary-challenge --timing`, el cronómetro emplea lotes de 1, 2.500 y 5.000 perfiles generados con semilla fija para medición. Se informa de la diferencia entre medianas de cada par de tamaños consecutivos. Solo se divide por caso adicional si supera la suma de las desviaciones absolutas medianas. Incluye arranque y transporte, excluye preparar la entrada y no presupone linealidad. No se puntúan fiscalmente estos lotes ni se usan para resolver empates. El manifiesto declara explícitamente que no se ha verificado el cierre de dependencias del candidato.

Para obtener una clasificación en la CLI autónoma hace falta `--trusted-manifest-sha256 HUELLA`, fijada de manera independiente antes de ejecutar la comparación. El [manifiesto del piloto](https://github.com/PabloPC05/quod-bench/blob/a2662fb0da3519d7e6587186a4e1dd3fa98b83fe/reports/web-manifest.json) tiene huella `ca69c5c6da86706e7a0db170ba1e2198a679da98fc1c3f858f16ccd0d9b19cf8`. En una repetición exacta se debe volver a proporcionar la misma huella. La reserva sin huella externa permanece en modo diagnóstico.

Las anclas y tipos de la opción salarial proceden del mapa legal versionado. Su configuración se incluye en el compromiso. Para cada motor se cronometran únicamente perfiles aplicables a sus territorios y se registra submitted_cases. La estimación por caso se omite si hay menos de mil entradas aplicables o si las medianas de los extremos no se separan por encima del ruido medido.

El informe distingue el resultado externo (`external_passed`) de los controles de generalización (`diagnostic_controls`). Para obtener `passed` deben superarse ambos cuando hay controles. El modo `--descriptive` permite inspeccionar discrepancias sin devolver error fiscal. No silencia los fallos de ejecución. La huella que aporta el operador acredita coincidencia de bytes con su copia de confianza. La autenticidad de la captura y las dependencias externas deben verificarse aparte.

El generador salarial está limitado a IRPF 2025 y a dos anclas por comunidad. Los gastos, coeficientes e importes se declaran en `rank/law.json`. Otros ejercicios admiten paneles propios sin este generador. El estado `inconclusive` pide contraste independiente, incluso cuando hay una discrepancia de un céntimo. Un motor de otro ejercicio queda fuera de estos controles.

Para repetir las cuatro capturas públicas de redondeo con la CLI fijada, ejecuta `QUOD_LOOP=/ruta/al/checkout python3 -m rank.half_cent .work/nueva-muestra`. Se conecta a Renta WEB Open con entradas exclusivamente sintéticas. Usa una carpeta nueva. Compara los registros normalizados y conserva sus metadatos separados de los originales.

En el núcleo autónomo, `outside_scope` cuenta los campos ajenos al territorio declarado. `coverage` se refiere al panel completo y `applicable_coverage` solo al ámbito declarado. Las abstenciones y su tasa usan este último denominador. La reserva se contrasta con todas las huellas de `public_inventory` y los paneles adicionales indicados. Mantén ese inventario al promover una regresión.

Los casos a medio céntimo se contrastan con Renta WEB. El generador decimal de reducción muestrea sin esos empates porque las cuatro capturas demuestran que un único criterio de redondeo de la reducción no reproduce ambas ramas. El panel público v2 mantiene los cuatro casos en la evaluación externa.

La ejecución local requiere POSIX. Cada proceso recibe la entrada por stdin, con límite de 64 MiB en stdout y descarte de stderr para evitar almacenar trazas privadas. Al terminar el proceso se cierra su grupo. Usa exclusivamente candidatos de confianza. No hay aislamiento del sistema de archivos ni de la red. `python3 scripts/core_tests.py` ejecuta las pruebas autónomas e imprime sus conteos y las huellas de los archivos principales.
