> Module Valencia_ecological_and_heritage_donations
> Using Fiscal_types

# W2-CV-13 — Donaciones con finalidad ecológica y al patrimonio cultural valenciano (art. 4.Uno.p, q)

Las tres deducciones de la cuota íntegra autonómica valenciana que comparten la estructura del
precepto —el 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto—: la letra
p) para las donaciones con finalidad ecológica, y los números 1 y 2 y el número 3 de la letra q)
para las donaciones relativas al patrimonio cultural valenciano. El segundo inciso del apartado Dos
acota la base de los números 2 y 3 de la letra q) al 30 por cien de la base liquidable del
contribuyente.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(`BOE-A-1998-8202`, commit `fe91e63d31181f172770bac1a8323c7060837d8b`, fijado en
`sources/MANIFEST.json`), líneas 508 a 524 y 772: Ley 13/1997, de 23 de diciembre, por la que se
regula el tramo autonómico del Impuesto sobre la Renta de las Personas Físicas y restantes tributos
cedidos. Se copia la redacción vigente en 2026 del apartado Uno, letras p) y q), y el segundo inciso
del apartado Dos.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-13`, huella
`f952cc57a78aa221ee5443b70d4ea8ac09486652ddd48a7cb15e44732916744b`) y se reproduce aquí completa y
sin cambios:

```catala-metadata
declaration scope ValenciaEcologicalDonationsDeduction:
  # Art. 4.Uno.p): «El 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto
  # del importe de las donaciones efectuadas durante el período impositivo» a favor de las
  # entidades con finalidad ecológica que el precepto enumera.
  input donation_amount content money
  # Art. 4.Dos limita al 30 por cien de la base liquidable solo «los números 2 y 3 de la letra q,
  # la letra r y la letra s»: la letra p) no tiene ese tope (ADR 005 §21).
  internal deductible_donation content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output ecological_donations_deduction content money

declaration scope ValenciaHeritageDonationsDeduction:
  # Art. 4.Uno.q), números 1 y 2: «el 20 por ciento para los primeros 250 euros y el 25 por ciento
  # para el resto del valor» de las donaciones de bienes del patrimonio cultural valenciano y de
  # las cantidades dinerarias donadas para su conservación, reparación y restauración.
  # Número 1: valor de los bienes del patrimonio cultural valenciano donados. Art. 4.Dos no lo
  # topa (ADR 005 §21).
  input in_kind_donation_value content money
  # Número 2: cantidades dinerarias donadas para la conservación, reparación y restauración.
  # Art. 4.Dos: su base no puede superar el 30 por cien de la base liquidable.
  input cash_donation_value content money
  input donations_base_limit content money
  internal deductible_donation_value content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output heritage_donations_deduction content money

declaration scope ValenciaHeritageConservationDeduction:
  # Art. 4.Uno.q).3: «Las cantidades dinerarias destinadas por las personas titulares de bienes
  # pertenecientes al patrimonio cultural valenciano ... a la conservación, reparación y
  # restauración de los citados bienes», con el mismo 20 % para los primeros 250 euros y el 25 %
  # para el resto.
  input conservation_amount content money
  input donations_base_limit content money
  internal deductible_conservation_amount content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output heritage_conservation_deduction content money
