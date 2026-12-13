> Module Iva_cash_basis_scope

# W4-IVR-08 — Régimen especial del criterio de caja: requisitos subjetivos, opción, exclusión y ámbito objetivo

Los artículos 163 decies, 163 undecies y 163 duodecies de la Ley 37/1992 fijan quién puede aplicar el
régimen especial del criterio de caja, qué condiciones lo activan y a qué operaciones alcanza; los
artículos 61 septies a 61 nonies del Reglamento desarrollan la opción, la renuncia, la exclusión y las
dos cuantías que la ley remite al reglamento. El módulo implementa los dos `scope` del ticket: la
vertiente subjetiva, que decide si el régimen se aplica y publica las causas que lo impiden
(`IvaCashBasisApplicability`), y la vertiente objetiva, que decide si una operación concreta queda
cubierta (`IvaCashBasisObjectiveScope`).

Texto literal copiado sin modificar de `sources/liva_37_1992/2026/BOE-A-1992-28740.md` (norma
`LIVA_37_1992` del `sources/MANIFEST.json`, `BOE-A-1992-28740`, commit
`0867881142a53c353d9a33b19995bfa3eec1d349`, líneas 5813 a 5855) y de
`sources/liva_37_1992/2026/BOE-A-1992-28925.md` (norma `RIVA_1624_1992`, `BOE-A-1992-28925`, commit
`4e90a689cede4a4fd9acced448678cc731698503`, líneas 2542 a 2568).

Las notas de consolidación del BOE se transcriben sin el `>` inicial, que en Catala es una directiva
de módulo y no una cita: van como notas del texto fijado y no como prosa del precepto. La primera nota
del extracto de la LIVA cierra el artículo inmediatamente anterior del texto consolidado y se copia en
el orden en que aparece en `sources/`, antes del encabezado del artículo 163 decies.

## 1. Artículos 163 decies, 163 undecies y 163 duodecies de la LIVA

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

###### Artículo 163 decies. Requisitos subjetivos de aplicación.

Uno. Podrán aplicar el régimen especial del criterio de caja los sujetos pasivos del Impuesto cuyo volumen de operaciones durante el año natural anterior no haya superado los 2.000.000 de euros.

Dos. Cuando el sujeto pasivo hubiera iniciado la realización de actividades empresariales o profesionales en el año natural anterior, el importe del volumen de operaciones deberá elevarse al año.

Tres. Cuando el sujeto pasivo no hubiera iniciado la realización de actividades empresariales o profesionales en el año natural anterior, podrá aplicar este régimen especial en el año natural en curso.

Cuatro. A efectos de determinar el volumen de operaciones efectuadas por el sujeto pasivo referido en los apartados anteriores, las mismas se entenderán realizadas cuando se produzca o, en su caso, se hubiera producido el devengo del Impuesto sobre el Valor Añadido, si a las operaciones no les hubiera sido de aplicación el régimen especial del criterio de caja.

Cinco. Quedarán excluidos del régimen de caja los sujetos pasivos cuyos cobros en efectivo respecto de un mismo destinatario durante el año natural superen la cuantía que se determine reglamentariamente.

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

###### Artículo 163 undecies. Condiciones para la aplicación del régimen especial del criterio de caja.

El régimen especial del criterio de caja podrá aplicarse por los sujetos pasivos que cumplan los requisitos establecidos en el artículo anterior y opten por su aplicación en los términos que se establezcan reglamentariamente. La opción se entenderá prorrogada salvo renuncia, que se efectuará en las condiciones que reglamentariamente se establezcan. Esta renuncia tendrá una validez mínima de 3 años.

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

###### Artículo 163 duodecies. Requisitos objetivos de aplicación.

Uno. El régimen especial del criterio de caja podrá aplicarse por los sujetos pasivos a que se refiere el artículo 163 decies a las operaciones que se entiendan realizadas en el territorio de aplicación del Impuesto.

El régimen especial del criterio de caja se referirá a todas las operaciones realizadas por el sujeto pasivo sin perjuicio de lo establecido en el apartado siguiente de este artículo.

Dos. Quedan excluidas del régimen especial del criterio de caja las siguientes operaciones:

a) Las acogidas a los regímenes especiales simplificado, de la agricultura, ganadería y pesca, del recargo de equivalencia, del oro de inversión, aplicable a los servicios prestados por vía electrónica y del grupo de entidades.

b) Las entregas de bienes exentas a las que se refieren los artículos 21, 22, 23, 24 y 25 de esta Ley.

c) Las adquisiciones intracomunitarias de bienes.

d) Aquellas en las que el sujeto pasivo del Impuesto sea el empresario o profesional para quien se realiza la operación de conformidad con los números 2.º, 3.º y 4.º del apartado uno del artículo 84 de esta Ley.

e) Las importaciones y las operaciones asimiladas a las importaciones.

f) Aquellas a las que se refieren los artículos 9.1.º y 12 de esta Ley.

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

## 2. Artículos 61 septies a 61 nonies del RIVA

###### Artículo 61 septies. Opción por la aplicación del régimen especial del criterio de caja.

1\. La opción a que se refiere el artículo 163 undecies de la Ley del Impuesto deberá ejercitarse al tiempo de presentar la declaración de comienzo de la actividad, o bien, durante el mes de diciembre anterior al inicio del año natural en el que deba surtir efecto, entendiéndose prorrogada para los años siguientes en tanto no se produzca la renuncia al mismo o la exclusión de este régimen.

2\. La opción deberá referirse a todas las operaciones realizadas por el sujeto pasivo que no se encuentren excluidas del régimen especial conforme a lo establecido en el apartado dos del artículo 163 duodecies de la Ley del Impuesto.

<small>Se añade por el art. 1.21 del Real Decreto 828/2013, de 25 de octubre. [Ref. BOE-A-2013-11216](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-11216).</small>

###### Artículo 61 octies. Renuncia a la aplicación del régimen especial del criterio de caja.

La renuncia al régimen especial se ejercitará mediante comunicación al órgano competente de la Agencia Estatal de Administración Tributaria, mediante presentación de la correspondiente declaración censal y se deberá formular en el mes de diciembre anterior al inicio del año natural en el que deba surtir efecto.

La renuncia tendrá efectos para un periodo mínimo de tres años.

<small>Se añade por el art. 1.21 del Real Decreto 828/2013, de 25 de octubre. [Ref. BOE-A-2013-11216](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-11216).</small>

###### Artículo 61 nonies. Exclusión del régimen especial del criterio de caja.

Los sujetos pasivos que hayan optado por la aplicación de este régimen especial quedarán excluidos del mismo cuando su volumen de operaciones durante el año natural haya superado los 2.000.000 euros.

Cuando el sujeto pasivo hubiera iniciado la realización de actividades empresariales o profesionales en el año natural, dicho importe se elevará al año.

Quedarán excluidos del régimen especial del criterio de caja los sujetos pasivos cuyos cobros en efectivo respecto de un mismo destinatario durante el año natural supere la cuantía de 100.000 euros.

La exclusión producirá efecto en el año inmediato posterior a aquel en que se produzcan las circunstancias que determinen la misma. Los sujetos pasivos excluidos por estas causas que no superen los citados límites en ejercicios sucesivos podrán optar nuevamente a la aplicación del régimen especial en los términos señalados en el artículo 61 septies de este Reglamento.

<small>Se añade por el art. 1.21 del Real Decreto 828/2013, de 25 de octubre. [Ref. BOE-A-2013-11216](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-11216).</small>

## 3. Los dos `scope` del ticket

La `catala-metadata` congelada por el Planner (`docs/wave4_backlog/iva_regimenes.json`, ticket
`W4-IVR-08`, huella `b3c44739d9c0eec872d0538ab96733e06c57ddce0411ade88561c9056ed6be70`) fija las dos
enumeraciones de exclusiones, los dos `scope` obligatorios y sus entradas. Se pega completa y sin
cambios.

**La vertiente subjetiva (`IvaCashBasisApplicability`).** El artículo 163 undecies hace de la opción un
requisito de la aplicación del régimen —«podrá aplicarse por los sujetos pasivos que cumplan los
requisitos establecidos en el artículo anterior y opten por su aplicación»— y presume la prórroga salvo
renuncia; el artículo 163 decies y el artículo 61 nonies del Reglamento añaden las circunstancias que
excluyen al sujeto pasivo. La renuncia y las causas de exclusión pueden concurrir sobre el mismo sujeto
pasivo, así que se encadenan con `label` y `exception`: la opción es la regla general, la renuncia es su
excepción (artículo 163 undecies, «La opción se entenderá prorrogada salvo renuncia», y artículo 61
octies del Reglamento) y las causas de exclusión son excepción de la renuncia. Ninguna de las dos se
silencia con una condición negativa (`AGENTS.md` §1.2).

