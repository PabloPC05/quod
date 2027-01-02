# Declaraciones tipo de Renta 2026 (8 perfiles × 15 comunidades), formato v2

Referencia ciega («oráculo») para medir el motor fiscal: 120 ficheros con 165 declaraciones
calculadas directamente desde la ley, sin leer ni ejecutar la implementación. Ejercicio 2026,
devengo 31-12-2026, residentes todo el año en la comunidad correspondiente.

- **Perfiles:** P1 sueldo medio · P2 sueldo bajo con dos pagadores (art. 20, DA 61.ª, art. 96) ·
  P3 pareja con dos hijos (dos individuales + conjunta y comparación) · P4 madre trabajadora
  con menor de 3 años (art. 81 + RIRPF 60, guardería, autonómicas) · P5 familia numerosa
  general con un ascendiente con discapacidad (arts. 58-60, 81 bis letras b) y c), autonómicas) ·
  P6 joven en alquiler (autonómica con todos sus requisitos + art. 68.6 estatal en **criterio
  pendiente**: dos declaraciones completas por fichero) · P7 hipoteca anterior a 2013 (DT 18.ª,
  pagos > 9.040 €) · P8 plan de pensiones, donativos y anualidades (arts. 51, 52, 64, 68.3, 75).
- **Comunidades:** las 15 de régimen común, una carpeta por comunidad (8 JSON cada una). P3 tiene 3
  declaraciones por fichero (`individual_a`, `individual_b`, `conjunta`) y P6 tiene 2
  (`individual_criterio_A`, `individual_criterio_B`); el resto, 1. Total: 165 declaraciones.
- **`dudas/<comunidad>.md`:** dudas propias de las 12 comunidades añadidas después de la primera
  tanda.
- **DUDAS.md:** dudas estatales y de Madrid, Galicia y Andalucía: 14 dudas abiertas ordenadas por importancia económica (con texto literal,
  lecturas, efecto en euros y lectura adoptada), 3 resueltas en esta revisión y la constancia
  de que el Manual práctico de la AEAT no ha podido ser localizado. Léanse antes de usar estas
  cifras como referencia.

## Convenciones

- **Importes en céntimos enteros** en todos los campos (`hechos`, `parametros*.valor`,
  `resultado_centimos`). La `unidad` de cada parámetro se declara: `centimos` (por defecto),
  `cpp`, `meses`, `anios`, `unidades`, `milesimos`.
- **Una sola representación de porcentajes: `cpp` = centésimos de punto porcentual**
  (9,5 % = 950; 10 % = 1000; 100 % = 10000). Toda operación con porcentaje divide entre
  **10.000**: los tipos de las escalas viajan como enteros `cpp` en el cuarto elemento de cada
  tramo y los porcentajes de parámetros se aplican como `div(mul(base, param_cpp), const(10000))`.
  Los coeficientes en milésimos (p. ej. el 1,163 del art. 68.6.b)) dividen entre 1.000.
- **Redondeo:** un único redondeo HALF_UP (mitad al alza) por magnitud legal, según
  `docs/ADR/003`: cada aplicación de escala, cada fórmula de tramo, cada prorrateo por
  meses (`proporcion`) y cada resultado de paso se redondean de forma independiente; las
  operaciones `sum/sub/mul/div/min/max` no redondean (`div` es división exacta Decimal).
- **Aplicación de la escala (regla para el motor):** se usa la **cuota publicada en la
  tabla** de cada tramo como punto de partida (`cuota del tramo + tipo × (base − límite
  inferior)`), no la recomputación acumulativa desde los tipos. La tabla legal publica la
  cuota íntegra de cada techo ya redondeada, y es esa magnitud la que manda. Recomputar desde
  los tipos deriva ±1 céntimo en algunos casos (detectado en la doble revisión: P5, P7 y P8 de
  Madrid difieren 1 céntimo entre ambos métodos; los JSON siguen el método de la cuota
  publicada, verificado a mano: p. ej. P7-Madrid, 3.841,42 € + 17,4 % × 1.133,76 € = 4.038,69 €).
- **Desigualdades:** cada tramo de `tramos` declara `incluye_inf`/`incluye_sup`; los límites
  de tabla pertenecen al tramo inferior. En las escalas, una base igual al techo de un tramo
  toma la cuota que la tabla publica para ella. «Inferiores a» del art. 20 y de la DA 61.ª se
  aplican como estrictos.
