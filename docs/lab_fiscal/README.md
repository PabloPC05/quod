# Acelerar la formalización de Quod

Ensayo local del 22 de diciembre de 2026 sobre `7efe9293`. Recomiendo empezar por **plantillas con parámetros revisados y compilación por lotes**. Dejaría la escritura libre de Catala a Luna con revisión de sintaxis y cruce ciego. Los dos modelos locales probados necesitan más trabajo antes de confiarles la extracción.

## Ejecutar el lote

Desde la raíz de esta rama, con los commits locales de la prueba disponibles, ejecutar `python3 scripts/lab_fiscal/batch.py "$(mktemp -d)/lote"`. El [ensayo](batch.jsonl) de los tres tickets tardó 0,297 s sumando generación, cotejo byte a byte con los archivos ensayados en 134e4736, consulta de los doce cierres y escritura. Produjo tres módulos y tres ficheros de fronteras. Dos pares quedan en `candidate` y uno en `blocked`. El comando continúa tras una incidencia y devuelve error si falta evidencia o hay deriva. Reproduce el lote congelado sin ejecutar Clerk ni otorgar validaciones. Para repetir las pruebas completas véase el final.

## Qué pasó al probar artículos pendientes

| Ticket | Patrón ensayado | Coder + Oracle por motor | Resultado |
| --- | --- | ---: | --- |
| W2-BI-17, Bizkaia 77 y 78 | Minoración de una parte de la cuota, dos suelos | 7 + 10 | Candidato técnico |
| W5-IP-05, Patrimonio 4.Nueve | Exención limitada con resto | 7 + 10 | Candidato técnico tras corregir la referencia |
| W2-NA-29, Navarra 62.6 y 62.8 | Dos bases con topes independientes | 7 + 14 | Aritmética aprobada, cierre bloqueado |

Los tres ficheros faltaban en la base y en `origin/main` local `7a81dee1`. No figuran en la cohorte de veinte. Se escogieron por su tamaño y estructura después de leer los contratos. Es una muestra dirigida. Las plantillas se diseñaron para estos tickets y la tasa observada no estima su capacidad de generalización.

El Planner corrigió 224–226 a 212–212 en IP, commit `d327735b`. La huella del documento era correcta aunque las líneas apuntaban a notas históricas. Se mantuvo la metadata. El Oracle suspendió la elaboración de casos hasta la corrección. La revisión de IP conserva la duda documental A-12. En Navarra faltan dos condiciones observables en la interfaz, rendimientos del trabajo y acreditación de las aportaciones políticas. La declaración de la entidad por sí sola puede dar 90 euros indebidos por concepto. N-D-14 sigue abierta para tributación conjunta. Requiere decisión y nueva revisión del contrato.

Los [cruces](cross.json) pasaron tipado global, fronteras y 55 casos en cada uno de OCaml, Python y C. El Oracle trabajó con fuentes y especificaciones congeladas en ramas separadas. Los casos reservados permanecen fuera del informe y de los prompts. Auditoría independiente y cierres de los cuatro roles en las ramas de resultados.

| Rama local | Commit | Evidencia |
| --- | --- | --- |
| lab/candidates | 0569d862 | Bizkaia e IP registrados como pendientes. 34/34 por motor, tipado global, check_repo con 150 avisos y collect_reports estricto en verde |
| lab/results | 134e4736 | Tres tickets registrados. check_repo y cierre estricto en rojo por 11 observaciones de cuatro roles sobre las tres dudas de Navarra |
| lab/formalizacion | Este informe | Herramientas, resultados agregados y referencia IP corregida. Sin cambios en src |
| lab/luna-draft | 4dba8d55 | Ensayo de escritura directa y reparación sobre los dos tickets forales |

Ningún candidato está validado por AEAT. No se hicieron liquidaciones completas, contraste oficial, fuzzing de los módulos ni Wave Gate. No se fusionó nada en main. No promover la rama de resultados.

## Inventario y priorización

El [inventario](inventory.json) cuenta 394 ficheros de módulo, 365 con código efectivo y 29 esqueletos según la comprobación del repositorio. Entre los 430 tickets de fragmentos de oleadas 2, 4, 5 y 6 hay 122 pendientes, 93 sin archivo y 29 esqueletos. Faltan 45 de Navarra y 29 de Bizkaia. El generador original admite 15/320, todos ya con código. Las familias derivadas del nombre sirven para ordenar la lectura. W4-IS-10 y W4-IS-11 no pasan la comprobación individual de metadata del inventario.

