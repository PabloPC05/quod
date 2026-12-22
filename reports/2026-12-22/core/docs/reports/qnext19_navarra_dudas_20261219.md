# QNEXT19 · Navarra: matriz de 45 tickets, desbloqueo y propuestas de decisión (2026-12-19)

Rama `fix/qnext19-navarra` sobre `origin/main` (`45d8f388`). Se lee el Planner congelado
(`docs/wave2_backlog/navarra.json`, SHA-256 `246437e0…5558`), el borrador del ADR-2C
(`docs/ADR/ADR_2C_navarra_bizkaia.md`) y la nota de triaje de la PR #117. **No se ha sembrado nada,
no se ha recongelado ningún fragmento y no se ha firmado ninguna entrada del ADR**: lo que sigue son
lecturas propuestas con su cita, su efecto y su prueba.

## 1. Base y límites comprobados

| Comprobación | Resultado |
| :--- | :--- |
| `git fetch origin` | sin cambios: `origin/main` = `45d8f388` |
| Base de la rama | `45d8f388` (= `origin/main`); no hay nada que integrar de otras ramas |
| Fragmento de Navarra | 45 tickets, `W2-NA-01` … `W2-NA-45`; SHA-256 `246437e0…5558` |
| Norma fijada | `MANIFEST#CCAA_NAVARRA` = DFL 4/2008 (TRLF IRPF), commit `5e54720`, vigente 2026-04-20 |
| Módulos de Navarra en `main` | ninguno: `src/ccaa/2026/navarra/` no existe todavía |
| Proceso pesado | uno: `python3 scripts/check_repo.py`, 58 s (§10) |
| Piloto | no ejecutado (no hay módulos de Navarra que pilotar) |

La PR #117 se usa solo como **precedente de forma**: es una nota de triaje del Integrador, no un
ADR, y separa lo que se resuelve con el texto fijado, lo que se reencola y lo que espera decisión
humana. Este informe hace lo mismo con las dudas de Navarra.

## 2. Inventario real: 30 dudas, 19 altas

| Severidad | Dudas | `needs_adr` |
| :--- | ---: | ---: |
| alta | 19 | 19 |
| media | 9 | 9 |
| baja | 2 | 2 |

El encargo habla de 12 dudas altas. **El fragmento congelado registra 19** para Navarra y el ADR-2C
cuenta 22 en los dos territorios (19 Navarra + 3 Bizkaia) y 46 en total; 12 no aparece en ninguno de
esos recuentos. Este informe cubre las 19 y las clasifica por lo que hace falta para cerrarlas:

| Clase | Qué significa | Dudas |
| :--- | :--- | :--- |
| `texto` (10) | una sola lectura literal las cierra; se transcriben en el ADR y dejan de bloquear | N-D-2, N-D-9, N-D-10, N-D-12, N-D-13, N-D-16, N-D-18, N-D-22, N-D-24, N-D-28 |
| `decision` (6) | el texto admite más de una lectura aritmética; hace falta una entrada fechada | N-D-4, N-D-6, N-D-17, N-D-20, N-D-21, N-D-26 |
| `fuente` (3) | depende de un texto que no está fijado o es posterior a la instantánea | N-D-19, N-D-25, N-D-29 |

Cerrar una duda sigue el procedimiento del ADR: apartado fechado con la cita literal y, si mueve una
cifra o un campo, recongelado del fragmento (`AGENTS.md` §5.1) y recableado con
`scripts/wire_wave2.py navarra`. Este informe **no** cambia `open_doubts` ni `needs_adr`.

## 3. Matriz de los 45 tickets

Generada por `scripts/qnext19_navarra_unblock.py` (no se edita a mano). «Cierre» es el cierre
transitivo de `depends_on`; «Ronda» respeta el `batch_order` del Planner (`W2-A` → `W2-B` → `W2-C`)
además de las dependencias.

````text
Escenario `hoy`: 45 tickets, 11 rondas, 30 dudas (19 altas).

