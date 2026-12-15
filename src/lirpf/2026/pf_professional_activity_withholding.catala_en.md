> Module Pf_professional_activity_withholding

# W4-PF-03 — Retención sobre rendimientos de actividades profesionales: 15 por ciento y 7 por ciento de inicio (Modelo 111)

Modela el *scope* congelado por el Planner (`docs/wave4_backlog/pagos_a_cuenta.json`, ticket
`W4-PF-03`; artículos RIRPF 75.1.c) y RIRPF 95.1). El art. 75.1.c) sujeta a retención los
rendimientos de actividades profesionales y el art. 95.1 fija el importe. De los porcentajes que el
artículo contiene, el *scope* calcula el del párrafo segundo —el 7 por ciento del período impositivo
de inicio y de los dos siguientes, con sus tres condiciones— y consume el resto ya resuelto: el 15
por ciento del párrafo primero y el 7 por ciento del párrafo cuarto, con la reducción del 60 por
ciento de Ceuta y Melilla, llegan por `withholding_rate`, que fija `Withholdings.FixedWithholdings`
(W1-18). Así el porcentaje no puede divergir entre los dos módulos (`docs/ADR/017-dudas-planner-pagos-a-cuenta.md`
§5 y §6).

Vigencia: ejercicio 2026. Los arts. 75.1.c), 95.1, 95.2 y 95.3 RIRPF se copian de
`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md`, la norma fijada en `sources/MANIFEST.json`; el
art. 101.5.a) LIRPF se copia de la instantánea pre2027
`sources/lirpf_35_2006/2026/pre2027/BOE-A-2006-20764.pre2027-dd330ae0614f.md`, que es la redacción
vigente durante el ejercicio (`use_for` del `MANIFEST`). No se reproducen las notas editoriales de
consolidación del BOE, que no son Derecho aplicable.

Fuera de alcance, sin cómputo: el art. 95.1, párrafo cuarto (los supuestos de las letras a) a d),
que modela W1-18 como el hecho `professional_seven_percent_rate_applies` y que este *scope* consume
ya resuelto en el tipo); los arts. 95.4, 95.5 y 95.6 (agrícolas y ganaderas, forestales y estimación
objetiva, que van en `W4-PF-04`); el art. 95.2, que es una calificación previa y no un cálculo —las
Tarifas del IAE no están en `sources/`, así que el llamador elige el *scope*—; el art. 95.3, que
reclasifica como rendimientos del trabajo las cantidades percibidas a sueldo de una empresa y entra
como hecho del pagador; y las casillas del Modelo 111, que se aprueban por Orden ministerial, que no
está en `sources/`.

## Real Decreto 439/2007 (RIRPF) — Artículo 75.1.c)

c) Los rendimientos de las siguientes actividades económicas:

Los rendimientos de actividades profesionales.

Los rendimientos de actividades agrícolas y ganaderas.

Los rendimientos de actividades forestales.

Los rendimientos de las actividades empresariales previstas en el artícu­lo 95.6.2.º de este Reglamento que determinen su rendimiento neto por el método de estimación objetiva.

## Real Decreto 439/2007 (RIRPF) — Artículo 95.1

### Párrafo primero: tipo general del 15 por ciento

1\. Cuando los rendimientos sean contraprestación de una actividad profesional, se aplicará el tipo de retención del 15 por ciento sobre los ingresos íntegros satisfechos.

### Párrafo segundo: 7 por ciento en el período de inicio y en los dos siguientes

No obstante lo dispuesto en el párrafo anterior, en el caso de contribuyentes que inicien el ejercicio de actividades profesionales, el tipo de retención será del 7 por ciento en el período impositivo de inicio de actividades y en los dos siguientes, siempre y cuando no hubieran ejercido actividad profesional alguna en el año anterior a la fecha de inicio de las actividades

Para la aplicación del tipo de retención previsto en el párrafo anterior, los contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dicha circunstancia, quedando obligado el pagador a conservar la comunicación debidamente firmada.

### Párrafo cuarto: 7 por ciento en los supuestos de las letras a) a d)

El tipo de retención será del 7 por ciento en el caso de rendimientos satisfechos a:

a) Recaudadores municipales.

