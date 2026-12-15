# ADR-039: qué significa `distributable_profit` en el art. 218.3 y quién lo consume (y por qué la reserva legal no se resta dos veces)

- **Fecha:** 2026-12-15
- **Estado:** **Propuesto — no aprobado.** Lo redacta un agente revisor a petición de la revisión
  principal de la PR #34 (`PabloPC05/quod`, revisión `6354512279`) y del §3.2 de
  `docs/AUDIT_W4-LSC_2026-12-15.md`, que dejó el ticket `pendiente` precisamente porque la reparación
  «es decisión de ADR, no del Coder». No puede autoaprobarse: el contrato de un `input` congelado lo
  fija el Planner de la Oleada 4C. Mientras no se apruebe, `W4-LSC-06` sigue `pendiente` en
  `docs/COVERAGE.md`.
- **Artículos afectados:** LSC art. 218.3 (y, como productor del dato, art. 273.2 en W4-LSC-03).
- **Módulos:** `src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md` (`Lsc_profit_sharing_remuneration`,
  W4-LSC-06) y `src/lsc/2026/lsc_dividend_distribution.catala_en.md` (`Lsc_dividend_distribution`,
  W4-LSC-03, solo como productor).
- **Fuentes:**
  - LSC (`legalize-es`), `sources/lsc_1_2010/2026/BOE-A-2010-10544.md:2311` — art. 218.3: «En la
    sociedad anónima, la participación solo podrá ser detraída de los beneficios líquidos y después de
    estar cubiertas las atenciones de la reserva legal y de la estatutaria y de haberse reconocido a
    los accionistas un dividendo del cuatro por ciento del valor nominal de las acciones o el tipo más
    alto que los estatutos hayan establecido».
  - `:3131` — art. 273.2: «Una vez cubiertas las atenciones previstas por la ley o los estatutos, sólo
    podrán repartirse dividendos con cargo al beneficio del ejercicio, o a reservas de libre
    disposición, si el valor del patrimonio neto no es o, a consecuencia del reparto, no resulta ser
    inferior al capital social».
  - `docs/wave4_backlog/lsc.json`, W4-LSC-06, `consumes`: «`distributable_profit` — «Beneficios
    repartibles entre los socios» (art. 218.2), que son los que admite el art. 273.2 y publica
    `LscDividendDistributionLimit.distributable_profit` (W4-LSC-03)»; y «`legal_reserve_endowment` —
    Atención de la reserva legal del art. 218.3, que es la dotación del art. 274.1 (W4-LSC-02)».
  - `docs/ADR/020-dudas-planner-lsc.md` §8 («beneficios repartibles» es el máximo distribuible del art.
    273.2) y §9.
  - `docs/ADR/030-arbitraje-lsc.md` §3.4 (precedente de método: un `internal` congelado que ninguna
    salida consume se queda declarado y su aviso de `typecheck` se documenta) y §6.3 (el suelo `$0`
    recae sobre la detracción, no sobre el remanente).
  - `docs/AUDIT_W4-LSC_2026-12-15.md` §3.2 (el defecto, con la tabla del caso 100.000/10.000).

## Contexto y ambigüedad detectada

El fragmento congelado usa dos datos que se solapan:

1. `distributable_profit`, que el Planner define como el máximo distribuible del art. 273.2 publicado
   por W4-LSC-03. Ese importe **ya viene neto de la dotación de la reserva legal**: W4-LSC-03 calcula
   `profit_after_legal_reserve = profit_of_the_year − legal_reserve_endowment`
   (`src/lsc/2026/lsc_dividend_distribution.catala_en.md:197-198`) y publica el máximo distribuible a
   partir de él (`:239-241`).
2. `legal_reserve_endowment`, que el mismo fragmento describe como «la atención de la reserva legal del
   art. 218.3, que es la dotación del art. 274.1».

La rama de sociedad anónima del art. 218.3 resta los dos:

```
profit_available_for_sharing = distributable_profit − legal_reserve_endowment
                               − statutory_reserve_endowment − priority_dividend_amount
```
(`src/lsc/2026/lsc_profit_sharing_remuneration.catala_en.md:256`)

