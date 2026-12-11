> Module Catalonia_language_and_research_donations_deductions
> Using Fiscal_types

# W2-CT-08 — Donaciones a entidades que fomentan la lengua catalana o la occitana y a entidades de investigación (arts. 612-6 y 612-7)

Las dos deducciones de la cuota íntegra autonómica catalana por donativos de los arts. 612-6 y 612-7
del Decreto Legislativo 1/2024, de 26 de diciembre, por el que se aprueba el texto refundido de los
preceptos legales de la Ley 7/2007 en materia de tributos propios y cedidos: el 15 % de los donativos
a favor de las entidades que fomentan la lengua catalana o la occitana y el 30 % de los donativos a
favor de las entidades que fomentan la investigación científica y el desarrollo y la innovación
tecnológicos, las dos «con el límite máximo del 10 % de la cuota íntegra autonómica», y la segunda
además con el límite conjunto del 100 % que comparte con la deducción estatal por donativos.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md`
(`BOE-A-2024-6951`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`, fijado en
`sources/MANIFEST.json`), líneas 322 a 328 (art. 612-6) y 330 a 336 (art. 612-7), con sus tres
apartados completos. La cuota sobre la que se miden los dos límites es la del art. 73 de la Ley
35/2006 (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 2630 a 2633). La deducción estatal
por donativos sobre los mismos donativos que entra en el límite del 100 % del art. 612-7.1 es la del
art. 68.3 de la Ley 35/2006, que llega como entrada del ticket W1-16.

El *scope* del módulo es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`,
ticket `W2-CT-08`, huella `7e9580d06def09e00a457ee445d840d709947177341ee02400261a32cda4f2f5`) y se
reproduce aquí completa y sin cambios:

```catala-metadata
declaration scope CataloniaLanguageDonationsDeduction:
  # Art. 612-6.1 del Decreto Legislativo 1/2024: 15 % de los donativos a favor del Instituto
  # de Estudios Catalanes, del Instituto de Estudios Araneses-Academia Aranesa de la Lengua
  # Occitana, de entidades privadas sin finalidad de lucro, de organizaciones sindicales y
  # empresariales o de colegios profesionales y otras corporaciones de derecho público que
  # fomenten la lengua catalana o la occitana, «con el límite máximo del 10 % de la cuota
  # íntegra autonómica».
  input donations_to_catalan_language_entities content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite.
  input regional_gross_tax content money
  internal deduction_before_cap content decimal
  internal maximum_deduction content decimal
  output language_donations_deduction content money

declaration scope CataloniaResearchDonationsDeduction:
  # Art. 612-7.1: 30 % de los donativos a favor de las universidades catalanas, de los
  # institutos universitarios y otros centros de investigación integrados o adscritos a
  # universidades catalanas y de los centros de investigación promovidos o participados por
  # la Generalitat, «con el límite máximo del 10 % de la cuota íntegra autonómica»; la
  # segunda frase añade que «la suma de esta deducción junto con la deducción por donativos a
  # favor de entidades sin finalidad de lucro establecida por la normativa del Estado no
  # puede superar en ningún caso el porcentaje de deducción del 100 %».
  # Base donada: sobre ella se miden el 30 % y el límite del 100 % (ADR 005 §8).
  input donations_to_research_entities content money
  # Art. 73 LIRPF: cuota íntegra autonómica sobre la que se mide el límite del 10 %.
  input regional_gross_tax content money
  # Art. 68.3 LIRPF (W1-16): deducción estatal por donativos sobre los mismos donativos, que
  # entra en el límite del 100 % de la segunda frase del art. 612-7.1.
  input state_donations_deduction_for_same_donations content money
  # Art. 612-7.1: 30 % de la base donada, en `decimal` (ADR 003 §3.d.1).
  internal deduction_before_cap content decimal
  # Art. 612-7.1, segunda frase: el «porcentaje de deducción del 100 %» se mide sobre la
  # misma base donada, así que lo que queda disponible para la deducción autonómica es la
  # base donada menos la deducción estatal por esos donativos, con suelo en $0 y en `decimal`
  # (ADR 005 §8).
  internal combined_rate_limit content decimal
  # min(10 % × cuota íntegra autonómica; `combined_rate_limit`), en `decimal` (ADR 005 §8).
  internal maximum_deduction content decimal
  output research_donations_deduction content money
