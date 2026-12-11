> Module Valencia_school_materials_deduction
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículo 4.Uno.v). Deducción por cantidades destinadas a la adquisición de material escolar

Deducción de cuantía fija de la cuota íntegra autonómica valenciana: 110 euros por cada hijo o
hija, o persona acogida o con delegación de guarda con fines de adopción, que a la fecha del
devengo esté escolarizada en educación primaria, educación secundaria obligatoria o en unidades de
educación especial en un centro público o privado concertado. La letra no retribuye un gasto —no
pide factura ni recibo del material—, sino la concurrencia de los tres requisitos del precepto: el
derecho al mínimo por descendientes de cada persona computada, la situación de desempleo del
contribuyente —o de su pareja, si conviven— y el límite de base liquidable del art. 4.Cuatro.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, `BOE-A-1998-8202`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`, líneas 590 a 604, que son las que declara `source_lines`
del ticket). El módulo no cita texto de la redacción con efectos 1 de enero de 2027: la nota
«Téngase en cuenta» de la ley alcanza al artículo 2 —la escala— y no al artículo 4.

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **La cuantía es fija por persona escolarizada y no un porcentaje del gasto.** La letra concede
   «110 euros por hijo o hija o persona acogida»; el precepto no pide factura ni recibo del
   material escolar, así que el `scope` no recibe importe alguno del gasto y el recuento de
   personas llega ya depurado por el llamador. El importe no tiene tramos ni techo propio: dos
   personas escolarizadas devengan 220 euros.
2. **El coeficiente del art. 4.Cinco minora el importe (ADR 005 §12).** La letra v) está en la
   lista de deducciones de cuantía fija del ADR, de modo que el coeficiente del art. 4.Cinco
   multiplica los 110 euros por persona y no un límite. La base liquidable y el coeficiente llegan
   resueltos de `Valencia_deduction_limits` (W2-CV-03) en `general_income_limit_met` y
   `deduction_amount_coefficient`: el módulo no recalcula ni los 30.000/47.000 euros del art.
   4.Cuatro ni el porcentaje de minoración.
3. **El requisito 1 es del llamador.** «Que las personas que den derecho a la aplicación de la
   deducción den derecho, a su vez, a la aplicación del correspondiente mínimo por
   descendientes»: el recuento `eligible_children_count` cuenta solo a las personas que cumplen
   ese requisito, además de la escolarización del párrafo primero. El módulo no reclasifica a nadie
   ni comprueba convivencia ni rentas (ADR 003 §4.2).
4. **El requisito 2 se cumple por el contribuyente o por su pareja.** «Cuando los padres,
   acogedores o guardadores vivan juntos esta circunstancia podrá cumplirse por su pareja»: el
   desempleo con inscripción como demandante de empleo llega en un único booleano
   `unemployed_and_registered` que el llamador afirma cuando lo cumple el contribuyente o, si
   conviven, su pareja. El `scope` no recibe el parentesco ni la convivencia por separado porque el
   precepto no los gradúa: o se cumple el requisito, o no hay deducción.
5. **El prorrateo por días se acota en `[0, 1]` (ADR 003 §3.e.2).** «El importe de esta deducción
   se prorrateará por el número de días del periodo impositivo en los que se cumpla el requisito
   del anterior apartado 2»: la fracción es días que cumplen el requisito partido por los días del
   período, y se acota entre 0 y 1 para que un dato fuera de dominio no multiplique la deducción
   por encima de su importe legal —un período de 365 días con 400 días de desempleo devuelve el
   importe entero, no un 9,6 % de más—. El divisor se acota con `Integer.max` para que un cero
   fuera de contrato no llegue nunca al denominador.
6. **El reparto entre declarantes es «por partes iguales».** «Cuando dos contribuyentes
   declarantes tengan derecho a la aplicación de esta deducción, su importe se prorrateará entre
   ellos por partes iguales»: la fracción es 1 entre el número de contribuyentes con derecho, con
   el divisor acotado a 1 por la misma razón. Es un reparto del importe ya formado, no de la
   cuantía por persona.
7. **Redondeo único (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** El producto del recuento por los 110
   euros, el coeficiente, el reparto entre declarantes y el prorrateo por días se arrastran en
   `decimal` y la conversión a `money` es una sola, al final, con `$1.00 * (…)`. Encadenar dos
   productos o divisiones sobre `money` redondearía dos veces: con tres personas y tres
   contribuyentes, 330 ÷ 3 = 110,00 euros, mientras que truncar antes de repartir daría 109,99.
8. **Acotación a $0 (ADR 003 §4.1).** Una deducción en cuota es una minoración y nunca es
   negativa: un recuento de personas negativo o un coeficiente negativo son datos fuera de
   dominio y devuelven `$0`, no un importe negativo.
9. **Precondiciones del llamador (ADR 003 §4.4).** Los días del período son mayores que cero, los
   días que cumplen el requisito del apartado 2 están entre 0 y los del período, el recuento de
   personas es no negativo, el coeficiente está en `[0, 1]` y el número de contribuyentes con
   derecho es al menos 1. El módulo acota los dos divisores para que un dato fuera de estos
   dominios no rompa la ejecución. Un dato fuera de contrato es un error de quien llama, no un
   supuesto regulado.

## Artículo 4.Uno.v) — texto literal

v) Por cantidades destinadas a la adquisición de material escolar: 110 euros por hijo o hija o persona acogida o con delegación de guarda con fines de adopción que, a la fecha del devengo del impuesto, se encuentre escolarizada en educación primaria, educación secundaria obligatoria o en unidades de educación especial en un centro público o privado concertado.

Serán requisitos para el disfrute de esta deducción los siguientes:

1\. Que las personas que den derecho a la aplicación de la deducción den derecho, a su vez, a la aplicación del correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del impuesto.

2\. Que el contribuyente se encuentre en situación de desempleo e inscrito como demandante de empleo en un servicio público de empleo.

Cuando los padres, acogedores o guardadores vivan juntos esta circunstancia podrá cumplirse por su pareja.

3\. Que la suma de la base liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción, su importe se prorrateará entre ellos por partes iguales.

El importe de esta deducción se prorrateará por el número de días del periodo impositivo en los que se cumpla el requisito del anterior apartado 2 y, en el caso de acogimiento o delegación de guarda, el número de días efectivos que se haya mantenido dicha situación. A estos efectos, cuando los acogedores o guardadores que vivan juntos cumplan dicho requisito, se tendrá en cuenta la suma de los días de ambos, con el límite del periodo impositivo.

## El `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/comunitat_valenciana.json`,
ticket `W2-CV-16`, huella
`a17de683a44e5bdd5653d1caa056924cff0e1129e8e9b76f95fcf11441d48ccf`), sin cambios:

```catala-metadata
declaration scope ValenciaSchoolMaterialsDeduction:
  # Art. 4.Uno.v): «110 euros por hijo o hija o persona acogida o con delegación de guarda con
  # fines de adopción que, a la fecha del devengo del impuesto, se encuentre escolarizada en
  # educación primaria, educación secundaria obligatoria o en unidades de educación especial en un
  # centro público o privado concertado».
  input eligible_children_count content integer
  # Requisito 2: «Que el contribuyente se encuentre en situación de desempleo e inscrito como
  # demandante de empleo en un servicio público de empleo». «Cuando los padres, acogedores o
  # guardadores vivan juntos esta circunstancia podrá cumplirse por su pareja».
  input unemployed_and_registered content boolean
  # «El importe de esta deducción se prorrateará por el número de días del periodo impositivo en
  # los que se cumpla el requisito del anterior apartado 2». Precondición: > 0.
  input days_meeting_unemployment_requirement content integer
  input period_days content integer
  # «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción, su
  # importe se prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  internal sharing_share content decimal
  internal unemployment_days_share content decimal
  output school_materials_deduction content money
