# ADR-065: Fallecimiento en el art. 61.4.ª y divisor del prorrateo

- **Fecha:** 2026-12-23
- **Estado:** Aceptado
- **Artículos afectados:** LIRPF 58, 59 y 61.1.ª, 61.3.ª, 61.4.ª y 61.5.ª.
- **Fuentes:** LIRPF consolidada (`sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`); Manual Práctico de Renta 2025 de la AEAT, apartados «Mínimo por descendientes» y «Mínimo por ascendientes»; `docs/ADR/002-umbrales-de-edad.md`; `docs/ADR/003-convenciones-de-modelado.md` §4.4.

## Contexto

El art. 61.3.ª fija la fecha de devengo como referencia de las circunstancias personales y familiares. El art. 61.4.ª establece una excepción expresa para la cuantía cuando fallece durante el ejercicio un descendiente o ascendiente que genera el derecho. El texto y el Manual Práctico de Renta de la AEAT requieren separar la comprobación de ese derecho de la cuantía fija por fallecimiento.

Además, el art. 61.1.ª ordena prorratear por partes iguales cuando varios contribuyentes tienen derecho respecto de la misma persona. El número de contribuyentes con derecho puede llegar como dato fuera de contrato con valor cero o negativo; sustituirlo por uno genera una aportación que no corresponde a ningún contribuyente con derecho.

## Texto legal relevante

Las citas siguientes se transcriben literalmente de `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`.

**Artículo 61.1.ª:**

> 1.ª Cuando dos o más contribuyentes tengan derecho a la aplicación del mínimo por descendientes, ascendientes o discapacidad, respecto de los mismos ascendientes o descendientes, su importe se prorrateará entre ellos por partes iguales.

**Artículo 61.3.ª:**

> 3.ª La determinación de las circunstancias personales y familiares que deban tenerse en cuenta a efectos de lo establecido en los artículos 57, 58, 59 y 60 de esta Ley, se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto.

**Artículo 61.4.ª:**

> 4.ª No obstante lo dispuesto en el apartado anterior, en caso de fallecimiento de un descendiente o ascendiente que genere el derecho al mínimo por descendientes o ascendientes, la cuantía será de 2.400 euros anuales o 1.150 euros anuales por ese descendiente o ascendiente, respectivamente.

## Decisión

### Fecha de comprobación y cuantía por fallecimiento

Para una persona viva (`death_date = Absent`), la edad y las demás circunstancias personales y familiares relevantes se evalúan estrictamente a `accrual_date`: el 31 de diciembre o la fecha de devengo que corresponda al contribuyente. Se aplica el art. 61.3.ª y el criterio temporal de `docs/ADR/002-umbrales-de-edad.md`.

Para un descendiente o ascendiente fallecido durante el ejercicio (`death_date = Present content death_day`), los requisitos para generar el derecho se verifican a `death_day`. En particular, el descendiente debe tener menos de 25 años y el ascendiente debe tener al menos 65 años, salvo que genere derecho por discapacidad; también se comprueban a esa fecha las demás circunstancias aplicables, incluida la convivencia exigida para ascendientes conforme al art. 61.5.ª. La edad se calcula con el criterio de años cumplidos de ADR 002.

Una vez generado el derecho, la cuantía del mínimo por esa persona fallecida es la fija del art. 61.4.ª: **2.400 euros** por descendiente o **1.150 euros** por ascendiente. No se aplica el incremento del art. 58.2 por menor de tres años ni el del art. 59.2 por mayor de 75 años. El derecho de discapacidad que proceda se trata separadamente conforme al art. 60, con su propio prorrateo del art. 61.1.ª.

### Divisor del prorrateo

Cuando `taxpayers_sharing_minimum >= 1`, la aportación correspondiente a esa persona se divide por ese número, en `decimal`, y se convierte a `money` una sola vez en el último paso, conforme a `docs/ADR/003-convenciones-de-modelado.md` §4.4 y sus reglas de redondeo.

Cuando `taxpayers_sharing_minimum <= 0`, dato fuera de contrato que representa cero contribuyentes con derecho, la aportación de esa persona al mínimo prorrateado es `0.0` en cálculos `decimal` (equivalente a `$0` al convertir a `money`). No se divide y nunca se reemplaza el divisor por 1. Así se evita tanto la división por cero durante fuzzing como fabricar una aportación íntegra sin contribuyentes con derecho.

## Consecuencias y pruebas

- Los scopes de generación mantienen `death_date` para fijar a `death_day` los requisitos del derecho de las personas fallecidas.
- Los incrementos por edad se calculan únicamente en la rama de personas vivas y usan `accrual_date`; la excepción etiquetada de art. 61.4.ª fija la cuantía de la persona fallecida.
- Todos los prorrateos familiares y de discapacidad producen cero cuando el número de contribuyentes con derecho es cero o negativo. Los casos con divisor 1, 2 y 3 verifican el reparto, incluyendo la conversión única final.
- Los tests de descendientes y ascendientes fallecidos cubren tanto la edad a `death_day` como la cuantía fija legal.
