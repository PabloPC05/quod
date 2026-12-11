> Module Canarias_foster_care_and_childcare_deductions
> Using Fiscal_types

# Canarias — Artículos 11 bis y 12: deducción por acogimiento de menores y deducción por gastos de custodia en guarderías

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se copian las líneas 399 a 409 (art. 11 bis) y 437 a 463 (art. 12), que
son el cuerpo vigente en 2026. Las ocho notas `<small>` de consolidación se transcriben como viñetas
—`>` al principio de línea es una directiva de Catala y no se puede reproducir tal cual—, conforme a
`sources/README.md`: son historial de reformas y no forman parte del texto articulado. El fichero
fijado no contiene redacción con efectos 1 de enero de 2027 (`AGENTS.md` §5.10).

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **El denominador del prorrateo por días es el periodo impositivo, y el *scope* no lo recibe
   (art. 11 bis.1).** «Si la convivencia es inferior al periodo impositivo, la cuantía de la
   deducción se prorrateará por los días reales de convivencia en el periodo impositivo»: el
   denominador son los días del periodo, y la `catala-metadata` congelada solo aporta
   `foster_care_days_in_period`. Se fija en 365 días —el periodo de 2026, el ejercicio del
   repositorio— con la proporción acotada en `[0, 1]`, de modo que los 366 días de un año bisiesto
   o cualquier día de más siguen dando la cuantía íntegra y no una cuantía superior a los 330 euros.
   Queda como duda abierta en el cierre del ticket, porque en un año bisiesto un día menos de
   convivencia se prorratea aquí sobre 365 y no sobre 366.
2. **La adopción del menor en el periodo impositivo anula la cuantía de ese menor (art. 11 bis.2).**
   «No dará lugar a esta deducción cuando la adopción del menor se produzca durante el periodo
   impositivo»: el hecho llega del llamador en `adopted_within_period` y la cuantía de ese menor es
   cero, sin afectar a los demás menores de la lista.
3. **El prorrateo entre contribuyentes del art. 11 bis.3 es una fracción en `[0, 1]` con el divisor
   blindado.** «Cuando dos o más contribuyentes tengan derecho a esta deducción y no opten o no
   puedan optar por la tributación conjunta, la deducción se prorrateará entre ellos por partes
   iguales»: el divisor se protege con `Integer.max of (…, 1)` y la fracción se acota en `[0, 1]`
   (ADR 003 §3.e.2), así que un cero en `taxpayers_sharing_deduction` —dato fuera de dominio del
   llamador, clase `zero_divisor` del ticket— no revienta la división ni deja de dar la cuantía
   íntegra al único declarante.
4. **El tope de 530 euros es por descendiente y se aplica después del 18 % (art. 12.1).** «el 18%
   de las cantidades satisfechas ... con un máximo de 530 euros anuales por cada descendiente»: el
   porcentaje recae sobre el gasto de cada descendiente y el máximo se agota descendiente a
   descendiente, no por declaración. Cada elemento de `childcare_expenses` es un descendiente.
5. **La renta del art. 12.2 es la base imponible general más la del ahorro.** «no hayan obtenido
   rentas por importe superior a 46.455 euros ... si la renta de la unidad familiar no excede de
   61.770 euros»: el art. 17 del mismo texto refundido ordena entender por «renta» la base imponible
   general y del ahorro, y es la lectura ya fijada para la misma expresión en el ADR 006 §5 y §6.
   «No superior a» y «no excede de» son cotas cerradas (ADR 003 §1.1): 46.455,00 y 61.770,00 euros
   exactos conservan la deducción y el céntimo siguiente la retira. En tributación conjunta se mide
   la renta de la unidad familiar, que es la que declara el llamador.
