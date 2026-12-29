# Quod MCP local · IRPF 2025

Declaración individual de asalariados residentes en Madrid o Galicia con intereses de cuentas,
dividendos y reembolsos ordinarios de fondos en euros. Quedan fuera otros ejercicios y territorios,
actividades económicas, inmuebles, criptoactivos, no residentes, traspasos, recompras, doble
imposición, otros valores y situaciones personales o deducciones que esta ruta no modela.

## Arranque desde la raíz de Quod

```sh
nix develop
scripts/clerk_slot.sh clerk build
export QUOD_MCP_ROOT="$HOME/expediente-2025"
python3 -m engine.mcp_server
```

Usa un directorio privado existente con los documentos de un solo titular. Por defecto se usa el
directorio de trabajo. El cliente debe iniciar el módulo en el entorno de Nix ya preparado, con
stdin y stdout reservados a JSON-RPC 2.0, un mensaje UTF-8 por línea. Admite `initialize`,
`notifications/initialized`, `ping`, `tools/list` y `tools/call`. Mantén el mismo proceso durante
todo el flujo. Al cerrarlo se pierden las sesiones, las respuestas y los tokens. Los XML permanecen
en el directorio autorizado.

## Archivos de entrada

El JSON de identificación es local. Ejemplo ficticio de `titular.json`

```json
{"nif":"00000000T","apellidos_nombre":"PRUEBA FICTICIA","fecha_nacimiento":"1980-03-05","sexo":"M","estado_civil":"1"}
```

Usa los códigos del diseño de registro para sexo (`H`, `M`) y estado civil (`1` a `4`).
Los justificantes se leen como PDF con texto o tablas CSV, XLSX y JSON (objeto o lista de
objetos con las cabeceras como claves). Importes en euros. Ejemplos de tablas en un solo CSV

```csv
Salario bruto;Seguridad social;Retención
32000,00;2000,00;5100,00
Intereses;Retención
100,00;19,00
Dividendos;Retención;Gastos
400,00;76,00;10,00
ISIN;Fecha adquisición;Valor adquisición;Fecha reembolso;Reembolso;Retención
ES0000000001;2024-05-01;1000,00;2025-06-30;1200,00;38,00
```

Incluye solo gastos de administración y depósito deducibles en dividendos. Los fondos requieren
valores fiscales de adquisición y transmisión acreditados por la entidad. La compra puede ser
anterior a 2025. El lector local de PDF es heurístico. Comprueba el ejercicio, la clasificación,
la integridad y los importes en el original antes de aceptar. Un escaneo necesita texto verificable.

## Secuencia de llamadas

1. `leer_documentos` devuelve un borrador, cuadres, preguntas y referencias. Los alias
   `documento-1.csv`, etc. siguen el orden de entrada. Las citas conservan fragmentos monetarios
   de la página y omiten texto libre. No se envían documentos a servicios externos.

   ```json
   {"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"leer_documentos","arguments":{"ejercicio":2025,"ccaa":"Madrid","perfil":"asalariado","residente":true,"otras_rentas":[],"declarante":"titular.json","documentos":["renta.csv"]}}}
   ```

2. `confirmar_datos` recibe `{"session_id":"…","confirmado":false,"respuestas":{}}` para revisar
   el efecto incremental de cada partida en el resultado, en orden de expediente. Las respuestas
   opcionales asocian cada `question_id` a una de sus opciones. `no_lo_se` bloquea la partida.
   Si se necesita nueva evidencia, vuelve a leer los justificantes completos. Solo con aceptación
   expresa del titular usa `confirmado: true` para obtener `confirmation_token`. Volver a revisar
   invalida el token anterior.
3. `calcular_y_optimizar` y `generar_xml` solo reciben
   `{"session_id":"…","confirmation_token":"…"}`. Ambos vuelven a verificar la instantánea aceptada.
   El cálculo devuelve céntimos y compara la cuota con y sin los gastos de custodia y pérdidas de
   fondos documentados, cuando existen. Son efectos ya incluidos, sin validación oficial propia.
   La lista queda vacía si no hay palancas aplicables.
4. `generar_xml` valida en memoria contra el XSD fijado y devuelve en `archivo` el nombre de un
   XML privado dentro de `QUOD_MCP_ROOT`. Contiene datos personales. La validación estructural
   no acredita la conformidad fiscal ni la aceptación por Renta WEB. No hay acceso ni envío a la AEAT.

Lee `result.structuredContent` o su copia JSON en `result.content[0].text`. Si `result.isError`
es verdadero, consulta `codigo` y `mensaje`. Los rechazos de alcance incluyen `alcance` y los
bloqueos de ingesta conservan las preguntas e incidencias pendientes.