b) Mediadores de seguros que utilicen los servicios de auxiliares externos.

c) Delegados comerciales de la Sociedad Estatal Loterías y Apuestas del Estado.

d) Contribuyentes que desarrollen actividades incluidas en los grupos 851, 852, 853, 861, 862, 864 y 869 de la sección segunda y en las agrupaciones 01, 02, 03 y 05 de la sección tercera, de las Tarifas del Impuesto sobre Actividades Económicas, aprobadas junto con la Instrucción para su aplicación por el Real Decreto Legislativo 1175/1990, de 28 de septiembre, o cuando la contraprestación de dicha actividad profesional derive de una prestación de servicios que por su naturaleza, si se realizase por cuenta ajena, quedaría incluida en el ámbito de aplicación de la relación laboral especial de las personas artistas que desarrollan su actividad en las artes escénicas, audiovisuales y musicales, así como de las personas que realizan actividades técnicas o auxiliares necesarias para el desarrollo de dicha actividad, siempre que, en cualquiera de los supuestos previstos en esta letra, el volumen de rendimientos íntegros del conjunto de tales actividades correspondiente al ejercicio inmediato anterior sea inferior a 15.000 euros y represente más del 75 por ciento de la suma de los rendimientos íntegros de actividades económicas y del trabajo obtenidos por el contribuyente en dicho ejercicio. Para la aplicación de este tipo de retención, los contribuyentes deberán comunicar al pagador de los rendimientos la concurrencia de dichas circunstancias, quedando obligado el pagador a conservar la comunicación debidamente firmada.

### Párrafo final: reducción del 60 por ciento en Ceuta y Melilla

Estos porcentajes se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de la Ley del Impuesto.

## Real Decreto 439/2007 (RIRPF) — Artículo 95.2

2\. A efectos de lo dispuesto en el apartado anterior, se considerarán comprendidos entre los rendimientos de actividades profesionales:

a) En general, los derivados del ejercicio de las actividades incluidas en las Secciones Segunda y Tercera de las Tarifas del Impuesto sobre Actividades Económicas, aprobadas por el Real Decreto Legislativo 1175/1990, de 28 de septiembre.

b) En particular, tendrán la consideración de rendimientos profesionales los obtenidos por:

1.º Los autores o traductores de obras, provenientes de la propiedad intelectual o industrial. Cuando los autores o traductores editen directamente sus obras, sus rendimientos se comprenderán entre los correspondientes a las actividades empresariales.

2.º Los comisionistas. Se entenderá que son comisionistas los que se limitan a acercar o a aproximar a las partes interesadas para la celebración de un contrato.

Por el contrario, se entenderá que no se limitan a realizar operaciones propias de comisionistas cuando, además de la función descrita en el párrafo anterior, asuman el riesgo y ventura de tales operaciones mercantiles, en cuyo caso el rendimiento se comprenderá entre los correspondientes a las actividades empresariales.

3.º Los profesores, cualquiera que sea la naturaleza de las enseñanzas, que ejerzan la actividad, bien en su domicilio, casas particulares o en academia o establecimiento abierto. La enseñanza en academias o establecimientos propios tendrá la consideración de actividad empresarial.

## Real Decreto 439/2007 (RIRPF) — Artículo 95.3

3\. No se considerarán rendimientos de actividades profesionales las cantidades que perciban las personas que, a sueldo de una empresa, por las funciones que realizan en la misma vienen obligadas a inscribirse en sus respectivos colegios profesionales ni, en general, las derivadas de una relación de carácter laboral o dependiente. Dichas cantidades se comprenderán entre los rendimientos del trabajo.

## Ley 35/2006 (LIRPF) — Artículo 101.5.a) (redacción vigente en 2026)

5\. Los porcentajes de las retenciones e ingresos a cuenta sobre los rendimientos derivados de actividades económicas serán:

a) El 15 por ciento, en el caso de los rendimientos de actividades profesionales establecidos en vía reglamentaria.

No obstante, se aplicará el porcentaje del 7 por ciento sobre los rendimientos de actividades profesionales que se establezcan reglamentariamente.

Estos porcentajes se reducirán en un 60 por ciento cuando los rendimientos tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de esta Ley.

## Modelado

