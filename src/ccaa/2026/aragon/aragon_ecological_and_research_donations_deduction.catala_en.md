> Module Aragon_ecological_and_research_donations_deduction
> Using Fiscal_types

# W2-AR-05 — Deducción por donaciones con finalidad ecológica y en investigación y desarrollo científico y técnico

La deducción de la cuota íntegra autonómica aragonesa por las donaciones dinerarias puras y simples
a la Comunidad Autónoma de Aragón y sus organismos con finalidad de defensa del medio ambiente o de
investigación y desarrollo científico y técnico, y a las entidades sin fines lucrativos de la Ley
49/2002 inscritas en los registros aragoneses con ese mismo fin exclusivo o principal: el 20 por 100
del importe donado, con el límite del 10 por 100 de la cuota íntegra autonómica del impuesto.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md`
(`BOA-d-2005-90006`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`, fijado en
`sources/MANIFEST.json`), líneas 258 a 273: Decreto Legislativo 1/2005, de 26 de diciembre, del
Gobierno de Aragón, por el que se aprueba el texto refundido de las disposiciones dictadas por la
Comunidad Autónoma de Aragón en materia de tributos cedidos. Se reproduce el artículo 110-6 con sus
notas de consolidación, que no forman parte del texto articulado (`sources/README.md`). La noción de
«dicha cuota» se toma del art. 73 de la Ley 35/2006 (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`,
líneas 2630 a 2633).

El *scope* del módulo es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/aragon.json`,
ticket `W2-AR-05`, huella `41166e2115efb77a4c6b87049580a504e7b0f4cfc164055c44a74021b47fc801`) y se
reproduce aquí completa y sin cambios:

```catala-metadata
declaration scope AragonEcologicalAndResearchDonationsDeduction:
  # Art. 110-6: donaciones dinerarias puras y simples a las entidades de las letras a) y b), ya
  # calificadas por el llamador (fin exclusivo o principal de defensa del medio ambiente o de
  # investigación y desarrollo científico y técnico e inscripción en los registros aragoneses).
  input donations_to_eligible_entities content money
  # Art. 110-6: «hasta el límite del 10 por 100 de dicha cuota»; la cuota es la íntegra
  # autonómica total (art. 73 LIRPF, casilla [0546] del Manual).
  input regional_gross_tax content money
  internal coefficient content decimal
  internal maximum_deduction content money
  internal donation_deduction content money
  output ecological_and_research_donations_deduction content money
```

Decisiones de modelado que la letra del artículo no cierra y que se aplican aquí:

1. **El 20 por 100 es un producto único sobre la donación.** «Una deducción [...] del 20 por 100 de
   su importe»: la base de la deducción es el importe donado, ya calificado por el llamador, y el
   módulo multiplica una sola vez. El producto se hace sobre `money` con el coeficiente en
   `decimal`, y ese producto redondea una única vez al céntimo (ADR 003 §3.c.2 y §3.d.1): la cadena
   del 20 por 100 no tiene ningún paso intermedio que redondear.
2. **«Dicha cuota» es la cuota íntegra autonómica completa (art. 73 LIRPF).** El párrafo primero
   dice «una deducción de la cuota íntegra autonómica del impuesto [...] hasta el límite del 10 por
   100 de dicha cuota», de modo que «dicha cuota» es la misma cuota íntegra autonómica que abre la
   frase: la suma de las cuantías que resultan de aplicar los tipos de los arts. 74 y 76 a la base
   liquidable general y del ahorro. Entra como `regional_gross_tax`, la salida del *scope*
   `AragonGrossTax` de W2-AR-01: no es una base liquidable, ni una cuota líquida —concepto posterior
   a la deducción—, ni una de las dos cuotas por separado.
3. **El límite del 10 por 100 acota la deducción, no la base de la deducción.** El texto concede
   «una deducción [...] del 20 por 100 de su importe, hasta el límite del 10 por 100 de dicha
   cuota»: la preposición «hasta» cierra el importe de la deducción, que es el 20 por 100 de la
   donación. La lectura alternativa —aplicar el 10 por 100 como tope de la cantidad donada— daría
   otra cifra en cuanto el tope muerde: con una cuota de 100.000,00 euros y 60.000,00 euros donados,
   este módulo da 10.000,00 euros (el tope de la deducción) y aquella lectura daría 12.000,00 euros
   (el 20 por 100 de un tope de base de 60.000,00). El test
   `Test_W2AR05_Limite_Diez_U_Mas` fija esta lectura.
4. **Los dos lados del tope son importes legales y se comparan en `money`.** El 20 por 100 de la
   donación y el 10 por 100 de la cuota son dos importes que la ley manda calcular por separado, así
   que cada uno se compone con su propio producto y el tope se aplica después con `Money.min` entre
   dos importes ya en `money` (ADR 003 §3.b y §3.c.2). La regla del ADR 003 §3.a —comparar en
   `decimal`— no rige aquí porque no se pregunta si un importe supera un porcentaje de otro: los dos
   lados del tope son importes de la ley.
5. **Suelo en `$0` en los dos importes y en la salida (ADR 003 §4.1).** Una donación negativa o una
   cuota íntegra autonómica negativa son datos fuera de dominio de quien llama (ADR 003 §4.4): una
   deducción en cuota es una minoración y no puede valer menos que cero, de modo que el límite, el
   20 por 100 y la deducción se acotan con `Money.max of $0, (…)`. El recorte alcanza a la deducción
   y no a las entradas, que el módulo no toca.
