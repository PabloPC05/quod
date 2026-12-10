# Guía rápida de Catala 1.x para subagentes (DeepSeek)

Versión instalada: **Catala 1.3.2** (`LD_LIBRARY_PATH= nix develop --command <cmd>`). Todo lo de esta guía está **comprobado contra ese compilador** (no es de memoria). Cualquier sintaxis de Catala 0.x o inventada fallará en `clerk typecheck`; si dudas de una construcción, pruébala con `clerk typecheck` antes de usarla, no la supongas.

## 1. Estructura obligatoria de un módulo (`src/lirpf/2026/<modulo>.catala_en.md`)

El archivo ya existe como esqueleto registrado en `clerk.toml`: **conserva la cabecera `> Module ...` tal cual** y rellena el resto.

````markdown
> Module Nombre_modulo
> Using Fiscal_types

# Ley 35/2006 (LIRPF) — Artículo XX. Título literal

Texto literal copiado sin modificar desde `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`.

```catala-metadata
declaration scope NombreScope:
  input entrada_dinero content money
  input condicion_booleana content boolean
  internal variable_intermedia content money
  output resultado_final content money
```

```catala
scope NombreScope:
  definition variable_intermedia equals entrada_dinero * 50%

  label regla_general
  definition resultado_final equals entrada_dinero

  exception regla_general
  definition resultado_final
  under condition condicion_booleana
  consequence equals $0
```
````

Uso de otro módulo: `> Using Fiscal_types` y referencias cualificadas (`Fiscal_types.TaxPeriod`, `Fiscal_types.ResidenceTerritory`). Los constructores de enumeraciones importadas se escriben sin prefijo (`Individual`, `CommonRegime content Madrid`).

## 2. Tipos primitivos y literales (comprobado)

- **Dinero (`money`):** prefijo **`$`**, nunca `€` (el `€` es del dialecto francés y no parsea en `catala_en`): `$0`, `$5,550`, `$14,852.00`, `$17,673.52`. Miles con `,`, decimales con `.`, **máximo dos decimales** (`$1.005` es error de sintaxis).
- **Redondeo de `money`:** cada operación redondea a céntimos alejándose de cero (`$1 / 8 = $0.13`), y redondea **en cada paso**. `round of $12.35` redondea al euro. Detalle en `src/core/fiscal_types.catala_en.md` §4. No inventes reglas de redondeo de la AEAT.
- **Decimales y porcentajes (`decimal`):** `0.25`, `19%` (= `0.19`), `1.75`. `money * decimal` → `money` (`$1,000 * 19%`). Conversión: `decimal of 3`, `integer of $3.50` (redondea), `integer of 3.99` (trunca).
- **Enteros (`integer`):** `0`, `65`, `2026`.
- **Booleanos:** `true`, `false`, `and`, `or`, `not`.
- **Fechas y duraciones:** `|2026-12-31|`, `|2026-01-01| + 365 day`, `1 year`. Funciones: `Date.of_year_month_day of (2026, 12, 31)`, `Date.get_year of d`.
- **Mínimo / máximo:** `Money.min of $1, $2`, `Money.max of $1, $2`, `Integer.min of a, b`, `Decimal.max of a, b` (no existe `max of` a secas).
- **Opcionales:** `optional of date`, constructores `Present content x` / `Absent`, con `match ... with pattern -- Absent: ... -- Present content x: ...`.
- **Listas (`list of T`):**
  - Suma: `Money.sum of (map each x among lista to x.importe)` (`sum money of` está obsoleto: da aviso).
  - Filtro: `list of x among lista such that x.es_valido`
  - Suma filtrada: `Money.sum of (map each x among (list of x among lista such that x.es_valido) to x.importe)`
  - Conteo: `number of lista`
  - Existencia / universal: `exists x among lista such that x.es_valido`, `for all x among lista we have x.es_valido`

## 3. Reglas de lógica por defecto (`label` y `exception`)

1. Toda definición base que pueda ser modificada por un apartado posterior lleva `label nombre_regla`.
2. La excepción declara `exception nombre_regla`; una excepción de excepción lleva su propio `label` y la siguiente apunta a ese label (ver `TaxPeriod` en `src/core/fiscal_types.catala_en.md`).
3. **Prohibido** escribir `under condition not excepcion_b` en la regla base para evitar conflictos: deja que `exception` resuelva la prioridad.
4. Escalas por tramos: usa el *scope* genérico de `Fiscal_math` cuando exista; mientras tanto, `if ... then ... else ...` sin mutabilidad. No declares tu propio tipo de escala.