La lista `exclusion_causes` publica todas las circunstancias que concurren, en el orden de la
enumeración congelada —volumen de operaciones, cobros en efectivo y falta de opción vigente—, porque una
causa que produce `applicable` falso tiene que estar en la lista: el `scope` no publica la lista vacía
cuando el régimen no se aplica (ADR 027 §3.2).

Los dos importes del precepto entran como `internal` en `money`: 2.000.000 de euros (artículo 163
decies.uno, y artículo 61 nonies, párrafo primero, del Reglamento) y 100.000 euros de cobros en efectivo
de un mismo destinatario (artículo 163 decies.cinco, concretado por el artículo 61 nonies, párrafo
tercero, del Reglamento). El texto dice «no haya superado», «superen» y «haya superado», de modo que las
tres comparaciones son estrictas: el importe exacto del umbral no excluye. El `scope` solo compara y
clasifica —no calcula ninguna magnitud compuesta—, así que la regla de redondeo único (ADR 003 §3.d) no
se activa y los umbrales se comparan en `money`, que es como los fija la ley (ADR 003 §3.b).

El período mínimo de tres años de la renuncia (artículo 163 undecies y artículo 61 octies, párrafo
segundo, del Reglamento) es una constante literal del precepto y se publica como `internal`
`renunciation_minimum_years`; el plazo y la forma reglamentarios no se calculan, de modo que la constante
no contribuye a ninguna salida y `clerk typecheck` avisa de que está sin usar: el aviso es deliberado,
porque la spec congelada declara el campo y su valor es el que el precepto escribe.

**La vertiente objetiva (`IvaCashBasisObjectiveScope`).** El artículo 163 duodecies.uno limita el régimen
a «las operaciones que se entiendan realizadas en el territorio de aplicación del Impuesto» y lo extiende
a «todas las operaciones realizadas por el sujeto pasivo sin perjuicio de lo establecido en el apartado
siguiente»; el apartado dos enumera las seis operaciones excluidas. La regla general es el territorio y
la exclusión objetiva es su excepción, con `label` y `exception`: `Absent` en `operation_exclusion`
significa que no concurre ninguna de las seis letras y que la operación queda cubierta.

```catala-metadata
declaration enumeration IvaCashBasisExclusionCause:
  # Art. 163 decies y RIVA 61 nonies: causas de exclusión del criterio de caja.
  # `NoOptionForTheRegime` recoge las dos formas de no tener opción vigente del art. 163
  # undecies —no haber optado y haber renunciado—, de modo que `applicable` nunca es falso
  # con la lista vacía (ADR 027 §3).
  -- PriorYearOperationsVolumeExceeded
  -- CashCollectionsFromTheSameRecipientExceeded
  -- NoOptionForTheRegime

declaration scope IvaCashBasisApplicability:
  # Art. 163 decies y undecies; RIVA 61 septies a 61 nonies.
  input prior_year_operations_volume content money
  input activity_started_in_the_prior_year content boolean
  input activity_not_started_before_the_current_year content boolean
  input cash_collections_from_the_same_recipient content money
  input opted_for_the_regime content boolean
  input renounced_the_regime content boolean
  internal operations_volume_limit content money
  internal cash_collections_limit content money
  internal renunciation_minimum_years content integer
  output exclusion_causes content list of IvaCashBasisExclusionCause
  output applicable content boolean

declaration enumeration IvaCashBasisOperationExclusion:
  # Art. 163 duodecies.dos: operaciones excluidas del criterio de caja.
  -- OperationUnderAnotherSpecialRegime
  -- ExemptDeliveryOfGoodsUnderArticles21To25
  -- IntraCommunityAcquisition
  -- OperationWhereTheRecipientIsTheTaxablePerson
  -- ImportationOrOperationAssimilatedToAnImportation
  -- OperationUnderArticle9OneOrArticle12

declaration scope IvaCashBasisObjectiveScope:
  # Art. 163 duodecies: operaciones cubiertas por el régimen.
  input operation_performed_in_the_application_territory content boolean
  input operation_exclusion content optional of IvaCashBasisOperationExclusion
  output operation_covered_by_the_regime content boolean
```

