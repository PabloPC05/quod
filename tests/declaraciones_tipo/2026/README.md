# Declaraciones tipo de Renta 2026 — primera tanda (8 perfiles × 3 comunidades)

Referencia ciega («oráculo») para medir el motor fiscal: 24 declaraciones calculadas
directamente desde la ley, sin leer ni ejecutar la implementación. Ejercicio 2026,
devengo 31-12-2026, residentes todo el año en la comunidad correspondiente.

- **Perfiles:** P1 sueldo medio · P2 sueldo bajo con dos pagadores (art. 20, DA 61.ª, art. 96) ·
  P3 pareja con dos hijos (dos individuales + conjunta y comparación) · P4 madre trabajadora
  con menor de 3 años (art. 81, guardería, autonómicas) · P5 familia numerosa con discapacidad
  (arts. 58-60, 81 bis, autonómicas) · P6 joven en alquiler (autonómica con todos sus
  requisitos, renta cerca del límite) · P7 hipoteca anterior a 2013 (DT 18.ª, pagos > 9.040 €) ·
  P8 plan de pensiones, donativos y anualidades (arts. 51, 52, 64, 68.3, 75).
- **Comunidades:** `madrid/`, `galicia/`, `andalucia/` (8 JSON por carpeta; P3 tiene 3
  declaraciones por fichero: `individual_a`, `individual_b`, `conjunta`).
- **DUDAS.md:** 18 ambigüedades jurídicas con texto literal, lecturas, efecto en euros y
  lectura adoptada. Léanse antes de usar estas cifras como referencia.

## Convenciones

- **Importes en céntimos enteros** en todos los campos (`hechos`, `parametros.valor`,
  `resultado_centimos`). La `unidad` de cada parámetro se declara (`centimos`, `meses`,
  `anios`, `por_ciento`, `decimas_de_punto_porcentual`, `unidades`).
- **Redondeo:** un único redondeo HALF_UP (mitad al alza) por magnitud legal, según
  `docs/ADR/003`: cada aplicación de escala, cada fórmula de tramo, cada prorrateo por
  meses y cada resultado de paso se redondean de forma independiente; las operaciones
  `sum/sub/mul/div/min/max` no redondean.
- **Aplicación de la escala (regla para el motor):** se usa la **cuota publicada en la
  tabla** de cada tramo como punto de partida (`cuota del tramo + tipo × (base − límite
  inferior)`), no la recomputación acumulativa desde los tipos. La tabla legal publica la
  cuota íntegra de cada techo ya redondeada, y es esa magnitud la que manda. Recomputar
  desde los tipos deriva ±1 céntimo en algunos casos (detectado en la doble revisión:
  P5, P7 y P8 de Madrid difieren 1 céntimo entre ambos métodos; los JSON siguen el método
  de la cuota publicada, verificado a mano: p. ej. P7-Madrid, 3.841,42 € + 17,4 % ×
  1.133,76 € = 4.038,69 €).
- **Desigualdades:** cada tramo de `tramos` declara `incluye_inf`/`incluye_sup`; los límites
  de tabla pertenecen al tramo inferior. «Inferiores a» del art. 20 y de la DA 61.ª se
  aplican como estrictos.
- **Vigencia:** la LIRPF se cita desde el snapshot `sources/lirpf_35_2006/2026/pre2027/`
  (el fichero consolidado ya aplica reformas con efectos 1-1-2027, p. ej. la DA 61.ª con
  importes de 2027). La DT 18.ª remite a la redacción de 31-12-2012
  (`sources/aux/2012/`). Véase DUDAS.md 16 y 17.
- **Origen de cada cifra:** `boe_statutory_reference` (calculada desde el texto de la ley
  citado) u `official_manual` (solo si la AEAT la publica; en esta tanda no se ha usado).
  Cada paso y parámetro lleva `articulo` y `fuente` (`ruta` + `sha256` dentro de `sources/`,
  o `url` para fuentes en línea no archivadas).

## Formato de cada JSON

```
{ version, ejercicio, devengo, comunidad, comunidad_nombre, perfil, titulo,
  declaraciones: [ {
    id, modalidad, etiqueta, descripcion_hechos,     # hechos en lenguaje del contribuyente
    hechos: { nombre: céntimos, ... },                # solo enteros
    parametros: { nombre: { valor, unidad, articulo, fuente, origen } },
    escalas: { nombre: [[limite_inf, cuota_en_limite, limite_sup|null, "tipo%"], ...] },
    tramos:  { nombre: [{ li, ls, incluye_inf, incluye_sup, formula }, ...] },
    pasos: [ { id, descripcion, articulo, fuente, origen, operacion, calculo,
               resultado_centimos, requisitos? } ],   # en orden de cálculo
    resultado_final: { cuota_diferencial_centimos, resultado, importe_centimos },
    obligacion_declarar: { ... art. 96 LIRPF ... }
  } ],
  comparacion?                                        # solo P3: individual vs conjunta
}
```

