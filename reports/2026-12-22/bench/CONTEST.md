# Comparar formalizaciones fiscales

Usa Python 3.13 y Git desde la raíz. Cada ejecución resuelve las revisiones en copias temporales limpias y entrega el mismo JSONL a todos los participantes. Los candidatos y sus comandos deben proceder de una fuente de confianza.

```sh
python3 -m unittest test_aeat test_contest
./quodbench contest --panel examples
./quodbench contest --panel boe2026 --article 'LIRPF 48' --inputs
./quodbench contest candidatos.json --panel examples --tax IS > informe.json
```

En `candidatos.json`, las rutas parten del directorio del fichero. Usa una rama o SHA en `ref`. Omite `ref` para incluir cambios del worktree y ficheros nuevos visibles para Git. Registra el método fuera del motor.

```json
{
  "inicial": {
    "repo": "../candidato",
    "ref": "plantillas",
    "method": "plantillas",
    "command": ["python3", "runner.py"],
    "generation_seconds": 18,
    "generation_eur": 0.02
  },
  "revision": {
    "repo": "../otro-worktree",
    "method": "plantillas revisadas",
    "repaired_from": "inicial",
    "command": ["python3", "runner.py"]
  }
}
```

Cada petición incluye `id`, ejercicio, impuesto, territorio, `inputs` y `requested`. Responde una vez por ID, por ejemplo `{"id":"demo","boxes":{"cuota":132},"unsupported":["base"]}`. Los importes de salida son céntimos enteros. Una omisión sin declarar invalida la ejecución. El código de salida indica fallos de ejecución. Consulta el JSON para detectar diferencias fiscales.

## Paneles y evidencia

| Panel | Ejercicio | Alcance |
|---|---|---|
| examples | 2025 | 60 ejemplos manuales y 12 capturas de simulador. Se excluyen siete pendientes |
| tables | 2025 | 178 cuotas acumuladas publicadas en 29 escalas |
| boundaries | 2025 | 4.557 interpolaciones cerca de fronteras, sin empates de medio céntimo |
| legal | 2025 | 730 controles de requisitos e incompatibilidades |
| boe2026 | 2026 | 1.651 controles de los artículos 48, 58 a 61, 63 y 66 de la LIRPF |
| iva2026 | 2026 | Cuatro trimestres y una cafetería del Manual IVA, 45 magnitudes. Repiten supuestos de 2025. Verifica las páginas con `python3 -m aeat verify-iva2026` |
| fifty | 2026 | 4.245 controles de cuantía en el entorno del evaluador |
| internal | 2026 | 8.000 pruebas internas de anualidades |

En los controles matemáticos una discrepancia exige revisar ambas interpretaciones. Para auditar las fuentes usa `python3 -m aeat verify-extended` con red y Poppler. Comprueba huellas, tablas y presencia de magnitudes en las páginas. El significado de cada importe requiere revisión humana.

Importa resultados de otro motor con `--independent referencia.jsonl --sha256 HASH`. Cada línea contiene `row` con el caso sintético y sus `boxes`, y `meta` con `source`, `engine_version`, `module`, `law` y `edition`. Documenta los supuestos y verifica el origen antes de importar.

## Interpretar resultados

`comparison` ordena por proporción de casillas exactas sobre todas las solicitadas y luego cobertura, por tipo de evidencia. Los casos con más casillas pesan más. Revisa también `case_accuracy` y los desgloses por artículo, módulo, casilla, impuesto y territorio. `return_accuracy` exige todas las casillas observadas en los casos de liquidación, incluidas las intermedias. Su alcance se limita a las casillas documentadas. El error absoluto se calcula sobre importes emitidos.

`possible_omissions` señala pares con una sola entrada diferente y una respuesta idéntica donde se esperaba un cambio. Es una pista de diagnóstico. Marca un mutante con `mutant_of`. Solo cuenta como detectado si una casilla antes correcta pasa a emitirse con error. Para comparar reparaciones usa `repaired_from` y declara `repair_seconds`, `repair_eur` y `verification_eur` si se conocen. Los datos ausentes quedan en null. La verificación cronometrada incluye materialización y ejecución. Una compilación externa queda fuera.

## Contraste F50

