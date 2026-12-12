> Module Pf_farming_forestry_and_objective_withholding

# W4-PF-04 — Retenciones sobre actividades agrícolas, ganaderas, forestales y empresariales en estimación objetiva

Retenciones de los arts. 95.4, 95.5 y 95.6 del Reglamento del Impuesto (Real Decreto 439/2007):
los tipos del 1 y el 2 por ciento de las actividades agrícolas y ganaderas, el 2 por ciento de las
forestales y el 1 por ciento de las empresariales en estimación objetiva, la base sobre la que se
aplican y la no retención del art. 95.6.3.º cuando el contribuyente comunica al pagador que
determina el rendimiento neto por estimación directa.

Texto literal copiado sin modificar de `sources/lirpf_35_2006/2026/BOE-A-2007-6820.md` (RIRPF,
`BOE-A-2007-6820`, fijado en `sources/MANIFEST.json`) y de
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md` (LIRPF,
instantánea `LIRPF_35_2006_PRE2027_A`). El art. 101.5 de la LIRPF se cita de la instantánea
`pre2027` porque su redacción cambia con efectos 1 de enero de 2027: los porcentajes del apartado
están en el fichero principal con otra ordenación y los del ejercicio 2026 son los de la
instantánea (`sources/README.md`). Los arts. 95.4, 95.5 y 95.6 del RIRPF no figuran entre los
reformados con efectos 2027. Se omiten las notas `<small>` de consolidación del BOE, que no forman
parte del texto articulado.

El tipo de retención no se reconstruye aquí: lo publica `Withholdings.FixedWithholdings` (W1-18)
con el porcentaje de la clase de actividad que corresponda, y este módulo lo consume. Lo que fija
este módulo es la base sobre la que se aplica, la procedencia de la retención y su importe.

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Clases de actividad (arts. 95.4, 95.5 y 95.6).** La ley distingue por la actividad y no por
   un importe, así que la clase entra como la enumeración `PfEconomicActivityClass`. El art. 95.4
   separa el engorde de porcino y avicultura (1 por ciento) de los «restantes casos» (2 por
   ciento); el art. 95.5 fija el 2 por ciento forestal y el art. 95.6.1.º el 1 por ciento de la
   estimación objetiva. Los tres porcentajes llegan en `withholding_rate`, ya definitivos.
2. **Base de los arts. 95.4 y 95.5 frente a la del art. 95.6.** El párrafo segundo del art. 95.4 y
   el art. 95.5 ordenan aplicar el porcentaje «sobre los ingresos íntegros satisfechos, con
   excepción de las subvenciones corrientes y de capital y de las indemnizaciones». El art. 95.6
   no repite la excepción: su número 1.º manda aplicar el 1 por ciento «sobre los ingresos íntegros
   satisfechos», sin excepción alguna. La base es, por tanto, los ingresos íntegros menos esas dos
   partidas en las tres clases de los arts. 95.4 y 95.5, y los ingresos íntegros sin minoración en
   la clase del art. 95.6.
3. **Alcance de la no retención del art. 95.6.3.º.** El precepto suspende «la práctica de la
   retención prevista en **este apartado**», es decir la del art. 95.6, y no la de los apartados 4
   y 5. La comunicación al pagador solo deja sin retención la clase
   `BusinessActivityUnderObjectiveEstimation`; una actividad agrícola, ganadera o forestal sigue
   sujeta a retención aunque el contribuyente comunique que determina el rendimiento neto por
   estimación directa. Se modela como excepción etiquetada sobre la regla del art. 95.6.1.º, con
   la condición positiva de la comunicación y sin ninguna condición negativa (`AGENTS.md` §1.2).
4. **Base cuando no procede la retención.** `withholding_base` se publica siempre con el importe
   de los ingresos íntegros que sirven de base legal (ya minorados donde procede), aunque
   `retention_required` sea `false`; la no sujeción a retención se expresa en
   `retention_required` y en el importe cero, no vaciando una magnitud que la ley sigue definiendo.
5. **Calificación previa del art. 95.4, párrafos tercero a quinto.** Qué es actividad agrícola o
   ganadera (productos naturales de la explotación no sometidos a transformación, ganadería
   independiente, servicios accesorios, cría, guarda y engorde) y qué es proceso de transformación
   (alta en un epígrafe industrial de las Tarifas del IAE) es una calificación que el llamador
   acredita eligiendo la clase. Las Tarifas del IAE no están en `sources/`.
6. **Tabla de epígrafes del art. 95.6.2.º.** Se transcribe literalmente porque forma parte del
   texto del precepto que delimita la clase del art. 95.6, pero no genera diecinueve constructores:
   no contiene ninguna cifra con la que calcular y decidir si la actividad del contribuyente está
   en la tabla es un hecho que el pagador comprueba. El llamador elige
   `BusinessActivityUnderObjectiveEstimation` cuando la actividad figura en ella.
7. **Redondeo.** El importe es un único producto de `money` por el `decimal` del tipo, con un solo
   redondeo al céntimo (`ADR 003` §3.d). La base son dos restas de importes legales en `money`, que
   son exactas: no hay cociente ni prorrateo. El módulo no aplica la reducción del 60 por ciento de
   Ceuta y Melilla de los arts. 101.5 LIRPF y 95.1 RIRPF porque el porcentaje llega ya definitivo
   de la Oleada 1.
8. **Signo.** Ni la base ni el importe se acotan a cero: un importe negativo del llamador conserva
   su signo (`ADR 023` §2), porque no es una deducción en cuota. El suelo de `$0` se aplica solo al
   importe cuando no procede la retención, que es un cero legal y no una acotación.

```catala-metadata
declaration enumeration PfEconomicActivityClass:
  # Arts. 95.4, 95.5 y 95.6 RIRPF: clases de rendimiento de actividades económicas distintas de
  # las profesionales. El constructor de la estimación objetiva se elige con la tabla de epígrafes
  # del art. 95.6.2.º.
  -- AgriculturalOrLivestockActivity
  -- PorkOrPoultryFatteningActivity
  -- ForestryActivity
  -- BusinessActivityUnderObjectiveEstimation