```

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Los dos tramos se suman en `decimal` y se convierten a `money` una sola vez (ADR 003 §3.c.1 y
   §3.d.1).** Cada donación devenga «el 20 por ciento para los primeros 250 euros y el 25 por ciento
   para el resto», es decir, dos productos sobre la misma base. Redondear cada tramo por separado
   daría hasta un céntimo de diferencia: con 250,02 euros, el segundo tramo es 0,005 y solo la
   cadena única devuelve 50,01 euros con el medio céntimo al alza. Los internos
   `first_bracket_amount` y `remaining_bracket_amount` son, por tanto, cuantías en `decimal`, y la
   única conversión a `money` está en la definición de la salida.
2. **El tope del apartado Dos acota la base, no la deducción.** El precepto dice que «la base de las
   deducciones [...] no podrá superar el 30 por cien de la base liquidable del contribuyente»: el
   30 por cien limita la cantidad sobre la que se aplican el 20 y el 25 por cientos. Misma lectura
   que el art. 18.3 del texto madrileño (`Madrid_donations_deduction`, nota 2). El tope llega ya
   calculado por `ValenciaDonationsBaseLimit` (ticket W2-CV-14) y este módulo solo lo compara con la
   donación con `Money.min`.
3. **El tope no alcanza ni a la letra p) ni al número 1 de la letra q).** El segundo inciso del
   apartado Dos enumera «los números 2 y 3 de la letra q, la letra r y la letra s»: la letra p) y el
   número 1 de la letra q) quedan fuera de la enumeración y su base no se acota al 30 por cien. El
   módulo lo declara así: `donations_base_limit` entra en el contrato de las tres deducciones porque
   lo congela la especificación y lo publica W2-CV-14, pero el *scope* de la letra p) no lo aplica
   (test `Test_W2CV13_Coder_P_Sin_Tope_Del_Apartado_Dos`, que fuerza un tope de `$0.00` y obtiene la
   misma deducción). El comentario de la `catala-metadata` que acompaña a esa entrada es una
   paráfrasis del Planner y no altera el texto del precepto. De ahí el aviso del intérprete
   «Unused variable: donations_base_limit» en el *scope* de la letra p): es el efecto esperado de una
   entrada que la especificación congela en el contrato y que la ley no impone a esta letra.
4. **Los números 1 y 2 de la letra q) comparten un único importe de base en la especificación
   congelada.** `donation_value` agrega el valor de las donaciones de bienes del número 1 y el de las
   cantidades dinerarias del número 2, y el tope del apartado Dos solo alcanza al número 2. Como la
   interfaz congelada no separa los dos números, el módulo aplica el tope al agregado —la lectura que
   nunca reconoce más base de la que la ley permite— y la limitación se abre como duda en el cierre
   del ticket (severidad media, sin `needs_adr`). Separarla exigiría una segunda entrada y, por
   tanto, una nueva congelación del Planner.
5. **Suelo en `$0` en las entradas y en las salidas (ADR 003 §4.1).** Una donación, un valor o un
   tope negativos son datos fuera de dominio de quien llama (ADR 003 §4.4): una deducción en cuota
   es una minoración y no puede valer menos que cero. La base se acota con `Money.max of $0, (…)` y
   el resultado también; la clase de entrada `negative_money` del ticket se prueba con importes
   negativos literales en los tres *scopes*.
6. **Cada tramo se acota por separado.** El segundo tramo resta 250 euros a la base, de modo que una
   donación menor que ese umbral no puede producir un resto negativo: el
   `Money.max of $0, (deductible_donation - $250.00)` es el suelo de ese sumando. El primer tramo no
   necesita guarda porque `Money.min` de dos importes no negativos lo es.
7. **El módulo no divide: no hay divisor que proteger.** El precepto no prorratea la deducción entre
   cotitulares, no la reparte por meses ni por miembros de una unidad familiar, así que no hace falta
   la guarda `Integer.max of (…, 1)` ni se declara `zero_divisor`.
8. **Sin `label` ni `exception`.** Las tres deducciones tienen una sola regla de cálculo y ninguna
   hipótesis alternativa que pueda concurrir sobre la misma salida: no hay excepciones que encadenar
   ni condición negativa alguna que silencie un `Conflict` (AGENTS.md §1.2).
9. **Los requisitos del expediente y la valoración de lo donado son datos del llamador (ADR 003
   §4.2).** El fin exclusivo de defensa del medio ambiente y la inscripción en los registros de la
   Comunitat Valenciana (letra p), la inscripción del bien en el Inventario General del Patrimonio
   Cultural Valenciano y la condición de beneficiaria del mecenazgo cultural del art. 3 de la Ley
   20/2018 (letra q), el destino de la donación a programas de conservación, reparación y
   restauración, y la certificación del apartado Tres con los ocho extremos que enumera, incluido el
   número de identificación del bien donado, son condiciones y valoraciones del expediente, no
   importes: el llamador entrega en `donation_amount`, `donation_value` y `conservation_amount` solo
   las cantidades que las cumplen, ya valoradas. El requisito temporal —donaciones «efectuadas
   durante el período impositivo»— viaja en el mismo hecho acreditado.
10. **Ninguno de los apartados de ADR que nombran la Comunitat Valenciana resuelve estas letras.** El
    ADR 005 §12 a §19 trata la custodia en guarderías, la contratación indefinida, los descendientes a
    cargo, el riesgo de despoblamiento, la base del art. 77.1.a), la letra u), el cómputo de 183 días,
    el arrendamiento anterior y los ascendientes con discapacidad; las letras p) y q) no tienen
    ambigüedad propia y se modelan con la letra del BOE y las convenciones del ADR 003.

## Artículo 4. Uno. Letra p).

p) Por donaciones con finalidad ecológica: El 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto del importe de las donaciones efectuadas durante el período impositivo en favor de cualquiera de las siguientes entidades:

1\) La Generalitat y las Corporaciones Locales de la Comunitat Valenciana. A estos efectos, cuando la donación consista en dinero las cantidades recibidas quedarán afectas en el presupuesto del donatario a la financiación de programas de gasto que tengan por objeto la defensa y conservación del medio ambiente. De conformidad con ello, en el estado de gastos del presupuesto de cada ejercicio se consignará crédito en dichos programas por un importe como mínimo igual al de las donaciones percibidas durante el ejercicio inmediatamente anterior.

2\) Las entidades públicas dependientes de cualquiera de las Administraciones Territoriales citadas en el número 1) anterior cuyo objeto social sea la defensa y conservación del medio ambiente. Las cantidades recibidas por estas entidades quedarán sometidas a las mismas reglas de afectación recogidas en el citado número 1.

3\) Las entidades sin fines lucrativos reguladas en los apartados *a* y *b* del artículo 2 de la Ley 49/2002, de 23 de diciembre, de Régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que su fin exclusivo sea la defensa del medio ambiente y se hallen inscritas en los correspondientes registros de la Comunitat Valenciana.

## Artículo 4. Uno. Letra q).

q) Por donaciones relativas al patrimonio cultural valenciano el 20 por ciento para los primeros 250 euros

y el 25 por ciento para el resto del valor de:

1\) Las donaciones puras y simples efectuadas durante el período impositivo de bienes que, formando parte del patrimonio cultural valenciano, se hallen inscritos en el inventario general del citado patrimonio, de acuerdo con la normativa legal autonómica vigente, siempre que se realicen a favor de cualquiera de las entidades contempladas en el apartado *a*, siempre que estas entidades persigan fines de interés cultural, b, c, d, e y f del apartado primero del artículo 3 de la Ley 20/2018, de 25 de julio, del mecenazgo cultural, científico y deportivo no profesional en la Comunitat Valenciana y de las objetivamente comparables del apartado 2 del mencionado artículo.

2\) Las cantidades dinerarias donadas a cualquiera de las entidades a las que se refiere el número 1 anterior para la conservación, reparación y restauración de los bienes que, formando parte del patrimonio cultural valenciano, se hallen inscritos en su inventario general, siempre que se trate de donaciones para la financiación de programas de gasto o actuaciones que tengan por objeto la conservación, reparación y restauración de los mencionados bienes. A estos efectos, cuando la persona donataria sea la Generalitat o una de sus entidades públicas de carácter cultural, el importe recibido en cada ejercicio quedará afecto, como crédito mínimo, al programa de gastos de los presupuestos del ejercicio inmediatamente posterior que tengan por objeto la conservación, reparación y restauración de obras de arte y, en general, de bienes con valor histórico, artístico y cultural.

3\) Las cantidades dinerarias destinadas por las personas titulares de bienes pertenecientes al patrimonio cultural valenciano, inscritos en el inventario general del mismo, a la conservación, reparación y restauración de los citados bienes.

## Artículo 4. Dos. Segundo inciso.

El tope de la base de las deducciones de la letra q) se toma del segundo inciso del apartado Dos
(línea 772 del fichero fijado):

Dos. La aplicación de las deducciones recogidas en las letras j, k, l, m y o del apartado uno precedente requerirá que el importe comprobado del patrimonio del contribuyente al finalizar el periodo impositivo exceda del valor que arrojase su comprobación al comienzo del mismo en, al menos, la cuantía de las inversiones realizadas. A estos efectos, no se computarán los incrementos o disminuciones de valor experimentados durante el citado periodo impositivo por los bienes que al final del mismo sigan formando parte del patrimonio del contribuyente. Asimismo, la base de las deducciones a las que se refieren los números 2 y 3 de la letra q, la letra r y la letra s del citado apartado uno no podrá superar el 30 por cien de la base liquidable del contribuyente.

El bloque `base_y_limite_art_4_dos` de `source_lines` del ticket apunta a las líneas 764 a 766 del
fichero fijado, que reproducen la fórmula del límite de la letra ae) y no son precepto de este
ticket; el tope que sí rige los números 2 y 3 de la letra q) es el segundo inciso del apartado Dos
que se acaba de transcribir. La divergencia se anota en las dudas del cierre.

Las tres deducciones aplican los dos porcentajes del precepto sobre la base acotada: el 20 por ciento
de los primeros 250 euros y el 25 por ciento del resto, con la cadena compuesta en `decimal` y una
sola conversión a `money` (notas 1, 5 y 6).

```catala
scope ValenciaEcologicalDonationsDeduction:
  # Art. 4.Uno.p): la base es el importe de las donaciones efectuadas en el período impositivo,
  # acotado en `$0` porque una deducción en cuota es una minoración y no puede nacer de un importe
  # negativo fuera de dominio (ADR 003 §4.1 y §4.4, nota 5). La letra p) no está enumerada en el
  # segundo inciso del apartado Dos, así que su base no se acota al 30 por cien de la base
  # liquidable y `donations_base_limit` no interviene en el cálculo (nota 3).
  definition deductible_donation equals
    Money.max of $0, donation_amount

  # Art. 4.Uno.p): «El 20 por ciento para los primeros 250 euros». La base del tramo es el menor de
  # la donación y 250 euros, y el 20 por ciento se compone en `decimal` (nota 1).
  definition first_bracket_amount equals
    20% * (decimal of (Money.min of deductible_donation, $250.00))

  # Art. 4.Uno.p): «y el 25 por ciento para el resto del importe». El resto se acota en `$0` para
  # que una donación menor que el umbral no reste (ADR 003 §3.b, nota 6).
  definition remaining_bracket_amount equals
    25% * (decimal of (Money.max of $0, (deductible_donation - $250.00)))

  # Las dos cuantías se suman en `decimal` y se convierten a `money` una sola vez, y la salida se
  # acota en `$0` (ADR 003 §3.c.1, §3.d y §4.1; notas 1 y 5). Sin excepciones que encadenar (nota 8).
  definition ecological_donations_deduction equals
    Money.max of $0, ($1.00 * (first_bracket_amount + remaining_bracket_amount))
