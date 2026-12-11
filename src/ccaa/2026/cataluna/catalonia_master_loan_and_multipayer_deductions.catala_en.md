> Module Catalonia_master_loan_and_multipayer_deductions
> Using Fiscal_types

# W2-CT-07 — Deducciones sin porcentaje ni base acotada: intereses de préstamos de máster y doctorado y diferencia de cuotas por más de un pagador (arts. 612-5 y 612-10)

Las dos deducciones catalanas de la cuota íntegra autonómica que reúne este módulo comparten la forma
—ninguna tiene tipo porcentual ni base acotada, y las dos se resuelven con un importe que entrega el
llamador o con una resta de importes legales— pero no se relacionan entre sí: la del art. 612-5 deduce
«el importe de los intereses pagados» de un préstamo de la Agencia de Gestión de Ayudas Universitarias
e Investigación y la del art. 612-10 deduce «el importe que resulte de restar de la cuota íntegra
autonómica la cuota íntegra estatal». Cada una tiene su `scope` y su salida propia; el módulo no las
suma ni las agrega, porque esa agregación corresponde al integrador autonómico.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 316 a 320 para el art. 612-5 y 380 a 384 para el art. 612-10: los dos artículos enteros, con el
apartado 2 del art. 612-5 (justificación documental) y el apartado 2 del art. 612-10 (exclusión de
quien se acoge al procedimiento especial de retenciones del art. 89.A) RIRPF). Se omiten las notas
`<small>` de consolidación, que son historial de reformas y no texto articulado, y ninguna de las dos
redacciones cambia con las notas «Téngase en cuenta» de la comunidad (`sources/README.md`: el único
precepto catalán con redacción de 2027 en el cuerpo es el art. 684-2, y el módulo no lo cita).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El art. 612-5 no tiene tipo ni tope: la deducción es el importe íntegro de los intereses.** «Los
   contribuyentes pueden deducir el importe de los intereses pagados en el periodo impositivo» no fija
   porcentaje, límite ni base máxima, así que la salida es el importe que entrega el llamador, sin
   multiplicar ni recortar. Un importe de 12.000 euros de intereses devenga 12.000 euros de deducción.
2. **La procedencia del préstamo y su importe son datos del llamador.** El art. 612-5.1 acota el
   beneficio a los préstamos «concedidos a través de la Agencia de Gestión de Ayudas Universitarias e
   Investigación para la financiación de estudios de máster y de doctorado», y el apartado 2 lo
   condiciona a «la justificación documental adecuada y suficiente». El módulo no reclasifica la
   convocatoria ni revisa el certificado —no están en `sources/`—: recibe el hecho ya resuelto en
   `ageur_loan_interest_paid` (ADR 003 §4.2 y §4.4).
3. **Suelo `$0` en la deducción del art. 612-5.** Un interés pagado negativo es un error de quien llama
   (ADR 003 §4.4), pero el importe de una deducción en cuota nunca es negativo (ADR 003 §4.1), así que
   la salida se acota con `Money.max of (…, $0)` y no hereda el signo.
4. **El art. 612-10.1 es una resta exacta en `money`, sin cadena en `decimal`.** Las dos cuotas íntegras
   llegan ya redondeadas al céntimo —`regional_gross_tax` del art. 73 LIRPF y `state_gross_tax` de los
   arts. 62 a 66 LIRPF, publicadas por la Oleada 2 y la Oleada 1—, y restarlas es una sola operación
   exacta en céntimos: no hay producto ni división que arrastrar (ADR 003 §3.b y §3.c.2, y la nota de
   redondeo del backlog). El módulo no reimplementa ninguna escala.
5. **«Siempre que la diferencia sea positiva» es `>` estricto sobre `$0`.** El umbral del ticket es
   `$0` y el límite pertenece al tramo que cierra (ADR 003 §1.1 y §1.2): con diferencia de 0,00 euros
   no hay deducción y con 0,01 euros sí. La diferencia negativa tampoco devenga nada, y no se acumula
   ni se compensa con otra deducción.
