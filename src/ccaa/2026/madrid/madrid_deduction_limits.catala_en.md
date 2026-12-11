> Module Madrid_deduction_limits
> Using Fiscal_types

# W2-M-17 — Límites y requisitos formales aplicables a determinadas deducciones (art. 18)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación, que no forman parte del texto articulado: el apartado 4 se debe a
la disposición final 1.5 de la Ley 6/2025, de 23 de diciembre, el conjunto del precepto al art.
único 8 de la Ley 5/2024, de 20 de noviembre y al art. único 22 de la Ley 13/2023, de 15 de
diciembre, y el apartado 2 al art. único 9 de la Ley 3/2023, de 16 de marzo. `sources/README.md` no
declara ninguna redacción con efectos 1 de enero de 2027 en la norma madrileña —`source_effective_date`
2026-07-11, «2026 sí; sin texto posterior en el cuerpo»—, de modo que la redacción fijada es la
vigente en el ejercicio 2026.

El *scope* del módulo, `MadridDeductionsIncomeLimits`, es la `catala-metadata` congelada por el
Planner (`docs/wave2_backlog/madrid.json`, ticket `W2-M-17`, artículos: CCAA_MADRID 18, huella
`4c9f83ff3f8acb5496190ddf75bceb9b376f99b080411256b3d92816914fe1d7`) y se reproduce aquí sin cambios:

