> Module Galicia_donations_and_agrarian_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Doce y 5.Quince. Deducciones por donaciones para investigación e innovación y por inversión en empresas agrarias

Las dos deducciones de la cuota íntegra autonómica gallega que premian la financiación de la
investigación y del tejido agrario: la del art. 5.Doce, por los donativos monetarios a centros de
investigación y entidades asimiladas, con un 25 % y el tope del 10 % de la cuota, y la del art.
5.Quince, por la inversión en empresas que desarrollan actividades agrarias, con un 20 % y un
límite conjunto de 20.000 euros. Cada `scope` calcula y publica su propio importe; la aplicación a
la cuota líquida autonómica, las incompatibilidades del art. 5 y la suma de todas las deducciones
del artículo son del ticket de cierre `W2-GA-15` (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **El tope del 10 % del art. 5.Doce.1 es un importe legal, no una comparación de porcentajes.**
   «El 25 %, hasta el límite del 10 % de dicha cuota» describe dos importes que la ley manda
   calcular por separado: el 25 % de los donativos y el 10 % de la cuota. Cada uno es un producto
   único sobre su base, convertido a céntimos una sola vez, y el tope se aplica después con
   `Money.min` entre dos importes ya en `money` (ADR 003 §3.b y §3.c.2). La regla del ADR 003 §3.a
   —comparar en `decimal`— no rige aquí porque no se pregunta si un importe supera un porcentaje de
   otro: los dos lados del tope son importes de la ley.
2. **«Dicha cuota» es la cuota íntegra autonómica completa (art. 73 LIRPF).** Entra como
   `regional_gross_tax`, la salida del *scope* `GaliciaGrossTax` de W2-GA-01: la suma de las cuotas
   de la base general y de la base del ahorro. El límite no se calcula sobre una sola de las dos ni
   sobre la cuota líquida, que es un concepto posterior a la deducción.
3. **Ninguno de los dos artículos tiene un «porcentaje adicional con límite».** El ADR 004 §6
   advierte de que un incremento de tipo con tope propio se contrasta con el Manual práctico de la
   AEAT, porque el tope puede ser independiente del general. Aquí no hay incremento que contrastar:
   el único porcentaje que hace de tope es el 10 % del art. 5.Doce, que no eleva ningún tipo sino
   que acota el importe, y los 20.000 euros del art. 5.Quince acotan el 20 % sobre la base, sin
   tramo adicional que sume ni que reste.
4. **Los requisitos del art. 5.Quince.2 son derecho a la deducción, no datos del cálculo.** Las
   letras a) a c) —escritura pública, mantenimiento de cinco años y ausencia de funciones
   ejecutivas— condicionan la deducción entera: se modelan con una regla general de importe `$0` y
   una `exception` con el hecho acreditado, sin condiciones negativas en la regla general
   (AGENTS.md §1.2 y ADR 003 §4.3). Una sola excepción basta porque el texto no establece prelación
   entre las letras y se exigen todas a la vez; el hecho entra como el booleano `requirements_met`
   que congela la `catala-metadata`.
5. **Una sola base para las dos formas de aportación del art. 5.Quince.1.** «El 20 % de las
   cantidades o, en caso de aportaciones no dinerarias, del valor de los bienes» es un porcentaje
   con dos formas de medir su base, no dos deducciones: el llamador aporta la cantidad entregada o
   el valor ya determinado de los bienes (ADR 003 §4.2) y el módulo multiplica una sola vez.
6. **El límite de 20.000 euros es un tope del importe y es conjunto.** «Con un límite conjunto de
   20.000 euros, el 20 %» acota el resultado de la deducción, no la base, y el adjetivo «conjunto»
   alcanza a las tres letras del número 1 —capital social y reservas, préstamos y garantías, cuentas
   en participación—: el *scope* se invoca una vez por contribuyente y ejercicio con la base total
   de las tres, porque el contrato congelado recibe una sola base.
7. **Ninguna de las dos deducciones puede ser negativa (ADR 003 §4.1).** Una deducción en cuota es
   una minoración: si la base de la deducción o la cuota de referencia llegaran negativas —un dato
   fuera de dominio de quien llama (ADR 003 §4.4)— el importe se acota en `$0` con `Money.max`. El
   recorte alcanza al resultado y no a las entradas, que el módulo no toca.
