# ADR-046: Recongelación de `W4-SS-07` — una base de cotización elegida negativa no es una base

- **Fecha:** 2026-12-15
- **Estado:** Aceptado. Lo adopta la revisión `6356629301` de la PR #50 («con cota lo convierte en mínimo
  válido; consumidor debe rechazar base negativa en ambos casos y distinguir invalidez de cuantía»), que
  rechaza la entrega anterior de la misma rama. No hay veto pendiente: la lectura se apoya en el texto fijado
  y en el ADR 003 §4.4, y no necesita firma de revisor jurídico.
- **Ámbito:** LGSS 8/2015, art. 308.1.a), regla 4.ª, párrafo primero, y su párrafo segundo (los noventa días).
  Enmienda **solo** la congelación de `Ss_autonomo_societario` (`W4-SS-07`) en
  `docs/wave4_backlog/cotizaciones.json`; no toca los otros seis tickets de cotizaciones, ni `W4-SS-04`, ni
  código ajeno.
- **Fuentes:**
  - LGSS (`legalize-es`) fijada en `sources/MANIFEST.json` como `LGSS_8_2015`: `BOE-A-2015-11724`, commit
    `0ad8e3af910bb20bcf78c74380661288b1ebd12b`, SHA-256
    `c2068c7751f7ed2fd03ea2b52a40e5d8fdf961f9a785dca56175b5f2d30b6c04`. La regla 4.ª está en
    `sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5639-5641`.
  - `docs/ADR/003-convenciones-de-modelado.md` §3 (redondeo único), §4.1 (dónde recae un suelo `$0`) y §4.4
    (datos fuera de dominio del llamador).
  - `docs/ADR/016-dudas-planner-cotizaciones.md` §7 (los noventa días son regla de aplicación) y §9 (la base
    mínima del grupo 7 es un parámetro del llamador).
  - `docs/ADR/036-arbitraje-ss07-autonomo-societario.md`, en especial §1.6 (la cota del grupo 7) y §1.5 (el
    signo de los sumandos de una base).
  - `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §17.2: forma de una salida discriminada —estado más
    bloque opcional— cuando una cifra suelta se leería como base validada. Se reutiliza la forma, no el
    contenido.

## 1. El defecto que corrige este ADR

La regla 4.ª dice, en dos pasos: las personas del art. 305.2.b) y e) «no podrán elegir una base de cotización
mensual inferior a aquella que determine la correspondiente Ley de Presupuestos Generales del Estado como base
de cotización mínima [...] del grupo de cotización 7» y, «a tal efecto, en el procedimiento de regularización
[...], la base de cotización definitiva no podrá ser inferior a dicha base mínima». Y su párrafo segundo:
«bastará con haber figurado noventa días en alta en este régimen especial [...] durante el período a
regularizar».

El módulo publicaba `definitive_base_floored_at_group_7` como un `money` suelto, y con una base elegida
negativa hacía dos cosas que el texto no manda:

1. **Sin cota** (menos de noventa días) devolvía `$0.00`. Un cero es una cuantía: el llamador no puede
   distinguir «la base es cero» de «la entrada no es una base». Es además un importe que nadie ha elegido.
2. **Con cota** (noventa días o más) devolvía la base mínima del grupo 7, `$1.323,00` en los casos del ticket.
   Peor que lo anterior: una cotización perfectamente válida fabricada a partir de un dato inválido, sin rastro
   del defecto en ninguna salida.

La segunda entrega de la rama arregló (1) publicando el negativo con su signo, y dejó (2) intacto. Publicar el
signo no basta: un consumidor sigue recibiendo un `money` que puede ser una cuantía legítima o un dato roto, y
la regla 4.ª no distingue los dos casos por el importe.

## 2. La lectura que se adopta

La regla 4.ª es una regla de suelo: presupone una base **elegida** dentro del tramo y prohíbe que la definitiva
quede por debajo de la mínima. No contiene ninguna norma que rellene una base negativa, ni autoriza a elevar a
la cota un importe que no es una base de cotización. Una base de cotización negativa es, en los términos del
ADR 003 §4.4, un dato fuera de dominio del llamador: el módulo no lo corrige (no fabrica un `$0` ni un mínimo)
y tampoco lo propaga como cuantía (no lo publica con signo en una salida que se lee como base). Lo declara.

De ahí las tres consecuencias que fija el contrato nuevo:

1. **La invalidez se publica como estado, no como cifra.** `definitive_base_status` distingue
   `ChosenBaseOutOfDomain` de las dos formas válidas.
2. **La cuantía es opcional.** `definitive_base` es `optional of money`: con `ChosenBaseOutOfDomain` vale
   `Absent`, de modo que ningún consumidor puede sumarla, compararla ni cotizar con ella sin decidir antes qué
   hace con un `Absent`. Un `money` con signo habría dejado la decisión en un comentario.
3. **La cota deja de actuar sobre una base inválida.** Con la base elegida negativa, `minimum_contribution_base`
   se sigue publicando —es la cota del grupo 7, que existe— pero la base definitiva no es el máximo de las dos.

El estado tampoco pretende decir si la cota llegó a elevar la base: `BaseDeterminedWithGroup7Minimum` significa
«el mínimo del grupo 7 era aplicable» (noventa días o más y mínimo publicado mayor que `$0.00`), no «la cota
elevó el importe». Un booleano `floor_applied` habría mezclado las dos cosas y habría dejado la invalidez sin
sitio donde publicarse; con tres estados cada caso tiene un nombre.

## 3. Contrato recongelado

```catala-metadata
declaration enumeration SsDefinitiveBaseStatus:
  -- BaseDeterminedWithGroup7Minimum
  -- BaseDeterminedWithoutGroup7Minimum
  -- ChosenBaseOutOfDomain

