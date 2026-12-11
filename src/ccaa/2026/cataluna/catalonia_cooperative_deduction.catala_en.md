> Module Catalonia_cooperative_deduction
> Using Fiscal_types

# W2-CT-11 — Deducción por inversión en sociedades cooperativas agrarias y de vivienda (art. 612-12)

Deducción del gravamen autonómico catalán por las aportaciones de capital —obligatorias y
voluntarias— desembolsadas en cooperativas agrarias o de vivienda. El `scope` aplica el 20 % del
art. 612-12.1 a la aportación efectivamente desembolsada, acota la base negativa en cero, aplica el
tope de 3.000 euros por ejercicio y devuelve cero cuando la aportación va a una cooperativa de
vivienda para uso turístico o de corta duración, que el art. 612-12.2.2 excluye expresamente.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 398 a 420. Se transcribe el artículo articulado completo y se omite la nota `<small>` de
consolidación que lo cierra —la del art. 3.5 del Decreto-ley 5/2025, de 25 de marzo, con efectos de
1 de enero de 2025—, igual que en los módulos de la Oleada 1: no forma parte del texto articulado.
El artículo tiene la redacción de origen del Decreto Legislativo 1/2024 con el añadido de 2025 y es
idéntico en la instantánea `pre2027` de la comunidad (AGENTS.md §5.10).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El tipo es un porcentaje de la aportación, no un umbral.** El 20 % del art. 612-12.1 se compone
   en `decimal` sobre la aportación y se convierte a `money` una sola vez, al final, para no
   encadenar dos redondeos (ADR 003 §3.d.1). La conversión `$1.00 * …` es el patrón del repositorio
   para esa conversión única.
2. **El tope es de la deducción, no de la base.** A diferencia del art. 612-4.2, el art. 612-12.1
   limita el resultado —«con el límite de 3.000 euros por ejercicio»—, así que el 20 % se calcula
   sobre la aportación íntegra y el recorte se hace después con `Money.min` sobre la magnitud ya
   convertida a `money` (ADR 003 §3.b).
3. **El tope es por ejercicio y por declarante.** El art. 612-12.1 no lo reparte entre
   contribuyentes ni lo hace depender de ninguna otra magnitud, así que es un importe fijo del
   `scope` y las aportaciones de dos personas son dos ejecuciones del `scope`, no una división.
4. **La exclusión del uso turístico es una excepción, no una condición negativa.** El art.
   612-12.2.2 aparta del beneficio la aportación a una cooperativa de vivienda para uso turístico o
   de corta duración: la regla general del apartado 1.º lleva su `label` y la exclusión es
   `exception` suya bajo la condición positiva del dato booleano, de modo que no hace falta ningún
   `not` (AGENTS.md §1.2).
5. **El suelo en cero se aplica al sumando, en `decimal`.** Un importe de aportación negativo es un
   dato fuera de dominio del llamador, pero la deducción es una minoración de cuota y nunca puede
   ser negativa: la base se acota con `Decimal.max of (0.0, …)` antes de convertir, que es la misma
   acotación que hace `Catalonia_rehabilitation_deduction` en `money` (ADR 003 §4.1).
6. **Los requisitos del apartado 2 que no son dinero son hechos acreditados del llamador.** La
   condición de socio distinta del socio temporal (2.1.a), el voto que no supera el 25 % de los
   votos sociales (2.1.b), la inscripción en el Registro de cooperativas de la Generalitat y las
   prescripciones de la Ley 12/2015 (2.2) y la certificación de la cooperativa (2.3) los acredita el
   llamador antes de invocar el `scope`; el módulo no reclasifica personas ni firma certificados.
   De esos tres umbrales del backlog, el 25 % y los cinco años son hechos del llamador y el módulo
   solo modela el del 20 %.
7. **El plazo de mantenimiento de cinco años (2.4) y la pérdida del beneficio (3) son de ejercicios
   posteriores.** El `scope` calcula la deducción del ejercicio en que se desembolsa la aportación;
   si el llamador conoce el incumplimiento dentro del plazo, el reintegro —la parte dejada de pagar
   más los intereses de demora— se regulariza en la declaración del ejercicio del incumplimiento y
   no lo calcula este módulo. Las dos salvedades del apartado 3 (baja con reinversión en otra
   cooperativa que cumpla los requisitos y transmisión de la aportación conforme a los estatutos)
   son igualmente hechos del llamador.
8. **El arrastre a ejercicios futuros es del llamador.** El art. 612-12.1 declara la deducción
   «susceptible de ser aplicada […] en ejercicios futuros en caso de insuficiencia de cuota»; el
   orden de prelación con las demás deducciones autonómicas y la compensación de cuotas de otros
   ejercicios no se modelan aquí (es la misma frontera que en `Catalonia_angel_investor_deduction`).

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, huella
`a051452034ad8d7eb188a36f88feccb43e7853624fd7777f47fe020af5af952b`). No se modifica sin pasar por
el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CataloniaCooperativeDeduction:
  # Art. 612-12.1 del Decreto Legislativo 1/2024: 20 % de las aportaciones de capital,
  # obligatorias y voluntarias, invertidas y efectivamente desembolsadas en sociedades
  # cooperativas agrarias o de vivienda, «con el límite de 3.000 euros por ejercicio».
  input capital_contributions_to_cooperative content money
  # Art. 612-12.2.2: la aportación no puede destinarse a una cooperativa de vivienda para
  # uso turístico o de corta duración, que queda fuera de la deducción.
  input contribution_to_touristic_housing_cooperative content boolean
  internal deduction_before_cap content decimal
  internal maximum_amount content money
  output cooperative_deduction content money
