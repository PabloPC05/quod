> Module Andalucia_disability_deductions
> Using Fiscal_types

# Ley 5/2021, de 20 de octubre (Andalucía) — Artículos 3, 16 y 17: deducciones por discapacidad del
# contribuyente y de su cónyuge o pareja de hecho

Texto literal copiado sin modificar de `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md`
(`BOE-A-2021-17915`, commit `feeb17585f1e3df312b83aae43ad8f81ce6f41f2`, fijado en
`sources/MANIFEST.json`): Ley 5/2021, de 20 de octubre, de Tributos Cedidos de la Comunidad Autónoma
de Andalucía. Se copia la redacción vigente en 2026 y se omiten las notas `<small>` de consolidación,
que no forman parte del texto articulado; `sources/README.md` confirma que el fichero está consolidado
a 2026-01-01 y que la norma no contiene redacción con efectos 1 de enero de 2027. El art. 3 entra en
el módulo porque es el que fija el concepto de persona con discapacidad al que remiten los arts. 16 y
17, y no se transcribe ningún otro precepto de la ley.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/andalucia.json`, ticket `W2-AN-07`, huella
`9f7f846b5b7a59ae8bb581b27a7c7488de5bbad1c8aaf12624431f883915b268`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AndaluciaTaxpayerDisabilityDeduction:
  # Arts. 3 y 16.1: 150 euros para los contribuyentes que tengan la consideración de
  # personas con discapacidad (grado igual o superior al 33 por ciento).
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 16.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  output taxpayer_disability_deduction content money

declaration scope AndaluciaSpouseDisabilityDeduction:
  # Art. 17.1: 100 euros cuando el cónyuge o la pareja inscrita en el Registro de Parejas
  # de Hecho de Andalucía o en registro análogo no sea declarante por tributación
  # individual y tenga un grado de discapacidad igual o superior al 65 por ciento.
  input spouse_or_partner_disability_level content Fiscal_types.DisabilityLevel
  input spouse_or_partner_files_individual_return content boolean
  # Art. 17.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal spouse_requirement_met content boolean
  internal income_limit_met content boolean
  output spouse_disability_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El grado de discapacidad llega como la enumeración de la Oleada 0, no como un porcentaje.** El
   art. 3.1 exige un grado «igual o superior al 33 por ciento» y el art. 17.1 uno «igual o superior al
   65%», y `Fiscal_types.DisabilityLevel` es exactamente esa escala con sus dos cortes
   (`Between33And65` y `AtLeast65`). Por eso el art. 16 se conforma con que el nivel no sea `None` y el
   art. 17 exige `AtLeast65`; el módulo no convierte porcentajes ni recalcula el baremo del art. 367
   del texto refundido de la Ley General de la Seguridad Social al que remite el art. 3.1, que no está
   en `sources/MANIFEST.json`. El reconocimiento del grado lo aporta el llamador ya resuelto (ADR 003
   §4.2).

2. **El art. 3.2 no añade un requisito autónomo.** Su primer inciso acredita el grado del 33 por ciento
   «en particular» para los pensionistas de incapacidad permanente total, absoluta o gran invalidez y
   para los pensionistas de clases pasivas, que es una presunción de acreditación del mismo umbral del
   art. 3.1: quien la invoca entra por `Between33And65` o `AtLeast65` y quien no la invoca pero tiene
   el grado reconocido entra igual. No se modela como entrada propia para no duplicar la escala.

3. **«No sea superior» es `<=` (ADR 003 §1.1).** Los arts. 16.2 y 17.2 miden el derecho sobre la suma
   de las bases imponibles general y del ahorro, y el umbral es de 25.000 euros en tributación
   individual y de 30.000 en conjunta: 25.000,00 y 30.000,00 euros exactos dan la deducción y 25.000,01
   y 30.000,01 no. Son dos umbrales distintos por modalidad y no un único tope, así que se leen de
   `filing_mode` y no se extrapola el par de otra comunidad.

4. **El art. 17.1 exige además un hecho que el módulo no puede deducir: que el cónyuge o la pareja no
   sea declarante por tributación individual en el ejercicio.** Llega en
   `spouse_or_partner_files_individual_return` y la casuística que hay detrás —unidad familiar,
   tributación individual o conjunta de la pareja, arts. 82 y siguientes LIRPF— no está en `sources/`;
   el módulo no la reconstruye. La interna `spouse_requirement_met` nombra el requisito en positivo y
   es donde se resuelve la negación del texto, no la condición de la excepción (`AGENTS.md` §1.2).

5. **Sin derecho, importe cero, y la concesión como excepción positiva.** Las dos deducciones se
   modelan como las del resto de la comunidad: una regla base de importe cero —el supuesto en que no
   concurren los requisitos— y la concesión como excepción de la anterior bajo una condición positiva.
   Así ninguna deducción en cuota puede resultar negativa (ADR 003 §4.1) y no hay ningún `not cond_B`
   silenciando un `Conflict` (`AGENTS.md` §1.2).

6. **Las cuantías de 150 y 100 euros son importes legales en `money` que no se componen con nada.** No
   se multiplican por un número de ejercicios, hijos ni miembros, ni se dividen entre contribuyentes:
   los arts. 16 y 17 no prorratean, de modo que no hay cadena que redondear (ADR 003 §3.d) y la única
   operación es el suelo `$0`. El backlog no declara `zero_divisor_fields` para este ticket por la
   misma razón: no hay divisor que proteger.

7. **La incompatibilidad del art. 17.3 se declara fuera del módulo.** «No tendrán derecho a aplicar
   esta deducción los contribuyentes con cónyuges o parejas de hecho con discapacidad que hayan
   aplicado la deducción prevista en el artículo anterior»: cada *scope* calcula la suya y el llamador
   entrega `$0` en la que no aplique, con la elección del contribuyente (ADR 004 §2, `incompatibilities`
   del backlog). Los dos *scope* no se excluyen entre sí dentro del módulo.

## Artículo 3. Consideración de persona con discapacidad.

###### Artículo 3. Consideración de persona con discapacidad.

A los efectos de esta Ley, la consideración de persona con discapacidad es la fijada por la normativa estatal del impuesto sobre la renta de las personas físicas, según lo siguiente:

1\. Tendrán la consideración de personas con discapacidad los contribuyentes que tengan reconocido un grado igual o superior al 33 por ciento, de acuerdo con el baremo a que se refiere el artículo 367 del texto refundido de la Ley General de la Seguridad Social, aprobado por Real Decreto Legislativo 8/2015, de 30 de octubre, o norma que lo sustituya.

2\. En particular, se considerará acreditado un grado de discapacidad igual o superior al 33 por ciento en el caso de los pensionistas de la Seguridad Social que tengan reconocida una pensión de incapacidad permanente total, absoluta o gran invalidez y en el caso de los pensionistas de clases pasivas que tengan reconocida una pensión de jubilación o retiro por incapacidad permanente para el servicio o inutilidad.

El precepto no crea una deducción: define quién es persona con discapacidad a efectos de la ley
autonómica y, con ello, fija el primer requisito de los arts. 16.1 y 17.1. El apartado 1 remite al
baremo estatal y exige un grado de al menos el 33 por ciento; el apartado 2 considera acreditado ese
mismo grado en los dos supuestos de pensionistas que enumera. En el módulo, el umbral es el constructor
`Between33And65` de la enumeración y el reconocimiento del grado es un hecho del llamador.

## Artículo 16. Deducción autonómica para contribuyentes con discapacidad.

###### Artículo 16. Deducción autonómica para contribuyentes con discapacidad.

1\. Los contribuyentes que tengan la consideración de personas con discapacidad tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 150 euros.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros, en caso de tributación individual, o a 30.000 euros en caso de tributación conjunta.

El apartado 1 fija la cuantía —150 euros en la cuota íntegra autonómica— y el sujeto que la practica,
que es el contribuyente con la consideración del art. 3; el apartado 2 añade el límite de renta sobre
la suma de las dos bases imponibles, con un umbral para cada modalidad de tributación.

```catala
scope AndaluciaTaxpayerDisabilityDeduction:
  # Art. 16.2: «cuando la suma de las bases imponibles general y del ahorro no sea superior a 25.000
  # euros, en caso de tributación individual, o a 30.000 euros en caso de tributación conjunta». «No
  # sea superior» es `<=` (ADR 003 §1.1): 25.000,00 euros exactos en individual y 30.000,00 en
  # conjunta dan derecho, y 25.000,01 y 30.000,01 no. Una base imponible general negativa se conserva
  # con su signo (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1): la suma queda por debajo del umbral y el
  # límite se cumple igual, sin recortar la base.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $25,000.00
    else (general_tax_base + savings_tax_base) <= $30,000.00

  # Art. 16: sin la consideración de persona con discapacidad del art. 3.1 o con la suma de bases por
  # encima del límite del art. 16.2, no se practica deducción alguna en la cuota íntegra autonómica.
  label no_right_to_taxpayer_disability_deduction_art_16
  definition taxpayer_disability_deduction equals $0

  # Arts. 3.1 y 16.1: 150 euros para los contribuyentes que tengan la consideración de personas con
  # discapacidad, es decir, con un grado reconocido igual o superior al 33 por ciento, que es
  # `DisabilityLevel` distinto de `None` (`Between33And65` y `AtLeast65`). La condición es positiva y
  # encadena la regla de importe cero como excepción suya, sin ningún `not` (`AGENTS.md` §1.2).
  label taxpayer_disability_deduction_art_16_1
  exception no_right_to_taxpayer_disability_deduction_art_16
  definition taxpayer_disability_deduction
  under condition income_limit_met and (taxpayer_disability_level != None)
  consequence equals $150.00