El [índice general](triage.json) abarca 39 normas, con 459/6.898 preceptos computacionales auditados y cero validados por AEAT. Bizkaia no está indexada. De 6.289 preceptos sin módulo, 107 tienen plan. Sobre los 6.182 restantes, las señales excluyentes por orden de prioridad son vigencia (931), excepciones (967), tabla (57), porcentaje e importe (65), solo porcentaje (180), solo importe (76) y otros (3.906). Las notas de consolidación pueden disparar señales. El detector numérico reconoce enteros y puntos de millares. Revisar primero las 57 posibles tablas y los 65 pasajes mixtos, comprobando siempre base, cuota, requisitos, remisiones y redondeo antes de congelar. Los recuentos de tickets y de preceptos miden cosas distintas y se solapan.

[Parámetros](../../scripts/lab_fiscal/parameters.json) con unidad, tipo, valores fechados, período de simulación, instantánea, ruta, intervalos y huellas. El ejercicio de simulación no acredita por sí mismo efectos legales. Se cotejan MANIFEST, bytes, contrato completo, metadata del fragmento y del ticket y cifras. El generador admite solo tres contratos conocidos y escribe a un directorio nuevo. [Cambios](changes.json) compara versiones reales pre2027 y consolidadas, con ocho preceptos modificados y una disposición añadida entre LIRPF, RIRPF y Cataluña. No cambia la versión aplicable. La verificación local de las 44 fuentes pasó. No se consultan actualizaciones remotas del BOE.

## Alternativas de extracción

Siete pasajes fijados de Navarra 62.6, 62.8, 62.9.c y 64.1 y Bizkaia 77, 78 y 93. Se exige JSON exacto con listas ordenadas de porcentajes y euros explícitos, sin duplicados. El caso sin cifras también puntúa. Los pasajes y respuestas numéricas se fijaron antes de ejecutar los modelos. El programa de extracción se diseñó viendo los formatos. La puntuación mide extracción numérica y formato, no interpretación jurídica.

| Método | Exactos | Segundos por los siete | Carga local adicional |
| --- | ---: | ---: | ---: |
| [Expresiones regulares](regex.jsonl) | 7/7 | 0,000418 | — |
| [Luna](luna.jsonl) | 7/7 | 94,69 | — |
| [boe-extractor](ex.jsonl) | 2/7 | 4,68 | 0,84 |
| [boe-extractor con esquema](ex-schema.jsonl) | 2/7 | 3,74 | 0,84 |
| [boe-extractor con gramática](ex-grammar.jsonl) | 3/7 | 3,48 | 0,64 |
| [Tyness](ty.jsonl) | 0/7 | 44,44 | 8,97 |
| [Tyness con esquema](ty-schema.jsonl) | 0/7 | 42,57 | 0,84 |
| [Tyness con gramática](ty-grammar.jsonl) | 0/7 | 7,05 | 0,83 |

Tiempo de petición sin lectura de fuentes ni descarga. Luna incluye el arranque de sesión aislada por pasaje. Los locales mantienen un servidor por serie. Q4_K_M, llama.cpp b1b770d90, temperatura cero, semilla 13, máximo 192 tokens. Tyness no entregó JSON procesable en las dos primeras series. Con gramática fija ambos entregaron JSON, con errores numéricos. La última variante usa completado en vez de chat y modifica dos factores a la vez. No atribuir el cambio únicamente a la gramática. Revisiones y SHA-256 en [local.py](../../scripts/lab_fiscal/local.py). Los pesos suman 2,66 GB. Sin tarifa por llamada en local, sin medición eléctrica. Luna usó 1.988 tokens de entrada y 109 de salida. No hay tarifa monetaria observada.

## Redacción, compilación y caché

En los dos tickets forales, [Luna](draft.jsonl) tardó 30,45 s en redactar los cuerpos, con 1.275 tokens de entrada y 695 de salida. Los dos fallaron el tipado por sintaxis de declaraciones en el cuerpo (`52e248ad`). Tras corregir mecánicamente definiciones, conversiones y paréntesis (`60f58b5f`), los dos compilaron y pasaron los 34 casos iniciales por motor, 10 generados y 24 independientes. La corrección se diseñó después de ver los errores y solo admite las huellas revisadas. Las plantillas se ampliaron después con cuatro casos forales y el bloque de IP. La [mediana](profile.json) de 11 ejecuciones de validación y generación de los tres módulos más fronteras fue 7,47 ms en memoria. No incluye análisis humano, diseño, preparación del Oracle ni compilación.