declaration scope PfFarmingForestryAndObjectiveWithholding:
  input activity_class content PfEconomicActivityClass
  # Art. 95.4, 95.5 y 95.6: los porcentajes del 1 y el 2 por ciento los fija
  # Withholdings.FixedWithholdings (W1-18) con las clases `AgriculturalOrLivestockActivity`
  # (2 por ciento, o 1 por ciento si es engorde de porcino o avicultura), `ForestryActivity`
  # (2 por ciento) y `BusinessActivityUnderObjectiveEstimation` (1 por ciento). Este scope
  # consume el tipo y no lo reconstruye.
  input withholding_rate content decimal
  input gross_income_paid content money
  # Arts. 95.4 y 95.5: los porcentajes se aplican sobre los ingresos íntegros satisfechos, con
  # excepción de las subvenciones corrientes y de capital y de las indemnizaciones. El art. 95.6
  # no excluye esas partidas.
  input current_and_capital_subsidies content money
  input compensation_payments content money
  # Art. 95.6.3.º: no procede la retención cuando el contribuyente comunica al pagador que
  # determina el rendimiento neto por el método de estimación directa.
  input taxpayer_communicated_direct_estimation_to_payer content boolean
  internal subsidies_and_compensations_excluded content boolean
  internal subsidies_and_compensations_amount content money
  internal direct_estimation_communication_applies content boolean
  output withholding_base content money
  output retention_required content boolean
  output withholding_amount content money
