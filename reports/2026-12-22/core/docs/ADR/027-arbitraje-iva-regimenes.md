# ADR-027: Arbitraje de la Oleada 4C de IVA regímenes especiales — las interfaces congeladas que no dejan decir lo que el BOE dice (W4-IVR-02, 03, 05, 08 y 09)

- **Fecha:** 2026-12-13
- **Estado:** Aceptado (el Planner de la Oleada 4C actúa como árbitro; cierra las dudas con `needs_adr` de
  `W4-IVR-03`, `W4-IVR-05` y `W4-IVR-08`, el rechazo del Auditor de `W4-IVR-02` y los tres fallos altos del
  cruce de `W4-IVR-09`)
- **Ámbito:** LIVA 37/1992 arts. 123, 124, 125, 126, 127, 148, 149, 163 decies, 163 undecies, 163 terdecies,
  163 quinquiesdecies y 163 sexiesdecies; RIVA 1624/1992 arts. 38, 43.2, 59.1, 61 octies y 61 nonies. Enmienda
  la congelación de cinco de los nueve tickets de la oleada (`Iva_simplified_settlement`, `Iva_agriculture_scope`,
  `Iva_retail_trader`, `Iva_cash_basis_scope` e `Iva_cash_basis_accrual`), no la de los otros cuatro
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`, commit
    `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes. Todas las citas de
    la LIVA están comprobadas contra `sources/liva_37_1992/2026/BOE-A-1992-28740.md` y se dan por línea (`:NNNN`).
  - RIVA (`legalize-es`) fijado en el mismo `MANIFEST` como `RIVA_1624_1992`: `BOE-A-1992-28925`, commit
    `4e90a689cede4a4fd9acced448678cc731698503`, SHA-256
    `169fb7ce1ed9a621dd5633f6496075ea297e7830618b97db16355ea5b55b443f`, 614.099 bytes. Las citas del RIVA
    están comprobadas contra `sources/liva_37_1992/2026/BOE-A-1992-28925.md` y se dan igualmente por línea.
  - `docs/ADR/003-convenciones-de-modelado.md`: §3 (redondeo único y `money` frente a `decimal`), §4.1 (suelo
    `$0` en toda deducción **en cuota** y en cada sumando por separado, frente a la conservación del signo de
    las bases), §4.2 (lo que no está en `sources/` entra como `input`, y un dato opcional va como `optional`
    con sus dos ramas explícitas) y §4.4 (las precondiciones son del llamador y se documentan).
  - `docs/ADR/015-dudas-planner-iva-regimenes.md`: la congelación de los nueve módulos; §4 (la Orden de índices
    y módulos es dato del llamador), §9 (el devengo diferido del criterio de caja: la fecha construida, los
    cuatro años y el cobro parcial sin prorrateo) y §10 (alcance de los artículos modelados parcialmente).
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2: el precedente transversal ya decidido —un sumando de base
    conserva su signo; el suelo `$0` solo donde el texto lo manda o en «toda deducción en cuota»—.
  - `docs/ADR/025-arbitraje-sociedades-is04-is05.md`: el precedente de método —decidir desde el BOE, leer el
    cierre del Oracle sin abrir el código del Coder cuando el ticket lo prohíbe y recongelar solo los tickets
    afectados, con la huella anterior y la nueva en una tabla—.
  - Los cierres de cada rol en `docs/ticket_reports/<ticket>__<rol>.json` de las ramas
    `wave-2c/W4-IVR-{02,03,05,08,09}/<rol>`, leídos con `git show` sin hacer *checkout*.
  - Para las escaladas de cruce, el árbitro **sí** lee los dos lados (`AGENTS.md` §5.13): las dos ramas de
    `W4-IVR-09`, sus dos ficheros de tests, sus dos cierres y el cruce ciego
    `python3 scripts/cross_check_wave2.py W4-IVR-09 --coder-branch wave-2c/W4-IVR-09/coder --oracle-branch
    wave-2c/W4-IVR-09/oracle --json`.

## Contexto

Cinco escaladas del mismo bloque y una sola raíz, la que ya describió el ADR 025: **contratos congelados que no
dejan decir lo que el texto dice**. Tres de ellas no son discrepancias de cálculo sino imposibilidades de la
interfaz —una enumeración sin variante neutra, una enumeración sin la variante de un hecho que el precepto
exige, un prorrateo sin la magnitud que se prorratea—, y las otras dos son lecturas del devengo diferido del
criterio de caja que el texto resuelve con una frase y que la spec no había fijado.

| Ticket | Módulo | Escalada | ¿Qué la dispara? |
| :--- | :--- | :--- | :--- |
| `W4-IVR-02` | `Iva_simplified_settlement` | Auditor rechaza, `needs_adr` (alta) | El prorrateo de la letra c) del art. 123.uno.A) se aplica al importe íntegro de las operaciones corrientes y no a las adquisiciones comunes que el precepto enumera |
| `W4-IVR-03` | `Iva_agriculture_scope` | Oracle, `needs_adr` (alta) | `IvaAgricultureNonEligibleActivity` no tiene constructor neutro: `activity_included_in_the_regime` no puede valer verdadero nunca |
| `W4-IVR-05` | `Iva_retail_trader` | Oracle, `needs_adr` (alta) | `IvaRetailTraderExclusionCause` no tiene variante para la falta de habitualidad del art. 149.uno.1.º, párrafo primero |
| `W4-IVR-08` | `Iva_cash_basis_scope` | Oracle, `needs_adr` (alta) | Dos lecturas de `exclusion_causes` cuando el sujeto renuncia |
| `W4-IVR-09` | `Iva_cash_basis_accrual` | Cruce ciego: 12 fallidos de 30 en los tres backends | El importe de la rama diferida del art. 163 terdecies.uno y el de la deducción sin pago |

**Método.** En las cuatro escaladas que no son de cruce el árbitro ha leído el cierre del rol que escala y el
texto fijado, y ha decidido desde el texto; en `W4-IVR-09` ha leído además los dos lados y ha recalculado a mano
los treinta escenarios del Oracle. La regla transversal del ADR 023 §2 y de la chuleta de
`scripts/orchestrate_wave2.py` —«suelo `$0` en toda deducción **en cuota** y en **cada sumando** por separado;
un gasto, una base o un sumando de la base negativos conservan su signo»— se aplica aquí de forma explícita en
§4.2 y no contradice el ADR 003 §4.1, que dice exactamente eso: la acotación alcanza a la deducción y no a la
base, de modo que no hay ninguna contradicción que resolver, sino una lectura que se confirma.

## Parte 1 — W4-IVR-03: la enumeración del art. 126.dos necesita decir «ninguna de las cuatro»

### 1.1. La duda

El cierre del Oracle de `W4-IVR-03` —y, en paralelo y por su cuenta, el del Coder— señala que
`IvaAgricultureNonEligibleActivity` tiene exactamente cuatro variantes y que las cuatro son las actividades a
las que el art. 126.dos declara inaplicable el régimen. El `scope` `IvaAgricultureObjectiveScope` recibe
`activity_class` como entrada **obligatoria** de ese tipo, así que toda invocación tiene que declarar que la
actividad es una de las cuatro, y `activity_included_in_the_regime` no puede valer `true` en ningún escenario:
el caso ordinario del art. 125 —una explotación que obtiene directamente productos naturales de sus cultivos,
explotaciones o capturas para transmitirlos a terceros— no es expresable. El cierre pide una variante neutra o
un booleano aparte «para poder probar el ámbito objetivo del art. 125», y `collect_reports.py --strict` lo
marca como único error del cierre.

El texto fijado, literalmente:

> «El régimen especial de la agricultura, ganadería y pesca será aplicable a las explotaciones agrícolas,
> forestales, ganaderas o pesqueras que obtengan directamente productos naturales, vegetales o animales de sus
> cultivos, explotaciones o capturas para su transmisión a terceros, así como a los servicios accesorios a
> dichas explotaciones a que se refiere el artículo 127 de esta Ley.» (`:5015`)

