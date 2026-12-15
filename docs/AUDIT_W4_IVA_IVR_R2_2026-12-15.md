# Tanda IVA/IVR, segunda pasada — 15 de diciembre de 2026

**Estado: una fila pasa a `auditado` (`W4-IVA-01`); ninguna a `validado_aeat`.** Este documento no
acredita exactitud fiscal frente a la AEAT, no sustituye a la Wave Gate 3 y no declara la CI en verde:
GitHub Actions sigue bloqueado por facturación y todas las puertas de aquí se ejecutaron en local con
`scripts/clerk_slot.sh`. La base es `origin/main` `657b40b2`, con la PR #36 (`coverage/iva-20261215`) ya
integrada; la rama de esta pasada es `coverage/next-iva-next-20261215`.

## 1. Qué se encargó

Cerrar la tanda del IVA que quedó abierta en `docs/AUDIT_W4_IVA_IVR_2026-12-15.md`: auditoría ciega
nueva de `W4-IVA-01` y `W4-IVA-09` con sus cuatro backends y cierre solo si conformes; recuperación y
diagnóstico de los 33 errores de `typecheck` de `W4-IVR-02` con remisión de cada defecto a su rol y un
fix que no toque expectativas ajenas; resolución de la contradicción prosa/código del art. 122 de
`W4-IVR-01` con fuente, ADR y test; y dejar explícitamente bloqueados los tickets con dudas materiales
(`W4-IVR-04`, `W4-IVR-06`, `W4-IVR-07` y `W4-IVA-03`) sin cerrarlos. Fuera de alcance por instrucción:
los otros bloques, el pool de worktrees, la cola, `PLAN.md`, la Pista G, el billing, las protecciones, y
cualquier merge, force push o cierre de PR.

## 2. Estado de partida

| Ticket | Módulo | Tenía | Estado al empezar |
| :--- | :--- | :--- | :--- |
| W4-IVA-01 | `Iva_taxable_base` | Coder, Oracle | `pendiente`, sin cierre de Auditor |
| W4-IVA-09 | `Iva_prorrata_general` | Coder, Oracle | `pendiente`, sin cierre de Auditor |
| W4-IVR-01 | `Iva_simplified_scope` | Coder, Oracle, Auditor | `pendiente`, dos dudas `baja` del Auditor |
| W4-IVR-02 | `Iva_simplified_settlement` | Coder, Oracle, Auditor (rechazo) | `pendiente`, `typecheck` en rojo en las ramas |
| W4-IVR-04 | `Iva_agriculture_compensation` | Coder, Oracle, Auditor | `pendiente`, una duda `media` |
| W4-IVR-06 | `Iva_retail_surcharge_subjection` | Coder, Oracle, Auditor | `pendiente`, una duda `media` |
| W4-IVR-07 | `Iva_retail_surcharge_rate` | Coder, Oracle, Auditor | `pendiente`, una duda `media` |
| W4-IVA-03 | `Iva_base_modification` | Planner | `pendiente`, esqueleto con dudas de ADR |

## 3. Método y puertas

Un solo `clerk typecheck` global en toda la sesión y todas las compilaciones serializadas en las dos
plazas de `scripts/clerk_slot.sh` (la máquina tenía otras sesiones vivas trabajando en LSC, LGT, Baleares
y Valencia, y las esperas de plaza se ven en las duraciones). Sobre el árbol ya modificado por esta
tanda:

| Puerta | Comando | Resultado |
| :--- | :--- | :--- |
| Tipado del proyecto entero | `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -lc 'clerk typecheck'` | `Typechecking successful!` · rc 0 · 121 s |
| Estructura, backlogs, cierres, símbolos, texto legal y fronteras | `python3 scripts/check_repo.py` | `OK` · rc 0 · 124 s (49 avisos preexistentes) |
| Cierres de los cuatro roles | `python3 scripts/collect_reports.py --strict` | `OK (estricto)`: 790 informes, 0 `alta`, 0 `needs_adr`, 0 errores · rc 0 |
| Contratos entre módulos | `python3 scripts/check_contracts.py` | `OK` · rc 0 |
| Umbrales y clases de entrada | `python3 scripts/check_boundaries.py` | `OK` · 238/244 con las tres fronteras, 301/301 con sus clases · rc 0 |