- **Vigencia:** la LIRPF y el RIRPF se citan desde los snapshots
  `sources/lirpf_35_2006/2026/pre2027/` (los ficheros consolidados ya aplican reformas con
  efectos 1-1-2027, p. ej. la DA 61.ª con importes de 2027). La DT 18.ª remite a la redacción
  de 31-12-2012 (`sources/aux/2012/`). Véanse DUDAS.md 1 y 14.
- **Origen de cada cifra:** `boe_statutory_reference` (calculada desde el texto de la ley
  citado) u `official_manual` (solo si la AEAT la publica; en esta tanda no se ha usado
  porque el Manual no ha podido ser localizado: ver DUDAS.md, sección final). Cada paso y
  parámetro lleva `articulo` y `fuente`.

## Estructura de ficheros (v2)

```
2026/
  fuentes.json                 # registro de fuentes: id -> {ruta, sha256} o {url}
  parametros/
    estatal.json               # parámetros, escalas y tramos estatales compartidos
    <comunidad>.json           # ídem por comunidad
  <comunidad>/P1.json ... P8.json   # una carpeta por comunidad, un JSON por perfil
  dudas/<comunidad>.md         # dudas propias de cada comunidad
  verificar.py  README.md  DUDAS.md
```

- **`fuentes.json`** es el único lugar donde viven las rutas y los SHA-256. Cada paso,
  parámetro, requisito y bloque de obligación referencia la fuente por **id** (`"lirpf"`,
  `"rirpf"`, `"madrid"`, `"url_convalidacion"`, …); `verificar.py` resuelve el id y contrasta
  el SHA-256 con el fichero real de `sources/` (una vez por ruta).
- **`parametros/estatal.json` y `parametros/<comunidad>.json`** (`tipo:
  "parametros_compartidos"`) contienen `parametros` (cada uno con `valor`, `unidad`,
  `articulo`, `fuente`), `escalas` (nombre → `[[limite_inf, cuota_en_limite, limite_sup|null,
  tipo_cpp], …]`) y `tramos` (nombre → `[{li, ls, incluye_inf, incluye_sup, formula}, …]`
  con `formula` = `["constante", cuantía]` o `["lineal", constante, coef_centesimal,
  limite_inferior]`). Se escriben una sola vez y se referencian desde todas las declaraciones.
- **Cada declaración** lleva `parametros_ref: {"estatal": "parametros/estatal.json",
  "autonomico": "parametros/<comunidad>.json"}` y, solo cuando procede, `parametros` **inline**
  con los parámetros derivados de los hechos del contribuyente (p. ej. `art81_meses`,
  `dt18_pagos_anio`, `pension_aportacion`), cada uno con su `articulo` y `fuente`.

## Formato de cada JSON de declaración (v2)

```
{ version: 2, ejercicio, devengo, comunidad, comunidad_nombre, perfil, titulo,
  fuentes_ref: "fuentes.json",
  declaraciones: [ {
    id, modalidad, etiqueta, descripcion_hechos,     # hechos en lenguaje del contribuyente
    hechos: { nombre: céntimos, ... },                # solo enteros
    parametros_ref: {estatal, autonomico},
    parametros?: { nombre: {valor, unidad, articulo, fuente} },   # solo los de hechos
    pasos: [ { id, descripcion, articulo, fuente, origen, operacion, calculo,
               resultado_centimos, requisitos?, informativo? } ], # en orden de cálculo
    resultado_final: { cuota_diferencial_centimos, resultado, importe_centimos },
    obligacion_declarar: { ... art. 96 LIRPF / 61 RIRPF, con limite_alternativo_rirpf_centimos
                           y sensible_a_discrepancia en supuestos multipagador ... },
    criterio?: {id, opcion, estado}                   # solo P6
  } ],
  comparacion?: {...},                                # solo P3: individual vs conjunta
  criterio_pendiente?: {...}                           # solo P6: estado "pendiente",
                                                      # correcto null, opciones A y B,
                                                      # efecto_centimos y argumentos
}
```

- **`requisitos`** (legibles por máquina): lista de `{id, tipo: "condicion" | "nota",
  descripcion, cumplido?, valor_centimos?, limite_centimos?, comparacion?, categoria?,
  fuente?}`. En las `condicion`, `cumplido` es booleano y, cuando lleva
  `valor_centimos` + `limite_centimos` + `comparacion`, `verificar.py` **recalcula**
  `cumplido` aritméticamente. Las `nota` documentan lecturas y remiciones a DUDAS.md.