> «Dos. No será aplicable el régimen especial de la agricultura, ganadería y pesca a las siguientes
> actividades: 1.º Las explotaciones cinegéticas de carácter deportivo o recreativo. 2.º La pesca marítima.
> 3.º La ganadería independiente. […] 4.º La prestación de servicios distintos de los previstos en el artículo
> 127 de esta Ley.» (`:5033`, `:5035`, `:5037`, `:5039`, `:5043`)

### 1.2. Decisión

`activity_class` pasa a ser **`input activity_class content optional of IvaAgricultureNonEligibleActivity`**:

| `activity_class` | Significado | `activity_included_in_the_regime` |
| :--- | :--- | :--- |
| `Absent` | La actividad no es ninguna de las cuatro del art. 126.dos; el ámbito es el del art. 125 | `obtains_natural_products_directly_from_crops_exploitations_or_catches` |
| `Present content RecreationalHuntingExploitation` | art. 126.dos.1.º | `false` |
| `Present content MaritimeFishing` | art. 126.dos.2.º | `false` |
| `Present content IndependentLivestockFarming` | art. 126.dos.3.º | `false` |
| `Present content ServicesOtherThanAccessoryServices` | art. 126.dos.4.º | `false` |

Y la cuarta variante vale **`false`** y no el resultado del test del art. 127: el nombre de la variante es el
supuesto de hecho de la exclusión —«servicios **distintos** de los previstos en el artículo 127»—, de modo que
declararla equivale a afirmar que los servicios no son los del art. 127; el test de las tres condiciones del
apartado uno y del 20 por ciento del apartado dos se publica aparte, en `accessory_services_included`, y no
decide la inclusión de la actividad.

**Fundamento.** (i) El art. 126.dos aplica a las cuatro actividades **una sola fórmula** —«no será aplicable el
régimen especial … a las siguientes actividades»— sin excepción para la cuarta (`:5033`), de modo que lo
excluido en los cuatro casos es la actividad nombrada y el resultado es el mismo `false`. (ii) El caso que la
interfaz no podía describir no es un supuesto marginal: es el supuesto **principal**, el del art. 125, y sin él
el `scope` no puede afirmar nunca que una explotación está dentro del régimen, que es justo lo que el ticket
existe para decidir. (iii) `optional` es la forma que el propio Planner congeló en esta misma oleada para el
mismo problema —una enumeración de exclusiones donde «ninguna» es un valor legítimo—: `operation_exclusion
content optional of IvaCashBasisOperationExclusion` en `W4-IVR-08`. Se usa el precedente en lugar de inventar un
término nuevo en el glosario, que `AGENTS.md` §1.4 exige mantener cerrado. (iv) La cuarta variante no puede
además depender del art. 127 sin contradecir su nombre: si los servicios son los del art. 127 no son «distintos
de los previstos» en él y el llamador declara `Absent`; el test del art. 127 se lee en su propia salida
(`accessory_services_included`, `:5049-5051`).

**Quién tenía razón.** Los dos: el Oracle lo escala con `needs_adr` y el Coder llega a la misma conclusión por
su cuenta y propone la misma solución («un miembro neutro (o un `optional`)»). La duda no es de cálculo, es de
interfaz, y ninguno de los dos podía cerrarla.

### 1.3. Indicaciones al Coder

1. La `catala-metadata` nueva del ticket sustituye a la anterior: `activity_class` es `optional of
   IvaAgricultureNonEligibleActivity`.
2. `activity_included_in_the_regime` pasa a ser
   `obtains_natural_products_directly_from_crops_exploitations_or_catches and (match activity_class with
   pattern -- Absent: true -- RecreationalHuntingExploitation: false -- MaritimeFishing: false --
   IndependentLivestockFarming: false -- ServicesOtherThanAccessoryServices: false)`.
3. `accessory_services_included` no cambia: sigue siendo la conjunción de las tres condiciones del art. 127.uno
   y la negación del exceso del 20 por ciento del art. 127.dos, comparado en `decimal`.
4. Revisa los casos de tu propio fichero que hoy declaran una clase para representar una explotación ordinaria:
   pasan a `definition result.activity_class equals Absent`. `Present content <variante>` sigue siendo válido
   para las cuatro clases.
5. No añadas ninguna salida: el ámbito del art. 125 se lee en `activity_included_in_the_regime`.

### 1.4. Indicaciones al Oracle

1. La spec del ticket pasa a declarar `activity_class` como `optional of IvaAgricultureNonEligibleActivity`:
   `Absent` significa «ninguna de las cuatro actividades del art. 126.dos».
2. Falta el caso que el cierre pedía: una explotación del art. 125 con `activity_class = Absent` y
   `obtains_natural_products_directly_from_crops_exploitations_or_catches = true` espera
   `activity_included_in_the_regime = true`. Es el escenario que hoy no se puede escribir y el que el ADR
   desbloquea; sin él el ámbito objetivo del art. 125 queda sin cobertura.
3. La misma explotación con `Absent` y `obtains… = false` espera `false` (art. 125: «que obtengan directamente
   productos naturales … para su transmisión a terceros»).
4. En los cuatro casos del art. 126.dos el valor esperado no cambia: `activity_included_in_the_regime = false`,
   y `products_excluded_from_the_regime` y `accessory_services_included` se calculan con independencia de la
   clase. **Pero los casos que hoy declaran una clase solo porque la entrada era obligatoria** —todos los del
   art. 126.uno y los del art. 127, que hablan de los productos y de los servicios accesorios de una explotación
   y no de las cuatro actividades excluidas— pasan a `Absent`, y con ellos
   `activity_included_in_the_regime` pasa a valer lo que valga
   `obtains_natural_products_directly_from_crops_exploitations_or_catches`. Es un cambio de valor esperado y es
   correcto: hoy afirman `false` porque la interfaz no les dejaba afirmar otra cosa, y con `Absent` afirman lo
   que el art. 125 manda.
5. El caso de la cuarta variante puede llevar ahora las tres condiciones del art. 127.uno en `true` sin
   incoherencia: lo que decide es la clase, y los servicios accesorios se leen en su propia salida.

### 1.5. Indicaciones al Auditor

1. Verifica que la cuarta variante devuelve `false` y no el test del art. 127 (el nombre del constructor es el
   hecho del art. 126.dos.4.º, `:5043`).
2. Verifica que la frontera del 20 por ciento del art. 127.dos sigue comparándose en `decimal` y que el 20 por
   ciento exacto no excluye («excediera», `:5051`).

## Parte 2 — W4-IVR-05: la falta de habitualidad y la tercera condición del art. 148.uno

### 2.1. La duda

El cierre del Oracle (y el del Coder, de nuevo por separado) señala que el art. 149.uno.1.º, párrafo primero,
impone dos cosas en una sola frase —**entregar con habitualidad** y **no haber sometido los bienes a
transformación**— y que la enumeración congelada solo tiene variante para la segunda
(`ProductsTransformedByTheTaxpayer`). La verificación ciega dejó en rojo exactamente esa aserción —la que
afirmaba `exclusion_causes = [ActivityNotListedByTheMinisterialOrder]` con `habitually_delivers…` falso— y el
Oracle retiró la aserción en vez de sustituirla por otra variante, «porque esa asignación era una propuesta de
contrato y no una deducción del texto». El resultado legal —`retail_trader = false`— no estaba en duda: lo que
no se podía escribir era la causa.

> «Uno. A los efectos de esta Ley, se considerarán comerciantes minoristas los sujetos pasivos en quienes
> concurran los siguientes requisitos: 1.º **Realizar con habitualidad entregas de bienes muebles o
> semovientes** sin haberlos sometido a proceso alguno de fabricación, elaboración o manufactura, por sí
> mismos o por medio de terceros.» (`:5499`, `:5501`)

Y, al mismo tiempo, la quinta variante de la enumeración —`ActivityNotListedByTheMinisterialOrder`— es
inalcanzable: el contrato no recibe el dato que la activaría. El precepto que la sostiene es la tercera
condición del art. 148.uno:

> «Uno. El régimen especial del recargo de equivalencia se aplicará a los comerciantes minoristas que sean
> personas físicas o entidades en régimen de atribución de rentas en el Impuesto sobre la Renta de las Personas
> Físicas, **que desarrollen su actividad en los sectores económicos y cumplan los requisitos que se determinen
> reglamentariamente**.» (`:5489`)