```catala-metadata
declaration scope MadridDeductionsIncomeLimits:
  # Art. 18.1: base imponible del contribuyente (general más ahorro) y suma de
  # las bases imponibles de todos los miembros de la unidad familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input family_unit_tax_bases_sum content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 18.2: base imponible del contribuyente y del resto de miembros de su
  # unidad familiar, frente a 30.930 euros por miembro.
  input family_unit_members content integer
  # Art. 18.3: base liquidable general más la del ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  output articles_6_7_8_income_limit_met content boolean
  output article_4_income_limit_met content boolean
  output family_unit_income_limit_met content boolean
  output articles_10_to_13_bis_income_limit_met content boolean
  output donations_base_limit content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Cinco salidas, cinco contratos.** El art. 18 no calcula ninguna deducción: fija qué
   contribuyentes tienen derecho a las de los arts. 4, 6, 7, 8, 10, 10 bis, 10 ter, 11, 11 bis, 13 y
   13 bis, y cuál es la base máxima de la del art. 9. El *scope* publica un booleano por límite de
   renta
   —`articles_6_7_8_income_limit_met` (art. 18.1, párrafo primero), `article_4_income_limit_met`
   (párrafo segundo), `family_unit_income_limit_met` (párrafo tercero) y
   `articles_10_to_13_bis_income_limit_met` (apartado 2)— y el importe del tope de la base de la
   deducción del art. 9 (`donations_base_limit`, apartado 3). La acumulación de los límites queda en
   el consumidor porque el párrafo tercero solo restringe las deducciones de los arts. 4 y 8: fundirlo
   con los dos primeros booleanos negaría el derecho de las deducciones de los arts. 6 y 7, que ese
   párrafo no menciona. `Madrid_birth_and_adoption_deductions` (art. 4) consume
   `article_4_income_limit_met` y `family_unit_income_limit_met`, `Madrid_housing_lease_deductions`
   (art. 8) consume `articles_6_7_8_income_limit_met` y `family_unit_income_limit_met`, y
   `Madrid_donations_deduction` (art. 9) recibe `donations_base_limit`: es la interfaz que ya está
   fusionada en `main` y este módulo no la reinterpreta.
2. **«no sea superior a» y «no supere» son `<=`.** Los cuatro límites de renta del art. 18 usan
   fórmulas de la fila «no supere U», «no exceda U», «sin exceder U», «hasta U» del ADR 003 §1.1, que
   se traduce como `<= U`: el importe exactamente igual al umbral entra y el céntimo de más queda
   fuera. El Manual práctico de Renta 2025 de la AEAT, Parte 2 («Deducciones autonómicas»), Comunidad
   de Madrid, epígrafe «Por arrendamiento de la vivienda habitual», reproduce la misma fórmula («la
   suma de las bases imponibles general y del ahorro de todos los miembros de la unidad familiar de la
   que el contribuyente pueda formar parte no podrá ser superior a 61.860 euros»), de modo que la
   frontera se prueba en `u - 0,01`, `u` y `u + 0,01` y el umbral pertenece al lado del derecho.
3. **Las dos modalidades de tributación llevan umbrales propios y no se pueden confundir.** El
   párrafo primero compara con 26.414,22 euros en individual y con 37.322,20 en conjunta; el párrafo
   segundo, con 30.930 euros en individual y con los mismos 37.322,20 en conjunta. Los 37.322,20 de
   la conjunta no son «los 26.414,22 más un margen» ni el límite del art. 4 se eleva a 37.322,20 en
   individual: son cuatro cifras del texto y el módulo publica las dos ramas de cada límite. El Manual
   de Renta 2025, Parte 2, epígrafe «Por nacimiento o adopción de hijos», confirma el par del art. 4
   («La suma de la base imponible general y la del ahorro no debe superar 30.930 euros en tributación
   individual y 37.322,20 euros en el caso de tributación conjunta»). En tributación conjunta la base
   que se compara es la de la declaración conjunta —el Manual lo dice expresamente para el art. 4:
   «En el caso de tributación conjunta será la base imponible de dicha declaración la que se tenga en
   cuenta a efectos del límite fijado»—, y ese dato ya formado es el que el llamador entrega en
   `general_tax_base` y `savings_tax_base` (ADR 003 §4.4).
4. **El límite de la unidad familiar del párrafo tercero se acumula en las dos modalidades y solo
   afecta a los arts. 4 y 8.** El precepto empieza con «sin perjuicio de los límites generales
   establecidos en los párrafos anteriores», así que no sustituye a los umbrales del contribuyente
   sino que se suma a ellos, y no distingue por modalidad: la unidad familiar de la que el
   contribuyente pueda formar parte existe igual en individual que en conjunta. El Manual de Renta
   2025 lo publica como un segundo límite, «b. Unidad familiar», junto al «a. Contribuyente», y
   precisa que «ambos límites de bases deberán cumplirse». Por eso `family_unit_income_limit_met` no
   depende de `filing_mode` y su resultado se conjunta con el del límite propio en los módulos de los
   arts. 4 y 8.
5. **`family_unit_tax_bases_sum` cuenta a cada miembro una sola vez, contribuyente incluido.** El
   párrafo tercero computa «las bases imponibles en los mismos términos previstos en el primer
   párrafo», es decir, base imponible general más base del ahorro de cada miembro. En tributación
   conjunta esa suma coincide con la base imponible de la declaración conjunta, y el llamador no debe
   añadir dos veces la base del contribuyente. Es una precondición de dominio documentada, no un
   cálculo de este *scope* (ADR 003 §4.4): el módulo no reconstruye las bases de terceros.
6. **Art. 18.2: el umbral es 30.930 euros por miembro y la base comparada es la misma suma
   familiar.** «La base imponible del contribuyente … junto con la correspondiente al resto de
   miembros de su unidad familiar» es la suma de las bases de todos los miembros, contribuyente
   incluido, que es exactamente `family_unit_tax_bases_sum`; el umbral es
   «la cantidad en euros resultante de multiplicar por 30.930 el número de miembros de dicha unidad
   familiar», y el número de miembros es el de esa misma unidad, de modo que el contribuyente computa
   como uno. El Manual de Renta 2025, Parte 2, epígrafe «Por cuidado de hijos menores de 3 años,
   mayores dependientes y personas con discapacidad», reproduce la regla sin ambigüedad («la suma de
   la base imponible general y del ahorro del contribuyente, junto con la correspondiente al resto de
   miembros de su unidad familiar … no supere la cantidad en euros resultante de multiplicar por
   30.930 el número de miembros de dicha unidad familiar»).
7. **`family_unit_members` es una precondición entera ≥ 1, acotada con `Integer.max of (…, 1)`, y es
   la clase `zero_divisor` del ticket.** Aquí el número de miembros no divide: multiplica. El riesgo
   de un cero no es una división por cero sino un umbral de cero euros que negaría el derecho a todo
   el mundo, así que la protección deja el factor en 1 —el umbral de la unidad familiar de un solo
   miembro, el más estricto que la ley admite— en lugar de anularlo. Un valor negativo está fuera de
   contrato por la misma razón y recibe el mismo tratamiento; el módulo no inventa un número de
   miembros (ADR 003 §4.4).
8. **El producto de 30.930 euros por el número de miembros es exacto al céntimo.** 30.930 es un
   número entero de euros, así que 30.930 × n no tiene fracción de céntimo para cualquier entero n y
   el redondeo de `money` no desplaza el umbral: la comparación `money` contra `money` del ADR 003
   §3.b es exacta. La regla de comparar en `decimal` (§3.a) rige para las condiciones con porcentaje,
   y el art. 18.2 no tiene ninguno.
9. **Art. 18.3: el 10 por ciento es un tope de la base de la deducción del art. 9, no de la
   deducción.** El precepto limita «la base de la misma», y el Manual de Renta 2025, Parte 2,
   epígrafe «Por donativos a fundaciones y clubes deportivos», lo aplica al conjunto de las donaciones
   («la base de la deducción por todas las donaciones indicadas no podrá exceder del 10% de la base
   liquidable»). El *scope* publica el tope en `money` —la `catala-metadata` congelada lo pide así—
   para que `Madrid_donations_deduction` aplique el mínimo sobre la suma de donativos a fundaciones y
   a clubes deportivos sin reimplementar el cálculo ni la base liquidable.
10. **Un solo redondeo en el tope del 10 por ciento.** La base liquidable se suma en `money` (suma
    exacta) y el porcentaje se compone en `decimal` con una única conversión a `money` (ADR 003
    §3.c.1 y §3.d.1): 1.234,55 euros de base liquidable dan 123,455, que se convierte una vez en
    123,46 euros —redondeo al céntimo más próximo, mitad al alza, de `src/core/fiscal_types.catala_en.md`
    §4—; truncar daría 123,45. No hay dos productos ni divisiones encadenados sobre `money`.
11. **El tope del art. 18.3 se acota en `$0` con `Money.max of $0, (…)`.** Una base liquidable
    negativa —arts. 48.a y 50.3 LIRPF, que conservan el signo— daría un tope negativo, y una
    deducción en cuota no puede ser una minoración negativa (ADR 003 §4.1, regla de las deducciones).
    El tope de cero no concede nada y es el único valor que el precepto admite para una base que no
    existe. Es la clase `negative_money` del ticket junto con los límites de renta.
12. **Las bases negativas no se recortan y hacen que los límites de renta se cumplan siempre.** El
    ADR 003 §4.1 solo permite acotar donde la ley lo dice, y el art. 18 no lo dice: una base imponible
    o liquidable negativa es un dato con signo (arts. 48.a y 50.3) y toda comparación `<=` contra un
    umbral positivo resulta cierta con ella. El módulo la conserva y no la convierte en cero; solo el
    tope del art. 18.3 se acota, por la razón de la decisión 11. Se prueba con importes negativos
    literales en las dos bases y en la suma familiar.
13. **El *scope* no lleva `label` ni `exception`.** No hay en el art. 18 dos supuestos que puedan
    concurrir sobre una misma definición: los cinco resultados son pruebas independientes de un
    umbral, el párrafo tercero dice «sin perjuicio» —acumula, no exceptúa— y la alternativa de las dos
    modalidades es un dato del contribuyente (`filing_mode`), no una excepción legal. Por eso no hay
    cadena de prelación que declarar y ninguna condición negativa que justificar (AGENTS.md §1.2 y
    ADR 003 §4.3): las excepciones de los límites viven en los módulos de cada deducción, donde ya
    están montadas sobre `label` y `exception`.
14. **El apartado 4 no se modela.** Los certificados de acogimiento, la acreditación de que no se han
    percibido ayudas, el resguardo de la fianza, los justificantes de gastos y de matrícula y la
    constancia del destino del préstamo son atestaciones documentales: no producen ningún importe ni
    ningún umbral, `sources/` no contiene los documentos y el *scope* no los reconstruye. Entran como
    precondiciones del llamador, documentadas aquí (ADR 003 §4.4), y no como entradas inventadas.

## Artículo 18. Límites y requisitos formales aplicables a determinadas deducciones.

1\. Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos 6, 7 y 8 aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 26.414,22 euros en tributación individual o a 37.322,20 euros en tributación conjunta.

Solo tendrán derecho a la aplicación de la deducción establecida en el artículo 4 los contribuyentes cuya base imponible, considerada en los mismos términos anteriores, no sea superior a 30.930 euros en tributación individual o a 37.322,20 euros en tributación conjunta.

Sin perjuicio de los límites generales establecidos en los párrafos anteriores, no se tendrá derecho a la aplicación de las deducciones contenidas en los artículos 4 y 8 cuando la suma de las bases imponibles de todos los miembros de la unidad familiar de la que el contribuyente pueda formar parte sea superior a 61.860 euros. A tales efectos, se computarán las bases imponibles en los mismos términos previstos en el primer párrafo de este apartado.

2\. Solo tendrán derecho a la aplicación de las deducciones establecidas en los artículos 10, 10 bis, 10 ter, 11, 11 bis, 13, y 13 bis aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, junto con la correspondiente al resto de miembros de su unidad familiar, no supere la cantidad en euros resultante de multiplicar por 30.930 el número de miembros de dicha unidad familiar.

3\. A efectos de la aplicación de la deducción contenida en el artículo 9, la base de la misma no podrá exceder del 10 por cien de la base liquidable, entendiendo como tal la suma de la base liquidable general y la del ahorro del contribuyente.

4\. Las deducciones contempladas en esta sección requerirán justificación documental adecuada. Asimismo, y sin perjuicio de lo anterior:

a) Los contribuyentes que deseen gozar de la deducción establecida en el artículo 6 deberán estar en posesión del correspondiente certificado acreditativo de la formalización del acogimiento, expedido por la Consejería competente en la materia.

b) Los contribuyentes que deseen gozar de la deducción establecida en el artículo 7 deberán disponer de un certificado, expedido por la Consejería competente en la materia, por el que se acredite que ni el contribuyente ni la persona acogida han recibido ayudas de la Comunidad de Madrid vinculadas con el acogimiento.

c) Los contribuyentes que pretendan aplicar las deducciones establecidas en los artículos 8, 8 bis y 8 ter deberán estar en posesión del resguardo o, en su caso, de una copia del resguardo del depósito de la fianza en la Agencia de Vivienda Social de la Comunidad de Madrid formalizado por el arrendador, de acuerdo con lo dispuesto en el artículo 36 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos y en el Decreto 181/1996, de 5 de diciembre, por el que se regula el régimen de depósito de fianzas de arrendamientos en la Comunidad de Madrid, o bien, en el caso de la deducción del artículo 8 poseer copia de la denuncia presentada ante dicho organismo por no haberles sido entregado dicho justificante por el arrendador.

d) Los contribuyentes que deseen gozar de la deducción establecida en el artículo 11 deberán estar en posesión de los correspondientes justificantes acreditativos del pago de los conceptos objeto de deducción.

e) Los contribuyentes que pretendan aplicar la deducción establecida en el artículo 12 bis deberán haber hecho constar en el contrato de préstamo o crédito suscrito el destino de los fondos y haber acreditado dicho destino mediante los justificantes oportunos.

f) Los contribuyentes que pretendan aplicar la deducción establecida en el artículo 12 ter deberán estar en posesión de los correspondientes justificantes acreditativos del pago de las matrículas correspondientes a los conceptos objeto de deducción y de la documentación justificativa de la matriculación en el curso completo al que se refieran los estudios cursados y del período que comprende el curso realizado.

### Cómo se leen los cinco resultados

El apartado 1 fija tres límites que recaen sobre conjuntos distintos de deducciones. El párrafo
primero alcanza a las deducciones de los artículos 6, 7 y 8 y se mide solo con la base imponible del
contribuyente —base imponible general más base imponible del ahorro—: 26.414,22 euros en tributación
individual y 37.322,20 en conjunta. El párrafo segundo mide la misma base contra 30.930 euros en
individual o 37.322,20 en conjunta, y solo para la deducción del artículo 4. El párrafo tercero añade
un segundo límite, la suma de las bases imponibles de todos los miembros de la unidad familiar, que no
puede pasar de 61.860 euros, y lo hace únicamente para las deducciones de los artículos 4 y 8: quien
aplique una deducción del artículo 6 o del 7 no tiene que comprobarlo.

El apartado 2 mide la base imponible del contribuyente junto con la del resto de miembros de su unidad
familiar contra 30.930 euros multiplicados por el número de miembros de esa unidad, y alcanza a las
deducciones de los artículos 10, 10 bis, 10 ter, 11, 11 bis, 13 y 13 bis.

El apartado 3 no es un límite de renta sino un tope de base: la base de la deducción del artículo 9 no
puede exceder del 10 por ciento de la base liquidable del contribuyente, general más ahorro.

Las cuatro fronteras de importe se prueban en el céntimo anterior, en el importe exacto y en el
céntimo siguiente —26.414,21, 26.414,22 y 26.414,23; 37.322,19, 37.322,20 y 37.322,21; 30.929,99,
30.930,00 y 30.930,01; 61.859,99, 61.860,00 y 61.860,01—, y el tope del 10 por ciento con una base
liquidable de un céntimo, de un euro con fracción de céntimo que obliga a redondear y de importe
negativo. El umbral del apartado 2 se prueba además con una, dos y tres personas en la unidad
familiar, porque el umbral se mueve con el número de miembros.

```catala
scope MadridDeductionsIncomeLimits:
  # Art. 18.1, párrafo primero: «la base imponible, entendiendo como tal la suma de la base imponible
  # general y la del ahorro, no sea superior a 26.414,22 euros en tributación individual o a
  # 37.322,20 euros en tributación conjunta». «No sea superior a» es `<=` (ADR 003 §1.1) y la
  # comparación se hace en `money` contra el umbral legal (ADR 003 §3.b): la suma de dos `money` es
  # exacta al céntimo.
  definition articles_6_7_8_income_limit_met equals
    (general_tax_base + savings_tax_base) <= (if filing_mode = Individual then $26,414.22 else $37,322.20)

  # Art. 18.1, párrafo segundo: el límite de la deducción del art. 4 es de 30.930 euros en
  # tributación individual y de 37.322,20 en conjunta —el de la conjunta es el mismo del párrafo
  # primero, y el de la individual no es el de 26.414,22—, con la misma desigualdad no estricta
  # (ADR 003 §1.1).
  definition article_4_income_limit_met equals
    (general_tax_base + savings_tax_base) <= (if filing_mode = Individual then $30,930.00 else $37,322.20)

  # Art. 18.1, párrafo tercero: «no se tendrá derecho a la aplicación de las deducciones contenidas en
  # los artículos 4 y 8 cuando la suma de las bases imponibles de todos los miembros de la unidad
  # familiar … sea superior a 61.860 euros». El derecho se conserva hasta los 61.860,00 exactos
  # (ADR 003 §1.1: «superior a» es `>`), y el límite no depende de la modalidad de tributación porque
  # el precepto lo establece «sin perjuicio de los límites generales» de los párrafos anteriores.
  definition family_unit_income_limit_met equals
    family_unit_tax_bases_sum <= $61,860.00

  # Art. 18.2: «… junto con la correspondiente al resto de miembros de su unidad familiar, no supere
  # la cantidad en euros resultante de multiplicar por 30.930 el número de miembros de dicha unidad
  # familiar». La base del contribuyente más la del resto de miembros es la suma de las bases de todos
  # ellos, que entra como `family_unit_tax_bases_sum`, y «no supere» es `<=`. `family_unit_members` es
  # una precondición entera ≥ 1 y se acota con `Integer.max of (…, 1)` para que un valor fuera de
  # contrato deje el umbral en el de una sola persona en lugar de anularlo (clase `zero_divisor`). El
  # producto es exacto al céntimo porque 30.930 es un número entero de euros (ADR 003 §3.b).
  definition articles_10_to_13_bis_income_limit_met equals
    family_unit_tax_bases_sum <= ($30,930.00 * (decimal of (Integer.max of (family_unit_members, 1))))

  # Art. 18.3: «la base de la misma no podrá exceder del 10 por cien de la base liquidable,
  # entendiendo como tal la suma de la base liquidable general y la del ahorro del contribuyente». El
  # porcentaje se compone en `decimal` y la conversión a `money` es única (ADR 003 §3.c.1 y §3.d.1).
  # El tope se acota en `$0` porque una base liquidable negativa (arts. 48.a y 50.3 LIRPF) no deja
  # base que limitar y una deducción en cuota nunca es negativa (ADR 003 §4.1): es la clase
  # `negative_money` del ticket.
  definition donations_base_limit equals
    Money.max of $0, ($1.00 * (decimal of (general_taxable_base + savings_taxable_base) * 10%))
```
