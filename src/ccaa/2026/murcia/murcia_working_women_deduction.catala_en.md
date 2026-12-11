> Module Murcia_working_women_deduction
> Using Fiscal_types

# W2-MU-15 — Deducción autonómica para mujeres trabajadoras por hijos menores de 18 años y personas dependientes

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (norma
`CCAA_MURCIA` del `sources/MANIFEST.json`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`,
líneas 461 a 480). Decreto Legislativo 1/2010, de 5 de noviembre, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes en la Región de Murcia en materia de tributos
cedidos. El tramo copiado no trae ninguna nota de consolidación `<small>`, así que no hay nada que
excluir.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **Cuantías del apartado 1 (art. 1.Catorce.1).** 300 euros por el primer hijo, 350 euros por el
   segundo y 400 euros por el tercero y sucesivos, más 400 euros por persona dependiente a cargo.
   El orden del hijo lo entrega el llamador en `birth_order` determinado por su fecha de nacimiento,
   computando todos los hijos con independencia de que generen derecho a la deducción (Manual de
   Renta 2025, recogido en el comentario de la `catala-metadata` congelada). Un `birth_order` menor
   que 1 es un dato fuera de dominio y no puede cobrar la cuantía del tercer hijo: cae en la del
   primer hijo (ADR 003 §4.4).
2. **Prorrateo por días trabajados (art. 1.Catorce.4 y ADR 006 §7).** El importe de cada cuantía del
   apartado 1 —también la de 400 euros por persona dependiente a cargo— es proporcional a los días
   trabajados. La proporción se calcula en `decimal` como «días trabajados ÷ días del período
   impositivo», con el denominador que aporta el llamador (365 en 2026, 366 en un año bisiesto)
   protegido con `Integer.max of (days_in_tax_period, 1)` y la fracción acotada en `[0, 1]`
   (ADR 003 §3.e.2). Los días de alta parcial cuentan enteros y con `days_worked = 0` la deducción
   es 0,00.
3. **Dónde se declaran los días trabajados.** La `catala-metadata` congelada cuelga `days_worked` de
   cada hijo porque es el único elemento de la lista, pero el dato es uno solo: los días que la
   contribuyente ha trabajado en el período, que el llamador repite en cada elemento (precondición).
   La cuantía por persona dependiente, que no tiene elemento propio donde declararlos, usa el factor
   del primer elemento de `entitled_children`; con la lista vacía se aplica la cuantía íntegra
   (factor 1,0), porque sin ningún día declarado no hay prorrateo que aplicar. Es una duda abierta
   del ticket, no una lectura del BOE.
4. **Límite de la suma de bases (art. 1.Catorce.2).** «No supere» es `<=` (ADR 003 §1.1): 20.000,00
   euros exactos en declaración individual y 40.000,00 en conjunta dan derecho a la deducción, y un
   céntimo más la quita. La comparación es `money` con `money`, exacta (ADR 003 §3.b), y una base
   negativa conserva su signo sin impedir el límite (ADR 003 §4.1).
5. **Requisitos de los apartados 3 y 5 (art. 1.Catorce.3 y 5).** La condición de persona dependiente
   —ascendiente mayor de 75 años o ascendiente o descendiente con un grado de discapacidad igual o
   superior al 65 por 100, con convivencia de más de 183 días al año—, el alta de la mujer en el
   régimen correspondiente de la Seguridad Social o mutualidad y la regla de que una misma persona no
   dé derecho a más de una de las cuantías del apartado 1 son hechos acreditados del llamador: el
   módulo los recibe resueltos en `requirements_met` y no los recalcula (ADR 003 §4.2 y §4.4). El
   umbral de 18 años del apartado 1 tampoco entra como edad: el llamador incluye en
   `entitled_children` solo los hijos menores de 18 años.
6. **Redondeo único por sumando (ADR 003 §3.d.1 y AGENTS.md §5.4).** Cada cuantía se compone en
   `decimal` —cuantía legal por la proporción de días— y se convierte a `money` una sola vez con
   `$1.00 * …`, de modo que no hay dos productos ni dos divisiones encadenados sobre `money`. La
   suma es `Money.sum` sobre importes ya redondeados y cada sumando y el total se acotan en `$0`
   (ADR 003 §4.1): una deducción en cuota nunca es negativa.
7. **Cadena de `label` / `exception` (ADR 003 §4.3).** La regla base del precepto no da derecho a la
   deducción —fuera del límite de bases del apartado 2 o sin los requisitos de los apartados 3 y 5—
   y la única excepción es el supuesto que sí lo da. No hay condiciones negativas que silencien un
   conflicto: los dos supuestos son excluyentes por su propia condición.

## Artículo 1.Catorce. Deducción autonómica para mujeres trabajadoras.

Catorce. Deducción autonómica para mujeres trabajadoras.

1\. Las mujeres que realicen una actividad por cuenta propia o ajena por la cual estén dadas de alta en el régimen correspondiente de la Seguridad Social o mutualidad, podrán deducir las siguientes cantidades por cada hijo menor de 18 años o persona dependiente a su cargo:

– 300 euros si se trata del primer hijo.

– 350 euros si se trata del segundo hijo.

– 400 euros si se trata del tercer hijo o sucesivos.

– 400 euros por persona dependiente a su cargo.

2\. Será requisito para la aplicación de la deducción que la cantidad resultante de la suma de la base imponible general y del ahorro no supere la cantidad de 20.000 euros en declaraciones individuales y 40.000 euros en declaraciones conjuntas.

3\. Se considera persona dependiente, a efectos de esta deducción, al ascendiente mayor de 75 años y al ascendiente o descendiente con un grado de discapacidad igual o superior al 65 por 100, cualquiera que sea su edad. Para la aplicación de la deducción será requisito que dicha persona conviva con el contribuyente durante más de ciento ochenta y tres días al año.

4\. El importe de la deducción por hijo a cargo se calculará de forma proporcional al número de días trabajados.

5\. Una misma persona no podrá dar derecho a la aplicación de más de una deducción de las previstas en el apartado 1.

## El `scope` del ticket

```catala-metadata
declaration structure MurciaWorkingWomanChild:
  # Art. 1.Catorce.1: el importe depende del orden del hijo menor de 18 años; el Manual 2025
  # precisa que «el número de orden de los hijos y/o descendientes vendrá determinado por su
  # fecha de nacimiento, computándose todos ellos con independencia de que generen derecho a
  # la deducción o no».
  data birth_order content integer
  # Art. 1.Catorce.4: «El importe de la deducción por hijo a cargo se calculará de forma
  # proporcional al número de días trabajados». El denominador es el número de días del
  # período impositivo (365 en 2026, 366 en un año bisiesto) y lo aporta el llamador; los días
  # de alta parcial cuentan enteros (ADR 006 §7).
  data days_worked content integer

declaration scope MurciaWorkingWomenDeduction:
  # Art. 1.Catorce.1: «300 euros si se trata del primer hijo», «350 euros si se trata del
  # segundo hijo», «400 euros si se trata del tercer hijo o sucesivos» y «400 euros por
  # persona dependiente a su cargo».
  input entitled_children content list of MurciaWorkingWomanChild
  input dependent_persons_count content integer
  input days_in_tax_period content integer
  # Art. 1.Catorce.2: la suma de las bases imponibles no puede superar 20.000 euros en
  # declaraciones individuales ni 40.000 en declaraciones conjuntas.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 1.Catorce.3 y 5: persona dependiente (ascendiente mayor de 75 años o ascendiente o
  # descendiente con discapacidad igual o superior al 65 por 100) que conviva más de 183
  # días y que no dé derecho a más de una de las cuantías del apartado 1 (hecho acreditado
  # del llamador).
  input requirements_met content boolean
  # ADR 006 §7: el prorrateo por días trabajados alcanza a todas las cuantías del apartado 1,
  # también a los 400 euros por persona dependiente a cargo, porque el Manual de Renta 2025 lo
  # dice así: `factor = días trabajados ÷ días del período`, en `decimal`.
  internal apportionment_factor content decimal
  internal amount_per_child content list of decimal
  internal dependent_person_amount content decimal
  internal income_limit_met content boolean
  output working_women_deduction content money
```

## Artículo 1.Catorce. Cálculo de la deducción

Cada cuantía del apartado 1 se arrastra en `decimal` y se convierte a `money` una sola vez
(ADR 003 §3.d.1); el prorrateo por días trabajados y la suma se hacen sobre esos importes ya
redondeados, sin encadenar productos sobre `money`.

```catala
scope MurciaWorkingWomenDeduction:
  # Art. 1.Catorce.1: cuantía legal por hijo según su número de orden —300 euros el primero,
  # 350 el segundo y 400 el tercero y sucesivos— multiplicada por la proporción de días
  # trabajados del art. 1.Catorce.4. La cuantía legal y la proporción se componen en `decimal`
  # y la conversión a `money` del sumando es única (ADR 003 §3.d.1). La proporción se acota en
  # `[0, 1]` (ADR 003 §3.e.2) y el denominador del período se protege con `Integer.max`, de modo
  # que un período de cero días no divide por cero.
  definition amount_per_child equals
    map each child among entitled_children to
      (let legal_amount equals
         (if child.birth_order <= 1 then 300.0
          else if child.birth_order = 2 then 350.0
          else 400.0)
       in
       let working_days_factor equals
         Decimal.min of 1.0, (Decimal.max of 0.0,
           ((decimal of (Integer.max of (child.days_worked, 0)))
            / (decimal of (Integer.max of (days_in_tax_period, 1)))))
       in legal_amount * working_days_factor)

  # Art. 1.Catorce.4 y ADR 006 §7: el prorrateo alcanza también a los 400 euros por persona
  # dependiente a cargo. Los días trabajados son un único dato de la contribuyente que el
  # llamador repite en cada elemento de `entitled_children` (precondición del contrato), así que
  # el factor de la cuantía por persona dependiente es el del primer elemento; con la lista
  # vacía no hay días declarados y se aplica la cuantía íntegra (factor 1,0).
  definition apportionment_factor equals
    match (List.nth_element of entitled_children, 1) with pattern
    -- Absent: 1.0
    -- Present content child:
      Decimal.min of 1.0, (Decimal.max of 0.0,
        ((decimal of (Integer.max of (child.days_worked, 0)))
         / (decimal of (Integer.max of (days_in_tax_period, 1)))))

  # Art. 1.Catorce.1, último guion: «400 euros por persona dependiente a su cargo», prorrateados
  # por los días trabajados (ADR 006 §7) y con suelo en cero (ADR 003 §4.1). Un contador de
  # personas dependientes fuera de dominio no puede restar cuantía: se acota en cero.
  definition dependent_person_amount equals
    Decimal.max of 0.0,
      (400.0 * apportionment_factor
       * (decimal of (Integer.max of (dependent_persons_count, 0))))

  # Art. 1.Catorce.2: «no supere la cantidad de 20.000 euros en declaraciones individuales y
  # 40.000 euros en declaraciones conjuntas». «No supere» es `<=` (ADR 003 §1.1) y la comparación
  # es `money` con `money`, exacta (ADR 003 §3.b). Una base negativa conserva su signo y no impide
  # el límite (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $20,000.00
    else (general_tax_base + savings_tax_base) <= $40,000.00

  # Art. 1.Catorce.2, 3 y 5: con la suma de las bases por encima del límite de la modalidad, o sin
  # los requisitos de los apartados 3 y 5 (persona dependiente con convivencia de más de 183 días,
  # alta de la mujer en la Seguridad Social o mutualidad y una sola cuantía por persona), no hay
  # deducción. Es la regla base del precepto y no niega la excepción: es el supuesto que queda sin
  # derecho.
  label no_right_to_working_women_deduction_art_1_catorce_2_and_3
  definition working_women_deduction equals $0

  # Art. 1.Catorce.1 y 4: cuantías por hijo menor de 18 años y por persona dependiente a cargo,
  # prorrateadas por días trabajados. La suma se hace sobre importes ya redondeados —un solo
  # redondeo por sumando, ADR 003 §3.d.1— y el total se acota en `$0` porque una deducción en cuota
  # nunca es negativa (ADR 003 §4.1).
  label working_women_deduction_art_1_catorce_1
  exception no_right_to_working_women_deduction_art_1_catorce_2_and_3
  definition working_women_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    (Money.max of $0,
      ((Money.sum of (map each amount among amount_per_child to $1.00 * amount))
       + ($1.00 * dependent_person_amount)))
```