El art. 95.1 resuelve el tipo de retención de la actividad profesional en tres capas, y el *scope*
solo calcula la primera que falta: el párrafo primero fija el tipo general, el párrafo cuarto fija
otro 7 por ciento para cuatro supuestos que decide el pagador y el párrafo segundo fija el 7 por
ciento del período de inicio. Las dos primeras llegan por `withholding_rate` desde
`Withholdings.FixedWithholdings` (W1-18), ya con la reducción del párrafo final aplicada; el
párrafo segundo nace aquí porque W1-18 no modela el tramo de inicio, y con él su reducción.

Contrato de las entradas del llamador:

- `gross_income_paid`: los ingresos íntegros satisfechos del párrafo primero, es decir la base de
  la retención. **Conserva su signo**: el art. 95.1 no contiene cláusula de no negatividad y la
  única del Reglamento en materia de retenciones es la del art. 85.1 para la cuota del trabajo, de
  modo que un importe negativo no se acota en `$0` (`docs/ADR/028-arbitraje-ss-pf-is.md` §0.2 y §5.1;
  `docs/ADR/003-convenciones-de-modelado.md` §4.1).
- `withholding_rate`: fracción en `[0, 1]` del art. 95.1 que entrega W1-18 —0,15 del párrafo primero
  (`sources/lirpf_35_2006/2026/BOE-A-2007-6820.md:2997`), 0,07 del párrafo cuarto (`:3003-3011`), o
  **0,06 y 0,028** cuando el párrafo final reduce en un 60 por ciento esos dos porcentajes del 15 y
  del 7 por ciento en Ceuta y Melilla (0,15 × 0,40 y 0,07 × 0,40; `:3013`)—. El *scope* la consume tal
  cual fuera del tramo de inicio y no impone el 15 por ciento. El 0,076 no es un tipo de este
  artículo: es 0,19 × 0,40, el 19 por ciento de otras clases de renta de
  `Withholdings.FixedWithholdings`.
- `tax_periods_since_activity_start`: número de períodos impositivos transcurridos desde el de
  inicio: 0 en el de inicio y 1 y 2 en los dos siguientes. El tramo que el párrafo segundo ampara es
  `0 ≤ índice ≤ 2` (§5.2): un índice negativo sería un período anterior al inicio de la actividad,
  que no existe legalmente, y cae en el tipo general.
- `professional_activity_exercised_in_year_before_start`: hecho de la condición «siempre y cuando no
  hubieran ejercido actividad profesional alguna en el año anterior a la fecha de inicio de las
  actividades», que el contribuyente declara al pagador.
- `start_up_conditions_communicated_to_payer`: hecho del párrafo tercero, es decir que el
  contribuyente comunicó la concurrencia de la circunstancia al pagador; sin la comunicación el 7
  por ciento no se aplica.
- `income_obtained_in_ceuta_or_melilla_with_deduction`: hecho del párrafo final, es decir que los
  rendimientos tienen derecho a la deducción en la cuota del art. 68.4 LIRPF.

El tipo de inicio se compone en `decimal` y se aplica una sola vez sobre la base, con un único
redondeo al céntimo (`docs/ADR/003-convenciones-de-modelado.md` §3.d y §3.e.2): 0,07 sin la
reducción y 0,028 con ella (0,07 × 0,40), que es el cruce del período de inicio con Ceuta y Melilla
(§5.3). «Estos porcentajes» es plural y alcanza a todos los del artículo, de modo que el tipo del
tramo de inicio es 0,028 y no 0,07, y el cruce es continuo con el 0,028 que W1-18 entrega fuera del
tramo. El tipo se publica como fracción en `[0, 1]`.

