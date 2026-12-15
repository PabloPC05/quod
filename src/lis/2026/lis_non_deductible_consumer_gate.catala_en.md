> Module Lis_non_deductible_consumer_gate
> Using Lis_non_deductible_expenses

# W4-IS-03 — Guardas ejecutables del consumidor del art. 15: gasto positivo, INCN y reversión acreditadas

Este módulo **no es un ticket del Planner**: es la guarda ejecutable que la revisión `6360050487` de la
PR #61 pide («Delimitación documental no basta: definir guardas ejecutables de consumidor de gasto
positivo, INCN acreditada no negativa, ausencia de reversión y requisitos generales; si desconocido no
cifra»). No sustituye a `Lis_non_deductible_expenses` (W4-IS-03), no reclasifica gastos, no cambia su
`catala-metadata` y no cierra ninguna de sus dudas. Envuelve su `scope` y **solo publica cifras cuando
el llamador acredita los cuatro hechos** que hacen determinista la base del art. 15; si alguno falta o
es desconocido, `outcome` es `Absent`.

Los cuatro hechos, con su precepto:

| Hecho que el consumidor acredita | Entrada | Precepto |
| :--- | :--- | :--- |
| Gasto devengado positivo del período | `expenses` (importes) | art. 15, encabezamiento: «No tendrán la consideración de gastos fiscalmente deducibles» |
| Cifra de negocios no negativa y acreditada | `net_turnover_amount`, `net_turnover_accredited` | art. 15.e), párrafo tercero |
| Sin reversión de valor razonable | `fair_value_reversal_absent` | art. 15.l) y arts. 11.5 y 11.6 (W4-IS-11) |
| Requisitos generales de deducibilidad acreditados | `general_deductibility_requirements_accredited` | art. 11.3.1.º y calificación de la LSC (W4-IS-07, W4-LSC-05, W4-LSC-06) |

**«No excluido por el art. 15» no es «deducible en la base imponible».** Las dos cuantías del bloque se
llaman `expenses_not_excluded_by_article_15` y `expenses_excluded_by_article_15` a propósito: la
deducibilidad exige además el art. 11.3.1.º, la calificación estatutaria y el límite de la LSC y, en su
caso, la correlación con los ingresos. Nada de eso se calcula aquí; el llamador lo acredita y el módulo
no lo sustituye. La cifra que este módulo publica no es la base imponible del período: esa es de
`Lis_taxable_base` con su propia certificación de correcciones completas (ADR 038 §13 bis y §17.2).

**Lo que este módulo no resuelve.** La reversión del art. 11.5 y su reparto entre la parte deducida en
origen y la no deducida siguen bloqueados en `W4-IS-11` (ADR 039 §1 y §3, dudas D-11 a D-13); el techo
del 1 por ciento con cifra de negocios negativa sigue siendo la duda `alta` de ADR 039 §2 (D-11 a D-13
en el fragmento y la duda del cierre del ticket); y las dudas del art. 11.5/11.6 fuera de dominio no se
tocan. La guarda **rechaza** esos casos en vez de decidirlos.

## 1. Texto legal de referencia

`sources/lis_27_2014/2026/BOE-A-2014-12328.md` (LIS, `BOE-A-2014-12328`, commit
`c6bcc005446b5bcac10ac4994040d0e6d7af09c1`), líneas 688, 700-720 y 406:

###### Artículo 15. Gastos no deducibles.

No obstante, los gastos por atenciones a clientes o proveedores serán deducibles con el límite del 1 por ciento del importe neto de la cifra de negocios del período impositivo.

l) Las disminuciones de valor originadas por aplicación del criterio del valor razonable correspondientes a valores representativos de las participaciones en el capital o en los fondos propios de entidades a que se refiere la letra anterior, que se imputen en la cuenta de pérdidas y ganancias, salvo que, con carácter previo, se haya integrado en la base imponible, en su caso, un incremento de valor correspondiente a valores homogéneos del mismo importe.

###### Artículo 11. Imputación temporal. Inscripción contable de ingresos y gastos.

3\. 1.º No serán fiscalmente deducibles los gastos que no se hayan imputado contablemente en la cuenta de pérdidas y ganancias o en una cuenta de reservas si así lo establece una norma legal o reglamentaria, a excepción de lo previsto en esta Ley respecto de los elementos patrimoniales que puedan amortizarse libremente o de forma acelerada.