```

Contrato de las entradas, con su cita:

- `activity_class`: clase de rendimiento de la actividad, entre las cuatro que distinguen los arts.
  95.4, 95.5 y 95.6. El llamador la elige con la calificación del art. 95.4, párrafos tercero a
  quinto, y con la tabla de epígrafes del art. 95.6.2.º (notas 1, 5 y 6).
- `withholding_rate`: porcentaje de retención de esa clase, tal como lo publica
  `Withholdings.FixedWithholdings` (W1-18): 1 por ciento en el engorde de porcino y avicultura
  (art. 95.4.1.º) y en la estimación objetiva del art. 95.6.1.º, y 2 por ciento en los restantes
  casos del art. 95.4.2.º y en la actividad forestal del art. 95.5. Llega ya definitivo, con la
  reducción del 60 por ciento de Ceuta y Melilla aplicada si procede.
- `gross_income_paid`: «los ingresos íntegros satisfechos» de los arts. 95.4, párrafo segundo,
  95.5 y 95.6.1.º, antes de excluir las subvenciones y las indemnizaciones. Es un dato del pagador.
- `current_and_capital_subsidies`: «las subvenciones corrientes y de capital» que el párrafo
  segundo del art. 95.4 y el art. 95.5 excluyen de la base. Dato del pagador; no se excluye en el
  art. 95.6 (nota 2).
- `compensation_payments`: «las indemnizaciones» que excluyen los mismos dos preceptos. Dato del
  pagador; tampoco se excluye en el art. 95.6 (nota 2).
- `taxpayer_communicated_direct_estimation_to_payer`: hecho de la comunicación del art. 95.6.3.º,
  por la que el contribuyente manifiesta al pagador que determina el rendimiento neto de la
  actividad «con arreglo al método de estimación directa, en cualquiera de sus modalidades». Los
  datos que la comunicación debe hacer constar (letras a) a e) del párrafo segundo) son requisitos
  formales y no un cálculo: el llamador acredita la comunicación, no su contenido (nota 3).

## Artículo 95. Retenciones e ingresos a cuenta sobre rendimientos de actividades económicas

Reglamento del Impuesto (RIRPF), art. 95.4 (actividades agrícolas y ganaderas) y concepto de
actividad agrícola o ganadera:

4\. Cuando los rendimientos sean contraprestación de una actividad agrícola o ganadera, se aplicarán los siguientes porcentajes de retención:

1.º Actividades ganaderas de engorde de porcino y avicultura: 1 por ciento.

2.º Restantes casos: 2 por ciento.

Estos porcentajes se aplicarán sobre los ingresos íntegros satisfechos, con excepción de las subvenciones corrientes y de capital y de las indemnizaciones.

A estos efectos se entenderán como actividades agrícolas o ganaderas aquellas mediante las cuales se obtengan directamente de las explotaciones productos naturales, vegetales o animales y no se sometan a procesos de transformación, elaboración o manufactura.

Se considerará proceso de transformación, elaboración o manufactura toda actividad para cuyo ejercicio sea preceptiva el alta en un epígrafe correspondiente a actividades industriales en las tarifas del Impuesto sobre Actividades Económicas.

Se entenderán incluidas entre las actividades agrícolas y ganaderas:

a) La ganadería independiente.

b) La prestación, por agricultores o ganaderos, de trabajos o servicios accesorios de naturaleza agrícola o ganadera, con los medios que ordinariamente son utilizados en sus explotaciones.

c) Los servicios de cría, guarda y engorde de ganado.

Reglamento del Impuesto (RIRPF), art. 95.5 (actividades forestales):

5\. Cuando los rendimientos sean contraprestación de una actividad forestal, se aplicará el tipo de retención del 2 por ciento sobre los ingresos íntegros satisfechos, con excepción de las subvenciones corrientes y de capital y de las indemnizaciones.

Reglamento del Impuesto (RIRPF), art. 95.6.1.º y 95.6.2.º (actividades en estimación objetiva y
tabla de epígrafes del IAE):

6\. 1.º Cuando los rendimientos sean contraprestación de una de las actividades económicas previstas en el número 2.º de este apartado y se determine el rendimiento neto de la misma con arreglo al método de estimación objetiva, se aplicará el tipo de retención del 1 por ciento sobre los ingresos íntegros satisfechos.

2.º Lo dispuesto en este apartado resultará de aplicación respecto de las actividades económicas clasificadas en los siguientes grupos y epígrafes de la Sección Primera de las Tarifas del Impuesto sobre Actividades Económicas:

|  |  |
| --- | --- |
| I.A.E. | Actividad económica |
| 314 y 315 | Carpintería metálica y fabricación de estructuras metálicas y calderería. |
| 316.2, 3, 4 y 9 | Fabricación de artículos de ferretería, cerrajería, tornillería, derivados del alambre, menaje y otros artículos en metales N.C.O.P. |
| 453 | Confección en serie de prendas de vestir y sus complementos, excepto cuando su ejecución se efectúe mayoritariamente por encargo a terceros. |
| 453 | Confección en serie de prendas de vestir y sus complementos ejecutada directamente por la propia empresa, cuando se realice exclusivamente para terceros y por encargo. |
| 463 | Fabricación en serie de piezas de carpintería, parqué y estructuras de madera para la construcción. |
| 468 | Industria del mueble de madera. |
| 474.1 | Impresión de textos o imágenes. |
| 501.3 | Albañilería y pequeños trabajos de construcción en general. |
| 504.1 | Instalaciones y montajes (excepto fontanería, frío, calor y acondicionamiento de aire). |
| 504.2 y 3 | Instalaciones de fontanería, frío, calor y acondicionamiento de aire. |
| 504.4, 5, 6, 7 y 8 | Instalación de pararrayos y similares. Montaje e instalación de cocinas de todo tipo y clase, con todos sus accesorios. Montaje e instalación de aparatos elevadores de cualquier clase y tipo. Instalaciones telefónicas, telegráficas, telegráficas sin hilos y de televisión, en edificios y construcciones de cualquier clase. Montajes metálicos e instalaciones industriales completas, sin vender ni aportar la maquinaria ni los elementos objeto de instalación o montaje. |
| 505.1, 2, 3 y 4 | Revestimientos, solados y pavimentos y colocación de aislamientos. |
| 505.5 | Carpintería y cerrajería. |
| 505.6 | Pintura de cualquier tipo y clase y revestimientos con papel, tejido o plásticos y terminación y decoración de edificios y locales. |
| 505.7 | Trabajos en yeso y escayola y decoración de edificios y locales. |
| 722 | Transporte de mercancías por carretera. |
| 757 | Servicios de mudanzas. |

Reglamento del Impuesto (RIRPF), art. 95.6.3.º (no procedencia de la retención):

3.º No procederá la práctica de la retención prevista en este apartado cuando, de acuerdo con lo dispuesto en el apartado 10 del artículo 99 de la Ley del Impuesto, el contribuyente que ejerza la actividad económica comunique al pagador que determina el rendimiento neto de la misma con arreglo al método de estimación directa, en cualquiera de sus modalidades.

En dichas comunicaciones se hará constar los siguientes datos:

a) Nombre, apellidos, domicilio fiscal y número de identificación fiscal del comunicante. En el caso de que la actividad económica se desarrolle a través de una entidad en régimen de atribución de rentas deberá comunicar, además, la razón social o denominación y el número de identificación fiscal de la entidad, así como su condición de representante de la misma.

b) Actividad económica que desarrolla de las previstas en el número 2.º anterior, con indicación del epígrafe del Impuesto sobre Actividades Económicas.

c) Que determina el rendimiento neto de dicha actividad con arreglo al método de estimación directa en cualquiera de sus modalidades.

d) Fecha y firma del comunicante.

e) Identificación de la persona o entidad destinataria de dicha comunicación.

Cuando con posterioridad el contribuyente volviera a determinar los rendimientos de dicha actividad con arreglo al método de estimación objetiva, deberá comunicar al pagador tal circunstancia, junto con los datos previstos en las letras a), b), d) y e) anteriores, antes del nacimiento de la obligación de retener.

En todo caso, el pagador quedará obligado a conservar las comunicaciones de datos debidamente firmadas.

Ley 35/2006 (LIRPF), art. 101.5.b) a d) (porcentajes de las retenciones sobre rendimientos de
actividades económicas, redacción vigente en 2026):

5\. Los porcentajes de las retenciones e ingresos a cuenta sobre los rendimientos derivados de actividades económicas serán:

b) El 2 por ciento en el caso de rendimientos procedentes de actividades agrícolas o ganaderas, salvo en el caso de las actividades ganaderas de engorde de porcino y avicultura, en que se aplicará el 1 por ciento.

c) El 2 por ciento en el caso de rendimientos procedentes de actividades forestales.

d) El 1 por ciento para otras actividades empresariales que determinen su rendimiento neto por el método de estimación objetiva, en los supuestos y condiciones que reglamentariamente se establezcan.

## Implementación

```catala
scope PfFarmingForestryAndObjectiveWithholding:
  # Art. 95.4, párrafo segundo, y art. 95.5: «Estos porcentajes se aplicarán sobre los ingresos
  # íntegros satisfechos, con excepción de las subvenciones corrientes y de capital y de las
  # indemnizaciones». La excepción alcanza a las tres clases de esos dos preceptos; el art. 95.6.1.º
  # ordena aplicar su tipo «sobre los ingresos íntegros satisfechos» sin excepción alguna (nota 2).
  definition subsidies_and_compensations_excluded equals
    match activity_class with pattern
    -- AgriculturalOrLivestockActivity: true
    -- PorkOrPoultryFatteningActivity: true
    -- ForestryActivity: true
    -- BusinessActivityUnderObjectiveEstimation: false

  definition subsidies_and_compensations_amount equals
    if subsidies_and_compensations_excluded
    then current_and_capital_subsidies + compensation_payments
    else $0

  # Art. 95.6.3.º: «No procederá la práctica de la retención prevista en este apartado cuando [...]
  # el contribuyente [...] comunique al pagador que determina el rendimiento neto de la misma con
  # arreglo al método de estimación directa». «Este apartado» es el 95.6, de modo que la
  # comunicación no deja sin retención las actividades de los apartados 4 y 5 (nota 3). La
  # condición se escribe en positivo: la comunicación, más la clase del art. 95.6.
  definition direct_estimation_communication_applies equals
    (match activity_class with pattern
     -- AgriculturalOrLivestockActivity: false
     -- PorkOrPoultryFatteningActivity: false
     -- ForestryActivity: false
     -- BusinessActivityUnderObjectiveEstimation: true)
    and taxpayer_communicated_direct_estimation_to_payer

  # Arts. 95.4, párrafo segundo, 95.5 y 95.6.1.º: base de la retención. Dos restas de importes
  # legales en `money`, exactas y con el signo que entregue el llamador (`ADR 023` §2).
  label withholding_base_arts_95_4_and_95_5
  definition withholding_base equals
    gross_income_paid - subsidies_and_compensations_amount

  # Art. 95.6.1.º: la retención se practica sobre los ingresos íntegros de la actividad.
  label retention_required_art_95_6_1
  definition retention_required equals true

  # Art. 95.6.3.º: excepción de la regla anterior.
  label no_retention_direct_estimation_art_95_6_3
  exception retention_required_art_95_6_1
  definition retention_required
  under condition direct_estimation_communication_applies
  consequence equals false

  # Arts. 95.4, 95.5 y 95.6.1.º: un único producto de la base por el tipo, con un solo redondeo al
  # céntimo (`ADR 003` §3.d). El tipo llega ya definitivo de `Withholdings.FixedWithholdings`.
  label withholding_amount_arts_95_4_to_95_6
  definition withholding_amount equals withholding_base * withholding_rate

  # Art. 95.6.3.º: sin retención el importe es cero, sin tocar la base (nota 4).
  label no_withholding_amount_art_95_6_3
  exception withholding_amount_arts_95_4_to_95_6
  definition withholding_amount
  under condition direct_estimation_communication_applies
  consequence equals $0
```
