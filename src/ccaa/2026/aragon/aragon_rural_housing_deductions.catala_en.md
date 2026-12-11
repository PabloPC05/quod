> Module Aragon_rural_housing_deductions
> Using Fiscal_types

# W2-AR-06 — Deducciones por vivienda habitual de víctimas del terrorismo y en núcleos rurales o análogos

Las dos deducciones de la cuota íntegra autonómica aragonesa que recaen sobre la vivienda habitual: la
del art. 110-7, por las cantidades satisfechas por la adquisición de una vivienda nueva protegida que
sea primera residencia habitual de las víctimas del terrorismo y de sus derechohabientes, y la del
art. 110-10, por las cantidades satisfechas por la adquisición o rehabilitación de la vivienda habitual
en núcleos rurales o análogos de los contribuyentes menores de 36 años.

Texto literal copiado sin modificar de `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (norma
`CCAA_ARAGON` del `sources/MANIFEST.json`, commit `b1bac943f0e5c237717b8bf1bf0cedca6b958352`,
SHA-256 `9b58257aa8c16997d73fd3d9b6c0e0c52389879af2233727945a702e3e80e5a0`, líneas 274 a 289 y 334
a 361) y, para el art. 68.1 de la Ley 35/2006 en la redacción vigente a 31 de diciembre de 2012 a la
que remiten los apartados 2 de los dos artículos, de
`sources/aux/2012/BOE-A-2006-20764.pre2013-898f5be7b355.md` (entrada `LIRPF_35_2006_PRE2013` del
`MANIFEST`, líneas 1856 a 1860). El bloque del art. 160-2 —puntos 5 y 9— se transcribe del mismo
fichero de la norma aragonesa, líneas 1855 a 1857 y 1873.

Los tres artículos llevan notas `<small>` de consolidación —las cuatro del art. 110-7 (leyes 2/2014,
10/2012 y 12/2010), las cuatro del art. 110-10 (leyes 14/2014, 2/2014, 10/2012 y 3/2012), la del
art. 68.1 de la LIRPF de 2012 y las tres del art. 160-2 (Ley 13/2023 y Ley 10/2015 con su nota
«Téngase en cuenta»)—, que se excluyen como notas conforme a `sources/README.md`: el cuerpo transcrito
es el vigente en 2026. El fichero fijado no contiene ninguna redacción con efectos 1 de enero de 2027
(`AGENTS.md` §5.10).

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/aragon.json`, ticket `W2-AR-06`,
huella `98e2b1365179646d384030b5f407920a84229f99b10be936bf5770f3c9938e58`) se reproduce completa y sin
cambios; no se modifica sin pasar por el Planner (`AGENTS.md` §5.1 y §5.8).

Decisiones de modelado que la letra de los tres artículos no cierra y que se aplican aquí:

1. **La base máxima de 9.040 euros es una cota de la base, no de la deducción (art. 110-7.2 y
   art. 110-10.2).** Los dos apartados invocan «la base máxima de la deducción y su límite máximo» y
   «la base de deducción y su límite máximo» de la normativa estatal a 31 de diciembre de 2012, y el
   art. 68.1 LIRPF de esa redacción solo fija la base máxima de 9.040 euros anuales, sin un tope en
   euros distinto de ella. La salida es, por tanto, el porcentaje del artículo aplicado sobre las
   cantidades satisfechas acotadas en 9.040 euros —271,20 euros como máximo en el art. 110-7 y 452,00
   o 678,00 en el art. 110-10—, y la spec congelada nombra el campo `maximum_deduction_base`, no
   `maximum_deduction`. Es la misma lectura que el ADR 004 §4 y la duda D-4 fijaron para el art. 9.3
   de la Ley 5/2021 andaluza.
2. **Los requisitos de cada deducción son acumulativos dentro de su scope y no hay derechos
   alternativos entre ellos.** El art. 110-7 no lleva letras: su apartado 1 exige la condición de
   víctima del terrorismo o de derechohabiente, la protección pública de la vivienda y su destino a
   primera residencia habitual; el art. 110-10 los acumula en las letras a) a d). Cada scope tiene por
   eso una sola condición positiva completa, sin hermanas que puedan concurrir a la vez.
