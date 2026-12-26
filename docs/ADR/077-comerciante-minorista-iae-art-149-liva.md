# ADR 077 — condición de comerciante minorista según las normas del IAE

- **Fecha:** 2026-12-26
- **Estado:** Aceptado
- **Ámbito:** W4-IVR-05, `IvaRetailTraderCondition`
- **Fuente primaria:** `sources/liva_37_1992/2026/BOE-A-1992-28740.md`, art. 149.uno.2.º, párrafo segundo.

## Contexto

El segundo párrafo del art. 149.uno.2.º establece dos excepciones al porcentaje mínimo de ventas al público. Ambas se aplican solo a sujetos pasivos que tengan la condición de comerciantes minoristas según las normas reguladoras del Impuesto sobre Actividades Económicas. La interfaz congelada anterior recibía los hechos de falta de actividad comercial previa y de aplicación de signos, índices y módulos, pero no recibía esta condición previa del IAE; por ello podía activar las excepciones sin comprobar uno de sus requisitos legales.

## Texto legal literal

> El requisito establecido en el párrafo anterior no será de aplicación en relación con los sujetos pasivos que tengan la condición de comerciantes minoristas según las normas reguladoras del Impuesto sobre Actividades Económicas, siempre que en ellos concurra alguna de las siguientes circunstancias:
>
> a) Que no puedan calcular el porcentaje que se indica en dicho párrafo por no haber realizado durante el año precedente actividades comerciales.
>
> b) Que les sea de aplicación y no hayan renunciado a la modalidad de signos, índices y módulos del método de estimación objetiva del Impuesto sobre la Renta de las Personas Físicas.

La cita precisa de este texto es **art. 149.uno.2.º, párrafo segundo**, con las letras a) y b). El apartado **149.Dos** se refiere a la determinación reglamentaria de operaciones o procesos que no son transformación.

## Decisión

Añadir `input retail_trader_under_iae_rules content boolean` a `IvaRetailTraderCondition`. `eighty_percent_requirement_met` será verdadero por excepción únicamente cuando esta entrada sea verdadera y además concurra `no_commercial_activity_in_the_prior_year` o `applies_objective_estimate_with_signs_indices_and_modules`. Si falta la condición IAE, el módulo aplica la comparación estricta ordinaria del 80 %.

La condición IAE es un hecho de entrada aportado por el llamador: el alcance de W4-IVR-05 no formaliza las normas del IAE. Se recongela la metadata de W4-IVR-05 con este input y se recalcula su SHA-256; los tests Coder y Oracle incorporan un caso de regresión con `retail_trader_under_iae_rules = false` y concurrencia de la circunstancia de falta de actividad previa.
