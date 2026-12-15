# ADR-038: el techo del art. 274.1 que mide la dotación es el importe alcanzable (céntimo superior), y el estado sin salida de la reserva legal

- **Fecha:** 2026-12-15
- **Estado:** **Propuesto — no aprobado.** Este ADR lo redacta un agente revisor a petición de la
  revisión principal de la PR #34 (`PabloPC05/quod`, revisión `6354512279`). No puede autoaprobarse:
  el ADR 030 §3.2 lo firmó el Planner de la Oleada 4C y esta decisión lo enmienda, así que la
  aprobación corresponde al Planner o a la revisión humana, no al agente que la propone. Mientras no
  se apruebe, `W4-LSC-02` sigue `pendiente` en `docs/COVERAGE.md`.
- **Artículos afectados:** LSC art. 274.1 (y, por coherencia de la misma regla, el techo del art.
  274.2 y el importe exigido del art. 326, que no cambian).
- **Módulo:** `src/lsc/2026/lsc_legal_reserve.catala_en.md` (`Lsc_legal_reserve`, W4-LSC-02).
- **Fuentes:**
  - LSC (`legalize-es`) fijada en `sources/MANIFEST.json`:
    `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:3149` — «una cifra igual al diez por ciento del
    beneficio del ejercicio se destinará a la reserva legal **hasta que esta alcance, al menos, el
    veinte por ciento del capital social**».
  - `docs/ADR/003-convenciones-de-modelado.md` §3.a (las comparaciones con porcentajes, en `decimal`),
    §3.c.2 (un solo producto sobre `money` y un solo redondeo), §3.d (redondeo único) y §4.1 (el suelo
    `$0` solo donde la ley lo manda).
  - `docs/ADR/020-dudas-planner-lsc.md` §5 (umbral exacto en `decimal`, importe publicado en `money`).
  - `docs/ADR/030-arbitraje-lsc.md` §3.2 y §3.3: la comparación es contra la fracción exacta y la
    dotación se mide «hasta que esta alcance» el techo. **Este ADR enmienda su §3.2** en el punto que
    se explica más abajo y **no reabre** sus tres aserciones de la microescala, que siguen siendo
    ciertas.
  - `docs/AUDIT_W4-LSC_2026-12-15.md` §4.1 (reserva registrada: la incoherencia de un céntimo) y la
    decisión de integración del mismo informe, que deja `W4-LSC-02` en `pendiente` con el
    contraejemplo.

## Contexto y ambigüedad detectada

El art. 274.1 fija dos veces el mismo umbral: la dotación es «una cifra igual al diez por ciento del
beneficio del ejercicio» y la obligación dura «hasta que esta alcance, al menos, el veinte por ciento
del capital social». El módulo calcula tres cosas distintas y las tres tienen que decir lo mismo:

| Magnitud | Cómo se calcula hoy | Unidad |
| :--- | :--- | :--- |
| `legal_reserve_ceiling` (importe publicado) | `share_capital * 20%` | `money`, redondeado al céntimo |
| `reserve_amount_missing_from_ceiling` (distancia) | `Money.max($0, reserve_ceiling − saldo)` | `money`, contra el importe **ya redondeado** |
| `legal_reserve_reaches_ceiling` (¿alcanzado?) | `decimal(saldo + dotación) >= 20% * decimal(capital)` | `decimal`, contra la fracción **exacta** |

Las tres no pueden ser ciertas a la vez con un capital cuyo veinte por ciento tenga fracción de
céntimo. El contraejemplo de la revisión de la PR #34:

| Magnitud | Valor |
| :--- | ---: |
| `share_capital` | `$12,345.67` |
| veinte por ciento exacto | `$2,469.134` |
| importe publicado (`legal_reserve_ceiling`) | `$2,469.13` (redondea a la baja) |
| `legal_reserve_balance` | `$2,469.13` |
| `reserve_amount_missing_from_ceiling` | `$0.00` |
| `legal_reserve_endowment` con beneficio suficiente | `$0.00` |
| `legal_reserve_reaches_ceiling` | `false` (`2.469,13 < 2.469,134`) |

El estado resultante —«no hay nada que dotar» y «no has llegado al techo» a la vez— es **permanente**:
la distancia se calcula con el saldo y el capital, que son las dos entradas que no cambian por sí
solas, de modo que la obligación de dotar que el propio booleano declara viva no se puede extinguir con
ninguna entrada. La revisión lo describe así: «no se puede alcanzar el umbral con las reglas de
dotación actuales».