6. **La proporción por meses del art. 12.3 es por descendiente y alcanza al 18 % y al tope.** «La
   deducción y el límite a la misma en el periodo impositivo en el que el niño cumpla los 3 años se
   calcularán de forma proporcional al número de meses en que se cumplan los requisitos»: el mes
   entra en `months_meeting_requirements` de cada descendiente contado por el llamador, y la
   proporción `meses ÷ 12`, acotada en `[0, 1]`, multiplica tanto el importe del porcentaje como el
   tope de 530 euros. Las dos lecturas —`min(18 % × gasto; 530) × meses ÷ 12` y
   `min(18 % × gasto × meses ÷ 12; 530 × meses ÷ 12)`— dan el mismo resultado porque la proporción
   es el mismo factor en los dos lados del mínimo, y aquí se escribe la primera, que es la que deja
   el tope legal visible en el código.
7. **El interno `period_share` es la cobertura del periodo de la declaración.** La `catala-metadata`
   congelada declara un solo `period_share` por *scope* y el cómputo por meses del art. 12.3 es por
   descendiente, así que el reparto se hace dentro de `childcare_amounts` con los meses de cada uno
   y `period_share` publica la proporción del descendiente que más meses cumple, para que el
   llamador pueda auditar el conjunto. La forma del interno es de la spec congelada y no se cambia
   aquí, y por eso `clerk typecheck` avisa de que `period_share` no contribuye a ninguna salida: el
   aviso es el reflejo exacto del desajuste entre la spec y el precepto, y no se silencia con un uso
   artificial del interno. Queda como duda abierta en el cierre del ticket.
8. **La edad de tres años y la factura son del llamador (art. 12.1 y 12.4).** «Por los descendientes
   menores de 3 años» y la asimilación de la tutela o el acogimiento no remunerado son la
   cualificación del descendiente; la factura del Real Decreto 1619/2012 y el número de
   identificación fiscal de la guardería son obligaciones de acreditación. Ninguna de ellas es una
   magnitud del cálculo (ADR 003 §4.2): la lista de entradas solo lleva descendientes que ya dan
   derecho a la deducción en el periodo.
9. **Suelo en `$0` en cada deducción y en cada sumando (ADR 003 §4.1).** Los dos artículos son
   minoraciones de la cuota íntegra autonómica: un gasto negativo —entrada fuera de dominio, clase
   `negative_money` del ticket— se acota en `$0` antes del porcentaje y las dos salidas se acotan en
   `$0`.
10. **Un solo redondeo por resultado legal (ADR 003 §3.d).** El porcentaje, el tope, el prorrateo
    por días o meses y el reparto entre contribuyentes se componen en `decimal` y se convierten a
    `money` una sola vez por menor o descendiente; después solo se suman importes ya redondeados.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/canarias.json`, ticket `W2-CA-13`, huella
`3c54c47d18a0bf80b18c1cfff7e1fbf56002061f57917d05a980e2eea16c327d`, reproducida aquí completa y sin
cambios. No se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

```catala-metadata
declaration structure CanariasFosteredMinor:
  # Art. 11 bis.1: «Si la convivencia es inferior al periodo impositivo, la cuantía de la
  # deducción se prorrateará por los días reales de convivencia en el periodo impositivo».
  data foster_care_days_in_period content integer
  # Art. 11 bis.2: «No dará lugar a esta deducción cuando la adopción del menor se produzca
  # durante el periodo impositivo».
  data adopted_within_period content boolean
  # Art. 11 bis.3: prorrateo por partes iguales entre los contribuyentes con derecho.
  data taxpayers_sharing_deduction content integer

declaration structure CanariasChildcareExpense:
  # Art. 12.1: cantidades satisfechas por la custodia en guarderías autorizadas de
  # descendientes menores de tres años.
  data deductible_expenses content money
  # Art. 12.3: «la deducción y el límite a la misma en el periodo impositivo en el que el
  # niño cumpla los 3 años se calcularán de forma proporcional al número de meses en que se
  # cumplan los requisitos».
  data months_meeting_requirements content integer
  data taxpayers_sharing_deduction content integer

declaration scope CanariasFosterCareDeduction:
  # Art. 11 bis.1: 330 euros por cada menor en régimen de acogimiento familiar de urgencia,
  # temporal o permanente.
  input fostered_minors content list of CanariasFosteredMinor
  internal foster_care_amounts content list of decimal
  output foster_care_deduction content money

