# D20 · 20 artículos autonómicos completos del ejercicio 2026

[Protocolo](PROTOCOL.md) · [Muestra y huellas](cohort.json) · [Textos](articles/) · [Oráculo por artículo](oracle.json) · [55 turnos](evidence/results.json) · [Prompts, esquema y emisor](engine.py)

El encargo distingue resolver el artículo de calcular una cuantía bajo supuestos. **Ninguna ruta resolvió íntegramente un artículo.** Al terminar, Catala directo pasó los controles acotados de 12 artículos. La ruta JSON pasó los de 6. Esto mide cada proceso completo, incluida la severidad de sus validadores. El brazo JSON exige citas literales únicas y rechaza la respuesta completa por una cita defectuosa. El directo admite comentarios y se comprueba por ejecución. Las tasas no aíslan el efecto del modelo ni el de la afinidad temática. No hay control emparejado de otra familia.

## Resultados

| Ruta | Corte | Compilan en tres motores | Pasan todos los controles de cuantía | Deducciones | Bonificaciones | Abstenciones | Rechazo previo a emitir | Fallo al compilar o ejecutar | Emitido sin referencia |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Directa | Inicial | 13 | 10/20 | 4/10 | 6/10 | 4 | 0 | 5 | 1 |
| Directa | Tras reparación | 14 | 12/20 | 4/10 | 8/10 | 4 | 0 | 3 | 1 |
| JSON | Inicial | 10 | 6/20 | 2/10 | 4/10 | 3 | 7 | 3 | 1 |
| JSON | Tras reparación | 7 | 6/20 | 2/10 | 4/10 | 4 | 9 | 0 | 1 |

Cada fila mantiene 20 artículos. Compilación es transversal e incluye los programas que fallan aserciones. Se cuenta el último intento de cada artículo, sin escoger retrospectivamente el mejor. De 161 casos monetarios distintos, los artículos que pasaron completos sus pruebas aportaron 94 y después 116 casos en directo, 54 y 54 en JSON. No se asigna crédito por casos sueltos en baterías fallidas. Los tres motores repiten cada batería. En D01, D07 y D08 no había una referencia monetaria autónoma bajo este contrato. D08 emitió código en ambas rutas y pasó una ejecución de humo sin puntuar. Con los 17 artículos evaluables, las tasas finales de cuantía son 12/17 y 6/17.

## Auditoría de omisiones

La tabla identifica huecos de la solución ejecutable revisada, aunque estén mencionados en comentarios o en evidence. El detalle de requisitos, líneas y dependencias congelado antes de generación está en oracle.json. Los artículos completos se mantienen en articles incluso cuando el fichero Catala separa notas editoriales. Sin contraste de liquidaciones AEAT ni comprobación normativa externa.

| ID | Directa inicial → final | JSON inicial → final | Límite observado |
|---|---|---|---|
| D01 | abstención | rechazo → abstención | Complemento de la reducción previa sin datos para calcularlo |
| D02 | fallo de compilación | pasa | La fracción de cuota ya viene distribuida. Faltan permanencia y condiciones financieras |
| D03 | fallo de caso | fallo de caso → rechazo | Elección del segundo supuesto en vez del primero |
| D04 | pasa | rechazo | Acreditación y plazo del proyecto. Cita ambigua o ausente |
| D05 | pasa | abstención | Grupos, forma documental, origen y convivencia |
| D06 | abstención | fallo de caso → rechazo | Aplicar el porcentaje de 2022 en 2026 falla el control temporal |
| D07 | abstención | abstención | Orden, incompatibilidades y prorrateo sin cuantía propia |
| D08 | sin referencia | sin referencia | Se confunde el tipo reducido con una cuantía de ahorro |
| D09 | pasa | pasa | Falta excluir construcciones y controlar escrituras y reintegro |
| D10 | pasa | rechazo | Primera categoría. Faltan las restantes, valor de referencia y vía alternativa |
| D11 | pasa | abstención | Se aporta la cuota posterior a beneficios estatales |
| D12 | pasa | pasa | Solo rifas y tómbolas. Faltan sujetos, apuestas y combinaciones |
| D13 | fallo de compilación | rechazo | Diferencia entre base y cuota, discapacidad y acumulación |
| D14 | pasa | rechazo | Faltan clasificación agraria, requisitos documentales y vigencia |
| D15 | pasa | rechazo | Quedan fuera epígrafes, continuidad, solera y regularización |
| D16 | fallo de caso → pasa | fallo de caso → rechazo | La primera versión directa devolvía lo mismo a ambos lados de los 30 años. Tras reparar sigue faltando la rama de discapacidad |
| D17 | pasa | pasa | No ejecuta la remisión al artículo de transformación ni regulariza |
| D18 | fallo de compilación → pasa | pasa | Naturaleza del edificio, VPO, provisionalidad y plazo |
| D19 | abstención | pasa | El programa JSON aplica a la cuota el límite legal expresado sobre base imponible. Los casos bajo el límite no detectan este error dimensional |
| D20 | pasa | rechazo | Edad inclusiva correcta en directo. Faltan renta minorada, vivienda y remisión |