- **`informativo: true`** marca pasos documentales que no entran en la cadena (p. ej. el
  paso en 0 del art. 68.6 en la declaración criterio A de P6); `verificar.py` los exime de la
  comprobación de consumo.
- **`calculo`** se serializa compacto en una sola línea por paso (el resto del JSON va con
  indentación de 2), para reducir el tamaño sin perder trazabilidad.

La cadena de `pasos` cubre, en orden: rendimiento íntegro → gastos (SS y 2.000 €) →
rendimiento neto → RNT* a efectos del art. 20 → reducción del art. 20 → bases imponibles
(general, del ahorro, reducción conjunta de 3.400 €) → reducciones de base (arts. 51/52) →
bases liquidables → mínimos estatal y autonómico → cuotas íntegras (general y del ahorro,
estatal y autonómica, con la especialidad de anualidades de los arts. 64/75 cuando procede) →
cada deducción (estatal —DT 18.ª, donativos, art. 68.6—, autonómica, DA 61.ª, maternidad,
81 bis) → cuotas líquidas → retenciones → cuota diferencial → resultado.

## Vocabulario del árbol `calculo`

`const {centimos}` · `param {ref}` · `ref {ref}` (`hechos.*`, `pasos.*`) ·
`sum|sub|mul|div|min|max {args[]}` (`sub`/`div` binarias; `div` exacta) ·
`redondear {args[0]}` · `escala {tabla, base}` (redondea la base, aplica la escala del
fichero compartido con tipos en `cpp` ÷ 10.000 y redondea el resultado) ·
`tramo {tabla, base, seleccionado, formula?}` (re-selecciona el tramo con la semántica de
inclusión declarada en el fichero compartido, evalúa `["constante", c]` o
`["lineal", c, coef, li]` = `c − coef/100 × (base − li)`, y cruza con la fórmula embebida) ·
`formula_lineal {constante, coef_centesimal, limite_inferior, base}` ·
`proporcion {anual, meses}` (anual × meses / 12, redondeado) · `cmp {operador, izq, der}`
(devuelve 1/0) · `si {condicion, si, sino}`. Las condiciones se combinan con `mul` (AND de
1/0). Los porcentajes se expresan con `param` de unidad `cpp` dentro de
`div(mul(..., param), const(10000))`.

## Verificación

```
python3 tests/declaraciones_tipo/2026/verificar.py
```

Solo biblioteca estándar, sin importar nada del repo; termina en segundos (0,1-0,2 s).
Reevalúa los **1.025 pasos** de las 33 declaraciones con `Decimal` desde los `hechos` y los
parámetros (inline + ficheros compartidos) declarados, y falla si: un resultado no cuadra con
su árbol; la cadena de sumas no cierra (RNT, BLG, cuotas líquidas, cuota diferencial); alguna
deducción calculada no entra en la cuota diferencial; algún paso con resultado no nulo queda
sin consumir; una escala no es internamente consistente (cuota publicada en cada techo =
cuota del tramo anterior calculada con el tipo en `cpp` ÷ 10.000); un tramo no se re-selecciona
igual; un requisito `condicion` con `valor/limite/comparacion` no recalcula a su `cumplido`;
el bloque de obligación de declarar no se rederive de los hechos (incluida la discrepancia
15.876 € / 15.000 € y `sensible_a_discrepancia`); la comparación de P3 no cuadra; el bloque
`criterio_pendiente` de P6 no cumple su esquema (estado pendiente, `correcto` null, ambas
declaraciones existentes, `efecto_centimos` = |CD_B − CD_A|); falta un perfil en alguna
comunidad; una fuente referenciada no existe en `fuentes.json`; o el SHA-256 de una fuente no
coincide con el fichero de `sources/`.

**Demostración de que falla al alterarse un dato** (tres alteraciones de prueba sobre copias
del directorio, ejecutadas en esta revisión; todas terminan con código 1):

1. Hecho altered en `madrid/P1.json` (`rendimiento_integro_pagador_1` +100 céntimos):
   18 errores en cascada, el primero
   `paso[rendimiento_integro_trabajo]: resultado declarado 3245678 pero recalculado 3245778`.
2. Parámetro compartido altered en `parametros/madrid.json` (tipo del primer tramo de
   `escala_madrid`, 850 → 900 cpp): error de cadena de escala
   `cuota en el techo del tramo 0 recalculada 120260 != publicada 113579` y 73 errores en
   total en todas las declaraciones de Madrid.
