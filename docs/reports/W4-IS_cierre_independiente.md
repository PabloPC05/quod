# Cierre independiente de `W4-IS-02`, `W4-IS-04`, `W4-IS-05` y `W4-IS-06` respecto de `W4-IS-07`

Estado: **auditoría de evidencia, sin cambio de estado en esta PR**. Este documento responde a una sola
pregunta: ¿qué módulos del Impuesto sobre Sociedades pueden cerrarse por la evidencia histórica que ya
tienen, sin esperar a que `W4-IS-07` (base imponible) esté cerrado? No abre tickets, no mueve ninguna fila
de `docs/COVERAGE.md` y no declara validado nada.

Base: `origin/main` `f1f4ead0`. Módulos auditados: `W4-IS-02` (`Lis_provisions`), `W4-IS-04`
(`Lis_related_party_transactions`), `W4-IS-05` (`Lis_loss_offset`) y `W4-IS-06` (`Lis_tax_rate`).

## 1. Método

Por módulo: (a) cuerpo Catala contra `sources/lis_27_2014/2026/BOE-A-2014-12328.md` y el ADR que fija la
decisión; (b) los dos ficheros de test (`#[test]`, sin relleno); (c) los tres cierres JSON de
`docs/ticket_reports/`; (d) la fila de `docs/COVERAGE.md`; (e) las dudas abiertas de
`docs/wave4_backlog/sociedades.json` que la puerta del repo mira (`needs_adr`, severidad `alta`, `check` en
`fail`); (f) `produces`/`consumes`; (g) los gates que se pueden ejecutar en local.

**Un informe de Coder o de Oracle no es una auditoría.** Lo que se ha comprobado es el cierre `auditor`,
que es el único que puede sostener `auditado`, y además que el módulo y sus dos ficheros de test sean
*ancestros* del commit del auditor: `git merge-base --is-ancestor` lo confirma en los cuatro (8/8 ficheros),
de modo que nada se cambió después de auditarse. Ningún cierre de auditor tiene una duda `alta`, un
`needs_adr: true` ni un `check` en `fail`; los cuatro registran `clerk test` con `scripts/clerk_slot.sh` en
`ok` (IS-02, IS-04 388 s, IS-05, IS-06 47 s) sobre la rama en que se auditó.

**La matriz contradice la evidencia.** La cabecera de la sección dice «spec congelada, sin módulo» y las
cuatro filas siguen en `pendiente`, mientras los módulos existen desde el 2026-12-12 y están auditados.

## 2. Tabla por módulo

| Módulo | Estado real | Dudas abiertas | ¿Depende de IS-07? | Veredicto | Motivo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **W4-IS-02** `Lis_provisions` | implementado + **auditado** (17 decisiones, 6/6 checks `ok`) | auditor 2×`baja`; oracle 1×`media` | No: figura en `depends_on`, pero IS-07 no consume ninguna de sus salidas | **Cerrable en solitario** | Auditoría vigente sin defecto de código abierto; el `media` del Oracle es una limitación de la interfaz congelada ya arbitrada en ADR 023 |
| **W4-IS-04** `Lis_related_party_transactions` | implementado + **auditado** (16 decisiones, 7/7 checks `ok`) | auditor 1×`media` + 1×`baja` | No: no publica nada que IS-07 consuma | **Cerrable en solitario, con reserva de código** | La auditoría es válida, pero el hallazgo `media` del art. 18.11 es un defecto de redondeo **real y abierto**: exige corrección de código, no auditoría nueva |
| **W4-IS-05** `Lis_loss_offset` | implementado + **auditado** (12 decisiones, 6/6 checks `ok`) | auditor 1×`media` + 2×`baja` | **Sí, acoplamiento tipado**: `prior_period_loss_offset` ← `applied_loss_offset` | **Cerrable en solitario** (está aguas arriba) | Cierra sin IS-07, pero publica la única salida que IS-07 consume y arrastra un defecto `media` de redondeo por elemento |
| **W4-IS-06** `Lis_tax_rate` | implementado + **auditado** (13 decisiones, **0 dudas**, 8/8 checks `ok`/`skipped`) | auditor: ninguna | No: no figura en `depends_on` ni publica nada que IS-07 consuma | **Cerrable en solitario** | Es el módulo más limpio: auditoría ciega cerrada sin dudas y sin acoplamiento con IS-07 |

### 2.1. Evidencia concreta