El operador conserva los paneles fuera de Git. Las huellas de contrato y lotes están en `data/fifty-2026.json`. El contrato usa cadenas EUR con dos decimales en entradas monetarias, decimales físicos como cadenas, enteros y booleanos JSON. La salida se expresa en céntimos. La cuantía presupone los hechos acreditados por el contrato. En F50-30, 33, 34, 38 y 39 queda pendiente determinar la vigencia intraanual.

```sh
python3 -m aeat.fifty_build --lib "$CATALA_RUNTIME" --manifest public.json \
  --part "$ROOT_A" hashes --part "$ROOT_B" isolated-hashes --out compiled
git -C compiled init
git -C compiled add .
git -C compiled commit -m 'Freeze candidate'
./quodbench contest candidatos.json --panel fifty --batch 01-17
./quodbench contest candidatos.json --panel fifty --unit F50-01
```

Usa Catala 1.3.2 y su directorio runtime con `python/src/catala`. Cada lista contiene unidad, SHA-256 y ruta relativa. El candidato usa `repo` apuntando a compiled y `command` igual a `["python3","-B","fifty_runner.py"]`. Si el intérprete de tu entorno está bajo el directorio personal, indica la ruta absoluta de Python de Homebrew en el comando del candidato. Los lotes restantes son `18-40` y `41-50`. El informe de desarrollo registra dos controles negativos del adaptador, sumar un céntimo a cada salida y forzar a verdadero todos los indicadores booleanos.

## Reserva

Usa una cuenta del evaluador separada del formalizador. Guarda casos, informes detallados y secretos fuera de cualquier checkout compartido. Los permisos locales permiten acceso a otros procesos del mismo usuario. Los paneles públicos sirven para depurar.

En macOS, F50 y reserva ejecutan candidatos preparados bajo sandbox-exec. Evita comandos de compilación externos en la cuenta que guarda reservas. Para una nueva reserva de 500 controles LIRPF usa `./quodbench contest --seal DIR`. Fija todos los candidatos por SHA completo antes de ejecutar `./quodbench contest finales.json --reserve DIR --commitment HASH`. El directorio queda consumido incluso si falla un proceso. Conserva solo agregados fuera del evaluador. Nunca emplees la reserva para reparar o seleccionar nuevas versiones.

## F300, ejercicio 2026

El operador puede ejecutar `./quodbench contest candidatos.json --panel f300 --batch b` y filtrar con `--unit F300-051`. Usa un manifiesto público y una lista de huellas por lote con `aeat.fifty_build`. Los lotes van de a a f. Los contratos distinguen booleanos JSON de enteros. Las decisiones booleanas puntúan en exactitud y cobertura. El MAE solo incluye importes monetarios.

El primer intento de la revisión `7fba948a` utiliza selección de cláusula, extracción contextual con expresiones regulares y una plantilla Catala. Cada contrato fija una operación o un umbral. El indicador `conditions_met` da por acreditados los demás requisitos. Las pruebas por sí solas no permiten evaluar su extracción del texto legal. Los tiempos y costes de generación siguen sin documentar.

| Lote | Desarrollo exacto / total | Reserva exacta / total | Cláusulas con reserva |
|---|---:|---:|---:|
| A | 4800 / 4800 | 4800 / 4800 | 50 |
| B | 4034 / 4034 | 4032 / 4032 | 49 |
| C | 2568 / 2568 | 2568 / 2568 | 50 |
| D | 2008 / 2008 | 1992 / 1992 | 42 |
| E | 3054 / 3054 | 3048 / 3048 | 47 |
| F | 4800 / 4800 | 4800 / 4800 | 50 |

Las doce cláusulas de entrada exclusivamente booleana agotaron sus combinaciones en desarrollo. Se excluyeron de la reserva. El lote B excluye empates de medio céntimo. La evidencia es matemática. No se asigna crédito de caso oficial, liquidación completa ni validación integral de artículos. Los lotes incluyen derecho societario, trabajo autónomo y Seguridad Social. Consulta las cuestiones abiertas en [el registro](data/fiscal-review.json).

Las [huellas](data/f300-2026.json), el [desarrollo por cláusula](reports/f300-development.json) y el [contraste agregado](reports/f300-final.json) corresponden a esta cohorte. Las reservas se consumieron una vez. Una comparación futura entre estrategias requiere congelar otra muestra y ejecutar todas las versiones juntas.
