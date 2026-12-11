> Module Madrid_vacant_and_depopulation_housing_deductions

# W2-M-09 — Deducción por el arrendamiento de viviendas vacías y por cambio de residencia a un municipio en riesgo de despoblación (arts. 8 ter y 10 bis)

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`
(`BOCM-m-2010-90068`, commit `3541f55f01fc55603cde3709eb2757139a51af09`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 1/2010, de 21 de octubre, del Consejo de Gobierno, por
el que se aprueba el Texto Refundido de las Disposiciones Legales de la Comunidad de Madrid en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 y se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado.
Los dos artículos se añaden por el art. único.4 y el art. único.6 de la Ley 5/2024, de 20 de
noviembre, con efectos para los períodos impositivos que se inicien a partir del 1 de enero de 2024,
y el fichero fijado no contiene redacción posterior de ninguno de los dos en el cuerpo
(`sources/README.md`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-09`, huella
`26e1ece37bee4ee9734a23153f5dc137dc3f9bf1187362db48a6aa03887446d7`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope MadridVacantHousingLeaseDeduction:
  # Art. 8 ter: 1.000 euros por inmueble, prorrateados en función del
  # porcentaje de participación en la propiedad.
  input leased_dwellings_count content integer
  input property_ownership_share content decimal
  input owned_dwelling_count content integer
  input lease_requirements_met content boolean
  internal deduction_amount content decimal
  output vacant_housing_lease_deduction content money

declaration scope MadridDepopulationResidenceChangeDeduction:
  # Art. 10 bis: 1.000 euros por el cambio de residencia, para menores de
  # treinta y cinco años en municipios de menos de 2.500 habitantes.
  input taxpayer_age content integer
  input municipality_population content integer
  input residence_maintained content boolean
  input articles_10_to_13_bis_income_limit_met content boolean
  output depopulation_residence_change_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El prorrateo del art. 8 ter.3 es un producto por la cuota de propiedad, no una división.**
   `property_ownership_share` es una fracción en `[0, 1]` —`0.25` es el 25 por ciento— que el
   llamador entrega ya dividida, porque el precepto prorratea «en función del porcentaje de
   participación en la propiedad del inmueble» y el porcentaje del que se parte es el de la
   propiedad o del derecho real de usufructo (Manual de ayuda Renta 2025, 10.12.20, «Por el
   arrendamiento de viviendas vacías»). El precepto no contiene ningún divisor, así que el *scope*
   no divide y no hay ningún cociente que blindar.
2. **Un solo redondeo (ADR 003 §3.c.1 y §3.d.1).** La deducción del art. 8 ter es una sola magnitud
   —la cuantía unitaria por el número de inmuebles, prorrateada por la cuota—, y la `catala-metadata`
   congelada la modela con un único `internal deduction_amount content decimal`: los tres factores se
   multiplican en `decimal` y la conversión a `money` se hace una sola vez, con `$1.00 * …`. Con tres
   inmuebles al 33,3333 por ciento la cadena da 999,999 y la deducción es 1.000,00 euros, mientras que
   redondear el importe de cada inmueble por separado daría 999,99: es el mismo céntimo que separa el
   arrastre exacto y el redondeo único del de la AEAT (ADR 003 §3.d). El Manual de la AEAT no publica
   ningún ejemplo numérico de esta deducción, de modo que el criterio aplicable es el del ADR, no una
   cifra oficial.
3. **El tope de cinco inmuebles del art. 8 ter.4.c) sí se calcula aquí:** `owned_dwelling_count <= 5`
   (ADR 003 §1.1: «un máximo de cinco» incluye el cinco exacto y deja fuera el seis). El cómputo de
   ese número no es el que el contribuyente quiera: el Manual de ayuda Renta 2025, 10.12.20, ordena
   computar todos los inmuebles en los que tenga una participación, como propietario o usufructuario,
   con la exclusión de garajes y trasteros y con independencia de que alguno sea su vivienda. Ese
   perímetro es una precondición del llamador (`sources/` no contiene ningún registro de la
   propiedad) y el *scope* solo compara el número ya contado.
