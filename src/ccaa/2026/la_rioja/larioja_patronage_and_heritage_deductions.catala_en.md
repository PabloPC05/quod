> Module LaRioja_patronage_and_heritage_deductions
> Using Fiscal_types

# W2-LR-11 — Deducciones por mecenazgo y por el patrimonio histórico, con su límite conjunto y el del 30 % (art. 32.14, 32.15 y 32.16)

Las deducciones de la cuota íntegra autonómica riojana por donaciones en materia de mecenazgo
(art. 32.14), por las cantidades destinadas al patrimonio histórico (art. 32.15) y el doble límite que
las cierra (art. 32.16 y art. 32.14.g): el tope del 30 % de la cuota íntegra autonómica y el suelo de
la cuota líquida autonómica.

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(`BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`), líneas 675 a 742: Ley 10/2017, de 28 de diciembre, de medidas fiscales y
administrativas para el año 2018, artículos 32.14, 32.15 y 32.16.

El *scope* del módulo es la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-11`, huella
`43958b51ac61c02680493ef9c7cedb425bbbba1159acdc3db55c3a8415fe86e7`) y se reproduce aquí completa y
sin cambios:

```catala-metadata
declaration scope LaRiojaPatronageDonationsDeduction:
  # Art. 32.14.a): «una deducción del 15 % de las cantidades donadas durante el ejercicio para la
  # promoción y estímulo de las actividades previstas en el artículo 1 de la Ley 3/2021, de 28 de
  # abril, de Mecenazgo de la Comunidad Autónoma de La Rioja, y recogidas en la Estrategia
  # Regional de Mecenazgo». Art. 32.14.b): «una deducción del 15 % de las cantidades donadas ...
  # para la investigación, conservación, restauración, rehabilitación, consolidación, difusión,
  # exposición y adquisición de bienes ubicados en el territorio de la Comunidad Autónoma de La
  # Rioja».
  input promotion_donations content money
  input heritage_donations content money
  # Art. 32.14.c): «Las deducciones previstas en las letras a) y b) de este apartado 14 tendrán un
  # límite conjunto de 500 euros anuales».
  internal promotion_donation_amount content decimal
  internal heritage_donation_amount content decimal
  internal joint_limit content money
  output promotion_donations_deduction content money
  output heritage_patronage_donations_deduction content money

declaration scope LaRiojaCulturalCompaniesDonationsDeduction:
  # Art. 32.14.d): «una deducción del 20 % de las cantidades donadas durante el ejercicio a
  # empresas culturales con fondos propios inferiores a 300.000 euros con domicilio fiscal en el
  # territorio de la Comunidad Autónoma de La Rioja»; «El límite de la deducción aplicable por
  # contribuyente será de 500 euros anuales».
  input donations_to_cultural_companies content money
  output cultural_companies_donations_deduction content money

declaration scope LaRiojaAuthorsCulturalGoodsDonationDeduction:
  # Art. 32.14.e): «Los autores y creadores de bienes culturales y sus herederos podrán deducirse
  # el 20 % del importe a que ascienda la valoración de los bienes culturales de calidad
  # garantizada que sean donados, o sobre los que se constituya un derecho real de usufructo o
  # depósito temporal sin contraprestación en favor de las instituciones culturales de la
  # Comunidad Autónoma de La Rioja»; límite de 500 euros anuales por contribuyente.
  input cultural_goods_valuation content money
  output authors_cultural_goods_donation_deduction content money

declaration scope LaRiojaHeritageConservationDeduction:
  # Art. 32.15: «una deducción del 15 % de las cantidades destinadas a investigación,
  # conservación, restauración, rehabilitación o consolidación de bienes que sean de su
  # titularidad en propiedad o en usufructo, que formen parte del patrimonio histórico de La
  # Rioja y que estén inscritos en el Registro General del Patrimonio Cultural, Histórico y
  # Artístico de La Rioja»; «El límite de la deducción aplicable por contribuyente será de 500
  # euros anuales».
  input conservation_amounts content money
  output heritage_conservation_deduction content money

