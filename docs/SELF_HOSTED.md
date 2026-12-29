# Quod en la infraestructura del despacho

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

Genera un token aleatorio de al menos 32 bytes en el gestor de secretos del despacho.
Usa su representación hexadecimal o Base64 en una sola línea. En Bash puedes cargarlo
sin escribir el valor en el historial. Conserva la variable exportada en la sesión
administrativa para los siguientes comandos de Compose.

```bash
read -rsp 'Token local de Quod: ' QUOD_API_TOKEN
echo
export QUOD_API_TOKEN
docker compose up -d --build
docker compose ps
curl --fail http://127.0.0.1:8765/health
```

Espera al estado `healthy`. Abre la consola e introduce el mismo token. La página
es pública y estática. Los cálculos y el catálogo requieren la cabecera
`X-Quod-Token`. Si falta el token, Compose y la fábrica de la aplicación rechazan el
arranque. Para rotarlo, exporta el nuevo valor y ejecuta
`docker compose up -d --force-recreate`. Para terminar la sesión de administración,
ejecuta `unset QUOD_API_TOKEN`. Evita compartir volcados de entorno, la salida de
`docker inspect` o de `docker compose config` que puedan incluirlo.

El punto de entrada es `engine.api.routes_ui:create_self_hosted_app`. Reutiliza la API
local y registra `/ui` y `/ui/`. Desactiva las páginas automáticas de documentación
que descargarían recursos externos. Se conserva `/openapi.json`. El arranque ordinario
mediante `python -m engine.api` sigue sirviendo la API sin la consola.

## 3. Consultar y calcular

- **Catálogo BOE.** Comprueba la cobertura y busca un módulo, paquete, scope o parámetro.
  Despliega la firma para consultar entradas, salidas, fuente y SHA-256. Los módulos
  comunes a varios paquetes se cuentan una sola vez. `auditado` indica una revisión
  registrada y `validado_aeat` identifica módulos contrastados en casos oficiales.
- **Cálculo rápido.** Introduce euros sin separadores de miles, por ejemplo `1250,50`.
  Usa `0` solo cuando el importe sea realmente cero. La consola envía céntimos enteros.
  Los formularios cubren IRPF individual de trabajo y ahorro en Madrid y Galicia en
  2025, la simulación de un plan individual y borradores parciales de 2026 de IVA 303,
  autónomos 130, Patrimonio 714 e ISD. Revisa los supuestos de cada formulario.
- **Resultados.** Solo aparecen casillas calculadas. Las liquidaciones de 2026 muestran
  la traza devuelta por Catala. En la optimización se muestran los términos del informe
  con las huellas del catálogo. La liquidación rápida de IRPF 2025 solo devuelve casillas
  y metadatos. Sus referencias de catálogo no prueban qué scopes se ejecutaron.

## 4. Revisar documentos y recuperar archivos

El volumen `expedientes` se monta en `/data`, la raíz privada de trabajo (`work_root`).
El usuario del proceso es 10001, con grupo 10001. Para introducir una carpeta local
`caso` desde su directorio padre, utiliza rutas de confianza y un nombre nuevo. Ejecuta
Compose desde la raíz de Quod y ajusta la ruta externa de entrada.

```bash
tar -C /ruta/privada/de/entrada -cf - caso | docker compose exec -T quod sh -c 'umask 077 && tar -C /data -xf -'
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
   La consola devuelve rutas relativas. Recupera los archivos desde el host sustituyendo
   estos ejemplos por las rutas indicadas. Usa una carpeta privada nueva.

   ```bash
   umask 077
   docker compose cp quod:/data/modelo100-EJEMPLO.xml /ruta/privada/de/salida/
   docker compose cp quod:/data/justificante-EJEMPLO/justificante_irpf.pdf /ruta/privada/de/salida/
   ```

## 5. Red y privacidad

- El host publica únicamente `127.0.0.1:8765:8765`. El comando de Compose escucha en
  `0.0.0.0` dentro del contenedor para que funcione el reenvío. La imagen por sí sola
  escucha en `127.0.0.1`. Usa Compose para acceder desde el host.
- Para un puesto remoto autorizado, abre un túnel desde ese puesto con
  `ssh -N -L 127.0.0.1:8765:127.0.0.1:8765 usuario@servidor` y abre la dirección local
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

## 6. Copia y restauración

Reserva una ventana sin usuarios. Usa un destino privado cifrado fuera del checkout,
con suficiente espacio. Esta copia contiene identificadores, justificantes y resultados.

```bash
umask 077
copia="/ruta/privada/quod-$(date +%Y%m%d-%H%M%S).tar"
docker compose stop quod
docker compose run --rm --no-deps -T --entrypoint tar quod -C /data -cf - . > "$copia"
tar -tf "$copia" > /dev/null
docker compose up -d
```

Prueba la restauración en una instancia aislada con un volumen vacío. Usa únicamente
copias verificadas y de confianza. En el proyecto de destino, con el servicio detenido
y la imagen construida, ejecuta el siguiente comando y revisa los archivos recuperados.

```bash
docker compose run --rm --no-deps -T --entrypoint tar quod -C /data -xf - < "$copia"
docker compose up -d
```

Conserva por separado la revisión de Quod y el secreto de acceso. Evita
`docker compose down -v` en producción porque elimina el volumen.
