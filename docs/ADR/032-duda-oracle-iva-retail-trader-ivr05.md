# ADR-032: Duda del Oracle de `W4-IVR-05` — la causa `NotAllMembersAreIndividuals` solo se predica de las entidades en régimen de atribución de rentas

- **Fecha:** 2026-12-14
- **Estado:** Aceptado (Planner de la Oleada 4C de IVA regímenes especiales; cierra la duda con `needs_adr` de
  severidad `media` que el Oracle de `W4-IVR-05` escaló en su recongelación posterior al ADR 027)
- **Ámbito:** LIVA 37/1992 art. 148.uno y art. 149.uno.1.º; RIVA 1624/1992 art. 59.1, párrafos primero y segundo.
  Solo la **semántica** de `IvaRetailTraderExclusionCause` y la precondición del llamador sobre
  `all_members_are_individuals`: la enumeración, las entradas, las salidas y la huella congeladas de
  `IvaRetailTraderCondition` quedan como están.
- **Fuentes:**
  - LIVA (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIVA_37_1992`: `BOE-A-1992-28740`, commit
    `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`, 985.119 bytes. Las citas de la LIVA se
    comprueban contra `sources/liva_37_1992/2026/BOE-A-1992-28740.md` y se dan por línea (`:NNNN`).
  - RIVA (`legalize-es`) fijado en el mismo `MANIFEST` como `RIVA_1624_1992`: `BOE-A-1992-28925`, commit
    `4e90a689cede4a4fd9acced448678cc731698503`, SHA-256
    `169fb7ce1ed9a621dd5633f6496075ea297e7830618b97db16355ea5b55b443f`, 614.099 bytes. Las citas del RIVA se
    comprueban contra `sources/liva_37_1992/2026/BOE-A-1992-28925.md` y se dan igualmente por línea.
  - `docs/ADR/003-convenciones-de-modelado.md` §4.2 (lo que no está en `sources/` entra como dato del llamador) y
    §4.4 (las precondiciones son del llamador y se documentan).
  - `docs/ADR/027-arbitraje-iva-regimenes.md` §2: la congelación vigente de este ticket —la sexta variante
    `GoodsNotDeliveredHabitually`, la entrada del sector y el orden de `exclusion_causes`— y §2.2.4, la conjunción
    de los seis hechos de `retail_trader`. Este ADR **no reabre** ninguno de los dos.
  - El cierre del Oracle de `W4-IVR-05` (`docs/ticket_reports/W4-IVR-05__oracle.json` en la rama
    `wave-2c/W4-IVR-05/oracle`, commit `8a8a782a`), leído con `git show` y sin *checkout*, y **sin abrir** la rama
    `wave-2c/W4-IVR-05/coder` (`AGENTS.md` §5.2).
  - `docs/wave4_backlog/iva_regimenes.json`: el fragmento congelado, antes y después de este ADR.

### 1. La duda que escaló el Oracle de `W4-IVR-05`

El Oracle escribe, en `open_doubts` de su último cierre, con severidad `media` y `needs_adr: true`:

> «La spec congelada no dice si `NotAllMembersAreIndividuals` se publica solo cuando el sujeto es una entidad en
> régimen de atribución de rentas o para todo sujeto con `all_members_are_individuals = false` (lectura de
> conjunción de seis hechos del ADR 027 §2.2.4). […] Esta ronda he retirado el caso que acumulaba las dos causas
> subjetivas y ningún escenario depende ya de la elección, pero el contrato debería fijarla en una línea del ADR
> 027: si se quiere la conjunción sin más, el cierre de este ticket necesita un caso con
> `is_individual_or_income_attribution_entity = false` y `all_members_are_individuals = false` que espere las dos
> causas, y ese caso hoy no se puede deducir del BOE.»

La duda no es de cálculo —el Oracle confirma que sus 26 escenarios dan lo mismo con las dos lecturas— sino de
**imputación de la causa**: la enumeración congelada tiene dos variantes subjetivas (`MerchantCompany` y
`NotAllMembersAreIndividuals`) y la spec no dice si son alternativas o acumulables.

### 2. El texto que la decide: LIVA 148.uno, LIVA 149.uno.1.º y RIVA 59.1, párrafos primero y segundo

> «Uno. El régimen especial del recargo de equivalencia se aplicará a los comerciantes minoristas que sean
> personas físicas o entidades en régimen de atribución de rentas en el Impuesto sobre la Renta de las Personas
> Físicas, que desarrollen su actividad en los sectores económicos y cumplan los requisitos que se determinen
> reglamentariamente.» (LIVA 148.uno, `:5489`)

> «1\. El régimen especial del recargo de equivalencia se aplicará a los comerciantes minoristas que sean
> personas físicas o entidades en régimen de atribución de rentas en el Impuesto sobre la Renta de las Personas
> Físicas y comercialicen al por menor artículos o productos de cualquier naturaleza no exceptuados en el
> apartado 2 de este artículo.» (RIVA 59.1, párrafo primero, `:2276`)

> «Las entidades en régimen de atribución de rentas a que se refiere el párrafo anterior sólo quedarán sometidas
> a este régimen cuando todos sus socios, herederos, comuneros o partícipes sean personas físicas.» (RIVA 59.1,
> párrafo segundo, `:2278`)

### 3. Decisión: en `W4-IVR-05` la causa se publica solo en la entidad en régimen de atribución de rentas

`NotAllMembersAreIndividuals` se publica solo cuando el sujeto es una entidad en régimen de atribución de rentas
con algún socio, heredero, comunero o partícipe que no sea persona física. En el contrato:
`is_individual_or_income_attribution_entity && not all_members_are_individuals`. La variante nombra el defecto del
párrafo segundo del RIVA 59.1 y **solo** ese defecto.

### 4. Decisión: `MerchantCompany` cubre el párrafo primero y `all_members_are_individuals` lleva precondición (`W4-IVR-05`)

1. `MerchantCompany` es la causa de que el sujeto no sea persona física ni entidad en régimen de atribución de
   rentas (RIVA 59.1, párrafo primero, `:2276`; LIVA 148.uno, `:5489`), y en `W4-IVR-05` se publica con
   independencia de quiénes sean los socios. El nombre es el congelado y no se renombra; su contrato dice «persona
   no física», no «sociedad anónima».
2. `all_members_are_individuals` vale `true` cuando el sujeto es una persona física —no tiene socios, de modo que
   «todos sus socios, herederos, comuneros o partícipes sean personas físicas» se cumple por vacío— y cuando el
   sujeto está excluido por el párrafo primero, donde el requisito no se predica de nadie y el valor no nombra
   causa. Solo una entidad en régimen de atribución de rentas puede alimentarlo con `false` (ADR 003 §4.4).

### 5. Decisión: la conjunción de `retail_trader` no se toca y la concurrencia máxima es de cinco (`W4-IVR-05`)

1. `retail_trader` sigue siendo la conjunción de `is_individual_or_income_attribution_entity`,
   `all_members_are_individuals`, `habitually_delivers_movable_or_livestock_goods`,
   `activity_is_in_a_sector_determined_by_regulation`, `not goods_have_been_manufactured_elaborated_or_transformed`
   y `eighty_percent_requirement_met` (ADR 027 §2.2.4). Lo que este ADR fija es **qué causa se nombra**, no el
   resultado.
2. Las dos variantes subjetivas son alternativas: ninguna lista puede ser `[MerchantCompany;
   NotAllMembersAreIndividuals]`, y con total $100,000.00, productos transformados, 80 por ciento no superado,
   sector no cubierto y falta de habitualidad, la lista más larga posible es `[MerchantCompany;
   ProductsTransformedByTheTaxpayer; SalesToFinalConsumersBelowEightyPercent;
   ActivityNotListedByTheMinisterialOrder; GoodsNotDeliveredHabitually]`. El caso que el Oracle retiró en esta
   ronda —sociedad mercantil con socios no personas físicas— **se queda retirado** y su `causes_five_variants`
   queda como está.

### 6. Decisión: el corte por producto se documenta en el contrato del `scope` (`W4-IVR-05`)

El Oracle escaló además, con severidad `media` y `needs_adr: false`, que el párrafo segundo del art. 149.uno.1.º
predica la falta de transformación de los productos y no del sujeto, mientras que `retail_trader` es un solo
booleano para todo el sujeto pasivo:

> «No se considerarán comerciantes minoristas, en relación con los productos por ellos transformados, quienes
> hubiesen sometido los productos objeto de su actividad por sí mismos o por medio de terceros, a algunos de los
> procesos indicados en el párrafo anterior, sin perjuicio de su consideración como tales respecto de otros
> productos de análoga o distinta naturaleza que comercialicen en el mismo estado en que los adquirieron.» (LIVA
> 149.uno.1.º, párrafo segundo, `:5503`)

El ADR 027 ya resolvió el reparto —el llamador invoca el `scope` por producto
o conjunto homogéneo— pero ese reparto estaba escrito solo en el contrato de la entrada
`goods_have_been_manufactured_elaborated_or_transformed`. Se fija en las `notes` del ticket como contrato del
`scope`: el `scope` describe un conjunto homogéneo de productos, el llamador responde el booleano de
transformación por ese conjunto y un comerciante mixto se modela con dos invocaciones. No cambia ningún valor
esperado ni la interfaz.

### 7. Tabla de las cuatro combinaciones de los dos hechos subjetivos (`W4-IVR-05`)

| `is_individual_or_income_attribution_entity` | `all_members_are_individuals` | Sujeto | `exclusion_causes` (con lo demás cumplido) | `retail_trader` |
| :--- | :--- | :--- | :--- | :--- |
| `true` | `true` | Persona física, o entidad en atribución con todos sus socios personas físicas | `[]` | `true` |
| `true` | `false` | Entidad en atribución de rentas con un socio, heredero, comunero o partícipe que no es persona física | `[NotAllMembersAreIndividuals]` | `false` |
| `false` | `true` | Sociedad mercantil u otro sujeto que no es persona física ni entidad en atribución | `[MerchantCompany]` | `false` |
| `false` | `false` | Fuera del contrato (solo alcanzable con un llamador que incumple la precondición de §4.2) | `[MerchantCompany]` | `false` |

La cuarta fila es la que distingue las dos lecturas y la que el módulo debe resolver sin depender del valor: por
eso la causa se publica con la conjunción de §3 y no con el booleano solo.

### 8. Fundamento: el párrafo segundo de RIVA 59.1 tiene sujeto propio y no es cualquier sujeto con socios (LIVA 148.uno)

«Las entidades en régimen de atribución de rentas a que se refiere el párrafo anterior sólo quedarán sometidas a
este régimen cuando todos sus socios, herederos, comuneros o partícipes sean personas físicas» (`:2278`): el
requisito se predica de esa clase de entidades y de ninguna otra. Una sociedad mercantil no queda «sometida» por
el párrafo primero —el régimen de la LIVA 148.uno «se aplicará a los comerciantes minoristas que sean personas
físicas o entidades en régimen de atribución de rentas» (`:5489`, `:2276`)—, así que el párrafo segundo no la
alcanza y el defecto de sus socios no es una causa de exclusión: es un hecho que el texto no predica de ella.

### 9. Fundamento: una causa falsa no es un detalle de presentación (`W4-IVR-05`)

`exclusion_causes` no es un registro de hechos de entrada: es la lista de las razones legales por las que el sujeto
no es comerciante minorista. Publicar `NotAllMembersAreIndividuals` en una sociedad mercantil afirmaría que el
sujeto incumple un requisito que el RIVA no le impone; y el resultado —`retail_trader = false`— ya está explicado
por `MerchantCompany`, de modo que la variante añadida sería ruido con apariencia de fundamento. El ADR 027 §2.2
usa el mismo criterio cuando exige que cada `retail_trader = false` pueda nombrar su causa: una causa de más es tan
mal contrato como una de menos. Cuando el sujeto está fuera del párrafo primero, `all_members_are_individuals`
queda **sin contenido legal**, y un booleano sin contenido no puede producir una causa.

### 10. Fundamento: la lectura contraria no se deduce del BOE, y por eso no se escribe su caso (`W4-IVR-05`)

Para sostener la acumulación habría que leer el párrafo segundo del RIVA 59.1 como predicado de todo sujeto con
socios, y su texto lo limita a «las entidades en régimen de atribución de rentas a que se refiere el párrafo
anterior». El propio Oracle lo dice: el caso con las dos causas «hoy no se puede deducir del BOE». Un caso de test
que no se deduce del texto no se escribe para que el módulo lo cumpla.

### 11. Indicaciones al Coder de `W4-IVR-05`

1. La causa segunda de `exclusion_causes` se publica con la conjunción de §3:
   `(if is_individual_or_income_attribution_entity && not all_members_are_individuals then
   [NotAllMembersAreIndividuals] else [])`. Si tu regla la publica hoy mirando solo
   `all_members_are_individuals`, añade el primer término: es una conjunción de dos hechos y no una condición
   negativa que silencie un conflicto (`AGENTS.md` §1.2).
2. `retail_trader` no cambia: los seis términos del ADR 027 §2.2.4 siguen siendo la regla general y ninguna
   excepción nueva entra en `eighty_percent_requirement_met`.
3. Escribe en el contrato de `all_members_are_individuals` la precondición de §4.2 con la cita del RIVA 59.1,
   párrafo segundo (`:2278`).
4. Añade el caso que hoy falta y que el texto sí permite deducir: sociedad mercantil con socios que no son personas
   físicas (`is_individual_or_income_attribution_entity = false`, `all_members_are_individuals = false`, importes a
   $100,000.00) espera `exclusion_causes = [MerchantCompany]` y `retail_trader = false`.
5. No toques la `catala-metadata`: ni la enumeración ni las entradas cambian, y la huella congelada sigue siendo la
   del ADR 027 (§14).

### 12. Indicaciones al Oracle de `W4-IVR-05`

1. **Ningún valor esperado de tus 26 escenarios cambia:** `merchant_company`
   (`is_individual_or_income_attribution_entity = false`, `all_members_are_individuals = true`) y
   `attribution_entity_with_non_individual_member` (`true` / `false`) siguen dando `[MerchantCompany]` y
   `[NotAllMembersAreIndividuals]`, y `causes_five_variants` sigue siendo la concurrencia máxima.
2. El caso que retiraste **se queda retirado**. Si quieres fijar la lectura con un caso nuevo, el que sí se deduce
   del texto es el de la cuarta fila de §7 con una sola causa (`[MerchantCompany]`); uno que esperase las dos
   seguiría sin respaldo en el RIVA.
3. Al cerrar, la duda `needs_adr` se cierra citando este ADR en el `summary` de la decisión correspondiente, en tu
   propio cierre (`AGENTS.md` §5.6: el cierre del Oracle es suyo). Es lo único que falta para que
   `collect_reports.py --strict` deje de ver la duda.

### 13. Indicaciones al Auditor de `W4-IVR-05`

1. Que `exclusion_causes` publica `NotAllMembersAreIndividuals` con la conjunción de §3 y que ninguna lista que
   devuelva el módulo acumula las dos variantes subjetivas.
2. Que el contrato de `all_members_are_individuals` declara la precondición de §4.2 y que ningún caso del Coder ni
   del Oracle alimenta `false` con un sujeto que no sea entidad en régimen de atribución de rentas.
3. Que `retail_trader` conserva los seis términos y que la frontera del 80 por ciento —`decimal`, 80 por ciento
   exacto excluido— no se ha movido al tocar la lista.

### 14. Qué cambia en el fragmento de `W4-IVR-05` y qué no

`docs/wave4_backlog/iva_regimenes.json` recibe **dos `notes`** de `W4-IVR-05` (la de §3 y §4, y la de §6) y no toca
la `catala_metadata` de ningún ticket:

| Objeto | Antes | Después |
| :--- | :--- | :--- |
| `W4-IVR-05.catala_metadata` | sin cambios | sin cambios |
| `W4-IVR-05.catala_metadata_sha256` | `ae636c077807d70ecb76117259ca964e2260075e7f7249e287e255c9076687a3` | `ae636c077807d70ecb76117259ca964e2260075e7f7249e287e255c9076687a3` |
| `planner_freeze.catala_metadata_sha256` (unión de los nueve) | `77ad48ffa26cbe21a63c3a7b2de72801a4945d16a7bd77b0839fa1a024de80b6` | `77ad48ffa26cbe21a63c3a7b2de72801a4945d16a7bd77b0839fa1a024de80b6` |

**No hay recongelación:** la interfaz congelada no cambia, así que el bloque `catala-metadata` que el Coder ya pegó
en su módulo sigue siendo válido y los 26 escenarios del Oracle siguen siendo los mismos. Los otros ocho tickets de
la oleada no se tocan, y `docs/WAVE2_BACKLOG.json` tampoco (se regenera al fusionar, no aquí).

### 15. Consecuencias y riesgo asumido (`W4-IVR-05`)

1. **La duda queda cerrada por el texto**, en la lectura que el Oracle proponía: `NotAllMembersAreIndividuals` es
   una causa de la entidad en régimen de atribución de rentas y no de cualquier sujeto con socios.
2. **Qué tiene que hacer cada rol:** el Coder tiene un cambio de una línea —la conjunción de §11.1— y un caso nuevo
   (§11.4), sin metadata nueva ni rehacer sus tests. El Oracle no rehace sus casos y solo cita este ADR al cerrar su
   duda (§12.3). El Auditor revisa la conjunción y la precondición (§13); no hay diff de contrato que auditar.
3. **Riesgo asumido.** La exactitud de la causa depende de que el llamador cumpla §4.2: si alimenta `false` para
   una persona física, el módulo publicará una causa que el RIVA no predica de ella. Se prefirió la precondición
   del llamador documentada a partir el booleano `is_individual_or_income_attribution_entity` en dos entradas
   (ADR 003 §4.4) porque la segunda opción obligaría a rehacer los dos ficheros de tests y la huella congelada de un
   ticket cuyo resultado legal no cambia. Si una consulta vinculante de la DGT o el Auditor de la tanda muestran que
   el booleano mezclado produce ese error en un caso real, se enmienda este ADR y se recongela el ticket.

### 16. El filtro de apartados de ADR: por qué este ADR cita el `id` del ticket en cada apartado

`relevant_adr_excerpts` (`scripts/orchestrate_wave2.py`) parte los ADR por encabezados de nivel 3 o más y **cierra
el apartado en curso en un encabezado de nivel 2**, de modo que un epígrafe `## Parte N — <ticket>: …` no es un
apartado y no se selecciona por su título. Por eso `prompt-coder` y `prompt-oracle` del ticket no inyectaban
ningún apartado de ADR, ni los del ADR 027 §2, que gobiernan su congelación vigente: solo quedaba la lista de
consulta. Y un ticket estatal no tiene comunidad, así que la única aguja que lo selecciona es su propio `id`: sus
artículos no cuentan. Para que la decisión llegue a los tres roles sin tocar el script, cada apartado operativo de
este ADR nombra el ticket en su título. El arreglo del filtro —heredar el epígrafe de nivel 2— es del Integrador,
no del Planner.