3. **«Menos de 36 años» es `completed_age < 36` (ADR 002 y ADR 003 §1.1 y §1.3).** La edad se computa
   en años cumplidos a la fecha de devengo del Impuesto con `Fiscal_types.CompletedAge` (art. 61.3.ª
   LIRPF y ADR 001): el aniversario se recorta al último día del mes cuando el día de nacimiento no
   existe en el año de referencia, de modo que quien nace el 29 de febrero cumple el 28 de febrero en
   los años no bisiestos. 36 años exactos quedan fuera del art. 110-10.
4. **El límite del art. 110-10.1.d) es `<=` y se compara después de restar los dos mínimos.** «No sea
   superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual» es la fila
   «no supere U» de la tabla del ADR 003 §1.1. La magnitud que se compara es la suma de las bases
   imponibles general y del ahorro menos el mínimo por contribuyente y el mínimo por descendientes: el
   `scope` recibe los cuatro importes ya calculados (W1-13 y W1-11) y hace la resta, porque el texto
   nombra esa resta y no la suma a secas. Una base imponible general negativa es un supuesto legal
   (arts. 48.a y 50.3 LIRPF) y se conserva con su signo (ADR 003 §4.1): el límite se cumple igual y no
   se recorta.
5. **El régimen de fiscalidad diferenciada solo cambia el porcentaje del art. 110-10, y el
   art. 160-2.5 solo se refiere a esa deducción.** El punto 5 del art. 160-2 nombra expresamente el
   art. 110-10 y no el art. 110-7, así que el 7,5 por 100 se aplica únicamente a la deducción por
   núcleos rurales y la del art. 110-7 se queda en el «tres por ciento» de su apartado 1. El régimen
   entra como hecho acreditado del llamador (art. 160-1 y ADR 003 §4.2).
6. **Un solo redondeo en cada deducción (AGENTS.md §5.4 y ADR 003 §3.c.1 y §3.d.1).** El porcentaje se
   compone en `decimal` sobre la base ya acotada en su máximo legal y la conversión a `money` se hace
   una sola vez con `$1.00 * (…)`. El importe se acota después en `$0`, porque toda deducción en cuota
   es una minoración y no puede ser negativa (ADR 003 §4.1, regla de las deducciones), y en nada más.
7. **La comprobación de la situación patrimonial (apartados 3 de los dos artículos) no genera
   importe.** El requisito del régimen de 2012 se aplica como hecho ya acreditado por el
   contribuyente; la spec congelada no le da entrada y el *scope* no lo reconstruye (ADR 003 §4.2).
8. **Son hechos del llamador los conceptos que la norma remite a otra sede.** La calificación de
   vivienda protegida, la condición de víctima del terrorismo o de derechohabiente y el orden de
   prelación entre ellos (art. 110-7.1), la residencia habitual en Aragón, la condición de primera
   vivienda, la ubicación en un municipio de menos de 3.000 habitantes o en una entidad local menor o
   entidad singular de población (art. 110-10.1.a, b y c) y la fecha de la adquisición o rehabilitación
   a partir de 1 de enero de 2012 (art. 110-10.4) entran como entradas ya depuradas: la relación de
   municipios y entidades la publica la AEAT y no está en `sources/` (ADR 003 §4.2 y §4.4). El *scope*
   recibe únicamente las cantidades que dan derecho a la deducción.
9. **En tributación conjunta, la edad se refiere a quien cumple el requisito.** El art. 110-10.1.a)
   pide que «a la fecha de devengo del impuesto tenga menos de 36 años» sin regla de atribución
   expresa para la unidad familiar; el contrato recibe una única fecha de nacimiento, la de quien
   cumple el requisito, y el *scope* no reconstruye la composición de la unidad ni prorratea la
   deducción (ADR 003 §4.4).
10. **Ninguna condición negativa (AGENTS.md §1.2).** La regla general de los dos *scope* es «sin los
    requisitos del precepto no hay deducción» y el derecho entra como `exception` con la condición
    positiva completa; no hay dos supuestos que puedan concurrir sobre la misma salida, así que no
    hace falta ningún `not` para esquivar un `Conflict`.