8. **La condición documental del art. 5.Doce.2 no se modela.** La justificación de los presupuestos
   de hecho y el envío de la relación de donantes a la Agencia Tributaria de Galicia condicionan la
   deducción, pero la `catala-metadata` congelada no declara la entrada booleana que los acredita y
   el importe no cambia con ellos: el módulo calcula la deducción que el número 1 describe y el
   cumplimiento documental se acredita ante la Administración. Queda registrado como duda abierta.
9. **La incompatibilidad del art. 5.Quince no se silencia.** «Esta deducción es incompatible con las
   recogidas en los números nueve, diez y once»: los *scope* de los cuatro números calculan su
   importe y el llamador aplica uno solo (art. 77.1.b) LIRPF, ADR 004 §2). El módulo no puede
   comprobar la incompatibilidad porque el hecho de haber aplicado otra deducción no forma parte del
   contrato congelado, y no se añade ninguna condición negativa que la fuerce.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, huella
`1d9c72f9f73ca148f292fbf8ef2a95ac8fe170d972af20eae2199d7300803b0c`). No se modifica sin pasar por
el Planner.


```catala-metadata
declaration scope GaliciaResearchDonationsDeduction:
  # Art. 5.Doce.1: «el 25 %, hasta el límite del 10 % de dicha cuota, de los donativos
  # monetarios» a centros de investigación y entidades asimiladas.
  input donation_deduction_base content money
  # Art. 5.Doce.1: «dicha cuota» es la cuota íntegra autonómica (art. 73 LIRPF).
  input regional_gross_tax content money
  internal coefficient content decimal
  internal donation_limit content money
  output research_donations_deduction content money

declaration scope GaliciaAgrarianCompanyInvestmentDeduction:
  # Art. 5.Quince.1: «con un límite conjunto de 20.000 euros, el 20 % de las cantidades o,
  # en caso de aportaciones no dinerarias, del valor de los bienes».
  input investment_deduction_base content money
  # Art. 5.Quince.2: requisitos de las letras a) a c) (escritura pública, mantenimiento de
  # cinco años y ausencia de funciones ejecutivas).
  input requirements_met content boolean
  internal coefficient content decimal
  # Incompatible con los números nueve, diez y once de este artículo: se calcula y el
  # llamador decide cuál aplica.
  output agrarian_company_investment_deduction content money
```

## Artículo 5.Doce. Deducción por donaciones con finalidad en investigación y desarrollo científico e innovación tecnológica

Doce. Deducción por donaciones con finalidad en investigación y desarrollo científico e innovación tecnológica.

1\. Los contribuyentes podrán deducir de la cuota íntegra autonómica del impuesto el 25 %, hasta el límite del 10 % de dicha cuota, de los donativos monetarios que hagan a favor de centros de investigación adscritos a universidades gallegas y de los promovidos o participados por la Comunidad Autónoma de Galicia que tengan por objeto el fomento de la investigación científica y el desarrollo y la innovación tecnológicos, así como de los realizados a favor de entidades sin ánimo de lucro acogidas a la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo, a condición de que estas últimas tengan la consideración de organismo de investigación y difusión de conocimientos con arreglo a lo previsto en el artículo 2.83 del Reglamento (UE) n.º 651/2014 de la Comisión, de 17 de junio de 2014, por el que se declaran determinadas categorías de ayudas compatibles con el mercado interior en aplicación de los artículos 107 y 108 del Tratado.

2\. La deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinan su aplicabilidad. En particular, las entidades beneficiarias de estos donativos deben enviar a la Agencia Tributaria de Galicia, dentro de los primeros veinte días de cada año, una relación de las personas físicas que efectuaron donativos durante el año anterior, con indicación de las cantidades donadas por cada una de estas personas.

El 25 % de los donativos monetarios, con el tope de la décima parte de la cuota íntegra autonómica y
la acotación a `$0` de toda deducción (notas 1, 2, 7 y 8).

```catala
scope GaliciaResearchDonationsDeduction:
  # Art. 5.Doce.1: «el 25 % [...] de los donativos monetarios».
  definition coefficient equals 25%

  # Art. 5.Doce.1: «hasta el límite del 10 % de dicha cuota». Un límite legal en `money` con un
  # único redondeo: la décima parte de la cuota íntegra autonómica completa del art. 73 LIRPF
  # (notas 1 y 2).
  definition donation_limit equals regional_gross_tax * 10%

  # Art. 5.Doce.1: dos importes legales —el 25 % de los donativos y el límite— y el menor de los
  # dos. La deducción es una minoración y nunca negativa, así que se acota en `$0` (nota 7).
  definition research_donations_deduction equals Money.max of $0, (Money.min of (donation_deduction_base * coefficient), (donation_limit))
```

