> Module Cantabria_donations_deduction
> Using Fiscal_types

# W2-CB-11 — Deducción por donativos a fundaciones, al Fondo Cantabria Coopera y a asociaciones de apoyo a personas con discapacidad (art. 2.4)

La deducción cántabra de la cuota íntegra autonómica por donativos tiene dos tipos y una base
compartida: el 15 por 100 de lo donado a fundaciones y a asociaciones cuyo objeto sea el apoyo a
personas con discapacidad, el 12 por cien de lo donado al Fondo Cantabria Coopera, y un tope común
del 10 por 100 de la base liquidable que el precepto comparte con las deducciones de los apartados 3
y 5 del artículo 68 de la Ley 35/2006. El *scope* compone los dos tipos sobre la base que cabe bajo
ese tope y publica un solo importe; la aplicación a la cuota líquida autonómica y la articulación
con las deducciones estatales son del ticket de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (norma
`CCAA_CANTABRIA` del `sources/MANIFEST.json`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), líneas 166 a 173: los cuatro párrafos del apartado 4
del artículo 2 del Decreto Legislativo 62/2008, de 24 de abril, por el que se aprueba el texto
refundido de la Ley de Medidas Fiscales en materia de tributos cedidos por el Estado a la Comunidad
Autónoma de Cantabria. El Manual práctico de Renta 2025 confirma los tres porcentajes y describe el
tope del párrafo último como «el 10 por 100 de la base liquidable general y del ahorro, suma de las
casillas [0500] y [0510] de la declaración», que «opera conjuntamente» con las deducciones
estatales.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La base de la deducción es la cantidad donada con derecho a ella, ya calificada.** La
   domiciliación de la entidad en Cantabria, los requisitos de la Ley 50/2002 para las fundaciones
   —fines culturales, asistenciales, deportivos o sanitarios o análogos, inscripción en el Registro
   de Fundaciones, rendición de cuentas al protectorado y depósito ordenado por este—, los de la Ley
   49/2002 para las asociaciones y su objeto de apoyo a personas con discapacidad son condiciones
   del expediente del contribuyente, no importes: el llamador entrega en cada base solo las
   cantidades donadas que las cumplen (ADR 003 §4.2). La condición de donativo —dinero, no especie—
   viaja en el mismo hecho acreditado.
2. **El tope del párrafo último lo recibe el módulo ya resuelto.** El precepto compara «la suma de
   la base de esta deducción y la base de las deducciones» de los apartados 3 y 5 del artículo 68 de
   la Ley 35/2006 con el 10 por 100 de la base liquidable, y el Manual 2025 concreta que la
   deducción autonómica solo cabe «por el importe de los donativos con derecho a la misma que no
   supere la cuantía que, en su caso, reste del citado límite tras practicar las deducciones
   generales». Ese margen es un dato de otro impuesto ya cerrado y entra como
   `donations_base_limit`: el módulo no reconstruye la base liquidable ni vuelve a aplicar el 10 por
   100, y deja el orden de prelación entre deducciones al llamador (ADR 003 §4.2).
3. **El reparto del tope entre los dos tipos es proporcional, porque el texto no lo regula.** El
   precepto no dice qué donativo se queda fuera cuando la base excede el margen: se recorta la misma
   proporción a las dos bases —`allocation_factor` = base elegible ÷ base total—, la única lectura
   que respeta el tope sin privilegiar el tipo del 15 por 100 sobre el del 12 por cien. El factor se
   compone en `decimal` y se acota en `[0, 1]` por los dos extremos (ADR 003 §3.e.2): por debajo con
   `Decimal.max of 0.0, …`, por arriba con `Decimal.min of 1.0, …`. Un llamador que prefiera otra
   asignación entrega las bases ya acotadas y el factor vale 1.
