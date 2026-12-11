> Module Catalonia_thalidomide_deduction
> Using Fiscal_types

# W2-CT-12 — Deducción por las ayudas a las personas afectadas por la talidomida (art. 612-13)

La deducción de la cuota íntegra autonómica catalana por las ayudas públicas percibidas por las
personas afectadas por la talidomida en España durante el periodo 1950-1985. Es una deducción
*proporcional* y no una cuantía fija: el art. 612-13.2 la define como «el resultado de aplicar los
tipos medios de gravamen al importe de la ayuda pública que se integre en la base liquidable», de modo
que no hay en el texto ninguna cifra en euros que copiar —el importe lo determina el tipo medio del
ejercicio— y todo el cálculo es un producto de dos datos que el módulo recibe.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 422 a 432: el artículo entero con sus cuatro apartados. Se omite la nota `<small>` de
consolidación —la del art. 37.1 de la Ley 11/2026, de 9 de julio, la norma que añadió el artículo—,
que es historial de reformas y no texto articulado; queda en
`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:432` y es la que fecha la vigencia del precepto. Ningún
precepto catalán de este módulo tiene redacción con efectos 2027 en el cuerpo (`sources/README.md`: el
único es el art. 684-2, ajeno a este ticket).

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **La ayuda que computa es la integrada en la base liquidable general (ADR 005 §9).** El apartado 1
   exige integrar la ayuda «en la base imponible general», el apartado 3 habla de las «bases imponibles
   generales» y el apartado 2 aplica el tipo al importe «que se integre en la base liquidable». La
   deducción se practica en la cuota íntegra autonómica, así que la magnitud que se multiplica es la
   ayuda efectivamente integrada en la base liquidable general del ejercicio: la entrada
   `public_aid_in_general_base` ya trae ese importe y el módulo no reclasifica rentas ni recalcula la
   base (ADR 003 §4.2 y §4.4).
2. **El tipo es el medio autonómico de la base liquidable general, y es un dato, no un cociente.**
   El art. 74.2 LIRPF define el tipo medio de gravamen como cuota íntegra partido por base liquidable,
   y la parte autonómica la publica `CataloniaGeneralScale`; este módulo lo recibe como fracción en
   `[0, 1]` ya redondeada a dos decimales de porcentaje (ADR 003 §3.e.2) y no vuelve a calcularlo. El
   plural «tipos medios» del apartado 2 se lee como genérico —un tipo por ejercicio, como dice el
   apartado 3— y ni el tipo medio estatal ni la rama de la base del ahorro se modelan, porque el texto
   no los sostiene (ADR 005 §9).
3. **El tipo medio no es opcional (ADR 005 §9).** El ADR 003 §3.e.4 resuelve un cociente con
   denominador cero con `Absent` para no afirmar un gravamen nulo; aquí el tipo llega ya calculado por
   la escala y la spec congelada lo fija como `decimal`, de modo que con base liquidable general cero
   el llamador entrega el cero decimal (`0.0`) y la deducción resulta `$0.00`. La coherencia se
   mantiene: sobre una base liquidable nula la deducción es nula por las dos vías, y un tipo cero no
   inventa aquí ningún gravamen porque el módulo no lo publica, solo lo consume.
4. **La cadena se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d.1).** El
   tipo medio y el importe de la ayuda se multiplican en `decimal` (`deduction_amount`) y la salida es
   el único redondeo. Encadenar el producto sobre `money` redondearía a céntimos antes de aplicar el
   tipo y desplazaría el importe; el tipo, además, no es un importe legal en `money` —tiene hasta
   cuatro decimales de fracción— y por eso no puede tocarlo un redondeo a céntimos (ADR 003 §3.c.3).
   El producto se prueba con un tipo de cuatro decimales (`0.3333` sobre `$3.00`, que da `$1.00` y no
   el `$0.99` de un tipo redondeado a céntimos) y con un céntimo exacto en la mitad (`0.5` sobre
   `$999.99`, que da `$500.00` por el redondeo al alza del último paso).
5. **El tipo medio y la ayuda se acotan a su dominio antes de multiplicar.** El tipo es una fracción
   en `[0, 1]`: llega ya redondeado por la escala, pero la acotación se repite aquí con
   `Decimal.max`/`Decimal.min` para que un valor fuera de contrato no infle la deducción por encima
   del 100 % de la ayuda ni la haga negativa (ADR 003 §3.e.2 y §4.4). La ayuda integrada no puede ser
   negativa —un importe negativo es un error de quien llama— y se acota en `$0` antes de pasar a
   `decimal`; es la clase de entrada `negative_money` del ticket.