declaration scope SsCorporateAutonomoContributionFloor:
  input general_regime_group_7_minimum_base content money
  input days_registered_in_special_regime content integer
  input chosen_contribution_base content money
  output minimum_contribution_base content money
  output definitive_base_status content SsDefinitiveBaseStatus
  output definitive_base content optional of money
```

Tabla de estados, que es la regla completa:

| `chosen_contribution_base` | `minimum_contribution_base` | `definitive_base_status` | `definitive_base` |
| :--- | :--- | :--- | :--- |
| `>= $0.00` | `> $0.00` (noventa días o más) | `BaseDeterminedWithGroup7Minimum` | `Present content (max(elegida, mínimo))` |
| `>= $0.00` | `$0.00` (menos de noventa días, o mínimo de entrada negativo) | `BaseDeterminedWithoutGroup7Minimum` | `Present content elegida` |
| `< $0.00` | cualquiera | `ChosenBaseOutOfDomain` | `Absent` |

`minimum_contribution_base` no cambia: `$0.00` sin los noventa días —«no hay cota», no «una base mínima de cero
euros»— y, con ellos, la base del grupo 7 acotada en `$0` porque la Ley de Presupuestos no puede fijarla
negativa (ADR 036 §1.6). El suelo sigue siendo inerte en todo el dominio legal.

## 4. Consecuencias para el consumidor

`W4-SS-04` (`Ss_reta_contribution`) es el consumidor natural de esta salida y sigue `pendiente` con esqueleto.
Cuando se implemente, su contrato tiene que tratar `Absent` como rechazo de la entrada —no cotizar, no
sustituirla por `$0.00`— y no puede comparar `definitive_base` con nada sin desenvolver antes el `optional`.
Este ADR no toca ese ticket ni su congelación: solo deja escrito lo que su Coder tendrá que hacer.

## 5. Recongelación

- Ticket `W4-SS-07`: huella de su `catala_metadata`
  `530b299f80e342ec6d7c3ed605d011693e350b6b810ec433b535d0b7473beb0d` →
  `6c0a0b70dde670a839852f43b625376052b537e7548eb6f6dfa36cacc5ab9645`.
- Unión de `planner_freeze` del fragmento (los siete módulos en el orden de `module_order`, unidos por línea en
  blanco, sin normalizar): `e92fab89489371c188b41620ce88479cd78879af2d5d219bfe77ab5f7a85483a` →
  `5d37151139aeb5ad174d121ca5f29b493f68fe930459799e310de380bb5ceb23`; `frozen_at: 2026-12-15`.
- `produces` del ticket: sale `definitive_base_floored_at_group_7` (`money`) y entran `definitive_base_status`
  (`SsDefinitiveBaseStatus`) y `definitive_base` (`optional of money`). Ningún otro ticket declara esa salida
  en su `consumes`, así que no hay contrato de tercero que recongelar.
- La huella citada en la prosa del módulo se actualiza en el mismo commit; `check_repo.py` compara el bloque
  `catala-metadata` del módulo con el del ticket y la huella declarada con el texto.

## 6. Evidencia histórica que se conserva

- **El cierre de auditor anterior del ticket no se reescribe.** `docs/ticket_reports/W4-SS-07__auditor.json`
  queda como está en `main`: describe el contrato viejo y su duda 1 («la base elegida negativa se acota en
  `$0`») es justamente el defecto que este ADR cierra. Sustituirlo sería reescribir el juicio de otro rol con
  el contrato de hoy.
- **Los esperados ciegos del Oracle se conservan** en todos los casos cuya entrada es válida: los importes
  `1.000,00`, `1.379,99`, `1.380,00`, `1.380,01`, `0,00` y `0,01` del fichero del Oracle no cambian, y los
  casos nuevos son adiciones sobre el contrato nuevo. Los dos escenarios del fichero del Coder con base elegida
  negativa cambian porque su esperado anterior era precisamente la conversión en cuantía válida.
- **La fila de `W4-SS-07` en `docs/COVERAGE.md` sigue `pendiente`.** No hay auditoría nueva del contrato
  recongelado: la escribiría un Auditor que no sea el autor del cambio, y este ADR no la firma. Marcarla
  `auditado` sería declarar cerrado lo que la revisión de la PR #50 pide cruzar.

## 7. Límites y dudas

1. **No hay `validado_aeat`.** El Modelo 111 se aprueba por Orden, no está en `sources/` y no hay casilla del
   Manual Práctico para este módulo. Nada de este ADR cambia ese hecho.
2. **No hay CI en verde**: GitHub Actions sigue bloqueado por facturación; las cifras que acompañan a la rama son
   de ejecución local con `scripts/clerk_slot.sh`.
3. **Duda `baja`, sin ADR:** si el Planner prefiere que la base publicada conserve el signo además de
   declararse fuera de dominio —para que el llamador vea el importe que envió—, el contrato admitiría un cuarto
   campo con el dato original. No se añade: el llamador ya lo tiene, es su propia entrada, y publicarlo invita a
   consumirlo.
4. **Duda `baja`, sin ADR:** la regla 4.ª no dice qué hacer si la base mínima del grupo 7 fijada por la Ley de
   Presupuestos fuera superior al tope máximo de la base de cotización. El mínimo y el máximo son de tickets
   distintos (`W4-SS-01` publica los topes del Régimen General; `W4-SS-04` consume ambos) y aquí no se decide.
5. **Fuera de este ADR:** `W4-SS-01` (topes del Régimen General), `W4-SS-02`, `W4-SS-03`, `W4-SS-04`, `W4-SS-05`
   y `W4-SS-06`; los regímenes especiales y las comunidades autónomas; `engine/`; el pool compartido, la cola, el
   plan y las protecciones.