## 2. Contrato

```catala-metadata
declaration enumeration LisConsumerAccreditation:
  # Estado de un hecho que el llamador tiene que acreditar para que la base del art. 15 sea
  # determinista. `Unknown` no es `NotAccredited`: el primero significa que el llamador no sabe si el
  # hecho concurre y el segundo que sabe que no concurre. Los dos dejan `outcome` en `Absent`, porque
  # una cifra sin el hecho acreditado no es una cifra (ADR 058 §2).
  -- Accredited
  -- NotAccredited
  -- Unknown

declaration structure LisNonDeductibleConsumerAmounts:
  # Art. 15: cuantías del período separadas por su relación con la lista del art. 15, no por su
  # deducibilidad en la base del art. 10. «No excluido» no es «deducible» (ADR 058 §3).
  data expenses_not_excluded_by_article_15 content money
  data expenses_excluded_by_article_15 content money

declaration scope LisNonDeductibleConsumerGate:
  # Art. 15, letras a) a n) salvo la i): gastos del período con la calificación que entrega el
  # llamador (W4-IS-03) y los cuatro hechos que la revisión 6360050487 exige acreditados.
  input expenses content list of Lis_non_deductible_expenses.LisExpenseItem
  input net_turnover_amount content money
  input net_turnover_accredited content LisConsumerAccreditation
  input fair_value_reversal_absent content LisConsumerAccreditation
  input general_deductibility_requirements_accredited content LisConsumerAccreditation
  internal expense_amounts_are_not_negative content boolean
  internal total_expense_is_positive content boolean
  internal facts_are_accredited content boolean
  non_deductible_scope scope Lis_non_deductible_expenses.LisNonDeductibleExpenses
  output outcome content optional of LisNonDeductibleConsumerAmounts
```

Contrato de las entradas nuevas:

- `net_turnover_accredited`: art. 15.e), párrafo tercero. `Accredited` solo si el llamador tiene
  determinada «la cifra de negocios» del art. 101.2 y 3 LIS para el período; con `Unknown` o
  `NotAccredited` no hay techo del 1 por ciento y no se publica cifra.
- `fair_value_reversal_absent`: art. 15.l) con los arts. 11.5 y 11.6. `Accredited` solo si en el
  período no hay reversión de una disminución de valor de la letra l) que el contrato de `W4-IS-11`
  todavía no modela. Un importe negativo en `expenses` también deja la lista fuera de dominio.
- `general_deductibility_requirements_accredited`: art. 11.3.1.º (inscripción contable), la
  calificación de la LSC (`W4-LSC-05`/`W4-LSC-06`) y la correlación con los ingresos cuando el
  llamador no la aporta como hecho. Se acredita, no se calcula: el módulo del art. 15 no la comprueba.

## 3. Implementación

```catala
scope LisNonDeductibleConsumerGate:
  # Art. 15: el llamador entrega la lista y la cifra de negocios tal cual; la guarda no reclasifica
  # gastos ni recalcula el techo del 1 por ciento (W4-IS-03 sigue siendo su dueño).
  definition non_deductible_scope.expenses equals expenses
  definition non_deductible_scope.net_turnover_amount equals net_turnover_amount

  # Art. 15, encabezamiento: un importe negativo no es un gasto devengado. La guarda no lo acota en
  # `$0` como el módulo (que conserva la suma de las dos salidas): aquí lo rechaza, porque el
  # llamador que entrega un negativo está pidiendo una reversión, y la reversión es de `W4-IS-11`.
  definition expense_amounts_are_not_negative equals
    (Integer.sum of
       (map each expense among expenses to
          (if expense.expense_amount < $0 then 1 else 0))) = 0

  # Art. 15: el período tiene un gasto devengado positivo. Un importe cero no es defecto —una partida
  # sin importe no suma ni resta y el módulo la conserva en la suma (ADR 003 §4.1)—, pero una lista
  # sin ningún importe positivo no acredita gasto del período y no se publica cifra.
  definition total_expense_is_positive equals
    (Money.sum of (map each expense among expenses to expense.expense_amount)) > $0

  # Art. 15.e), párrafo tercero, art. 15.l) con los arts. 11.5 y 11.6, y art. 11.3.1.º: los tres
  # hechos que no se pueden deducir de la lista se acreditan por el llamador, y la cifra de negocios
  # no negativa es la condición de lectura del techo del 1 por ciento (ADR 039 §2). `Unknown` y
  # `NotAccredited` dejan la salida en `Absent`: el módulo no cifra lo que no está acreditado.
  definition facts_are_accredited equals
    net_turnover_accredited = Accredited
      and fair_value_reversal_absent = Accredited
      and general_deductibility_requirements_accredited = Accredited
      and net_turnover_amount >= $0

  # Art. 15: solo con la lista en dominio y los cuatro hechos acreditados se publica el bloque. Las
  # dos cuantías son las del módulo del art. 15, renombradas por su relación con la lista: la partida
  # no excluida y la excluida suman siempre lo que entregó el llamador (conservación del dato).
  definition outcome equals
    if expense_amounts_are_not_negative and total_expense_is_positive
         and facts_are_accredited
    then
      Present content (LisNonDeductibleConsumerAmounts {
        -- expenses_not_excluded_by_article_15: non_deductible_scope.deductible_expenses
        -- expenses_excluded_by_article_15: non_deductible_scope.non_deductible_expenses })
    else Absent
```

