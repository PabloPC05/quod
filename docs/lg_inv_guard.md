# Guardia externa de RSS y validación de las 44 normas

`scripts/lg_inv_guard.py` no es un componente de la línea INV19: no publica eventos, no entra en el
flujo, no escribe en `sources/` ni en `src/` y no activa nada. Es la pieza que pone **por fuera** el
tope de memoria que macOS no deja poner por dentro, y la que ejecuta la validación de las 44 normas
en secuencia. Su test es `tests/normative/test_lg_inv_guard.py`.

## 1. Por qué el tope va por fuera

`apply_memory_limit` de `scripts/lg_inv_integra.py` pide `RLIMIT_AS` y, si la plataforma lo rechaza,
prueba el siguiente recurso de `LIMIT_RESOURCES`. En macOS no queda ninguno: el informe lo declara
(`tope_memoria: {"pedido_mb": 2048, "aplicado": false, "aviso": …}`) y la ejecución sigue **sin
tope**. Un tope que el proceso no puede ponerse a sí mismo no desaparece por declararlo: se pone
desde el padre.

| Pieza | Decisión |
| :--- | :--- |
| Sujeto medido | el árbol del hijo: él y todos sus descendientes por `ppid` |
| Medida | suma del RSS de `ps -axo pid=,ppid=,rss=` en MiB, cada 0,25 s |
| Sujeto que mide | el proceso de la guardia, que queda **fuera** del árbol medido |
| Corte | `SIGKILL` al grupo de procesos que arrancó el hijo, un solo disparo |
| Corte por pared | `--tiempo-max` (30 min por paso): un paso que no termina no corre sin cota |
| Salida | `4` (`EXIT_GUARDIA`) cuando la guardia corta, sea por tope, por pared o por medida rota |

La suma es **somera a propósito**: cuenta dos veces las páginas compartidas, así que falla del lado
seguro (corta antes de lo que lo haría el RSS real). La salida del hijo va a ficheros temporales y
no a una tubería: si se llenara el búfer del tubo mientras se mide, el hijo se quedaría parado y el
pico medido no sería el suyo.

**Una guardia que no mide no da verde.** Si `ps` no se puede leer, el motivo es `medicion_rota` y la
ejecución sale `4` igual que si el árbol hubiera pasado del tope. Un árbol que pasa del tope tampoco
se informa como defecto del código: se informa como `guardia: "rss_excedido"` con el pico medido,
porque un recorte de memoria no es un fallo del flujo. Lo mismo con `tiempo_excedido`: un paso que
no termina se corta y se dice, en vez de quedarse corriendo.

## 2. Precondiciones

La validación no arranca si la máquina no puede sostenerla. Tres requisitos, cada uno con su cifra:

| Requisito | Umbral por defecto | Por qué |
| :--- | :--- | :--- |
| Presión normal | ≥ 20 % libre según `memory_pressure -Q` | por debajo, el sistema está liberando memoria, no sirviendo la prueba |
| Memoria disponible | el doble del tope (4 096 MB para 2 GiB) | el sistema tiene que poder conceder el tope sin recurrir al swap |
| Swap quieto | `used = 0` en `sysctl vm.swapusage` | si la prueba necesita swap, el tope no se está honrando |

Si la plataforma no publica la presión (`memory_pressure` no existe), no se puede afirmar que sea
normal y la validación queda `bloqueado` con el motivo escrito, en vez de suponerlo. Los tres
umbrales se pueden mover por bandera; el informe publica siempre el valor usado.

## 3. Qué valida

`validate` recorre las 44 normas del `MANIFEST` —no un recorte— en secuencia, con un solo proceso
pesado en vuelo, y publica **un eje por promesa**:

| Eje | De dónde sale | Verde si |
| :--- | :--- | :--- |
| `contratos` | `lg_inv_integra.py contract` | ningún componente incumple ni falta |
| `cobertura` | `resumen.normas` del piloto | cubre las 44 normas que fija el `MANIFEST` |
| `source_id` | `resumen.sin_atribucion` | cero eventos sin `payload.source_id` |
| `fichero_linea` | `resumen.evidencia` | cero migas en la cesta `prosa` |
| `idempotencia` | `doble_pasada` e `inventario` | estable, determinista, sin filas nuevas ni duplicados |
| `planificador` | `planner` y `t3` | hay tareas del Planner y de T3 **simuladas**, y cero enviadas |
| `recortes` | `simulate --max-events` | el subconjunto se declara `subconjunto` y no cierra como corpus |