4. **Un solo redondeo: la cadena de los dos tipos va en `decimal` (ADR 003 §3.d.1).** El importe es
   la suma de dos productos con tipos distintos y, además, un prorrateo; si se encadenaran sobre
   `money` redondearían dos veces. `deduction_amount` es `decimal`, se multiplica por el factor en la
   misma cadena y se convierte a `money` una única vez al final (`$1.00 * …`), que es donde el
   céntimo se decide.
5. **Suelo en `$0` en cada sumando por separado (ADR 003 §4.1).** Una base negativa es un dato fuera
   de dominio del llamador (ADR 003 §4.4) y no puede restar de la otra base: cada una se acota con
   `Money.max of $0, (…)` antes de entrar en la suma y en su producto, y la salida se acota otra vez
   porque una deducción en cuota es una minoración y nunca vale menos que cero.
6. **El divisor está a salvo del cero sin divisor ficticio.** `total_donation_base` es la suma de
   dos bases ya acotadas en `$0`, así que solo vale cero cuando no hay ningún donativo con derecho;
   en ese caso el factor no recorta nada y vale 1.0, como el `base_scale_factor` del art. 69.1 LIRPF
   en `state_deductions.catala_en.md`, y la deducción es cero por sus dos sumandos nulos.
7. **El módulo no declara incompatibilidades.** El precepto no las establece; el Manual 2025 anota
   que esta deducción es incompatible, «para las mismas cantidades donadas», con la de economía
   social del art. 2.12, y esa elección del contribuyente es del llamador, no de este *scope*.
8. **Sin `label` ni `exception`.** El artículo tiene una sola regla de cálculo y ninguna hipótesis
   alternativa que pueda concurrir sobre la misma salida: no hay excepciones que encadenar ni
   condición negativa que silencie un `Conflict` (AGENTS.md §1.2).
9. **Ningún apartado de los ADR menciona este artículo.** El art. 2.4 no tiene ambigüedad propia
   más allá del reparto del tope de la nota 3, que se resuelve con las convenciones del ADR 003.

## Artículo 2. Deducciones sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas. Apartado 4.

4\. Por donativos a fundaciones o al Fondo Cantabria Coopera o a asociaciones que persigan entre sus fines el apoyo a personas con discapacidad.

Los contribuyentes podrán deducir el 15 por 100 de las cantidades donadas a fundaciones domiciliadas en la Comunidad Autónoma de Cantabria que cumplan con los requisitos de la Ley 50/2002, de 26 de diciembre, de Fundaciones que persigan fines culturales, asistenciales, deportivos o sanitarios o cualesquiera otros de naturaleza análoga a estos. En todo caso, será preciso que estas fundaciones se encuentren inscritas en el Registro de Fundaciones, que rindan cuentas al órgano de protectorado correspondiente y que este haya ordenado su depósito en el Registro de Fundaciones. De igual manera, los contribuyentes podrán deducir el 12 por cien de las cantidades que donen al Fondo Cantabria Coopera.

Igualmente podrán deducir el 15 por 100 de las cantidades donadas a asociaciones domiciliadas en la Comunidad Autónoma de Cantabria que cumplan los requisitos de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, y cuyo objeto sea el apoyo a personas con discapacidad.