6. **El art. 612-10.2 es una exclusión del supuesto, no una condición negativa del cálculo.** «Esta
   deducción no resulta aplicable a los contribuyentes que se hayan acogido o se puedan acoger al
   procedimiento especial de retenciones regulado en el artículo 89.A) del Reglamento»: se modela con
   `label`/`exception` encadenada sobre la regla del apartado 1 (`AGENTS.md` §1.2), y el booleano del
   llamador `special_withholding_procedure_applies` recoge el hecho ya calificado.
7. **Las remisiones a los arts. 96 LIRPF y 89.A) RIRPF son hechos del llamador.** El art. 612-10.1
   exige que el contribuyente «resulte obligado a presentar la declaración […] de acuerdo con lo que
   dispone el artículo 96»: esa obligación ya la resuelve `Filing_obligation_and_modelo100` (W1-20) y
   el módulo no la recalcula; del art. 89.A) RIRPF solo entra el hecho de acogerse o poder acogerse, sin
   modelar el procedimiento.

Umbrales de frontera: el único umbral del ticket es `$0`, el suelo de la diferencia del art. 612-10.1,
y se prueba en `-$0.01`, `$0.00` y `$0.01`; la clase de entrada `negative_money` se cubre con intereses
y con cuotas íntegras negativas. Los tests están en
`src/ccaa/tests/test_catalonia_master_loan_and_multipayer_deductions.catala_en.md`.

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, ticket
`W2-CT-07`, huella `623105c68690d69e2469710ce95ef91557ef8e2fb1ac4c5d3f41fccc299cd76d`). No se modifica
sin pasar por el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CataloniaMasterLoanInterestDeduction:
  # Art. 612-5.1 del Decreto Legislativo 1/2024: «Los contribuyentes pueden deducir el
  # importe de los intereses pagados en el periodo impositivo correspondiente a los préstamos
  # concedidos a través de la Agencia de Gestión de Ayudas Universitarias e Investigación
  # para la financiación de estudios de máster y de doctorado». Sin tipo ni tope propio.
  input ageur_loan_interest_paid content money
  output master_loan_interest_deduction content money

declaration scope CataloniaMultiplePayersDeduction:
  # Art. 612-10.1: «una deducción por el importe que resulte de restar de la cuota íntegra
  # autonómica la cuota íntegra estatal, siempre que la diferencia sea positiva».
  input regional_gross_tax content money
  input state_gross_tax content money
  # Art. 612-10.2: «no resulta aplicable a los contribuyentes que se hayan acogido o se
  # puedan acoger al procedimiento especial de retenciones regulado en el artículo 89.A) del
  # Reglamento».
  input special_withholding_procedure_applies content boolean
  internal gross_tax_difference content money
  internal deduction_applies content boolean
  output multiple_payers_deduction content money
```

## Artículo 612-5. Deducción por el pago de intereses de préstamos para los estudios de máster y de doctorado.

1\. Los contribuyentes pueden deducir el importe de los intereses pagados en el periodo impositivo correspondiente a los préstamos concedidos a través de la Agencia de Gestión de Ayudas Universitarias e Investigación para la financiación de estudios de máster y de doctorado.

2\. Esta deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad.

El apartado 1 no fija porcentaje, límite ni base máxima: la deducción es el importe de los intereses
pagados en el período, ni un céntimo más ni un céntimo menos. El apartado 2 añade una condición de
acreditación documental que el llamador resuelve fuera del módulo: el `scope` recibe el importe ya
acreditado y no comprueba la convocatoria ni el certificado. La salida `master_loan_interest_deduction`
se acota en `$0` para que un importe negativo fuera de contrato no genere una deducción negativa
(ADR 003 §4.1).

```catala
scope CataloniaMasterLoanInterestDeduction:
  # Art. 612-5.1: «deducir el importe de los intereses pagados en el periodo impositivo». La
  # deducción es el importe íntegro, sin tipo porcentual ni tope propio: no hay producto ni
  # división que arrastrar (nota de redondeo del ticket y ADR 003 §3.b). El suelo en `$0` es la
  # regla del ADR 003 §4.1: un interés negativo es un error de quien llama (ADR 003 §4.4) y la
  # deducción no hereda el signo.
  # -- ageur_loan_interest_paid: intereses pagados en el período de préstamos concedidos por la
  #    Agencia de Gestión de Ayudas Universitarias e Investigación para estudios de máster y de
  #    doctorado, ya acreditados por el llamador (art. 612-5.2).
  definition master_loan_interest_deduction equals
    Money.max of (ageur_loan_interest_paid, $0)