| Ticket | Lote | Módulo | Depende de | Cierre transitivo | Prof. | Ronda | Dudas altas |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `W2-NA-01` | W2-A | `Navarre_taxable_event` | — | — | 0 | 0 | — |
| `W2-NA-02` | W2-A | `Navarre_exempt_income` | — | — | 0 | 0 | — |
| `W2-NA-03` | W2-A | `Navarre_income_estimation` | — | — | 0 | 0 | N-D-2 |
| `W2-NA-04` | W2-A | `Navarre_personal_scope` | — | — | 0 | 0 | — |
| `W2-NA-05` | W2-A | `Navarre_tax_bases` | 08, 10, 12, 15, 17, 21 | 04, 06, 07, 08, 10, 11, 12, 14, 15, 17, 18, 21 | 3 | 3 | — |
| `W2-NA-06` | W2-A | `Navarre_employment_gross` | 07 | 07 | 1 | 1 | — |
| `W2-NA-07` | W2-A | `Navarre_in_kind_employment` | — | — | 0 | 0 | — |
| `W2-NA-08` | W2-A | `Navarre_employment_net` | 06 | 06, 07 | 2 | 2 | — |
| `W2-NA-09` | W2-A | `Navarre_capital_income` | — | — | 0 | 0 | — |
| `W2-NA-10` | W2-A | `Navarre_real_estate_income` | — | — | 0 | 0 | N-D-4 |
| `W2-NA-11` | W2-A | `Navarre_movable_capital_gross` | — | — | 0 | 0 | — |
| `W2-NA-12` | W2-A | `Navarre_movable_capital_net` | 11 | 11 | 1 | 1 | — |
| `W2-NA-13` | W2-A | `Navarre_income_individualization` | — | — | 0 | 0 | — |
| `W2-NA-14` | W2-A | `Navarre_business_income` | — | — | 0 | 0 | N-D-6 |
| `W2-NA-15` | W2-A | `Navarre_business_estimation` | 14 | 14 | 1 | 1 | N-D-6 |
| `W2-NA-16` | W2-A | `Navarre_business_assets` | — | — | 0 | 0 | — |
| `W2-NA-17` | W2-A | `Navarre_capital_gains` | 18 | 18 | 1 | 1 | — |
| `W2-NA-18` | W2-A | `Navarre_capital_gains_valuation` | — | — | 0 | 0 | — |
| `W2-NA-19` | W2-A | `Navarre_capital_gains_specifics` | — | — | 0 | 0 | — |
| `W2-NA-20` | W2-A | `Navarre_capital_gains_exemptions` | 17 | 17, 18 | 2 | 2 | — |
| `W2-NA-21` | W2-A | `Navarre_attribution_regime` | 04 | 04 | 1 | 1 | — |
| `W2-NA-22` | W2-A | `Navarre_transparency` | — | — | 0 | 0 | — |
| `W2-NA-23` | W2-A | `Navarre_collective_investment_and_image_rights` | — | — | 0 | 0 | — |
| `W2-NA-24` | W2-A | `Navarre_displaced_workers` | — | — | 0 | 0 | N-D-9 |
| `W2-NA-25` | W2-B | `Navarre_taxable_base_reductions` | 05 | 04, 05, 06, 07, 08, 10, 11, 12, 14, 15, 17, 18, 21 | 4 | 4 | N-D-10 |
| `W2-NA-26` | W2-B | `Navarre_scale` | 25 | 04, 05, 06, 07, 08, 10, 11, 12, 14, 15, 17, 18, 21, 25 | 5 | 5 | — |
| `W2-NA-27` | W2-B | `Navarre_housing_lease_deduction` | — | — | 0 | 4 | N-D-12 |
| `W2-NA-28` | W2-B | `Navarre_work_and_activity_deduction` | 08, 26 | 04, 05, 06, 07, 08, 10, 11, 12, 14, 15, 17, 18, 21, 25, 26 | 6 | 6 | N-D-13 |
| `W2-NA-29` | W2-B | `Navarre_unions_and_parties_deduction` | — | — | 0 | 4 | — |
| `W2-NA-30` | W2-B | `Navarre_personal_and_family_minimum_deduction` | — | — | 0 | 4 | N-D-16, N-D-17, N-D-28 |
| `W2-NA-31` | W2-B | `Navarre_care_deduction` | — | — | 0 | 4 | — |
| `W2-NA-32` | W2-B | `Navarre_employee_shareholding_deduction` | — | — | 0 | 4 | — |
| `W2-NA-33` | W2-B | `Navarre_energy_investment_deductions` | — | — | 0 | 4 | N-D-18 |
| `W2-NA-34` | W2-B | `Navarre_energy_efficiency_deduction` | — | — | 0 | 4 | — |
| `W2-NA-35` | W2-B | `Navarre_primary_residence_investment_deduction` | — | — | 0 | 4 | N-D-19 |
| `W2-NA-36` | W2-C | `Navarre_assisted_relative_deduction` | 45 | 45 | 1 | 8 | — |
| `W2-NA-37` | W2-C | `Navarre_deductions_limits` | 25, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36 | 04, 05, 06, 07, 08, 10, 11, 12, 14, 15, 17, 18, 21, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 45 | 7 | 9 | N-D-20, N-D-29 |
| `W2-NA-38` | W2-C | `Navarre_tax_liability` | 26, 37 | 04, 05, 06, 07, 08, 10, 11, 12, 14, 15, 17, 18, 21, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 45 | 8 | 10 | — |
| `W2-NA-39` | W2-C | `Navarre_double_taxation_deduction` | 25 | 04, 05, 06, 07, 08, 10, 11, 12, 14, 15, 17, 18, 21, 25 | 5 | 7 | N-D-21 |
| `W2-NA-40` | W2-C | `Navarre_pension_deductions` | — | — | 0 | 7 | N-D-22 |
| `W2-NA-41` | W2-C | `Navarre_energy_and_birth_deductions` | — | — | 0 | 7 | — |
| `W2-NA-42` | W2-C | `Navarre_housing_access_deductions` | — | — | 0 | 7 | N-D-24, N-D-25 |
| `W2-NA-43` | W2-C | `Navarre_family_unit` | — | — | 0 | 7 | N-D-26 |
| `W2-NA-44` | W2-C | `Navarre_joint_filing` | — | — | 0 | 7 | N-D-28 |
| `W2-NA-45` | W2-C | `Navarre_tax_period_and_imputation` | — | — | 0 | 7 | N-D-28 |