> «1. El régimen especial del recargo de equivalencia se aplicará a los comerciantes minoristas que sean
> personas físicas o entidades en régimen de atribución de rentas en el Impuesto sobre la Renta de las Personas
> Físicas y comercialicen al por menor artículos o productos de cualquier naturaleza no exceptuados en el
> apartado 2 de este artículo.» (`RIVA 59.1`, `:2276`)

### 2.2. Decisión

1. **Se añade la variante del hecho al final de `IvaRetailTraderExclusionCause`**:
   `-- GoodsNotDeliveredHabitually`, por el art. 149.uno.1.º, párrafo primero (`:5501`). El requisito de la
   habitualidad es la primera mitad de la primera frase del precepto y su falta es, por tanto, una causa de no
   ser comerciante minorista, exactamente como la transformación lo es de la segunda mitad.
2. **Se añade la entrada que hace alcanzable la quinta variante**:
   `input activity_is_in_a_sector_determined_by_regulation content boolean`, por el art. 148.uno (`:5489`). Los
   sectores «que se determinen reglamentariamente» no están en `sources/` —la Orden no se fija—, así que entran
   como dato del llamador (ADR 003 §4.2) igual que el límite de volumen del art. 124.dos.3.º en `W4-IVR-03`, y
   `retail_trader` incorpora el requisito: sin él el módulo declararía comerciante minorista a quien desarrolla
   su actividad en un sector no cubierto, que es un error de derecho y no un hueco de explicación.
3. **`exclusion_causes` publica las causas en el orden de la enumeración congelada**, que es el orden que el
   fichero del Oracle ya asevera; la variante nueva va la última para no mover ninguna expectativa existente, y
   eso fija de una vez la posición relativa de `ActivityNotListedByTheMinisterialOrder`.
4. **`retail_trader`** es la conjunción de: `is_individual_or_income_attribution_entity`,
   `all_members_are_individuals` (RIVA 59.1, párrafo segundo), `habitually_delivers_movable_or_livestock_goods`,
   `activity_is_in_a_sector_determined_by_regulation`, `not goods_have_been_manufactured_elaborated_or_transformed`
   y `eighty_percent_requirement_met`.

**Fundamento.** (i) El art. 149.uno abre con «los sujetos pasivos en quienes concurran los siguientes
requisitos» (`:5499`): los dos números del apartado son requisitos y la falta de cualquiera de ellos deja al
sujeto fuera del concepto, de modo que la lista de causas que los explica tiene que poder nombrar los dos. Hoy
nombra el segundo y no el primero, y el resultado es un `retail_trader = false` sin causa declarada: el llamador
que lea `exclusion_causes` no puede saber por qué. (ii) `ActivityNotListedByTheMinisterialOrder` está en la
enumeración desde la congelación y su precepto —los «sectores económicos … que se determinen
reglamentariamente» del art. 148.uno— es una condición del mismo ámbito subjetivo que las otras cuatro; una
variante inalcanzable es una promesa incumplida del contrato, y la forma de cumplirla con lo que hay es recibir
el hecho como booleano. (iii) El ADR 003 §4.2 ya fija que lo que la norma remite a un acto administrativo entra
como `input` y que el contrato se escribe al lado del campo: la Orden de sectores es exactamente ese caso.

**Quién tenía razón.** El Oracle, en las dos mitades de la duda: la falta de habitualidad es una causa que la
interfaz no podía nombrar, y la quinta variante era inalcanzable. El Coder tenía razón en el resultado —su
`retail_trader` ya incluye `habitually_delivers_movable_or_livestock_goods`— pero no en la conclusión de que la
lista no debía nombrarlo.

### 2.3. Indicaciones al Coder

1. La `catala-metadata` nueva añade `-- GoodsNotDeliveredHabitually` al final de
   `IvaRetailTraderExclusionCause` y `input activity_is_in_a_sector_determined_by_regulation content boolean` al
   `scope`.
2. `exclusion_causes` añade, en el orden de la enumeración:
   `(if not (habitually_delivers_movable_or_livestock_goods) then [GoodsNotDeliveredHabitually] else [])` y
   `(if not (activity_is_in_a_sector_determined_by_regulation) then [ActivityNotListedByTheMinisterialOrder]
   else [])`.
3. `retail_trader` añade el término del sector. Los seis términos de la conjunción se escriben como conjunción,
   sin condiciones negativas en la regla general (AGENTS.md §1.2) y sin tocar `eighty_percent_requirement_met`,
   que conserva sus dos excepciones encadenadas del párrafo segundo del art. 149.uno.2.º.
4. Tu fichero de tests: todos los casos del `scope` necesitan `definition result.activity_is_in_a_sector_determined_by_regulation`
   (los de exclusión por sector en `false`, el resto en `true`), y añade el caso de la falta de habitualidad con
   la causa nueva.
5. Ronda de frontera: el 80 por ciento exacto sigue sin excluir («hubiese excedido», `:5505`) y se compara en
   `decimal`.

### 2.4. Indicaciones al Oracle

1. La spec pasa a tener seis variantes de `IvaRetailTraderExclusionCause`, la última
   `GoodsNotDeliveredHabitually` (art. 149.uno.1.º, párrafo primero: «Realizar con habitualidad entregas de
   bienes muebles o semovientes»), y la entrada `activity_is_in_a_sector_determined_by_regulation` (art. 148.uno:
   los «sectores económicos … que se determinen reglamentariamente»).
2. Repón la aserción retirada: con `habitually_delivers_movable_or_livestock_goods = false` la lista esperada es
   `[GoodsNotDeliveredHabitually]` y `retail_trader = false`.
3. Añade el caso de la quinta variante, que hasta hoy no era escribible: con
   `activity_is_in_a_sector_determined_by_regulation = false` y todo lo demás cumplido, la lista esperada es
   `[ActivityNotListedByTheMinisterialOrder]` y `retail_trader = false`.
4. El orden de la lista es el de la enumeración congelada, de modo que en las combinaciones que ya aseveras
   —`ProductsTransformedByTheTaxpayer` antes de `SalesToFinalConsumersBelowEightyPercent`, y
   `MerchantCompany`, `ProductsTransformedByTheTaxpayer`, `SalesToFinalConsumersBelowEightyPercent`— nada
   cambia, y la posición de `ActivityNotListedByTheMinisterialOrder` (quinta) y la de `GoodsNotDeliveredHabitually`
   (sexta) quedan fijadas.
5. Todos los casos del `scope` tienen que definir la entrada nueva. Los que hoy esperan `retail_trader = true`
   la definen en `true` (el supuesto del art. 148.uno se cumple); es un cambio de forma, no de valor esperado.

### 2.5. Indicaciones al Auditor

1. Comprueba que `retail_trader` incorpora el requisito del sector y que la quinta variante es alcanzable.
2. Comprueba que el orden de `exclusion_causes` es el de la enumeración y que no hay causas duplicadas ni
   condiciones negativas que silencien un conflicto.

## Parte 3 — W4-IVR-08: la renuncia se publica en `exclusion_causes` como falta de opción

### 3.1. La duda

Cuando el sujeto renuncia al régimen, `applicable` vale `false` en las dos lecturas; lo que no está fijado es
`exclusion_causes`: la lista vacía —la renuncia no es una circunstancia del art. 163 decies, que es el artículo
que desarrolla el RIVA 61 nonies— o la lista con `NoOptionForTheRegime`.

> «El régimen especial del criterio de caja podrá aplicarse por los sujetos pasivos **que cumplan los requisitos
> establecidos en el artículo anterior y opten por su aplicación** en los términos que se establezcan
> reglamentariamente. **La opción se entenderá prorrogada salvo renuncia**, que se efectuará en las condiciones
> que reglamentariamente se establezcan. Esta renuncia tendrá una validez mínima de 3 años.» (`:5831`)

### 3.2. Decisión

**La renuncia añade `NoOptionForTheRegime` a `exclusion_causes`.** La variante nombra el género que el precepto
exige —«no hay opción vigente para el régimen»—, y la renuncia es precisamente el acto que impide que la opción
se entienda prorrogada.

