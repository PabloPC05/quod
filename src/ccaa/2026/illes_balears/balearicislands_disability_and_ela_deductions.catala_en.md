> Module BalearicIslands_disability_and_ela_deductions
> Using Fiscal_types

# Decreto Legislativo 1/2014, de 6 de junio (Illes Balears) — Artículos 6 y 6 sexties: deducción
# autonómica por discapacidad del contribuyente y de los miembros de la unidad familiar y deducción
# por gastos derivados de la esclerosis lateral amiotrófica

Las dos deducciones de la cuota íntegra autonómica de las Illes Balears que giran alrededor de una
persona con discapacidad: la del art. 6, que concede 88 euros por discapacidad física o sensorial del
33 % al 65 %, 165 euros por la física o sensorial del 65 % o más y 165 euros por la psíquica del 33 %
o más, por cada contribuyente y por cada miembro de la unidad familiar residente en las islas, y la del
art. 6 sexties, que deduce el 100 % de los gastos con causa de la esclerosis lateral amiotrófica con un
tope de 3.500 euros. Cada `scope` calcula y publica su propio importe; la suma de las deducciones, su
aplicación a la cuota líquida autonómica y la compatibilidad entre ellas son del ticket de cierre de la
comunidad (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md`
(`BOE-A-2014-6925`, commit `7662a9e5c3e3b2220359bd58185c68a1ce678915`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2014, de 6 de junio, por el que se aprueba el Texto
Refundido de las disposiciones legales de la Comunidad Autónoma de las Illes Balears en materia de
tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las notas `<small>`
de consolidación, que no forman parte del texto articulado y que el intérprete de Catala 1.3.2 no
admite fuera de los bloques de código porque empiezan por `>`; `sources/README.md` confirma que el
fichero está consolidado a 2026-06-14 (Ley 4/2026, de 11 de junio, y Decreto-ley 1/2026), que es la
misma eficacia que fija el `MANIFEST`, sin redacción con efectos 1 de enero de 2027 en ninguno de los
dos preceptos transcritos.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-10`, huella
`02e20c1d3a06ba3e18703a539b8e0471d3ed389ed5b076e98cf73f6934397aa4`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration enumeration BalearicIslandsDisabilityType:
  -- PhysicalOrSensory
  -- Intellectual

declaration structure BalearicIslandsDisabledFamilyMember:
  data disability_type content BalearicIslandsDisabilityType
  data disability_level content Fiscal_types.DisabilityLevel

declaration scope BalearicIslandsDisabilityDeduction:
  # Art. 6.1: «Por cada contribuyente y, en su caso, por cada miembro de la unidad familiar
  # residente en las Illes Balears que tenga la consideración legal de persona con discapacidad
  # física, psíquica o sensorial»: 88 euros por discapacidad física o sensorial del 33 % al 65
  # %, 165 euros por discapacidad física o sensorial del 65 % o más y 165 euros por
  # discapacidad psíquica del 33 % o más. Un elemento por persona, con su naturaleza y grado.
  input disabled_family_members content list of BalearicIslandsDisabledFamilyMember
  # Art. 6.2: si los cónyuges tributan individualmente y tienen derecho al mínimo por
  # descendientes, «cada uno tiene derecho a aplicarse íntegramente la deducción»: no hay
  # prorrateo.
  # Art. 6.3: «la cuantía resultante de la suma de su base imponible total no supere el importe
  # de 33.000 euros en caso de tributación individual y de 52.800 euros en caso de tributación
  # conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal amount_per_member content list of money
  output disability_deduction content money

declaration scope BalearicIslandsElaExpensesDeduction:
  # Art. 6 sexties.1: «la cuantía correspondiente al cien por cien de los gastos satisfechos
  # durante el ejercicio derivados de la esclerosis lateral amiotrófica del contribuyente, o de
  # los descendientes o de los ascendientes del contribuyente a cargo de este, con un límite
  # máximo de 3.500 euros».
  # Art. 6 sexties.4: no se integran las primas de seguros de salud ni el resto de gastos que no
  # lleven causa de la ELA: el llamador entrega solo los gastos con esa causa.
  input ela_expenses content money
  # Art. 6 sexties.2: «la base imponible total no supere el importe de 84.480 euros en el caso de
  # tributación conjunta y de 52.800 euros en el caso de tributación individual».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # El tope de 3.500 euros es un límite conjunto para todos los contribuyentes que puedan
  # aplicarse el mínimo por descendientes o ascendientes respecto de un mismo sujeto (Manual de
  # la AEAT): el llamador entrega la parte que corresponde a este contribuyente.
  internal income_limit_met content boolean
  internal deductible_expenses content decimal
  output ela_expenses_deduction content money
```

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **Las tres cuantías del art. 6.1 son importes legales fijos que se leen de la naturaleza y el
   grado.** La letra a) da 88 euros a la minusvalía física o sensorial «de grado igual o superior al
   33 % e inferior al 65 %», la letra b) 165 euros a la física o sensorial «igual o superior al 65 %»
   y la letra c) 165 euros a la psíquica «igual o superior al 33 %». `Fiscal_types.DisabilityLevel`
   es exactamente esa escala con sus dos cortes —`Between33And65`, `AtLeast65` y `None`, que es el
   grado inferior al 33 % del art. 60.3 LIRPF—, así que el módulo no convierte porcentajes ni
   recalcula el baremo: el grado reconocido lo aporta el llamador ya resuelto (ADR 003 §4.2). Un
   elemento con `None` no es persona con discapacidad y aporta `$0.00`.

2. **La discapacidad psíquica no distingue grados por encima del 33 %.** La letra c) concede los
   mismos 165 euros a la minusvalía psíquica «de grado igual o superior al 33 %», sin el escalón del
   65 % que sí separa las letras a) y b) para la física o sensorial: `Between33And65` y `AtLeast65`
   cobran lo mismo cuando la naturaleza es psíquica.

3. **El límite del art. 6.3 es `<=` y depende de la modalidad.** «la cuantía resultante de la suma de
   su base imponible total no supere el importe de 33.000 euros en caso de tributación individual y de
   52.800 euros en caso de tributación conjunta»: «no supere» es `<=` (ADR 003 §1.1), de modo que
   33.000,00 euros exactos en individual y 52.800,00 en conjunta dan derecho y un céntimo más lo
   quita. El precepto fija dos umbrales, uno por modalidad, así que no se aplica un tope único por
   declaración. La suma se hace con el signo que traigan las bases (arts. 48.a y 50.3 LIRPF, ADR 003
   §4.1): una base imponible general negativa no se recorta para comparar.

4. **No hay prorrateo entre cónyuges (art. 6.2).** Cuando los cónyuges tributan individualmente y
   tienen derecho al mínimo por descendientes, «cada uno tiene derecho a aplicarse íntegramente la
   deducción». Por eso ninguna cuantía se divide entre contribuyentes y el contrato congelado no
   recibe un número de declarantes con derecho: cada uno entra con su propia lista de miembros.

5. **Un elemento de la lista por persona, sin prorrateo por titularidad.** La cabecera del art. 6.1
   concede la deducción «por cada contribuyente y, en su caso, por cada miembro de la unidad familiar
   residente en las Illes Balears que tenga la consideración legal de persona con discapacidad», y el
   Manual de la AEAT precisa que también se aplica por la discapacidad del cónyuge, que forma parte de
   la unidad familiar, con independencia de que este la aplique en su propia declaración. La lista
   `disabled_family_members` trae un elemento por persona —el contribuyente incluido— y el módulo
   suma sus cuantías, sin repartir ninguna entre declarantes (nota del backlog D-IB-16).

6. **«La consideración legal de persona con discapacidad» es el grado del 33 % del art. 60.3 LIRPF.**
   El art. 6.1 no define el concepto y remite a la normativa estatal del impuesto, que lo fija en un
   grado igual o superior al 33 %; el módulo lo recibe como `DisabilityLevel` distinto de `None` y no
   reconstruye el baremo del art. 367 del texto refundido de la Ley General de la Seguridad Social, que
   no está en `sources/MANIFEST.json`.

7. **Sin derecho, importe cero: regla base y una única excepción positiva.** Las dos deducciones se
   modelan como las del resto de la comunidad: una regla base de importe `$0` para el supuesto en que
   no se cumplen los requisitos y la concesión como excepción de la anterior bajo una condición
   positiva. Así ningún requisito se expresa con un `not` en `under condition` (AGENTS.md §1.2) y
   ninguna deducción en cuota puede resultar negativa (ADR 003 §4.1).

8. **El tope de 3.500 euros del art. 6 sexties.1 se arrastra en `decimal`, con el suelo `$0` por
   delante y una sola conversión a `money`.** «La cuantía correspondiente al cien por cien de los
   gastos satisfechos …, con un límite máximo de 3.500 euros» es una única magnitud: el gasto acotado
   en `$0` y en el tope, que la interna `deductible_expenses` publica en `decimal`; el 100 % se
   materializa al final con un solo producto —`$1.00 * deductible_expenses`—, de modo que no hay dos
   productos ni dos divisiones encadenados sobre `money` (ADR 003 §3.c.1 y §3.d.1). El suelo `$0`
   deja en cero unos gastos negativos, que son una entrada fuera de dominio (clase `negative_money`
   del ticket), en lugar de restar de la deducción.

9. **El límite de renta del art. 6 sexties.2 invierte el orden de las modalidades y también es `<=`.**
   «la base imponible total no supere el importe de 84.480 euros en el caso de tributación conjunta y
   de 52.800 euros en el caso de tributación individual»: el umbral alto es el de la conjunta —al
   contrario que en el art. 6.3— y «no supere» es `<=` (ADR 003 §1.1), así que 52.800,00 euros exactos
   en individual y 84.480,00 en conjunta dan derecho a la deducción.

10. **La base de la deducción de la ELA la depura el llamador.** El art. 6 sexties.4 excluye «las
    primas de seguros de salud ni el resto de gastos que no lleven causa de la esclerosis lateral
    amiotrófica», y el primer párrafo del art. 6 sexties.1 limita los sujetos a los descendientes y
    ascendientes «que den derecho a aplicar el mínimo por descendientes o por ascendientes que regulan
    los artículos 58 y 59» de la LIRPF; ninguna de esas dos calificaciones se puede comprobar con los
    datos del contrato congelado (ADR 003 §4.2), de modo que `ela_expenses` es el gasto ya depurado.

    El perímetro temporal es el del precepto: el art. 6 sexties.1 mide «el cien por cien de los
    gastos satisfechos durante el ejercicio», así que `ela_expenses` es el gasto del ejercicio que
    se liquida —ni el de ejercicios anteriores ni el previsto para los siguientes— y el llamador no
    entrega gasto de otro periodo. `ela_expenses` es un `money` sin fecha: el módulo no reconstruye
    el devengo del gasto ni lo reparte entre ejercicios.

11. **El tope de 3.500 euros es conjunto para todos los contribuyentes con derecho respecto de un
    mismo sujeto.** El Manual de la AEAT lo precisa y el contrato congelado lo recoge: el llamador
    entrega la parte que corresponde a este contribuyente, y el módulo aplica el tope sobre esa parte
    sin volver a repartirla. La compatibilidad con la deducción del art. 6 quinquies que declara el
    art. 6 sexties.4 es del llamador (ADR 004 §2): el módulo no suma ni excluye la deducción de
    cuidado de ese otro precepto.

## Artículo 6. Deducción autonómica para los declarantes con discapacidad física, psíquica o sensorial o con descendientes con esta condición.

###### Artículo 6. Deducción autonómica para los declarantes con discapacidad física, psíquica o sensorial o con descendientes con esta condición.

1\. Por cada contribuyente y, en su caso, por cada miembro de la unidad familiar residente en las Illes Balears que tenga la consideración legal de persona con discapacidad física, psíquica o sensorial, se establecen las siguientes deducciones según la naturaleza y el grado de la minusvalía:

a) Minusvalía física o sensorial de grado igual o superior al 33 % e inferior al 65 %: 88 euros.

b) Minusvalía física o sensorial de grado igual o superior al 65 %: 165 euros.

c) Minusvalía psíquica de grado igual o superior al 33 %: 165 euros.

2\. En caso de que los cónyuges hayan optado por la tributación individual y tengan derecho al mínimo por descendientes que regula el artículo 58 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, cada uno tiene derecho a aplicarse íntegramente la deducción.

3\. Tienen derecho a esta deducción los contribuyentes para quienes la cuantía resultante de la suma de su base imponible total no supere el importe de 33.000 euros en caso de tributación individual y de 52.800 euros en caso de tributación conjunta.

El apartado 1 fija el perímetro de personas con derecho —el contribuyente y los miembros de la unidad
familiar residentes en las Illes Balears con la consideración legal de persona con discapacidad física,
psíquica o sensorial— y las tres cuantías según la naturaleza y el grado de la minusvalía; el apartado 2
resuelve la tributación individual de los cónyuges con derecho al mínimo por descendientes, sin
prorrateo; y el apartado 3 somete el derecho a la suma de las bases imponibles, con un umbral por
modalidad.

```catala
scope BalearicIslandsDisabilityDeduction:
  # Art. 6.3: «la cuantía resultante de la suma de su base imponible total no supere el importe de
  # 33.000 euros en caso de tributación individual y de 52.800 euros en caso de tributación
  # conjunta». «No supere» es `<=` (ADR 003 §1.1): 33.000,00 euros exactos en individual y
  # 52.800,00 en conjunta dan derecho a la deducción y un céntimo más lo retira. Son dos umbrales,
  # uno por modalidad, y no un tope único de declaración. Una base imponible general negativa se
  # conserva con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma queda por debajo del
  # umbral y el límite se cumple igual, sin recortar la base.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $33,000.00
    else (general_tax_base + savings_tax_base) <= $52,800.00

  # Art. 6.1, letras a) a c): 88 euros por minusvalía física o sensorial del 33 % al 65 %, 165
  # euros por la física o sensorial del 65 % o más y 165 euros por la psíquica del 33 % o más. El
  # grado es `Fiscal_types.DisabilityLevel` (art. 60.3 LIRPF) y no un porcentaje: `Between33And65`
  # es el grado igual o superior al 33 % e inferior al 65 % de la letra a), `AtLeast65` el de la
  # letra b) y `None` el que no llega al 33 % y no genera la consideración legal de persona con
  # discapacidad. La letra c) no distingue el 65 % para la minusvalía psíquica. Cada importe es una
  # cuantía legal fija y no negativa, de modo que el suelo `$0` de cada sumando (ADR 003 §4.1) se
  # cumple por construcción y la suma de la lista no puede bajar de cero.
  definition amount_per_member equals
    map each member among disabled_family_members to
      match member.disability_type with pattern
      -- PhysicalOrSensory:
        (match member.disability_level with pattern
         -- None: $0.00
         -- Between33And65: $88.00
         -- AtLeast65: $165.00)
      -- Intellectual:
        (match member.disability_level with pattern
         -- None: $0.00
         -- Between33And65: $165.00
         -- AtLeast65: $165.00)

  # Art. 6.3: sin la suma de bases imponibles dentro del límite no se practica deducción alguna en
  # la cuota íntegra autonómica. Es la regla base del importe y la concede la excepción positiva de
  # abajo, sin ningún `not` (AGENTS.md §1.2).
  label no_right_to_disability_deduction_art_6_3
  definition disability_deduction equals $0

  # Arts. 6.1 y 6.2: la deducción es la suma de las cuantías de todos los miembros de la lista, cada
  # uno entero y sin prorrateo entre cónyuges («cada uno tiene derecho a aplicarse íntegramente la
  # deducción»). Son importes legales exactos en céntimos, así que `Money.sum` no redondea nada
  # (ADR 003 §3.c.2) y una lista vacía —ningún miembro con discapacidad— da `$0.00` sin regla
  # aparte.
  label disability_deduction_art_6_1
  exception no_right_to_disability_deduction_art_6_3
  definition disability_deduction
  under condition income_limit_met
  consequence equals Money.sum of amount_per_member
```

## Artículo 6 sexties. Deducción por gastos derivados de la esclerosis lateral amiotrófica (ELA).

###### Artículo 6 sexties. Deducción por gastos derivados de la esclerosis lateral amiotrófica (ELA).

1\. Se establece una deducción en la cuota íntegra autonómica por la cuantía correspondiente al cien por cien de los gastos satisfechos durante el ejercicio derivados de la esclerosis lateral amiotrófica del contribuyente, o de los descendientes o de los ascendientes del contribuyente a cargo de este, con un límite máximo de 3.500 euros.

A estos efectos, solo se pueden tener en cuenta los descendientes y los ascendientes del contribuyente que den derecho a aplicar el mínimo por descendientes o por ascendientes que regulan los artículos 58 y 59 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio.

2\. En todo caso, la aplicación de esta deducción exige que la base imponible total no supere el importe de 84.480 euros en el caso de tributación conjunta y de 52.800 euros en el caso de tributación individual.

3\. Los gastos que dan derecho a la deducción se justificarán mediante las facturas o los documentos equivalentes correspondientes, que se mantendrán a disposición de la administración tributaria.

4\. No se integran en la base de esta deducción las primas de seguros de salud ni el resto de gastos que no lleven causa de la esclerosis lateral amiotrófica.

Sin perjuicio de lo anterior, esta deducción es compatible con la deducción regulada en el artículo 6 quinquies de este texto refundido respecto de determinados gastos relativos a personas mayores de 65 años o a personas con discapacidad.

El apartado 1 fija la magnitud —el cien por cien de los gastos derivados de la ELA del contribuyente o
de los descendientes o ascendientes a cargo—, el tope de 3.500 euros y los sujetos cuyos gastos
computan, limitados a los que dan derecho al mínimo por descendientes o por ascendientes de los arts. 58
y 59 LIRPF; el apartado 2 añade el límite de base imponible, con el umbral de la conjunta por encima del
de la individual; el apartado 3 impone la justificación documental, que no reduce la cuantía; el
apartado 4 excluye de la base las primas de seguros de salud y los gastos sin causa de la ELA y declara
la compatibilidad con la deducción del art. 6 quinquies.

```catala
scope BalearicIslandsElaExpensesDeduction:
  # Art. 6 sexties.2: «la aplicación de esta deducción exige que la base imponible total no supere el
  # importe de 84.480 euros en el caso de tributación conjunta y de 52.800 euros en el caso de
  # tributación individual». El precepto enumera primero la conjunta y le da el umbral más alto, al
  # contrario que el art. 6.3; «no supere» es `<=` (ADR 003 §1.1), así que 52.800,00 euros exactos en
  # individual y 84.480,00 en conjunta dan derecho a la deducción. La suma de bases se conserva con
  # el signo que traigan sus sumandos (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base) <= $84,480.00
    else (general_tax_base + savings_tax_base) <= $52,800.00

  # Art. 6 sexties.1 y 6 sexties.4: la base de la deducción es el gasto satisfecho con causa de la ELA
  # que entrega el llamador ya depurado, acotado en `$0` —un gasto negativo es una entrada fuera de
  # dominio y no resta— y en el «límite máximo de 3.500 euros», que es un tope conjunto para todos los
  # contribuyentes con derecho respecto de un mismo sujeto y le llega ya repartido. La magnitud se
  # arrastra en `decimal` para que el único redondeo sea el del producto final (ADR 003 §3.c.1 y
  # §3.d.1): el tope es un importe legal en `money` y no se encadena ningún otro producto sobre él.
  definition deductible_expenses equals
    decimal of (Money.min of (Money.max of $0, ela_expenses), ($3,500.00))

  # Art. 6 sexties.2: sin la base imponible total dentro del límite, no se practica la deducción. Es
  # la regla base del importe y la concede la excepción positiva de abajo, sin ningún `not`
  # (AGENTS.md §1.2).
  label no_right_to_ela_expenses_deduction_art_6_sexties_2
  definition ela_expenses_deduction equals $0

  # Art. 6 sexties.1: «la cuantía correspondiente al cien por cien» del gasto acotado. El 100 % se
  # materializa con un único producto sobre `money` al final de la cadena, de modo que el único
  # redondeo es el de la conversión de `deductible_expenses` a céntimos (ADR 003 §3.d.1), y el
  # resultado no puede ser negativo porque la base ya está acotada en `$0` (ADR 003 §4.1). La
  # compatibilidad con la deducción del art. 6 quinquies que declara el art. 6 sexties.4 se resuelve
  # en el llamador (ADR 004 §2).
  label ela_expenses_deduction_art_6_sexties_1
  exception no_right_to_ela_expenses_deduction_art_6_sexties_2
  definition ela_expenses_deduction
  under condition income_limit_met
  consequence equals $1.00 * deductible_expenses
```