El denominador de la cobertura lo pone `sources/MANIFEST.json`, **no** el informe que se está
validando: si el flujo dijera «44» después de recorrer 40, el eje seguiría en fallo.

Ningún eje se hereda de otro y ninguno se da por bueno si su paso no llegó a correr: un paso que la
guardia cortó deja sus ejes `pendiente`, nunca `ok`. El estado global solo es `acreditado` cuando
los siete ejes están verdes, el piloto declara `alcance: "corpus"` y ninguna guardia se disparó.

| Estado | Salida | Significado |
| :--- | :--- | :--- |
| `acreditado` | `0` | los siete ejes verdes sobre el corpus entero |
| `fallido` | `1` | un eje medido en fallo, o el piloto reventó sin eje que lo diga |
| `bloqueado` | `3` | falta una medida, las precondiciones no se cumplen o el piloto no cierra |
| `guardia_excedida` | `4` | la guardia cortó el árbol: el tope de 2 GiB no se sostiene |

Un recorte **nunca** sale `acreditado`, diga lo que diga el resto del informe: es la misma regla que
`cmd_pilot` aplica con `recortado` y la que `AGENTS.md` §5.14 exige (reparar sin debilitar, no
declarar verde lo que no se ha recorrido).

## 4. Un proceso pesado como máximo

`validate` toma un `flock` exclusivo en `_target/inv19/validacion.lock` y **no espera**: si otra
ejecución pesada de la línea lo tiene, sale `3` con el bloqueo dicho en vez de encolarse en silencio.
Los tres pasos van uno detrás de otro, nunca en paralelo, y cada uno es un hijo nuevo bajo la
guardia. Es la regla de `AGENTS.md` §1.6 aplicada al consumo de memoria.

## 5. Cómo se ejecuta

```bash
# Qué publica la máquina ahora mismo (no ejecuta nada): presión, disponible y swap.
python3 scripts/lg_inv_guard.py estado

# Un comando cualquiera bajo la guardia, con el pico medido del árbol.
python3 scripts/lg_inv_guard.py guard --limite-mb 2048 --json -- \
    python3 scripts/lg_inv_integra.py simulate --max-events 20 --json

# Las 44 normas, en secuencia, con el tope de 2 GiB del árbol entero.
python3 scripts/lg_inv_guard.py validate --limite-mb 2048 --json

# Con tope de pared por paso (0 = sin tope).
python3 scripts/lg_inv_guard.py validate --limite-mb 2048 --tiempo-max 600 --json
```

El informe de la validación va a `_target/inv19/validacion.json`, con los informes de cada paso al
lado (`validacion_contrato.json`, `validacion_piloto.json`, `validacion_recorte.json`). `_target/`
está ignorado por git: nada de esto se versiona.

## 6. Límites

- **La pared se acota por paso, no la tanda.** `--tiempo-max` corta cada paso; la validación
  entera puede sumar hasta tres topes seguidos porque los pasos son secuenciales a propósito.
- **El tope se comprueba por muestreo.** Un hijo que asigne memoria entre dos medidas puede pasarse
  del tope hasta una medida (0,25 s por defecto) antes de morir; el pico queda en el informe. Para
  un tope duro sin sobrepaso haría falta instrumentación del kernel, que macOS no ofrece.
- **La suma es somera.** El RSS sumado cuenta dos veces las páginas compartidas entre procesos del
  mismo árbol. Un árbol que comparta mucho puede cortarse antes de lo que su RSS real diría.
- **La guardia mide; no juzga el flujo.** Que el árbol quepa en 2 GiB no dice que el inventario esté
  bien: eso lo deciden los ejes, que se leen del informe del integrador.
- **Las 44 normas pueden no caber.** Medido en la máquina de desarrollo, el piloto completo se quedó
  en 6,47 GB a los 3:26 con dos semillas. Si el corpus entero no cabe en 2 GiB, el resultado honesto
  es `guardia_excedida` con el pico medido — no un recorte presentado como corpus.
- **Sin servicios.** La validación no levanta nada, no abre la red y no tiene T3 real: el eje
  `planificador` exige `t3.enviadas: 0` y lo dice con esa cifra.