**Fundamento.** (i) El art. 163 undecies hace de la opción un **requisito** («que cumplan los requisitos …
**y opten** por su aplicación») y de la prórroga una presunción que la renuncia destruye: con renuncia no hay
opción, y sin opción no hay régimen. (ii) La lectura de la lista vacía deja el par de salidas del `scope` en
contradicción: `applicable = false` con `exclusion_causes = []` afirma a la vez que nada impide aplicar el
régimen y que no se aplica. La lista existe para explicar el `false`, y una causa que produce `false` tiene que
estar en ella. (iii) La variante se llama `NoOptionForTheRegime` y no `ExcludedByRegulation`, y esa elección de
nombre —que es del Planner y está congelada— describe el estado que la renuncia produce. (iv) Que el RIVA
separe la renuncia (art. 61 octies, `:2550`) de la exclusión (art. 61 nonies, `:2558`) no obliga a que la
enumeración del modelo las separe: el contrato tiene una sola variante para el género «sin opción», y las dos
instituciones —no haber optado nunca y haber renunciado— comparten el mismo efecto sobre `applicable`. Quien
necesita distinguirlas es el llamador, que tiene las dos entradas `opted_for_the_regime` y
`renounced_the_regime` y no el consumidor de la lista.

**Segunda duda del cierre (media, sin `needs_adr`).** El caso que combina `activity_not_started_before_the_current_year`
con un volumen de `$2.000.000,01` espera `applicable = true` y la lista vacía. La decisión es que **está bien**:
el art. 163 decies.tres dispone que «Cuando el sujeto pasivo no hubiera iniciado la realización de actividades
empresariales o profesionales en el año natural anterior, podrá aplicar este régimen especial en el año natural
en curso» (`:5823`), y el apartado uno mide el volumen «durante el año natural anterior» (`:5817`), que en ese
supuesto no existe; el apartado tres se lee, por tanto, como la regla que suspende la comparación, y no como un
requisito añadido. La combinación de entradas es de dominio: un llamador puede entregar el volumen de un año en
el que el sujeto no tenía actividad —por ejemplo, un alta a mitad de año— y el módulo tiene que responder por el
apartado tres. El Coder y el Oracle coinciden ya en el valor; lo que faltaba era la precedencia escrita, y queda
en las `notes` del ticket.

**Quién tenía razón.** El Coder, que ya devuelve la lista con `NoOptionForTheRegime`; el Oracle tenía razón en
escalar la duda —la spec no lo fijaba y su §4.3/§4.4 se quedaron a medias a propósito— y puede ahora aseverar la
lista completa.

### 3.3. Indicaciones al Coder

1. La `catala-metadata` nueva aclara en el comentario de la enumeración que `NoOptionForTheRegime` recoge las dos
   formas de no tener opción vigente (no haber optado y haber renunciado) y que la renuncia no es una causa de
   exclusión del art. 163 decies sino del art. 163 undecies.
2. `exclusion_causes` mantiene la tercera rama tal como está:
   `(if not (opted_for_the_regime) or renounced_the_regime then [NoOptionForTheRegime] else [])`.
3. No cambies `applicable` ni el encadenado de `label`/`exception`: la renuncia es `exception` de la regla
   general de la opción y las causas del art. 163 decies son `exception` de la renuncia.
4. Documenta en el comentario de la entrada que la combinación `activity_not_started_before_the_current_year` con
   volumen es de dominio y que el apartado tres del art. 163 decies suspende la comparación del apartado uno.
5. La entrada `activity_started_in_the_prior_year` sigue sin efecto observable: la elevación al año la hace el
   llamador (ADR 015 §3) y el aviso «Unused variable» de `clerk typecheck` no es error.

### 3.4. Indicaciones al Oracle

1. La spec fija ahora que `exclusion_causes` publica `[NoOptionForTheRegime]` cuando el sujeto ha renunciado,
   también cuando había optado: art. 163 undecies, «La opción se entenderá prorrogada salvo renuncia».
2. Puedes cerrar §4.3 y §4.4 del fichero: la lista esperada en los escenarios de renuncia es exactamente
   `[NoOptionForTheRegime]` y `applicable = false`.
3. El escenario de renuncia con el volumen por encima de los dos millones espera las dos causas, en el orden de
   la enumeración congelada: `[PriorYearOperationsVolumeExceeded, NoOptionForTheRegime]`.
4. El escenario del art. 163 decies.tres (`activity_not_started_before_the_current_year` con volumen arbitrario)
   sigue esperando la lista vacía y `applicable = true`: el apartado tres suspende la comparación del apartado
   uno, y la combinación es de dominio.
5. La frontera del art. 163 decies.uno es estricta sobre `$2,000,000.00` («no haya superado», `:5817`): el
   importe exacto no excluye.

### 3.5. Indicaciones al Auditor

1. Comprueba que la renuncia y las causas del art. 163 decies están encadenadas con `label`/`exception` y que
   ninguna de las dos se silencia con una condición negativa.
2. Comprueba que `applicable = false` nunca se publica con la lista vacía.

## Parte 4 — W4-IVR-02: el prorrateo de la letra c) alcanza a las adquisiciones comunes, y el suelo de la letra C)

### 4.1. La duda del Auditor (severidad `alta`, `needs_adr`)

El Auditor rechaza la entrega con un hallazgo de texto literal: la letra c) del art. 123.uno.A) prorratea **las
adquisiciones o importaciones de bienes y servicios para su utilización en común en varias actividades**, y el
módulo multiplica por la fracción el importe **íntegro** de las operaciones corrientes. Con
`input_vat_on_current_operations` de `$1,000.00` —`$200.00` de adquisiciones comunes utilizadas al 50 por ciento
y `$800.00` no comunes— y la fracción en `0.5`, el módulo deduce `$500.00` donde el texto manda
`800,00 + 200,00 × 0,5 = $900.00`: cuatrocientos euros de menos en la deducción y cuatrocientos de más en la
cuota. Y señala la contradicción interna: la nota congelada de `consumes` de ese mismo campo dice «con las
exclusiones de la letra a) y el prorrateo de la letra c) ya aplicados», de modo que un llamador que la siga
entrega el importe ya depurado y el módulo lo vuelve a prorratear y a restar los viajes.

> «Del importe de las cuotas devengadas indicado en el párrafo anterior, podrá deducirse el importe de las
> cuotas soportadas o satisfechas por operaciones corrientes relativas a bienes o servicios afectados a la
> actividad por la que el empresario o profesional esté acogido a este régimen especial […]. No obstante, la
> deducción de las mismas se ajustará a las siguientes reglas: […] **c) Cuando se realicen adquisiciones o
> importaciones de bienes y servicios para su utilización en común en varias actividades por las que el
> empresario o profesional esté acogido a este régimen especial, la cuota a deducir en cada una de ellas será la
> que resulte del prorrateo en función de su utilización efectiva.** Si no fuese posible aplicar dicho
> procedimiento, se imputarán por partes iguales a cada una de las actividades.» (`:4925`, `:4931`)

> «a) No serán deducibles las cuotas soportadas por los servicios de desplazamiento o viajes, hostelería y
> restauración en el supuesto de empresarios o profesionales que desarrollen su actividad en local
> determinado.» (`:4927`)

> «C) Del resultado de las dos letras anteriores se deducirá el importe de las cuotas soportadas o satisfechas
> por la adquisición o importación de activos fijos […].» (`:4945`)

### 4.2. Decisión

1. **Se añade a `IvaSimplifiedAnnualSettlement` la entrada que el precepto prorratea**:
   `input input_vat_on_common_acquisitions content money`, las cuotas soportadas por las adquisiciones o
   importaciones de bienes y servicios utilizadas **en común** en varias actividades por las que el sujeto está
   acogido al régimen (`:4931`).