## La `catala-metadata` congelada por el Planner

Es la de `docs/wave2_backlog/aragon.json`, ticket `W2-AR-06`, huella
`98e2b1365179646d384030b5f407920a84229f99b10be936bf5770f3c9938e58`, reproducida aquí completa y sin
cambios.

```catala-metadata
declaration scope AragonTerrorismVictimHousingDeduction:
  # Art. 110-7.1: 3 % de las cantidades satisfechas por la adquisición de una vivienda nueva
  # situada en Aragón, acogida a protección pública y destinada a primera residencia habitual.
  input eligible_housing_purchase_amount content money
  # Art. 110-7.1: condición de víctima del terrorismo o, en su defecto y por ese orden, cónyuge,
  # pareja de hecho o hijos convivientes, y destino a primera residencia habitual.
  input victim_or_preferential_claimant content boolean
  input protected_new_housing_for_primary_residence content boolean
  # Art. 110-7.2: la «base de deducción y su límite máximo» son los del art. 68.1 LIRPF vigente
  # a 31 de diciembre de 2012: base máxima de 9.040 euros anuales.
  internal coefficient content decimal
  internal maximum_deduction_base content money
  internal eligible_base content money
  output terrorism_victim_housing_deduction content money

declaration scope AragonRuralHousingDeduction:
  # Art. 110-10.1: 5 % de las cantidades satisfechas por la adquisición o rehabilitación de la
  # vivienda habitual en núcleos rurales o análogos.
  input eligible_housing_amount content money
  # Art. 110-10.1.a): residencia habitual en Aragón y menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 110-10.1.b) y c): primera vivienda y vivienda situada en el municipio, entidad local
  # menor o entidad singular de población que cumple el requisito.
  input first_home content boolean
  input located_in_rural_nucleus content boolean
  # Art. 110-10.1.d): suma de las bases imponibles general y del ahorro menos el mínimo por
  # contribuyente y el mínimo por descendientes.
  input general_tax_base content money
  input savings_tax_base content money
  input taxpayer_personal_allowance content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 160-2.5: el porcentaje pasa al 7,5 por 100 con el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  internal coefficient content decimal
  internal maximum_deduction_base content money
  internal eligible_base content money
  output rural_housing_deduction content money
```

## Artículo 110-7. Deducción de la cuota íntegra autonómica del impuesto por adquisición de vivienda habitual por víctimas del terrorismo.

1\. Los contribuyentes que tengan la condición de víctimas del terrorismo o, en su defecto y por este orden, su cónyuge o pareja de hecho o los hijos que vinieran conviviendo con los mismos podrán deducirse el tres por ciento de las cantidades satisfechas durante el período impositivo por la adquisición de una vivienda nueva situada en el territorio de la Comunidad Autónoma de Aragón, siempre que esté acogida a alguna modalidad de protección pública de la vivienda y que constituya o vaya a constituir la primera residencia habitual del contribuyente.

2\. Los conceptos de adquisición, vivienda habitual, base máxima de la deducción y su límite máximo serán los fijados por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

3\. Será también aplicable, conforme a la normativa estatal vigente a 31 de diciembre de 2012, el requisito de la comprobación de la situación patrimonial del contribuyente.

### Artículo 68. Deducciones (Ley 35/2006, redacción vigente a 31 de diciembre de 2012).

1\. Deducción por inversión en vivienda habitual.

1.º Los contribuyentes podrán deducirse el 7,5 por ciento de las cantidades satisfechas en el período de que se trate por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir la residencia habitual del contribuyente. A estos efectos, la rehabilitación deberá cumplir las condiciones que se establezcan reglamentariamente.

La base máxima de esta deducción será de 9.040 euros anuales y estará constituida por las cantidades satisfechas para la adquisición o rehabilitación de la vivienda, incluidos los gastos originados que hayan corrido a cargo del adquirente y, en el caso de financiación ajena, la amortización, los intereses, el coste de los instrumentos de cobertura del riesgo de tipo de interés variable de los préstamos hipotecarios regulados en el artículo decimonoveno de la Ley 36/2003, de 11 de noviembre, de medidas de reforma económica, y demás gastos derivados de la misma. En caso de aplicación de los citados instrumentos de cobertura, los intereses satisfechos por el contribuyente se minorarán en las cantidades obtenidas por la aplicación del citado instrumento.

