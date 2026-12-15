# ADR-038: Quién depura la salvedad del art. 122.dos.1.º LIVA — la aplica el módulo, no el llamador

- **Fecha:** 2026-12-15
- **Estado:** **Aceptado** (2026-12-15). Resuelve la duda `baja` que el Auditor de `W4-IVR-01` dejó
  abierta en `docs/ticket_reports/W4-IVR-01__auditor.json` (segunda duda: «la prosa del módulo se
  contradice con su propio código sobre quién depura la primera excepción del art. 122.dos.1.º»), y
  la primera duda del mismo cierre (falta el punto final en una nota de consolidación). No reabre la
  interfaz congelada, ni las cuantías, ni el encadenamiento de la renuncia y la exclusión.
- **Ámbito:** LIVA art. 122.dos.1.º, primera mitad —la salvedad «salvo que por tales actividades
  estén acogidos a los regímenes especiales de la agricultura, ganadería y pesca o del recargo de
  equivalencia»— y RIVA art. 36.1.e), párrafo primero y párrafo segundo. Solo decide **quién aplica
  cada excepción**: el `scope` o el llamador. No cambia ningún importe, ninguna causa, ni el
  resultado de ningún caso.
- **Fuentes:**
  - LIVA (`legalize-es`), fijada en `sources/MANIFEST.json` como `LIVA_37_1992`:
    `sources/liva_37_1992/2026/BOE-A-1992-28740.md`, BOE-A-1992-28740, commit
    `0867881142a53c353d9a33b19995bfa3eec1d349`, SHA-256
    `3bdbda4a0303edf10f8a9c4d5d6288fafacbe1deeef64412e1995d7bfc7b3b10`. El art. 122.dos.1.º está
    en `:4869`: «Los empresarios o profesionales que realicen otras actividades económicas no
    comprendidas en el régimen simplificado, salvo que por tales actividades estén acogidos a los
    regímenes especiales de la agricultura, ganadería y pesca o del recargo de equivalencia. No
    obstante, no supondrá la exclusión del régimen simplificado la realización por el empresario o
    profesional de otras actividades que se determinen reglamentariamente.»
  - RIVA (`legalize-es`), fijado como `RIVA_1624_1992`:
    `sources/liva_37_1992/2026/BOE-A-1992-28925.md`, BOE-A-1992-28925, commit
    `4e90a689cede4a4fd9acced448678cc731698503`, SHA-256
    `169fb7ce1ed9a621dd5633f6496075ea297e7830618b97db16355ea5b55b443f`. El art. 36.1.e) está en
    `:1816`: «Realizar actividades no acogidas a los regímenes especiales simplificado, de la
    agricultura, ganadería y pesca o del recargo de equivalencia. No obstante, la realización por el
    sujeto pasivo de otras actividades en cuyo desarrollo efectúe exclusivamente operaciones exentas
    del Impuesto por aplicación del artículo 20 de su Ley reguladora o arrendamientos de bienes
    inmuebles cuya realización no suponga el desarrollo de una actividad económica de acuerdo con lo
    dispuesto en la normativa reguladora del Impuesto sobre la Renta de las Personas Físicas no
    supondrá la exclusión del régimen simplificado.»
  - `docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-01`: la `catala_metadata` congelada por
    el Planner (huella `e73fb73d858dc6660a1682df6b1bf5fec0353e648cb8b968d1721f56249ab59a`) declara
    **dos** entradas, `other_activities_outside_the_simplified_regime` y
    `other_activities_under_agriculture_or_retail_surcharge`, en el mismo `scope`
    `IvaSimplifiedApplicability`.
  - `docs/ADR/003-convenciones-de-modelado.md` §4.2 (lo que no está en `sources/` entra como
    `input`) y §4.4 (las precondiciones son del llamador y se documentan).
  - `docs/ADR/027-arbitraje-iva-regimenes.md`: la recongelación de la tanda de regímenes del IVA y
    el reparto de hechos entre Planner y llamador que este ADR no modifica.

## 1. La contradicción que se resuelve

La prosa del módulo, antes de este ADR, afirmaba dos cosas incompatibles sobre la misma entrada:

- que la causa de otras actividades «llega al `scope` **ya depurada de las tres excepciones** que el
  texto fija y que el contrato congelado no recibe como campo propio», incluida la salvedad agraria,
  «que sí tiene su entrada `other_activities_under_agriculture_or_retail_surcharge`»;
- y que el llamador entrega `other_activities_outside_the_simplified_regime` en `false`
  «**en esos tres supuestos**».

El código y las dos suites de test dicen otra cosa: el `scope` aplica la salvedad agraria con
`other_activities_under_agriculture_or_retail_surcharge`
(`src/iva/2026/iva_simplified_scope.catala_en.md`, `definition exclusion_causes`: «`and not
(other_activities_under_agriculture_or_retail_surcharge)`»), y los casos
`Test_W4IVR01_Otras_Actividades_Acogidas_Al_Regimen_Especial` (Coder) y
`Test_Oracle_Iva_Simplified_Scope_other_activities_with_agriculture_or_surcharge_exception`
(Oracle) los resuelven con **las dos entradas a `true`** y lista vacía, es decir, con el llamador
sin depurar la salvedad. Las dos convenciones dan el mismo resultado; lo que no puede haber es dos
contratos para el mismo campo.

## 2. Decisión