2. **Las dos entradas son disjuntas.** `input_vat_on_current_operations` son las cuotas soportadas por las
   operaciones corrientes afectadas a **esta** actividad y no utilizadas en común; `input_vat_on_common_acquisitions`
   son las comunes, y el llamador reparte. El prorrateo se aplica **solo** al segundo sumando:
   `deductible_input_vat_on_current_operations = max($0, current − travel si local determinado) + max($0, common ×
   fracción) + max($0, compensaciones agrícolas) + difícil justificación`, con el total acotado en `$0`.
   La fracción se acota en `[0, 1]` (ADR 003 §3.e.2) y el prorrateo es un solo producto `money × decimal`, con un
   único redondeo (ADR 003 §3.d).
3. **La letra a) alcanza a las dos bolsas**, porque el precepto no distingue («No serán deducibles las cuotas
   soportadas por los servicios de desplazamiento o viajes, hostelería y restauración …», `:4927`), y el
   llamador no incluye en `input_vat_on_common_acquisitions` cuotas de esos servicios: el contrato lo escribe al
   lado del campo.
4. **La nota de `consumes` del campo se corrige**: `input_vat_on_current_operations` llega **sin** el prorrateo
   de la letra c) —ese lo calcula el módulo sobre `input_vat_on_common_acquisitions`— y el llamador ya ha
   aplicado la exclusión de la letra a) al importe que entrega en cada una de las dos bolsas.
5. **El suelo de `$0` va en cada sumando de la deducción, también en el de la letra C)** (segundo hallazgo del
   Auditor, severidad `alta`): `input_vat_on_fixed_assets` negativo no puede devolver una deducción negativa ni
   *aumentar* la cuota a ingresar, porque la letra C) es una deducción **en cuota** y la regla transversal es
   «suelo `$0` en toda deducción en cuota y en cada sumando por separado» (ADR 003 §4.1 y ADR 023 §2).

**Fundamento.** (i) La letra c) no dice «las cuotas soportadas por operaciones corrientes se prorratearán»:
dice que cuando se realicen adquisiciones **para su utilización en común** «la cuota a deducir en cada una de
ellas será la que resulte del prorrateo en función de su utilización efectiva» (`:4931`). El objeto del
prorrateo es la adquisición común y el sujeto del cálculo es la actividad: las cuotas de las adquisiciones
afectadas solo a esta actividad no se prorratean porque no hay nada que repartir. (ii) La interfaz congelada
tenía la fracción pero no la magnitud a la que se aplica, y una fracción sin base se aplica, por omisión, a todo
lo que hay: eso es lo que produce el error, y la corrección no es interpretar la letra c) de otra manera, es
darle su base. (iii) La nota de `consumes` que decía «prorrateo ya aplicado» era incompatible con la existencia
misma de `effective_use_share_of_common_acquisitions`: o el módulo prorratea y necesita la base, o el llamador
prorratea y la fracción sobra. Se elige lo primero porque el precepto describe un cálculo, y el ADR 003 §4.2
manda modelar el cálculo y recibir solo lo que no está en `sources/` —la Orden—, no el resultado de las reglas
de la Ley. (iv) Sobre el segundo hallazgo: el ADR 003 §4.1 acota en `$0` «toda deducción en cuota» y añade «en
cada sumando por separado»; la letra C) es literalmente «se deducirá» (`:4945`), igual que la letra A). La
preservación del signo del ADR 023 §2 se refiere a los sumandos de una **base**, y aquí no hay base: hay una
deducción. No hay contradicción entre los dos precedentes, y la chuleta de `scripts/orchestrate_wave2.py` los
enuncia juntos en ese mismo sentido.

**Quién tenía razón.** El Auditor, en los dos hallazgos. El primero no es un error de redondeo sino de contrato,
y por eso la corrección toca la interfaz congelada; el segundo es mecánico y no introduce criterio jurídico
nuevo.

### 4.3. Indicaciones al Coder

1. La `catala-metadata` nueva añade `input input_vat_on_common_acquisitions content money` al
   `scope IvaSimplifiedAnnualSettlement` y deja escrito en el comentario del `scope` que las dos bolsas son
   disjuntas y que la letra a) alcanza a las dos.
2. `deductible_input_vat_on_current_operations` (y su rama con `exception` para el local determinado) pasa a:
   `Money.max of $0, (current − travel) + Money.max of $0, (common * fracción) + Money.max of $0,
   compensaciones + hard_to_justify` —cada sumando con su propio `Money.max`, y el total con el suyo—. El
   `decimal` de la fracción se acota en `[0, 1]` antes de multiplicar.
3. `settlement_result_before_the_minimum` y `deductible_input_vat` acotan el sumando de la letra C) en `$0`:
   `Money.max of $0, input_vat_on_fixed_assets`. El resultado de la liquidación sigue **sin** acotar (puede ser
   negativo y el signo es información), porque la acotación es de la deducción y no del resultado.
4. Revisa los esperados de tu fichero que hoy fijan el prorrateo sobre el importe íntegro. El escenario de la
   adquisición común al 50 por ciento se reescribe con las dos bolsas —`current = $800.00`,
   `common = $200.00`, fracción `0.5`— y espera `$900.00` de deducción; y añade el caso de la letra C) con
   `input_vat_on_fixed_assets` negativo, que espera `$0.00` de deducción y `$0.00` de cuota a ingresar.
5. No toques el resto de la cascada: el orden A → B → C y el suelo del importe mínimo siguen como están.

### 4.4. Indicaciones al Oracle

1. La spec pasa a tener dos entradas para las cuotas corrientes: `input_vat_on_current_operations` (las afectadas
   solo a esta actividad) e `input_vat_on_common_acquisitions` (las utilizadas en común en varias actividades del
   régimen), más `effective_use_share_of_common_acquisitions` como fracción de utilización efectiva.
2. Todos tus casos del `scope` tienen que definir la entrada nueva; los que no tienen adquisiciones comunes la
   definen en `$0.00` y sus cifras esperadas no cambian, sea cual sea la fracción.
3. Falta un caso que el texto resuelve y hoy no está: `current = $800.00`, `common = $200.00`, fracción `0.5`,
   sin viajes, sin compensaciones y con la cuota por módulos en `$0.00`. La deducción por operaciones corrientes
   es `800,00 + 200,00 × 0,5 = $900.00` (art. 123.uno.A) c), `:4931`) y la cuota a ingresar es `$0.00` por el
   suelo del importe mínimo.
4. Caso del prorrateo en el límite: con `common = $200.00` y fracción `1.0` la deducción es `$1,000.00`; con
   fracción `0.0`, `$800.00`. La fracción no alcanza nunca a `current`.
5. La letra a) excluye los viajes de las dos bolsas cuando la actividad se desarrolla en local determinado
   (`:4927`), y el llamador no incluye esas cuotas en la bolsa común: no hay dos campos de viajes.
6. El suelo de `$0` va en cada sumando de la deducción, también en el de la letra C): con
   `input_vat_on_fixed_assets = -$400.00` y todo lo demás en `$0.00`, `deductible_input_vat = $0.00` y
   `amount_to_be_paid = $0.00` (art. 123.uno.C), `:4945`; ADR 003 §4.1).

### 4.5. Indicaciones al Auditor

1. El hallazgo del prorrateo se cierra con la entrada nueva: comprueba que la fracción multiplica **solo**
   `input_vat_on_common_acquisitions` y que el comentario del `scope` declara las bolsas disjuntas.
2. Comprueba el suelo de cada sumando, incluido el de la letra C), con una entrada negativa de activos fijos.
3. Comprueba que la nota de `consumes` de `input_vat_on_current_operations` ya no promete un prorrateo aplicado.

## Parte 5 — W4-IVR-09: el importe de la rama diferida del criterio de caja

### 5.0. Cómo se arbitró

`AGENTS.md` §5.13 permite al árbitro leer los dos lados, que es justo lo que ninguno de los dos roles puede
hacer. Se han hecho cuatro cosas: (i) leer los dos ficheros de tests y los dos cierres; (ii) recalcular a mano
los treinta escenarios del Oracle desde el texto fijado; (iii) correr el cruce ciego de las dos ramas; y (iv)
separar el recuento real del cruce del artefacto de los backends compilados, que abortan el fichero en la
primera aserción fallida y cuentan como fallidos los escenarios que quedan detrás.

### 5.1. Sin cobro, el devengo del 31 de diciembre es por el precio pendiente íntegro