```

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **Los dos porcentajes son un producto único y la cadena va en `decimal`.** «Una deducción del 15 %»
   (art. 612-6.1) y «una deducción del 30 %» (art. 612-7.1) se aplican sobre el importe donado, ya
   calificado por el llamador, y el tope del 10 % de la cuota es una segunda magnitud que hay que
   comparar con la primera: la cadena completa se compone en `decimal` con los dos campos internos
   que la spec congelada declara y la conversión a `money` es única, al final (ADR 003 §3.c.1,
   §3.c.3 y §3.d.1; AGENTS.md §5.4). Un `decimal of …` por entrada y un `$1.00 * …` por salida, sin
   ningún `money` intermedio.
2. **El tope del 10 % acota la deducción, no la base.** «Con el límite máximo del 10 % de la cuota
   íntegra autonómica» cierra el importe de la deducción, que es el 15 % o el 30 % del donativo; la
   lectura alternativa —aplicar el 10 % como tope de la cantidad donada— daría otra cifra en cuanto
   el tope muerde. Con una cuota de 1.000,00 euros y 10.000,00 euros donados, el art. 612-6 da
   100,00 euros (el tope de la deducción) y aquella lectura daría 7.500,00 euros (el 15 % de un tope
   de base de 50.000,00).
3. **«Dicha cuota» y la cuota del límite son la cuota íntegra autonómica completa (art. 73 LIRPF).**
   El tope se mide sobre la suma de las cuantías que resultan de aplicar los tipos de los arts. 74 y
   76 a la base liquidable general y del ahorro, que es la salida `regional_gross_tax` del *scope*
   `CataloniaGrossTax` de W2-CT-01: no es una base liquidable, ni una cuota líquida —concepto
   posterior a la deducción—, ni una de las dos cuotas por separado.
4. **El límite del 100 % del art. 612-7.1 se lee sobre la misma base donada (ADR 005 §8).** «No puede
   superar en ningún caso el porcentaje de deducción del 100 %»: el porcentaje se aplica a la base
   donada, así que la deducción autonómica más la estatal por esos mismos donativos no pueden pasar
   del importe donado. Lo que queda disponible para la autonómica es
   `combined_rate_limit = base donada − deducción estatal por esos donativos`, con suelo en 0, y el
   máximo de la deducción es el mínimo de ese valor y del 10 % de la cuota íntegra autonómica. Caso
   de control del ADR: 250,00 euros donados con una deducción estatal de 200,00 euros dan una
   autonómica de 50,00 euros (el 30 % sería 75,00 y lo acota 250,00 − 200,00).
5. **El límite del 100 % no alcanza al art. 612-6.** Su párrafo primero dice «junto con la reducción
   porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por
   la Ley del Estado», que suma la deducción autonómica a la estatal y no la acota, y el art. 612-6
   no lleva ninguna segunda frase con tope conjunto: la deducción por donativos a la lengua catalana
   o la occitana se queda con el 15 % y con el 10 % de la cuota íntegra autonómica (ADR 005 §8 solo
   decide el del art. 612-7.1). El *scope* de la lengua no recibe por eso la deducción estatal.
6. **Suelo en `$0` en cada magnitud y en la salida (ADR 003 §4.1).** Una donación negativa o una
   cuota íntegra autonómica negativa son datos fuera de dominio de quien llama (ADR 003 §4.4): una
   deducción en cuota es una minoración y no puede valer menos que cero, de modo que el producto del
   porcentaje, el tope del 10 %, el límite del 100 % y la salida se acotan por separado. En el
   art. 612-7 la deducción estatal del llamador puede superar el importe donado —lo que dejaría el
   límite del 100 % en negativo— y el suelo de `combined_rate_limit` deja la deducción en `$0.00` en
   lugar de devolver un importe con signo. El recorte alcanza a las magnitudes calculadas y no a las
   entradas, que el módulo no toca.
7. **El módulo no divide: no hay divisor que proteger.** Ninguno de los dos artículos prorratea la
   deducción entre cotitulares, por meses ni por miembros de una unidad familiar, así que no hace
   falta la guarda `Integer.max of (…, 1)`. Los ceros que pueden anular las dos deducciones son el de
   la base donada, el de la cuota íntegra y, en el art. 612-7, el del límite del 100 %; los tres se
   prueban.
8. **La calificación de la entidad beneficiaria es un dato del llamador.** La inclusión en el censo
   de entidades que fomenta la lengua catalana o la occitana que elabora el departamento competente
   en materia de política lingüística (art. 612-6.1), la condición de universidad catalana, instituto
   universitario, centro de investigación integrado o adscrito a una universidad catalana o centro
   promovido o participado por la Generalitat con ese objeto (art. 612-7.1), la justificación
   documental de los apartados 2 y el envío anual de la lista de donantes a la Agencia Tributaria de
   Cataluña son condiciones del expediente, no importes: el llamador declara en cada entrada solo los
   donativos a entidades que las cumplen (ADR 003 §4.2). El requisito temporal —donativos del período
   impositivo— viaja en el mismo hecho acreditado.
9. **Sin `label` ni `exception`.** Los dos artículos tienen una sola regla de cálculo y ninguna
   hipótesis alternativa que pueda concurrir sobre la misma salida: no hay excepciones que encadenar
   ni condición negativa alguna que silencie un `Conflict` (AGENTS.md §1.2 y ADR 003 §4.3).
10. **Los dos *scopes* son independientes.** La spec congelada no cruza el 10 % de la cuota entre las
    dos deducciones ni acumula sus importes: cada una se mide sobre la cuota íntegra autonómica
    completa, y la articulación entre las dos —y con la deducción estatal del art. 68.3 LIRPF— es del
    ticket que cierre la comunidad.

## Artículo 612-6. Deducción por donaciones a entidades que fomentan el uso de la lengua catalana o de la occitana.

1\. Los contribuyentes se pueden aplicar, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la Ley del Estado reguladora del impuesto, una deducción del 15 %, con el límite máximo del 10 % de la cuota íntegra autonómica, por los donativos a favor del Instituto de Estudios Catalanes, del Instituto de Estudios Araneses-Academia Aranesa de la Lengua Occitana, de entidades privadas sin finalidad de lucro, de organizaciones sindicales y empresariales o de colegios profesionales u otras corporaciones de derecho público que fomenten la lengua catalana o la occitana, circunstancia que queda acreditada mediante su inclusión en el censo de estas entidades que elabora el departamento competente en materia de política lingüística.

2\. La deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las entidades beneficiarias de estos donativos deben enviar a la Agencia Tributaria de Cataluña, dentro de los primeros veinte días de cada año, una lista de las personas físicas que han efectuado donativos durante el año anterior, con la indicación de las cantidades donadas por cada una de ellas.

3\. Mediante una orden de la persona titular del departamento competente en materia de hacienda se regula el procedimiento y el modelo de envío de la información a que hace referencia el apartado 2.

El apartado 1 fija el 15 % del donativo y el tope del 10 % de la cuota íntegra autonómica; el
apartado 2 condiciona la deducción a la justificación documental y el 3 remite a una orden del
departamento de hacienda, que son requisitos del expediente y no importes (notas 1, 2 y 8). El
módulo aplica el menor de los dos importes legales y no recibe el límite del 100 % (notas 2 a 5).

```catala
scope CataloniaLanguageDonationsDeduction:
  # Art. 612-6.1: «una deducción del 15 %» de los donativos. El porcentaje se queda en `decimal`
  # hasta la única conversión a `money`, y el suelo en 0.0 impide que un donativo negativo del
  # llamador produzca una minoración negativa (notas 1 y 6; ADR 003 §3.d.1 y §4.1).
  definition deduction_before_cap equals
    Decimal.max of (0.0,
                    ((decimal of donations_to_catalan_language_entities) * 15%))

  # Art. 612-6.1: «con el límite máximo del 10 % de la cuota íntegra autonómica». «Dicha cuota» es
  # la cuota íntegra autonómica completa del art. 73 LIRPF (nota 3), el tope es un importe legal y
  # se compone en `decimal` con suelo en 0.0 (notas 1, 2 y 6).
  definition maximum_deduction equals
    Decimal.max of (0.0, ((decimal of regional_gross_tax) * 10%))

  # Art. 612-6.1: la deducción es el menor de los dos importes de las notas 2 y 3, con una sola
  # conversión a `money` y el suelo en `$0` de la nota 6. Sin divisores que proteger y sin
  # excepciones que encadenar (notas 7 y 9).
  definition language_donations_deduction equals
    Money.max of $0, ($1.00 * (Decimal.min of (deduction_before_cap, (maximum_deduction))))