### Rondas

- **Ronda 0** (16): `W2-NA-01`, `W2-NA-02`, `W2-NA-03`, `W2-NA-04`, `W2-NA-07`, `W2-NA-09`, `W2-NA-10`, `W2-NA-11`, `W2-NA-13`, `W2-NA-14`, `W2-NA-16`, `W2-NA-18`, `W2-NA-19`, `W2-NA-22`, `W2-NA-23`, `W2-NA-24`
- **Ronda 1** (5): `W2-NA-06`, `W2-NA-12`, `W2-NA-15`, `W2-NA-17`, `W2-NA-21`
- **Ronda 2** (2): `W2-NA-08`, `W2-NA-20`
- **Ronda 3** (1): `W2-NA-05`
- **Ronda 4** (9): `W2-NA-25`, `W2-NA-27`, `W2-NA-29`, `W2-NA-30`, `W2-NA-31`, `W2-NA-32`, `W2-NA-33`, `W2-NA-34`, `W2-NA-35`
- **Ronda 5** (1): `W2-NA-26`
- **Ronda 6** (1): `W2-NA-28`
- **Ronda 7** (7): `W2-NA-39`, `W2-NA-40`, `W2-NA-41`, `W2-NA-42`, `W2-NA-43`, `W2-NA-44`, `W2-NA-45`
- **Ronda 8** (1): `W2-NA-36`
- **Ronda 9** (1): `W2-NA-37`
- **Ronda 10** (1): `W2-NA-38`

### Desbloqueo (hoy)

- Lanzables hoy (sin dependencias pendientes): 30
- Cerrables (sin duda alta abierta): 27
- Realmente desbloqueables (las dos cosas): 17

  - `W2-NA-01`
  - `W2-NA-02`
  - `W2-NA-04`
  - `W2-NA-07`
  - `W2-NA-09`
  - `W2-NA-11`
  - `W2-NA-13`
  - `W2-NA-16`
  - `W2-NA-18`
  - `W2-NA-19`
  - `W2-NA-22`
  - `W2-NA-23`
  - `W2-NA-29`
  - `W2-NA-31`
  - `W2-NA-32`
  - `W2-NA-34`
  - `W2-NA-41`

Recongelado necesario si se ratifica la lectura: `W2-NA-10`, `W2-NA-25`, `W2-NA-35`, `W2-NA-42`
````

## 4. Dependencias transitivas

- **30 tickets arrancan sin esperar a nadie**; los otros 15 esperan al menos una fusión.
- **Profundidad máxima 8**: la cadena más larga es `W2-NA-07 → 06 → 08 → 05 → 25 → 26 → 28 → 37 → 38`.
  `W2-NA-38` (`Navarre_tax_liability`) arrastra 27 tickets en su cierre y es el `closing_interface`
  del fragmento.
- **Los que más bloquean** si se retrasan: `W2-NA-07` y `W2-NA-18` (9 dependientes cada uno),
  `W2-NA-04`, `06`, `11` y `14` (8 cada uno). `07` (trabajo en especie), `18` (valoración de
  los incrementos), `04` (ámbito personal) y `06` (trabajo íntegro) son base de la renta: un fallo
  ahí se propaga a media Navarra.