```

## Artículo 17. Deducción autonómica para contribuyentes con cónyuges o parejas de hecho con discapacidad.

###### Artículo 17. Deducción autonómica para contribuyentes con cónyuges o parejas de hecho con discapacidad.

1\. Los contribuyentes con cónyuges o parejas inscritas en el Registro de Parejas de Hecho de la Comunidad Autónoma de Andalucía o en registros análogos de otras administraciones públicas que no sean declarantes por tributación individual del impuesto en el ejercicio y con un grado de discapacidad igual o superior al 65% tendrán derecho a aplicar una deducción de 100 euros en la cuota íntegra autonómica.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 25.000 euros, en caso de tributación individual, o a 30.000 euros en caso de tributación conjunta.

3\. No tendrán derecho a aplicar esta deducción los contribuyentes con cónyuges o parejas de hecho con discapacidad que hayan aplicado la deducción prevista en el artículo anterior.

El apartado 1 exige tres hechos a la vez: el vínculo conyugal o la inscripción como pareja de hecho en
el registro autonómico o en uno análogo, que esa persona no sea declarante por tributación individual
del impuesto en el ejercicio y que su grado de discapacidad sea al menos del 65 por ciento; la cuantía
es de 100 euros. El apartado 2 repite el límite de renta del art. 16.2 con sus dos umbrales. El
apartado 3 excluye a quien ya ha aplicado la deducción del artículo anterior, y esa incompatibilidad la
resuelve el llamador (ADR 004 §2): el módulo publica la deducción y el llamador entrega `$0` cuando el
contribuyente ha optado por la del art. 16.

```catala
scope AndaluciaSpouseDisabilityDeduction:
  # Art. 17.1: el cónyuge o la pareja inscrita en el Registro de Parejas de Hecho de Andalucía o en un
  # registro análogo tiene que tener «un grado de discapacidad igual o superior al 65%», que es el
  # constructor `AtLeast65` —no basta `Between33And65`, que es el grado del art. 3.1 que el art. 16 sí
  # admite— y no puede ser «declarante por tributación individual del impuesto en el ejercicio», que es
  # el booleano `spouse_or_partner_files_individual_return` a falso. La interna nombra el requisito en
  # positivo: la negación del texto legal se queda aquí, en la definición del hecho, y no en la
  # condición de la excepción que concede la deducción (`AGENTS.md` §1.2).
  definition spouse_requirement_met equals
    spouse_or_partner_disability_level = AtLeast65
    and not (spouse_or_partner_files_individual_return)

  # Art. 17.2: mismo límite que el art. 16.2, «no sea superior a 25.000 euros, en caso de tributación
  # individual, o a 30.000 euros en caso de tributación conjunta», y por tanto también `<=` (ADR 003
  # §1.1). Se lee de las dos bases imponibles del contribuyente que deduce, no del cónyuge o pareja.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $25,000.00
    else (general_tax_base + savings_tax_base) <= $30,000.00

  # Art. 17: sin el cónyuge o pareja con el grado del 65 por ciento que no sea declarante por
  # tributación individual, o con la suma de bases por encima del límite del apartado 2, no hay
  # deducción. El apartado 3 no se modela aquí: es una incompatibilidad que el llamador resuelve con la
  # deducción del art. 16 (ADR 004 §2).
  label no_right_to_spouse_disability_deduction_art_17
  definition spouse_disability_deduction equals $0

  # Art. 17.1: 100 euros en la cuota íntegra autonómica cuando concurren el requisito del cónyuge o
  # pareja y el límite de renta del apartado 2. Condición positiva y excepción de la regla de importe
  # cero, con la condición escrita en positivo y sin deducción negativa posible (ADR 003 §4.1).
  label spouse_disability_deduction_art_17_1
  exception no_right_to_spouse_disability_deduction_art_17
  definition spouse_disability_deduction
  under condition spouse_requirement_met and income_limit_met
  consequence equals $100.00
```