4. **El resto de los requisitos del art. 8 ter llega como el booleano `lease_requirements_met`:** la
   condición de vivienda vacía durante al menos un año antes del contrato (art. 8 ter.1, con la
   definición del art. 8 ter.2), la formalización del contrato en el ejercicio (art. 8 ter.1), la
   duración efectiva de tres años con la salvedad de la expectativa de alquiler y los seis meses
   (art. 8 ter.4.a) y la condición del arrendatario distinto del cónyuge o de un pariente hasta el
   tercer grado (art. 8 ter.4.b). La `catala-metadata` congelada no trae ni fechas ni duración, de
   modo que el umbral de los tres años se ejerce por esa entrada: un contrato que no alcanza los tres
   años sin acogerse a la salvedad de la letra a) llega con `lease_requirements_met` en `false`.
5. **El art. 8 ter.5 no es un cálculo.** El incumplimiento sobrevenido de los requisitos obliga a
   regularizar «de acuerdo con lo establecido en la normativa estatal», que es un supuesto de
   ejercicios posteriores y no una condición del importe del ejercicio en que se formaliza el
   contrato; el *scope* no lo modela.
6. **El art. 8 ter.6 no abre ninguna incompatibilidad.** La deducción es compatible con la del
   art. 8 bis, así que no hay dos supuestos que se excluyan y no hay `label`/`exception` que decida
   entre ellos.
7. **La deducción no puede ser negativa (ADR 003 §4.1, regla de las deducciones).** La salida va
   acotada con `Money.max of $0, (…)`: una cuota de propiedad negativa o un número negativo de
   inmuebles no es un supuesto regulado, es un dato fuera de dominio del llamador (ADR 003 §4.4) y no
   puede convertirse en una minoración de la cuota íntegra autonómica. Es el mismo acotado que
   `Madrid_housing_lease_deductions` (W2-M-07) aplica a sus dos deducciones.
8. **Ninguna condición negativa (AGENTS.md §1.2).** Cada *scope* tiene una regla general «sin los
   requisitos del precepto no hay deducción» y una sola excepción que los exige todos juntos, como
   W2-M-07: son acumulativos y no hay dos supuestos legales que puedan concurrir sobre la misma
   salida, así que no hay `Conflict` que silenciar.
9. **`taxpayer_age < 35` y `municipality_population < 2500` (ADR 003 §1.1).** «Menores de treinta y
   cinco años» e «inferior a 2.500 habitantes» son desigualdades estrictas: 35 años cumplidos y
   2.500 habitantes exactos quedan fuera de la deducción del art. 10 bis. El Manual de ayuda Renta
   2025, 10.12.21, usa la misma frontera («que el contribuyente sea menor de 35 años», «población
   inferior a 2.500 habitantes»).
10. **El anclaje temporal de los dos datos del art. 10 bis es del llamador (ADR 003 §1.3 y §2.4).**
    La edad se calcula con `Fiscal_types.CompletedAge` a la fecha de devengo (art. 61.3.ª LIRPF), que
    es la referencia que la ley fija para las circunstancias personales; `municipality_population` es
    la población del INE **a 1 de enero del ejercicio anterior al del devengo**, que es la fecha que
    nombra el precepto. `sources/` no contiene ningún padrón, así que el dato entra ya resuelto y el
    *scope* no reconstruye la fecha ni la busca.
11. **`residence_maintained` es el requisito de permanencia del art. 10 bis.1** —el período del
    traslado y los tres siguientes— y se exige en los dos períodos en que la deducción se practica.
    Es prospectivo y no se puede deducir de los datos del ejercicio, así que lo responde el llamador;
    el Manual de ayuda Renta 2025, 10.12.21, añade que el requisito temporal se entiende cumplido si
    fallece el contribuyente antes de completar el plazo, criterio administrativo que el llamador
    incorpora al booleano. La ley practica la deducción «tanto en el período impositivo en el que se
    produzca el cambio de residencia como en el siguiente»: el *scope* devuelve el importe cada vez
    que se le invoca con los requisitos cumplidos y es el llamador el que decide en qué dos períodos
    lo hace.
12. **El límite de base imponible del art. 18.2 llega resuelto y solo para el art. 10 bis.** El
    apartado 2 enumera la deducción del art. 10 bis y no la del art. 8 ter, de modo que la de
    viviendas vacías no recibe ningún booleano de límite —igual que el art. 8 bis de W2-M-07— y la de
    despoblación consume `articles_10_to_13_bis_income_limit_met` de
    `Madrid_deduction_limits.MadridDeductionsIncomeLimits` (ticket W2-M-17), que es el que multiplica
    30.930 euros por el número de miembros de la unidad familiar.
13. **El resguardo de la fianza del art. 18.4.c) —que alcanza al art. 8 ter— no es una condición de
    cálculo.** Es un requisito de justificación documental: no modula el importe y `sources/` no
    contiene el dato, así que queda en el expediente del contribuyente.