- **11 rondas** con el `batch_order` congelado (§3). El lote `W2-C` empieza en la ronda 7 y el
  cierre (`W2-NA-38`) cae en la ronda 10.

## 5. Simulación reproducible

```bash
python3 scripts/qnext19_navarra_unblock.py --check              # invariantes (código 1 si falla)
python3 scripts/qnext19_navarra_unblock.py --scenario hoy        # matriz + listas (markdown)
python3 scripts/qnext19_navarra_unblock.py --scenario decision --json
```

La simulación lee el fragmento (solo lectura) y
`docs/reports/qnext19_navarra_decisiones_20261219.json`, que fija el SHA-256 del fragmento y la
clase de cada duda: si el Planner recongela el fragmento, `--check` falla en vez de dar una lista
vieja por buena. «Lanzable» = sin dependencias pendientes; «cerrable» = ninguna duda alta abierta la
alcanza (unión de la columna del ADR y del cruce por artículos); «realmente desbloqueable» = las dos.

| Escenario | Lanzables | Cerrables | Realmente desbloqueables |
| :--- | ---: | ---: | ---: |
| `hoy` | 30 | 27 | **17** |
| `texto` (se transcriben las 10 de texto) | 30 | 36 | 24 |
| `decision` (+ las 6 decisiones fechadas) | 30 | 42 | 28 |
| `ratificado` (+ las 3 fuentes) | 30 | 45 | 30 |

**Lista realmente desbloqueable hoy (17):** `W2-NA-01`, `02`, `04`, `07`, `09`, `11`, `13`, `16`,
`18`, `19`, `22`, `23`, `29`, `31`, `32`, `34`, `41`.

**18 tickets esperan una decisión** (no pueden pasar de `contratado` a `auditado`): `03`, `10`,
`14`, `15`, `24`, `25`, `27`, `28`, `30`, `33`, `35`, `37`, `39`, `40`, `42`, `43`, `44`, `45`.
La columna del ADR solo alcanza 16; el cruce por artículos añade `W2-NA-14` (el 34.6 es suyo, no
solo del 15) y `W2-NA-44` (la regla 4.ª del art. 75 es suya). Sin ese cruce, dos tickets se
cerrarían con una duda viva.

**Recongelado necesario** si se ratifica la lectura propuesta: `W2-NA-10` (N-D-4), `W2-NA-25`
(N-D-10), `W2-NA-35` (N-D-19) y `W2-NA-42` (N-D-25). Son los cuatro que cambian un campo o un
parámetro de la `catala-metadata`; el resto se decide dentro del módulo.

## 6. Las 6 dudas que exigen decisión

### N-D-4 · art. 25.2, 25.3 y DA 30 · `W2-NA-10`

**Texto.** «a) Un 70 por ciento, cuando proceda del arrendamiento de viviendas intermediado…»
(`sources/ccaa/2026/navarra/BON-n-2008-90013.md:827`); «El porcentaje … será el 90 por ciento
cuando el contrato … recaiga sobre viviendas situadas en una zona de mercado residencial
tensionado» (`:829`); «b) Un 50 por ciento, cuando la vivienda esté situada en una zona de mercado
residencial tensionado y el rendimiento proceda del arrendamiento con destino a vivienda
permanente…» (`:831`); el 30 % y el tope de 300.000 euros, en el 25.3 (`:837`).

**Dato que faltaba.** La DA 30 suspende el 90 % y el 50 % «hasta el periodo impositivo en que estén
declaradas y publicadas las zonas de mercado residencial tensionado» (`:3919`). Navarra declaró 21
municipios y la declaración está publicada: Resolución de 28 de julio de 2025
([BOE-A-2025-15728](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-15728), verificado hoy) y
nota del Gobierno de Navarra
(https://www.navarra.es/es/-/nota-prensa/navarra-declara-oficialmente-21-municipios-como-zona-de-mercado-tensionado).
La suspensión está levantada: en 2026 el 90 % y el 50 % se aplican donde la vivienda esté en zona
declarada.

**Lecturas.** (i) Cascada: 90 % y después el 50 % del resto, que dejaría el rendimiento al 5 %.
(ii) Alternativas: a) y b) son supuestos distintos y excluyentes.

**Propuesta.** Alternativas. a) exige intermediación por la sociedad pública; b) exige vivienda
permanente en zona tensionada y **no** exige intermediación. Regla: intermediado y tensionado → 90 %
(a), que es la regla especial; tensionado sin intermediación → 50 % (b); intermediado sin tensión →
70 % (a). Después, el 30 % del 25.3 sobre el neto positivo, con el tope de 300.000 euros medido
sobre rendimientos íntegros. La cascada no se sostiene: el texto no prevé acumulación y el 25.3 dice
«una vez aplicada … la reducción del apartado anterior» (singular).

