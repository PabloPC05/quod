> Module Extremadura_patronage_donations_deduction
> Using Fiscal_types

# W2-EX-11 — Deducción por donaciones de dinero a entidades culturales, artísticas y para patrocinio a deportistas

La deducción de la cuota íntegra autonómica de Extremadura por donaciones de dinero: el 20 por 100 de
las cantidades donadas en el ejercicio a entidades con domicilio fiscal en Extremadura que desarrollen
actividades cinematográficas, audiovisuales, multimedia, escénicas, musicales, de danza, teatro o
circo, plásticas o bellas artes, fotografía y diseño, editoriales, de patrimonio cultural extremeño,
de folclore y tradiciones populares o de artes aplicadas (art. 11 quinquies.1), y el mismo 20 por 100
de las cantidades donadas para patrocinar a deportistas con domicilio fiscal en Extremadura (art. 11
quinquies.2), con un tope conjunto de 500 euros anuales por contribuyente (art. 11 quinquies.3) y los
requisitos de forma y de exclusión de socios, partícipes y familiares de los apartados 4 y 5.

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, `BOE-A-2018-8159`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`), líneas 551 a 581, que son el artículo 11 quinquies
completo. Se omiten las cinco notas `<small>` de consolidación del BOE que caen en las líneas 583 a
591 porque no forman parte del texto articulado y porque el intérprete de Catala 1.3.2 lee cualquier
`>` inicial como directiva de módulo.

Decisiones de modelado que la letra del precepto no cierra y que se aplican aquí:

1. **Las dos bases llegan ya calificadas por el llamador.** Qué entidades desarrollan las actividades
   del apartado 1, si tienen domicilio fiscal en Extremadura, si el deportista patrocinado se dedica
   voluntariamente y de manera habitual a la práctica deportiva conforme al art. 21.2 de la Ley
   39/2022 y si el donante incurre en alguna de las exclusiones del apartado 5 son hechos
   acreditados (ADR 003 §4.2): `cultural_entity_donations` y `sports_sponsorship_donations` traen las
   cantidades donadas en el ejercicio que generan la deducción y el módulo no las reconstruye.

2. **Un solo porcentaje y un solo tope.** Los apartados 1 y 2 conceden el mismo 20 por 100, de modo que
   el coeficiente es único y se compone en `decimal` sobre la base ya sumada (ADR 003 §3.d). El
   apartado 3 habla de «el importe máximo de las deducciones» en singular y el Manual práctico de
   Renta 2025 lo explicita —«Se trata de un límite máximo conjunto para las 2 deducciones
   anteriores»—: los 500 euros son un techo único para la suma de las dos partes, no 500 euros por
   cada una. Por eso el límite entra con `Money.min` sobre el importe ya calculado y no sobre cada
   base.

3. **Los requisitos del apartado 4 y las exclusiones del 5 son una sola condición positiva.** Las
   donaciones «deberán ser puras, simples e irrevocables, formalizarse por escrito y dejar constancia
   expresa de tal carácter» (apartado 4) y no dan derecho a la deducción las realizadas por socios,
   asociados o partícipes de la entidad beneficiaria, por sus cónyuges, parejas de hecho,
   ascendientes o descendientes con cuota de participación igual o superior al 50 por 100, ni las
   realizadas a deportistas por sus cónyuges, parejas de hecho, ascendientes o descendientes
   (apartado 5). Los dos apartados restringen el derecho al mismo importe y el llamador los entrega
   en `requirements_met`: la regla base del `scope` vale `$0` y la concesión es su excepción positiva,
   sin ningún `not` (AGENTS.md §1.2).

4. **Redondeo único (ADR 003 §3.d).** El 20 por 100 se aplica en `decimal` sobre la base —una
   multiplicación por un coeficiente exacto— y la conversión a `money` se hace una sola vez con
   `$1.00 *`. No hay dos productos ni una división encadenados sobre `money`.

5. **Suelo en `$0` por sumando y en el total (ADR 003 §4.1).** Una donación negativa es una entrada
   fuera de dominio —la clase `negative_money` del ticket— y no puede restar de la otra base: cada
   sumando se acota en `$0` antes de sumar y el importe final vuelve a acotarse, de modo que la
   deducción nunca es negativa ni rebaja la parte que sí genera derecho.

6. **El apartado 6 no se modela.** La comunicación de las donaciones percibidas a la Consejería
   competente en materia de Hacienda, con el código CNAE de la actividad, es una obligación formal de
   la entidad donataria y no del contribuyente: no altera el importe de la deducción y no entra como
   entrada del `scope`.

## Texto literal

###### Artículo 11 quinquies. Deducción en la cuota íntegra autonómica por donaciones de dinero a entidades culturales, artísticas y para patrocinio a deportistas.

1\. Los contribuyentes con residencia habitual en Extremadura podrán aplicar en la cuota íntegra autonómica una deducción del 20 por 100 de las cantidades donadas durante el ejercicio a entidades con domicilio fiscal en Extremadura que desarrollen en el territorio de la comunidad autónoma alguna de las siguientes actividades:

a) La cinematografía, las artes audiovisuales y las artes multimedia.

b) Las artes escénicas, la música, la danza, el teatro y el circo.

c) Las artes plásticas o bellas artes, la fotografía y el diseño.

d) Ediciones literarias, fonográficas y cinematográficas, en cualquier soporte o formato.

e) Las relacionadas con la investigación, documentación, conservación, restauración, recuperación, difusión y promoción del patrimonio cultural material e inmaterial de Extremadura.

f) El folclore y las tradiciones populares, especialmente la música popular y las danzas tradicionales.

g) Las artes aplicadas como la orfebrería y cerámica artesanal.

2\. También podrán deducir de la cuota íntegra autonómica el 20 por 100 de las cantidades donadas durante el ejercicio con la finalidad de patrocinar a deportistas con domicilio fiscal en Extremadura que se dediquen voluntariamente y de manera habitual a la práctica deportiva de acuerdo con lo establecido en el apartado segundo del artículo 21 de la Ley 39/2022, de 30 de diciembre, del Deporte, o norma que la sustituya.

3\. El importe máximo de las deducciones no podrá superar los 500 euros anuales por contribuyente.

4\. Las donaciones deberán ser puras, simples e irrevocables, formalizarse por escrito y dejar constancia expresa de tal carácter en el documento que recoja la donación.

5\. No dará derecho a la deducción prevista en este artículo las donaciones realizadas por quien tenga la condición de socio, asociado o partícipe de la entidad beneficiaria, o por el cónyuge, pareja de hecho, ascendiente o descendiente de cualquiera de ellos, siempre que tengan una cuota de participación en el capital igual o superior al 50 %, ya sea computada de manera individual o conjunta con su cónyuge, ascendiente o descendiente.

Tampoco dará derecho a la deducción las donaciones realizadas a los deportistas contemplados en el artículo 21.2 de la Ley 39/2022, de 30 de diciembre, del Deporte, cuando se efectúen por quien tenga la condición de cónyuge, pareja de hecho, ascendiente o descendiente del beneficiario.

6\. Las entidades donatarias a las que se refiere el apartado 1 deberán comunicar a la Consejería competente en materia de Hacienda las donaciones percibidas en cada año natural, facilitando el código CNAE de la actividad desarrollada que da derecho a la deducción, así como el nombre, apellidos, número de identificación fiscal de los donantes y el importe donado por cada uno de ellos.

Esta comunicación se efectuará en el mes de enero de cada año a través de la Sede Electrónica de la Junta de Extremadura y se referirá a las donaciones percibidas en el año inmediato anterior.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-11`, huella `c128551657d227d5e1e199d146fc10dc855c1d98a7571c84b3c502b0d3fb22d3`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope ExtremaduraCulturalAndSportsPatronageDeduction:
  # Art. 11 quinquies.1: 20 % de las cantidades donadas en el ejercicio a entidades con domicilio
  # fiscal en Extremadura que desarrollen actividades culturales, artísticas o de promoción del
  # patrimonio cultural extremeño.
  input cultural_entity_donations content money
  # Art. 11 quinquies.2: 20 % de las cantidades donadas para patrocinar a deportistas con
  # domicilio fiscal en Extremadura.
  input sports_sponsorship_donations content money
  # Art. 11 quinquies.4 y 5: donaciones puras, simples e irrevocables formalizadas por escrito y
  # no realizadas por socios, partícipes o familiares de los beneficiarios.
  input requirements_met content boolean
  internal coefficient content decimal
  # Art. 11 quinquies.3: «El importe máximo de las deducciones no podrá superar los 500 euros
  # anuales por contribuyente», límite conjunto para las dos deducciones del artículo (Manual
  # práctico de Renta 2025: «Se trata de un límite máximo conjunto para las 2 deducciones
  # anteriores»).
  internal maximum_deduction content money
  output cultural_and_sports_patronage_deduction content money