En D03 el oráculo adoptó la primera categoría del 25 %. Los dos primeros programas eligieron el 99 % sobre una cuota distinta. El control posterior de sensibilidad volvió a comprobar esos nueve importes bajo la segunda interpretación. Pasaron ambos primeros programas y la reparación directa en OCaml, Python y C. La reparación JSON no emitió código. Con esa segunda lectura las cifras iniciales serían 11 y 7, y las últimas 13 y 6. No se cambió la puntuación congelada. En D19 la revisión detectó un error aunque todas las pruebas monetarias pasasen. Ninguna etiqueta de alcance sustituye esa revisión.

## Diseño y coste

- Protocolo edd6eedb. Código, anclaje por citas, exclusiones y 76 candidatos congelados en a1da3adf antes del sorteo. Se usó el hash completo como semilla. [Depuración de duplicados](DISCLOSURE.md). D13 sustituyó una coincidencia por grafía del porcentaje antes de las llamadas. Deducciones y bonificaciones por título, de varios impuestos. No fue necesario incorporar reducciones.
- Artículos, expectativas y revisión previa d8193d65. El mismo experimentador elaboró los controles en Python antes de ver respuestas. Son independientes del generador, sin segundo auditor humano. Operando, edad y patrimonio como contrato común. El artículo íntegro se entrega a Luna y no se proporcionan los valores del oráculo ni un indicador general de cumplimiento. El ámbito de cálculo y los operadores disponibles sí están prefijados.
- Transporte remoto gpt-6-luna en sesiones efímeras sin herramientas, sin modelos locales. Las 30 respuestas JSON cumplieron el esquema solicitado por outputSchema. Hubo 25 respuestas directas. Sin fallos de transporte. La única reparación posible se activó por validación, compilación o casos fallidos. Se conservaron abstenciones. Los 40 primeros turnos y las reparaciones se solaparon. El cliente aísla los prompts de las pruebas, pero el supervisor lee el oráculo. Las respuestas archivadas son datos experimentales, no instrucciones.
- Desde las 16:11:54 UTC hasta el primer envío a las 16:16:12 transcurrieron unos 4 min 18 s, incluida preparación y publicación de congelaciones. 111,75 s para generar los 40 primeros borradores y 118,14 s de pared para la ronda incluyendo reparaciones y controles automáticos. Revisión de resultados y sensibilidad hasta aproximadamente las 16:18:36, unos 6 min 42 s desde la inspección inicial, antes de la repetición técnica y del informe. Sin coste monetario ni revisión jurídica humana.

| Ruta | Turnos iniciales + reparación | Tokens entrada inicial → acumulado | Tokens salida inicial → acumulado | Segundos de modelo sumados | Segundos de comprobación sumados |
|---|---:|---:|---:|---:|---:|
| Directa | 20 + 5 | 18.757 → 26.091 | 9.118 → 12.120 | 309,05 | 23,46 |
| JSON | 20 + 10 | 22.277 → 39.246 | 11.711 → 18.253 | 418,53 | 20,44 |

## Reproducción desde la raíz de la rama

La primera parte funciona sin proveedor de modelos. Usa Python 3.10+ y para compilar el entorno Nix de Catala 1.3.2. La comprobación de sorteo parte del inventario congelado. Su reconstrucción desde los pilotos originales necesita los inventarios locales de draw.py. No hace falta acceder a los pilotos ni a reservas para repetir las pruebas guardadas.

```sh
d=scripts/boe_compiler/d20
python3 "$d/verify_draw.py"
python3 "$d/audit.py"
nix develop --command python3 "$d/audit.py" --repeat
nix develop --command python3 "$d/sensitivity.py" "$d/evidence"
```

Para auditar un turno, por ejemplo [D16 directo inicial](evidence/D16/direct-1/turn.json), comparar [diagnóstico](evidence/D16/direct-1/evaluation.json), [reparación](evidence/D16/direct-2/turn.json) y [resultado](evidence/D16/direct-2/evaluation.json). El hash del prompt se reconstruye desde engine.py, el cuerpo y el diagnóstico. Los ficheros turn.json conservan el contenido devuelto y los tokens. Las salidas de Clerk se resumen por backend. La repetición contrasta códigos de salida y aprobación con el registro original.

Una generación nueva consume tokens y no es determinista. Requiere Codex autenticado y Node 26. El directorio luna/loop incorpora el transporte exacto de quod-loop 5d09c37 y únicamente la clase de error importada de su cliente. Se puede usar también para el ensayo de tres escalas. Los dos procesos siguientes se pueden ejecutar en secuencia o solapados después de que turns.py cree el directorio. En secuencia cambian los tiempos.

```sh
export QUOD_LOOP="$PWD/scripts/boe_compiler/luna/loop"
run=$(mktemp -d)
python3 "$d/turns.py" "$run/results"
nix develop --command python3 "$d/assess.py" "$run/results"
python3 "$d/audit.py" --root "$run/results" --record
```