## 4. Decisiones de modelado

1. **La guarda es un `scope` aparte, no una modificación del módulo del art. 15.** La revisión pide
   guardas ejecutables «o scope acotado separado»: añadir un estado al módulo del art. 15 obligaría a
   recongelar su `catala-metadata` y a un Oracle nuevo para los 783 casos que hoy fijan sus dos
   salidas, y duplicaría un contrato que ya vive en `W4-IS-11` y ADR 039. La guarda envuelve el
   `scope` del art. 15 y no toca ni su letra ni su metadata (ADR 058 §3).
2. **`Absent` cubre lo desconocido y lo negado.** `Unknown` no es una tercera cifra: el consumidor que
   no sabe si la cifra de negocios está determinada no puede leer un techo del 1 por ciento, y el que
   sabe que hay reversión no puede leer una exclusión del art. 15 sin el reparto del art. 11.5. Las
   dos cosas se declaran igual —no hay bloque— porque la salida solo publica cuantías y no un estado
   interpretativo. El estado de cada hecho se declara en su propia entrada, no se adivina.
3. **El gasto positivo se mide en la lista, no por partida.** Un importe negativo se rechaza (no es un
   gasto devengado) y el total tiene que ser positivo (hay gasto del período). Un cero se admite como
   partida —no suma ni resta y el módulo lo conserva—, de modo que una fila sin importe no bloquea el
   cálculo ordinario; la alternativa de exigir `> $0` a cada partida se descarta por eso, y la
   alternativa de admitir un total cero también, porque una lista vacía o toda a cero no acredita
   gasto devengado.
4. **La INCN negativa se rechaza, no se interpreta.** Con cifra de negocios negativa el techo del 1
   por ciento no tiene lectura única (ADR 039 §2). La guarda no elige: exige `>= $0`. La duda sigue
   abierta con su severidad y no se resuelve aquí.
5. **La reversión se exige ausente, no se modela.** El art. 15.l) solo se modela en su orilla positiva
   (ADR 028 §7.2) y el art. 11.5 reparte la reversión en `W4-IS-11` (ADR 039 §1 y §3). La guarda exige
   el hecho acreditado y rechaza el importe negativo en la lista; no calcula el reparto.
6. **Los nombres dicen «no excluido», no «deducible».** `expenses_not_excluded_by_article_15` es lo que
   el art. 15 no excluye; la deducibilidad exige el art. 11.3.1.º, la LSC y la correlación con los
   ingresos, y el llamador los acredita en `general_deductibility_requirements_accredited`. Ningún caso
   del fichero de pruebas asevera la base imponible del período ni la deducibilidad completa.
7. **La conservación del dato se prueba.** Las dos cuantías suman el total entregado, también con una
   partida no deducible por clase (art. 15.c), multas) y con una fila de importe cero. Es la misma
   propiedad que el módulo del art. 15 declara (decisión 10 de su cabecera) y la guarda no la altera.