```catala
scope IvaCashBasisApplicability:
  # Contrato del llamador (art. 163 decies.uno y cuatro): «cuyo volumen de operaciones durante el año
  # natural anterior», entendidas realizadas cuando se produzca el devengo del Impuesto sobre el Valor
  # Añadido si a las operaciones no les hubiera sido de aplicación el régimen especial del criterio de
  # caja, y elevado al año cuando la actividad se inició en ese año (apartado dos).
  # -- prior_year_operations_volume: volumen de operaciones del año natural anterior, ya elevado al
  #    año.

  # Contrato del llamador (art. 163 decies.dos): el sujeto pasivo inició la actividad en el año natural
  # anterior. La elevación al año la hace el llamador (ADR 015 §3), así que la entrada no tiene efecto
  # observable en el `scope` y el aviso «Unused variable» de `clerk typecheck` es deliberado.
  # -- activity_started_in_the_prior_year: la actividad se inició en el año natural anterior.

  # Contrato del llamador (art. 163 decies.tres): el sujeto pasivo no había iniciado actividad antes del
  # año en curso. El apartado tres suspende la comparación de volumen del apartado uno, que mide un año
  # en el que el sujeto no tenía actividad: entregar un volumen en ese supuesto es una combinación de
  # dominio y espera la lista vacía con `applicable` verdadero (ADR 027 §3.2).
  # -- activity_not_started_before_the_current_year: sin actividad antes del año natural en curso.

  # Contrato del llamador (art. 163 decies.cinco): «cobros en efectivo respecto de un mismo
  # destinatario durante el año natural», con la cuantía que concreta el art. 61 nonies, párrafo
  # tercero, del Reglamento.
  # -- cash_collections_from_the_same_recipient: cobros en efectivo de un mismo destinatario en el año
  #    natural.

  # Contrato del llamador (art. 163 undecies y art. 61 septies.1 del Reglamento): la opción se ejerce al
  # presentar la declaración de comienzo de la actividad o en el mes de diciembre anterior al inicio del
  # año natural en el que deba surtir efecto.
  # -- opted_for_the_regime: hay opción vigente por el régimen especial del criterio de caja.

  # Contrato del llamador (art. 163 undecies y art. 61 octies del Reglamento): la renuncia se comunica en
  # la declaración censal de diciembre y tiene efectos para un periodo mínimo de tres años.
  # -- renounced_the_regime: se ha renunciado al régimen en las condiciones reglamentarias.

  # Art. 163 decies.uno: «los 2.000.000 de euros»; art. 61 nonies, párrafo primero, del Reglamento: «los
  # 2.000.000 euros». Importe legal en `money`, comparado en `money` y sin porcentaje (ADR 003 §3.b).
  definition operations_volume_limit equals $2,000,000.00

  # Art. 163 decies.cinco remite a «la cuantía que se determine reglamentariamente» y el art. 61 nonies,
  # párrafo tercero, del Reglamento la fija en «la cuantía de 100.000 euros».
  definition cash_collections_limit equals $100,000.00

  # Art. 163 undecies: «Esta renuncia tendrá una validez mínima de 3 años»; art. 61 octies, párrafo
  # segundo, del Reglamento: «un periodo mínimo de tres años».
  definition renunciation_minimum_years equals 3

  # Art. 163 decies.uno y cinco y art. 61 nonies del Reglamento: causas de exclusión que concurren, en el
  # orden de la enumeración congelada. Las tres comparaciones son estrictas, porque el precepto dice «no
  # haya superado», «superen» y «haya superado»: el importe exacto del umbral no excluye.
  definition exclusion_causes equals
    # Art. 163 decies.uno y art. 61 nonies, párrafo primero, del Reglamento: el volumen del año natural
    # anterior «no haya superado» los 2.000.000 de euros. El apartado tres suspende la comparación
    # cuando el sujeto pasivo no había iniciado actividad antes del año en curso (ADR 027 §3.2).
    (if prior_year_operations_volume > operations_volume_limit
        and not (activity_not_started_before_the_current_year)
     then [PriorYearOperationsVolumeExceeded]
     else [])
    ++
    # Art. 163 decies.cinco y art. 61 nonies, párrafo tercero, del Reglamento: cobros en efectivo de un
    # mismo destinatario que «supere la cuantía de 100.000 euros».
    (if cash_collections_from_the_same_recipient > cash_collections_limit
     then [CashCollectionsFromTheSameRecipientExceeded]
     else [])
    ++
    # Art. 163 undecies: sin opción vigente no hay régimen. `NoOptionForTheRegime` recoge las dos formas
    # de no tenerla —no haber optado y haber renunciado—, de modo que `applicable` nunca es falso con la
    # lista vacía (ADR 027 §3.2).
    (if not (opted_for_the_regime) or renounced_the_regime
     then [NoOptionForTheRegime]
     else [])

  # Art. 163 undecies: «podrá aplicarse por los sujetos pasivos que cumplan los requisitos establecidos
  # en el artículo anterior y opten por su aplicación». La opción es la regla general de aplicación del
  # régimen.
  label option_for_the_regime_art_163_undecies
  definition applicable equals
    opted_for_the_regime

  # Art. 163 undecies, «La opción se entenderá prorrogada salvo renuncia», y art. 61 octies del
  # Reglamento: la renuncia destruye la prórroga y deja el régimen sin opción vigente. Es excepción de la
  # regla general y no su hermana.
  label renunciation_art_163_undecies_and_art_61_octies_riva
  exception option_for_the_regime_art_163_undecies
  definition applicable
  under condition renounced_the_regime
  consequence equals false

  # Art. 163 decies.uno y cinco y art. 61 nonies del Reglamento: cualquier causa de exclusión deja fuera
  # del régimen al sujeto pasivo. Encadenada a la renuncia, porque las dos pueden concurrir sobre el
  # mismo sujeto pasivo y las dos llevan al mismo resultado.
  label exclusion_causes_art_163_decies_and_art_61_nonies_riva
  exception renunciation_art_163_undecies_and_art_61_octies_riva
  definition applicable
  under condition (number of exclusion_causes) > 0
  consequence equals false
```

