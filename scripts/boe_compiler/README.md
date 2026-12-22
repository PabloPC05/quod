# Compilador experimental de artículos del BOE

## Ensayos auditables de esta rama

- [D20, comparación de 20 artículos y 55 turnos](d20/README.md). Incluye los textos, pruebas, resultados por motor y comandos de reproducción sin Luna.
- [Tres escalas con Luna](luna/README.md). Los controles posteriores están en [transcripción](luna/evidence/transcription.json), [reparación directa](luna/evidence/clean-retry/) y [anclaje por valores](luna/evidence/anchor/). Tras la medición se comprobaron 20 de 20 ternas numéricas correctas y cero líneas exactas de 20 al primer intento. El control de anclaje posterior pasó 117 casos por motor, con la prosa pendiente. Las tres reparaciones directas adicionales fallaron al compilar.
- El resto de este documento corresponde al compilador determinista anterior a Luna. Para revisar solo la aportación de la rama, usar la base 1964d41a.

## Uso del compilador determinista

Desde la raíz del worktree, con Python 3.10+ y un directorio de salida nuevo, se puede ejecutar así.

```sh
python3 scripts/boe_compiler/compiler.py articulo.md --source ID_DE_NORMA --year 2026 --out salida
```

La entrada es un artículo íntegro en UTF-8 en el formato Markdown de las fuentes de Quod. El CLI acepta los metadatos declarados. La herramienta de medición comprueba además la huella de la norma en el manifiesto, extrae desde la cabecera hasta la siguiente y obtiene de él el ejercicio y la fuente. La selección solo contiene rutas y cabeceras. No hay acceso a red ni a modelos en ejecución.

* El JSON conserva el original por línea, su SHA-256 global, secciones, hechos tipados, reglas, referencias y pasajes pendientes. Los números de línea empiezan en 1 dentro del artículo. La forma normalizada sirve solo para reconocimiento.
* La gramática reconoce escalas de cuatro columnas con cuota fija publicada, tramos contiguos desde cero y último tramo abierto. Evalúa sobre base no negativa, en decimal hasta la conversión final. El otro patrón admite un tipo general y una excepción por edad estricta con prioridad Catala. Este último solo tiene pruebas sintéticas. La fórmula pertenece al operador de escala común. Ninguna regla consulta la identidad de la norma.
* Código 0 significa cobertura sintáctica completa del cuerpo dentro de la gramática. Código 2 con JSON indica cobertura parcial. Con reglas reconocidas se emite Catala incluso si hay pendientes. **Comprobar el estado antes de usarlo**. Sin reglas no se crea un fichero Catala ficticio. Los programas se ejecutan por separado y pueden repetir nombres de scope.
* No se infiere la vigencia por ejercicio. Las notas editoriales en bloques small quedan en JSON y fuera del cálculo. Las remisiones se detectan léxicamente y no se resuelven. La segmentación depende de líneas y marcadores sencillos. No se cubren requisitos arbitrarios, excepciones múltiples ni prosa fiscal general. La integridad de la selección, títulos y notas requiere revisión. La cobertura no acredita validez fiscal ni coincidencia con AEAT.

## Reproducción

```sh
nix develop
clerk start
python3 -m unittest discover -s scripts/boe_compiler
d=scripts/boe_compiler
run=$(mktemp -d)
python3 "$d/measure.py" "$d/evidence/selection.json" "$run/primera"
python3 "$d/measure.py" "$d/evidence/selection2.json" "$run/segunda"
cat "$run/primera/report.json"
catala interpret -s ProgressiveScale --input '{"base_amount":14000}' "$run/primera/0/out/article.catala_en.md"
```

El medidor verifica la huella del compilador, vuelve a leer las columnas originales con un lector separado, calcula en céntimos y compara con el intérprete de Catala 1.3.2. Usa cero y, por inicio de tramo, el umbral, ±0,01 €, +1 € y +100 €, sin duplicados ni negativos. Comparte la hipótesis de cálculo del compilador. No hay oráculo externo. Revisar también los campos failure, errors y pending del informe. Los tiempos automáticos incluyen extracción, proceso Python, verificación literal, typecheck del programa e interpretación cuando existe código.

## Registro del 22 de diciembre de 2026

Quod Bench eligió rutas y cabeceras después de cada congelación. Madrid y Andalucía fueron desarrollo (2 completos, 48 casos). La primera muestra contiene cuatro escalas y un mínimo exento como control. La segunda incluye tres escalas nuevas. Cada fila usa su propia versión y muestra, sin sumar repeticiones.

| Fase | Compilador | Completos | Con Catala | Errores / casos ejecutados | Segundos automáticos | Evidencia JSON |
|---|---|---:|---:|---:|---:|---|
| Ciega 1 | bc661f4c | 0/5 | 1/5 | 0/24 | 0,730 | blind |
| Reparación 1 | 3a451d09 | 2/5 | 4/5 | 0/116 | 2,684 | repaired |
| Ciega 2 | 3a451d09 | 0/3 | 1/3 | 0/44 | 1,224 | blind2 |
| Repetición final 1 | 954650e5 | 2/5 | 4/5 | 0/116 | 2,970 | final-1 |
| Reparación 2 | 954650e5 | 2/3 | 3/3 | 0/127 | 3,361 | final-2 |

Para reproducir las dos pruebas ciegas originales, usar respectivamente los commits 0e8935cf y a01d6b80 en worktrees separados. Incluyen el medidor y la selección con la huella congelada correspondiente. Los JSON están en evidence/. La primera ejecución de desarrollo necesitó inicializar la biblioteca estándar con clerk start. En la segunda reparación se amplió la prueba de referencias para exigir también la ley detectada.

La primera versión rechazó variantes de unidades y preámbulos. La segunda aún rechazaba cabeceras con unidad en el párrafo anterior o con límite expresado desde el inicio. La versión final reconoce los cuerpos de Galicia 4, Cataluña 611-1, Aragón 110-1 y Baleares 1. Murcia 2, Cantabria 1 y La Rioja 31 mantienen pendiente la línea 3 por remisiones. Galicia 13 queda fuera de familia. La versión final solo se evaluó sobre material conocido.

Tiempos de pared aproximados en UTC según el reloj del entorno, con preparación, espera, ejecución y revisión del agente. Desde la primera inspección a las 15:25:26 hasta congelar a las 15:28:58 transcurrieron 3 min 32 s. La revisión de la primera muestra concluyó a las 15:29:51 (+53 s), la primera reparación a las 15:30:33 (+42 s), la segunda revisión ciega a las 15:31:10 (+37 s) y la revisión final con contraste del índice a las 15:32:03 (+53 s). En total unos 6 min 37 s hasta ese corte, incluida una interrupción. Quedan fuera la redacción de este informe y cualquier revisión humana futura. La última repetición de ocho artículos dedicó unos 0,007 s a preparación, 0,307 s al CLI y 6,015 s a verificación.

El typecheck global pasó con advertencias. check_repo.py falla por SYMBOLS_INDEX.md en la línea 18. La misma discrepancia se reprodujo al ejecutar generate_symbol_index.py --check sobre un archivo limpio de la base 1964d41a. No se regeneró el índice ajeno al prototipo.