```

## Artículo 612-7. Deducción por donaciones a entidades que fomenten la investigación científica y el desarrollo y la innovación tecnológicos.

1\. Los contribuyentes se pueden aplicar, junto con la reducción porcentual que corresponda sobre el importe total de las deducciones de la cuota establecidas por la Ley del Estado reguladora del impuesto, una deducción del 30 %, con el límite máximo del 10 % de la cuota íntegra autonómica, por los donativos que se hagan a favor de las universidades catalanas, de los institutos universitarios y otros centros de investigación integrados o adscritos a universidades catalanas, y de los centros de investigación promovidos o participados por la Generalitat, que tengan por objeto el fomento de la investigación científica y el desarrollo y la innovación tecnológicos. La suma de esta deducción junto con la deducción por donativos a favor de entidades sin finalidad de lucro establecida por la normativa del Estado no puede superar en ningún caso el porcentaje de deducción del 100 %.

2\. La deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinen su aplicabilidad. En particular, las entidades beneficiarias de estos donativos han de enviar a la Agencia Tributaria de Cataluña, dentro de los primeros veinte días de cada año, una lista de las personas físicas que han efectuado donativos durante el año anterior, con la indicación de las cantidades donadas por cada una de estas personas.

3\. Mediante una orden de la persona titular del departamento competente en materia de hacienda se regula el procedimiento y el modelo de envío de la información a que hace referencia el apartado 2.

El apartado 1 tiene dos reglas de tope: el 10 % de la cuota íntegra autonómica y, en su segunda frase,
el límite conjunto del 100 % con la deducción estatal por los mismos donativos. El módulo aplica el
menor de los tres importes (notas 1 a 4) y los apartados 2 y 3 son requisitos del expediente (nota 8).

```catala
scope CataloniaResearchDonationsDeduction:
  # Art. 612-7.1: «una deducción del 30 %» de los donativos a las entidades de investigación. El
  # porcentaje se queda en `decimal` y el suelo en 0.0 impide una minoración negativa (notas 1 y 6;
  # ADR 003 §3.d.1 y §4.1).
  definition deduction_before_cap equals
    Decimal.max of (0.0, ((decimal of donations_to_research_entities) * 30%))

  # Art. 612-7.1, segunda frase: «no puede superar en ningún caso el porcentaje de deducción del
  # 100 %». El porcentaje se mide sobre la misma base donada, así que lo disponible para la
  # deducción autonómica es la base donada menos la deducción estatal por esos mismos donativos
  # (nota 4 y ADR 005 §8), en `decimal` y con suelo en 0.0: una deducción estatal mayor que el
  # importe donado deja el límite en cero y no en un importe con signo (nota 6).
  definition combined_rate_limit equals
    Decimal.max of (0.0,
                    ((decimal of donations_to_research_entities)
                     - (decimal of state_donations_deduction_for_same_donations)))

  # Art. 612-7.1: el máximo es el mínimo del tope del 10 % de la cuota íntegra autonómica y del
  # límite del 100 %, los dos en `decimal` (nota 4 y ADR 005 §8).
  definition maximum_deduction equals
    Decimal.max of (0.0,
                    (Decimal.min of (((decimal of regional_gross_tax) * 10%),
                                     (combined_rate_limit))))

  # Art. 612-7.1: el menor del 30 % del donativo y del máximo de la nota anterior, con una sola
  # conversión a `money` y el suelo en `$0` (notas 1 y 6). Sin divisores que proteger y sin
  # excepciones que encadenar (notas 7 y 9).
  definition research_donations_deduction equals
    Money.max of $0, ($1.00 * (Decimal.min of (deduction_before_cap, (maximum_deduction))))
```

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

Es el importe sobre el que los dos artículos miden su tope del 10 % (nota 3); el texto se transcribe
de la Ley 35/2006 fijada en `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 2630 a 2633.