```catala
scope IvaCashBasisObjectiveScope:
  # Contrato del llamador (art. 163 duodecies.uno): «las operaciones que se entiendan realizadas en el
  # territorio de aplicación del Impuesto».
  # -- operation_performed_in_the_application_territory: la operación se entiende realizada en el
  #    territorio de aplicación del Impuesto.

  # Contrato del llamador (art. 163 duodecies.dos, letras a) a f)): la exclusión objetiva que concurra,
  # si alguna. `Absent` significa que no concurre ninguna de las seis letras y que la operación no está
  # excluida por el apartado dos.
  # -- operation_exclusion: la exclusión objetiva del apartado dos, o `Absent` si no hay ninguna.

  # Art. 163 duodecies.uno: el régimen «podrá aplicarse … a las operaciones que se entiendan realizadas
  # en el territorio de aplicación del Impuesto» y «se referirá a todas las operaciones realizadas por
  # el sujeto pasivo».
  label operations_performed_in_the_application_territory_art_163_duodecies_uno
  definition operation_covered_by_the_regime equals
    operation_performed_in_the_application_territory

  # Art. 163 duodecies.uno, segunda frase, «sin perjuicio de lo establecido en el apartado siguiente», y
  # apartado dos: las seis letras excluyen la operación del régimen. `Absent` no excluye nada, de modo
  # que la variante tiene que estar presente para que la operación salga del ámbito.
  label operations_excluded_art_163_duodecies_dos
  exception operations_performed_in_the_application_territory_art_163_duodecies_uno
  definition operation_covered_by_the_regime
  under condition
    (match operation_exclusion with pattern
     -- Absent: false
     -- Present content exclusion: true)
  consequence equals false
```

## 4. Decisiones de modelado

