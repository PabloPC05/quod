# ADR-037: Duda del Oracle de `W1-07` — en 2026 los límites del art. 31.1.3.ª son los de la disposición transitoria trigésimo segunda, no los del cuerpo del artículo

- **Fecha:** 2026-12-14
- **Estado:** Propuesto — duda del Oracle de `W1-07` con `needs_adr: true` y severidad `alta`. La
  resuelve el Planner congelando la cuantía en el ticket, o el Integrador si decide que el módulo
  no está atado al período impositivo 2026. Mientras siga abierta,
  `python3 scripts/collect_reports.py --strict` no cierra el ticket (`AGENTS.md` §3 y §5.6).
- **Ámbito:** LIRPF art. 31.1.3.ª, letra b) —párrafo primero, letra a’), y párrafo segundo— y letra
  c), y disposición transitoria trigésimo segunda; RIRPF art. 32.2.a) y b). Solo las **cuantías** de
  los cuatro límites de volumen. No se reabre la enumeración de causas, ni la interfaz, ni la salida
  de `ObjectiveEstimationLimits`, ni el ámbito de actividades de la disposición adicional 36.ª.
- **Fuentes:**
  - LIRPF (`legalize-es`), fijada en `sources/MANIFEST.json` como `LIRPF_35_2006`:
    `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, BOE-A-2006-20764, commit
    `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
    `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`, comprobada con
    `sha256sum`. Las citas se dan por línea: art. 31 en `:1208`, norma 3.ª en `:1216`, letra a) en
    `:1218`, letra b) a’) en `:1222`, párrafo segundo en `:1226`, letra b’) en `:1228`, letra c) en
    `:1240`, letra d) en `:1246`; disposición transitoria trigésimo segunda en `:5948`, con los
    párrafos en `:5950` y `:5952` y la nota de la última modificación en `:5954`; disposición
    adicional trigésimo sexta en `:4852`.
  - Instantánea `LIRPF_35_2006_PRE2027_A`:
    `sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`, commit
    `dd330ae0614f9cf0baed9f67923437b00efbd706`, SHA-256
    `f6d1505b2ae6a5e41e192c1824e4ac5860247191a06f9beb6032662c1d2daee2`. Se usa solo para
    comprobar que ni el art. 31 ni la disposición transitoria 32.ª cambian con efectos 1 de enero de
    2027: el `diff` de los dos preceptos entre la redacción fijada y la instantánea es **vacío**, y
    el campo `use_for` del `MANIFEST` acota la reforma de 2027 a los arts. 24, 85.1, 101.11 y a la
    disposición adicional 61.ª, que no son de este módulo.
  - RIRPF (`legalize-es`), fijado como `RIRPF_439_2007`:
    `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`, BOE-A-2007-6820, commit
    `d21982c4b567d6ec3694c18ed93c3e5fbf1ad76d`, SHA-256
    `475b41ff1678c27a334e833ac2afcb607addb961c059aa5b2d6eb177bd3b48d6`, comprobada con
    `sha256sum`. El art. 32.2 repite las cuantías del cuerpo del art. 31 —letra a) en `:1055`, sus
    letras a’) y b’) en `:1057` y `:1063`, el párrafo segundo en `:1061`, y la letra b) de compras en
    `:1075`—, y es la norma que el Planner cita en el ticket; su `reason` en el `MANIFEST` acota la
    reforma de 2027 a los arts. 85, 109.2 y 110.5.
  - `docs/WAVE1_BACKLOG.json`, ticket `W1-07`: la lista `boundary_thresholds` y la ausencia de
    `catala-metadata` congelada (esa congelación es de la Oleada 2, `AGENTS.md` §5.1).
  - `docs/ADR/003-convenciones-de-modelado.md` §1.1 y §1.2 (desigualdad estricta y fronteras de
    `money`), §4.2 (lo que no está en `sources/` lo aporta el llamador) y §4.4 (precondiciones del
    llamador).
  - `docs/COVERAGE.md`: `W1-07` figura como `auditado`, no como `validado_aeat`.
  - El test nuevo del Oracle, `src/lirpf/tests/test_business_objective_and_reductions_oracle.catala_en.md`,
    escrito **sin** leer el módulo ni los tests del Coder (`AGENTS.md` §2 y §5.2).