declaration scope LaRiojaPatronageDeductionsLimit:
  # Art. 32.14.g): «La suma de las deducciones de este apartado 14 no podrá exceder, en ningún
  # caso, el límite del 30 % de la cuota íntegra autonómica del sujeto pasivo». El tope del 30 %
  # alcanza solo a la suma del apartado 14; la deducción del apartado 15 no está enumerada y solo
  # la limita el suelo de la cuota líquida del art. 32.16: «La cuota líquida autonómica no podrá
  # arrojar un resultado negativo como consecuencia del resultado de las operaciones derivadas de
  # la aplicación de las deducciones recogidas en los apartados 14 y 15 de este artículo» (ADR 009
  # §4).
  input regional_gross_tax content money
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68».
  input article_68_2_to_68_5_deductions content money
  # Las demás deducciones autonómicas del ejercicio, ya resueltas por el llamador.
  input other_regional_deductions content list of money
  # Las deducciones del apartado 14 que el contribuyente aplica —letras a), b), d) y e)—: solo su
  # suma la acota el 30 % de la letra g).
  input section_14_deductions content list of money
  # La deducción del apartado 15, con el tope de 500 euros de su propio scope ya aplicado: el 30 %
  # de la letra g) no la alcanza.
  input section_15_deduction content money
  internal half_of_article_68_2_to_68_5_deductions content decimal
  internal available_net_tax_liability content decimal
  internal section_14_total content decimal
  internal total_before_limit content decimal
  internal thirty_percent_limit content money
  # Art. 32.14.g): la suma del apartado 14 acotada al 30 % de la cuota íntegra autonómica.
  output section_14_deductions_total content money
  # Art. 32.16: los apartados 14 y 15 sumados, acotados a la cuota líquida disponible.
  output patronage_and_heritage_deductions_total content money
  # Art. 32.16: techo efectivo del bloque, en `$0` si no queda cuota líquida disponible.
  output patronage_deductions_limit content money
