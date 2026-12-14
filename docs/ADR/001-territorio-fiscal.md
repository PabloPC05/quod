# ADR-001: Territorio fiscal, devengo y edad a la fecha de devengo en `Fiscal_types`

- **Fecha:** 2026-12-10
- **Estado:** Aceptado
- **Artículos afectados:** [LIRPF 4.2 y 4.3, 12, 13, 61.3.ª, 68.4, 72, DA 32.ª]
- **Fuentes:** BOE (`legalize-es`) fijado en `sources/MANIFEST.json` (LIRPF `BOE-A-2006-20764`, commit `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256 `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`). No se usa Manual Práctico AEAT ni consulta DGT para esta decisión: los textos citados bastan para el modelado y las dudas que quedan abiertas no están resueltas por ninguna de las fuentes autorizadas disponibles en el repo.

## Contexto y ambigüedad detectada

1. **Mezcla de regímenes en una sola enumeración.** La enumeración `AutonomousCommunity` de la Oleada 0 metía las 15 comunidades autónomas de régimen común, Navarra y un valor `BasqueCountry` en la misma lista. Eso hace imposible tipar los bloques del PLAN: 2B necesita exactamente las comunidades de régimen común, 2C necesita los territorios forales y Ceuta/Melilla no son comunidades autónomas. Además conflaciona dos unidades territoriales distintas: el régimen foral vasco (concierto) se aplica por **territorio histórico** (Álava, Bizkaia, Gipuzkoa), no por el País Vasco como bloque, y Navarra tiene **convenio económico** propio. Texto literal (art. 4.2 LIRPF): «los regímenes tributarios forales de concierto y convenio económico en vigor, respectivamente, en los Territorios Históricos del País Vasco y en la Comunidad Foral de Navarra». Ceuta y Melilla quedan fuera de las comunidades autónomas por la propia rúbrica de la Ley 22/2009 que cita el art. 3.2 LIRPF («Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía») y tienen escala autonómica propia (DA 32.ª) y deducción por rentas obtenidas allí (art. 68.4).
2. **Canarias no es foral.** El art. 4.3 LIRPF cita Canarias junto a Ceuta y Melilla solo por sus «especialidades previstas en su normativa específica» (REF, IGIC). Canarias es comunidad autónoma de régimen común y no debe salir de esa enumeración.
3. **Identificador híbrido.** `CastillaLaMancha` estaba en español mientras el resto de constructores estaban en inglés, contra la convención de `docs/GLOSSARY.md`.
4. **Qué fecha fija la edad.** Ni el art. 12 ni el art. 13 hablan de la edad, y el art. 57.2 LIRPF solo dice «Cuando el contribuyente tenga una edad superior a 65 años». El anclaje temporal no es explícito en el art. 57: se deduce del art. 61.3.ª LIRPF, que ordena atender a «la situación existente en la fecha de devengo del Impuesto» para los mínimos de los arts. 57 a 60. Es una inferencia, no una cita literal del art. 57, y se deja documentada aquí.
5. **Ambigüedad no resuelta por el BOE: nacidos el 29 de febrero.** Ninguno de los artículos fijados regula cuándo cumple años quien nace en 29 de febrero en un año no bisiesto. Decisión adoptada más abajo; queda abierta la posibilidad de una consulta DGT si aparece un caso real.
6. **Fallecimiento fuera del ejercicio.** El art. 13.1 presupone que el fallecimiento ocurre dentro del año natural. Si `deceased_on` cae fuera de `tax_year`, no hay regla aplicable: se trata como precondición del *scope* (error de quien llama), no como supuesto modelado.
7. **Art. 68.4 mezcla dos dimensiones.** La deducción por Ceuta y Melilla exige residencia habitual y efectiva (apartados 1.º y 2.º) **y** rentas obtenidas en las ciudades (apartado 3.º). La residencia es un dato del contribuyente; el origen de la renta es un dato de cada renta. Este ADR solo resuelve la primera dimensión.
8. **Redondeos.** No hay ninguna regla de redondeo oficial en `sources/` para los artículos de las Oleadas 0–1. `AGENTS.md` §1.1 prohíbe inventar texto legal, así que no se modela ninguna; solo se documenta y se fija con tests el comportamiento nativo de `money` en Catala 1.3.2.

## Decisión adoptada

### Territorio

Se sustituye `AutonomousCommunity` por cuatro enumeraciones, sin duplicar ningún valor:

| Enumeración | Constructores | Régimen / uso |
| :--- | :--- | :--- |
| `CommonRegimeAutonomousCommunity` | `Andalusia`, `Aragon`, `Asturias`, `BalearicIslands`, `CanaryIslands`, `Cantabria`, `CastileAndLeon`, `CastileLaMancha`, `Catalonia`, `Extremadura`, `Galicia`, `LaRioja`, `Madrid`, `Murcia`, `ValencianCommunity` (15) | Régimen común: escalas y deducciones autonómicas de 2A y 2B |
| `BasqueHistoricalTerritory` | `Alava`, `Bizkaia`, `Gipuzkoa` | Territorios históricos del concierto económico (2C) |
| `ForalTerritory` | `Navarre`, `Basque content BasqueHistoricalTerritory` | Convenio navarro frente a concierto vasco desplegado por territorio histórico (2C) |
| `AutonomousCity` | `Ceuta`, `Melilla` | Ciudades con Estatuto de Autonomía: escala de la DA 32.ª y deducción del art. 68.4 |
| `ResidenceTerritory` | `CommonRegime content …`, `ForalRegime content …`, `CityRegime content …`, `AbroadRegime` | Unión de las capas para *scopes* con un único dato de residencia. `AbroadRegime` cubre a los contribuyentes con residencia habitual en el extranjero de los arts. 8.2 y 10.1, a los que el art. 65 aplica la escala del art. 63.1 y la del propio art. 65 en lugar de una autonómica |

Se usa una enumeración con *payload* (soportada en Catala 1.3.2) en lugar de campos opcionales en una `structure`, para que el compilador garantice que todo territorio pertenece a exactamente un régimen. Los constructores de `ResidenceTerritory` (`CommonRegime`, `ForalRegime`, `CityRegime`) se han nombrado distintos de los nombres de enumeración porque Catala 1.3.2 resuelve constructores por nombre y un constructor homónimo de una enumeración rompe el *pattern matching*.

Migración: `Navarre` y `BasqueCountry` desaparecen de la enumeración común; los módulos de 2A y 2B toman `CommonRegimeAutonomousCommunity`, los de 2C toman `ForalTerritory` (o `BasqueHistoricalTerritory` en las normas de cada territorio histórico) y el mapeo del Modelo 100 toma `ResidenceTerritory`. `CastillaLaMancha` pasa a `CastileLaMancha`.

### Devengo y edad

- `scope TaxPeriod`: entradas `tax_year` y `deceased_on` (`optional of date`); salidas `period_start`, `accrual_date` y `period_end`. Regla general el 31 de diciembre (art. 12.2), excepción por fallecimiento en día distinto al 31 de diciembre (arts. 13.1 y 13.2) con `label`/`exception`. `period_end` se deriva de `accrual_date` porque el art. 13.2 hace coincidir fin del período y devengo.
- `scope CompletedAge`: entradas `birth_date` y `reference_date`; salida `completed_age`. El aniversario se calcula sobre el año de la fecha de referencia y se recorta al último día del mes cuando el día de nacimiento no existe en ese año. Para los 29 de febrero el aniversario es el 28 de febrero en años no bisiestos; esa convención es coherente con `Date.is_old_enough_rounding_down` de la biblioteca estándar y con el cómputo civil de plazos (art. 5.1 del Código Civil: si en el mes del vencimiento no hay día equivalente al inicial, el plazo expira el último día del mes). La LIRPF fijada en `sources/` no contiene regla propia (verificado), así que rige el cómputo civil.
- El uso previsto es `reference_date = TaxPeriod.accrual_date`, que se prueba en `src/core/tests/test_fiscal_types.catala_en.md` (fallecimiento el 30-12 frente a devengo el 31-12).
- `FilingMode` y `DisabilityLevel` se mantienen sin cambios. `None` no colisiona en Catala 1.3.2: los tipos opcionales usan `Present`/`Absent`.

### Redondeos

No se crea tipo ni *helper* de redondeo y no se modela ninguna regla de la AEAT: no hay fuente en `sources/`. Se documenta en el módulo, con tests que la verifican, la semántica nativa de `money` (dos decimales, redondeo alejándose de cero en cada operación, literales de dos decimales como máximo).

### Alcance no tocado

El comportamiento del art. 57 (`Minimo_personal`) no se modifica en esta tarea. Queda anotado para 1A que `TaxpayerPersonalAllowance` debería recibir la edad calculada por `CompletedAge` con `reference_date = TaxPeriod.accrual_date`, en lugar de un `taxpayer_age` suelto sin anclaje temporal.

## Consecuencias y pruebas asociadas (`tests/golden_aeat/`)

- `src/core/tests/test_fiscal_types.catala_en.md` (29 tests, verdes en `ocaml`, `python` y `c`): devengo 31-12 sin fallecimiento, fallecimiento el 30-12 (período acortado), el 31-12 (regla general, art. 13.1 no se activa) y el 01-01 (período de un día); edad 65 y 75 justo el día del devengo, el día anterior, el día siguiente y el aniversario siguiente; 29 de febrero en año no bisiesto (28 y 27 de febrero) y en el año siguiente; encadenado devengo → edad con y sin fallecimiento; redondeo de `money` en sus cuatro fronteras documentadas; discriminación de los tres regímenes territoriales.
- `tests/golden_aeat/`: no aplica todavía. Este módulo no produce importes que comparar con Renta WEB; el anclaje contra el Manual Práctico se hará en 1A con el art. 57 completo, usando `accrual_date` como fecha de referencia.
- Riesgo asumido: si el BOE o una consulta DGT fijan otra regla para los nacidos el 29 de febrero, habrá que cambiar `CompletedAge.anniversary_day`; el test del 29 de febrero fallará y obligará a revisar este ADR.

## 6. Precondiciones del llamador

Esta es la sección que varias fichas de ticket citan como «ADR 001 §6» (por ejemplo
`docs/ticket_reports/W2-CV-09__oracle.json` y el contrato de `TaxPeriod`). El número es estable: no
se renumera.

Una **precondición del llamador** es una condición sobre las *entradas* de un `scope` que la ley
presupone pero no regula: el modelo no puede devolver un resultado legal para una entrada que la
norma no contempla, así que la rechaza en vez de inventar un valor. Se distinguen tres cosas:

| Caso | Ejemplo | Qué hace Quod |
| :--- | :--- | :--- |
| Supuesto **no regulado** por la ley | `deceased_on` fuera de `tax_year` en `TaxPeriod` | `scope` de precondición + `assertion`: la evaluación aborta |
| Supuesto **regulado** con otra regla | fallecimiento el 31-12 (art. 13.1 no se activa) | regla normal con `label`/`exception` |
| Dato que el llamador debe aportar ya resuelto | `reference_date` de `CompletedAge` | entrada documentada, sin regla |

Cómo se implementa, con lo que Catala 1.3.2 ofrece:

1. La condición se calcula en un `scope` propio (`TaxPeriodPrecondition`) que **publica un
   booleano**; no se esconde en un `internal`.
2. El `scope` que la exige la declara con `precondition scope` y la comprueba con un `assertion`
   con `#[error.message]`. Un `assertion` que falla es un error fatal (`AssertionFailed`, código de
   salida 123 en `catala interpret`), tanto en el intérprete como en los backends `ocaml`, `python`
   y `c`.
3. La rama negativa **no se puede probar con un `#[test]` de Catala** contra el `scope` que la
   exige, porque un `assertion` fallido no publica ninguna salida: se prueba contra el `scope` de la
   precondición (`src/core/tests/test_fiscal_types.catala_en.md`) **y** con el proceso real y su
   código de salida (`tests/contracts/test_tax_period_contract.py`).

Una precondición no es una regla de derecho y no se cita como tal: no introduce un supuesto en el
modelo, solo impide alimentarlo con uno que la norma no prevé.