### 1. La duda que escala el Oracle de `W1-07`

El módulo no recibe el período impositivo entre sus entradas: el scope `ObjectiveEstimationLimits`
toma cuatro importes del año inmediato anterior y cinco booleanos, y devuelve un booleano. Sus
cuatro umbrales son, por tanto, constantes del módulo, y el ticket no dice de qué ejercicio. Las
dos lecturas posibles dan resultados distintos en una banda de 100.000 euros en tres de los cuatro
límites:

| Límite | Cuerpo del art. 31.1.3.ª | Disposición transitoria 32.ª |
| :--- | ---: | ---: |
| Rendimientos íntegros no agrícolas | 150.000 | 250.000 |
| Facturación a empresarios y profesionales | 75.000 | 125.000 |
| Compras en bienes y servicios | 150.000 | 250.000 |
| Rendimientos íntegros agrícolas, ganaderos y forestales | 250.000 | 250.000 (no la menciona) |

La lista `boundary_thresholds` de `W1-07` en `docs/WAVE1_BACKLOG.json` recoge `$75,000.00`,
`$150,000.00`, `$250,000.00`, `$300,000.00`, `$100,000.00`, `$19,747.50`, `$14,047.50` y
`$6,500.00`; los tres primeros son las cuantías del cuerpo del art. 31 y los cuatro últimos
pertenecen al otro scope del ticket, `BusinessIncomeReductions` (art. 32). Ninguno de los tres
primeros es la cuantía que la LIRPF fija para el ejercicio 2026.

### 2. El texto que la decide

Art. 31.1.3.ª, letra b) (LIRPF `:1222` a `:1238`):

> «b) Que el volumen de rendimientos íntegros en el año inmediato anterior supere cualquiera de los siguientes importes:
>
> a´) Para el conjunto de sus actividades económicas, excepto las agrícolas, ganaderas y forestales, 150.000 euros anuales. […]
>
> Sin perjuicio del límite anterior, el método de estimación objetiva no podrá aplicarse cuando el volumen de los rendimientos íntegros del año inmediato anterior que corresponda a operaciones por las que estén obligados a expedir factura cuando el destinatario sea un empresario o profesional que actúe como tal, […] supere 75.000 euros anuales.
>
> b´) Para el conjunto de sus actividades agrícolas, ganaderas y forestales, 250.000 euros anuales.»

Art. 31.1.3.ª, letra c) (LIRPF `:1240`):

> «c) Que el volumen de las compras en bienes y servicios, excluidas las adquisiciones de inmovilizado, en el ejercicio anterior supere la cantidad de 150.000 euros anuales.»

Disposición transitoria trigésimo segunda (LIRPF `:5948` a `:5952`), en la redacción con efectos
desde 1 de enero de 2026 (art. 2.3 del Real Decreto-ley 43/2026, de 24 de noviembre, nota de
`:5954`):

> «Para los ejercicios 2016 a 2027, ambos inclusive, las magnitudes de 150.000 y 75.000 euros a que se refiere el apartado a’) de la letra b) de la norma 3.ª del apartado 1 del artículo 31 de esta Ley, quedan fijadas en 250.000 y 125.000 euros, respectivamente.
>
> Asimismo, para dichos ejercicios, la magnitud de 150.000 euros a que se refiere la letra c) de la norma 3.ª del apartado 1 del artículo 31 de esta Ley, queda fijada en 250.000 euros.»

### 3. Por qué la transitoria rige en 2026 y no es una nota de otro ejercicio

1. **La disposición transitoria nombra el ejercicio 2026 por sus dos extremos:** «los ejercicios
   2016 a 2027, ambos inclusive». No hay que interpretar para qué años quiere el legislador: el
   2026 está dentro del intervalo, y la norma no distingue dentro de él.