> «Uno. En las operaciones a las que sea de aplicación este régimen especial, el Impuesto se devengará en el
> momento del cobro total o parcial del precio **por los importes efectivamente percibidos** o si este no se ha
> producido, el devengo se producirá el 31 de diciembre del año inmediato posterior a aquel en que se haya
> realizado la operación.» (`:5859`)

**Decisión.** La rama del cobro devenga por el importe percibido; la rama del **no cobro** devenga en el 31 de
diciembre del año inmediato posterior **por el precio pendiente**: `$1,000.00 × 21 % = $210.00`, no `$0.00`.

```
vat_accrual_date      = match collection_date with
                        -- Absent: 31 de diciembre del año siguiente al de la operación
                        -- Present content d: d
vat_accrued_in_the_period = tipo × (si no hay cobro: total_operation_amount
                                    si lo hay:      collected_amount), un solo redondeo
```

**Fundamento.** (i) El complemento «por los importes efectivamente percibidos» está en la **primera** rama y no
en la segunda: donde el texto no dice el importe es porque no hay importe percibido que decir, y el devengo que
se traslada es el mismo devengo, el de la operación, que tiene como base el precio (`:5859`). (ii) Si la rama
diferida devengara `$0.00`, la frase «el devengo se producirá el 31 de diciembre del año inmediato posterior»
carecería de objeto: un devengo de nada no es un devengo, y el régimen del criterio de caja dejaría de diferir el
Impuesto para extinguirlo, que es lo contrario de lo que su nombre y su art. 163 quaterdecies dicen. (iii) La
simetría con el destinatario lo confirma: el art. 163 quinquiesdecies.uno hace nacer el derecho a la deducción
del destinatario no acogido exactamente ese día (`:5889`); si el proveedor no devengara nada, el destinatario
deduciría una cuota que nadie ha repercutido. (iv) La interfaz congelada ya tiene la magnitud:
`total_operation_amount` es una entrada del `scope` que hoy no interviene en ningún cálculo, y una entrada sin
uso en un contrato cerrado es la señal de que el cálculo la espera.

### 5.2. Sin pago, el derecho a la deducción nace con la cuota soportada entera

> «a) El derecho a la deducción de las cuotas soportadas por los sujetos pasivos acogidos a este régimen especial
> nace en el momento del pago total o parcial del precio **por los importes efectivamente satisfechos**, o si
> este no se ha producido, el 31 de diciembre del año inmediato posterior a aquel en que se haya realizado la
> operación. […] b) El derecho a la deducción solo podrá ejercitarse en la declaración-liquidación relativa al
> periodo de liquidación en que haya nacido el derecho a la deducción de las cuotas soportadas o en las de los
> sucesivos, siempre que no hubiera transcurrido el plazo de cuatro años, contados a partir del nacimiento del
> mencionado derecho.» (`:5867`, `:5873`)

**Decisión.** Cuando el pago no se ha producido, el derecho nace el 31 de diciembre del año inmediato posterior
**por la cuota soportada entera** de la operación: `$210.00`, no `$0.00`.

**Fundamento.** Es la misma duda del lado de la deducción y se resuelve con el mismo argumento: la letra a) fija
*cándo* nace el derecho y, cuando no hay pago, lo hace nacer en una fecha; un derecho que nace sin cuota no es un
derecho y dejaría la letra b) —el plazo de cuatro años para ejercitarlo— sin objeto, porque no hay nada que
ejercitar. El importe es el que la propia letra a) pone en el nacimiento: los importes satisfechos cuando los hay
y, cuando no, la cuota soportada de la operación, que es la entrada `input_vat_amount` del `scope` y que el
llamador entrega ya imputada al hecho que se juzga.

### 5.3. El destinatario acogido al régimen deduce por el art. 163 terdecies.tres.a), con la misma fecha y la misma cuota

> «Uno. El nacimiento del derecho a la deducción de los sujetos pasivos **no acogidos** al régimen especial del
> criterio de caja, pero que sean destinatarios de las operaciones incluidas en el mismo, en relación con las
> cuotas soportadas por esas operaciones, se producirá en el momento del pago total o parcial del precio de las
> mismas, por los importes efectivamente satisfechos, o, si este no se ha producido, el 31 de diciembre del año
> inmediato posterior a aquel en que se haya realizado la operación.» (`:5889`)

**Decisión.** `IvaCashBasisRecipientDeduction` devuelve **la misma fecha y la misma cuota** con
`recipient_is_under_the_cash_basis_regime` verdadero o falso. La entrada identifica el precepto aplicable —el art.
163 quinquiesdecies.uno para el no acogido y el art. 163 terdecies.tres.a) para el acogido—, no un supuesto de
cuota nula.

**Fundamento.** Los dos preceptos dicen lo mismo palabra por palabra: el derecho «se producirá / nace en el
momento del pago total o parcial del precio … por los importes efectivamente satisfechos, o si este no se ha
producido, el 31 de diciembre del año inmediato posterior a aquel en que se haya realizado la operación»
(`:5867`, `:5889`). El ámbito del art. 163 quinquiesdecies.uno excluye al acogido, pero el acogido no queda sin
regla: le alcanza la letra a) del art. 163 terdecies.tres, que es idéntica. Devolver `$0.00` afirmaría que un
destinatario acogido que ha pagado no puede deducir la cuota soportada, que es una conclusión que ningún
precepto sostiene.

### 5.4. La rama la decide el hecho acreditado, no el importe: `Absent` es «no se ha producido»

**Decisión.** `collection_date` / `payment_date` son `optional` y su constructor decide la rama: `Absent` —no se
ha producido el cobro o el pago— lleva al 31 de diciembre del año inmediato posterior; `Present content d` lleva
a `d`, con el importe que corresponda (que puede ser `$0.00` o negativo). El importe no elige la rama.

**Fundamento.** El ADR 003 §4.2 manda que un dato opcional vaya «como `optional of …` con sus dos ramas
explícitas»: la existencia del constructor es precisamente para que el hecho se declare, y el `money` de al lado
es la magnitud. Leer el importe para decidir el hecho da dos problemas: convierte un cobro de `$0.00` en un no
cobro —lo que no es, si el llamador ha acreditado la fecha— y convierte un cobro negativo en un no cobro, con lo
que la clase de borde `negative_money` se pierde. Con la regla del hecho, el caso del importe negativo conserva
su signo y su fecha (ADR 023 §2), y el caso del importe nulo se imputa al período del hecho con cuota `$0.00`,
que es lo que el propio Oracle calculó a mano.

### 5.5. Tabla del cruce: qué caso falla, quién tiene razón y qué hay que corregir

El recálculo del árbitro sobre los treinta escenarios del Oracle, desde el texto fijado, da **doce escenarios
discrepantes** y **dieciocho correctos**, y en los doce **el Oracle tiene razón**:

| # | Caso del Oracle | Módulo | Oracle | Cita | Corrección necesaria |
| :--- | :--- | ---: | ---: | :--- | :--- |
| 19 | `Accrual_No_Collection_Deferred` | 0,00 | **210,00** | art. 163 terdecies.uno (`:5859`) | Coder: devengar el precio pendiente (§5.1) |
| 20 | `Accrual_No_Collection_Leap_Operation` | 0,00 | **210,00** | ídem, sobre un 29 de febrero | Coder: ídem |
| 21 | `Accrual_No_Collection_Year_End` | 0,00 | **210,00** | ídem, operación del 31 de diciembre | Coder: ídem |
| 22 | `Deduction_No_Payment_Deferred` | 0,00 | **210,00** | art. 163 terdecies.tres.a) (`:5867`) | Coder: la cuota soportada entera (§5.2) |
| 23 | `Deduction_Deadline_Last_Day` | 0,00 | **210,00** | ídem, con el plazo de la letra b) | Coder: ídem |
| 24 | `Recipient_Not_Under_Regime_No_Payment` | 0,00 | **210,00** | art. 163 quinquiesdecies.uno (`:5889`) | Coder: ídem |
| 25 | `Recipient_Under_Regime_Payment` | 0,00 | **210,00** | art. 163 quinquiesdecies.uno + 163 terdecies.tres.a) | Coder: el ramo del acogido deduce (§5.3) |
| 26 | `Recipient_Under_Regime_No_Payment` | 0,00 | **210,00** | ídem | Coder: ídem |
| 27 | `Accrual_Zero_Collection` | fecha diferida | **\|2026-01-31\|** | art. 163 terdecies.uno + ADR 003 §4.2 | Coder: la rama la decide el `optional` (§5.4) |
| 28 | `Accrual_Negative_Collection` | fecha diferida | **\|2026-05-31\|** | ídem; ADR 023 §2 para el signo | Coder: ídem |
| 29 | `Deduction_Zero_Input_Vat` | fecha diferida | **\|2026-06-30\|** | ídem | Coder: ídem |
| 30 | `Recipient_Zero_Payment` | fecha diferida | **\|2026-06-30\|** | ídem | Coder: ídem |
| — | Los otros 18 | = | = | — | ninguna |