```

## Artículo 612-10. Deducción por obligación de presentar la declaración del impuesto sobre la renta de las personas físicas por razón de tener más de un pagador.

1\. Los contribuyentes que, como consecuencia de tener más de un pagador de rendimientos del trabajo, resulten obligados a presentar la declaración del impuesto, de acuerdo con lo que dispone el artículo 96 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, se pueden aplicar una deducción por el importe que resulte de restar de la cuota íntegra autonómica la cuota íntegra estatal, siempre que la diferencia sea positiva.

2\. Esta deducción no resulta aplicable a los contribuyentes que se hayan acogido o se puedan acoger al procedimiento especial de retenciones regulado en el artículo 89.A) del Reglamento del impuesto sobre la renta de las personas físicas aprobado por el Real decreto 439/2007, de 30 de marzo.

El apartado 1 fija la magnitud: la cuota íntegra autonómica menos la cuota íntegra estatal, y solo si la
diferencia es positiva. El apartado 2 excluye del supuesto a quien se haya acogido o pueda acogerse al
procedimiento especial de retenciones del art. 89.A) RIRPF, y esa exclusión se encadena como
`label`/`exception` y no como condición negativa del cálculo (`AGENTS.md` §1.2). Las dos cuotas llegan
calculadas —del art. 73 LIRPF la autonómica y de los arts. 62 a 66 LIRPF la estatal— y la obligación de
declarar del art. 96 LIRPF es un hecho que el llamador aporta ya resuelto; el módulo no reimplementa
ninguna escala ni recalcula la obligación de declarar.

```catala
scope CataloniaMultiplePayersDeduction:
  # Art. 612-10.1: «el importe que resulte de restar de la cuota íntegra autonómica la cuota
  # íntegra estatal». Las dos cuotas llegan ya redondeadas al céntimo desde sus módulos (el
  # art. 73 LIRPF y los arts. 62 a 66 LIRPF), así que la resta es una sola operación exacta en
  # `money` y no hay cadena en `decimal` que arrastrar (ADR 003 §3.b y §3.c.2).
  # -- regional_gross_tax: cuota íntegra autonómica del art. 73 LIRPF, suma de las cuotas de
  #    las bases general y del ahorro (salida de `Catalonia_tax_liability`).
  # -- state_gross_tax: cuota íntegra estatal de los arts. 62 a 66 LIRPF, ya publicada por la
  #    Oleada 1 (salida de `State_gross_tax`).
  definition gross_tax_difference equals regional_gross_tax - state_gross_tax

  # Art. 612-10.1: «siempre que la diferencia sea positiva». Positiva es `>` estricto sobre
  # `$0` (ADR 003 §1.1 y §1.2): una diferencia de 0,00 euros no devenga deducción y 0,01 sí.
  # Art. 612-10.2: la deducción «no resulta aplicable» a quien se haya acogido o pueda acogerse
  # al procedimiento especial de retenciones del art. 89.A) RIRPF; el hecho lo aporta el
  # llamador y se recoge aquí como condición del supuesto, no para silenciar un conflicto.
  # -- special_withholding_procedure_applies: el contribuyente se ha acogido o puede acogerse
  #    al procedimiento especial de retenciones del art. 89.A) RIRPF (art. 612-10.2).
  definition deduction_applies equals
    gross_tax_difference > $0
    and not (special_withholding_procedure_applies)

  # Fuera del supuesto del art. 612-10.1 —diferencia no positiva— o del apartado 2 —procedimiento
  # especial de retenciones—, la deducción no existe y la salida es `$0`.
  label multiple_payers_deduction_presuppositions_not_met
  definition multiple_payers_deduction equals $0

  # Art. 612-10.1: la deducción es la diferencia positiva entre la cuota íntegra autonómica y la
  # cuota íntegra estatal. Al ser una resta exacta en `money`, la salida no vuelve a redondearse.
  label multiple_payers_deduction_art_612_10_1
  exception multiple_payers_deduction_presuppositions_not_met
  definition multiple_payers_deduction
  under condition deduction_applies
  consequence equals gross_tax_difference
```