2. **La redacción vigente es la que se fija en `sources/`.** La nota de `:5954` atribuye la última
   modificación al art. 2.3 del Real Decreto-ley 43/2026, con efectos desde el 1 de enero de 2026, y
   el texto consolidado que se ha fijado es el que la incorpora. Las notas de las modificaciones
   anteriores —Real Decreto-ley 2/2026, Real Decreto-ley 16/2025, Real Decreto-ley 9/2024, Real
   Decreto-ley 8/2023, Ley 31/2022, Ley 22/2021, Ley 11/2020, Real Decreto-ley 18/2019, Real
   Decreto-ley 27/2018, Real Decreto-ley 20/2017 y Ley 48/2015— son la historia de una prórroga que
   no se ha interrumpido: ninguna deja el cuerpo del art. 31 como límite operativo de un ejercicio
   posterior a 2015. La Resolución de 26 de febrero de 2026 que derogó el Real Decreto-ley 2/2026
   no revivió las cuantías del cuerpo, porque la prórroga ya venía de antes y el Real Decreto-ley
   43/2026 volvió a fijarla.
3. **El reglamento no añade nada propio.** El art. 32.2 RIRPF transcribe las cuantías del cuerpo
   del art. 31 «de acuerdo con lo dispuesto en el artículo 31 de la Ley del Impuesto»; es una
   remisión, de modo que cuando la ley desplaza la magnitud, el reglamento se lee con la magnitud
   desplazada. El art. 34.1 RIRPF confirma que la exclusión se produce por «la concurrencia de
   cualquiera de las circunstancias establecidas en el artículo 32.2».
4. **La reforma de 2027 no toca estos preceptos.** El `diff` del art. 31 y de la disposición
   transitoria 32.ª entre la redacción fijada y la instantánea `pre2027` es vacío, así que la
   cuantía no depende de qué instantánea se use: es la misma en las dos.

### 4. Qué congela el Oracle

El test `src/lirpf/tests/test_business_objective_and_reductions_oracle.catala_en.md` de esta misma
rama congela la lectura de la norma fijada, con 578 escenarios:

| Límite | Cuantía congelada | Fronteras probadas |
| :--- | ---: | :--- |
| `prior_year_non_agricultural_gross_income` | `$250,000.00` | `$249,999.99`, `$250,000.00`, `$250,000.01` |
| `prior_year_invoiced_to_business_customers_income` | `$125,000.00` | `$124,999.99`, `$125,000.00`, `$125,000.01` |
| `prior_year_agricultural_gross_income` | `$250,000.00` | `$249,999.99`, `$250,000.00`, `$250,000.01` |
| `prior_year_purchases_volume` | `$250,000.00` | `$249,999.99`, `$250,000.00`, `$250,000.01` |

Además, seis casos de su §8 prueban expresamente importes que el cuerpo del artículo excluiría y
que la transitoria no excluye (`$150,000.00` y `$150,000.01` no agrícolas, `$75,000.01` y
`$100,000.00` de facturación a empresarios, `$150,000.01` y `$200,000.00` de compras), esperando
`objective_estimation_applies = true`. Son los seis que distinguen una lectura de la otra, y no se
ajustan a la implementación: si fallan, se escalan.

### 5. Alternativas rechazadas

1. **Congelar las cuantías del cuerpo del artículo** (150.000 / 75.000 / 150.000). Se rechaza porque
   aplicaría a 2026 un límite que la LIRPF tiene desplazado desde 2016 para todo el intervalo
   2016-2027, y produciría exclusiones que la AEAT no practica.
2. **Añadir una entrada de período impositivo al scope para que el llamador elija la escala.** Se
   rechaza desde el Oracle: la interfaz está congelada por el Planner y este rol no la reabre
   (`AGENTS.md` §2, fase 4). Si el Integrador quiere un módulo reutilizable entre ejercicios, es una
   decisión de spec que necesita su propio ADR y una recongelación del ticket.
3. **Retirar los seis casos de la banda disputada** para que el test no dependa de la elección,
   como se hizo en el ADR 035 §1. Se rechaza porque aquí la elección no es semántica sino
   aritmética: los dos valores están en el texto y el que rige en 2026 se puede decidir leyendo la
   disposición transitoria. Retirarlos dejaría el punto ciego.