y con eso la reserva legal se resta dos veces: una dentro del máximo distribuible y otra como atención
del art. 218.3. El caso discriminante de la revisión:

| Magnitud | Valor |
| :--- | ---: |
| `profit_of_the_year` | `$100,000.00` |
| `legal_reserve_endowment` (art. 274.1, W4-LSC-02) | `$10,000.00` |
| `distributable_profit` (art. 273.2, W4-LSC-03) | `$90,000.00` |
| base del módulo hoy (resta otra vez la reserva) | `$80,000.00` |
| participación del 10 % según el módulo | `$8,000.00` |
| participación del 10 % sobre los beneficios líquidos ya cubierta la reserva | **`$9,000.00`** |

En la sociedad limitada la misma entrada se usa sin la segunda resta, así que el mismo campo significa
dos cosas distintas según el tipo social: en la limitada es un importe neto de la reserva legal; en la
anónima se trata como si fuera bruto. Eso es lo que hay que fijar aquí.

## Decisión propuesta

### 1. Significado de `distributable_profit`: el máximo distribuible del art. 273.2, ya neto de la reserva legal

`distributable_profit` es el importe que publica `LscDividendDistributionLimit.distributable_profit`
(W4-LSC-03): el máximo que el art. 273.2 permite repartir, calculado **después** de cubrir la dotación
de la reserva legal del art. 274.1 y después de aplicar el beneficio a las pérdidas de ejercicios
anteriores cuando procede, más las reservas de libre disposición, y acotado por la holgura del
patrimonio neto. No es el beneficio del ejercicio antes de atenciones.

### 2. Consumidor: `LscDirectorProfitSharingAmount`, y solo él

El único consumidor es la base de la participación del art. 218.2 y 218.3. En la sociedad limitada se
usa tal cual (art. 218.2: «los beneficios repartibles entre los socios», sin atenciones previas). En la
sociedad anónima se le restan **solo** las atenciones que el máximo distribuible no ha descontado ya:

```
profit_available_for_sharing = distributable_profit − statutory_reserve_endowment
                               − priority_dividend_amount        (sociedad anónima)
```

La reserva estatutaria se resta porque W4-LSC-03 no la recibe ni la descuenta (su interfaz no tiene
ninguna entrada de reserva estatutaria) y el art. 218.3 la nombra expresamente; el dividendo preferente
se resta porque tampoco está en el art. 273.2 y el art. 218.3 exige que se haya reconocido antes de
detraer la participación. La reserva legal **no** se resta: ya está descontada.

### 3. `legal_reserve_endowment` se queda declarado y sin consumo, como en el ADR 030 §3.4

El `input` es parte de la `catala-metadata` congelada y no se retira sin recongelación del Planner. Se
queda declarado, deja de leerse y `clerk typecheck` emitirá por él el aviso «Unused variable … does not
contribute to computing any of scope … outputs», que se documenta como consecuencia prevista de la
congelación y no como defecto de cálculo. La recongelación que lo retire —junto con el `internal
non_contractual_amount` de W4-LSC-05, que arrastra el mismo problema— es del Planner.

### 4. La otra reparación, que no se elige

Alternativa B: redefinir `distributable_profit` como «beneficios líquidos **antes** de la dotación de
la reserva legal». Entonces la resta doble dejaría de serlo, pero W4-LSC-03 no puede alimentar el campo
—publica el máximo distribuible del art. 273.2, que ya es neto— y habría que recongelar los dos
tickets y añadir un productor nuevo. Se descarta por coste de contrato, no por corrección legal: es una
lectura posible del precepto.

### 5. Reserva que este ADR deja anotada para el Planner

Usar el máximo distribuible del art. 273.2 como «beneficios líquidos» del art. 218.3 arrastra al base
las **reservas de libre disposición** que W4-LSC-03 suma, y el art. 218.3 dice «beneficios líquidos»,
no «beneficios líquidos más reservas disponibles». Es una divergencia del texto que el fragmento
congelado ya tenía antes de este ADR y que este ADR **no** resuelve: la reparación estricta exige que
W4-LSC-03 publique además un importe de beneficios líquidos del ejercicio neto de la reserva legal, y
es una recongelación de dos tickets. Se anota como duda material abierta, no se decide aquí.