**El recuento: «12 fallidos de 30» es aquí el número real, pero por una razón que hay que decir.** El aviso de
la cola es `backend c: 12 fallidos de 30 (60 %)`, `backend ocaml: 12` y `backend python: 12`: las tres cifras
idénticas. Del ADR 025 §2.6 se sabe que eso **no prueba nada por sí solo**, porque los backends compilados abortan
el fichero en la primera aserción que falla y los escenarios que quedan detrás se cuentan como fallidos sin
haberse ejecutado. Aquí la primera divergencia es el escenario **decimonoveno** y las divergencias son los doce
últimos, de modo que el artefacto del aborto daría exactamente la misma cifra —uno ejecutado y fallido más once
no ejecutados—. La cifra no distingue las dos hipótesis; lo que las distingue es el recálculo, y el recálculo
dice que las doce son reales:

1. **Recálculo a mano desde el BOE.** Los treinta escenarios se han recalculado uno a uno con el texto fijado y la
   aritmética de §5.1 a §5.4, y **los doce últimos fallan** en al menos una aserción y **los dieciocho primeros no
   fallan en ninguna**: **ocho** de los doce por el importe de la rama diferida o de la deducción sin pago
   (casos 19 a 26, que aciertan la fecha) y **cuatro** por la fecha, sin que su cuota cambie
   (`Accrual_Zero_Collection`, `Accrual_Negative_Collection`, `Deduction_Zero_Input_Vat` y `Recipient_Zero_Payment`,
   los cuatro de importe nulo o negativo).
2. **Ejecución con el intérprete.** El propio cierre del Oracle registra una ejecución de diagnóstico sobre un
   árbol con la rama del Coder fusionada, `clerk test --backend interpret`, con **18 de 30 casos en verde** —doce
   en rojo—, que es el backend que no aborta (`docs/ticket_reports/W4-IVR-09__oracle.json`, `checks_run`). La
   ejecución es de diagnóstico y no puerta de entrega, pero mide lo que la cifra del cruce no puede medir.
3. **Coincidencia de fondo.** Que las doce divergencias sean contiguas no es casual: la segunda mitad del fichero
   es la que cubre la rama del art. 163 terdecies.uno que la spec no había fijado —el no cobro y el no pago—, y
   la primera mitad cubre el cobro y el pago, que el módulo acierta.

Queda por tanto fijado que **el Oracle no tiene ninguna cifra que corregir**: las doce son divergencias del
módulo. Y queda escrito, para el siguiente que lea un «N fallidos de M» de esta cola, que la comprobación que
distingue el fallo real del artefacto es el recálculo con el intérprete, no la cifra.

### 5.6. Qué cambia en `W4-IVR-09` y qué no

| Declaración | Cambio | ¿Interfaz? |
| :--- | :--- | :--- |
| `IvaCashBasisAccrual` | Comentario que fija la rama por el `optional` (§5.4), el importe del devengo diferido por el precio pendiente (§5.1) y el contrato de `total_operation_amount` | No (mismos puertos, mismos tipos) |
| `IvaCashBasisDeduction` | Comentario: sin pago, la cuota soportada entera (§5.2) | No |
| `IvaCashBasisRecipientDeduction` | Comentario: la entrada identifica el precepto y no anula la salida (§5.3) | No |
| `IvaCashBasisInsolvency` | Sin cambios | No |

**Ningún puerto cambia de nombre, de tipo ni de número.** El Oracle **no mueve ninguna cifra**: las treinta son
correctas, y las doce que el cruce marca en rojo son doce divergencias del módulo, no doce errores del fichero.

### 5.7. Indicaciones al Coder

1. `vat_accrual_date` y `deduction_right_date` se deciden con el constructor del `optional`
   (`match … with -- Absent: fecha diferida -- Present content d: d`), no con `collected_amount > $0` ni
   `paid_amount > $0`.
2. `vat_accrued_in_the_period` = tipo × (si `collection_date` es `Absent`, `total_operation_amount`; si no,
   `collected_amount`), con un solo producto y un único redondeo (ADR 003 §3.c.1 y §3.d). Sin suelo `$0`: la
   cuota repercutida negativa conserva su signo (ADR 023 §2).
3. `deductible_vat_in_the_period` de `IvaCashBasisDeduction` y de `IvaCashBasisRecipientDeduction` =
   `Money.max of $0, input_vat_amount` cuando el derecho no ha caducado, y `$0.00` cuando ha caducado. La cuota
   deducible ya no depende de `paid_amount`: depende de que el derecho exista.
4. En `IvaCashBasisRecipientDeduction`, `recipient_is_under_the_cash_basis_regime` deja de anular la salida: la
   fecha y la cuota son las mismas en los dos ramos (§5.3). Documenta en el comentario que el acogido deduce por
   el art. 163 terdecies.tres.a).
5. Revisa los esperados de tu propio fichero que hoy fijan `$0.00` en las ramas diferidas y la fecha diferida en
   los casos de cobro o pago nulo o negativo: son los doce escenarios de §5.5.
6. `IvaCashBasisInsolvency` no cambia.

### 5.8. Indicaciones al Oracle

1. Las treinta cifras de tu fichero son correctas: no cambies ninguna. El ADR confirma el importe del devengo
   diferido (precio pendiente × tipo), el de la deducción sin pago (cuota soportada entera) y el de los dos ramos
   del destinatario.
2. La rama la decide el constructor del `optional`: `Absent` es «no se ha producido el cobro o el pago» y
   `Present content d` es el hecho acreditado en `d`, aunque el importe sea `$0.00` o negativo. Lo que hoy
   aseveras en los casos de importe nulo y negativo queda confirmado.
3. Puedes aseverar además la fecha del devengo y de la cuota en las ramas diferidas, que ya calculas: el 31 de
   diciembre del año inmediato posterior al de la operación, construido como fecha y no como `+ 1 year`.
4. La entrada `total_operation_amount` es el precio **pendiente** a la fecha del devengo: con un cobro parcial
   previo, el llamador invoca el `scope` una vez por cada hecho y entrega como precio pendiente lo que reste.
5. Los casos de pago parcial siguen fuera de alcance: la spec no tiene con qué prorratear la cuota de un pago
   parcial, y el prorrateo se inventaría.

### 5.9. Indicaciones al Auditor

1. Comprueba que la rama del devengo se decide por el `optional` y que el importe no interviene en la decisión.
2. Comprueba que la rama diferida devenga por el precio pendiente y no por `$0.00`, y que la deducción sin pago
   nace con la cuota entera.
3. Comprueba que en el ramo del destinatario acogido no se anula ninguna salida y que la cuota deducible lleva su
   suelo `$0` (es una deducción en cuota).
4. Comprueba que no hay condiciones negativas artificiales para silenciar un `Conflict` y que la repercusión
   (art. 163 terdecies.dos) no adelanta el devengo.

## Dudas del mismo lote que este ADR no reabre

- **`W4-IVR-03`, disposición transitoria decimotercera de la LIVA** (duda `media` del Coder y del Oracle): eleva a
  250.000 euros la magnitud de 150.000 del art. 124.dos.6.º para 2016 a 2027. Se mantiene el importe del cuerpo
  del artículo, que es el que declaran los umbrales del fragmento y el que la oleada aplicó ya en
  `W4-IVR-01` para el art. 122.dos.3.º; aplicar la disposición transitoria exigiría congelar un importe nuevo y su
  frontera, y no es la duda que se escaló. Queda escrito para que no se reabra por tercera vez.