```catala-metadata
declaration scope PfProfessionalActivityWithholding:
  # Art. 95.1, párrafo primero RIRPF: 15 por ciento sobre los ingresos íntegros satisfechos. El
  # tipo llega como entrada de Withholdings.FixedWithholdings (W1-18), que ya aplica la
  # reducción del 60 por ciento del párrafo final al tipo que entrega. Este scope aplica esa
  # misma reducción al 7 por ciento de inicio (0,028), porque «estos porcentajes» alcanza a
  # todos los del artículo (ADR 028 §5.3), y el párrafo primero no contiene cláusula de no
  # negatividad: `withholding_base` es `gross_income_paid` con su signo (ADR 003 §4.1;
  # ADR 028 §0).
  input gross_income_paid content money
  input withholding_rate content decimal
  # Art. 95.1, párrafo segundo: 7 por ciento en el período impositivo de inicio de la actividad y
  # en los dos siguientes, siempre que no se hubiera ejercido actividad profesional alguna en el
  # año anterior a la fecha de inicio y que la circunstancia se comunique al pagador.
  input tax_periods_since_activity_start content integer
  input professional_activity_exercised_in_year_before_start content boolean
  input start_up_conditions_communicated_to_payer content boolean
  input income_obtained_in_ceuta_or_melilla_with_deduction content boolean
  internal start_up_period_applies content boolean
  internal start_up_seven_percent_applies content boolean
  internal start_up_rate content decimal
  output applicable_withholding_rate content decimal
  output withholding_base content money
  output withholding_amount content money
```

```catala
scope PfProfessionalActivityWithholding:
  # Contrato de las entradas (ver «Modelado»): `gross_income_paid` son los ingresos íntegros
  # satisfechos del art. 95.1, párrafo primero, con su signo; `withholding_rate` es la fracción del
  # art. 95.1 que entrega W1-18; `tax_periods_since_activity_start` cuenta períodos impositivos
  # desde el de inicio; y los tres booleanos son los hechos del párrafo segundo, del párrafo
  # tercero y del párrafo final sin transformar.

  # Art. 95.1, párrafo segundo: «en el período impositivo de inicio de actividades y en los dos
  # siguientes», es decir los índices 0, 1 y 2. El precepto no dice nada de un índice negativo y un
  # índice -1 sería un período anterior al inicio de la actividad, que no existe: el tramo se acota
  # en [0, 2] (ADR 028 §5.2; ADR 003 §1.2).
  definition start_up_period_applies equals
    tax_periods_since_activity_start >= 0 and tax_periods_since_activity_start <= 2

  # Art. 95.1, párrafos segundo y tercero: el 7 por ciento de inicio exige las tres condiciones del
  # precepto —estar en el tramo, no haber ejercido actividad profesional alguna en el año anterior
  # al inicio y haber comunicado la circunstancia al pagador—. Ninguna se presume.
  definition start_up_seven_percent_applies equals
    start_up_period_applies
    and not (professional_activity_exercised_in_year_before_start)
    and start_up_conditions_communicated_to_payer

  # Art. 95.1, párrafo final: «Estos porcentajes se reducirán en un 60 por ciento cuando los
  # rendimientos tengan derecho a la deducción en la cuota prevista en el artículo 68.4 de la Ley
  # del Impuesto». El plural alcanza también al 7 por ciento de inicio, que nace en este scope, de
  # modo que el tipo del tramo de inicio en Ceuta y Melilla es 0,07 × 0,40 = 0,028 (ADR 028 §5.3).
  # Se compone en `decimal`, sin ningún redondeo intermedio (ADR 003 §3.e.2).
  definition start_up_rate equals
    if income_obtained_in_ceuta_or_melilla_with_deduction then 0.028 else 0.07

  # Art. 95.1, párrafo segundo: el 7 por ciento de inicio desplaza al tipo general («No obstante lo
  # dispuesto en el párrafo anterior»); fuera del tramo de inicio se aplica el tipo que entrega
  # W1-18 sin recalcularlo (ADR 017 §5 y §6).
  definition applicable_withholding_rate equals
    if start_up_seven_percent_applies then start_up_rate else withholding_rate

  # Art. 95.1, párrafo primero: la retención se practica «sobre los ingresos íntegros satisfechos».
  # La base es el importe satisfecho con su signo: el precepto no contiene cláusula de no
  # negatividad, así que no se acota en `$0` y el resultado negativo se ve (ADR 028 §0.2 y §5.1).
  definition withholding_base equals gross_income_paid

  # Art. 95.1: un solo producto `money * decimal`, con un único redondeo al céntimo (ADR 003 §3.d).
  # El tipo ya lleva la reducción de Ceuta y Melilla del párrafo final, que no se aplica aquí.
  definition withholding_amount equals withholding_base * applicable_withholding_rate
```
