# API local de Quod

La API ejecuta los mismos adaptadores Catala que la CLI y el MCP. Permite calcular con hechos ya
clasificados o preparar una declaración individual a partir de justificantes locales. Solo el
segundo flujo produce XML e informes. Ninguna operación presenta declaraciones.

## Arranque y descubrimiento

Desde la raíz del repositorio, prepara un directorio privado con los documentos del titular.

```sh
nix develop
scripts/clerk_slot.sh clerk build
python3 -m engine.api --host 127.0.0.1 --port 8765 --work-root "$HOME/quod-privado"
```

El directorio `work_root` debe existir. Es la raíz autorizada para leer justificantes y guardar
resultados. Las rutas relativas parten de ella. La API la recibe mediante `--work-root` y el MCP
mediante `QUOD_MCP_ROOT`. Ambos usan por defecto el directorio de trabajo. Si ya tienes definida
la variable del MCP, inicia la API con `--work-root "$QUOD_MCP_ROOT"` para compartir la raíz.
Las rutas que salgan de ella, incluso mediante enlaces simbólicos, se rechazan.

El arranque admite
`127.0.0.1`, `::1` y `localhost` (resuelto a `127.0.0.1`). Usa un proceso por titular, sin proxy
ni reenvío de puertos. Para integrar en Python, importa `create_app` de `engine.api` y pasa
`work_root=Path(...)` y, opcionalmente, `token=...`. Si usas otro servidor ASGI, configura
también la escucha en loopback.

El servidor toma el secreto de `QUOD_API_TOKEN`. Si falta, genera uno y lo muestra una vez por
stderr. Evita redirigir ese canal a un registro compartido. Envía el secreto en la cabecera
`X-Quod-Token` en cada llamada a `/v1/`. Guarda las dos credenciales (API y confirmación de
expediente) fuera de las URL, el historial y los registros.

| GET | Acceso | Contenido |
| --- | --- | --- |
| `/health` | Local | Estado del servicio, versión y número de módulos de la matriz |
| `/openapi.json` | Local | Contrato OpenAPI 3.1, tipos, unidades, artículos y opciones |
| `/docs`, `/redoc` | Local | Documentación interactiva y de consulta |
| `/v1/esquemas` | Con token | Rutas, parámetros, cobertura, esquema de identidad (`declarante_schema`) y configuración de `work_root` sin revelar la ruta |

El recuento procede de [la matriz](COVERAGE.md). `auditado` indica auditoría registrada y
`validado_aeat` exige además el contraste oficial de la sección 3 de [AGENTS.md](../AGENTS.md).
Para IRPF, `modulos_de_referencia` muestra ejemplos de módulos y su estado por operación.
La traza completa depende de los hechos. El recuento global no certifica una simulación concreta. Los routers de empresa y patrimonio
se incorporan cuando están instalados.

## Cálculos directos

Las rutas siguientes aceptan POST con JSON. Los importes se expresan en céntimos enteros,
las fechas en `AAAA-MM-DD` y las proporciones como fracciones de la unidad. Para conservar
decimales exactos usa texto, por ejemplo `"0.0501"`. Declara solo hechos del perfil elegido.
Las entradas opcionales omitidas siguen los valores predeterminados que publica OpenAPI.
No envíes identificadores personales en estas operaciones.

| Ruta bajo `/v1/irpf/` | Perfil y resultado |
| --- | --- |
| `2025/liquidar` | Madrid (`MD`) y Galicia (`GA`). Casillas de `evaluate_irpf_2025` y `resultado` en céntimos. Para conjunta indica `filing_mode="Joint"`, la modalidad familiar y rentas agregadas con un perceptor de trabajo. |
| `2025/optimizar` | Trabajo y ahorro en MD o GA. Requiere `available_liquidity_cents`. Por defecto explora aportaciones al plan. Incluye `joint_filing` en `levers` solo si es viable la conjunta de cónyuges con un perceptor. Devuelve ahorro verificado o `ok=false` con los motivos. |
| `2026/liquidar` | Nómina anual exigible en 2026 y devengo a 31 de diciembre. Las 15 comunidades de régimen común figuran en `Irpf2026.region`. Devuelve `resultado_centimos` y lecturas de los módulos estatales y autonómicos en `values`. |
| `foral/liquidar` | IRPF individual 2026 de trabajo y ahorro, con `territory`, `taxpayer_age` y `gross_employment_income_cents`. Navarra (`NA`), Bizkaia (`BI`) y Álava (`VI`) devuelven cuota diferencial y traza. Gipuzkoa (`SS`) devuelve 501 porque `foral_irpf` carece de cadena conectada. |
| `rectificativas/auditar` | `as_of_date` y una lista `returns` de 2022 a 2025 con año, residencia, cuota y hechos corregidos. Informa de plazos, diferencias, indicios y cobertura. Para 2023 indica `filing_deadline="2024-07-01"` si corresponde al plazo ordinario. |

Ejemplo con una vivienda alquilada y otra a disposición del titular. El cliente pide el token
sin mostrarlo. El importe del alquiler corresponde al titular durante el período arrendado.
Para imputación se indica el valor catastral completo y la participación. Catala determina la
reducción del alquiler a partir de los hechos, incluidos los supuestos del 50 al 90 %.