```

Decisiones de modelado que la letra de los artículos no cierra y que se aplican aquí:

1. **Cada tipo es un producto único sobre la base de la deducción.** Los arts. 32.14.a) y b) y 32.15
   conceden «una deducción del 15 %» y los arts. 32.14.d) y e) «una deducción del 20 %» de las
   cantidades donadas o destinadas, ya calificadas por el llamador. El porcentaje se aplica una sola
   vez, se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d.1): no
   hay ningún producto encadenado sobre `money`.
2. **El límite de 500 euros del art. 32.14.c) es conjunto, no individual.** El texto dice «Las
   deducciones previstas en las letras a) y b) de este apartado 14 tendrán un límite conjunto de 500
   euros anuales», de modo que acota la **suma** de las dos, no cada una por separado: con 400,00
   euros de deducción por la letra a) y 400,00 por la b) el contribuyente aplica 500,00 y no 800,00.
   El importe es un dato legal en `money` (`joint_limit`).
3. **«Límite conjunto» excedido: la letra a) se aplica primero.** Ni el art. 32.14.c) ni el Manual de
   Renta reparten el exceso entre las dos letras, y el Planner deja el reparto al orden en que el
   llamador las aplica; el módulo fija ese orden en el orden del texto —letra a) y después letra
   b)—, de modo que la letra b) solo puede aplicar lo que deje libre la a). Es una decisión de
   reparto, no de cuantía: mientras la suma no exceda, las dos letras se publican enteras. Queda
   como duda 1 del cierre.
4. **La comparación con el límite se hace en `decimal`.** La suma de las dos deducciones se compara
   con el límite conjunto antes de convertirla a `money`, porque comparar dos importes ya redondeados
   desplaza el umbral hasta un céntimo (ADR 003 §3.a): 150,00 + 349,9995 no es 500,00 y el tope no
   muerde.
5. **Los 500 euros de los arts. 32.14.d), 32.14.e) y 32.15 son importes legales por contribuyente.**
   Cada *scope* aplica su propio tope, independiente de los demás, con `Money.min`: son tres límites
   separados que recaen sobre bases distintas y el texto no los hace conjuntos (a diferencia del
   art. 32.14.c), que sí lo dice expresamente).
6. **El umbral de 300.000 euros del art. 32.14.d) mide los fondos propios de la empresa cultural, no
   la donación.** La condición —«empresas culturales con fondos propios inferiores a 300.000 euros
   con domicilio fiscal en el territorio de la Comunidad Autónoma de La Rioja»— es un hecho del
   expediente que el módulo no recibe y que el llamador califica antes de agregar el importe donado
   (ADR 003 §4.2). Lo mismo vale para el destino de las donaciones a las actividades del apartado
   d), para las actividades del art. 1 de la Ley 3/2021 y de la Estrategia Regional de Mecenazgo, para
   la calificación de los bienes del art. 32.14.b) y e), y para la inscripción en el Registro General
   del Patrimonio Cultural, Histórico y Artístico de La Rioja del art. 32.15.
7. **Las donaciones en especie se reciben ya valoradas.** El art. 32.14.c), párrafo segundo, equipara
   a las donaciones dinerarias «las donaciones o aportaciones de medios materiales» y remite su
   valoración al art. 18 de la Ley 49/2002: el módulo recibe el resultado de esa valoración en
   `money`, porque la regla de valoración no está en la norma fijada.
8. **El 30 % del art. 32.14.g) se mide sobre la cuota íntegra autonómica, no sobre una base
   liquidable.** «El límite del 30 % de la cuota íntegra autonómica del sujeto pasivo» recae sobre la
   cuota que la comunidad obtiene aplicando sus tipos a las bases liquidables general y del ahorro:
   entra como `regional_gross_tax` y el límite es un importe legal calculado con un solo producto.
9. **El art. 32.16 añade un segundo techo, no una regla de cálculo distinta.** «La cuota líquida
   autonómica no podrá arrojar un resultado negativo como consecuencia del resultado de las
   operaciones derivadas de la aplicación de las deducciones recogidas en los apartados 14 y 15»
   significa que la suma de esas deducciones no puede exceder de la cuota líquida disponible antes de
   aplicarlas: la cuota íntegra autonómica menos el 50 % de las deducciones de los apartados 2, 3, 4 y
   5 del art. 68 LIRPF (art. 77.1.a) LIRPF) y menos las demás deducciones autonómicas del ejercicio.
   Esa cuota líquida disponible se arrastra en `decimal` (`available_net_tax_liability`) y el techo
   efectivo es el menor entre ella y el 30 % de la cuota íntegra.
10. **`patronage_deductions_limit` publica el techo efectivo y
    `patronage_and_heritage_deductions_total` el importe que se aplica.** El techo efectivo es
    `min(30 % de la cuota íntegra, cuota líquida disponible)`, acotado en `$0`; el total es
    `min(suma solicitada, techo efectivo)`, de modo que el Integrador no vuelve a aplicar ninguno de
    los dos límites. Si el contribuyente no aplica ninguna deducción de los apartados 14 y 15, los
    dos importes son cero y el tope del 30 % se publica igualmente.
11. **Suelo en `$0` en toda deducción y en cada sumando (ADR 003 §4.1).** Una donación, una
    valoración, una cantidad destinada o una cuota íntegra negativas son datos fuera de dominio
    (ADR 003 §4.4): una deducción en cuota es una minoración y no puede valer menos que cero, así que
    cada producto se acota en cero y las salidas también. El recorte alcanza a la deducción y no a las
    entradas, que el módulo no toca.
12. **El módulo no divide: no hay divisor que proteger.** Ninguno de los tres artículos prorratea la
    deducción entre cotitulares, por meses o por miembros de una unidad familiar, de modo que no hace
    falta la guarda `Integer.max of (…, 1)`. Los ceros que pueden colapsar los productos son el de la
    base de cada deducción y el de la cuota de la que salen los dos techos; se prueban todos.
13. **Sin `label` ni `exception`.** Cada *scope* tiene una sola regla de cálculo y ninguna hipótesis
    alternativa que pueda concurrir sobre la misma salida: no hay excepciones que encadenar ni
    condición negativa alguna que silencie un `Conflict` (AGENTS.md §1.2).
14. **El art. 32.14.f) no se modela aquí: es una incompatibilidad del llamador.** «Las deducciones
    establecidas en las letras a) y b) anteriores serán incompatibles con las deducciones reguladas en
    las letras d) y e)» enfrenta salidas del mismo módulo, pero la `catala-metadata` congelada no
    recibe ningún dato que permita decidir cuál aplica el contribuyente (las dos alternativas son
    legales y la elección es suya). El módulo publica las cuatro deducciones y el llamador aplica una
    de las dos familias. Queda como duda 2 del cierre.
15. **La incompatibilidad con el crédito fiscal de la Ley de Mecenazgo (art. 32.16) tampoco se
    modela.** El «crédito fiscal a que se refiere la Ley de Mecenazgo de la Comunidad Autónoma de La
    Rioja, en tanto el referido crédito fiscal permanezca vigente» no es una deducción de este
    fragmento ni un importe de la norma fijada: entra como hecho del llamador y queda como duda 3.
16. **El art. 32.14.h) es una obligación de suministro de información**, no una deducción: no se
    modela.
17. **Ninguno de los apartados de ADR que nombran La Rioja resuelve estos artículos.** El ADR 006 §10
    (art. 32.10), §11 (art. 32.9), §12 (arts. 32.2 y 32.11) y §13 (arts. 32.3 y 32.6) tratan
    preceptos distintos; los arts. 32.14, 32.15 y 32.16 se modelan con la letra del BOE y las
    convenciones del ADR 003.

La cuota líquida autonómica de la que parte el art. 32.16 se toma del art. 77 de la Ley 35/2006
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, líneas 2704 a 2714), que es la norma que la
determina:

## Artículo 77. Cuota líquida autonómica.

1\. La cuota líquida autonómica será el resultado de disminuir la cuota íntegra autonómica en la suma de:

a) El 50 por ciento del importe total de las deducciones previstas en los apartados 2, 3, 4 y 5 del artículo 68 de esta Ley, con los límites y requisitos de situación patrimonial previstos en sus artículos 69 y 70.

b) El importe de las deducciones establecidas por la Comunidad Autónoma en el ejercicio de las competencias previstas en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias.

2\. El resultado de las operaciones a que se refiere el apartado anterior no podrá ser negativo.

Las notas de consolidación que acompañan al artículo en el texto fijado son historial de reformas y no
texto articulado, así que se excluyen citándolas (`sources/README.md`).

Texto legal de la Ley 10/2017 de La Rioja:

## Artículo 32.14. Deducción por donaciones irrevocables, puras y simples en materia de mecenazgo.

14\. Deducción por donaciones irrevocables, puras y simples en materia de mecenazgo.

a) Los contribuyentes podrán aplicar una deducción del 15 % de las cantidades donadas durante el ejercicio para la promoción y estímulo de las actividades previstas en el artículo 1 de la Ley 3/2021, de 28 de abril, de Mecenazgo de la Comunidad Autónoma de La Rioja, y recogidas en la Estrategia Regional de Mecenazgo.

b) Los contribuyentes podrán aplicar una deducción del 15 % de las cantidades donadas durante el ejercicio para la investigación, conservación, restauración, rehabilitación, consolidación, difusión, exposición y adquisición de bienes ubicados en el territorio de la Comunidad Autónoma de La Rioja cuya titularidad sea de la Administración pública de la Comunidad Autónoma de La Rioja, y/o que hayan sido declarados expresa e individualizadamente bienes de interés cultural e inscritos como tales en el Inventario de Patrimonio Histórico de La Rioja.

c) Las deducciones previstas en las letras a) y b) de este apartado 14 tendrán un límite conjunto de 500 euros anuales.

A los efectos de aplicar la deducción prevista en dichas letras a) y b), se equiparan a las donaciones dinerarias las donaciones o aportaciones de medios materiales. El valor de las donaciones o aportaciones de medios materiales se calculará de conformidad con los criterios de valoración contenidos en el artículo 18 de la Ley 49/2002, de 23 de diciembre, de régimen fiscal de las entidades sin fines lucrativos y de los incentivos fiscales al mecenazgo.

d) Los contribuyentes podrán aplicar una deducción del 20 % de las cantidades donadas durante el ejercicio a empresas culturales con fondos propios inferiores a 300.000 euros con domicilio fiscal en el territorio de la Comunidad Autónoma de La Rioja, para ser empleados en el desarrollo de las siguientes actividades:

1.º La cinematografía, las artes audiovisuales y las artes multimedia.

2.º Las artes escénicas, la música, la danza, el teatro y el circo.

3.º Las artes plásticas o bellas artes, la fotografía y el diseño.

4.º El libro, la lectura y las ediciones literarias, fonográficas y cinematográficas, en cualquier soporte o formato, incluyendo el libro y la lectura.

5.º Las relacionadas con la investigación, documentación, conservación, restauración, recuperación, difusión y promoción del patrimonio cultural material e inmaterial de La Rioja.

6.º El folclore y las tradiciones populares de La Rioja, especialmente la música popular y las danzas tradicionales.

7.º Las artes aplicadas como la joyería y cerámica artesanal.

El límite de la deducción aplicable por contribuyente será de 500 euros anuales.

e) Los autores y creadores de bienes culturales y sus herederos podrán deducirse el 20 % del importe a que ascienda la valoración de los bienes culturales de calidad garantizada que sean donados, o sobre los que se constituya un derecho real de usufructo o depósito temporal sin contraprestación en favor de las instituciones culturales de la Comunidad Autónoma de La Rioja.

El límite de la deducción aplicable por contribuyente será de 500 euros anuales.

Corresponde a la consejería competente en materia de Cultura aceptar las citadas donaciones, usufructos y depósitos, según lo dispuesto en el artículo 50.2 de la Ley 11/2005, de 19 de octubre, de Patrimonio de la Comunidad Autónoma de La Rioja. Dicha valoración se llevará a cabo de conformidad con las reglas contenidas en el artículo 18 de la Ley 49/2002, de 23 de diciembre.

f) Las deducciones establecidas en las letras a) y b) anteriores serán incompatibles con las deducciones reguladas en las letras d) y e).

g) La suma de las deducciones de este apartado 14 no podrá exceder, en ningún caso, el límite del 30 % de la cuota íntegra autonómica del sujeto pasivo.

h) Las personas y entidades beneficiarias de las distintas formas de mecenazgo a que se refiere el presente apartado deberán remitir a la consejería competente en materia de Hacienda información sobre las certificaciones emitidas de las donaciones y aportaciones deducibles percibidas durante cada año natural, en la que, además de sus datos de identificación, deberá constar la siguiente información referida a los donantes y aportantes:

1.º Nombre y apellidos, razón o denominación social.

2.º Número de identificación fiscal.

3.º Importe de la donación o aportación. En caso de que sean en especie, valoración de lo donado o aportado.

4.º Referencia a si la donación o aportación se percibe para los acontecimientos de excepcional interés regional a los que hace referencia el artículo 9 de la Ley de Mecenazgo de la Comunidad Autónoma de La Rioja.

5.º Indicación de la deducción a la que da derecho el donativo.

Esta información se presentará durante el mes de enero de cada año, en relación con las donaciones percibidas en el año inmediato anterior, y deberá presentarse en soporte directamente legible por ordenador o medios telemáticos, de acuerdo con las especificaciones aprobadas reglamentariamente.

Las obligaciones derivadas de esta letra no se aplicarán en el caso de que ya sean objeto de declaración ante la Administración tributaria del Estado en cumplimiento de otra normativa de alcance estatal.

A estos efectos, el Gobierno de La Rioja solicitará a la Agencia Estatal de Administración Tributaria el suministro de dicha información. Mientras dicho suministro de información no esté regulado, las personas y entidades beneficiarias de mecenazgo que hayan aportado la información exigida en esta disposición a la Administración tributaria del Estado, deberán aportar una copia de dicha declaración ante la Administración autonómica en la forma y plazos previstos reglamentariamente.

15\. Deducción de las cantidades destinadas a investigación, conservación, restauración, rehabilitación o consolidación de bienes que formen parte del patrimonio histórico de La Rioja.

Los contribuyentes podrán aplicar una deducción del 15 % de las cantidades destinadas a investigación, conservación, restauración, rehabilitación o consolidación de bienes que sean de su titularidad en propiedad o en usufructo, que formen parte del patrimonio histórico de La Rioja y que estén inscritos en el Registro General del Patrimonio Cultural, Histórico y Artístico de La Rioja. No podrá aplicarse esta deducción a las cantidades destinadas a inversiones empresariales.

El límite de la deducción aplicable por contribuyente será de 500 euros anuales.

16\. Límite a las deducciones de los apartados 14 y 15 anteriores e incompatibilidad.

La cuota líquida autonómica no podrá arrojar un resultado negativo como consecuencia del resultado de las operaciones derivadas de la aplicación de las deducciones recogidas en los apartados 14 y 15 de este artículo.

Las deducciones establecidas en este artículo resultarán incompatibles con el crédito fiscal a que se refiere la Ley de Mecenazgo de la Comunidad Autónoma de La Rioja, en tanto el referido crédito fiscal permanezca vigente.

Los tres artículos fijan cinco magnitudes: las dos deducciones del 15 % del art. 32.14 con su límite
conjunto de 500 euros (notas 1 a 5), la deducción del 20 % a empresas culturales y la del 20 % de los
bienes culturales de los autores, cada una con su propio tope de 500 euros (notas 5, 6 y 7), la
deducción del 15 % del art. 32.15 con su tope de 500 euros (notas 1 y 5) y el doble límite del
art. 32.14.g) y del art. 32.16 sobre el conjunto (notas 8 a 10).

```catala
scope LaRiojaPatronageDonationsDeduction:
  # Art. 32.14.a): «una deducción del 15 % de las cantidades donadas durante el ejercicio». Un solo
  # producto arrastrado en `decimal` y acotado en cero, porque una deducción en cuota es una
  # minoración y nunca negativa (notas 1 y 11; ADR 003 §3.d.1 y §4.1).
  definition promotion_donation_amount equals
    Decimal.max of 0.0, ((decimal of promotion_donations) * 15%)

  # Art. 32.14.b): «una deducción del 15 % de las cantidades donadas durante el ejercicio» para los
  # bienes del patrimonio histórico riojano, con el mismo criterio que la letra a).
  definition heritage_donation_amount equals
    Decimal.max of 0.0, ((decimal of heritage_donations) * 15%)

  # Art. 32.14.c): «un límite conjunto de 500 euros anuales», un importe legal en `money` que acota
  # la suma de las dos letras y no cada una por separado (notas 2 y 5).
  definition joint_limit equals $500.00

  # Art. 32.14.c): mientras la suma de las dos deducciones no excede del límite conjunto, la letra a)
  # se publica entera, con una sola conversión a `money`. La comparación se hace en `decimal` para no
  # desplazar el umbral un céntimo (nota 4; ADR 003 §3.a).
  definition promotion_donations_deduction equals
    if (promotion_donation_amount + heritage_donation_amount) <= (decimal of joint_limit) then
      $1.00 * promotion_donation_amount
    else Money.min of ($1.00 * promotion_donation_amount), (joint_limit)

  # Art. 32.14.c): excedido el límite conjunto, la letra a) —la primera del texto— lo agota primero y
  # la letra b) solo aplica el resto, con suelo en `$0` (notas 3 y 11).
  definition heritage_patronage_donations_deduction equals
    if (promotion_donation_amount + heritage_donation_amount) <= (decimal of joint_limit) then
      $1.00 * heritage_donation_amount
    else
      Money.max of $0,
        (joint_limit - promotion_donations_deduction)