**Efecto.** Recongelar `W2-NA-10` con un booleano `housing_in_tensioned_zone` (hecho del llamador) y
el selector del supuesto; el porcentaje no se codifica como constante libre.

**Pruebas.** Frontera del tope en 299.999,99 / 300.000,00 / 300.000,01; los tres supuestos; la
concurrencia (intermediado + tensionado) que debe dar una reducción del 90 % y no una cascada que
deje el rendimiento al 5 %; y `tensioned = false` con intermediación → 70 %.

### N-D-6 · arts. 34.6, 36.A).3 y 36.B).4 · `W2-NA-14` y `W2-NA-15`

**Texto.** El 30 % del 34.6 («se reducirán en un 30 por 100», `:1097`) y el tope de 300.000 euros
sobre «los rendimientos íntegros» (`:1099`); el 5 % de la simplificada «del rendimiento neto
positivo calculado … según el apartado A).2» (`:1171`); el 10 %, 35 % y 45 % de la especial «del
rendimiento neto positivo … según el apartado B).3» (`:1195`).

**Lecturas.** (i) El 34.6 va antes (reduce el neto y el 5/10/35/45 se aplica sobre el neto ya
reducido). (ii) Son reducciones alternativas que compiten por el mismo neto.

**Propuesta.** (i). El 36.A).2 y el B).3 se calculan «según las normas de los artículos 34 y 35»
(`:1165`, `:1189`), así que el 34.6 ya está dentro del neto antes de la reducción del 36. En la
especial, las letras b) y c) del B).4 son supuestos por actividad («tratándose de…»), no sumandos:
el transporte por carretera aplica el 45 % y no el 10 % más el 45 %. El tope de 300.000 euros se
mide sobre rendimientos íntegros del periodo de generación, no sobre el neto.

**Efecto.** Sin cambio de metadata: la prelación vive en el módulo.

**Pruebas.** Frontera de 300.000 sobre íntegros; 45 % frente a 10 % en transporte; 35 % en agrícola;
un caso sin 34.6 para comprobar que el 5 % se aplica igual.

### N-D-17 · art. 62.9.b).b’).2.º · `W2-NA-30`

**Texto.** El incremento del 40 % «del importe de la deducción del ordinal 1.º) que corresponda a
cada sujeto pasivo» (`:2372`); el ordinal 1.º) incluye las cuantías por hijo y, «Además, por cada
descendiente menor de tres años o adoptado … 644 euros anuales» (`:2366`).

**Lecturas.** (i) La base del 40 % incluye el complemento de 644/1.170 euros, porque está dentro del
ordinal 1.º). (ii) Solo las cuantías por hijo (lectura congelada por el Planner).

**Propuesta.** (i), que es la literal. La duda del ADR dice que el texto es explícito y el Planner,
aun así, excluye el complemento: esa exclusión no tiene apoyo en el texto. Diferencia: 40 % × 644 =
257,60 euros por descendiente menor de tres años, y 40 % × 1.170 = 468,00 en adopción internacional.

**Efecto.** No cambia la metadata; sí el resultado. Si el revisor prefiere (ii), hay que escribirlo
como excepción expresa en el ADR, no dejarlo implícito.

**Pruebas.** Fronteras de la escala del ordinal 2.º en 20.000 / 20.000,01 / 30.000 euros; caso con
menor de tres años (257,60 de diferencia); caso con adopción internacional (468,00).

### N-D-20 · art. 64.1 · `W2-NA-37`

**Texto.** «La suma de las bases de deducciones … no podrán exceder del 25 por 100 de la base
liquidable del sujeto pasivo» (`:2622`). El art. 57 llama a la otra mitad «base liquidable especial
del ahorro» (`:2169`) y el 75.2 suma «las bases liquidables de todos los miembros» (`:3058`).

**Lecturas.** (i) General + especial del ahorro. (ii) Solo la general.

**Propuesta.** (i). «La base liquidable del sujeto pasivo», sin adjetivo, es la magnitud agregada: el
legislador llama «especial del ahorro» a la otra cuando quiere distinguirla, y el 64.5 usa «rentas»
agregadas para el mismo tipo de comprobación. Es también la lectura del art. 69.1 LIRPF, con
idéntica dicción.

**Efecto.** Sin cambio de metadata.

**Pruebas.** 25 % de (general + ahorro) frente a solo general; frontera exacta en el 25 %; base
negativa (no hay límite que aplicar, `$0` de minoración).