El apartado 1 fija el «tres por ciento» y los tres requisitos acumulativos —condición de víctima o de
derechohabiente con su orden de prelación, protección pública de la vivienda nueva y destino a primera
residencia habitual—; el apartado 2 desplaza al art. 68.1 de la LIRPF de 2012 la base máxima y su
límite máximo, que es la única cota en euros que esa redacción fija; y el apartado 3 añade la
comprobación patrimonial como hecho acreditado (decisiones 1, 2 y 7).

```catala
scope AragonTerrorismVictimHousingDeduction:
  # Art. 110-7.2, por remisión al art. 68.1 LIRPF de 2012: «La base máxima de esta deducción será de
  # 9.040 euros anuales». Es una cota de la base, no del importe deducible (decisión 1).
  definition maximum_deduction_base equals $9,040.00

  # Art. 110-7.1 y 110-7.2: las cantidades satisfechas acotadas en la base máxima de 2012. Una
  # cantidad satisfecha negativa es un dato fuera de dominio del llamador y la base se acota en `$0`
  # porque la deducción en cuota nunca es negativa (ADR 003 §4.1, regla de las deducciones).
  definition eligible_base equals
    Money.max of $0, (Money.min of eligible_housing_purchase_amount, maximum_deduction_base)

  # Art. 110-7.1: «podrán deducirse el tres por ciento».
  definition coefficient equals 3%

  # Art. 110-7.1: sin la condición de víctima del terrorismo o de derechohabiente, o sin vivienda
  # nueva protegida destinada a primera residencia habitual, no hay deducción.
  label no_right_to_terrorism_victim_housing_deduction_art_110_7
  definition terrorism_victim_housing_deduction equals $0

  # Art. 110-7.1 y 110-7.2: los tres requisitos del apartado 1 son acumulativos y la cadena se compone
  # en `decimal` sobre la base ya acotada, con una sola conversión a `money`; el importe se acota en
  # `$0` (ADR 003 §3.c.1, §3.d.1 y §4.1).
  label terrorism_victim_housing_deduction_art_110_7
  exception no_right_to_terrorism_victim_housing_deduction_art_110_7
  definition terrorism_victim_housing_deduction
  under condition victim_or_preferential_claimant and protected_new_housing_for_primary_residence
  consequence equals
    Money.max of $0, ($1.00 * (coefficient * decimal of eligible_base))
```

## Artículo 110-10. Deducción de la cuota íntegra autonómica por adquisición o rehabilitación de vivienda habitual en núcleos rurales o análogos.

1\. Los contribuyentes podrán deducirse el 5 por 100 de las cantidades satisfechas en el período de que se trate por la adquisición o rehabilitación de la vivienda que constituya o vaya a constituir la vivienda habitual del contribuyente, siempre que cumplan los siguientes requisitos:

a) Que el contribuyente tenga su residencia habitual en la Comunidad Autónoma de Aragón y que a la fecha de devengo del impuesto tenga menos de 36 años.

b) Que se trate de su primera vivienda.

c) Que la vivienda esté situada en un municipio aragonés con una población de derecho inferior a 3.000 habitantes o, alternativamente, en una entidad local menor o en una entidad singular de población, que se encuentren separadas o diferenciadas de la capitalidad del municipio al que pertenecen.

A estos efectos, la consideración de entidades locales menores o de entidades singulares de población, será la que figura en la normativa sobre Administración Local de la Comunidad Autónoma de Aragón.

d) Que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro, menos el mínimo por contribuyente y el mínimo por descendientes, no sea superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual.

2\. Los conceptos de adquisición, rehabilitación, vivienda habitual, base de deducción y su límite máximo, serán los fijados por la normativa estatal vigente a 31 de diciembre de 2012 para la deducción por inversión en vivienda habitual.

3\. Será también aplicable conforme a la normativa estatal vigente a 31 de diciembre de 2012 el requisito de la comprobación de la situación patrimonial del contribuyente.

4\. Esta deducción será aplicable a las adquisiciones o rehabilitaciones de viviendas en núcleos rurales o análogos efectuadas a partir de 1 de enero de 2012.

### Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas (punto 5).

5\. Deducción de la cuota íntegra autonómica del impuesto por adquisición o rehabilitación de vivienda habitual en núcleos rurales o análogos.

La deducción prevista en el artículo 110-10 de este texto refundido será del 7,5 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

El apartado 1 fija el «5 por 100», la base de las cantidades satisfechas por adquisición o
rehabilitación y las cuatro letras acumulativas; el apartado 2 traslada al art. 68.1 de la LIRPF de
2012 la base y su límite máximo; el apartado 3 añade la comprobación patrimonial; el apartado 4 acota
las adquisiciones alcanzadas por la fecha. El punto 5 del art. 160-2 eleva el porcentaje al 7,5 por 100
con el régimen de fiscalidad diferenciada, y solo para esta deducción (decisiones 1 a 8).

```catala
scope AragonRuralHousingDeduction:
  # Art. 110-10.1.a) y art. 61.3.ª LIRPF: edad cumplida a la fecha de devengo del Impuesto con
  # `Fiscal_types.CompletedAge` (ADR 001 y ADR 003 §1.3). El aniversario se recorta al último día del
  # mes cuando el día de nacimiento no existe en el año de la fecha de referencia.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 110-10.1.a): «tenga menos de 36 años» es `completed_age < 36` (ADR 002 y ADR 003 §1.1): 36
  # años exactos quedan fuera.
  # Art. 110-10.1.d): «la cantidad resultante de la suma de la base imponible general y la base
  # imponible del ahorro, menos el mínimo por contribuyente y el mínimo por descendientes, no sea
  # superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual»; «no sea
  # superior» es `<=` (ADR 003 §1.1) y una base general negativa se conserva con su signo (ADR 003
  # §4.1): el límite se cumple igual y no se recorta.
  definition income_limit_met equals
    if filing_mode = Joint
    then
      (general_tax_base + savings_tax_base - taxpayer_personal_allowance - descendants_allowance)
      <= $35,000.00
    else
      (general_tax_base + savings_tax_base - taxpayer_personal_allowance - descendants_allowance)
      <= $21,000.00

  # Art. 110-10.1: «el 5 por 100» y, con el régimen de fiscalidad diferenciada del art. 160-2.5,
  # «el 7,5 por 100» (decisión 5).
  definition coefficient equals
    if differentiated_taxation_regime then 7.5% else 5%

  # Art. 110-10.2, por remisión al art. 68.1 LIRPF de 2012: «La base máxima de esta deducción será de
  # 9.040 euros anuales», cota de la base y no del importe deducible (decisión 1).
  definition maximum_deduction_base equals $9,040.00

  # Art. 110-10.1 y 110-10.2: las cantidades satisfechas acotadas en la base máxima de 2012, con suelo
  # en `$0` porque una cantidad satisfecha negativa es un dato fuera de dominio del llamador y la
  # deducción en cuota nunca es negativa (ADR 003 §4.1, regla de las deducciones).
  definition eligible_base equals
    Money.max of $0, (Money.min of eligible_housing_amount, maximum_deduction_base)

  # Art. 110-10.1: sin residencia habitual en Aragón con menos de 36 años, sin primera vivienda, sin
  # vivienda en núcleo rural o análogo o con la resta del apartado 1.d) por encima de su límite, no hay
  # deducción.
  label no_right_to_rural_housing_deduction_art_110_10
  definition rural_housing_deduction equals $0

  # Art. 110-10.1 y art. 160-2.5: los cuatro requisitos del apartado 1 son acumulativos y la cadena se
  # compone en `decimal` sobre la base ya acotada, con una sola conversión a `money`; el importe se
  # acota en `$0` (ADR 003 §3.c.1, §3.d.1 y §4.1).
  label rural_housing_deduction_art_110_10
  exception no_right_to_rural_housing_deduction_art_110_10
  definition rural_housing_deduction
  under condition
    taxpayer_age < 36
    and first_home
    and located_in_rural_nucleus
    and income_limit_met
  consequence equals
    Money.max of $0, ($1.00 * (coefficient * decimal of eligible_base))
```