Conviene separar este estado de otro parecido que **sí** está bien: con un beneficio del ejercicio de
`$0.01` el diez por ciento es `$0,001`, que en céntimos es `$0.00`, y la reserva tampoco alcanza el
techo. Ese estado no es un callejón sin salida: lo extingue un beneficio mayor, que es una entrada del
llamador. El que se repara aquí es el que depende solo del saldo y del capital.

## Decisión propuesta

### 1. El techo que mide la distancia es el importe alcanzable más pequeño, no el importe redondeado

El umbral legal es la fracción exacta del capital (ADR 030 §3.2, que no se toca), y una reserva legal
solo puede tomar valores en céntimos. El conjunto de importes que **cumplen** el precepto es, por
tanto, el de los céntimos mayores o iguales que el veinte por ciento exacto, y su elemento mínimo es
`ceil_céntimo(20 % × capital)`. La dotación se mide contra ese elemento:

```
techo_alcanzable = si el importe publicado ya cumple el umbral exacto, ese importe;
                   si no, ese importe más un céntimo
faltante         = max($0, techo_alcanzable − legal_reserve_balance)
dotación         = min(max($0, 10 % × beneficio), faltante)
```

Con un veinte por ciento de tres decimales, el redondeo al céntimo nunca cae en el punto medio (el
tercer decimal de `0,2 × capital` es siempre par, porque sale de `n/5` con `n` entero de céntimos), así
que «redondea a la baja» y «redondea al alza» se distinguen sin ambigüedad y el ajuste de un céntimo
solo se aplica en el primer caso.

El booleano `legal_reserve_reaches_ceiling` **no cambia**: sigue comparando en `decimal` contra la
fracción exacta, como manda el ADR 030 §3.2. Lo que cambia es que ahora la dotación cierra la
distancia y el booleano pasa a `true` como **consecuencia** de la dotación, no por un cambio de
comparación. Con el criterio anterior, el booleano no podía pasar nunca a `true` en ese estado.

### 2. Por qué el céntimo superior y no el importe publicado

1. **«Alcance, al menos» es `>=`, y la unidad del importe es el céntimo.** El precepto no dice
   «alcance el importe que resulte de redondear el veinte por ciento»: dice «alcance, al menos, el
   veinte por ciento del capital social». Una reserva de `$2,469.13` con un capital de `$12,345.67`
   **no** lo alcanza (`2.469,13 < 2.469,134`), y una de `$2,469.14` sí. La única forma de que la
   dotación y el booleano hablen del mismo umbral es medir la distancia contra el menor importe que lo
   cumple.
2. **El exceso de menos de un céntimo es lícito.** El veinte por ciento no es una prohibición de
   superarlo —el texto no dice «sin superar»—, sino el punto en que cesa la obligación de dotar: una
   reserva legal por encima del veinte por ciento es ordinaria. Por eso redondear la distancia hacia
   arriba no inventa una obligación: elige el importe mínimo que la cumple.
3. **La alternativa deja el módulo sin salida.** Si la distancia se mide contra el importe publicado y
   el publicado redondea a la baja, la dotación es `$0.00` y el booleano `false` para siempre, con
   independencia de las entradas. Eso contradice la lectura que el propio ADR 030 §3.3 fijó («el
   booleano dice si con la dotación del ejercicio ya se ha llegado al techo»): una dotación que nunca
   llega no describe ningún efecto.
4. **La alternativa contraria —comparar el booleano contra el importe publicado— está prohibida.** Es
   el «mero cambio de booleano para verde» que la revisión excluye y contradice el ADR 003 §3.a y el
   ADR 030 §3.2: declararía alcanzado el techo con `$2,469.13` cuando el veinte por ciento exacto es
   `$2,469.134`, y en el caso simétrico (capital `$12,345.68`, publicado `$2,469.14`) declararía
   alcanzado un techo que sí lo está, pero por el redondeo y no por la regla.

### 3. Enmienda del ADR 030 §3.2 y qué queda intacto