## Artículo 8 ter. Deducción por el arrendamiento de viviendas vacías.

1\. Los contribuyentes propietarios o usufructuarios de viviendas vacías, durante al menos un año anterior a la celebración de un contrato de arrendamiento de vivienda sujeto a la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, podrán deducir en la cuota íntegra autonómica 1.000 euros por cada uno de los bienes inmuebles destinados al arrendamiento de una vivienda, en el ejercicio en que se formalice el correspondiente contrato de arrendamiento.

2\. A estos efectos, se entenderá que una vivienda se encuentra vacía cuando no esté habitada, arrendada, en uso ni afecta a actividades económicas.

3\. El importe de la deducción se prorrateará en función del porcentaje de participación en la propiedad del inmueble.

4\. Para aplicar esta deducción deberán cumplirse los siguientes requisitos:

a) El contrato de arrendamiento deberá tener una duración efectiva de al menos tres años. No obstante, no se perderá el derecho a la deducción en caso de que el contrato de arrendamiento tenga una duración inferior a tres años cuando dicho inmueble pase a estar en situación de expectativa de alquiler y vuelva a ser objeto de un nuevo contrato de arrendamiento de vivienda dentro del plazo de seis meses desde la finalización del anterior contrato, siempre que la suma de los períodos de duración de los contratos de arrendamiento sea de, al menos, tres años.

b) El arrendatario de la vivienda no podrá ser el cónyuge ni un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente.

c) Sólo podrán aplicar esta deducción los contribuyentes titulares de un máximo de cinco inmuebles destinados a vivienda (excluidos garajes y trasteros).

5\. El incumplimiento de cualquiera de los requisitos exigidos originará la pérdida del derecho a la deducción, procediéndose a la regularización de acuerdo con lo establecido en la normativa estatal del Impuesto sobre la Renta de las Personas Físicas.

6\. Esta deducción es compatible con la regulada en el artículo 8 bis.

El apartado 1 concede 1.000 euros por cada inmueble destinado al arrendamiento de una vivienda que
haya estado vacía durante al menos el año anterior al contrato, en el ejercicio en que este se
formaliza; el apartado 3 ordena prorratear ese importe por la cuota de propiedad del inmueble, que
entra como fracción de la unidad (decisión 1). El apartado 4 enumera los requisitos: la duración
efectiva de tres años con su salvedad y la condición del arrendatario llegan resueltos en
`lease_requirements_met` (decisión 4), y el máximo de cinco inmuebles se compara aquí con
`owned_dwelling_count` (decisión 3). El perímetro de la vivienda vacía y la calificación del contrato
como arrendamiento de vivienda sujeto a la Ley 29/1994 no se reconstruyen: `sources/` no contiene el
registro de la propiedad ni el contrato, y el *scope* recibe el número de inmuebles y los requisitos
ya calificados.

```catala
scope MadridVacantHousingLeaseDeduction:
  # Art. 8 ter.1 y 8 ter.3: «1.000 euros por cada uno de los bienes inmuebles destinados al
  # arrendamiento de una vivienda» y «El importe de la deducción se prorrateará en función del
  # porcentaje de participación en la propiedad del inmueble». La cuantía unitaria, el número de
  # inmuebles y la cuota de propiedad se multiplican en `decimal` y la salida se convierte a `money`
  # una sola vez (ADR 003 §3.c.1 y §3.d.1): el prorrateo no es un cociente y no hay divisor.
  # La cuota de propiedad es un porcentaje: se acota en `[0, 1]` para que un dato fuera de dominio
  # no eleve la deducción por encima de su importe por inmueble (ADR 003 §4.4).
  definition deduction_amount equals
    1000.0 * decimal of leased_dwellings_count
    * (Decimal.min of 1.0, (Decimal.max of property_ownership_share, 0.0))

  # Regla general del art. 8 ter: sin los requisitos del precepto no hay deducción.
  label no_right_to_vacant_housing_lease_deduction_art_8_ter
  definition vacant_housing_lease_deduction equals $0

  # Art. 8 ter.4: «Para aplicar esta deducción deberán cumplirse los siguientes requisitos». La letra
  # c) se compara aquí —«un máximo de cinco inmuebles destinados a vivienda (excluidos garajes y
  # trasteros)», con el cómputo de participaciones que precisa el Manual de ayuda Renta 2025, 10.12.20,
  # ya hecho por el llamador— y las letras a) y b), con la condición de vivienda vacía de los
  # apartados 1 y 2, llegan resueltas en `lease_requirements_met`. No hay condición negativa: los
  # requisitos son acumulativos y la excepción es el supuesto con derecho (AGENTS.md §1.2).
  # Una deducción en cuota no puede ser negativa (ADR 003 §4.1); el acotado en `$0` solo actúa sobre
  # un dato fuera de dominio del llamador, que el *scope* no convierte en minoración (ADR 003 §4.4).
  label vacant_housing_lease_deduction_art_8_ter
  exception no_right_to_vacant_housing_lease_deduction_art_8_ter
  definition vacant_housing_lease_deduction
  under condition
    lease_requirements_met
    and owned_dwelling_count <= 5
  consequence equals
    Money.max of $0, ($1.00 * deduction_amount)
```

