# Quod local · CLI y MCP de IRPF 2025

Declaración individual de asalariados residentes en Madrid o Galicia con intereses de cuentas,
dividendos, reembolsos ordinarios de fondos y las partidas de 2025 descritas más abajo.
Quedan fuera otros ejercicios y territorios, actividades económicas, criptoactivos, no residentes,
traspasos, recompras, doble imposición y cualquier otra renta o situación no descrita.

## CLI desde la raíz de Quod

```sh
nix develop
scripts/clerk_slot.sh clerk build
python3 -m engine.cli leer --ccaa Madrid --declarante titular.json renta.csv --session caso.json
python3 -m engine.cli confirmar --session caso.json
# Solo tras la aceptación expresa del titular
python3 -m engine.cli confirmar --session caso.json --confirmar
python3 -m engine.cli calcular --session caso.json
python3 -m engine.cli xml --session caso.json --out renta.xml
python3 -m engine.cli justificante --session caso.json --out-dir informe --fecha 2026-12-29 --format json
```

En la CLI, `leer` presupone `--ejercicio 2025 --perfil asalariado`, residencia fiscal en España
y ausencia de otras rentas. Un ejercicio, perfil o territorio incompatible, `--no-residente` o
`--otras-rentas concepto` detiene el flujo. Usa rutas absolutas o relativas al directorio actual.
Si defines `QUOD_MCP_ROOT`, los justificantes, el declarante y las propuestas deben estar dentro de esa raíz.

- Sin `--session` al leer, conserva el `session_id` y pásalo a los demás comandos con `--session q-…`.
  La sesión queda en `/tmp/quod-sessions/<session_id>.json` dentro de un directorio propio con
  permisos 0700. Si eliges una ruta, reutiliza esa ruta. Tanto la sesión como el XML se crean
  con permisos 0600 y requieren un destino nuevo. La sesión contiene identificación, copias de
  los justificantes, propuestas y respuestas **sin cifrar**. Bórrala cuando termines.
- `leer` muestra el número de páginas por documento, partidas verificadas y solo las dudas
  pendientes. `1/p2` significa primer archivo, página 2. Para responder usa
  `confirmar --session caso.json --answer ID=si`, con un `--answer` por pregunta y las opciones
  que aparezcan. `no_lo_se` deja la partida bloqueada entre invocaciones. Una discrepancia de
  totales requiere justificantes corregidos y una sesión nueva.
- `confirmar` sin `--confirmar` solo da una vista previa. Cada revisión revoca la aceptación
  anterior. Los efectos en euros son incrementales, en orden de expediente. `calcular`, `xml` y `justificante`
  reproducen la verificación y comprueban la huella de los datos y la vista aceptada.
- `justificante` usa la fecha local de hoy salvo que indiques `--fecha YYYY-MM-DD`. Crea o sustituye
  `justificante_irpf.tex`, `justificante_irpf.md` y `justificante_irpf.pdf` con permisos 0600.
  Elige un directorio privado distinto para cada informe que quieras conservar. En ambos formatos
  devuelve `tex_path`, `md_path` y `pdf_path` relativos a `--out-dir`, junto con `pdf_engine`,
  `coverage_state` y `package_sha256`. El informe contiene datos económicos.
- La salida predeterminada (`--format compact`) usa euros. `--format json` conserva importes en
  céntimos y los efectos formateados en euros. Un fallo devuelve un código distinto de cero y
  el diagnóstico por stderr. Las simulaciones de ahorro ya están incluidas y no son aditivas.

### Proponer partidas de un PDF en la CLI

Si un agente ya ha leído el PDF, puede transcribir las partidas en un JSON local. La CLI
no contacta con un modelo. El JSON solo sustituye la extracción heurística de los PDF enumerados.
Los demás documentos mantienen su lector habitual.

```sh
python3 -m engine.cli leer --ccaa Madrid --declarante titular.json sueldo.csv banco.pdf \
  --propuestas propuestas.json --session caso.json
```

En este ejemplo `banco.pdf` es el segundo justificante. Su alias es `documento-2.pdf`.
Un ejemplo de `propuestas.json` para un abono y su retención sería

```json
{
  "documento-2.pdf": [
    {
      "kind": "interest_income",
      "page": 1,
      "raw_quote": "Abono de intereses en cuenta  100,00  Ret. IRPF  19,00",
      "gross_cents": 10000,
      "withholding_cents": 1900
    }
  ]
}
```

Cada alias se refiere a la posición del archivo entre **todos** los justificantes, empezando en 1.
Indica todas las partidas de ese PDF. Usa `page` desde 1 y `raw_quote` con líneas completas y
literales del texto normalizado de la página, incluidos los espacios. Si hace falta el encabezado
para identificar la operación, inclúyelo en la cita con `\n`. Los importes son céntimos enteros.
Transcribe también los ceros impresos. Las fechas se expresan como `YYYY-MM-DD`.