## 4. W4-IVA-01 (`Iva_taxable_base`, art. 78 LIVA) — auditoría ciega nueva: **conforme**

El auditor ciego se lanzó con `python3 scripts/orchestrate_wave2.py prompt-auditor W4-IVA-01` como
único contrato (spec congelada, texto literal y red de seguridad de diez puntos), sin leer los cierres
del Coder ni del Oracle ni el historial de git de los ficheros.

- **Cuatro backends.** 67 casos (29 del Coder + 38 del Oracle) en `interpret`, `ocaml`, `python` y `c`,
  **0 fallos** en los cuatro. El auditor midió los cuatro y esta sesión los repitió por su cuenta en los
  cuatro (67/67), comprobando además que los recuentos casan con los `#[test]` reales (29 + 38; las dos
  únicas menciones sueltas del fichero del Oracle son prosa y no ejecutan).
- **Literalidad.** `check_legal_text.py --file` en verde: 29 párrafos, 23 idénticos byte a byte, 0
  avisos. Las siete notas de consolidación solo cambian el `>` inicial por `- `, que el propio script
  trata como decoración.
- **Spec congelada.** Las declaraciones del bloque `catala-metadata` coinciden con
  `planner_freeze.catala_metadata` del fragmento (`docs/wave4_backlog/iva_nucleo.json`) y su huella
  recalculada es `eabbca6092595a35cdb3105970f7280e5133f60739c67276a7f5064cbfc73790`. **Matiz honesto:**
  el bloque del módulo lleva un salto de línea final que impone la cerca, así que la igualdad es de
  declaraciones, no de bytes crudos; con el salto recortado la huella sale exacta.
- **Anti-conflicto, redondeo y devengo.** Dos `under condition` y **ningún `not`**; presunción →
  excepción 1.ª → excepción 2.ª encadenadas con `label`/`exception`, no hermanas (ADR 026 §1). Cero
  productos y cero divisiones: no hay redondeo que auditar y no hay suelo `$0` en la base. El módulo no
  tiene fechas ni `TaxPeriod`, y el ticket no pide `boundary_dates`.
- **Hallazgos: cuatro, todos `baja`, ninguno exige ADR y ninguno bloquea** — la entrada
  `interest_excess_over_usual_market_amount` que ningún backend usa (consecuencia buscada de ADR 026
  §1.1); un rótulo del cuadro del Oracle que anuncia seis escenarios y trae cinco filas sin afectar a
  ninguna aritmética; el literal `$u−0.01` en el umbral `$0`, que la red de seguridad exceptúa
  expresamente; y la colisión de `taxable_base` entre el glosario y este módulo, ya escalada.

**Cierre depositado:** `docs/ticket_reports/W4-IVA-01__auditor.json` (4 dudas `baja`, ningún `check` en
`fail`). La fila pasa a `auditado` en `docs/COVERAGE.md`. **No** se ha ejecutado fuzzing, no hay golden
nuevo y nada de esto es `validado_aeat`.

## 5. W4-IVA-09 (`Iva_prorrata_general`, arts. 102 a 104 LIVA) — auditoría ciega nueva: **NO conforme**

El auditor ciego corrió la suite en los cuatro backends —77 casos, 34 del Coder y 43 del Oracle, **0
fallos en los cuatro**— y aun así rechaza: el verde no es conformidad cuando módulo y tests comparten la
misma lectura equivocada. Comprobado en esta sesión, fichero a fichero:

1. **La `catala-metadata` del módulo no es la congelada.** El bloque de
   `src/iva/2026/iva_prorrata_general.catala_en.md:76-110` mide **1.988 bytes** (SHA-256 `4fa683ae…`)
   frente a los **3.498** de `docs/wave4_backlog/iva_nucleo.json` (huella `a41beb59…`, la que fija ADR
   026 §5.4) y **le falta `input operations_not_computable_granting_amount content money`**. `grep -rn`
   de esa entrada en `src/iva/` no devuelve **nada**: la interfaz congelada no está entregada ni probada.
2. **El agregado del art. 104.tres se resta de un solo término.** El texto fijado dice «Para la
   determinación del porcentaje de deducción **no se computarán en ninguno de los términos de la
   relación**» (`sources/liva_37_1992/2026/BOE-A-1992-28740.md:4383`). El módulo compone el numerador
   sin restar (`:304-306`) y resta el agregado solo del denominador (`:312-317`). ADR 026 §5.1 lo
   decidió en el sentido del BOE y §5.4 dio la fórmula exacta.
3. **La nota de modelado que lo justifica es falsa.** `:41` afirma que el agregado son «operaciones que
   tampoco originan derecho»; el art. 104.tres.4.º incluye «las operaciones financieras … **incluidas
   las que no gocen de exención**» (`:4395`), que sí lo originan.
4. **El test del Oracle consagra la lectura rechazada.** `test_iva_prorrata_general_oracle.catala_en.md`
   la escribe como ley en `:117` y la fija en `:670-687` («si el módulo restara el importe no computable
   de los dos términos sería … 89, que es otro valor»). Faltan el caso simétrico → 45 y el de la
   financiera no exenta que pide ADR 026 §5.2.
5. **Dos `media`:** los suelos `$0` por sumando del numerador (`:305-306`, `:315-317`), fuera del alcance
   de ADR 003 §4.1 y contra la fórmula de ADR 026 §5.4 —cambian resultados, y
   `Test_Iva_Prorrata_104_Ajuste_Negativo_Se_Acota_En_Cero` publica un 50 % que la fórmula del ADR no
   da—, y la cota `[0,1]` justificada con el supuesto que ADR 026 §5.4.3 prohíbe.

**Conforme:** literalidad (40 párrafos, 32 byte a byte, 0 avisos), cero `not`, techo del porcentaje
entero, comparación del 10 % en `decimal` e inclusiva, redondeo único a `money`, y el **cero blindado y
probado** en los dos denominadores del ticket.

**Decisión:** el módulo **no se cierra**. La fila sigue `pendiente` y **no se deposita cierre de
Auditor**: un rechazo no es un cierre y, con cinco dudas `alta`, `collect_reports.py --strict` dejaría la
tanda en rojo. El hallazgo se documenta aquí y se remite, defecto por defecto:

| Defecto | Rol | Qué tiene que hacer |
| :--- | :--- | :--- |
| Bloque `catala-metadata` recortado y sin `operations_not_computable_granting_amount` | **Coder** | Pegar la metadata congelada (`a41beb59…`) y declarar la entrada nueva |
| Agregado del art. 104.tres restado solo del denominador | **Coder** | Aplicar la fórmula de ADR 026 §5.4:1 (resta en los dos términos) |
| Nota «tampoco originan derecho» | **Coder** | Reescribirla con el art. 104.tres.4.º |
| Suelos `$0` por sumando y cota `[0,1]` mal justificada | **Coder** | Un solo suelo sobre el numerador; comentario de la cota según §5.4.3 |
| Casos que fijan la lectura rechazada y faltan el simétrico y la financiera no exenta | **Oracle** | Regenerar sus casos desde el BOE, sin mirar la salida del módulo |
| Auditoría del estado corregido | **Auditor** | Tanda nueva cuando Coder y Oracle entreguen |

Este bloqueo no es una duda nueva: es la ejecución pendiente de ADR 026, Parte 5, que ya está arbitrada.

## 6. W4-IVR-02 (`Iva_simplified_settlement`) — recuperación y diagnóstico