El ADR 030 §3.2 justificó las tres aserciones de la microescala con la frase «con un capital de dos
céntimos el veinte por ciento es `$0.004`, y **ningún saldo expresado en céntimos lo alcanza**». Esa
frase es aritméticamente falsa: `$0.01` sí alcanza `$0.004` (y `$0.01` alcanza también el `$0.002` de
un capital de un céntimo). Lo que las tres aserciones del ADR afirman —saldo `$0.00`, beneficio
`$0.00` → `false`— **sigue siendo cierto** con este criterio, porque sin beneficio no hay dotación y el
estado no se mueve; por eso el Oracle de W4-LSC-02 no necesita ningún cambio y este ADR no reabre el
§3.2, solo corrige su justificación y su consecuencia («la obligación de dotar no cesa»), que ahora cesa
en el primer céntimo que cumple el umbral.

### 4. Qué cambia en el código y en los tests

- Una sola expresión: `reserve_amount_missing_from_ceiling` en `LscLegalReserveEndowment`. Ningún
  `input`, `output` ni `internal` cambia de nombre, tipo ni número; la `catala-metadata` congelada no
  se toca.
- `src/lsc/tests/test_lsc_legal_reserve.catala_en.md`: el caso `$12,345.67` / saldo `$2,469.13` pasa de
  «dotación `$0.00` y `false`» a «dotación `$0.01` y `true`» (es el contraejemplo de la revisión); se
  añade la prueba de progreso en dos céntimos (saldo `$2,469.12` → dotación `$0.02` → `true`, que con
  el techo monetario daría `$0.01` y seguiría en `false`) y el caso residual del diez por ciento por
  debajo del céntimo, que se conserva y se documenta; el caso microscópico del capital `$0.02` pasa a
  «dotación `$0.01` y `true`».
- `clerk typecheck` no gana ni pierde avisos en este módulo: `reserve_ceiling` sigue declarado y sin
  uso en `LscLegalReserveAvailability` y `reserve_ceiling` **sí** se usa ahora en la distancia, como
  antes.

### 5. Lo que este ADR no decide

- No toca el art. 274.2 ni el art. 326, cuyas comparaciones ya son exactas y cuyo importe publicado es
  informativo.
- No fija si el diez por ciento del beneficio debe redondearse hacia arriba cuando queda por debajo del
  céntimo: ahí no hay distancia que cerrar y el estado no es permanente (§«Contexto»).
- No autoriza a nadie a tocar los casos del Oracle: la prueba de progreso es del Coder. Si el Planner
  aprueba este ADR, el Oracle independiente debería añadir un caso discriminante en el techo
  alcanzable (capital `$12,345.67`, saldo `$2,469.13`, beneficio suficiente → dotación `$0.01` y
  `true`) y el caso gemelo del saldo `$2,469.12`; esa adición corresponde al rol Oracle, no a este
  agente.

## Consecuencias y pruebas asociadas

| Estado | Antes | Con el criterio propuesto |
| :--- | :--- | :--- |
| capital `$12,345.67`, saldo `$2,469.13`, beneficio `$200,000.00` | dotación `$0.00`, `false` | dotación **`$0.01`**, **`true`** |
| capital `$12,345.67`, saldo `$2,469.12`, beneficio `$200,000.00` | dotación `$0.01`, `false` (sin salida) | dotación **`$0.02`**, **`true`** |
| capital `$12,345.68`, saldo `$2,469.14`, beneficio `$200,000.00` | dotación `$0.00`, `true` | igual |
| capital `$12,345.67`, saldo `$2,469.13`, beneficio `$0.01` | dotación `$0.00`, `false` | igual (diez por ciento < céntimo) |
| capital `$0.02`, saldo `$0.00`, beneficio `$200,000.00` | dotación `$0.00`, `false` | dotación **`$0.01`**, **`true`** (fuera de dominio: art. 4.1) |

Verificación local: `clerk test` del fichero del Coder en los tres backends compilados, con
`scripts/clerk_slot.sh`, y `python3 scripts/check_repo.py`; el detalle y los recuentos están en
`docs/AUDIT_W4-LSC_2026-12-15.md` §9. **No hay contraste contra el Manual Práctico de la AEAT ni contra
Renta WEB Open**, así que este ADR no sostiene ningún `validado_aeat`.

## Aprobación

Pendiente. Quien apruebe debe decidir entre este criterio (§1) y el statu quo, sabiendo que el statu
quo mantiene un estado sin salida y que la revisión de la PR #34 lo rechaza expresamente. Si se
aprueba, el cambio de `docs/COVERAGE.md` para `W4-LSC-02` (de `pendiente` a `auditado`) y la adición
del caso del Oracle son los dos pasos que faltan; ninguno de los dos lo hace este ADR.