**W4-IS-02** (`src/lis/2026/lis_provisions.catala_en.md`, 273 líneas; scopes `LisProvisionDeduction:92` y
`LisWarrantyProvisionLimit:110`).

- Texto: art. 14 LIS transcrito de `sources/lis_27_2014/2026/BOE-A-2014-12328.md:618-666`, con siete
  `source_lines`. `check_legal_text`: 28 párrafos revisados, 22 idénticos byte a byte, 0 avisos.
- Decisión: `docs/ADR/023-dudas-oracle-sociedades.md` §1 a §7.
- Tests: Coder 39 casos y 61 aserciones; Oracle 40 y 62; ningún nombre de caso duplicado.
- Cierres: Coder `ea651c53`, Oracle `f2062994`, auditor `92cea1bd` (2026-12-12).
- Dudas del auditor: cuatro etiquetas `source_lines` que no casan con su apartado (`baja`) y el guardián
  `<= $0` del divisor, que también cubre un agregado negativo (`baja`). El `media` del Oracle es el
  art. 14.1, párrafo segundo, no expresable con la interfaz congelada: se resuelve en el contrato, no en el
  código.

**W4-IS-04** (`lis_related_party_transactions.catala_en.md`, 744 líneas).

- Texto: arts. 16, 17 y 18 de `BOE-A-2014-12328.md:830-1102`. `check_legal_text`: 135 párrafos, 118
  idénticos byte a byte, 1 WARNING por condición negativa en `:629` (ya registrado).
- Decisión: `docs/ADR/025-arbitraje-sociedades-is04-is05.md` Parte 1, §1.1 a §1.8.
- Tests: Coder 62 y 127; Oracle 65 y 136; sin duplicados. Cierres: `34ae5f75`, `ce89884e`, `47d6864c`.
- Dudas: el reparto del art. 18.11.a) y b) usa dos productos independientes sobre `money`
  (`:725-727`, `:732-734`), cada uno con su redondeo: con `$0.03` al 50 por ciento los dos tramos dan
  `$0.02` y suman `$0.04`. Es defecto de código, no de spec. Además, la recongelación de ADR 025 §1.4
  sigue sin aplicarse (huella `206f9c2e…` frente a `637171cf…` en el test del Oracle).

**W4-IS-05** (`lis_loss_offset.catala_en.md`, 404 líneas; scope `LisLossOffset:106`).

- Texto: art. 26 de `BOE-A-2014-12328.md:1478-1512`. `check_legal_text`: 48 párrafos, 39 idénticos, 0
  avisos.
- Decisión: `docs/ADR/025` Parte 2, §2.1 a §2.6.
- Tests: Coder 42 y 91; Oracle 36 y 97; sin duplicados. Cierres: `0a59e10b`, `d2fa6dd3`, `953497eb`.
- Dudas: el reparto por elemento redondea por elemento (`:330-338`), de modo que con tres o más bases del
  mismo año y compensación parcial el saldo devuelto deja de cuadrar (`media`); la nota 4 del módulo
  (`:42-45`) afirma un producto en `decimal` con conversión única que `:243` no hace (`baja`); y la
  recongelación de ADR 025 no está en el repositorio (`baja`).
- Acoplamiento real: `W4-IS-07` declara `prior_period_loss_offset` ← `LisLossOffset.applied_loss_offset`.
  En código, la cabecera de IS-07 solo dice `Using Fiscal_types`: no importa el módulo, y la entrada entra
  como dato del llamador con su certificación de límite (ADR 038 §17.2).

**W4-IS-06** (`lis_tax_rate.catala_en.md`, 421 líneas; scope `LisTaxRate:172`).

- Texto: art. 29.1 (`:1544-1588`), art. 101 (`:3244-3256`) y DT 44.ª.2 (`:4916-4928`). El módulo
  transcribe la escala de la DT 44.ª.2 con 19 y 21 por ciento, coherente con la decisión congelada, frente
  al 17 y 20 del cuerpo del artículo. `check_legal_text`: 67 párrafos, 43 idénticos byte a byte, 0 avisos.
- Decisión: `docs/ADR/011-dudas-planner-sociedades.md` §1 y §2.
- Tests: Coder 28 y 71; Oracle 28 y 76; sin duplicados. Cierres: `d99ffea4`, `80cf99bd`, `ae71a2f4`.
- Dudas del auditor: **ninguna**, el único de los cuatro. Un check `skipped` (`wire_wave2.py --check`, que
  exige el argumento `ccaa` y no aplica a un ticket estatal): un `skipped` no es `fail`, pero tampoco
  acredita.