### N-D-21 · art. 67.2 · `W2-NA-39`

**Texto.** «el tipo medio efectivo de gravamen será el resultado de multiplicar por 100 el cociente
obtenido de dividir la cuota líquida por la base liquidable. A tal fin se deberá diferenciar el tipo
… que corresponda a la parte general … y el que corresponda a la parte especial del ahorro»
(`:2694`). La cuota líquida es la del art. 61, «practicando en la íntegra las deducciones … del
artículo siguiente» (`:2264`), y la deducción del 67 se resta en la cuota diferencial (art. 66.a).

**Lecturas.** (i) Cuota líquida del art. 61, es decir, **antes** del propio 67 (la definición legal
la excluye: el 67 es cuota diferencial). (ii) Cuota líquida después de todas las deducciones, que es
circular.

**Propuesta.** (i), con el reparto por partes que ya usa el módulo estatal
(`src/lirpf/2026/differential_deductions.catala_en.md:140-146`): cuota líquida total × (cuota
íntegra de la parte ÷ cuota íntegra total) ÷ base liquidable de la parte × 100; se devuelve la
fracción en [0, 1] con cuatro decimales y `Absent` cuando la base o la cuota íntegra total son cero
(ADR 003 §3.e.4). Reproduce el art. 80.2 LIRPF, ya modelado en la Oleada 1.

**Efecto.** Sin cambio de metadata; queda escrito que la fuente es el 61 y no el 66.

**Pruebas.** Base cero → `Absent`; cuota íntegra total cero → `Absent`; 17,1087 % → 17,10 %
(truncamiento, ADR 003 §3.e.1); un caso con rentas en el extranjero en las dos partes.

### N-D-26 · art. 71.1.b) y DA 2 · `W2-NA-43`

**Texto.** «La integrada por una pareja estable, según su legislación específica…» (`:2990`). La DA 2
(«Equiparación de las parejas estables a los cónyuges», `:3446`) está **derogada** por el art. 1.19
de la Ley Foral 17/2025 ([BOE-A-2026-3910](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-3910)).
La nota de consolidación no le pone efectos propios, de modo que rige desde la entrada en vigor de la
ley (2026), y el 71.1.b) sigue reconociendo la unidad familiar de pareja estable.

**Lecturas.** (i) La pareja estable sigue siendo unidad familiar y, además, se equipara a los
cónyuges en toda la ley. (ii) Sigue siendo unidad familiar del 71.1.b), pero la equiparación general
desaparece con la DA 2.

**Propuesta.** (ii). El 71.1.b) no se ha tocado: la pareja estable forma unidad familiar y puede
optar por la tributación conjunta del 71, pero las deducciones que la ley reserva al «cónyuge» ya no
se extienden por analogía. El llamador aporta el estado civil resuelto (lectura congelada) y la
norma de parejas estables de Navarra (LF 6/2000) se fija en `sources/` si se quiere modelar la
acreditación.

**Efecto.** Sin cambio de metadata; sí una nota del 2026 en el módulo.

**Pruebas.** Unidad familiar de pareja estable con y sin hijos; opción conjunta; que una deducción
«del cónyuge» no se aplique a la pareja estable por la DA 2 derogada.

## 7. Las 3 dudas que esperan una fuente

### N-D-19 · DT 15, DA 33 y DA 35 · `W2-NA-35`

La DA 33 (`:3943`) y la DA 35 (`:3963`) dicen que los porcentajes de las letras a) y g) del 62.1
«se incrementarán en cinco puntos porcentuales y pasarán a ser, respectivamente, el 20 por 100, el 23
por 100 y el 35 por 100». De ahí se deduce la base: **15 %, 18 % y 30 %**, no «15 %, 20 % y 23 %»
como escribe el ADR: es una errata de transcripción. La DT 15 fija la base máxima de 7.000 euros
individual y 15.000 conjunta (`:4817`).

Lo que sigue faltando es el **contenido** de las letras a) y g) del 62.1 a 31-12-2012: el 62.1 está
derogado (`:2268`) y la instantánea fijada no conserva su redacción. Propuesta: fijar la redacción
consolidada a 31-12-2012 con el procedimiento del ADR 008 (`scripts/fetch_norm.sh --add`, BON
consolidado) y recongelar el ticket con los tres porcentajes y el reparto por letra. Mientras no
esté, el 18 % y el 30 % no se pueden asignar con seguridad a la letra g).

### N-D-25 · art. 68 quinquies.C.10 · `W2-NA-42`

