# Luna, JSON jurídico y Catala directo

Ensayo local del 22 de diciembre de 2026. Dos rutas de generación para el mismo contrato de escala sobre base monetaria. El texto y el ejercicio se conservan en article.md y source.json. Cada prompt incluye únicamente las instrucciones comunes, el formato de la ruta y el artículo íntegro. El ejercicio de las fuentes es 2026 y no se pidió inferir vigencia al modelo. El JSON declara una operación de escala, valores y líneas de origen y pasajes clasificados. El operador de escala reutiliza el emisor de ../compiler.py. La interfaz común revela la familia, sin facilitar importes, fórmulas ni predicados específicos del artículo. La ventaja de disponer de un emisor escrito de antemano forma parte del método.

## Transporte y congelación

Node 26.13.1. El transporte verifica el SHA-256 del archivo luna_transport.ts de quod-loop 5d09c37. El adaptador solo añade outputSchema a turn/start en memoria cuando se pide IR. Mantiene el aislamiento del cliente, sin exposición de herramientas, memoria ni contexto del repositorio. Modelo remoto gpt-6-luna. Cada turno se inicia en una sesión efímera. Una reparación recibe el texto previo y el primer diagnóstico abreviado. La respuesta directa se valida como dos bloques Markdown. La IR recibe validación estructural local adicional y validación de procedencia. Nunca se reintenta silenciosamente sin esquema.

La sonda pidió texto libre y devolvió el objeto cuyo único valor admisible figuraba exclusivamente en el esquema, guardado en probe.json. Es evidencia de Structured Outputs observado en este transporte, sin acceso a los mecanismos internos del proveedor. Hubo seis JSON válidos de seis en la comparación. Cinco fallaron controles posteriores. Ninguno usó solo validación local.

Desarrollo con el texto de public.json A20-01, comprobado contra la fuente. No se usaron sus convenciones ni paneles privados. 65/65 casos derivados del texto en cada motor para IR, error sintáctico para la ruta directa. 12,98 s y 680/549 tokens para IR, 16,88 s y 550/807 para directa. La sonda aparte consumió 86/16 tokens. No hubo selección de candidatos usando la reserva.

Se congelaron el emisor, validador, mensajes, esquema y comprobador en e7e6d9e5. Después se eligieron las tres primeras comunidades por orden alfabético que quedaban fuera de las muestras anteriores del compilador, con una escala en la cabecera. Inéditas para este ensayo, sin garantía sobre el entrenamiento del modelo. El lector independiente de tablas de run.py adapta el signo inicial, espacios de millares y columna ordinal solo para calcular resultados esperados. Se fijó antes de consultar a Luna en 36fcaa26. La selección la hizo el experimentador. No es una reserva externa. Los casos se generaron antes de cualquier respuesta con aritmética decimal independiente, cuota fija publicada, suelo máximo admisible y redondeo final. Comparten la hipótesis de cálculo del emisor. Se cubren cero y cada umbral con −0,01, 0, +0,01, +0,05, +1 y +100 euros, descartando duplicados y negativos.

## Resultado original y control posterior

| Ruta | Turno | Artículos que pasan / 3 | Tokens entrada / salida | Suma de segundos de Luna |
|---|---|---|---|---|
| IR | Inicial | 0 | 2679 / 2251 | 47,91 |
| IR | Reparación | 0 | 4507 / 1913 | 41,77 |
| Directa | Inicial | 0 | 2289 / 1798 | 40,68 |
| Directa | Reparación | 0 | 3548 / 1707 | 38,95 |

Dos sesiones concurrentes, pruebas serializadas con flock. La ejecución inicial con reparaciones y controles tardó 88,98 s de pared incluida preparación automática de 0,004 s. Los segundos por turno con esperas y comprobaciones están en evidence/control/summary.json. Los turnos directos y el único IR aceptado fallaron antes de ejecutar aserciones. Los otros cinco no emitieron Catala. El error común de empaquetado consistió en anteponer también las líneas editoriales de cita, que Catala procesa como directivas. El diagnóstico de la reparación directa quedó condicionado por ese error del experimento.