1. **La salvedad agraria y del recargo de equivalencia la aplica el `scope`.** No es un hecho del
   llamador: es parte de la definición de la causa. El texto no dice «quedan excluidos quienes
   realicen otras actividades» y luego «salvo si…» en otro precepto; dice «realicen otras
   actividades económicas **no comprendidas** en el régimen simplificado, **salvo que** por tales
   actividades estén acogidos a los regímenes especiales de la agricultura, ganadería y pesca o del
   recargo de equivalencia» (`LIVA :4869`), y el RIVA lo reproduce con la misma estructura
   (`RIVA :1816`: «Realizar actividades **no acogidas** a los regímenes especiales …»). La excepción
   acota el supuesto de hecho, así que se evalúa donde se evalúa el supuesto: en el módulo. Además
   la `catala_metadata` congelada declara un campo para ella, y un campo declarado que el modelo no
   leyera dejaría al llamador con la regla duplicada y al modelo sin poder probarla.
2. **El llamador solo depura las dos excepciones que no tienen campo.** Son las dos que el contrato
   congelado no recibe y que no se pueden reconstruir sin fuentes que no están en `sources/`:
   - las actividades que determine el reglamento (inciso final del art. 122.dos.1.º, cuya Orden no
     está fijada), y
   - el párrafo segundo de RIVA 36.1.e), porque la calificación de las operaciones como exentas del
     art. 20 LIVA y la de los arrendamientos como actividad económica son hechos del llamador
     (ADR 003 §4.2 y §4.4).

   En esos dos supuestos entrega `other_activities_outside_the_simplified_regime` en `false`. En el
   de la salvedad agraria entrega `true` en `other_activities_outside_the_simplified_regime` y
   `true` en `other_activities_under_agriculture_or_retail_surcharge`: es la combinación que la
   excepción del `scope` convierte en lista vacía.
3. **El `not` del módulo no es un atajo anti-conflicto.** No silencia ningún `Conflict`: no hay dos
   `exception` del mismo `label` que puedan cumplirse a la vez. Es la transcripción del «salvo que»
   dentro del supuesto de la causa, y la causa es un elemento de una lista que se compone con `++`,
   no una `label`/`exception` del `scope`. `AGENTS.md` §1.2 queda respetado: la excepción legal se
   modela con su campo y su nombre, y el comentario del código cita el precepto.

## 3. Lo que **no** cambia

- **No hay recongelación.** Las declaraciones del `scope` son las de la `catala_metadata` congelada
  (`e73fb73d…`); este ADR no añade, quita ni renombra ningún `input`, `internal`, `output` ni
  sub-`scope`. La huella del fragmento no cambia.
- **No cambia ningún resultado.** Ninguno de los casos de las dos suites se toca: la combinación de
  entradas y los valores esperados siguen siendo los que el Coder y el Oracle calcularon desde el
  BOE. El único cambio en los tests es **un caso nuevo** que fija el reparto de §2 (apartado 4.2).
- **No se toca `W4-IVR-01` en nada más**: ni umbrales, ni fronteras, ni las otras seis causas, ni la
  renuncia, ni el encadenamiento `label`/`exception` de `applicable`. Tampoco se toca la fila de
  `docs/COVERAGE.md`, que sigue `pendiente`: este ADR resuelve una duda documental y no acredita
  exactitud fiscal ni sustituye a la Wave Gate 3.

## 4. Consecuencias y evidencia

1. **Prosa del módulo.** El §3 y la decisión 1 del §4 de
   `src/iva/2026/iva_simplified_scope.catala_en.md` se reescriben para leer como el código: quién
   aplica la salvedad (el `scope`), quién depura las otras dos (el llamador) y qué combinación de
   entradas produce la lista vacía. La cabecera del test del Coder
   (`src/iva/tests/test_iva_simplified_scope.catala_en.md`) decía lo mismo que la prosa vieja y se
   corrige igual; sus casos no se tocan.
2. **Caso nuevo en el test del Coder.** `Test_W4IVR01_Otras_Actividades_Salvedad_Agraria_No_Es_Causa`
   fija la combinación degenerada que faltaba: `other_activities_under_agriculture_or_retail_surcharge`
   a `true` con `other_activities_outside_the_simplified_regime` a `false` no añade ninguna causa
   (`exclusion_causes = []`, `applicable = true`). Es lo que impide que un lector futuro convierta
   la salvedad en una causa por sí misma. Se deduce del texto, no de la salida del módulo.
3. **Nota de consolidación.** Se repone el punto final que faltaba tras el enlace en la nota
   `<small>` del art. 122.dos (`src/iva/2026/iva_simplified_scope.catala_en.md:53`), que el texto
   fijado sí trae (`sources/liva_37_1992/2026/BOE-A-1992-28740.md:4911`). No es prosa legal del
   artículo y no cambia ninguna regla, pero la cabecera del módulo afirma que el texto va «copiado
   sin modificar» y la nota debe estarlo.
4. **Verificación ejecutada** (base `657b40b2`, worktree aislado, un solo `clerk typecheck` global):

   | Puerta | Resultado |
   | :--- | :--- |
   | `python3 scripts/check_legal_text.py --file src/iva/2026/iva_simplified_scope.catala_en.md` | verde |
   | `clerk typecheck` (proyecto entero, dentro de `scripts/clerk_slot.sh`) | verde |
   | `clerk test --backend interpret\|ocaml\|python\|c` de los dos ficheros del ticket | verde en los cuatro |
   | `python3 scripts/check_repo.py` y `python3 scripts/collect_reports.py --strict` | verde |
   | Comparación de la `catala-metadata` del módulo con la congelada | declaraciones idénticas |

   Los recuentos exactos por backend y los SHA de los commits están en la nota de la tanda, no
   aquí: este ADR fija el criterio.
5. **Dudas que siguen abiertas.** Ninguna nueva. Las dos dudas del cierre del Auditor de `W4-IVR-01`
   quedan cerradas por este ADR y por el §4.3. El ticket sigue `pendiente` y no se declara
   `auditado`: la auditoría que fija este criterio es la del rol, no una validación de exactitud.
