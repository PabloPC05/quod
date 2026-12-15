# Auditoría de la tanda IVA — 15 de diciembre de 2026

**Estado: cinco filas pasan a `auditado`; ninguna a `validado_aeat`.** Este documento no acredita
exactitud fiscal frente a la AEAT, no sustituye a la Wave Gate 3 y no declara la CI en verde: GitHub
Actions sigue bloqueado por facturación y todas las puertas de aquí se ejecutaron en local. La rama es
`coverage/iva-20261215`, con base `origin/main` `f1f4ead0` (el propio `HEAD` al empezar).

## 1. Qué se encargó

Priorizar entre tres y cinco módulos de la Oleada 4C del IVA **ya implementados y con auditoría
cerrada**, comprobando por cuenta propia código, tests, auditoría, fuentes y estado actual —los cierres
de Coder y Oracle no equivalen a `auditado`—, ejecutar las puertas y dejar una PR borrador para
revisión personal. Fuera de alcance por instrucción: `W4-IVA-03` (dudas de ADR abiertas), las ramas de
otros tickets, el pool compartido, la cola, `PLAN.md`, el billing y cualquier merge o cierre de PR.

El inventario de partida coincidió con el encargo: de los catorce tickets `W4-IVA-*`, seis tienen código
efectivo (01, 02, 04, 06, 07 y 09) y ocho son esqueleto; de los nueve `W4-IVR-*`, seis tienen código (01,
02, 04, 06, 07 y 08) y tres son esqueleto. Hay nueve cierres de Auditor y doce de Coder/Oracle.

## 2. Método

No se reutilizó ninguna cifra de los cierres. Sobre el árbol limpio en `f1f4ead0` se ejecutó, en este
orden, lo siguiente (el `LD_LIBRARY_PATH=` delante de `nix` es necesario: el bundle del agente exporta un
`libstdc++` que rompe `nix` con `GLIBCXX_3.4.31 not found`):

| Puerta | Comando | Resultado |
| :--- | :--- | :--- |
| Estructura, backlogs, cierres, símbolos, texto legal y fronteras | `python3 scripts/check_repo.py` | `OK` · rc 0 |
| Cierres de los cuatro roles | `python3 scripts/collect_reports.py --strict` | `OK` · rc 0 · 789 informes, 0 alta, 0 `needs_adr`, 0 errores |
| Contratos entre módulos | `python3 scripts/check_contracts.py` | `OK` · rc 0 |
| Umbrales y clases de entrada | `python3 scripts/check_boundaries.py` | `OK` · rc 0 · 238/244 tickets con las tres fronteras |
| Tipado del proyecto entero | `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -lc 'clerk typecheck'` | `Typechecking successful!` · rc 0 · 0 errores, 742 avisos |
| Texto literal de los nueve módulos auditados | `python3 scripts/check_legal_text.py --file <módulo>` | `OK` · rc 0 en los nueve, 0 avisos |
| Suite de los nueve módulos, intérprete | `scripts/clerk_slot.sh … clerk test --backend interpret <coder> <oracle>` | rc 0 en los nueve, 0 fallos |
| Suite de los cinco cerrados, `ocaml`, `python` y `c` | igual, `--backend ocaml\|python\|c` | rc 0 en los quince pares, 0 fallos |

Los builds se serializaron con `scripts/clerk_slot.sh` en sus dos plazas globales; solo hubo un
`clerk typecheck` en toda la sesión.

Además se comprobó, fuera de las puertas automáticas, que el bloque `catala-metadata` de los cinco
módulos cerrados es **byte a byte** el que el Planner congeló en su fragmento de
`docs/wave4_backlog/`, y se revisaron a mano los `not` de los nueve módulos: los cinco que aparecen
(`iva_base_special_rules:286,467,469`; `iva_deduction_limits:345`; `iva_simplified_scope:267`;
`iva_cash_basis_scope:238,251`) son lecturas literales del precepto dentro de `definition` o de una
condición con su clase, no condiciones negativas para silenciar un `Conflict` (`AGENTS.md` §1.2).

## 3. Módulos que se cierran

| Ticket | Módulo | Aserciones | intérprete | `ocaml` | `python` | `c` | Dudas del Auditor |
| :--- | :--- | ---: | :---: | :---: | :---: | :---: | :--- |
| W4-IVA-02 | `Iva_base_special_rules` | 129 | 0 fallos | 0 | 0 | 0 | 2, ambas `baja` |
| W4-IVA-04 | `Iva_tax_rate` | 63 | 0 fallos | 0 | 0 | 0 | 3, todas `baja` |
| W4-IVA-06 | `Iva_deduction_limits` | 104 | 0 fallos | 0 | 0 | 0 | 1, `baja` |
| W4-IVA-07 | `Iva_deduction_requirements` | 57 | 0 fallos | 0 | 0 | 0 | 3, todas `baja` |
| W4-IVR-08 | `Iva_cash_basis_scope` | 54 | 0 fallos | 0 | 0 | 0 | 0 |

Las cifras son las de los dos ficheros de tests del ticket sumados (Coder y Oracle). Es la definición
que el propio `docs/COVERAGE.md` da de `auditado`: texto literal verificado contra `sources/`, sin
atajos anti-conflicto y suite completa en `ocaml`, `python` y `c`. **No** se ha ejecutado fuzzing, no hay
golden nuevo contra el Manual Práctico ni contra Renta WEB Open y no se ha tocado la Wave Gate 3: nada
de eso se declara.