declaration scope CanariasChildcareDeduction:
  # Art. 12.1: el 18 % de las cantidades satisfechas por gastos de custodia en guarderías
  # autorizadas, con un máximo de 530 euros anuales por cada descendiente.
  input childcare_expenses content list of CanariasChildcareExpense
  # Art. 12.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal period_share content decimal
  internal childcare_amounts content list of decimal
  output childcare_deduction content money
```

## Artículo 11 bis. Deducción por acogimiento de menores.

1\. Los contribuyentes podrán deducir la cantidad de 330 euros por cada menor en régimen de acogimiento familiar de urgencia, temporal o permanente previsto en el artículo 173 bis del Código Civil, siempre que convivan con el menor en la totalidad del periodo impositivo. Si la convivencia es inferior al periodo impositivo, la cuantía de la deducción se prorrateará por los días reales de convivencia en el periodo impositivo.

2\. No dará lugar a esta deducción cuando la adopción del menor se produzca durante el periodo impositivo.

3\. Cuando dos o más contribuyentes tengan derecho a esta deducción y no opten o no puedan optar por la tributación conjunta, la deducción se prorrateará entre ellos por partes iguales.

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.7 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se añade, con efectos desde el 1 de enero de 2017, por la disposición final 8.7 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

## Artículo 12. Deducción por gastos de custodia en guarderías.

1\. Por los descendientes menores de 3 años, los progenitores o tutores con quienes convivan podrán deducirse el 18% de las cantidades satisfechas en el periodo impositivo por los gastos de custodia en guarderías autorizadas para su apertura y funcionamiento, con un máximo de 530 euros anuales por cada descendiente.

Se asimilan a descendientes aquellas personas vinculadas con el contribuyente por razón de tutela o acogimiento no remunerado, en los términos previstos en la legislación vigente.

Los gastos citados se deberán justificar a través de factura que debe cumplir todas las condiciones establecidas en el reglamento por el que se regulan las obligaciones de facturación aprobado por el Real Decreto 1619/2012, de 30 de noviembre. La factura recibida por el contribuyente deberá conservarse durante el plazo de prescripción, admitiéndose copia de esta en el supuesto de que dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta.

2\. Son requisitos, para poder practicar esta deducción, que los contribuyentes no hayan obtenido rentas por importe superior a 46.455 euros en el periodo impositivo. En el supuesto de tributación conjunta, este requisito se entenderá cumplido si la renta de la unidad familiar no excede de 61.770 euros.

3\. Cuando dos o más contribuyentes tengan derecho a la deducción y no opten, o no puedan optar, por la tributación conjunta, su importe se prorrateará entre ellos por partes iguales.

La deducción y el límite a la misma en el periodo impositivo en el que el niño cumpla los 3 años se calcularán de forma proporcional al número de meses en que se cumplan los requisitos previstos en el presente artículo.

4\. La aplicación de la presente deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal de la guardería autorizada y del importe abonado en el periodo impositivo.

- <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.8 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.9 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2023, el apartado 2 por la disposición final 10.2 de la Ley 7/2023, de 27 de diciembre. [Ref. BOE-A-2024-10011](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-10011)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2017, por la disposición final 8.9 de la Ley 7/2017, de 27 de diciembre. [Ref. BOE-A-2018-1684](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-1684)</small>

- <small>Se modifica el apartado 2 por el art. 45.7 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

- <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>

```catala
scope CanariasFosterCareDeduction:
  # Art. 11 bis.1, 11 bis.2 y 11 bis.3: 330 euros por menor y año, prorrateados «por los días
  # reales de convivencia en el periodo impositivo» cuando la convivencia es inferior al periodo,
  # repartidos «por partes iguales» entre los contribuyentes con derecho y a cero cuando «la
  # adopción del menor se produzca durante el periodo impositivo». La proporción de días y la
  # parte de cada cotitular se componen en `decimal`, acotadas en `[0, 1]` (ADR 003 §3.e.2), y el
  # importe de cada menor se convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d).
  definition foster_care_amounts equals
    map each minor among fostered_minors to
      let cohabitation_share equals
        Decimal.min of 1.0,
          (Decimal.max of 0.0,
            ((decimal of minor.foster_care_days_in_period) / 365.0))
      in
      let taxpayer_share equals
        Decimal.min of 1.0,
          (Decimal.max of 0.0,
            (1.0 / (decimal of (Integer.max of (minor.taxpayers_sharing_deduction, 1)))))
      in
      if minor.adopted_within_period then 0.0
      else (decimal of $330.00) * cohabitation_share * taxpayer_share

  # Art. 11 bis: la deducción es la suma de las cuantías de los menores, cada una redondeada ya
  # una sola vez, y no puede ser negativa (ADR 003 §4.1).
  definition foster_care_deduction equals
    Money.max of $0,
      (Money.sum of
         (map each amount among foster_care_amounts to $1.00 * amount))
