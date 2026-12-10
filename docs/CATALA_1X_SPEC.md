# Guía rápida de Catala 1.x para subagentes (DeepSeek)

Usa EXCLUSIVAMENTE esta sintaxis de **Catala 1.x**. Cualquier sintaxis de Catala 0.x o inventada fallará en `clerk typecheck`.

## 1. Estructura obligatoria de un módulo (`src/lirpf/2026/<modulo>.catala_en.md`)

```markdown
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
  label regla_general
  definition resultado_final equals entrada_dinero

  exception regla_general
  definition resultado_final
  under condition condicion_booleana
  consequence equals €0
```
```

## 2. Tipos primitivos y literales exactos

- **Dinero (`money`):** `€0`, `€5,550`, `€14,852.00` (separador de miles `,` y decimal `.`). Operaciones: `+`, `-`, `*` con `decimal` o `integer` (`€1,000 * 19%`), redondeo explícito con `round €12.345`.
- **Decimales y porcentajes (`decimal`):** `0.25`, `19%` (equivale a `0.19`). Conversión desde entero: `decimal of x`.
- **Enteros (`integer`):** `0`, `65`, `2026`.
- **Booleanos (`boolean`):** `true`, `false`, `and`, `or`, `not`.
- **Fechas (`date`) y duraciones (`duration`):** `|2026-12-31|`, `365 day`, `1 year`.
- **Listas (`list of T`):**
  - Suma: `sum money of item.importe for item in lista`
  - Conteo: `number of item in lista`
  - Filtro: `sum money of item.importe for item in lista such that item.es_valido`
  - Existencia / universal: `exists item in lista such that ...`, `for all item in lista we have ...`

## 3. Reglas de lógica por defecto (`label` y `exception`)

1. Toda definición base que pueda ser modificada por un apartado posterior lleva `label nombre_regla`.
2. La excepción declara `exception nombre_regla` (o `exception regla_anterior` si encadena prioridades).
3. **Prohibido** escribir `under condition not excepcion_b` en la regla base para evitar conflictos: deja que `exception` resuelva la prioridad.
4. Para funciones por tramos (escalas), usa un *scope* auxiliar o suma tramo a tramo con expresiones `if ... then ... else ...` sin mutabilidad.

## 4. Estructura obligatoria de tests (`src/lirpf/tests/test_<modulo>.catala_en.md`)

```markdown
> Using Nombre_modulo

```catala
#[test]
declaration scope Test_Modulo_Frontera:
  output result scope NombreScope

scope Test_Modulo_Frontera:
  definition result.entrada_dinero equals €14,852.00
  definition result.condicion_booleana equals false
  assertion result.resultado_final = €14,852.00
```
```

## 5. Antipatrón prohibido
- No redefinir `AutonomousCommunity`, `FilingMode` ni `DisabilityLevel` (vienen de `Fiscal_types`).
- No modificar ni un carácter del texto del BOE copiado en el cuerpo Markdown.
- No tocar `clerk.toml`, `docs/COVERAGE.md` ni `src/core/*` desde un worktree de tarea.