| `kind` | Campos habituales |
| --- | --- |
| `interest_income` | `gross_cents`, `withholding_cents` |
| `dividend_or_fixed_income` | Solo dividendos. `gross_cents`, `spanish_withholding_cents`, `custody_expenses_cents` |
| `security_disposal` | Solo reembolsos de fondos identificados. `isin`, `acquisition_date`, `acquisition_value_cents`, `disposal_date`, `disposal_value_cents`, `withholding_cents` |
| `employment_income` | `gross_cents`, `social_security_cents`, `withholding_cents` |
| `account_balance` | `balance_dec31_cents`, `q4_average_balance_cents` |

El lector comprueba la cita y sus importes contra el PDF. Obtiene las huellas, la titularidad
y los totales del original. Omite las filas de totales en el JSON. No se admiten campos de cálculo,
aceptación ni tokens. Un importe sin clasificar impide la lectura. Si hay dudas de coherencia
o descuadres, revisa las preguntas y aporta nueva evidencia cuando sea necesario. La opción
`no_lo_se` bloquea el dato. La sesión guarda las propuestas y repite la verificación antes de
permitir la confirmación expresa y la entrega.

## Arranque del servidor MCP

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
Las menciones informativas y los apartados excluidos vacíos o a cero no generan partidas.
Se rechazan declaraciones explícitas incompatibles, filas o importes de operaciones excluidas
y totales monetarios que el cortafuegos no pueda clasificar. Las tablas CSV, XLSX y JSON
mantienen la validación estricta de sus cabeceras y filas.

## Partidas adicionales de 2025 en la CLI y el MCP

Añade tablas CSV, XLSX o JSON de una categoría por fila. Estas cabeceras explícitas identifican
los supuestos de la ruta vertical. El lector heurístico de PDF sigue reservado a las partidas
originales. Incluye siempre el certificado de trabajo. Ejemplo de un segundo justificante JSON

```json
[
  {"pension_contribution_cents":150000},
  {"listed_share_sale_cents":750000,"listed_share_cost_cents":500000,"listed_share_issuer":"QUOD SA"},
  {"donations_to_foundations_cents":20000}
]
```

Las columnas con sufijo `_cents` contienen **céntimos enteros no negativos**. Las alternativas
en castellano de la tabla contienen euros. No mezcles unidades en una venta.

| Partida y cabecera en castellano | Condiciones del cálculo y del XML |
| --- | --- |
| Aportación plan de pensiones individual | Aportación propia de 2025 en 0465 y reducción calculada por Catala en 0468. El XML incluye el detalle del régimen general y la 0492. Si hay aportaciones sin aplicar se bloquea por falta de datos sobre los excesos. |
| Venta de acciones cotizadas · Coste de acciones cotizadas · Entidad emisora | Una venta a cotización con ganancia, sin gastos adicionales ni exenciones. La 0336 excluye los fondos. Para XML, `GPAcciones/EntidadAccion/G2B_A/ENTIDAD` requiere la denominación de la emisora de hasta 20 caracteres. Sin ella se permite calcular. |
| Donativos a fundaciones fuera de Ley 49/2002 | Solo fundaciones o asociaciones de utilidad pública fuera de esa ley. El anexo A recoge importe, base aplicada y deducción en 0724. Las partes estatal y autonómica se reflejan en 0552 y 0553. |
| Nacimiento hijo menor único | `{"sole_minor_birth_date":"2015-03-10"}`. Solo Madrid, un menor conviviente sin rentas ni discapacidad, mínimo íntegro del declarante. XML bloqueado porque faltan la identificación y la vinculación de `Hijos/Hijo`. |
| Alquiler comercial anual sin gastos | `{"commercial_rent_cents":600000}`. Un inmueble al 100 % todo el año, importe sin IVA, sin gastos ni retenciones. XML bloqueado porque faltan la identificación y los datos catastrales de `Inmuebles/Inmueble`. |

Si falta información para exportar, `xml` y `generar_xml` devuelven `xml_fuera_de_alcance`
sin crear un archivo parcial. La validación utiliza el diseño original `Renta2025.xsd`
y los nombres del diccionario de casillas y diálogos de 2025. Es una comprobación estructural.
No implica una validación de la declaración por la AEAT ni realiza su presentación.

## Secuencia de llamadas MCP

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
   fondos, aportaciones al plan y donativos documentados, cuando existen. Son efectos ya incluidos, sin validación oficial propia.
   La lista queda vacía si no hay palancas aplicables.
4. `generar_xml` valida en memoria contra el XSD fijado y devuelve en `archivo` el nombre de un
   XML privado dentro de `QUOD_MCP_ROOT`. Contiene datos personales. La validación estructural
   no acredita la conformidad fiscal ni la aceptación por Renta WEB. No hay acceso ni envío a la AEAT.

Lee `result.structuredContent` o su copia JSON en `result.content[0].text`. Si `result.isError`
es verdadero, consulta `codigo` y `mensaje`. Los rechazos de alcance incluyen `alcance` y los
bloqueos de ingesta conservan las preguntas e incidencias pendientes.