- **`W4-IVR-03`, orden de `exclusion_causes`** (duda `media`): el texto no ordena causas simultáneas; el contrato
  fija el orden de la enumeración congelada, igual que en `W4-IVR-05` (§2.2.3).
- **`W4-IVR-03`, `activity_started_in_the_prior_year`** (duda `baja`): la elevación al año la hace el llamador
  (ADR 015 §3); la entrada documenta el hecho y no altera ninguna comparación. El aviso «Unused variable» de
  `clerk typecheck` no es error.
- **`W4-IVR-03`, el extracto del art. 126** (duda `baja`): los párrafos de `:5021-5033` y `:5035-5045` son el
  texto vigente de 2026 del art. 126 en la instantánea fijada —no hay instantánea `pre2027` de la LIVA— y el
  chequeo de texto literal los da por idénticos byte a byte al BOE. El extracto del prompt es el que se corrige,
  no el módulo.
- **`W4-IVR-05`, el prorrateo por producto del art. 149.uno.1.º, párrafo segundo** (duda `media`): el precepto
  mantiene al transformador como comerciante minorista «respecto de otros productos de análoga o distinta
  naturaleza que comercialicen en el mismo estado en que los adquirieron» (`:5503`); la interfaz no recibe una
  lista de productos y el reparto lo hace el llamador, que invoca el `scope` por producto o conjunto homogéneo.
- **`W4-IVR-05`, la frontera del 80 por ciento** (duda `baja`): el umbral es un porcentaje y no un importe, así
  que `check_boundaries.py` no puede vigilarlo en dinero; se prueba sobre un total redondo (`$100,000.00`) y sobre
  uno con tercer decimal en el umbral (`$123,456.79`), como ya hace el fichero.
- **`W4-IVR-08`, el volumen del año natural anterior frente al del año en curso** (duda `media`): el art. 163
  decies.uno mira el «año natural anterior» (`:5817`) y el RIVA 61 nonies, párrafo primero, el «año natural»
  (`:2558`); la interfaz tiene una sola entrada y el llamador decide qué ejercicio entrega. Queda escrito en las
  `notes` para el día en que otro ticket consuma el `scope`.
- **`W4-IVR-09`, art. 163 quinquiesdecies.dos** (duda `media`): la modificación de la base imponible del art.
  80.cuatro no tiene entrada ni salida en el contrato congelado y ninguna cifra de los treinta casos puede
  probarla; fuera de alcance por ADR 015 §10.
- **`W4-IVR-09`, la remisión del art. 163 sexiesdecies.b)** (duda `baja`): el precepto remite al «plazo previsto
  en el artículo 163.terdecies.Tres, letra a)» y el plazo de cuatro años está en la letra b); el cómputo del
  módulo parte de `deduction_right_arose_on`, que es el único plazo del precepto.

## Consecuencias

1. **Recongelación de cinco tickets.** `docs/wave4_backlog/iva_regimenes.json` actualiza la `catala_metadata` de
   cinco tickets y su huella, y la unión de los nueve en `planner_freeze`:

   | Objeto | Huella anterior | Huella nueva |
   | :--- | :--- | :--- |
   | `W4-IVR-02` (`Iva_simplified_settlement`) | `6de9961d7c4b8bc00279d70b3778fab2f32669cd6b235ec1c16b03590e76d30a` | `b203d4523ac2786b64365f33784582a6ac3f056c8e3c60ebdd595e010902370e` |
   | `W4-IVR-03` (`Iva_agriculture_scope`) | `0b8b7ce2db64b74714a9da0c378b6b49a3c3dadcd617fcea150661cdbe67145f` | `eae38fb848bb695391f5b374d0a82009a030686e74896888b01d4fede57a765c` |
   | `W4-IVR-05` (`Iva_retail_trader`) | `85fa84ca389cc845898bb364cb9c59a7cf8dc7093b8f0efb35fa0697f9094747` | `ae636c077807d70ecb76117259ca964e2260075e7f7249e287e255c9076687a3` |
   | `W4-IVR-08` (`Iva_cash_basis_scope`) | `7dafe07e79c4c5d4019598c9d46cd96e136cebabd8bf73974b0071a19481fd3f` | `b3c44739d9c0eec872d0538ab96733e06c57ddce0411ade88561c9056ed6be70` |
   | `W4-IVR-09` (`Iva_cash_basis_accrual`) | `8eb549bab6010a3425062999282a309b2d95257425f8d041f72579e69651866c` | `c96acfa829f37b5f20a3eb4f82e2b5137eb6883df59817100f45acbcb2bf487d` |
   | `planner_freeze.catala_metadata` (unión de los nueve) | `71ebc9d612610ff1a95e96e5e44d2f3ef98b2b3456ed3770d933bf24c29fe48f` | `77ad48ffa26cbe21a63c3a7b2de72801a4945d16a7bd77b0839fa1a024de80b6` |

   Los otros cuatro tickets (`W4-IVR-01`, `04`, `06` y `07`) no cambian: sus módulos están en implementación y
   ni su interfaz ni su huella se tocan.
2. **Notas.** Las `notes` de los cinco tickets fijan la decisión de cada apartado —la clase neutra del art. 126
   (§1), las dos causas del comerciante minorista (§2), la renuncia como falta de opción (§3), el prorrateo de la
   letra c) y el suelo de la letra C) (§4) y el importe de las dos ramas diferidas (§5)— y sus `rounding_notes`
   la forma de cada cálculo.
3. **La metadata nueva tipa.** El bloque de cada uno de los cinco tickets y la unión de los nueve se han pasado
   por `LD_LIBRARY_PATH= nix develop --command catala typecheck -I src/core` (Catala 1.3.2) desde la raíz del
   repo, como ficheros temporales fuera del repo (`/tmp/p027/meta/`), con `> Module Iva_scratch_<NN>` (y
   `Iva_scratch_union` para la unión), `> Using Fiscal_types` y, en la unión, `> Using Fiscal_math`, y el bloque
   dentro de una valla ```` ```catala-metadata ````. **Los seis terminan en «Typechecking successful!».** La
   comprobación no es un verde en vacío: el mismo comando con un tipo inventado (`content moneda_inventada` en
   `Iva_scratch_03`) falla con «Unknown built-in type».
4. **A quién se relanza.** Los cinco: `W4-IVR-02`, `03` y `05` porque cambia la interfaz congelada; `W4-IVR-08` y
   `09` porque cambia el significado de una salida que el módulo ya devuelve de otra forma (09) o que el Oracle no
   aseveraba por falta de contrato (08). El Oracle de `W4-IVR-09` **no cambia ninguna cifra**.
5. **`src/` no se toca desde el Planner.** El esqueleto de cada módulo conserva la metadata anterior dentro de su
   valla hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara esos ficheros con el fragmento, así
   que la tanda no se rompe por el desfase y la huella nueva es la que viaja en su prompt.
6. **`sources/` no se toca:** ninguna redacción nueva y ninguna instantánea histórica; `MANIFEST.json` sigue igual.
7. **Glosario.** No hay términos nuevos: `docs/glossary_proposals/W4-IVR.md` no cambia. La variante nueva
   (`GoodsNotDeliveredHabitually`) y la entrada nueva de `W4-IVR-05` son nombres de campo del módulo, no términos
   compartidos.
8. **Riesgo asumido.** §1.2 (la cuarta variante del art. 126.dos vale `false` y no el test del art. 127), §3.2 (la
   renuncia con causa) y §5.3 (la identidad de los dos preceptos de deducción del destinatario) son lecturas y no
   texto literal, aunque las tres se apoyan en frases del precepto que no admiten la contraria sin contradicción.
   Si una consulta vinculante de la DGT fija otro criterio —en particular sobre el importe del devengo diferido
   del art. 163 terdecies.uno—, se enmienda este ADR y se recongelan los tickets afectados.