6. **El módulo no divide: no hay divisor que proteger.** El artículo no prorratea la deducción entre
   cotitulares, no la reparte por meses ni por miembros de una unidad familiar, así que no hace falta
   la guarda `Integer.max of (…, 1)`. Los ceros que pueden colapsar los productos son el de la base
   de la deducción (la donación) y el de la cuota de la que sale el límite; los dos se prueban.
7. **La calificación de la entidad es un dato del llamador.** El fin exclusivo o principal de defensa
   del medio ambiente o de investigación y desarrollo científico y técnico, la condición de entidad
   sin fines lucrativos de los arts. 2 y 3 de la Ley 49/2002 y la inscripción en los correspondientes
   registros de la Comunidad Autónoma de Aragón son condiciones del expediente del contribuyente, no
   importes: el llamador declara en `donations_to_eligible_entities` solo las donaciones dinerarias
   puras y simples a entidades que las cumplen (ADR 003 §4.2). El requisito temporal —donaciones
   «efectuadas durante el período impositivo»— viaja en el mismo hecho acreditado.
8. **Sin `label` ni `exception`.** El artículo tiene una sola regla de cálculo y ninguna hipótesis
   alternativa que pueda concurrir sobre la misma salida: no hay excepciones que encadenar ni
   condición negativa alguna que silencie un `Conflict` (AGENTS.md §1.2).
9. **La deducción estatal del art. 68.3 LIRPF no la minora.** La deducción autonómica tiene su propio
   régimen y su propio límite, y el art. 110-6 no remite a la deducción estatal por donativos ni la
   hace incompatible con ella: el *scope* calcula solo el importe autonómico y la articulación entre
   deducciones es del ticket de cierre de la comunidad.
10. **Ninguno de los apartados de ADR que nombran Aragón resuelve este artículo.** El ADR 006 §1
    (importe por persona dependiente en el art. 110-5) y el ADR 006 §2 (reparto de la cuota en el
    art. 110-13) tratan preceptos distintos; el art. 110-6 no tiene ambigüedad propia y se modela con
    la letra del BOE y las convenciones del ADR 003.

## Artículo 110-6. Deducción por donaciones con finalidad ecológica y en investigación y desarrollo científico y técnico.

Las donaciones dinerarias puras y simples otorgarán el derecho a una deducción de la cuota íntegra autonómica del impuesto del 20 por 100 de su importe, hasta el límite del 10 por 100 de dicha cuota, cuando aquellas sean efectuadas durante el período impositivo a favor de cualquiera de las siguientes entidades:

a) La Comunidad Autónoma de Aragón y los organismos y entidades públicas dependientes de la misma cuya finalidad sea la defensa y conservación del medio ambiente y la investigación y el desarrollo científico y técnico.

b) Las entidades sin fines lucrativos a que se refieren los artículos 2 y 3 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, siempre que el fin exclusivo o principal que persigan sea la defensa del medio ambiente o la investigación y el desarrollo científico y técnico y se hallen inscritas en los correspondientes registros de la Comunidad Autónoma de Aragón.

Las notas de consolidación que acompañan al artículo en el texto fijado —la modificación por el
art. 1.5 de la Ley 14/2014, la modificación y renumeración por el art. 1.2 y 3 de la Ley 12/2010, su
anterior numeración como art. 110-5 y su adición por la disposición final 1 de la Ley 4/2008— son
historial de reformas y no texto articulado, así que se excluyen citándolas (`sources/README.md`).

La cuota sobre la que se mide el límite es la del artículo 73 de la Ley 35/2006:

## Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

El artículo fija dos porcentajes —el 20 por 100 de la donación y el 10 por 100 de la cuota— y el
menor de los dos importes es la deducción del contribuyente (notas 1 a 5). La calificación de la
entidad de las letras a) y b) y el período impositivo son datos del llamador (nota 7).

```catala
scope AragonEcologicalAndResearchDonationsDeduction:
  # Art. 110-6, párrafo primero: «una deducción [...] del 20 por 100 de su importe». Un solo
  # producto sobre la base de la deducción, que es el importe donado ya calificado (notas 1 y 7).
  definition coefficient equals 20%

  # Art. 110-6, párrafo primero: «hasta el límite del 10 por 100 de dicha cuota». «Dicha cuota» es
  # la cuota íntegra autonómica completa del art. 73 LIRPF (nota 2), y el límite es un importe legal
  # calculado con un solo producto y acotado en `$0` (notas 4 y 5).
  definition maximum_deduction equals
    Money.max of $0, (regional_gross_tax * 10%)

  # Art. 110-6: el 20 por 100 de las donaciones a las entidades de las letras a) y b), con un solo
  # producto y un solo redondeo al céntimo; la deducción es una minoración y nunca negativa
  # (ADR 003 §3.d.1 y §4.1, notas 1 y 5).
  definition donation_deduction equals
    Money.max of $0, (donations_to_eligible_entities * coefficient)

  # Art. 110-6: «hasta el límite», es decir el menor de los dos importes legales de las notas 3 y 4.
  # Sin divisor que proteger y sin excepciones que encadenar (notas 6 y 8).
  definition ecological_and_research_donations_deduction equals
    Money.max of $0, (Money.min of donation_deduction, (maximum_deduction))
```