La suma de la base de esta deducción y la base de las deducciones a las que se refieren los apartados 3 y 5 del artículo 68 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de los no Residentes y sobre el Patrimonio, no podrá exceder del 10 por 100 de la base liquidable del contribuyente.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cantabria.json`, ticket
`W2-CB-11`, huella `7b3d7b4a02a3ffb1cc38c0fd2a3962bccdcd379f4a96b8c898fb9a54723c419e`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CantabriaDonationsDeduction:
  # Art. 2.4: «podrán deducir el 15 por 100 de las cantidades donadas a fundaciones domiciliadas
  # en la Comunidad Autónoma de Cantabria [...] De igual manera, los contribuyentes podrán deducir
  # el 12 por cien de las cantidades que donen al Fondo Cantabria Coopera» y «el 15 por 100 de las
  # cantidades donadas a asociaciones domiciliadas en la Comunidad Autónoma de Cantabria [...] cuyo
  # objeto sea el apoyo a personas con discapacidad».
  input foundation_and_association_donation_base content money
  input fondo_cantabria_coopera_donation_base content money
  # Art. 2.4, párrafo tercero: «La suma de la base de esta deducción y la base de las deducciones a
  # las que se refieren los apartados 3 y 5 del artículo 68 de la Ley 35/2006 [...] no podrá
  # exceder del 10 por 100 de la base liquidable del contribuyente». El llamador entrega el margen
  # que deja el 10 % después de las deducciones estatales (Manual 2025: «únicamente podrá aplicarse
  # esta deducción autonómica por el importe de los donativos con derecho a la misma que no supere
  # la cuantía que, en su caso, reste del citado límite tras practicar las deducciones generales»).
  input donations_base_limit content money
  internal total_donation_base content money
  internal eligible_donation_base content money
  internal allocation_factor content decimal
  internal deduction_amount content decimal
  output donations_deduction content money
```

## Implementación

```catala
scope CantabriaDonationsDeduction:
  # Art. 2.4: la base de la deducción es la suma de las cantidades donadas con derecho a ella. Cada
  # sumando se acota en `$0` por separado (ADR 003 §4.1 y nota 5): una base negativa no resta de la
  # otra, y así el divisor de `allocation_factor` solo vale cero cuando no hay ningún donativo con
  # derecho (nota 6).
  definition total_donation_base equals
    (Money.max of $0, (foundation_and_association_donation_base))
    + (Money.max of $0, (fondo_cantabria_coopera_donation_base))

  # Art. 2.4, párrafo tercero: la base de la deducción «no podrá exceder del 10 por 100 de la base
  # liquidable del contribuyente». El margen llega resuelto por el llamador (nota 2) y se acota en
  # `$0` por si el contribuyente ya agotó el límite con las deducciones de los apartados 3 y 5 del
  # art. 68 LIRPF (ADR 003 §4.1).
  definition eligible_donation_base equals
    Money.max of $0,
      (Money.min of total_donation_base, (Money.max of $0, (donations_base_limit)))

  # Art. 2.4, párrafo tercero: el tope recae sobre la base y el texto no dice qué donativo queda
  # fuera cuando el margen no alcanza, así que las dos bases se recortan en la misma proporción
  # (nota 3). La fracción se compone en `decimal` y se acota en `[0, 1]` (ADR 003 §3.e.2); sin
  # donativos no recorta nada y vale 1.0, porque el divisor no admite el cero (nota 6).
  definition allocation_factor equals
    if total_donation_base = $0 then 1.0
    else
      Decimal.min of 1.0,
        (Decimal.max of 0.0,
          ((decimal of eligible_donation_base) / (decimal of total_donation_base)))

  # Art. 2.4, párrafos primero a tercero: «el 15 por 100 de las cantidades donadas a fundaciones» y
  # a asociaciones de apoyo a personas con discapacidad, y «el 12 por cien de las cantidades que
  # donen al Fondo Cantabria Coopera», cada tipo aplicado a su base y la fracción del tope en la
  # misma cadena. Todo se compone en `decimal` y se convierte a `money` una sola vez en la salida
  # (ADR 003 §3.d.1 y nota 4): encadenar dos productos sobre `money` redondearía dos veces.
  definition deduction_amount equals
    (((decimal of (Money.max of $0, (foundation_and_association_donation_base))) * 15%
      + (decimal of (Money.max of $0, (fondo_cantabria_coopera_donation_base))) * 12%)
     * allocation_factor)

  # Art. 2.4: la deducción es una minoración de la cuota íntegra autonómica y nunca negativa
  # (ADR 003 §4.1); la conversión a `money` es aquí única y redondea al céntimo una sola vez
  # (ADR 003 §3.d.1).
  definition donations_deduction equals
    Money.max of $0, ($1.00 * deduction_amount)
```