Avisos de `clerk typecheck` que quedan en estos cinco y que conviene no leer como cierre: `iva_tax_rate`
`:339` y `:350` (`accrual_date` no alimenta ninguna salida de sus dos `scope`), `iva_deduction_requirements`
`:87` (`supporting_document_class` es inerte) e `iva_cash_basis_scope` `:156` y `:163`
(`activity_started_in_the_prior_year`, `renunciation_minimum_years`). Son entradas que el Planner
congeló y que el modelo no lee; no cambian ningún resultado, pero el contrato sobra y su sitio es una
recongelación, no una fila de cobertura.

## 4. Qué se escala y por qué

| Ticket | Módulo | Motivo para no cerrarlo |
| :--- | :--- | :--- |
| W4-IVA-01 | `Iva_taxable_base` | Tiene Coder y Oracle, **no tiene cierre de Auditor**: su `interpret` está en verde (no se ha corrido el resto), pero no hay auditoría que coteje el diff contra el BOE |
| W4-IVA-09 | `Iva_prorrata_general` | Igual: sin cierre de Auditor |
| W4-IVR-01 | `Iva_simplified_scope` | El Auditor deja abierto que la prosa (`:161-172`) contradice a su propio código sobre quién depura la primera excepción del art. 122.dos.1.º: es `baja`, pero el fichero afirma dos cosas distintas y hay que decidir cuál es la buena |
| W4-IVR-02 | `Iva_simplified_settlement` | Su Coder y su Oracle confiesan `typecheck` en rojo en la rama (33 errores) y ningún Auditor lo ha cerrado |
| W4-IVR-04 | `Iva_agriculture_compensation` | **Duda `media`**: ningún caso cae en el empate exacto del céntimo del art. 130.cinco.2.º, que es el único punto donde se ve el modo de redondeo; en verde en los cuatro backends, pero el redondeo del 10,5 % no está probado |
| W4-IVR-06 | `Iva_retail_surcharge_subjection` | **Duda `media`**: el módulo afirma que el bloque del art. 59.2 del RIVA está excluido por posterior a 2026 y no lo transcribe; hay que confirmarlo contra la instantánea fijada |
| W4-IVR-07 | `Iva_retail_surcharge_rate` | **Duda `media`**: no se decide la prelación entre el art. 161.2.º y .3.º y el art. 161.4.º cuando una entrega de labores del tabaco cae además en el apartado uno o dos del art. 91 |

`W4-IVA-03` no se ha tocado, ni su fila ni su esqueleto.

## 5. Qué cambia en este commit

- `docs/COVERAGE.md`: cinco filas pasan de `pendiente` a `auditado` (W4-IVA-02, 04, 06, 07 y W4-IVR-08).
  Ninguna otra fila se ha tocado, ni las siete que quedan abiertas por §4.
- `docs/COVERAGE.md`: los dos encabezados de la Oleada 4C afirmaban que «todavía no hay fichero en
  `src/` ni entrada en `clerk.toml`», que es falso desde que la tanda se cableó —lo advirtieron los
  Auditores de W4-IVA-02, W4-IVR-04 y W4-IVR-07—. Ahora dicen cuántos módulos hay, cuántos tienen código
  y que el estado es el de su fila.
- Este documento.

## 6. Riesgos

1. **`auditado` no es exactitud.** Los cinco módulos están verificados contra el texto y sus pruebas
   pasan, pero ninguna casilla se ha contrastado con la AEAT. Un error de lectura compartido por módulo,
   tests y auditoría no lo detecta ninguna de las puertas de aquí.
2. **Las entradas inertes de §3** pueden ocultar un dato que el llamador espera ver aplicado.
3. **Los límites de `iva_tax_rate` y `iva_deduction_limits` dependen del llamador** en las magnitudes que
   el módulo no calcula; los tests fijan esos valores, no el resto del motor.
4. **La tanda no tiene fuzzing ni goldens de Wave Gate 3**, y la CI de GitHub no puede ejecutarse: este
   documento se apoya en ejecuciones locales reproducibles con `clerk_slot.sh`, no en una CI verde.

## 7. Próximos

1. Cerrar las tres dudas `media` (IVR-04, IVR-06, IVR-07) con el Planner: redondeo del art. 130.cinco.2.º,
   exclusión del art. 59.2 del RIVA y prelación del art. 161. Las tres tocan resultado, no documentación.
2. Arreglar la contradicción prosa/código de `iva_simplified_scope` (IVR-01) y decidir el contrato de las
   cuatro entradas inertes de §3 en una recongelación.
3. Encargar el cierre de Auditor de `W4-IVA-01` y `W4-IVA-09`, y el `typecheck` de `W4-IVR-02`.
4. Solo después, la Wave Gate 3 del IVA: fuzzing con `QUOD_FUZZ_PROFILE=fast` y goldens con ≥2 casos del
   Manual Práctico o de Renta WEB Open, que es lo único que puede mover una fila a `validado_aeat`.

## 8. Ramas de otros tickets, intactas

No se ha hecho checkout, commit ni push en ninguna de las ramas locales sin fusionar de otros tickets:
`priority/is01-audit-20261215`, `priority/is03-audit-20261215`, `priority/is07-coder-20261215`,
`priority/is07-oracle-20261215`, `priority/is07-planner-20261215`, `priority/p0-round2-integration-20261215`,
`review-fix/is01-fix-r2-20261215`, `review-fix/is01-oracle-r2-20261215`,
`review-fix/is03-adr-renumber-20261215`, `review-fix/is03-fix-r2-20261215`,
`review-fix/is03-oracle-r2-20261215`, `review-fix/is03-reversal-r3-20261215`,
`review-fix/is03-reversion-contrato-20261215`, `review-fix/is07-deterministic-r3-20261215` y
`review-fix/is07-spec-r2-20261215`. Tampoco se ha modificado el pool compartido, la cola, el plan ni las
protecciones.