1. **La opción es la regla general y la renuncia su excepción (ADR 027 §3.2).** El artículo 163 undecies
   exige «opten por su aplicación» y presume la prórroga «salvo renuncia», así que la renuncia no se
   modela como una condición negativa de la regla general sino como excepción con `label` y `exception`.
   Las causas de exclusión se encadenan a la renuncia porque las dos pueden concurrir sobre el mismo
   sujeto pasivo y las dos llevan al mismo resultado (`AGENTS.md` §1.2).

2. **`NoOptionForTheRegime` recoge las dos formas de no tener opción vigente.** No haber optado nunca y
   haber renunciado comparten el mismo efecto sobre `applicable`, y la lista del contrato tiene una sola
   variante para ese género; el llamador los distingue con `opted_for_the_regime` y
   `renounced_the_regime` (ADR 027 §3.2). Por eso la tercera rama de `exclusion_causes` es
   `not (opted_for_the_regime) or renounced_the_regime` y `applicable` nunca queda falso con la lista
   vacía.

3. **El apartado tres del artículo 163 decies suspende la comparación del apartado uno (ADR 027 §3.2).**
   El apartado uno mide el volumen «durante el año natural anterior» y el apartado tres permite aplicar
   el régimen «en el año natural en curso» a quien no había iniciado actividad en ese año anterior: la
   comparación de los 2.000.000 de euros no tiene año sobre el que operar. La combinación de
   `activity_not_started_before_the_current_year` con un volumen cualquiera es de dominio —un alta a
   mitad de año puede traer un volumen— y el `scope` responde por el apartado tres, con la lista vacía y
   `applicable` verdadero. La suspensión alcanza solo al volumen del apartado uno; los cobros en efectivo
   son una exclusión del apartado cinco y no dependen de cuándo se inició la actividad.

4. **`activity_started_in_the_prior_year` no tiene efecto observable.** La elevación al año del volumen
   del apartado dos la hace el llamador, porque la regla de elevación no está en el texto fijado (ADR 015
   §3); la entrada se declara porque la spec congelada la fija y `clerk typecheck` avisa de que no
   contribuye a ninguna salida. El aviso es deliberado y no se silencia con una condición constante.

5. **Las seis exclusiones objetivas entran como `optional`.** El artículo 163 duodecies.dos enumera las
   operaciones excluidas y el contrato congelado da una sola entrada opcional para la lista: `Present`
   saca la operación del régimen y `Absent` significa que no concurre ninguna de las seis letras, de modo
   que la operación queda cubierta si se realiza en el territorio de aplicación del Impuesto. El
   llamador elige la variante que corresponda a la operación (ADR 027 §1.2 usa el mismo recurso para el
   ámbito del artículo 126.dos).

6. **Las dos cuantías son constantes internas porque el Reglamento está en `sources/` (ADR 015).** El
   artículo 163 decies.cinco remite a «la cuantía que se determine reglamentariamente» y el artículo 61
   nonies, párrafo tercero, del Reglamento la fija en 100.000 euros; el artículo 61 nonies, párrafo
   primero, repite los 2.000.000 de euros del artículo 163 decies.uno. Al estar el Reglamento fijado, las
   dos cifras se modelan como importes legales y no como entradas del llamador.

7. **Hechos del llamador que el texto fijado no calcula.** La fecha y la forma de la opción (artículo 61
   septies del Reglamento), la de la renuncia (artículo 61 octies), los efectos de la exclusión en el año
   inmediato posterior y la nueva opción de quien deja de superar los límites (artículo 61 nonies, párrafo
   último), y el cómputo del volumen por el devengo del Impuesto (artículo 163 decies.cuatro) entran como
   datos del llamador y no se reconstruyen (ADR 003 §4.2 y §4.4).

8. **Sin redondeo, sin divisores y sin suelo.** El `scope` no multiplica ni divide ningún importe: compara
   dos magnitudes en `money` con dos constantes en `money` y publica una lista de causas y dos booleanos.
   La regla de redondeo único (ADR 003 §3.d) no tiene cadena que ordenar, no hay denominador que blindar
   (ADR 003 §3.e.2) y no hay ninguna deducción en cuota a la que aplicar el suelo `$0` (ADR 003 §4.1). Un
   volumen de operaciones o unos cobros negativos —dato fuera del dominio de la ley— no superan ningún
   umbral y no generan causa de exclusión; el `scope` no los corrige ni inventa un resultado.