```

## La cuantía, los prorrateos y el coeficiente

```catala
scope ValenciaSchoolMaterialsDeduction:
  # Art. 4.Uno.v), párrafo penúltimo: «Cuando dos contribuyentes declarantes tengan derecho a la
  # aplicación de esta deducción, su importe se prorrateará entre ellos por partes iguales». Va en
  # `decimal` para poder arrastrarlo hasta el único redondeo de la cadena (ADR 003 §3.d.1), y el
  # divisor se acota a 1 porque el reparto es una precondición del llamador (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.Uno.v), último párrafo: «El importe de esta deducción se prorrateará por el número de
  # días del periodo impositivo en los que se cumpla el requisito del anterior apartado 2». La
  # fracción se acota en `[0, 1]` (ADR 003 §3.e.2) para que unos días fuera de contrato no eleven
  # el importe por encima de su cuantía legal, y el divisor se acota a 1 para que un período de
  # cero días no llegue al denominador (ADR 003 §4.4).
  definition unemployment_days_share equals
    Decimal.min of 1.0,
      (Decimal.max of 0.0,
       ((decimal of days_meeting_unemployment_requirement)
        / (decimal of (Integer.max of (period_days, 1)))))

  # Art. 4.Uno.v), requisitos 2 y 3: sin desempleo con inscripción como demandante de empleo —del
  # contribuyente o de su pareja, si conviven— o sin que la suma de la base liquidable general y
  # de la del ahorro quede dentro de los límites del párrafo primero del apartado cuatro, no hay
  # deducción. Es la regla general del `scope`; el derecho es la única `exception` y lleva
  # condición positiva (AGENTS.md §1.2).
  label requirements_of_article_4_uno_v_not_met
  definition school_materials_deduction equals $0

  # Art. 4.Uno.v): «110 euros por hijo o hija o persona acogida o con delegación de guarda con
  # fines de adopción que, a la fecha del devengo del impuesto, se encuentre escolarizada». ADR 005
  # §12: en las cuantías fijas el coeficiente del art. 4.Cinco minora el importe. ADR 003 §3.d.1:
  # el producto y los dos prorrateos se hacen en `decimal` y la conversión a `money` es única, al
  # final; el suelo en cero cubre un recuento o un coeficiente negativos fuera de dominio
  # (ADR 003 §4.1).
  label school_materials_deduction_art_4_uno_v
  exception requirements_of_article_4_uno_v_not_met
  definition school_materials_deduction
  under condition general_income_limit_met and unemployed_and_registered
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       ((decimal of eligible_children_count)
        * 110.00
        * deduction_amount_coefficient
        * sharing_share
        * unemployment_days_share))
```