```

```catala
scope CanariasChildcareDeduction:
  # Art. 12.2: «que los contribuyentes no hayan obtenido rentas por importe superior a 46.455
  # euros en el periodo impositivo. En el supuesto de tributación conjunta, este requisito se
  # entenderá cumplido si la renta de la unidad familiar no excede de 61.770 euros». «No superior»
  # y «no excede de» son cotas cerradas (ADR 003 §1.1) y la renta es la base imponible general más
  # la del ahorro (art. 17 del texto refundido y ADR 006 §5 y §6).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $46,455.00
    else (general_tax_base + savings_tax_base) <= $61,770.00

  # Art. 12.3: proporción del periodo de la declaración, en `[0, 1]`. El cómputo por meses es por
  # descendiente (nota 6) y cada cuantía de `childcare_amounts` aplica el suyo; este interno
  # publica la proporción del descendiente que más meses cumple (nota 7). Con la lista vacía no
  # hay elemento que maximizar y la proporción es la del periodo completo.
  definition period_share equals
    let month_shares equals
      map each expense among childcare_expenses to
        Decimal.min of 1.0,
          (Decimal.max of 0.0,
            ((decimal of expense.months_meeting_requirements) / 12.0))
    in
    match (List.nth_element of
             (list of share among month_shares such that
                for all other among month_shares we have other <= share),
           1) with pattern
    -- Absent: 1.0
    -- Present content share: share

  # Art. 12.1, 12.2 y 12.3: el 18 % de las cantidades satisfechas por cada descendiente, con el
  # máximo de 530 euros anuales por descendiente, proporcional a los meses en que se cumplen los
  # requisitos y repartido por partes iguales entre los contribuyentes con derecho. El gasto se
  # acota en `$0` (ADR 003 §4.1), los tres factores se componen en `decimal` y el importe de cada
  # descendiente se convierte a `money` una sola vez (ADR 003 §3.d). Sin el requisito de renta del
  # art. 12.2 no se practica la deducción de ningún descendiente.
  definition childcare_amounts equals
    map each expense among childcare_expenses to
      let capped_amount equals
        Decimal.min of (decimal of $530.00),
          (18% * (decimal of (Money.max of $0, expense.deductible_expenses)))
      in
      let months_share equals
        Decimal.min of 1.0,
          (Decimal.max of 0.0,
            ((decimal of expense.months_meeting_requirements) / 12.0))
      in
      let taxpayer_share equals
        Decimal.min of 1.0,
          (Decimal.max of 0.0,
            (1.0 / (decimal of (Integer.max of (expense.taxpayers_sharing_deduction, 1)))))
      in
      if income_limit_met
      then capped_amount * months_share * taxpayer_share
      else 0.0

  # Art. 12: la deducción es la suma de las cuantías de los descendientes, cada una redondeada ya
  # una sola vez, y no puede ser negativa (ADR 003 §4.1).
  definition childcare_deduction equals
    Money.max of $0,
      (Money.sum of
         (map each amount among childcare_amounts to $1.00 * amount))
```