Detalle completo en `docs/RECOVERY_W4-IVR-02.md`. Resumen: las seis entregas son ancestras de
`origin/main` y no hubo que re-integrar nada; los **33 errores** de `typecheck` se reprodujeron en un
worktree desechable sobre `96f7c905` —33 `[ERROR]`, **los 33 en el fichero del Oracle**, todos
`"input_vat_on_common_acquisitions": unknown identifier for a variable of scope
Iva_simplified_settlement.IvaSimplifiedAnnualSettlement`, uno por cada `definition` de esa entrada— y son
un defecto de **interface del Coder** (el módulo era el anterior al ADR 027 y no declaraba la entrada
recongelada); el otro rojo del ticket, el de una línea en `test_iva_simplified_settlement_oracle.catala_en.md:307`,
era del **Oracle** (fichero de la interfaz anterior). El fix es un cambio por rol en su propio artefacto
—`ae7fd4a2` (Coder) y `96f7c905` (Oracle)— y **no toca ninguna expectativa ajena**. Verificado en la
base de esta tanda: `typecheck` en verde y **77/77** (34 + 43) en `interpret`, `ocaml`, `python` y `c`.
**No se cierra:** no hay auditoría vigente del estado actual y quedan cuatro dudas `media`.

## 7. W4-IVR-01 (`Iva_simplified_scope`, art. 122 LIVA) — contradicción resuelta con ADR y test

El Auditor dejó dos dudas `baja`: la prosa decía a la vez que la causa de otras actividades «llega
depurada de las tres excepciones» y que la salvedad agraria «sí tiene su entrada», y mandaba al llamador
depurar las tres; y faltaba un punto final en una nota de consolidación. Se resuelve así:

- **`docs/ADR/038-depuracion-art-122-dos-1-iva.md`** decide quién aplica cada excepción: la salvedad de
  los regímenes especiales agrario y del recargo de equivalencia es parte del supuesto de hecho («salvo
  que por tales actividades estén acogidos…», LIVA `:4869`; RIVA 36.1.e) `:1816`) y la aplica el `scope`
  con `other_activities_under_agriculture_or_retail_surcharge`; el llamador solo depura las dos que no
  tienen campo (las que determine el reglamento y el párrafo segundo de RIVA 36.1.e)). No hay
  recongelación: las declaraciones no cambian.
- **Prosa del módulo** (§3 y decisión 1 del §4) y **cabecera del test del Coder** reescritas para leer
  como el código.
- **Caso nuevo** `Test_W4IVR01_Otras_Actividades_Salvedad_Agraria_No_Es_Causa`: la salvedad a `true` con
  la causa a `false` no añade ninguna causa. Es el hueco que faltaba y sale del texto, no de la salida
  del módulo. **Ningún caso existente se toca**, ni del Coder ni del Oracle.
- **Nota de consolidación** del art. 122.dos con su punto final, como en `sources/…:4911`.

Verificado: 50/50 (26 del Coder + 24 del Oracle) en `interpret`, `ocaml`, `python` y `c`;
`check_legal_text.py --file` en verde. La fila sigue `pendiente`: esto cierra dos dudas documentales, no
una auditoría de exactitud.

## 8. Bloqueados sin tocar

| Ticket | Motivo, en una línea | Qué falta |
| :--- | :--- | :--- |
| W4-IVR-04 `Iva_agriculture_compensation` | Duda `media`: ningún caso cae en el empate exacto del céntimo del art. 130.cinco.2.º, único punto donde se ve el modo de redondeo del 10,5 % | Caso de frontera con empate (`$1.00 × 0,105`) y decisión escrita del modo de redondeo |
| W4-IVR-06 `Iva_retail_surcharge_subjection` | Duda `media`: el módulo afirma que el bloque del art. 59.2 RIVA está excluido por posterior a 2026 y el texto fijado (`BOE-A-1992-28925.md:2280-2322`) es el vigente en 2026 | Confirmar la premisa contra la instantánea fijada y transcribir o excluir con la cita correcta |
| W4-IVR-07 `Iva_retail_surcharge_rate` | Duda `media`: no se decide la prelación entre el art. 161.2.º y .3.º y el 161.4.º cuando la entrega de labores del tabaco cae además en el art. 91 | Criterio jurídico escrito (hoy la clase la elige el llamador, ADR 015 §6) |
| W4-IVA-03 `Iva_base_modification` | Esqueleto de 119 líneas con las dudas de ADR del art. 80 abiertas | Decisión del Planner y recongelación antes de que exista Coder |