```python
import getpass
import httpx

client = httpx.Client(
    base_url="http://127.0.0.1:8765/v1/irpf/",
    headers={"X-Quod-Token": getpass.getpass("Token local ")},
    timeout=90,
    trust_env=False,
)
response = client.post("2025/liquidar", json={
    "region": "MD", "birth_date": "1990-01-01", "gross_employment_cents": 3000000,
    "properties": [
        {"rent_cents": 600000, "rehabilitated_in_previous_two_years": True},
        {"imputed_days": 274, "cadastral_value_cents": 10000001, "ownership_share": "0.5"},
    ],
})
response.raise_for_status()
print(response.json()["resultado"])
```

## Expediente individual de 2025

Guarda `declarante.json` dentro de `work_root` e indica su ruta en `declarante`. El archivo debe
contener un objeto JSON con exactamente cinco campos, todos cadenas de texto no vacías.

| Campo | Valor |
| --- | --- |
| `nif` | NIF válido del titular |
| `apellidos_nombre` | Apellidos y nombre del titular |
| `fecha_nacimiento` | Fecha `YYYY-MM-DD` hasta el 31 de diciembre de 2025 |
| `sexo` | `"H"` o `"M"` |
| `estado_civil` | `"1"`, `"2"`, `"3"` o `"4"` entre comillas |

El [contrato documental del MCP](MCP_SERVER.md) detalla las tablas admitidas y los límites
del perfil. El cortafuegos exige los justificantes originales
incluso si la IA propone todas las partidas de un PDF. Usa la misma instancia de `client` del
ejemplo anterior y conserva las respuestas localmente.

1. Envía el borrador a `2025/sesiones/leer`. Cada alias cuenta desde 1 entre **todos** los
   documentos. La cita `raw_quote` debe figurar literalmente en la página indicada. Al comparar
   se ignoran los blancos exteriores y cada secuencia de espacios, tabulaciones o saltos de línea
   equivale a un espacio. Conserva la puntuación y cada importe tal como aparece en el PDF.
   El motor comprueba las filas originales, las cifras, los totales y la coherencia de las partidas.

```python
draft = client.post("2025/sesiones/leer", json={
    "ccaa": "Madrid", "perfil": "asalariado", "residente": True, "otras_rentas": [],
    "declarante": "declarante.json", "documentos": ["sueldo.json", "banco.pdf"],
    "propuestas": {"documento-2.pdf": [{
        "kind": "interest_income", "page": 1,
        "raw_quote": "Abono de intereses en cuenta  100,00  Ret. IRPF  14,00",
        "gross_cents": 10000, "withholding_cents": 1400,
    }]},
}).raise_for_status().json()
session = "2025/sesiones/" + draft["session_id"] + "/"
print(draft["preguntas"])
```

2. Envía a `{session_id}/confirmar` un cuerpo como
   `{"confirmado":false,"respuestas":{"ID":"si"}}`, sustituyendo `ID` por el `question_id`
   y eligiendo una opción de la pregunta. `no_lo_se` o «no lo sé» deja la partida bloqueada
   (409). Aclara la duda en la misma sesión o abre otra si hay que corregir los documentos.
3. Revisa la página de origen, los efectos en euros y el resultado de la vista previa.
   Solo con aceptación expresa del titular envía `{"confirmado":true}` a la misma ruta.
   Guarda el `confirmation_token` de la respuesta. Cada revisión revoca el anterior.
4. Usa `{"confirmation_token":"…"}` en las tres operaciones siguientes. En el justificante
   añade `"generated_on":"2026-12-01"` para fijar la fecha de emisión.

| POST bajo `/v1/irpf/2025/sesiones/{session_id}/` | Salida |
| --- | --- |
| `calcular` | Casillas, resultado y simulaciones ya incluidas. Los ahorros no se suman. |
| `xml` | Ruta relativa del Modelo 100 validado contra `Renta2025.xsd`, con `presentado=false`. |
| `justificante` | Rutas relativas de LaTeX, Markdown y PDF en `archivos`, motor PDF, huella y estado de cobertura. |

Las sesiones viven en memoria y se pierden al detener el proceso. Los ficheros generados
persisten con modo `0600` en la raíz autorizada o en un nuevo directorio privado del informe.
Contienen datos sensibles sin cifrar. Elimínalos cuando ya no hagan falta.

## Errores y verificación

Si falta el token o es incorrecto, la respuesta 401 indica la cabecera `X-Quod-Token` en
`detail` y devuelve `WWW-Authenticate: X-Quod-Token`. Si recibes `declarante_invalido` (422),
revisa los cinco campos de `declarante_schema` en `GET /v1/esquemas`. El mensaje omite los datos del titular.

El servicio responde 404 para sesión desconocida,
409 ante dudas o falta de confirmación, 422 para datos incompatibles, 501 para Gipuzkoa
y 503 si falta el backend Catala. En errores del cortafuegos consulta `detail.codigo` y
`detail.mensaje`. El estado de `/health` permite descubrir el contrato incluso antes de compilar.

Las referencias de los esquemas remiten a la [LIRPF](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764),
la [LGT](https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186), el
[Concierto Económico](https://www.boe.es/buscar/act.php?id=BOE-A-2002-9969) y el
[Convenio Económico](https://www.boe.es/buscar/act.php?id=BOE-A-1990-31117).
Los hechos forales citan su propia norma territorial. Las referencias de los campos técnicos
sitúan el trámite o la evidencia en su contexto. El formato de sesión y las credenciales
son decisiones de la API.

Tras `clerk build`, ejecuta `nix develop --command pytest tests/engine/test_api_irpf.py -q`.
Los casos de prueba son sintéticos y no cambian la matriz de cobertura.