## 4. Estructura obligatoria de tests (`src/lirpf/tests/test_<modulo>.catala_en.md`)

El *scope* probado se cualifica con el nombre del módulo (en Catala 1.x es obligatorio):

````markdown
> Using Nombre_modulo

```catala
#[test]
declaration scope Test_Modulo_Frontera:
  output result scope Nombre_modulo.NombreScope

scope Test_Modulo_Frontera:
  definition result.entrada_dinero equals $14,852.00
  definition result.condicion_booleana equals false
  assertion result.resultado_final = $14,852.00
```
````

Cada umbral `u` del texto legal lleva 4 tests: `0`, `u - 0.01`, `u`, `u + 0.01`.

## 5. Comprobación obligatoria antes de terminar

```bash
LD_LIBRARY_PATH= nix develop --command bash -c '
  clerk typecheck &&
  clerk test --backend ocaml && clerk test --backend python && clerk test --backend c &&
  clerk build'
python3 scripts/check_repo.py
python3 scripts/orchestrate_wave1.py verify-scope W1-XX
```

## 6. Trampas comprobadas en la Oleada 1 (Batch 1)

- **Precedencia de `Money.min` / `Money.max`:** `Money.max of $0, a - b` se lee como `(Money.max of $0, a) - b`, y `Money.min of a, b * 3.0` como `(Money.min of a, b) * 3.0`. Pon siempre entre paréntesis el segundo argumento: `Money.max of $0, (a - b)`.
- **Excepciones hermanas:** si dos `exception` del mismo `label` se cumplen a la vez, Catala lanza `Conflict` aunque den el mismo valor. Cuando dos supuestos legales pueden concurrir, encadénalos (cada uno con su `label`, el siguiente `exception` del anterior) en el orden de prelación del texto.
- **Comparaciones con porcentajes:** `money * decimal` redondea a céntimos antes de comparar, y desplaza umbrales como «el 85 por ciento de la suma». Para condiciones del tipo «X supera el N % de Y», compara en `decimal` (`decimal of x > (decimal of y) * 85%`). Los importes que se pagan o se suman sí se quedan en `money`.
- **Aritmética de fechas:** `fecha + 2 month` lanza `ambiguous date computation` si el día no existe (31-12 + 2 meses). Usa `Date.add_round_down` / `Date.sub_round_down` (último día del mes, como el art. 5.1 del Código Civil).
- **Tests que usan constructores de `Fiscal_types`** (`None`, `Individual`, `CommonRegime content Madrid`…) necesitan también `> Using Fiscal_types` en el fichero de test.
- **Sub-scopes:** quien llama a un sub-scope debe definir todas sus entradas, no solo las de la rama que le interesa. Para encadenar módulos de tandas distintas, pasa los valores como `input`.
- **Umbrales de edad:** «edad superior a N años» y «mayor de N años» se modelan como `completed_age >= N` (ADR 002).
- **Convenciones transversales:** la tabla de desigualdades del BOE a operador Catala, el cómputo de plazos y fechas y la regla `money` frente a `decimal` están fijados en `docs/ADR/003-convenciones-de-modelado.md`; ante un umbral, un plazo o un redondeo nuevo se aplica ese ADR, no el criterio del módulo.

- **`List.sequence` es semiabierto** en Catala 1.3.2 (`List.sequence of 1, n` va de 1 a n−1, aunque la documentación diga lo contrario): para recorrer los ordinales 1..n usa `List.sequence of 1, (n + 1)` (W2-GA-02 y W2-M-03 lo fijan con tests).

## 7. Antipatrones prohibidos

- Redefinir tipos o *scopes* de `Fiscal_types` / `Fiscal_math` (`TaxPeriod`, `CompletedAge`, `ResidenceTerritory`, `CommonRegimeAutonomousCommunity`, `FilingMode`, `DisabilityLevel`…). `AutonomousCommunity` ya no existe.
- `> Using` de otro módulo de tu misma tanda: los datos que vengan de otro ticket entran como `input` con el nombre del glosario; la integración se hace en la tanda siguiente.
- Modificar un solo carácter del texto del BOE copiado en el cuerpo Markdown.
- Tocar `clerk.toml`, `docs/COVERAGE.md`, `docs/GLOSSARY.md`, `src/core/*` o cualquier archivo fuera de tu contrato. Los nombres nuevos se proponen en `docs/glossary_proposals/W1-XX.md`.
