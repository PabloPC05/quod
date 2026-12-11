> Module Catalonia_thalidomide_deduction
> Using Fiscal_types

# W2-CT-12 — Deducción por las ayudas a las personas afectadas por la talidomida (art. 612-13)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-12`; artículos: Cataluña 612-13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `efe16486aa76ffd74b593e865235426498d840753f91f541cbfb509a25d0f258`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaThalidomideDeduction:
  # Art. 612-13.1 y 2 del Decreto Legislativo 1/2024: deducción para los contribuyentes que
  # integren en la base imponible general la ayuda pública a las personas afectadas por la
  # talidomida en España durante el periodo 1950-1985, por «el resultado de aplicar los tipos
  # medios de gravamen al importe de la ayuda pública que se integre en la base liquidable».
  # El apartado 3 la limita a las ayudas integradas en las bases imponibles generales de los
  # ejercicios 2023 y sucesivos, y el 4 remite a la rectificación de las autoliquidaciones.
  # ADR 005 §9: la ayuda que computa es la integrada en la base liquidable general —el
  # precepto habla de la base imponible general y de las «bases imponibles generales», y la
  # deducción se practica en la cuota íntegra autonómica— y el tipo es el medio autonómico
  # de la base liquidable general.
  input public_aid_in_general_base content money
  # Art. 74.2 LIRPF: tipo medio de gravamen de la base liquidable general autonómico (cuota
  # íntegra autonómica de la base general / base liquidable general), como fracción en
  # [0, 1] y ya redondeado a dos decimales por `CataloniaGeneralScale` (ADR 003 §3.e.2). Es
  # un dato `decimal`, no opcional: con base liquidable general cero el llamador entrega $0
  # (ADR 005 §9). El plural «tipos medios» del precepto se lee como genérico, un tipo por
  # ejercicio (art. 612-13.3), y el tipo medio estatal y la rama de la base del ahorro no se
  # modelan (ADR 005 §9).
  input regional_general_average_tax_rate content decimal
  # Art. 612-13.2: tipo medio × importe de la ayuda integrado en la base general, en
  # `decimal` y con un único redondeo al pasar a `money` (ADR 003 §3.d.1).
  internal deduction_amount content decimal
  output thalidomide_deduction content money
```