```

```catala
scope ValenciaHeritageDonationsDeduction:
  # Art. 4.Uno.q), números 1 y 2: la base es el valor de las donaciones ya calificadas y valoradas
  # por el llamador (nota 9), acotada al 30 por cien de la base liquidable porque el segundo inciso
  # del apartado Dos enumera el número 2 de la letra q) (notas 2, 3 y 4) y en `$0` por la clase de
  # entrada `negative_money` (ADR 003 §4.1, nota 5).
  definition deductible_donation_value equals
    Money.max of $0,
      (Money.min of
        (Money.max of $0, donation_value),
        (Money.max of $0, donations_base_limit))

  # Art. 4.Uno.q): «el 20 por ciento para los primeros 250 euros», compuesto en `decimal` (nota 1).
  definition first_bracket_amount equals
    20% * (decimal of (Money.min of deductible_donation_value, $250.00))

  # Art. 4.Uno.q): «y el 25 por ciento para el resto del valor» de lo donado, con el resto acotado
  # en `$0` (nota 6).
  definition remaining_bracket_amount equals
    25% * (decimal of (Money.max of $0, (deductible_donation_value - $250.00)))

  # Suma en `decimal` y única conversión a `money`, con la salida acotada en `$0`
  # (ADR 003 §3.c.1, §3.d y §4.1; notas 1 y 5).
  definition heritage_donations_deduction equals
    Money.max of $0, ($1.00 * (first_bracket_amount + remaining_bracket_amount))
