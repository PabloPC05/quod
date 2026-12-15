> Module Lis_non_deductible_consumer_gate
> Using Lis_non_deductible_expenses

# W4-IS-03 — Guardas ejecutables del consumidor del art. 15 (r2): lista completa acreditada, auxiliares por clase y ausencia de reversión de todos los gastos

Este módulo **no es un ticket del Planner**: es la guarda ejecutable que piden la revisión `6360050487` de la
PR #61 y la revisión `6361329017` de la PR #81 («definir guardas ejecutables de consumidor de gasto positivo,
INCN acreditada no negativa, ausencia de reversión y requisitos generales; si desconocido no cifra», y, en la
r2, «revisar magnitudes auxiliares por clase (prior increases, indemnización, etc.) y acreditar ausencia de
reversión de todos los gastos, no solo valor razonable; lista vacía acreditada debe distinguir no hay gastos
de falta de datos, no forzar gasto positivo ficticio»).

No sustituye a `Lis_non_deductible_expenses` (W4-IS-03), no reclasifica gastos, no cambia su
`catala-metadata` y no cierra ninguna de sus dudas. Tampoco resuelve `W4-IS-11`: envuelve los dos `scope` del
módulo del art. 15 y **solo publica cifras cuando el llamador acredita los hechos** que hacen determinista la
cuantía; si alguno falta o es desconocido, `outcome` es `Absent`.

Los hechos que el consumidor acredita, con su precepto y con la magnitud auxiliar que cada uno arrastra:

| Hecho que el consumidor acredita | Entrada | Precepto | Magnitud auxiliar que cubre |
| :--- | :--- | :--- | :--- |
| La lista es **completa**: no hay gastos del período fuera de ella | `expenses_list_accredited` | art. 15, encabezamiento | vacío acreditado («no hay gastos») frente a lista desconocida («faltan datos») |
| Cifra de negocios del período determinada y no negativa | `net_turnover_amount`, `net_turnover_accredited` | art. 15.e), párrafo tercero | límite del 1 por ciento |
| Ningún gasto del período es reversión de un gasto del art. 15, de la letra l) o de los arts. 11.5 y 11.6 | `no_expense_reversal_accredited` | art. 15.l) y arts. 11.5 y 11.6 | incremento previo de valor ya integrado en la base |
| Requisitos generales de deducibilidad acreditados | `general_deductibility_requirements_accredited` | art. 11.3.1.º y calificación de la LSC | inscripción contable y correlación con los ingresos |
| Cada perceptor de la indemnización y lo satisfecho por el grupo | `severance_payment_for_each_recipient`, `group_payments_included_accredited` | art. 15.i), párrafo final | cuantías de otras entidades del grupo |
| La cuantía obligatoria del Estatuto está determinada | `mandatory_employment_statute_amount`, `mandatory_statute_amount_accredited` | art. 15.i), ordinal 2.º | mayor de 1 millón y cuantía obligatoria |

**«No excluido por el art. 15» no es «deducible en la base imponible».** Las dos cuantías del bloque se llaman
`expenses_not_excluded_by_article_15` y `expenses_excluded_by_article_15` a propósito: la deducibilidad exige
además el art. 11.3.1.º, la calificación estatutaria y el límite de la LSC y, en su caso, la correlación con
los ingresos. Nada de eso se calcula aquí; el llamador lo acredita y el módulo no lo sustituye. La cifra que
este módulo publica no es la base imponible del período: esa es de `Lis_taxable_base` con su propia
certificación de correcciones completas (ADR 038 §13 bis y §17.2).

**Lo que este módulo no resuelve.** La reversión del art. 11.5 y su reparto entre la parte deducida en origen y
la no deducida siguen bloqueados en `W4-IS-11` (ADR 039 §1 y §3, dudas D-11 a D-13); el techo del 1 por ciento
con cifra de negocios negativa sigue siendo la duda `alta` de ADR 039 §2; y las tres reglas del art. 15 que
dependen de una magnitud que este módulo no calcula (el incremento previo de la letra l), la cuantía obligatoria
del Estatuto de la letra i) y las cantidades del grupo de la letra i), párrafo final) se **exigen acreditadas y
no se reconstruyen**. La guarda rechaza esos casos en vez de decidirlos.