Control fuera de medición, 9,80 s. replay.py conserva el artículo íntegro aparte y omite exclusivamente notas editoriales small en el texto adjunto al Catala. No altera respuestas, reglas ni pruebas. Las seis respuestas directas seguían con errores de sintaxis en los tres motores. La IR reparada castellano-manchega ejecutó 29/29 en OCaml, Python y C. Quedan 88/117 casos sin ejecutar en la mejor ruta. Los tres motores repiten la misma batería. Sin comparación causal ni conclusión de superioridad general. Desde la inspección a las 16:01 UTC hasta revisar las mediciones y verificar los archivos a las 16:07:35 transcurrieron unos 6 min 35 s incluyendo trabajo simultáneo en el dossier y esperas. No es una medida de trabajo humano exclusivo.

## Revisión de cobertura del artículo

Cero artículos íntegros acreditados en ambos métodos. El dominio se limita a una base liquidable general ya determinada, en euros, no negativa. No hay excepción material explícita detectada en los cuerpos de estas tres tablas. Los cambios de tramo son reglas de cálculo. No se acreditaron vigencia, residencia, procedencia de la base ni composición con el resto del impuesto. Los comentarios del método directo no son reglas verificadas. Las etiquetas del modelo tampoco sustituyen una comprobación semántica.

| Fuente y pasajes locales | Requisito y dependencias | Resultado y omisión |
|---|---|---|
| Asturias 2, línea 3 y filas 7–14 | Base general, ocho intervalos. Notas 16 y 18 | 47 casos previstos. Ambas IR chocaron en la atribución de líneas. El lector de producción tampoco acepta guion inicial y millares con espacios. |
| Canarias 18 bis, línea 3 y filas 7–13 | Base general, remisión al art. 74.1 de la Ley 35/2006 y redacción citada de la Ley 39/2010. Notas desde 15 | 41 casos previstos. La remisión queda sin resolver. Ambas IR fallan en línea 6. El validador tampoco admite la quinta columna ordinal. |
| Castilla-La Mancha 13 bis, línea 3 y filas 8–12 | Base general IRPF, cinco intervalos. Nota 14 | 29 casos previstos. Primera IR desalineada en línea 7. La segunda cubre las líneas pero omite verificar la anchura publicada. Solo ejecutable tras corregir empaquetado. |

La IR no soporta condiciones ejecutables generales, composición interartículo ni excepciones fuera del operador. El validador detecta filas omitidas y lista líneas sin clasificar. Las filas de procedencia rechazada no reciben crédito. Una línea etiquetada puede estar mal interpretada.

## Reproducir desde la raíz de este worktree

La primera orden verifica sin API los doce turnos, fuentes, tokens, rechazos y programas. Para repetir solo el control de compilación con las respuestas guardadas se necesita Nix. Las llamadas nuevas son estocásticas y consumen tokens. No ejecutar dos mediciones en la misma carpeta.

```sh
d=scripts/boe_compiler/luna
python3 "$d/verify.py"
run=$(mktemp -d)
nix develop --offline --no-write-lock-file --command python3 "$d/replay.py" "$d/evidence/evaluation" "$run/control"
# Solo para repetir las llamadas reales con la sesión iniciada de Codex
export QUOD_LOOP="$HOME/quod-loop"
python3 "$d/experiment.py" "$QUOD_LOOP/tmp/A20-20261222-01/public.json" "$run/dev"
nix develop --offline --no-write-lock-file --command python3 "$d/run.py" "$run/new"
nix develop --offline --no-write-lock-file --command python3 "$d/replay.py" "$run/new" "$run/new-control"
```

Para repetir la sonda desde bash se puede usar la entrada siguiente.

```sh
echo '{"prompt":"Responde únicamente con el texto libre hola.","schema":{"type":"object","properties":{"probe":{"type":"string","enum":["xyz72"]}},"required":["probe"],"additionalProperties":false}}' | node scripts/boe_compiler/luna/transport.mjs
```

En evidence se conservan mensajes, respuestas, salidas de comprobación por motor, extractos del diagnóstico OCaml y casos. Las mediciones no suponen certificación AEAT. No se modificaron las ramas de los pilotos ni main.