Ninguno se ha tocado: ni su módulo, ni sus tests, ni su fila, ni sus cierres.

## 9. Qué cambia en este commit

- `src/iva/2026/iva_simplified_scope.catala_en.md`: prosa del §3 y decisión 1 del §4, y el punto final
  de la nota de consolidación. Cero cambios en el bloque `catala` y en la metadata.
- `src/iva/tests/test_iva_simplified_scope.catala_en.md`: cabecera y un caso nuevo. Los 25 casos
  anteriores quedan intactos.
- `docs/ADR/038-depuracion-art-122-dos-1-iva.md`: nuevo.
- `docs/ticket_reports/W4-IVA-01__auditor.json`: nuevo cierre del rol Auditor.
- `docs/RECOVERY_W4-IVR-02.md`: nuevo.
- `docs/COVERAGE.md`: una fila, `W4-IVA-01` de `pendiente` a `auditado`. Ninguna otra.
- Este documento.

No se ha tocado `W4-IVA-09`, ni `W4-IVR-02`, ni `W4-IVR-04`, `06`, `07`, `IVA-03`, ni ningún otro
bloque; tampoco el pool, la cola, `PLAN.md`, la Pista G, el billing ni las protecciones.

## 10. Riesgos

1. **`auditado` no es exactitud.** `W4-IVA-01` está verificado contra el texto y pasa en los cuatro
   backends, pero ninguna casilla se ha contrastado con la AEAT ni con el Manual Práctico: un error de
   lectura compartido por módulo, tests y auditoría no lo detecta ninguna puerta de aquí.
2. **El caso peor del IVA es `W4-IVA-09`:** cuatro backends en verde con la lectura que el ADR rechaza.
   Es la prueba de que el verde de una suite no sustituye a la auditoría.
3. **La metadata del módulo no la valida ninguna puerta.** `check_repo.py`, `check_contracts.py` y
   `check_boundaries.py` pasan con el bloque recortado de `W4-IVA-09`; la única comprobación es la que
   hace un auditor a mano. Merece una puerta en `scripts/`, fuera del alcance de esta tanda.
4. **Las esperas de plaza son reales:** la máquina tenía otras cinco sesiones compilando y las duraciones
   de esta tanda incluyen esos minutos. Los recuentos son los que son; los tiempos, no comparables.
5. **Sin fuzzing ni goldens**, y la CI de GitHub no puede ejecutarse: esto se apoya en ejecuciones
   locales reproducibles, no en una CI verde.

## 11. Próximos

1. Coder y Oracle de `W4-IVA-09` con ADR 026 §5.4 en la mano (metadata congelada, resta en los dos
   términos, casos simétrico y de financiera no exenta); auditoría nueva después.
2. Cerrar las tres dudas `media` del IVA de regímenes con el Planner (redondeo del art. 130.cinco.2.º,
   art. 59.2 RIVA y prelación del art. 161) y la del art. 80 de `W4-IVA-03`.
3. Auditoría de `W4-IVR-02` sobre el estado actual, con las cuatro dudas `media` decididas o acotadas.
4. Solo entonces, la Wave Gate 3 del IVA: fuzzing con `QUOD_FUZZ_PROFILE=fast` y goldens con ≥2 casos
   del Manual Práctico o de Renta WEB Open, que es lo único que puede mover una fila a `validado_aeat`.