## Artículo 5.Quince. Deducción por inversión en empresas que desarrollen actividades agrarias

Quince. Deducción por inversión en empresas que desarrollen actividades agrarias.

1\. Los contribuyentes podrán deducir en la cuota íntegra autonómica, y con un límite conjunto de 20.000 euros, el 20 % de las cantidades o, en caso de aportaciones no dinerarias, del valor de los bienes que destinen en el ejercicio a las siguientes inversiones:

a) Adquisición de capital social a consecuencia de acuerdos de constitución de sociedades o de ampliación de capital, así como cualquier aportación a reservas en:

1.º Sociedades de fomento forestal reguladas en la Ley 7/2012, de 28 de junio, de montes de Galicia, y otro tipo de sociedades de gestión conjunta.

2.º Entidades agrarias, cooperativas agrarias o de explotación comunitaria de la tierra que tengan por objeto exclusivo actividades agrarias.

3.º Entidades que tengan por objeto la movilización o recuperación de las tierras agrarias de Galicia al amparo de los instrumentos previstos en la Ley 11/2021, de 14 de mayo, de recuperación de la tierra agraria de Galicia.

b) Préstamos realizados a favor de las mismas entidades citadas en la letra a) anterior, así como garantías que el contribuyente constituya personalmente a favor de estas entidades.

c) Aportaciones que los socios capitalistas realicen a cuentas en participación constituidas para el desarrollo de actividades agrarias y en las que el partícipe gestor sea alguna de las entidades citadas en la letra a) anterior.

2\. Para tener derecho a estas deducciones deberán cumplirse los siguientes requisitos:

a) Las operaciones a las que sea de aplicación la deducción deben formalizarse en escritura pública, en la cual debe especificarse la identidad de los contribuyentes que pretendan aplicar esta deducción y el importe de la operación respectiva.

b) Las inversiones realizadas deben mantenerse en el patrimonio del contribuyente durante un período mínimo de cinco años, computado a partir del día siguiente a la fecha en que se formalice la operación en escritura pública. En caso de operaciones de financiación, el plazo de vencimiento deberá ser superior o igual a cinco años, sin que se pueda amortizar una cantidad superior al 20 % anual del importe de la principal. Durante ese mismo plazo de cinco años deben mantenerse las garantías constituidas.

c) El contribuyente puede formar parte del consejo de administración de la sociedad en que materializó la inversión, pero en ningún caso puede llevar a cabo funciones ejecutivas ni de dirección durante un plazo de diez años, ni puede mantener una relación laboral con la entidad objeto de la inversión durante ese mismo plazo, excepto en el caso de sociedades laborales o sociedades cooperativas.

Esta deducción es incompatible con las recogidas en los números nueve, diez y once de este artículo.

El 20 % de la base, con el tope conjunto de 20.000 euros, y solo si se acreditan los requisitos de
las letras a) a c) del número 2 (notas 4 a 7). La incompatibilidad del último párrafo la resuelve el
llamador con los números 9, 10 y 11 (nota 9).

```catala
scope GaliciaAgrarianCompanyInvestmentDeduction:
  # Art. 5.Quince.1: «el 20 % de las cantidades o, en caso de aportaciones no dinerarias, del
  # valor de los bienes» (nota 5).
  definition coefficient equals 20%

  # Regla general del art. 5.Quince: sin los requisitos de las letras a) a c) del número 2 no hay
  # deducción (nota 4).
  label no_right_to_agrarian_company_investment_deduction_art_5_quince
  definition agrarian_company_investment_deduction equals $0

  # Art. 5.Quince.1: «con un límite conjunto de 20.000 euros». Un solo producto sobre la base y el
  # tope después con `Money.min`; la deducción nunca es negativa y se acota en `$0` (notas 6 y 7).
  label agrarian_company_investment_deduction_art_5_quince
  exception no_right_to_agrarian_company_investment_deduction_art_5_quince
  definition agrarian_company_investment_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, (Money.min of ($20,000, (investment_deduction_base * coefficient)))
```
