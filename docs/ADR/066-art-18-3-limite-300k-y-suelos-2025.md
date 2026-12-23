# ADR-066: Límite del art. 18.2, régimen del art. 18.3 y suelos interpretativos

- **Fecha:** 2026-12-23
- **Estado:** Aceptado
- **Artículos afectados:** LIRPF 18.2, 18.3, 38.2.a) y 92.3.
- **Fuentes:** LIRPF consolidada (`sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`); `docs/ADR/003-convenciones-de-modelado.md` §4.1.

## Contexto

En el art. 18 el tope de 300.000 euros se encuentra en el apartado 2. El apartado 3 regula otras prestaciones, las de los párrafos 1.ª y 2.ª del art. 17.2.a), y exige su percepción en forma de capital. El texto obliga a decidir si el tope del apartado 2 se extiende también a la reducción del apartado 3. La misma cautela de interpretación afecta a dos suelos a `$0` que ya aparecen en `Capital_gains_exemptions_2025` (art. 38.2.a) y `Imputed_income_2025` (art. 92.3).

## Texto legal relevante

Las citas siguientes se copian literalmente de `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`.

**Artículo 18.2:**

> 2. El 30 por ciento de reducción, en el caso de rendimientos íntegros distintos de los previstos en el artículo 17.2. a) de esta Ley que tengan un período de generación superior a dos años, así como aquellos que se califiquen reglamentariamente como obtenidos de forma notoriamente irregular en el tiempo, cuando, en ambos casos, sin perjuicio de lo dispuesto en el párrafo siguiente, se imputen en un único período impositivo.
>
> Tratándose de rendimientos derivados de la extinción de una relación laboral, común o especial, se considerará como período de generación el número de años de servicio del trabajador. En caso de que estos rendimientos se cobren de forma fraccionada, el cómputo del período de generación deberá tener en cuenta el número de años de fraccionamiento, en los términos que reglamentariamente se establezcan. Estos rendimientos no se tendrán en cuenta a efectos de lo establecido en el párrafo siguiente.
>
> No obstante, esta reducción no resultará de aplicación a los rendimientos que tengan un período de generación superior a dos años cuando, en el plazo de los cinco períodos impositivos anteriores a aquél en el que resulten exigibles, el contribuyente hubiera obtenido otros rendimientos con período de generación superior a dos años, a los que hubiera aplicado la reducción prevista en este apartado.
>
> La cuantía del rendimiento íntegro a que se refiere este apartado sobre la que se aplicará la citada reducción no podrá superar el importe de 300.000 euros anuales.
>
> Sin perjuicio del límite previsto en el párrafo anterior, en el caso de rendimientos del trabajo cuya cuantía esté comprendida entre 700.000,01 euros y 1.000.000 de euros y deriven de la extinción de la relación laboral, común o especial, o de la relación mercantil a que se refiere el artículo 17.2 e) de esta Ley, o de ambas, la cuantía del rendimiento sobre la que se aplicará la reducción no podrá superar el importe que resulte de minorar 300.000 euros en la diferencia entre la cuantía del rendimiento y 700.000 euros.
>
> Cuando la cuantía de tales rendimientos fuera igual o superior a 1.000.000 de euros, la cuantía de los rendimientos sobre la que se aplicará la reducción del 30 por ciento será cero.
>
> A estos efectos, la cuantía total del rendimiento del trabajo a computar vendrá determinada por la suma aritmética de los rendimientos del trabajo anteriormente indicados procedentes de la propia empresa o de otras empresas del grupo de sociedades en las que concurran las circunstancias previstas en el artículo 42 del Código de Comercio, con independencia del período impositivo al que se impute cada rendimiento.

**Artículo 18.3:**

> 3. El 30 por ciento de reducción, en el caso de las prestaciones establecidas en el artículo 17.2.a) 1.ª y 2.ª de esta Ley que se perciban en forma de capital, siempre que hayan transcurrido más de dos años desde la primera aportación.
>
> El plazo de dos años no resultará exigible en el caso de prestaciones por invalidez.

**ADR 003, §4.1 (criterio general):**

> **Bases e importes negativos: solo se acota a `$0` donde la ley lo dice.** [...] **Excepciones interpretativas sin cita expresa** (se acotan en $0 porque el resultado negativo no tiene encaje legal, no porque el texto lo diga; pendientes de contraste con DGT/AEAT): art. 92.3 (imputación por derechos de imagen, `imputed_income`) y art. 38.2.a) (ganancia elegible, `capital_gains_exemptions`).

## Decisión

### Límite de 300.000 euros

El límite de 300.000 euros, la minoración progresiva entre 700.000,01 y 1.000.000 euros y el suelo legal de cero desde 1.000.000 euros se aplican exclusivamente a la reducción del art. 18.2. El párrafo del tope identifica expresamente «este apartado», y los párrafos siguientes precisan el mismo conjunto de rendimientos del apartado 2. El art. 18.3 abre una regla separada y sujeta la reducción al capital y al plazo desde la primera aportación, con una excepción expresa para invalidez; no incorpora el tope ni remite al apartado 2. Por ello, `IrregularWorkReduction2025` aplica el tope solo a `eligible_irregular_income_art_18_2`; las prestaciones elegibles del art. 18.3 reciben el 30 % de su rendimiento íntegro sin el tope de 300.000 euros.

Esta lectura sigue la separación que hace la letra de la ley. No se reutiliza el cap del apartado 2 en el apartado 3 solo porque ambos establezcan un 30 % de reducción.

### Suelos a `$0` en los otros módulos

Se mantiene la regla de ADR 003 §4.1: el signo de las bases y rentas se conserva salvo mandato legal expreso. Los dos suelos indicados son excepciones interpretativas concretas, no una regla general de `Money.max`:

- En `Capital_gains_exemptions_2025`, el suelo de `abatement_amount` bajo el art. 38.2.a) se conserva como interpretación documentada. El precepto no ordena expresamente un mínimo de cero; se considera que una exención no crea una pérdida patrimonial deducible. La interpretación queda pendiente de contraste con DGT o AEAT.
- En `Imputed_income_2025`, el suelo de `image_rights_imputed_income` bajo el art. 92.3 se conserva como interpretación documentada. El exceso de la minoración no se arrastra como renta negativa, porque el art. 92 configura una imputación de renta y no una pérdida. También queda pendiente de contraste con DGT o AEAT.

Estos suelos se mantienen visibles y ligados a sus etiquetas y comentarios. No deben trasladarse a otros importes ni usarse para ocultar conflictos; si una fuente oficial contradice cualquiera de las interpretaciones, se registra la duda y se tramita una nueva decisión.

## Consecuencias

- El cálculo de art. 18.2 conserva sus topes y reglas de frontera; el cálculo de art. 18.3 no recibe el tope de 300.000 euros.
- Los suelos de arts. 38.2.a) y 92.3 permanecen excepciones interpretativas explícitas con estado pendiente de contraste oficial.
- Ningún texto legal fuente ni `catala-metadata` se modifica por esta decisión.