```

```catala
scope LaRiojaCulturalCompaniesDonationsDeduction:
  # Art. 32.14.d): «una deducción del 20 % de las cantidades donadas durante el ejercicio a empresas
  # culturales», con el tope de la misma letra —«El límite de la deducción aplicable por
  # contribuyente será de 500 euros anuales»—. La condición de los 300.000 euros de fondos propios y
  # el domicilio fiscal riojano los califica el llamador (notas 1, 5 y 6).
  definition cultural_companies_donations_deduction equals
    Money.max of $0,
      (Money.min of
        ($1.00 *
          (Decimal.max of 0.0, ((decimal of donations_to_cultural_companies) * 20%))),
        ($500.00))
```

```catala
scope LaRiojaAuthorsCulturalGoodsDonationDeduction:
  # Art. 32.14.e): «podrán deducirse el 20 % del importe a que ascienda la valoración de los bienes
  # culturales de calidad garantizada que sean donados», con su propio tope de 500 euros anuales. La
  # valoración llega ya practicada por el llamador y la aceptación de la consejería es un hecho suyo
  # (notas 1, 5, 6 y 7).
  definition authors_cultural_goods_donation_deduction equals
    Money.max of $0,
      (Money.min of
        ($1.00 * (Decimal.max of 0.0, ((decimal of cultural_goods_valuation) * 20%))),
        ($500.00))