3. Resultado altered en `galicia/P4.json` (`cuota_diferencial` +1 céntimo): 1 error preciso
   `paso[cuota_diferencial]: resultado declarado -260874 pero recalculado -260875`.

Además, las 33 declaraciones se recalcularon por un **camino procedural independiente**
(escala por acumulación de tramos desde cero cruzada con el método de cuota publicada,
tramos del art. 20 y DA 61.ª con if/elif transcritos de la ley, cadena completa re-derivada y
mínimo estatal re-derivado de una tabla de hechos transcrita de las descripciones): todas
coinciden, con solo 3 notas de ±1 céntimo por el método de escala (P5, P7 y P8 de Madrid,
ya documentadas arriba).

## Cómo añadir una comunidad

1. Añadir su fuente a `fuentes.json` (ruta de `sources/` + SHA-256, o URL) y crear
   `parametros/<comunidad>.json` con sus parámetros, escala (`escala_<comunidad>`, tipos en
   `cpp`), tramos y deducciones autonómicas, cada uno con `articulo` y `fuente`. Si la tabla legal no cierra
   por un redondeo, se transcribe igual y se declara en `desviaciones_cadena_admitidas`.
2. Crear la carpeta `<comunidad>/` con un JSON por perfil (P1…P8), copiando los `hechos` del
   perfil y poniendo `parametros_ref.autonomico = "parametros/<comunidad>.json"`. La cadena
   estatal es idéntica; solo cambian la escala autonómica, el mínimo autonómico (paso
   `minimo_personal_y_familiar_autonomico`) y las deducciones autonómicas.
3. Si la comunidad necesita una operación nueva del vocabulario, añadirla a `verificar.py`
   (evaluador + `recoger_refs_pasos`) y documentarla aquí.
4. Ejecutar `verificar.py`: debe pasar con la nueva carpeta incluida (comprueba que cada
   comunidad tiene exactamente los 8 perfiles).

## Cómo añadir un perfil

Copiar un JSON existente como plantilla, sustituir `descripcion_hechos` y `hechos` por los
del nuevo contribuyente (importes realistas, con céntimos, que activen las reglas y al menos
un límite que recorte algo), y rehacer la cadena de `pasos` desde la ley. Toda ambigüedad
jurídica nueva debe documentarse en `DUDAS.md` con su efecto en euros, no elegirse en silencio.

## Doble revisión realizada y correcciones de esta revisión (v2)

Cada declaración se calculó por dos caminos independientes antes de emitirla (cálculo a mano
sobre el texto de la ley y generador con `Decimal`) y, después de emitir los JSON, se
recalcularon todas por un tercer camino procedural (ver arriba). Discrepancias detectadas y
su resolución:

1. Errores de aritmética manual en el cálculo a mano (path 1) en varias cuotas autonómicas:
   el generador y el path 3 coinciden entre sí; mandan los JSON.
2. Un SHA-256 de la LGT mal transcrito: lo detectó `verificar.py` al contrastar con el
   fichero real; corregido y reemitido.
3. Diferencia de ±1 céntimo entre el método de cuota publicada y el acumulativo (P5, P7 y P8
   de Madrid): resuelta a favor de la cuota publicada (convención de arriba).
4. **Esta revisión (v2):** meses de maternidad de P4 corregidos por el RIRPF art. 60
   (base 10 meses en vez de 9: **−10.000 céntimos** en P4, las tres comunidades); hechos de
   P5 rediseñados para que la categoría de familia numerosa sea indiscutible (resultados sin
   cambio); divisor del coeficiente del art. 68.6.b) corregido en la rama no tomada del árbol
   de P6-B (100.000 → 1.000, sin cambio de resultados); nota del art. 52.2 de P8 corregida
   (el exceso sobre el tope absoluto de 1.500 € no es arrastrable); cita al Manual práctico
   retirada de la descripción de P3-conjunta; nuevo conflicto documentado art. 96.3 LIRPF /
   art. 61.3 RIRPF (duda 8); P6 pasa a llevar dos declaraciones completas en criterio
   pendiente.
5. **Formato v2:** parámetros estatales y por comunidad en ficheros propios referenciados
   desde cada declaración, requisitos legibles por máquina y una sola representación de
   porcentajes (`cpp` ÷ 10.000). El tamaño baja de **40.069 líneas** (v1) a **15.831 líneas**
   de JSON + `verificar.py` (**16.486** con `README.md` y `DUDAS.md`), sin perder
   trazabilidad: cada paso sigue llevando artículo, fuente (id resoluble a ruta + SHA-256) y
   operación.