El C.10 habilita a la persona titular del departamento de vivienda a modificar «los porcentajes,
cuantías y plazos» y los requisitos de ingresos (`:2926`). La instantánea fijada (2026-04-20) dice
que el mínimo de ingresos para la emancipación son 3.000 euros (`:2892`). Una referencia secundaria
sitúa en el BON nº 185, de 17 de septiembre de 2026
(https://bon.navarra.es/es/inicio/-/sumario/2026/185) una **Orden Foral 187/2026** que elevaría ese
mínimo a 5.000 euros. **No he podido leer el anuncio** —el BON sirve el sumario por JavaScript y la
petición HTTP no trae el texto—, así que eso queda como indicio, no como hecho: la nota de un
despacho comercial que atribuye el cambio a la Ley Foral 17/2025 no casa con el texto consolidado,
que mantiene 3.000 euros, y la prensa no es fuente en Quod.

Propuesta: fijar la Orden Foral 187/2026 y el consolidado posterior, y recongelar `W2-NA-42` con los
parámetros vigentes en 2026 (23-35 años, 50 %/60 %, 280/340/360/220 euros mensuales, 22.000/33.000
de rentas y el mínimo de ingresos que resulte). Sin esa fuente, el ticket no se puede cerrar: sus
cifras pueden estar ya derogadas.

### N-D-29 · arts. 62.3, 62.4 y 64.2 · sin ticket

El 62.3 remite a la normativa del Impuesto sobre Sociedades y el 62.4 al Texto Refundido de
mecenazgo (DFL 2/2023). No se modelan: sus porcentajes viven en normas que no están en `sources/`.
La LFIS 26/2016 sí tiene texto consolidado oficial
([BOE-A-2017-2356](https://www.boe.es/buscar/act.php?id=BOE-A-2017-2356), verificado hoy) y podría
fijarse; el DFL 2/2023 de mecenazgo hay que localizarlo en el BON. Propuesta: fijar las dos o dejar
la exclusión escrita en el ADR con el llamador aportando las bases ya calculadas. No recongela
ningún ticket, pero el 64.1 y el 64.2 no pueden dar el tope del 25 % sin saber si esas bases entran.

## 8. Las 10 dudas que se cierran con el texto fijado

| Duda | Ticket (columna del ADR) | Cita (línea del BON fijado) | Lectura que se propone |
| :--- | :--- | :--- | :--- |
| N-D-2 | `W2-NA-03` | art. 9, `:483` | Remisión sin aritmética propia: el valor normal de mercado entra como `input` (convención §4.2 del fragmento). |
| N-D-9 | `W2-NA-24` | art. 52 ter.1, `:1917` | Se modelan aplicabilidad y límites del 15 % y del 30 %; la cuota es del IRNR, fuera de la Oleada 2. |
| N-D-10 | `W2-NA-25` | 55.1.6.º, `:2100`; TR de planes, `sources/aux/2026/BOE-A-2002-24252.md:210` | El art. 5.3 del TR **sí está fijado** y sus cifras (1.500, 8.500, 4.250) son las que ya trae el texto foral: el `input` del llamador sobra. Recongela `W2-NA-25`. |
| N-D-12 | `W2-NA-27` | 62.2, `:2278` | El 20 % es sustitutivo: «Esta deducción será del 20 por 100 … cumpliendo los anteriores requisitos». |
| N-D-13 | `W2-NA-28` | 62.5.1.º final y 62.5.3.º, `:2304` y `:2308` | El tope del ordinal 3.º se aplica sobre el importe del apartado 5 ya incrementado; la escala del 59.1 (`:2183`) se aplica a rendimientos netos del trabajo, sin ajustar por discapacidad. |
| N-D-16 | `W2-NA-30` | 62.9.b) párrafo final, `:2388` | Primero la prelación por grado (con el booleano del IPREM), después el reparto por partes iguales entre los sujetos pasivos con derecho; el incremento del 40 % no se prorratea. |
| N-D-18 | `W2-NA-33` | 62.12.d), `:2482`; 62.12.a).2.º, `:2472` | Los incrementos se acumulan («podrá incrementarse … en los siguientes supuestos») con el único tope del 30 %; si el CTE obliga, la base se compone con el 70 % del coste antes del porcentaje. |
| N-D-22 | `W2-NA-40` | 68.C).1, `:2762` | El exceso se mide con la propia deducción, luego `D = max(0, min(D0, límite − rentas))`: es la única solución de la ecuación y garantiza el límite. |
| N-D-24 | `W2-NA-42` | 68 quinquies.C.7, `:2920` | Se divide el 50 % de la renta mensual o el tope de 280 euros entre todos los titulares, cumplan o no los requisitos; el reparto es mensual y previo a la comprobación individual. |
| N-D-28 | `W2-NA-45` | 77.6, `:3102`; 75 regla 4.ª, `:3062` | Solo se prorratean por días los mínimos familiares del 62.9.b); en conjunta se computan íntegros; el mínimo personal y el incremento de 668 euros no se prorratean. |