```

```catala
scope LaRiojaHeritageConservationDeduction:
  # Art. 32.15: «una deducción del 15 % de las cantidades destinadas a investigación, conservación,
  # restauración, rehabilitación o consolidación de bienes [...] del patrimonio histórico de La
  # Rioja», con el tope de 500 euros anuales de su párrafo tercero. La titularidad, la inscripción en
  # el Registro General del Patrimonio Cultural, Histórico y Artístico de La Rioja y la exclusión de
  # las inversiones empresariales las califica el llamador (notas 1, 5 y 6).
  definition heritage_conservation_deduction equals
    Money.max of $0,
      (Money.min of
        ($1.00 * (Decimal.max of 0.0, ((decimal of conservation_amounts) * 15%))),
        ($500.00))
```

```catala
scope LaRiojaPatronageDeductionsLimit:
  # Art. 77.1.a) LIRPF: «El 50 por ciento del importe total de las deducciones previstas en los
  # apartados 2, 3, 4 y 5 del artículo 68», que minora la cuota íntegra autonómica antes de las
  # deducciones autonómicas (nota 9).
  definition half_of_article_68_2_to_68_5_deductions equals
    Decimal.max of 0.0, ((decimal of article_68_2_to_68_5_deductions) * 50%)

  # Art. 32.16: la cuota líquida autonómica disponible antes de los apartados 14 y 15 es la cuota
  # íntegra autonómica menos el 50 % del art. 68 y menos las demás deducciones autonómicas del
  # ejercicio. Se arrastra en `decimal` y su suelo en `$0` se aplica al convertirlo a `money` (notas
  # 9 y 11).
  definition available_net_tax_liability equals
    (decimal of regional_gross_tax)
    - half_of_article_68_2_to_68_5_deductions
    - (Decimal.sum of
        (map each deduction among other_regional_deductions to (decimal of deduction)))

  # Art. 32.14.g): «el límite del 30 % de la cuota íntegra autonómica del sujeto pasivo», un importe
  # legal con un solo producto sobre `money` y suelo en `$0` (notas 8 y 11).
  definition thirty_percent_limit equals
    Money.max of $0, (regional_gross_tax * 30%)

  # Las deducciones de los apartados 14 y 15 que el contribuyente aplica, sumadas en `decimal` y con
  # suelo en cero (ADR 003 §3.d.1 y §4.1).
  definition section_14_total equals
    Decimal.max of 0.0,
      (Decimal.sum of
        (map each deduction among section_14_deductions to (decimal of deduction)))

  # Art. 32.14.g): solo el apartado 14 queda sujeto al 30 % de la cuota íntegra autonómica.
  definition section_14_deductions_total equals
    Money.max of $0,
      (Money.min of ($1.00 * section_14_total), thirty_percent_limit)

  # El cierre del art. 32.16 suma los apartados 14 y 15 después de aplicar el tope propio del 14.
  definition total_before_limit equals
    (decimal of section_14_deductions_total) + (decimal of section_15_deduction)

  # Techo informativo del bloque: el menor entre el 30 % aplicable al apartado 14 y la cuota
  # líquida disponible. El apartado 15 no recibe este tope del 30 % (art. 32.14.g; ADR 009 §4).
  definition patronage_deductions_limit equals
    Money.max of $0,
      (Money.min of thirty_percent_limit, ($1.00 * available_net_tax_liability))

  # Art. 32.16: la suma del apartado 14 ya limitado y del apartado 15 no puede superar la cuota
  # líquida disponible. No se usa el techo del 30 % otra vez sobre el apartado 15.
  definition patronage_and_heritage_deductions_total equals
    Money.max of $0,
      (Money.min of ($1.00 * total_before_limit), ($1.00 * available_net_tax_liability))
```