4. **Inventar un umbral intermedio o prorratear por meses.** Se rechaza: ni el art. 31 ni la
   transitoria prorratean los límites de volumen, y el texto solo eleva al año el volumen cuando la
   actividad se inició en el año anterior.

### 6. Consecuencias por rol

1. **Planner.** Congela en `W1-07` las cuatro cuantías de §4 y sustituye en `boundary_thresholds`
   las tres cifras del cuerpo por las de la transitoria, o deja constancia escrita de que el módulo
   implementa el ejercicio 2026 con la escala de la disposición transitoria 32.ª. Hoy el ticket no
   lo dice, y por eso la duda bloquea el cierre.
2. **Coder.** Los cuatro umbrales del módulo son 250.000, 125.000, 250.000 y 250.000 euros. Si el
   módulo se escribió con las cuantías del cuerpo, es un cambio de cuatro constantes y de sus
   comentarios de contrato; no toca la enumeración de causas ni la salida.
3. **Oracle.** No rehace ningún caso: los 578 escenarios ya aplican esta lectura y los seis de §8
   son los que la vigilan. Cita este ADR y el recuento de la ejecución ciega al cerrar su duda.
4. **Auditor.** Comprueba que no queda ninguna constante 150.000 / 75.000 en el módulo que no sea
   la del art. 31 citada como desplazada, y que el comentario de contrato de las cuatro entradas
   nombra la disposición transitoria 32.ª y el ejercicio.
5. **Integrador.** No fusiona antes del cruce ciego con la rama del Coder (`AGENTS.md` §5.13) y no
   cierra la tanda con la duda abierta: `collect_reports.py --strict` la marca.

### 7. Riesgo asumido

La lectura se apoya en una disposición transitoria prorrogada por normas de vigencia anual, y su
historia —con un Real Decreto-ley derogado por resolución del Congreso y una modificación posterior
del mismo artículo— admite que un ejercicio futuro quede fuera del intervalo. Dentro de 2026 no hay
holgura: el intervalo está expresado y la instantánea fijada lo contiene. Si una Orden ministerial
de desarrollo del método para 2026 fijara otra cosa, la Orden no podría desplazar una disposición
transitoria de la ley y este ADR se enmendaría con la Orden delante; `AGENTS.md` §4 no incluye las
Órdenes de módulos entre las fuentes fijadas, así que hoy no se han consultado y el ADR no las
invoca.

### 8. Artefactos de esta rama y por qué el cierre del Oracle no se deposita

La rama `audit/objective-oracle-20261214` lleva dos artefactos y ningún cambio de implementación ni
de configuración compartida:

1. `src/lirpf/tests/test_business_objective_and_reductions_oracle.catala_en.md`, 578 escenarios
   deducidos del texto fijado sin leer el módulo ni los tests del Coder.
2. Este ADR.

El cierre `docs/ticket_reports/W1-07__oracle.json` se ha preparado y **no** se ha dejado en la rama:
`collect_reports.py --strict` —y `check_repo.py`, que lo ejecuta— rechaza un cierre con
comprobaciones en estado `fail` o con una duda de severidad `alta`, y la ejecución ciega de esta
base tiene 551 escenarios en rojo sobre 578 por las dos causas que detalla el propio test en su
§9.1 —una de ellas, la de los límites de este ADR, y la otra el conflicto de consecuencias cuando
concurren dos o más causas—. El contenido
del cierre va en el cuerpo de la PR y lo deposita quien lo cierre con la base corregida; depositar
un cierre en rojo habría puesto la puerta del repo en rojo para todas las ramas a cambio de nada.

No hace falta tocar `clerk.toml`: el target `lirpf_2026` declara `tests = ["src/core/tests/",
"src/lirpf/tests/"]`, así que el fichero nuevo entra por directorio. No se ha tocado `main`,
`docs/PLAN.md`, `docs/WAVE1_BACKLOG.json`, `docs/COVERAGE.md` ni la programación de la flota, y no
se ha abierto el módulo, sus tests ni la rama del Coder.
