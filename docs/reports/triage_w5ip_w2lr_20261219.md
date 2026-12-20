# Triaje de escalados W5-IP, W2-LR y fuzz estatal (2026-12-19)

Nota borrador del Integrador (Opus). **No es un ADR**: recoge qué se resolvió con el BOE fijado,
qué se reencoló con `tasks retry` y qué queda para decisión humana o recongelado del Planner.
Todas las citas de la LIP son de `sources/ip_19_1991/2026/BOE-A-1991-14392.md`; las de La Rioja,
de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`.

## 1. Arnés de fuzzing (corregido)

- PR #115: `_state_module` llama a `_bridge.ensure(package)`; sin él, `from . import Stdlib_en`
  fallaba con `ImportError` en todo fragmento estatal.
- PR #116: `enum_of` combinaba valores y estrategias en `st.sampled_from`; una variante con
  contenido enumerado (`ResidenceTerritory.CommonRegime`) llegaba sin sortear.
- `auto/staging`: además, registro en el target `ip_2026` de `Ip_taxpayer`, `Ip_exempt_assets`,
  `Ip_primary_residence_exemption` e `Itsgf_taxable_event`, fusionados antes de que el
  `merge_worker` lanzase `wire_wave2.py --register-existing` (`clerk typecheck` en verde).
- Aviso: `wire_wave2.py --register-existing --check` **escribe** `clerk.toml` (la rama de
  `--register-existing` no mira `--check`).
- Fuera de alcance, hallazgos reales del modelo (no del arnés), siguen escalados:
  `W2-IB-01/02:fuzz` y `W2-LR-01/02:fuzz` (cuota íntegra autonómica negativa cuando el mínimo
  supera la base; mínimo negativo con entrada negativa).

## 2. Resueltos con el texto y reencolados

| Tarea | Resolución | Cita |
| :--- | :--- | :--- |
| 13 `fuzz` estatales | Arnés corregido; los 13 pasan en `fast` sobre `auto/staging` | — |
| `W5-IP-02:fix1` | Su única duda alta era el registro en `clerk.toml`, ya hecho | — |
| `W5-IP-11:coder` + `oracle` | La nota del Planner «publica cero» contradice el BOE: el art. 17 párr. 3 solo excluye la provisión matemática y devuelve el caso al valor de rescate | :428, :430, :432, :436 |
| `W5-IP-13:oracle` | El `fail` era el typecheck de su rama sin el módulo del Coder (por diseño); el cruce da 17/17 | — |
| `W5-IP-15:coder` + `oracle` | El `fail` es del primer envío; el cruce da 12/12. Los casos 6 y 8 (`true`) se apoyan en arts. 27 y 18 párr. 2; **el Auditor debe validarlos expresamente** (§5.14) | :444, :500 |
| `W2-LR-11:auditor` | Auditó el módulo de `main`, anterior al recongelado; el ADR 009 §4 ya limita el 30 % al apartado 14 (art. 32.14.g) | LR :711, :731, :739 |
| `W2-LR-13:auditor` | Auditó el módulo de `main`; el ADR 009 §6 ya decidió el tope de 100 € por contribuyente en la tributación conjunta | LR :781, :783 |

## 3. Pendiente de decisión humana o recongelado del Planner

| Tarea | Motivo | Qué falta |
| :--- | :--- | :--- |
| `W5-IP-01:auditor` | El rechazo es correcto: el art. 3 párr. 2 (:118) presume qué bienes forman parte del patrimonio, no suma un importe aparte; `taxable_net_wealth = net_wealth + presumed_assets_value` los cuenta dos veces. El mismo defecto está en `itsgf_taxable_event.catala_en.md:223`, que fija el umbral de 3.000.000 € | ADR (cierre de la A-7 del ADR 055): (a) `taxable_net_wealth = net_wealth`, con la presunción solo como señal, o (b) redefinir la entrada como «bienes del devengo anterior que no figuran en el actual, valorados al devengo actual». Después, rehacer el coder y el oracle de W5-IP-01 y del ITSGF |
| `W5-IP-03:auditor` | El BOE es inequívoco (art. 4.Uno, :128-130): la antigüedad de 50 años se exige solo en Sitios o Conjuntos Históricos. Pero la spec congelada funde los dos supuestos en un único booleano, `within_archaeological_zone_or_historic_site` | Recongelado del Planner (separar Zona Arqueológica de Sitio o Conjunto Histórico) |
| `W5-IP-04:oracle` | (1) Falla el Coder en la vía familiar del art. 4.Ocho (:202): las remuneraciones deben cumplirse «al menos en una de las personas del grupo». (2) Ambigüedad real: la letra c) (:198) no dice qué pasa si la totalidad de los rendimientos es ≤ 0 | ADR sobre el divisor ≤ 0; después, reintento del Coder (vía familiar) |
| `W5-IP-06:oracle` | La duda alta de cableado está superada, pero el art. 8.2 (:336) hace del vendedor deudor de las cantidades entregadas y el contrato no tiene salida para esa deuda; falta además el hecho «titularidad acreditada» del art. 7 párr. 4 (:326) | Recongelado del Planner (no hace falta ADR); corregir `source_lines` del art. 8.2 (:338 → :336) |
| `W5-IP-07:oracle` | Las dos dudas `needs_adr` (25.2.a: lo avalado es un sumando aparte; 25.3: la proporción es la fracción no deducible) se resuelven con el texto, y el Coder y el Oracle coinciden. Queda abierta la A-9: el divisor de la proporción del art. 25.3 (:486), que puede ser el patrimonio total (spec) o el bien financiado (lectura literal de «en ningún caso») | ADR para la A-9; el Planner aclara las otras dos en el contrato. **Es la ruta crítica**: bloquea W5-IP-16 a 20 y 22 a 25 |
| `W5-IP-08:oracle` | Art. 11 párr. 2 (:372-374): el texto apoya la sustitución del valor contable del inmueble afecto por el del art. 10, pero el contrato no lleva ese valor contable | ADR y recongelado (entrada con el valor contable del inmueble afecto); de paso, el indicador de multipropiedad del art. 10.3 |
| `W5-IP-14:coder` + `oracle` | Art. 22 (:466) «sin perjuicio de lo previsto en el artículo 11»: el derecho afecto se computa en `IpBusinessAssetsValue`; el `$0.00` del Coder evita contarlo dos veces, pero no está escrito en la spec. El Oracle quitó los casos 4.1 a 4.4, así que el 10/10 actual no cubre la rama en disputa | Enmienda del Planner («afecto ⇒ `$0.00` en este scope»); después, reintento del Oracle restaurando 4.1 a 4.4 |
| `W2-LR-14:oracle` | No es una ambigüedad: una cantidad satisfecha negativa está fuera de dominio (ADR 003 §4.1 y §4.4) y W2-LR-15 ya la acota con `Money.max of $0`. La tarea del coder apunta a `wave-2c/W2-LR-14/coder`, que no lleva el recongelado `coder-adr9` | El Integrador añade al ADR 009 §7 «la base consumida vive en [0; 9.040]» y fusiona `coder-adr9`; después, reintento del Oracle |