```

```catala
scope ValenciaHeritageConservationDeduction:
  # Art. 4.Uno.q).3: las cantidades que la persona titular de bienes del patrimonio cultural
  # valenciano destina a su conservación, reparación y restauración, acotadas al 30 por cien de la
  # base liquidable porque el segundo inciso del apartado Dos enumera el número 3 de la letra q)
  # (notas 2 y 3) y en `$0` por la clase de entrada `negative_money` (ADR 003 §4.1, nota 5).
  definition deductible_conservation_amount equals
    Money.max of $0,
      (Money.min of
        (Money.max of $0, conservation_amount),
        (Money.max of $0, donations_base_limit))

  # Art. 4.Uno.q): «el 20 por ciento para los primeros 250 euros», compuesto en `decimal` (nota 1).
  definition first_bracket_amount equals
    20% * (decimal of (Money.min of deductible_conservation_amount, $250.00))

  # Art. 4.Uno.q): «y el 25 por ciento para el resto del valor», con el resto acotado en `$0`
  # (nota 6).
  definition remaining_bracket_amount equals
    25% * (decimal of (Money.max of $0, (deductible_conservation_amount - $250.00)))

  # Suma en `decimal` y única conversión a `money`, con la salida acotada en `$0`
  # (ADR 003 §3.c.1, §3.d y §4.1; notas 1 y 5).
  definition heritage_conservation_deduction equals
    Money.max of $0, ($1.00 * (first_bracket_amount + remaining_bracket_amount))
```
