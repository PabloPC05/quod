---
title: "De semi-paper a artefacto reproducible: evaluando Quod con rigor estadístico sobre Catala 1.3.2"
description: "Cómo convertimos los informes dispersos de Quod en un preprint reproducible en el commit 6d00fddd: 798 scopes simbólicos, mutación en 15 módulos (W1–W6), compilador ciego sobre 40 artículos inéditos y frontera honesta de validación externa 2026."
date: 2026-12-22
draft: true
note: "Borrador staged en quod (paper/portfolio_draft/). No modifica PabloPC05/portfolio ni los PR #1, #2 o #3."
---

## Por qué un buen post técnico todavía no es un paper

El primer balance técnico sobre **Quod** (formalizar derecho tributario español de 2026 en Catala 1.3.2) dejó una tesis clara: conseguimos clavar miles de cálculos al céntimo en tres motores (OCaml, Python y C), pero ninguna ruta automática acreditó suficiencia jurídica autónoma sobre artículos inéditos.

Sin embargo, pasar de un post técnico honesto a un **artefacto reproducible y publicable** exigía cerrar cinco brechas concretas:

1. **Unificar la ejecución en un solo commit base (`6d00fddd`)** y separar con total transparencia qué resultados son reproducibles desde Git y cuáles solo existen como actas conservadas.
2. **Ampliar las mediciones deterministas locales** (mutación más allá de un único módulo piloto, barrido simbólico completo y evaluación ciega del compilador sin LLM sobre una muestra estratificada inédita preregistrada con SHA-256), añadiendo intervalos de confianza (Wilson / Clopper-Pearson 95 %), pruebas pareadas exactas (McNemar / Fisher) y análisis de potencia.
3. **Sellar la frontera de validación externa 2026 (`validado_aeat: 0`)** con un arnés parametrizado por ejercicio (`--year 2026 --ref`) que impide por construcción atribuir datos de 2025 a Quod 2026.
4. **Normalizar costes reales y esfuerzo humano** sin inventar tarifas en euros (`null`) ni horas humanas retrospectivas (`N/A`).
5. **Situar Quod en la bibliografía verificada** de *Rules as Code*, microsimulación fiscal, verificación de software y traducción legal con LLMs.

---

## Cuatro mediciones nuevas en el commit unificado `6d00fddd`

| Medición unificada (`6d00fddd`) | Resultado verificado | Qué revela realmente |
| :--- | :--- | :--- |
| **Barrido simbólico completo** (`scripts/scan_symbolic.py`) | **798 / 798 *scopes*** (362 módulos, 285,9 s, 0 errores): **0 conflictos reproducidos**, 692 `clean` (86,7 %), 78 `undefined_variable`, 27 `unsupported`, 1 `conflict [hypothesis]` | Cero colisiones de prioridad reproducibles en todo el motor, pero un 13,3 % de *scopes* sigue fuera del estado `clean`. |
| **Mutación multi-módulo estratificada** (15 módulos, W1–W6) | **215 / 228 mutantes puntuables detectados** (94,3 %, IC Wilson 95 % `[90,5, 96,6]` %, 0 inválidos, 2 excepciones internas, **13 sobrevivientes reales**) | El piloto único (`Lsc_legal_reserve`, 28/30) ocultaba huecos reales: **`comparador` cae al 73,9 % (17/23)** —por debajo de la puerta del 80 %—, con 7 sobrevivientes en `Movable_capital_income` y 2 en `Lgt_late_payment_interest`. |
| **Paridad multi-backend** (mismos 15 módulos) | **1.032 casos `#[test]`** en 27 ficheros Coder+Oracle pasan con salida `0` en **OCaml (15,3 s), Python (6,7 s) y C (22,5 s)** | 3.096 ejecuciones idénticas en tres compiladores, verificando consistencia de ejecución (no interpretación legal vinculante). |
| **Compilador sin LLM en muestra ciega `P40`** (`seed=20261222`, SHA-256 `195cb857`) | **0 / 40 artículos completos** (IC Clopper-Pearson 95 % `[0,0, 8,8]` %), 1 / 40 emitido parcialmente (`P40-01`) con `catala typecheck` en verde tras el fix de notas editoriales | Contraste exacto de Fisher frente al 4/8 conocido adaptado: `p = 0,00035`. Confirma sobreajuste severo de gramáticas rígidas al formato editorial del BOE. |

---

## Un defecto pequeño con impacto masivo: notas editoriales `>` en el BOE

Al censar los **4.844 artículos inéditos elegibles de 2026** (estrictamente disjuntos de `F50`, `F300`, `R20`, `A20`, `W0–W6` y prototipos previos), comprobamos que **2.089 (43,1 %)** —y el **76,7 %** de los artículos con excepciones/condiciones— contienen líneas que empiezan por `>` (notas editoriales de consolidación en `legalize-es`). Catala 1.3.2 interpreta cualquier `>` inicial fuera de bloques de código como una directiva del compilador (`> Module`, `> Using`).

Aislamos y corregimos el defecto en `packaging.py` preservando intacto el texto literal (SHA-256 original) y el mapeo 1:1 de líneas, y validamos el fix con tests unitarios y con `catala typecheck` real sobre `P40-01` (`CCAA_ANDALUCIA:2026:art-52`).

---

## Estadística rigurosa y qué sigue abierto

- **Potencia estadística:** con $n=3$ (`luna-ir`), un `0/3` tiene cota superior exacta del 70,8 % y potencia de McNemar del 0 %. El nuevo protocolo preregistrado `QUOD-PROTO-2026-P40` fija $N=40$ artículos evaluados por exactamente las mismas rutas (sin asignar por complejidad), alcanzando $>80\%$ de potencia exacta de McNemar para efectos grandes ($p_{10}=0,30, p_{01}=0,05$).
- **Frontera externa 2026 (`validado_aeat: 0`):** Renta WEB Open 2026 no se publica hasta la campaña de primavera de 2027. Sí incorporamos 5 escenarios oficiales del **Manual Práctico de IVA 2026** (45 casillas) al arnés `--year 2026 --ref` y mantenemos estrictamente separado el estudio control de Renta WEB Open 2025 (donde Quod 2026 figura como `not_applicable`).
- **Pendiente de decisión / presupuesto:** ejecutar las dos ramas con LLM (`llm_structured_ir` y `llm_direct_catala`) sobre los 40 artículos congelados de `P40` (runner y telemetría listos con bloqueo `--allow-llm-api`), decidir la publicación del paquete anonimizado `public_bundle/` (auditado con 0 hallazgos de privacidad) y contrastar contra Renta WEB 2026 cuando se publique.

---

## Artefacto y preprint

- Preprint completo en LaTeX y PDF: `paper/main.tex` / `paper/main.pdf` (rama `paper/quod-2026-artifact`).
- Protocolo congelado: `paper/PROTOCOL.md`.
- Reproducción determinista: `make -C paper/artifact all` (`paper/artifact/reproduce.py`).
- Paquete exportable anonimizado (listo para revisión): `paper/artifact/public_bundle/`.