## 1. Texto legal de referencia

`sources/lis_27_2014/2026/BOE-A-2014-12328.md` (LIS, `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas 688, 700-704, 716 y 406:

###### Artículo 15. Gastos no deducibles.

No obstante, los gastos por atenciones a clientes o proveedores serán deducibles con el límite del 1 por ciento del importe neto de la cifra de negocios del período impositivo.

l) Las disminuciones de valor originadas por aplicación del criterio del valor razonable correspondientes a valores representativos de las participaciones en el capital o en los fondos propios de entidades a que se refiere la letra anterior, que se imputen en la cuenta de pérdidas y ganancias, salvo que, con carácter previo, se haya integrado en la base imponible, en su caso, un incremento de valor correspondiente a valores homogéneos del mismo importe.

i) Los gastos derivados de la extinción de la relación laboral, común o especial, o de la relación mercantil a que se refiere el artículo 17.2.e) de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o de ambas, aun cuando se satisfagan en varios períodos impositivos, que excedan, para cada perceptor, del mayor de los siguientes importes:

1.º 1 millón de euros.

2.º El importe establecido con carácter obligatorio en el Estatuto de los Trabajadores, en su normativa de desarrollo o, en su caso, en la normativa reguladora de la ejecución de sentencias, sin que pueda considerarse como tal la establecida en virtud de convenio, pacto o contrato. No obstante, en los supuestos de despidos colectivos realizados de conformidad con lo dispuesto en el artículo 51 del Estatuto de los Trabajadores, o producidos por las causas previstas en la letra c) del artículo 52 del citado Estatuto, siempre que, en ambos casos, se deban a causas económicas, técnicas, organizativas, de producción o por fuerza mayor, será el importe establecido con carácter obligatorio en el mencionado Estatuto para el despido improcedente.

A estos efectos, se computarán las cantidades satisfechas por otras entidades que formen parte de un mismo grupo de sociedades en las que concurran las circunstancias previstas en el artículo 42 del Código de Comercio, con independencia de su residencia y de la obligación de formular cuentas anuales consolidadas.

###### Artículo 11. Imputación temporal. Inscripción contable de ingresos y gastos.

3\. 1.º No serán fiscalmente deducibles los gastos que no se hayan imputado contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas si así lo establece una norma legal o reglamentaria, a excepción de lo previsto en esta Ley respecto de los elementos patrimoniales que puedan amortizarse libremente o de forma acelerada.

## 2. Contrato

```catala-metadata
declaration enumeration LisConsumerAccreditation:
  # Estado de un hecho que el llamador tiene que acreditar para que la cuantía del art. 15 sea
  # determinista. `Unknown` no es `NotAccredited`: el primero significa que el llamador no sabe si el
  # hecho concurre y el segundo que sabe que no concurre. Los dos dejan `outcome` en `Absent`, porque
  # una cifra sin el hecho acreditado no es una cifra (ADR 060 §2).
  -- Accredited
  -- NotAccredited
  -- Unknown

declaration structure LisNonDeductibleConsumerAmounts:
  # Art. 15: cuantías del período separadas por su relación con la lista del art. 15, no por su
  # deducibilidad en la base del art. 10. «No excluido» no es «deducible» (ADR 060 §3).
  data expenses_not_excluded_by_article_15 content money
  data expenses_excluded_by_article_15 content money

declaration structure LisSeverancePaymentConsumerAmounts:
  # Art. 15.i): cuantías de la indemnización por extinción separadas por el límite por perceptor.
  data deductible_severance_payments content money
  data non_deductible_severance_payments content money

declaration scope LisNonDeductibleConsumerGate:
  # Art. 15, letras a) a n) salvo la i): gastos del período con la calificación que entrega el
  # llamador (W4-IS-03) y los hechos que la revisión 6361329017 exige acreditados, incluida la
  # completitud de la lista.
  input expenses content list of Lis_non_deductible_expenses.LisExpenseItem
  input net_turnover_amount content money
  input net_turnover_accredited content LisConsumerAccreditation
  input expenses_list_accredited content LisConsumerAccreditation
  input no_expense_reversal_accredited content LisConsumerAccreditation
  input general_deductibility_requirements_accredited content LisConsumerAccreditation
  internal expense_amounts_are_not_negative content boolean
  internal auxiliary_magnitudes_are_not_negative content boolean
  internal facts_are_accredited content boolean
  non_deductible_scope scope Lis_non_deductible_expenses.LisNonDeductibleExpenses
  output outcome content optional of LisNonDeductibleConsumerAmounts

declaration scope LisSeverancePaymentConsumerGate:
  # Art. 15.i): la indemnización por extinción, con la cuantía obligatoria del Estatuto y las
  # cantidades del grupo acreditadas por el llamador.
  input severance_payment_for_each_recipient content list of money
  input mandatory_employment_statute_amount content money
  input mandatory_statute_amount_accredited content LisConsumerAccreditation
  input severance_list_accredited content LisConsumerAccreditation
  input group_payments_included_accredited content LisConsumerAccreditation
  internal recipient_amounts_are_not_negative content boolean
  internal severance_facts_are_accredited content boolean
  severance_scope scope Lis_non_deductible_expenses.LisSeverancePaymentDeduction
  output outcome content optional of LisSeverancePaymentConsumerAmounts
```

Contrato de las entradas nuevas:

- `expenses_list_accredited`: art. 15, encabezamiento. `Accredited` solo si la lista es el conjunto completo de
  gastos del período que el artículo examina. Una lista vacía con `Accredited` es «no hay gastos» y publica
  `$0.00` en las dos cuantías; una lista vacía con `Unknown` o `NotAccredited` es «faltan datos» y no publica
  nada. La guarda no rellena la lista con un gasto positivo ficticio para esquivar su propio hueco.
- `net_turnover_amount`: art. 15.e), párrafo tercero, ya determinado para el período. `Accredited` solo si el
  llamador tiene determinada «la cifra de negocios» del art. 101.2 y 3 LIS; con `Unknown` o `NotAccredited` no
  hay techo del 1 por ciento y no se publica cifra, y un importe negativo tampoco tiene lectura (ADR 039 §2).
- `no_expense_reversal_accredited`: art. 15.l) con los arts. 11.5 y 11.6. **Cubre todos los gastos, no solo los
  de valor razonable**: que ninguna partida del período sea la vuelta de un gasto del art. 15, la disminución de
  la letra l) ni el incremento previo de valor que la letra l) dice integrado en la base. `Accredited` solo si
  el llamador acredita esa ausencia para el conjunto de la lista. Un importe negativo en `expenses` o un
  incremento previo negativo también dejan la lista fuera de dominio.
- `general_deductibility_requirements_accredited`: art. 11.3.1.º (inscripción contable), la calificación de la
  LSC (`W4-LSC-05`/`W4-LSC-06`) y la correlación con los ingresos cuando el llamador no la aporta como hecho.
  Se acredita, no se calcula: el módulo del art. 15 no la comprueba.
- `mandatory_employment_statute_amount`: art. 15.i), ordinal 2.º. La cuantía obligatoria del Estatuto entra ya
  resuelta (con la regla del despido improcedente de los arts. 51 y 52.c) del Estatuto si procede) porque ni el
  Estatuto ni su normativa están fijados en `sources/`; la guarda exige que conste y que no sea negativa.
- `group_payments_included_accredited`: art. 15.i), párrafo final. `Accredited` solo si cada importe de
  `severance_payment_for_each_recipient` ya computa las cantidades satisfechas por otras entidades del mismo
  grupo del art. 42 del Código de Comercio. La guarda no suma el grupo: exige que venga sumado.
- `severance_list_accredited`: art. 15.i). Misma distinción que la lista del art. 15: una lista vacía acreditada
  es «no hay indemnización en el período» y publica `$0.00`; una lista vacía desconocida no publica nada.

## 3. Implementación

```catala
scope LisNonDeductibleConsumerGate:
  # Art. 15: el llamador entrega la lista y la cifra de negocios tal cual; la guarda no reclasifica gastos
  # ni recalcula el techo del 1 por ciento (W4-IS-03 sigue siendo su dueño).
  definition non_deductible_scope.expenses equals expenses
  definition non_deductible_scope.net_turnover_amount equals net_turnover_amount

  # Art. 15, encabezamiento: un importe negativo no es un gasto devengado. La guarda no lo acota en `$0`
  # como el módulo (que conserva la suma de las dos salidas): aquí lo rechaza, porque el llamador que
  # entrega un negativo está pidiendo una reversión, y la reversión es de `W4-IS-11`.
  definition expense_amounts_are_not_negative equals
    (Integer.sum of
       (map each expense among expenses to
          (if expense.expense_amount < $0 then 1 else 0))) = 0

  # Art. 15.l): el incremento previo de valor integrado en la base es la magnitud auxiliar de la letra, y
  # un incremento negativo no es un incremento. La guarda no reconstruye el reparto del art. 11.5 (W4-IS-11):
  # solo rechaza el dato que no puede leer.
  definition auxiliary_magnitudes_are_not_negative equals
    (Integer.sum of
       (map each expense among expenses to
          (if expense.prior_increase_in_taxable_base < $0 then 1 else 0))) = 0

  # Art. 15.e), párrafo tercero, art. 15.l) con los arts. 11.5 y 11.6, art. 11.3.1.º y art. 15,
  # encabezamiento: los cuatro hechos que no se pueden deducir de la lista se acreditan por el llamador, y
  # la cifra de negocios no negativa es la condición de lectura del techo del 1 por ciento (ADR 039 §2).
  # `Unknown` y `NotAccredited` dejan la salida en `Absent`: el módulo no cifra lo que no está acreditado.
  definition facts_are_accredited equals
    net_turnover_accredited = Accredited
      and expenses_list_accredited = Accredited
      and no_expense_reversal_accredited = Accredited
      and general_deductibility_requirements_accredited = Accredited
      and net_turnover_amount >= $0

  # Art. 15: solo con la lista en dominio y los hechos acreditados se publica el bloque. Las dos cuantías
  # son las del módulo del art. 15, renombradas por su relación con la lista: la partida no excluida y la
  # excluida suman siempre lo que entregó el llamador (conservación del dato). Una lista vacía acreditada
  # publica `$0.00` y `$0.00` sin inventar un gasto que no existe.
  definition outcome equals
    if expense_amounts_are_not_negative and auxiliary_magnitudes_are_not_negative
         and facts_are_accredited
    then
      Present content (LisNonDeductibleConsumerAmounts {
        -- expenses_not_excluded_by_article_15: non_deductible_scope.deductible_expenses
        -- expenses_excluded_by_article_15: non_deductible_scope.non_deductible_expenses })
    else Absent
```

```catala
scope LisSeverancePaymentConsumerGate:
  # Art. 15.i): el llamador entrega las cuantías por perceptor y la cuantía obligatoria del Estatuto; la
  # guarda no recalcula ni el límite del millón ni el Estatuto (W4-IS-03 sigue siendo su dueño).
  definition severance_scope.severance_payment_for_each_recipient equals
    severance_payment_for_each_recipient
  definition severance_scope.mandatory_employment_statute_amount equals
    mandatory_employment_statute_amount

  # Art. 15.i): una cantidad satisfecha negativa no es una cantidad satisfecha. El módulo la acota en `$0`
  # para que no reste de las demás; la guarda la rechaza, porque un negativo en la lista es una reversión
  # encubierta y la reversión es de `W4-IS-11`.
  definition recipient_amounts_are_not_negative equals
    (Integer.sum of
       (map each amount among severance_payment_for_each_recipient to
          (if amount < $0 then 1 else 0))) = 0

  # Art. 15.i), ordinal 2.º y párrafo final: la cuantía obligatoria del Estatuto consta y no es negativa, la
  # lista es completa y las cantidades del grupo del art. 42 del Código de Comercio ya están computadas en
  # cada importe. Ninguno de los tres hechos se deduce de la lista.
  definition severance_facts_are_accredited equals
    mandatory_statute_amount_accredited = Accredited
      and severance_list_accredited = Accredited
      and group_payments_included_accredited = Accredited
      and mandatory_employment_statute_amount >= $0

  # Art. 15.i): el bloque solo se publica con la lista en dominio y los tres hechos acreditados.
  definition outcome equals
    if recipient_amounts_are_not_negative and severance_facts_are_accredited
    then
      Present content (LisSeverancePaymentConsumerAmounts {
        -- deductible_severance_payments: severance_scope.deductible_severance_payments
        -- non_deductible_severance_payments: severance_scope.non_deductible_severance_payments })
    else Absent
```

## 4. Decisiones de modelado

1. **La guarda es un `scope` aparte, no una modificación del módulo del art. 15.** Añadir un estado al módulo
   del art. 15 obligaría a recongelar su `catala-metadata` y a un Oracle nuevo para los casos que hoy fijan sus
   cuatro salidas, y duplicaría un contrato que ya vive en `W4-IS-11` y ADR 039. La guarda envuelve los dos
   `scope` del art. 15 y no toca ni su letra ni su metadata (ADR 060 §3).
2. **La completitud de la lista es un hecho, no una inferencia.** La r1 deducía «hay gasto» de que la suma
   fuera positiva y con eso confundía dos cosas distintas: una lista vacía **acreditada** (el período no tiene
   gastos del art. 15) y una lista vacía **desconocida** (el llamador no ha terminado de mirar). La r2 separa
   las dos con `expenses_list_accredited` y deja de exigir un gasto positivo: el cero acreditado es una cifra
   (`$0.00`) y el hueco sin acreditar no es una cifra (`Absent`). No se rellena la lista con un gasto ficticio
   para que el caso «pase» (ADR 060 §2).
3. **La ausencia de reversión se predica de todos los gastos.** La r1 la llamaba `fair_value_reversal_absent` y
   con eso cubría solo la letra l). La r2 la llama `no_expense_reversal_accredited` y la extiende al conjunto:
   cualquier partida del período puede ser la vuelta de un gasto del art. 15 o de un incremento previo de valor
   ya integrado en la base, y el reparto del art. 11.5 sigue en `W4-IS-11`. El nombre dice lo que se acredita,
   no la letra que lo motivó (ADR 060 §4).
4. **Las magnitudes auxiliares se comprueban por clase y no se reconstruyen.** El incremento previo de la letra
   l) entra en cada `LisExpenseItem` y la guarda exige que no sea negativo; la cuantía obligatoria del Estatuto y
   las cantidades del grupo de la letra i) entran por su propio `scope` y la guarda exige que consten. Ni el
   Estatuto ni las cuentas del grupo están en `sources/`, y el reparto de la reversión no está modelado: pedirlos
   acreditados es la única forma de no inventarlos (ADR 060 §4).
5. **`Absent` cubre lo desconocido y lo negado.** `Unknown` no es una tercera cifra: el consumidor que no sabe si
   la cifra de negocios está determinada no puede leer un techo del 1 por ciento, y el que sabe que hay reversión
   no puede leer una exclusión del art. 15 sin el reparto del art. 11.5. Las dos cosas se declaran igual —no hay
   bloque— porque la salida solo publica cuantías y no un estado interpretativo. El estado de cada hecho se
   declara en su propia entrada, no se adivina.
6. **La INCN negativa se rechaza, no se interpreta.** Con cifra de negocios negativa el techo del 1 por ciento no
   tiene lectura única (ADR 039 §2). La guarda no elige: exige `>= $0`. La duda sigue abierta con su severidad y
   no se resuelve aquí.
7. **La reversión se exige ausente, no se modela.** El art. 15.l) solo se modela en su orilla positiva (ADR 028
   §7.2) y el art. 11.5 reparte la reversión en `W4-IS-11` (ADR 039 §1 y §3). La guarda exige el hecho acreditado
   y rechaza el importe negativo; no calcula el reparto.
8. **Los nombres dicen «no excluido», no «deducible».** `expenses_not_excluded_by_article_15` es lo que el art.
   15 no excluye; la deducibilidad exige el art. 11.3.1.º, la LSC y la correlación con los ingresos, y el
   llamador los acredita en `general_deductibility_requirements_accredited`. Ningún caso del fichero de pruebas
   asevera la base imponible del período ni la deducibilidad completa.
9. **La conservación del dato se prueba.** Las dos cuantías suman el total entregado, también con una partida no
   deducible por clase (art. 15.c), multas) y con una fila de importe cero. Es la misma propiedad que el módulo
   del art. 15 declara (decisión 10 de su cabecera) y la guarda no la altera.