| [Medición](bench.jsonl) sobre 5668d220 | Tipado global | Tests de los tres motores | Total |
| --- | ---: | ---: | ---: |
| Lote frío | 52,845 s | 32,428 s | 85,273 s |
| Lote con caché local | 56,667 s | 12,003 s | 68,670 s |
| Por ticket con caché local | 58,112 s | 24,989 s | 83,101 s |

Una pasada en ese orden, con carga concurrente. Agrupar redujo un 52 % el tiempo de tests en caliente y un 17 % el total observado. El tipado global se repitió siempre. El lote empieza en worktree nuevo, exige revisión limpia e invariable, comprueba los módulos regenerados y el número de casos por motor. Solo reutiliza artefactos nativos dentro de la misma sesión de Nix y el mismo árbol. No almacena aprobaciones. Mantener el cruce individual obligatorio. Los cruces de IP, Bizkaia y Navarra tardaron 88,81, 305,83 y 194,59 s de reloj con espera de plaza incluida. No son tiempos de CPU ni una comparación controlada con el lote.

El piloto histórico de [veinte](../../../quod-loop/docs/pilotos/2026-12-22-veinte/README.md) registró 16/20 iniciales, 19/20 tras reparación y 37 min 58 s. Su unidad incluye integración y supervisión. No extrapolar un factor de aceleración de extremo a extremo desde esta muestra.

## Reproducción local

Desde la raíz de lab/formalizacion, Python 3.11 o posterior. Los hashes de ramas experimentales son locales. Los modelos requieren llama-server y descarga si falta el GGUF. Luna requiere el transporte de quod-loop `5d09c37c`, Node 26 y Codex autenticado. Las llamadas a Luna consumen cuota. No enviar controles.

```sh
python3 scripts/lab_fiscal/test_lab.py
python3 scripts/lab_fiscal/inventory.py
python3 scripts/lab_fiscal/triage.py --rows > /tmp/lecturas-quod.json
python3 scripts/lab_fiscal/changes.py
python3 scripts/lab_fiscal/profile_lab.py
python3 scripts/lab_fiscal/extract.py regex
python3 scripts/lab_fiscal/extract.py luna
out=$(mktemp -d)
for id in W2-BI-17 W2-NA-29 W5-IP-05; do
  python3 scripts/lab_fiscal/generate.py "$id" "$out/$id"
done
python3 scripts/lab_fiscal/draft.py "$out/luna"
python3 scripts/lab_fiscal/review_draft.py "$out/raw"
python3 scripts/lab_fiscal/review_draft.py "$out/repaired" --repair
for m in ty ex; do
  for mode in '' --schema --grammar; do
    python3 scripts/lab_fiscal/local.py "$m" "/tmp/qfastlab/$m-full.gguf" $mode
  done
done
```

El benchmark usa el árbol de cruce con los controles ya incorporados. Ejecutarlo como integrador, sin abrir esos casos al redactor. Los cruces individuales usan la base cableada y los commits de cada rol.

```sh
lab=$PWD
tmp=$(mktemp -d)
git worktree add --detach "$tmp/run" 5668d220
(cd "$tmp/run" && nix develop --command scripts/clerk_slot.sh python3 "$lab/scripts/lab_fiscal/bench.py")
git worktree remove "$tmp/run"
nix develop --command python3 scripts/cross_check_wave2.py W2-BI-17 --base d4a08776 --coder-branch 8780622d --oracle-branch 5dabec10 --json
nix develop --command python3 scripts/cross_check_wave2.py W2-NA-29 --base d4a08776 --coder-branch 1d9148ea --oracle-branch 5dabec10 --json
nix develop --command python3 scripts/cross_check_wave2.py W5-IP-05 --base d4a08776 --coder-branch 9ddec036 --oracle-branch 2234ce5a --json
```

En lab/candidates y lab/results ejecutar por separado `python3 scripts/check_repo.py` y `python3 scripts/collect_reports.py --strict`. El fallo de Navarra en la segunda rama es deliberadamente visible.