El cruce por artículos de §5 añade `W2-NA-30` (N-D-28) y `W2-NA-44` (N-D-28, por la regla 4.ª
del art. 75), que no están en la columna del ADR. Las diez se cierran **transcribiendo** la lectura,
sin decisión nueva: el ADR gana un apartado fechado por cada una y el `needs_adr` puede pasar a
`false`. La única que además recongela es N-D-10, porque quita un `input`.

## 9. Correcciones que salen del contraste

1. **N-D-10: la premisa del ADR es falsa.** El art. 5.3 del TR de planes de pensiones está fijado
   (`sources/aux/2026/BOE-A-2002-24252.md`, entrada `RDL_1_2002_PLANES_PENSIONES`) y sus límites
   coinciden con los del 55.1.6.º. No hace falta ninguna fuente nueva; sobra un `input`.
2. **N-D-19: errata de cifras.** El ADR escribe «15 %, 20 % y 23 %»; la DA 33 y la DA 35 dan
   20/23/35, luego la base es 15/18/30.
3. **N-D-4: la DA 30 ya no suspende nada.** La declaración de 21 municipios navarros está publicada
   en el BOE (BOE-A-2025-15728); el modelo de 2026 no puede seguir asumiendo la suspensión.
4. **N-D-25: la instantánea puede haberse quedado corta.** El BON de 17 de septiembre de 2026
   publica una orden foral que, según referencias secundarias, mueve un parámetro del 68 quinquies;
   el texto fijado es de abril y no la recoge.
5. **El cruce duda → ticket del ADR no es completo.** Cinco dudas alcanzan más tickets por su
   articulado: N-D-1 (+`41`), N-D-6 (+`14`), N-D-15 (+`36`), N-D-28 (+`30`) y N-D-29 (+`37`). Con la
   columna del ADR sola, `W2-NA-14` y `W2-NA-44` se cerrarían con una duda alta viva.
6. **La prensa no es fuente.** Un medio comercial afirma que el mínimo de la deducción por
   emancipación pasó a 5.000 euros «por la Ley Foral 17/2025»; el texto consolidado que cita esa ley
   mantiene 3.000 euros. La discrepancia solo se resuelve fijando el BON.

## 10. Pruebas

| Prueba | Comando | Resultado |
| :--- | :--- | :--- |
| Invariantes de la simulación | `python3 scripts/qnext19_navarra_unblock.py --check` | OK: 45 tickets, 30 dudas, 11 rondas, sin ciclos |
| Tests del simulador | `python3 -m unittest scripts.tests.test_qnext19_navarra_unblock` | 25 tests OK |
| Puerta del repo | `python3 scripts/check_repo.py` | OK en 58 s, 152 avisos (todos anteriores a este cambio; ninguno del informe, el script ni los tests) |

Los tests cubren: el guarda de variantes (`52` no cubre `52 ter`), el cierre transitivo, la
profundidad, las rondas con `batch_order`, la detección de ciclos y de dependencias de lote
posterior, los cuatro escenarios, la huella del fragmento, la lista de recongelado y las
discrepancias del cruce. Los del repo sintético usan un fragmento de cuatro tickets; los del
repo real fijan los números del informe (45, 30, 19, 17/24/28/30).

## 11. Pendientes y lo que no se ha hecho

- **No se ha sembrado** el fragmento, ni recongelado, ni cableado ningún ticket: no hay
  `src/ccaa/2026/navarra/` en esta rama.
- **No se ha firmado** ninguna entrada del ADR-2C: sigue en borrador y este informe solo propone.
- **No se ha ejecutado `clerk typecheck`/`clerk test`**: no hay módulos de Navarra que compilar y
  sería el proceso pesado del turno; la puerta ejecutada es `check_repo.py`.
- **Pendiente de decisión humana:** ratificar las 6 decisiones, transcribir las 10 de texto, fijar
  la redacción de 2012 (N-D-19), la Orden Foral 187/2026 (N-D-25) y las dos normas de N-D-29.
- **Pendiente de fuente:** la LF 6/2000 de parejas estables de Navarra, si se quiere modelar la
  acreditación en `W2-NA-43`.
- **No se ha tocado** `main`, `staging`, la cola real, credenciales ni servicios; sin `force` y sin
  publicar PR.