- Acoplamiento: ninguno. No figura en `depends_on` de IS-07 ni publica nada que IS-07 consuma.

## 3. Segunda PR: qué entra y qué no

**Dos módulos, `W4-IS-06` y `W4-IS-02`.** Los dos tienen cierre de auditor real y vigente, sin defecto de
código abierto, y ninguno está acoplado a `W4-IS-07`. La PR solo puede cambiar su fila de
`docs/COVERAGE.md`, y solo si la revisión del diff lo confirma: **la auditoría histórica no sustituye la
revisión de la PR**, y ninguna fila se mueve «porque el JSON está en verde».

**Exclusiones deliberadas.**

- `W4-IS-05`: aunque cierra en solitario, publica `applied_loss_offset`, la única salida que IS-07 consume,
  y arrastra el defecto `media` de redondeo por elemento. Incluirla ataría la PR al contrato de IS-07.
- `W4-IS-04`: su hallazgo `media` del art. 18.11 es un defecto de redondeo abierto y real; una PR de «código
  ya auditado» no debe congelar una cifra que puede no sumar.
- Las dos pueden entrar en una tercera PR **después** de corregir el redondeo (resto por diferencia del
  tramo ya redondeado), re-ejecutando `clerk test` y volviendo a pasar el auditor sobre el diff corregido.
- La PR de cierre debería además corregir la cabecera de la sección de `docs/COVERAGE.md`, que sigue
  diciendo «sin módulo»: mientras no se corrija, la matriz y la evidencia se contradicen.

## 4. Gates ejecutados

| # | Comando | Código de salida |
| :-: | :--- | :--- |
| 1 | `python3 scripts/check_boundaries.py` | **0** (238/244 fronteras, 301/301 clases; avisos de otras oleadas) |
| 2 | `python3 scripts/check_contracts.py` | **0** (105 `mismatch`, 733 `pending` y 28 avisos ya registrados) |
| 3 | `python3 scripts/check_legal_text.py --file src/lis/2026/lis_provisions.catala_en.md` | **0** (22/28 idénticos, 0 avisos) |
| 4 | `python3 scripts/check_legal_text.py --file src/lis/2026/lis_related_party_transactions.catala_en.md` | **0** (118/135 idénticos, 1 WARNING ya registrado) |
| 5 | `python3 scripts/check_legal_text.py --file src/lis/2026/lis_loss_offset.catala_en.md` | **0** (39/48 idénticos, 0 avisos) |
| 6 | `python3 scripts/check_legal_text.py --file src/lis/2026/lis_tax_rate.catala_en.md` | **0** (43/67 idénticos, 0 avisos) |
| 7 | `python3 scripts/check_repo.py` | **0** (sin errores; los avisos son de otras oleadas) |

`clerk typecheck` y `clerk test` **no se re-ejecutan en esta auditoría**: `clerk` no está en `PATH` del
entorno y la evidencia de los cierres es histórica. Cuando se abra la PR de cierre, la puerta es la de
siempre, con `scripts/clerk_slot.sh` y los códigos de salida en el cuerpo de la PR. No se declara que la
suite esté verde hoy.

## 5. Riesgos

1. **`docs/COVERAGE.md` contradice la evidencia**: cabecera «sin módulo» y cuatro filas `pendiente` frente a
   cuatro auditorías vigentes.
2. **Recongelaciones de ADR 025 sin aplicar** en IS-04 (`206f9c2e…` frente a `637171cf…`) y en IS-05
   (`203586b7…`): backlog y tests citan huellas distintas y hay que resolverlo antes de fusionar.
3. **Dos defectos `media` de redondeo abiertos** (IS-04 art. 18.11, IS-05 reparto por elemento): pasan la
   puerta del repo y pueden producir cifras erróneas.
4. **`clerk` no verificado hoy**: el verde registrado en los cierres no se ha podido comprobar sobre este
   HEAD.
5. **`depends_on` de IS-07 incluye IS-01 a IS-05 aunque solo consuma la salida de IS-05**: cerrar IS-02,
   IS-04 o IS-06 no desbloquea IS-07, que sigue con `launch: false` y con sus dudas abiertas.
6. Un check `skipped` en el cierre de IS-06 no acredita nada y se ha tratado como no ejecutado.
