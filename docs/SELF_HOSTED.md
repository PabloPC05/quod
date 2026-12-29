# Quod en la infraestructura del despacho

El servicio `quod-api` incluye la API y la consola. El servicio `quod-mcp` permite conectar
un cliente de IA por HTTP en [127.0.0.1:8766/mcp](http://127.0.0.1:8766/mcp).
La consola se abre en [127.0.0.1:8765/ui](http://127.0.0.1:8765/ui). Quod calcula en el
servidor del despacho y guarda los justificantes y los borradores en un volumen local.
La consola no presenta declaraciones. Utiliza una instancia por grupo autorizado a ver
los mismos expedientes. Todos los que conocen el token comparten acceso a esa raíz.

## 1. Preparar la imagen

En una máquina de confianza con Git, Nix con flakes, Docker y Compose v2 o posterior,
sitúate en la raíz de un checkout limpio de Quod. Mantén los expedientes fuera del
repositorio. El primer paso compila Catala con las versiones del flake del proyecto.

```bash
nix develop --command scripts/clerk_slot.sh clerk build
```

La imagen utiliza los paquetes Python de `_target/python`. Docker comprueba que estén
todos los módulos declarados en `clerk.toml`. Esa comprobación detecta ausencias, pero
no comprueba la antigüedad de cada artefacto. Para actualizar, compila desde un checkout
limpio de la nueva revisión y vuelve a construir la imagen con el mismo nombre de
proyecto Compose para conservar el volumen.

El constructor usa una imagen de Python fijada por digest y versiones concretas de
las dependencias. El contenedor final incluye el motor, las fuentes Catala, el catálogo,
la matriz de cobertura, las evidencias del optimizador y los recursos de XML y PDF.
No necesita instalar Nix ni compilar al arrancar. La preparación descarga dependencias.
En una red aislada se puede construir fuera, transferir la imagen con
`docker image save` y `docker image load`, y arrancar con `docker compose up -d --no-build`
usando el mismo nombre de proyecto e imagen.

## 2. Arrancar y abrir la consola

Si actualizas desde el servicio único `quod`, haz una copia del volumen y detén
la versión anterior con `docker compose down` desde el checkout antiguo antes de
levantar los dos servicios. Mantén el nombre del proyecto Compose y conserva el
volumen `expedientes` para reutilizar los datos.

Genera un token aleatorio de al menos 32 bytes en el gestor de secretos del despacho.
Usa su representación hexadecimal o Base64 en una sola línea. En Bash puedes cargarlo
sin escribir el valor en el historial. Conserva la variable exportada en la sesión
administrativa para los siguientes comandos de Compose.

```bash
read -rsp 'Token local de Quod: ' QUOD_API_TOKEN
echo
export QUOD_API_TOKEN
docker compose up -d
docker compose ps
curl --fail http://127.0.0.1:8765/health
curl --fail http://127.0.0.1:8766/health
```

Espera a que ambos servicios estén en estado `healthy`. Tras actualizar el código,
usa `docker compose up -d --build` para reconstruir las imágenes.
Abre la consola e introduce el mismo token. La página
es pública y estática. Los cálculos y el catálogo requieren la cabecera
`X-Quod-Token`. Si falta el token, Compose y la fábrica de la aplicación rechazan el
arranque. Para rotarlo, exporta el nuevo valor y ejecuta
`docker compose up -d --force-recreate`. Para terminar la sesión de administración,
ejecuta `unset QUOD_API_TOKEN`. Evita compartir volcados de entorno, la salida de
`docker inspect` o de `docker compose config` que puedan incluirlo.

El punto de entrada es `engine.api.routes_ui:create_self_hosted_app`. Reutiliza la API
local y registra `/ui` y `/ui/`. Desactiva las páginas automáticas de documentación
que descargarían recursos externos. Se conserva `/openapi.json`.
La consola usa exclusivamente recursos del servidor local.
El token solo se guarda en `sessionStorage` de la pestaña.

## 3. Usar las cinco vistas de la consola

Entra en [/ui](http://127.0.0.1:8765/ui). La barra lateral permite cambiar de vista
sin perder la información de la pestaña. Escribe importes en euros sin separadores
de miles, por ejemplo `1250,50`. La consola envía céntimos enteros y convierte los
tipos porcentuales al formato de cada operación.

- **Resumen** muestra el estado, la versión y la cobertura del motor. El catálogo BOE
  agrupa los módulos comunes a varios paquetes. Busca por nombre, paquete, scope o
  parámetro y despliega una firma para consultar entradas, salidas, fuente y SHA-256.
  La validación AEAT se limita a los casos contrastados.
- **Contabilidad** registra facturas emitidas y recibidas, con la cuota de IVA del
  documento. Para conciliar, selecciona el archivo Norma 43 o pega el extracto sin
  recortar espacios. Los movimientos conciliados se contabilizan. Revisa los dudosos,
  descarga el diario Beancount y calcula los borradores parciales 303 y 130 de 2026.
  El libro SQLite es único para todo el volumen. Separa las contabilidades de
  distintos titulares en proyectos Compose con volúmenes y puertos independientes.
- **Veri\*Factu y BOE** genera el alta, la huella SHA-256, el XML y la URL del QR.
  Indica la fecha de generación con zona horaria. Guarda el registro JSON y úsalo
  como anterior en la siguiente alta. Para verificar, añade los registros en orden
  o pega la lista completa. La cadena no se conserva al cerrar la pestaña. Para el
  fichero BOE elige modelo (303, 130, 111, 115 o 202), periodo y datos, revisa el
  perfil y marca la confirmación expresa. La descarga local no firma ni remite nada.
  El formulario 111 admite un grupo de rendimientos por fichero.
- **Nóminas** calcula el neto, retenciones, cotizaciones y coste de empresa de 2026.
  Indica NAF y mes en formato AAAAMM para añadir cada cálculo al lote. Con el CCC y
  las nóminas del mismo trimestre obtendrás el modelo 111 y borradores CRA mensuales
  en JSON, pendientes de revisión por el autorizado RED.
- **Impuestos y revisión** ofrece liquidaciones rápidas de IRPF 2025 y 2026, IVA 303,
  autónomos 130, socios de SL, Patrimonio 714 e ISD. Revisa los supuestos y las
  trazas de cada operación. En IRPF 2025 las referencias del catálogo son orientativas.
  El modo de revisión en cuatro capas permite preparar el expediente documental.

## 4. Revisar documentos y recuperar archivos

El volumen `expedientes` se monta en `/data`, la raíz privada de trabajo (`work_root`).
El usuario del proceso es 10001, con grupo 10001. Para introducir una carpeta local
`caso` desde su directorio padre, utiliza rutas de confianza y un nombre nuevo. Ejecuta
Compose desde la raíz de Quod y ajusta la ruta externa de entrada.

```bash
tar -C /ruta/privada/de/entrada -cf - caso | docker compose exec -T quod-api sh -c 'umask 077 && tar -C /data -xf -'
```

1. **Lectura.** En la bandeja indica la comunidad y `caso/titular.json`. La ficha contiene
   `nif`, `apellidos_nombre`, `fecha_nacimiento` en formato AAAA-MM-DD, `sexo` y
   `estado_civil`, todos como texto. Consulta `declarante_schema` en `/v1/esquemas`.
   Escribe las rutas de los documentos en orden, una por línea. Confirma el perfil
   únicamente si se cumplen todas las condiciones indicadas.
2. **Comprobación.** Puedes seleccionar en el navegador un JSON de propuestas como
   el siguiente. El número del alias es la posición del PDF en la lista, contando
   desde uno e incluyendo los documentos de otros formatos. El PDF original tiene
   que estar en el volumen. Las citas y los importes se cotejan con él.

   ```json
   {
     "documento-2.pdf": [
       {
         "kind": "interest_income",
         "page": 1,
         "raw_quote": "Abono de intereses en cuenta  100,00  Ret. IRPF  14,00",
         "gross_cents": 10000,
         "withholding_cents": 1400
       }
     ]
   }
   ```

3. **Confirmación.** Revisa importes, citas, diferencias y preguntas. «No lo sé» mantiene
   el bloqueo al solicitar la vista previa. Resuelve la duda o aporta un justificante
   y repite la lectura. Examina el efecto de cada partida. Pulsa **Confirmar expresamente**
   solo con la aceptación del titular.
4. **Generación.** Puedes calcular, generar el XML del Modelo 100 validado contra
   `Renta2025.xsd` y crear la memoria justificativa PDF con la fecha elegida.
   Los botones de la consola descargan el XML o el PDF y dejan una copia en
   el volumen. La API y MCP devuelven rutas relativas al generar archivos. Para
   recuperarlos desde el host, sustituye estos ejemplos por las rutas devueltas y
   usa una carpeta privada nueva.

   ```bash
   umask 077
   docker compose cp quod-api:/data/modelo100-EJEMPLO.xml /ruta/privada/de/salida/
   docker compose cp quod-api:/data/justificante-EJEMPLO/justificante_irpf.pdf /ruta/privada/de/salida/
   ```

## 5. Conectar una IA por MCP

Configura el cliente con transporte [Streamable HTTP](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports),
URL `http://127.0.0.1:8766/mcp` y una única cabecera de autenticación. Usa
`Authorization: Bearer <token>` o `X-Quod-Token: <token>` con el mismo valor de
`QUOD_API_TOKEN`. Cárgalo desde el gestor de secretos del cliente. El servicio
responde a POST con JSON y acepta notificaciones con HTTP 202. No abre un flujo SSE.
El cliente debe ejecutarse en el host o llegar por un túnel autorizado. Un cliente
en la nube no puede acceder al loopback del despacho.

Prueba el protocolo desde la sesión de Bash anterior. La cabecera se pasa por
la entrada estándar de curl para mantener el secreto fuera de sus argumentos.

```bash
quod_mcp_post() {
  printf 'Authorization: Bearer %s\n' "$QUOD_API_TOKEN" |
    curl --fail --silent --show-error --header @- \
      --header 'Content-Type: application/json' --header 'Accept: application/json, text/event-stream' \
      --data "$1" http://127.0.0.1:8766/mcp
  echo
}
quod_mcp_post '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"despacho","version":"1"}}}'
quod_mcp_post '{"jsonrpc":"2.0","method":"notifications/initialized"}'
quod_mcp_post '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
quod_mcp_post '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"esquemas_y_catalogo","arguments":{"accion":"modulos","q":"Employment_net","limit":5}}}'
```

| Herramienta | Uso |
| --- | --- |
| `esquemas_y_catalogo` | `endpoints` lista operaciones. Con `accion=esquema` pasa el nombre de `esquema` o `declarante`. Usa `modulos` con `q`, `package`, `estado`, `offset` y `limit` (máximo 50), y `firma` con `package` y `module`. |
| `ejecutar_modulo_catala` | Envía `package`, `module`, `scope` e `inputs` según la firma. |
| `irpf_2025_flujo` | `leer`, `confirmar`, `calcular`, `xml` y `justificante`. Conserva `session_id` desde la lectura. |
| `irpf_liquidar` | `2025`, `2026`, `optimizar`, `foral` o `rectificativas`. |
| `contabilidad_y_norma43` | `facturas`, `asientos`, `conciliar`, `beancount` o `trimestre`. |
| `verifactu_y_boe` | `alta`, `verificar_cadena` y `exportar`. La exportación requiere `modelo` como texto y `datos.confirmed=true` tras aprobación expresa. El contenido ASCII va en `content`. |
| `nominas_y_empresa` | `calcular`, `lote_trimestre`, `iva303`, `autonomos130`, `socios_sl`, `modelo202`, `patrimonio714`, `isd` o `carga_total`. |

En las cinco herramientas de negocio, pasa `accion` y el cuerpo de la operación en
`datos`. Usa céntimos enteros y tipos en puntos básicos cuando el campo termine en
`_bps`. Por ejemplo, para calcular una nómina con `nominas_y_empresa` usa estos argumentos.

```json
{"accion":"calcular","datos":{"base_salary_cents":200000,"contribution_group":5,
"contract_type":"indefinido","professional_rate_bps":150,"irpf_rate_bps":1500}}
```

En el flujo documental, envía `session_id` junto a `accion`. Primero pide la vista
previa con `datos.confirmado=false` y las respuestas. Usa `no_lo_se` ante una duda.
Solo tras la aceptación del titular envía `datos.confirmado=true`. Para calcular o
generar archivos incluye el `confirmation_token` vigente en `datos` y, para el PDF,
`generated_on` en formato AAAA-MM-DD. Las sesiones están en la memoria del proceso
que las creó. Completa cada revisión en el mismo servicio aunque ambos compartan
el libro y los archivos.

La IA con acceso al token puede leer expedientes y modificar la contabilidad. Exige
aprobación humana para las escrituras y confirmaciones. Verifica qué datos conserva
o transmite el cliente y su proveedor antes de autorizar su uso con datos reales.

Fuera de Docker, con el token exportado y el backend compilado, ejecuta
`nix develop --command python3 -m engine.mcp_http --host 127.0.0.1 --port 8766 --work-root /ruta/privada`.
Usa una raíz privada existente. Si omites `--work-root` se usa el directorio actual.

## 6. Red y privacidad

- El host publica únicamente `127.0.0.1:8765:8765` y `127.0.0.1:8766:8766`. El comando de Compose escucha en
  `0.0.0.0` dentro del contenedor para que funcione el reenvío. La imagen por sí sola
  escucha en `127.0.0.1`. Compose habilita `--allow-container-bind` para MCP dentro de Docker.
- Para un puesto remoto autorizado, abre un túnel desde ese puesto con
  `ssh -N -L 127.0.0.1:8765:127.0.0.1:8765 -L 127.0.0.1:8766:127.0.0.1:8766 usuario@servidor` y abre la dirección local
  en el navegador. No publiques el puerto en Internet. Si utilizas un proxy interno,
  protege el acceso individual, usa TLS y evita registrar cabeceras, cuerpos y rutas
  de sesión.
- La consola solo solicita recursos del mismo origen. No incorpora analítica, CDN ni
  fuentes remotas. La API utiliza el motor local. La red puente dedicada deshabilita
  la comunicación directa entre contenedores. Para exigir **cero tráfico saliente**,
  aplica también una política de denegación de salida del contenedor en el cortafuegos
  de la infraestructura y verifica los flujos. El puente por sí solo permite salida.
- El botón **Salir** borra el token de `sessionStorage` y recarga la página. El navegador
  mantiene la confirmación solo en memoria. Usa perfiles de navegador privados del
  despacho sin extensiones, sincronización ni restauración de sesiones no autorizadas.
  El servidor conserva las sesiones en memoria hasta reiniciarse. Utiliza un único
  proceso por instancia. Reiniciar invalida las confirmaciones y conserva los archivos.
- Para la gestión de datos personales y RGPD, controla también los administradores
  de Docker, el cifrado del disco y las copias, los permisos, la conservación y el
  borrado. El alojamiento local por sí solo no acredita cumplimiento normativo.

## 7. Copia y restauración

Reserva una ventana sin usuarios. Usa un destino privado cifrado fuera del checkout,
con suficiente espacio. Esta copia contiene identificadores, justificantes y resultados.

```bash
umask 077
copia="/ruta/privada/quod-$(date +%Y%m%d-%H%M%S).tar"
docker compose stop quod-api quod-mcp
docker compose run --rm --no-deps -T --entrypoint tar quod-api -C /data -cf - . > "$copia"
tar -tf "$copia" > /dev/null
docker compose up -d
```

Prueba la restauración en una instancia aislada con un volumen vacío. Usa únicamente
copias verificadas y de confianza. En el proyecto de destino, con el servicio detenido
y la imagen construida, ejecuta el siguiente comando y revisa los archivos recuperados.

```bash
docker compose run --rm --no-deps -T --entrypoint tar quod-api -C /data -xf - < "$copia"
docker compose up -d
```

Conserva por separado la revisión de Quod y el secreto de acceso. Evita
`docker compose down -v` en producción porque elimina el volumen.