```

## Artículo 612-12. Deducción por inversión en sociedades cooperativas agrarias y de vivienda.

1\. El contribuyente puede deducir el 20 % de las aportaciones de capital, tanto obligatorias como voluntarias, invertidas y efectivamente desembolsadas en sociedades cooperativas de nueva creación o existentes dentro de las categorías que se establecen en el punto 2 de este artículo, con el límite de 3.000 euros por ejercicio y susceptibles de ser aplicada la mencionada deducción en ejercicios futuros en caso de insuficiencia de cuota.

2\. La aplicación de esta deducción está condicionada al cumplimiento de los requisitos y condiciones siguientes:

2.1 El contribuyente tiene que cumplir los requisitos y condiciones siguientes:

a) Ser socio de cualquier tipo de los previstos en la Ley 12/2015, de 9 de julio, de cooperativas, excluido el socio temporal.

b) El total de voto de la persona socia no puede superar, en ningún caso, el 25 % del total de los votos sociales.

2.2 La cooperativa debe estar debidamente inscrita en el Registro de cooperativas de la Generalitat de Cataluña como cooperativa agraria o cooperativa de vivienda y cumplir las prescripciones de la Ley 12/2015, de 9 de julio, de cooperativas. No resulta de aplicación esta deducción en caso de que la aportación se haga a una cooperativa de vivienda para uso turístico o de corta duración.

2.3 Para la aplicación de la deducción es necesario disponer de la certificación emitida por la cooperativa que acredite que se cumplan los requisitos previstos en los apartados anteriores.

2.4 Las aportaciones deben mantenerse durante un período mínimo de cinco años, a contar desde la fecha de la aportación, plazo en el que también deben cumplirse los requisitos de los apartados 2.1 y 2.2.

3\. El incumplimiento de los requisitos y condiciones del apartado 2 dentro del plazo de los cinco años comporta la pérdida del beneficio fiscal; en este caso, el contribuyente tendrá que incluir en la declaración del impuesto correspondiente al ejercicio en el que se haya producido el incumplimiento la parte del impuesto que se ha dejado de pagar a consecuencia de la deducción practicada, más los intereses de demora que correspondan.

No se produce la pérdida del beneficio fiscal, si la persona contribuyente causa baja en la cooperativa y reinvierte la aportación en otra sociedad cooperativa que cumpla los requisitos previstos en este artículo. Tampoco se produce si, de acuerdo con los estatutos de la cooperativa, el contribuyente transmite la aportación al capital social.

## Cálculo de la deducción: 20 %, suelo en cero y tope de 3.000 euros

El importe desembolsado —solo la parte efectivamente aportada al capital social— multiplica por 0,20
en `decimal`; el producto no se redondea y solo la conversión final a `money` toca el céntimo. El
recorte de los 3.000 euros se aplica sobre el resultado, porque el texto limita la cuantía de la
deducción y no la base, y la exclusión de la cooperativa de vivienda turística se resuelve como
excepción de la regla general, con la condición en positivo (notas 1 a 5).

```catala
scope CataloniaCooperativeDeduction:
  # Art. 612-12.1: «con el límite de 3.000 euros por ejercicio». El tope es de la deducción y no de
  # la base, así que es un importe fijo del ejercicio y no depende de ninguna otra magnitud (nota 3).
  definition maximum_amount equals $3,000

  # Art. 612-12.1: «puede deducir el 20 % de las aportaciones de capital, tanto obligatorias como
  # voluntarias, invertidas y efectivamente desembolsadas». El producto se compone en `decimal` y no
  # redondea; el suelo en `0.0` acota una aportación negativa, que es un dato fuera de dominio del
  # llamador y no puede devolver una deducción negativa (notas 1 y 5, ADR 003 §3.d.1 y §4.1).
  definition deduction_before_cap equals
    Decimal.max of (0.0, ((decimal of capital_contributions_to_cooperative) * 20%))

  # Art. 612-12.1: regla general de la deducción. El tope se aplica después del producto y sobre la
  # magnitud ya convertida a `money`; el segundo argumento de `Money.min` va entre paréntesis por la
  # precedencia de estas funciones (docs/CATALA_1X_SPEC.md §6). La conversión `$1.00 * …` es el
  # único redondeo al céntimo de toda la cadena (nota 2).
  label general_deduction_art_612_12_1
  definition cooperative_deduction equals
    Money.min of maximum_amount, ($1.00 * deduction_before_cap)

  # Art. 612-12.2.2: «No resulta de aplicación esta deducción en caso de que la aportación se haga a
  # una cooperativa de vivienda para uso turístico o de corta duración». Es una exclusión del
  # supuesto, se modela como excepción de la regla general con la condición en positivo y sin ningún
  # `not` sobre la regla que exceptúa (nota 4 y AGENTS.md §1.2).
  label excluded_touristic_housing_cooperative_art_612_12_2_2
  exception general_deduction_art_612_12_1
  definition cooperative_deduction
  under condition contribution_to_touristic_housing_cooperative
  consequence equals $0
```
