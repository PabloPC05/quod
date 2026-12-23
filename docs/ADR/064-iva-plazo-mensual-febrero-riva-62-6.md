# ADR-064: plazo de febrero para la liquidación mensual del IVA — W4-IVA-14

- **Fecha:** 2026-12-23
- **Estado:** Decidido para la interfaz congelada de `W4-IVA-14`.
- **Ámbito:** RIVA arts. 62.6, 71.3 y 71.4; scopes `IvaSettlementPeriod` e
  `IvaSettlementFilingDeadline` de `src/iva/2026/iva_period_settlement.catala_en.md`.
- **Fuentes fijadas:** `sources/liva_37_1992/2026/BOE-A-1992-28925.md`, fuente
  `RIVA_1624_1992` del `sources/MANIFEST.json`, commit
  `4e90a689cede4a4fd9acced448678cc731698503`, SHA-256
  `169fb7ce1ed9a621dd5633f6496075ea297e7830618b97db16355ea5b55b443f`.
- **Contrato congelado:** `docs/wave4_backlog/iva_nucleo.json`,
  `planner_freeze.catala_metadata_sha256` =
  `b7b6bf9a5a3050fa64722ae2d038039cb78c3aac6edeed6dd3b3d0e0547ccdb4`.

## 1. Texto fijado

El tercer párrafo del art. 71.4 RIVA dice:

> «Las declaraciones-liquidaciones correspondientes a las personas y entidades a que se refiere
> el artículo 62.6, párrafo primero, de este Reglamento, deberán presentarse durante los treinta
> primeros días naturales del mes siguiente al correspondiente período de liquidación mensual, o
> hasta el último día del mes de febrero en el caso de la declaración-liquidación correspondiente
> al mes de enero.»

El primer párrafo del art. 62.6 RIVA dice:

> «No obstante lo dispuesto en los apartados anteriores, los libros registro a que se refiere el
> apartado 1 de este artículo, deberán llevarse a través de la Sede electrónica de la Agencia
> Estatal de Administración Tributaria, mediante el suministro electrónico de los registros de
> facturación, por los empresarios o profesionales y otros sujetos pasivos del Impuesto, que
> tengan un periodo de liquidación que coincida con el mes natural de acuerdo con lo dispuesto en
> el artículo 71.3 del presente Reglamento.»

Ambos fragmentos se han copiado literalmente de `BOE-A-1992-28925.md`, art. 71.4 y art. 62.6.
El primer párrafo de 62.6 remite al periodo mensual definido por el art. 71.3; este incluye los
supuestos de gran volumen de operaciones, adquisición de patrimonio, REDEME, grupo de entidades y
depósitos fiscales enumerados en sus números 1.º a 5.º. Por esa remisión, todos los obligados con
liquidación mensual entran en el ámbito operativo de la excepción de enero; la opción voluntaria
del segundo párrafo de 62.6 no es necesaria para determinar ese plazo.

## 2. Decisión

Se conserva `IvaSettlementFilingDeadline` con su metadata congelada: recibe
`settlement_period_class`, `period_end_date` e `is_last_or_only_period_of_the_year`, sin añadir
una entrada para identificar por separado el art. 62.6. Para `MonthlyNatural` con periodo de
enero, el `filing_deadline` es el último día de febrero; el día se obtiene con
`Date.get_day` de `Date.add_round_down` al mes siguiente, por lo que funciona tanto en años
bisiestos como en los demás. Para los otros meses mensuales se mantiene el día 30. El último
periodo anual trimestral conserva el día 30 de enero y los periodos trimestrales ordinarios, el
día 20 del mes siguiente.

El supuesto de alcance queda explícito: en esta interfaz, `MonthlyNatural` representa los
periodos mensuales del art. 71.3, cuyos sujetos quedan comprendidos en el primer párrafo del art.
62.6. No se afirma que la interfaz pueda clasificar otros usos voluntarios del suministro SII ni
se cambia la spec para modelarlos. Esta decisión resuelve la duda registrada por el Coder de
`W4-IVA-14` sin alterar la metadata ni su hash.

## 3. Fundamento de diseño

- ADR 003 §2.2 exige construir el plazo como fecha del calendario y tratar el fin de mes con
  `Date.add_round_down`, sin sumar un número fijo de días.
- ADR 003 §3.d y §4.1 mantienen los importes de la liquidación en `money` cuando son importes
  legales y preservan el signo salvo que la norma ordene acotarlo. Los saldos de este módulo son
  restas de importes ya redondeados; no encadenan productos ni introducen redondeos intermedios.
- El cambio conserva el `catala-metadata` congelado por Planner y aplica el mismo caso de enero
  mensual que ya cubren los tests, incluyendo el 29 de febrero.

## 4. Consecuencias

- La duda «RIVA art. 71.4, párrafo tercero, en relación con RIVA art. 62.6» del informe anterior
  queda cerrada por esta lectura del contrato mensual y no requiere recongelar `W4-IVA-14`.
- No se añade ni se quita ningún campo de interfaz. Los casos de enero mensual siguen fijando el
  último día de febrero; los de febrero y los meses restantes fijan el día 30 del mes siguiente.
- La interpretación y su supuesto de alcance quedan visibles aquí para auditoría; futuras
  interfaces que distingan obligaciones legales de opciones voluntarias deberán definirlas en
  una spec propia antes de codificarse.