## Artículo 10 bis. Deducción por cambio de residencia a un municipio en riesgo de despoblación.

1\. Los contribuyentes menores de treinta y cinco años que trasladen su residencia habitual a un municipio de la Comunidad de Madrid que tenga una población inferior a 2.500 habitantes a fecha 1 de enero del ejercicio anterior al del devengo de la deducción, de acuerdo con los datos publicados por el INE, mediante la adquisición onerosa de su vivienda habitual o mediante un contrato de arrendamiento de vivienda sujeto a la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, siempre que el arrendador no sea cónyuge o un pariente, por consanguinidad o por afinidad, hasta el tercer grado inclusive, del contribuyente, se podrán practicar una deducción en la cuota íntegra autonómica por importe de 1.000 euros, tanto en el período impositivo en el que se produzca el cambio de residencia como en el siguiente, siempre y cuando el contribuyente mantenga su residencia en dicho municipio durante el período impositivo en el que se produce el traslado de residencia y en los tres períodos impositivos siguientes.

2\. El incumplimiento de cualquiera de los requisitos exigidos originará la pérdida del derecho a la deducción, procediéndose a la regularización de acuerdo con lo establecido en la normativa estatal del Impuesto sobre la Renta de las Personas Físicas.

3\. Esta deducción es compatible con la deducción regulada en el artículo 10 ter.

El apartado 1 concede 1.000 euros por el traslado de la residencia habitual a un municipio de la
Comunidad de Madrid de menos de 2.500 habitantes —a 1 de enero del ejercicio anterior al del devengo,
con los datos del INE—, para contribuyentes menores de treinta y cinco años, en el período del
traslado y en el siguiente, siempre que mantenga la residencia en el municipio el período del traslado
y los tres siguientes. El importe es fijo, así que el *scope* solo decide si hay derecho: la edad y la
población se comparan con las fronteras estrictas del ADR 003 §1.1 (decisión 9), el mantenimiento de
la residencia y el límite del art. 18.2 llegan resueltos del llamador y de W2-M-17 (decisiones 11 y
12). La forma de adquisición —compra onerosa o arrendamiento con arrendador no pariente hasta el
tercer grado— y los datos del padrón no están en `sources/` y no se reconstruyen.

```catala
scope MadridDepopulationResidenceChangeDeduction:
  # Regla general del art. 10 bis: sin los requisitos del precepto no hay deducción.
  label no_right_to_depopulation_residence_change_deduction_art_10_bis
  definition depopulation_residence_change_deduction equals $0

  # Art. 10 bis.1: «Los contribuyentes menores de treinta y cinco años que trasladen su residencia
  # habitual a un municipio ... que tenga una población inferior a 2.500 habitantes a fecha 1 de enero
  # del ejercicio anterior al del devengo de la deducción ... se podrán practicar una deducción en la
  # cuota íntegra autonómica por importe de 1.000 euros». «Menores de» e «inferior a» son estrictos
  # (ADR 003 §1.1): 35 años cumplidos y 2.500 habitantes exactos no dan derecho. El mantenimiento de
  # la residencia (el período del traslado y los tres siguientes) y el límite de base imponible del
  # art. 18.2 llegan resueltos del llamador y de W2-M-17. Sin condición negativa: los requisitos son
  # acumulativos y la excepción es el supuesto con derecho (AGENTS.md §1.2).
  label depopulation_residence_change_deduction_art_10_bis
  exception no_right_to_depopulation_residence_change_deduction_art_10_bis
  definition depopulation_residence_change_deduction
  under condition
    taxpayer_age < 35
    and municipality_population < 2500
    and residence_maintained
    and articles_10_to_13_bis_income_limit_met
  consequence equals $1,000.00
```

