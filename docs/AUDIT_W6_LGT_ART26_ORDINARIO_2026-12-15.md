# Auditoría — `W6-LGT-01`: el caso ordinario del art. 26 (regularización voluntaria de ejercicios previos) y su conexión con el art. 27 auditado

- **Fecha:** 2026-12-15
- **Base:** `origin/main` en `a8471d189579f606676cf858261023f6b9434df8`, con la entrega de la PR #52
  recuperada encima. La rama hermana (`pazos/lgt07-contract-v2-20261215`) cierra el NO-GO del
  art. 68; este documento no depende de ella para nada del art. 26.
- **Ticket:** `W6-LGT-01` (`Lgt_late_payment_interest`), art. 26 de la LGT 58/2003, con la salvedad
  del art. 27.2 (`W6-LGT-02`, `auditado`) y la del art. 28.5 (`W6-LGT-03`, `auditado`).
- **Fuente única del texto legal:** `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186,
  commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), art. 26 en las líneas 500-530.
- **Fuera de alcance:** sanciones (`W6-SAN-*` intactas), `PLAN.md`, la cola viva, el pool compartido y
  cualquier declaración ante la AEAT.

## 1. Qué se extrae y por qué

La revisión [`6356628204`](https://github.com/PabloPC05/quod/pull/52#pullrequestreview-6356628204)
pide «separar escenario ordinario sin litigio de controvertido y extraer LGT01 con datos
acreditados, no esperar concurso ni ampliar sanciones». El caso ordinario de la ruta de Pazos es el
contribuyente que **regulariza ejercicios anteriores de forma voluntaria, sin requerimiento previo y
sin procedimiento judicial ni concursal**. Su coste lo decide el art. 26 con la salvedad del
art. 27.2:

- Si la presentación extemporánea es voluntaria y sin requerimiento previo, rige el régimen del
  art. 27.2 y **el art. 26 no añade interés de demora** (`default_interest_due = false`, base `$0.00`).
  Matiz que el texto impone: dentro de ese régimen, el párrafo tercero del art. 27.2 manda exigir el
  interés de demora desde el día siguiente al término de los doce meses cuando la presentación llega
  más tarde. Es un interés del art. 27, y lo compone `W6-LGT-02`; el art. 26 no lo duplica ni lo niega.
- Si esa salvedad no concurre, el interés se devenga sobre el importe no ingresado, con el tipo de
  cada tramo del período (arts. 26.3 y 26.6) y una sola conversión a `money` al final
  (ADR 003 §3.d).

El módulo del art. 26 no consume el art. 68: **el caso ordinario no espera al concurso ni al
litigio**. La delimitación del dominio contencioso y de insolvencia es cosa de `W6-LGT-07`, y esta
rama no la necesita para producir el coste de una regularización voluntaria.

## 2. La conexión con el art. 27, acreditada y no supuesta

`late_filing_surcharge_regime_applies` es la salida `late_filing_surcharge_applies` de
`LgtLateFilingSurchargeApplicability` (`W6-LGT-02`), ticket `auditado` en
`docs/AUDIT_W6_LGT_SAN_2026-12-15.md`, y su contrato está cableado en el `consumes` de `W6-LGT-01`
en `docs/wave6_backlog/lgt_deuda.json`. El modelo no vuelve a calificar el supuesto: recibe el hecho
ya calificado por el módulo del art. 27, que es lo que la spec congelada fija. La simetría inversa
—el art. 27.3 excluye el interés cuando se exige el recargo— también está del lado del art. 27 y no
se duplica aquí.

## 3. Los dos escenarios nuevos, con los valores calculados a mano

Se componen la exigencia (`LgtDefaultInterestAccrual`) y el cálculo (`LgtDefaultInterestAmount`) en
un mismo test, para que la cadena completa quede probada de una vez:

| Escenario | Supuesto (art. 26.2.b) | Salvedad del art. 27.2 | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `Test_Interes_RegularizacionVoluntaria_EjerciciosPrevios_SinInteres` | presentación extemporánea | **concurre** (voluntaria, sin requerimiento) | interés no exigible: base `$0.00`, interés `$0.00`, tipo medio `Absent` |
| `Test_Interes_RegularizacionConRequerimiento_EjerciciosPrevios_Devenga` | presentación extemporánea | no concurre | interés `$99.90` sobre `$2,500.00` con dos tramos |

**Tasas y fechas documentadas.** El tipo del art. 26.6 remite al interés legal del dinero y a la Ley
de Presupuestos Generales del Estado, y **ninguna de las dos cifras está en `sources/`**: son
entradas del llamador (ADR 018 §4) y el módulo no las inventa ni las escribe. Por eso los escenarios
declaran sus tramos con fecha y tipo explícitos, y estos son datos de la prueba, no tipos históricos:

| Escenario | Tramo | Días | Tipo declarado | Origen |
| :--- | :--- | ---: | ---: | :--- |
| Voluntaria sin interés del art. 26 | — | 0 | — | el art. 26 no añade interés; el recargo (y su interés del párrafo tercero, si pasa de 12 meses) es del art. 27 |
| Con requerimiento | `2024-07-01` a `2024-12-31` | 184 | `3.5 %` | entrada del llamador (ADR 018 §4) |
| Con requerimiento | `2025-01-01` a `2025-06-30` | 181 | `4.5 %` | entrada del llamador (ADR 018 §4) |

El cálculo es `$2,500.00 × (0.035 × 184 + 0.045 × 181) ÷ 365 = $2,500.00 × 14.585 ÷ 365 = $99.90`,
con el divisor de 365 días del ADR 018 §2 y redondeo único a céntimos (ADR 003 §3.d). El tipo medio
no se afirma porque el cociente no es finito. Los días cuadran con el calendario: 184 = 31 + 31 + 30
+ 31 + 30 + 31 (julio a diciembre de 2024) y 181 = 31 + 28 + 31 + 30 + 31 + 30 (enero a junio de 2025,
año no bisiesto).

`W6-LGT-06` no cambia en esta rama: `LgtPrescriptionStartDate.prescription_start_date` sigue siendo
`optional of date` y ninguna rama `Absent` se rellena con `filing_deadline_date` (ADR 043 §2).

## 4. Pruebas y puertas, ejecutadas en local

| Comprobación | Resultado en esta rama |
| :--- | :--- |
| `clerk typecheck` | RC 0, 0 `ERROR` |
| `clerk test --backend interpret lgt_2026` | **797/797** (741 de base + 30 + 22 del art. 26 + 2 + 2 del art. 67) |
| `clerk test --backend ocaml\|python\|c lgt_2026` | **797/797** en cada uno |
| `check_legal_text.py` | OK, sin avisos nuevos en `src/lgt/` |
| `check_contracts.py` | OK |
| `check_boundaries.py` | OK |
| `collect_reports.py --strict` | OK, 0 dudas `alta`, 0 `needs_adr` |
| `check_repo.py` | OK, 0 errores |

Escenarios del ticket: 30 del Coder (eran 28) y 22 del Oracle, sin retirar ninguno. Los recuentos de
la tabla son los del árbol de esta PR, que **no** incluye la implementación del art. 68: el árbol con
el art. 68 aplicado suma los escenarios de `W6-LGT-07` y se mide en su propia revisión, no aquí.

## 5. Límites

- **Sin AEAT.** Ningún caso de `tests/golden_aeat/` recorre LGT y no hay fuzzing sobre ella: el techo
  de `W6-LGT-01` sigue siendo `auditado`. **No se declara nada validado ante la AEAT.**
- **Java no ejecutado** (no hay JDK en la máquina) y **CI de GitHub bloqueado por facturación**: las
  puertas se corren en local con `scripts/clerk_slot.sh`.
- **Las tasas no son históricas.** Quien integre el motor tiene que aportar el interés legal y el
  tipo de la Ley de Presupuestos de cada período; el módulo no los escribe.
- **Datos sintéticos:** importes y fechas inventados con nombres genéricos.

## 6. Siguientes

1. Revisión personal de esta PR y de la hermana del art. 68 antes de tocar estados en `main`.
2. Un caso de la AEAT o de Renta WEB Open sobre el art. 26 para pasar de `auditado` a
   `validado_aeat`: hoy no existe y no se simula.
3. La duda del art. 26.2.e) («salvo que dicha normativa establezca otra cosa») sigue abierta: la
   norma que exceptúa no está en `sources/`.