6. **El suelo `$0` es la regla base de la salida (ADR 003 §4.1).** El importe de una deducción en
   cuota nunca es negativo: con los dos factores acotados el producto ya no lo sería, y la conversión
   final lo vuelve a garantizar con `Decimal.max of 0.0, …`. El `$0` de una ayuda nula, de un tipo
   nulo o de una entrada fuera de dominio se distingue del céntimo vecino en los tests (`$0.01`).
7. **Los apartados 3 y 4 no son datos del cálculo.** El apartado 3 limita la deducción a las ayudas
   «percibidas e integradas […] en los ejercicios 2023 y sucesivos»: es un hecho del ejercicio que el
   llamador ya resuelve al entregar el importe integrado en la base de ese ejercicio, y el módulo no
   recibe el año (ADR 003 §4.4). El apartado 4 —que en las autoliquidaciones de 2023, 2024 y 2025 el
   contribuyente deba instar la rectificación— es un requisito procedimental de la vía de aplicación,
   no una condición del importe: no se modela y se documenta aquí para que el integrador no lo
   confunda con una regla de cálculo.
8. **Nada más entra como dato.** El precepto no somete la deducción a ningún límite de base imponible
   ni de renta, ni la condiciona a requisitos de acreditación documental, así que el `scope` no recibe
   bases, cuotas ni índices: solo la ayuda integrada y el tipo medio.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, ticket
`W2-CT-12`, huella `efe16486aa76ffd74b593e865235426498d840753f91f541cbfb509a25d0f258`). No se modifica
sin pasar por el Planner, y el Coder la reproduce completa y sin cambios.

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

## Artículo 612-13. Deducción por las ayudas recibidas por las personas afectadas por la talidomida en España durante el periodo 1950-1985.

1\. Pueden aplicarse una deducción en la cuota íntegra autonómica los contribuyentes que integren en la base imponible general el importe correspondiente a la ayuda pública destinada a las personas afectadas por la talidomida en España en el periodo 1950-1985.

2\. El importe de la deducción es el resultado de aplicar los tipos medios de gravamen al importe de la ayuda pública que se integre en la base liquidable.

3\. La deducción es aplicable a las ayudas públicas percibidas e integradas por el contribuyente en las bases imponibles generales de los ejercicios 2023 y sucesivos.

4\. Para aplicar la deducción en las autoliquidaciones de los ejercicios 2023, 2024 y 2025 es necesario que el contribuyente inste a su rectificación de acuerdo con lo establecido por la normativa tributaria.

El apartado 1 identifica al contribuyente con derecho —quien integra la ayuda en la base imponible
general— y el apartado 2 fija el importe con una remisión al tipo medio de gravamen en vez de con una
cifra: la deducción vale el tipo medio multiplicado por la ayuda integrada en la base liquidable. El
apartado 3 acota los ejercicios a 2023 y sucesivos y el apartado 4 exige instar la rectificación de
las autoliquidaciones de 2023, 2024 y 2025; ninguno de los dos altera el cálculo y los dos entran como
hechos del llamador (notas 1 y 7).

```catala
scope CataloniaThalidomideDeduction:
  # Art. 612-13.2: «el resultado de aplicar los tipos medios de gravamen al importe de la ayuda
  # pública que se integre en la base liquidable». El tipo medio y la ayuda se acotan a su
  # dominio antes del producto y el producto se queda en `decimal`: la conversión a `money` es
  # una sola, en la salida (ADR 003 §3.c.1 y §3.d.1). El tipo es una fracción en `[0, 1]` —ya
  # redondeada por `CataloniaGeneralScale`, pero acotada aquí para que un valor fuera de
  # contrato no infle la deducción por encima de la ayuda (ADR 003 §3.e.2 y §4.4)— y la ayuda
  # integrada no puede ser negativa: un importe negativo es un error de quien llama y la
  # deducción nunca resta (ADR 003 §4.1; clase `negative_money` del ticket), así que se acota
  # en `$0` antes de pasar a `decimal`.
  definition deduction_amount equals
    (Decimal.min of 1.0, (Decimal.max of regional_general_average_tax_rate, 0.0))
      * (decimal of (Money.max of $0, public_aid_in_general_base))

  # Art. 612-13.2: el importe de la deducción en la cuota íntegra autonómica. La cadena en
  # `decimal` se convierte a `money` una sola vez y ese es el único redondeo (ADR 003 §3.d.1);
  # el suelo `$0` cierra la regla de las deducciones del ADR 003 §4.1.
  definition thalidomide_deduction equals
    $1.00 * (Decimal.max of 0.0, deduction_amount)
```