```

## Artículo 11 quinquies. Deducción por donaciones de dinero a entidades culturales, artísticas y para patrocinio a deportistas

El apartado 1 fija la primera base y su porcentaje; el apartado 2 la segunda, con el mismo
porcentaje; el apartado 3 pone un único techo conjunto de 500 euros para la suma de las dos
deducciones; los apartados 4 y 5 condicionan el derecho a la forma de la donación y excluyen a los
socios, partícipes y familiares de los beneficiarios; y el apartado 6 es una obligación formal de la
entidad donataria, ajena al importe que el contribuyente se deduce.

```catala
scope ExtremaduraCulturalAndSportsPatronageDeduction:
  # Arts. 11 quinquies.1 y 2: «una deducción del 20 por 100 de las cantidades donadas durante el
  # ejercicio» a entidades con domicilio fiscal en Extremadura (apartado 1) y «También podrán
  # deducir de la cuota íntegra autonómica el 20 por 100 de las cantidades donadas durante el
  # ejercicio con la finalidad de patrocinar a deportistas» (apartado 2). El tipo es el mismo en
  # los dos apartados, así que el coeficiente es único (nota 2).
  definition coefficient equals 0.20

  # Art. 11 quinquies.3: «El importe máximo de las deducciones no podrá superar los 500 euros
  # anuales por contribuyente». «No podrá superar» es `<=` y el Manual práctico de Renta 2025 lo
  # lee como límite conjunto de las dos deducciones (nota 2): un solo techo sobre la suma, no 500
  # euros por cada base.
  definition maximum_deduction equals $500.00

  # Arts. 11 quinquies.4 y 5: una donación que no sea pura, simple e irrevocable o formalizada por
  # escrito, o que la realice un socio, partícipe o familiar del beneficiario en los términos del
  # apartado 5, no da derecho a la deducción. Es la regla base del importe y la concesión es la
  # excepción positiva de abajo, sin ningún `not` (nota 3 y AGENTS.md §1.2).
  label cultural_and_sports_patronage_deduction_requirements_not_met_art_11_quinquies_4_5
  definition cultural_and_sports_patronage_deduction equals $0.00

  # Arts. 11 quinquies.1 a 3: con los requisitos acreditados, la deducción es el 20 por 100 de la
  # suma de las dos bases —las donaciones culturales y las de patrocinio deportivo—, acotada después
  # en el techo conjunto de 500 euros. Cada base se acota en `$0` antes de sumar para que una
  # entrada negativa (clase `negative_money` del ticket) no reste de la otra (nota 5 y ADR 003
  # §4.1); la cadena se compone en `decimal` sobre una base ya en céntimos y se convierte a `money`
  # con un único `$1.00 *` (nota 4 y ADR 003 §3.d); y el resultado vuelve a acotarse en `$0` antes
  # del techo, de modo que la deducción nunca es negativa.
  label cultural_and_sports_patronage_deduction_art_11_quinquies_1
  exception cultural_and_sports_patronage_deduction_requirements_not_met_art_11_quinquies_4_5
  definition cultural_and_sports_patronage_deduction
  under condition requirements_met
  consequence equals
    let deductible_donations equals
      (Money.max of $0, cultural_entity_donations)
        + (Money.max of $0, sports_sponsorship_donations)
    in let amount_in_euros equals (decimal of deductible_donations) * coefficient
    in Money.min of maximum_deduction,
      (Money.max of $0, ($1.00 * amount_in_euros))
```