## Impacto en los tests: por qué la reparación no la puede hacer el Coder

Con el contrato propuesto, 10 de los 13 casos de sociedad anónima del Oracle de W4-LSC-06 cambian de
resultado, porque sus entradas están construidas sobre la resta doble (`distributable_profit` = 100.000
y `legal_reserve_endowment` = 10.000 en el mismo caso):

| Caso del Oracle | Base hoy | Base propuesta | `profit_sharing_amount` hoy → propuesto |
| :--- | ---: | ---: | --- |
| `…_Sa_Preferential_Dividend_3_Percent` (5 %) | 83.000 | 93.000 | 4.150,00 → **4.650,00** |
| `…_Sa_Preferential_Dividend_5_Percent` (5 %) | 82.500 | 92.500 | 4.125,00 → **4.625,00** |
| `…_Sa_Preferential_Dividend_6_Percent` (5 %) | 82.000 | 92.000 | 4.100,00 → **4.600,00** |
| `…_Sa_Available_Exactly_Zero` (5 %) | 0 | 10.000 | 0,00 → **500,00** |
| `…_Sa_Available_Fifty_Cents` (10 %) | 0,50 | 10.000,50 | 0,05 → **1.000,05** |
| `…_Sa_Available_One_Cent_Of_Profit` (10 %) | 0,10 | 10.000,10 | 0,01 → **1.000,01** |
| `…_Sa_Available_Negative_One_Cent` (10 %) | −0,01 | 9.999,99 | 0,00 → **1.000,00** |
| `…_Sa_Reserves_Exceed_Profit` (10 %) | −4.000 | 4.000 | 0,00 → **400,00** |
| `…_Sa_Preferential_Dividend_4_Percent` (5 %) | 83.000 | 93.000 | 4.150,00 → **4.650,00** |
| `…_Sa_No_Statutory_Preferential_Dividend` (5 %) | 83.000 | 93.000 | 4.150,00 → **4.650,00** |

Los tres que no cambian son los que ya tienen `legal_reserve_endowment = $0.00`
(`…_Sa_Negative_Distributable_Profit`, `…_Sa_Preferential_Dividend_Fractional`,
`…_Sa_Zero_Percentage_Applicable`).

Por eso este ADR **no cambia el código ni los tests**: hacerlo desde el lado del Coder dejaría el
Oracle en rojo, y ajustar los casos del Oracle para que pasen es justo lo que el `AGENTS.md` §5.2 y el
`§3.3` del informe de auditoría prohíben. La secuencia correcta, si el Planner aprueba:

1. El Coder aplica la línea del §2 y añade el caso 100.000/10.000 (→ 9.000,00) a su propio fichero.
2. Un Oracle independiente, sin ver el código, re-deriva los diez casos de la tabla desde el BOE y la
   spec congelada.
3. El auditor vuelve a pasar el ticket y, si todo cuadra, se marca `auditado`.

## Consecuencias y pruebas asociadas

- Ninguna interfaz cambia: ni `input`, ni `output`, ni tipo, ni `catala-metadata`. Cuando se apruebe y
  se aplique, el único cambio de código es el de la línea `profit_available_for_sharing` y el único
  cambio de datos son los tests.
- El importe de la participación de la sociedad anónima sube exactamente en `porcentaje × dotación de
  la reserva legal` en todos los casos con reserva legal no nula, que es el importe que la ley permite
  detraer y hoy se pierde.
- Este ADR **no** sostiene ningún `validado_aeat`: no hay contraste contra el Manual Práctico de la AEAT
  ni contra Renta WEB Open para este módulo.

## Aprobación

Pendiente. Aprueba el Planner de la Oleada 4C (o la revisión humana). Mientras no haya aprobación, el
ticket sigue `pendiente` y el código de la rama no cambia.