La cadena de `pasos` cubre, en orden: rendimiento íntegro → gastos (SS y 2.000 €) →
rendimiento neto → RNT* a efectos del art. 20 → reducción del art. 20 → bases imponibles
(general, del ahorro, reducción conjunta de 3.400 €) → reducciones de base (art. 51/52) →
bases liquidables → mínimos estatal y autonómico → cuotas íntegras (general y del ahorro,
estatal y autonómica, con la especialidad de anualidades de los arts. 64/75 cuando procede) →
cada deducción (estatal, autonómica, DA 61.ª, maternidad, 81 bis) → cuotas líquidas →
retenciones → cuota diferencial → resultado.

## Vocabulario del árbol `calculo`

`const {centimos}` · `param {ref}` · `ref {ref}` (`hechos.*`, `pasos.*`) ·
`sum|sub|mul|div|min|max {args[]}` (`sub`/`div` binarias) · `redondear {args[0]}` ·
`pct {base, porcentaje}` · `escala {tabla, base}` (redondea la base, aplica la escala y
redondea el resultado) · `tramo {tabla, base, seleccionado, formula}` (re-selecciona el
tramo con la semántica de inclusión declarada y evalúa `const` o `formula_lineal
{constante, coef_centesimal, limite_inferior, base}`) · `proporcion {anual, meses}`
(anual × meses / 12, redondeado) · `cmp {operador, izq, der}` (devuelve 1/0) ·
`si {condicion, si, sino}`. Las condiciones se combinan con `mul` (AND de 1/0).

## Verificación

```
python3 tests/declaraciones_tipo/2026/verificar.py
```

Solo biblioteca estándar, sin importar nada del repo; termina en segundos. Reevalúa los 932
pasos con `Decimal` desde los `hechos` y `parametros` declarados, y falla si: un resultado no
cuadra con su árbol; la cadena de sumas no cierra (RNT, BLG, cuotas líquidas, cuota
diferencial); alguna deducción calculada no entra en la cuota diferencial; algún paso con
resultado no nulo queda sin consumir; una escala no es internamente consistente (cuota
publicada en cada techo = cuota del tramo anterior calculada); el bloque de obligación de
declarar (art. 96) no se rederive de los hechos; la comparación de P3 no cuadra; o el
SHA-256 de una fuente citada no coincide con el fichero de `sources/`.

## Cómo añadir una comunidad

1. Crear la carpeta `<comunidad>/` con un JSON por perfil, copiando la estructura de los
   existentes: mismos `hechos` del perfil, y `parametros`/`escalas`/`tramos` con las
   cuantías, escala, mínimos y deducciones de esa comunidad, cada uno con su `articulo`,
   `fuente` (ruta de `sources/` + SHA-256, o URL) y `origen`.
2. La cadena estatal (rendimientos, art. 20, bases, mínimos estatales, cuota estatal, DA 61.ª,
   maternidad, 81 bis, art. 96) es idéntica; solo cambian la escala autonómica, el mínimo
   autonómico y las deducciones autonómicas.
3. Si la comunidad tiene un tipo de deducción que requiere una operación nueva del
   vocabulario, añadirla a `verificar.py` (evaluador + `recoger_refs_pasos`) y documentarla
   aquí.
4. Ejecutar `verificar.py`: debe pasar con la nueva carpeta incluida.

## Cómo añadir un perfil

Copiar un JSON existente como plantilla, sustituir `descripcion_hechos` y `hechos` por los
del nuevo contribuyente (importes realistas, con céntimos, que activen las reglas y al menos
un límite que recorte algo), y rehacer la cadena de `pasos` desde la ley. Toda ambigüedad
jurídica nueva debe documentarse en `DUDAS.md` con su efecto en euros, no elegirse en silencio.

## Doble revisión realizada

Cada declaración se calculó por dos caminos independientes antes de emitirla (cálculo a mano
sobre el texto de la ley y generador con `Decimal`) y, después de emitir los JSON, se
recalcularon las 24 por un tercer camino (reimplementación con iteración de tramos en bucle,
leyendo los JSON entregados). Las discrepancias detectadas y su resolución:

1. Errores de aritmética manual en el cálculo a mano (path 1) en varias cuotas autonómicas
   (P3-Galicia, P4, P5, P6-Madrid, P7, P8-Madrid): el generador y el path 3 coinciden entre
   sí; el cálculo a mano era el que fallaba. Corregido: mandan los JSON.
2. Un SHA-256 de la LGT mal transcrito en las citas: lo detectó `verificar.py` al contrastar
   con el fichero real y con `sources/MANIFEST.json`; corregido y reemitido.
3. Diferencia de ±1 céntimo entre el método de cuota publicada y el acumulativo desde tipos
   (path 3) en P5, P7 y P8 de Madrid: resuelta a favor de la cuota publicada (ver convención
   de aplicación de la escala arriba); no es un error de los JSON, es una regla que el motor
   debe respetar.
