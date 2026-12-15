> Module Isd_madrid_relationship_assimilation
> Using Isd_state_tariff_and_tax

# W5-ISD-MD-01 — Asimilación madrileña de los grupos de parentesco: uniones de hecho inscritas y menores en tutela o acogimiento

El art. 26 del Decreto Legislativo 1/2010, de 17 de marzo, por el que se aprueba el texto refundido
de las disposiciones legales de la Comunidad de Madrid en materia de tributos cedidos por el Estado,
es una norma de encuadramiento y no de cuantía: dice qué grupo de parentesco se aplica «a efectos de
la aplicación de lo dispuesto en este capítulo». No crea grupos ni reducciones propias y no altera el
hecho imponible ni el sujeto pasivo: reasigna el grupo del art. 20.2.a) de la Ley 29/1987 con el que
el donatario entra en el capítulo III madrileño, y de esa reasignación dependen las reducciones de los
arts. 22 y 22 bis, la tabla de coeficientes del art. 24 y las bonificaciones del art. 25.2
(`ADR 021` §1 y §2).

El *scope* `IsdMadridRelationshipAssimilation` recibe el encuadramiento ya acreditado
(`relationship_group`), los dos hechos del art. 26 (`registered_de_fact_union_with_donor` y
`minor_under_guardianship_or_foster_care`) y la edad cumplida del donatario
(`donee_completed_age`), y publica el grupo efectivo (`effective_relationship_group`) con el que
opera el capítulo y si la asimilación se aplicó (`assimilation_applied`). El grupo no se deduce
aquí: el parentesco es un hecho del llamador (`ADR 012` §8). Los módulos madrileños de reducciones,
tarifa y bonificaciones consumen esas dos salidas y no el grupo en bruto (`ADR 021` §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md` (norma
`CCAA_MADRID` del `sources/MANIFEST.json`, commit
`3541f55f01fc55603cde3709eb2757139a51af09`) y de `sources/isd_29_1987/2026/BOE-A-1987-28141.md`
(Ley 29/1987, de 18 de diciembre, commit `ecc4d995586c21893790b4a1b83594d88cdb9b58`). Las dos
modificaciones del art. 26 tienen efectos desde el 1 de enero de 2023 y son anteriores al ejercicio,
de modo que la redacción transcrita es la vigente en 2026 y no hay redacción posterior que excluir
(`ADR 021` §1).

## Artículo 26. Uniones de hecho y menores acogidos y tutelados.

1\. Uniones de hecho y menores acogidos y tutelados.

1\. A efectos de la aplicación de lo dispuesto en este capítulo, se asimilarán a cónyuges los miembros de uniones de hecho que cumplan los requisitos establecidos en la Ley 11/2001, de 19 de diciembre, de Uniones de Hecho de la Comunidad de Madrid y se encuentren inscritas en el Registro de Uniones de Hecho de la Comunidad de Madrid o en registros análogos existentes en otras Administraciones públicas, dentro o fuera del ámbito español.

2\. Asimismo, se asimilan a descendientes y adoptados a los menores vinculados al transmitente por razón de tutela o acogimiento familiar en los términos previstos en la legislación civil aplicable.

- <small>Se modifica, con efectos desde el 1 de enero de 2023, por la disposición final 3 de la Ley 15/2023, de 27 de diciembre. [Ref. BOE-A-2024-10765](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-10765)</small>

- <small>Se modifica, con efectos desde el 1 de enero de 2023, por el art. único.10 de la Ley 3/2023, de 16 de marzo. [Ref. BOE-A-2023-14346](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-14346)</small>

## Artículo 20.2.a) de la Ley 29/1987. Grupos de parentesco.

a) La que corresponda de las incluidas en los grupos siguientes:

Grupo I: adquisiciones por descendientes y adoptados menores de veintiún años, 15.956,87 euros, más 3.990,72 euros por cada año menos de veintiuno que tenga el causahabiente, sin que la reducción pueda exceder de 47.858,59 euros.

Grupo II: adquisiciones por descendientes y adoptados de veintiuno o más años, cónyuges, ascendientes y adoptantes, 15.956,87 euros.

Grupo III: adquisiciones por colaterales de segundo y tercer grado, ascendientes y descendientes por afinidad, 7.993,46 euros.

Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.

## El `scope` del ticket

La `catala-metadata` es la spec congelada por el Planner
(`docs/wave5_backlog/isd_donaciones_madrid.json`, ticket `W5-ISD-MD-01`, huella
`b811c289a31bbcea81d6847301087e481133fd8743038171138e41e7cf03cd3a`) y se reproduce aquí completa y
sin cambios.

```catala-metadata
# Art. 26 del Decreto Legislativo 1/2010 (Madrid): uniones de hecho y menores acogidos o
# tutelados. La asimilación no crea un grupo nuevo: reasigna el grupo del art. 20.2.a) de la
# Ley 29/1987 con el que el donatario entra en el capítulo III madrileño, y alimenta tanto las
# reducciones de los arts. 22 y 22 bis como la tabla de coeficientes del art. 24.
declaration scope IsdMadridRelationshipAssimilation:
  # Art. 26.1: «se asimilarán a cónyuges los miembros de uniones de hecho que cumplan los
  # requisitos establecidos en la Ley 11/2001, de 19 de diciembre, de Uniones de Hecho de la
  # Comunidad de Madrid y se encuentren inscritas en el Registro de Uniones de Hecho de la
  # Comunidad de Madrid o en registros análogos existentes en otras Administraciones públicas».
  input registered_de_fact_union_with_donor content boolean
  # Art. 26.2: «se asimilan a descendientes y adoptados a los menores vinculados al transmitente
  # por razón de tutela o acogimiento familiar en los términos previstos en la legislación civil
  # aplicable».
  input minor_under_guardianship_or_foster_care content boolean
  # Art. 20.2.a) de la Ley 29/1987: el grupo I alcanza a los descendientes y adoptados menores de
  # veintiún años y el grupo II a los de veintiuno o más; la edad cumplida del donatario a la
  # fecha de la donación es un dato del llamador (ADR 002).
  input donee_completed_age content integer
  # Art. 20.2.a) de la Ley 29/1987: encuadramiento que resulta del parentesco acreditado antes de
  # la asimilación del art. 26. Es un hecho del llamador y el *scope* no lo deduce (ADR 012 §8).
  input relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  internal assimilated_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output effective_relationship_group content Isd_state_tariff_and_tax.IsdRelationshipGroup
  output assimilation_applied content boolean
```

```catala
scope IsdMadridRelationshipAssimilation:
  # Art. 20.2.a) de la Ley 29/1987: el colectivo «descendientes y adoptados» se parte en dos por la
  # edad del adquirente. «Menores de veintiún años» (grupo I) es `completed_age < 21` y «de veintiuno
  # o más años» (grupo II) es el complemento exacto, `completed_age >= 21` (ADR 002).
  definition assimilated_group equals
    if donee_completed_age < 21 then GroupI
    else GroupII

  # Art. 26, sin asimilación: el grupo es el que acredita el parentesco del art. 20.2.a). Es la regla
  # base de la que cuelgan las dos asimilaciones del artículo.
  label no_assimilation_rule_art_26
  definition effective_relationship_group equals relationship_group

  # Art. 26.2: «se asimilan a descendientes y adoptados a los menores vinculados al transmitente por
  # razón de tutela o acogimiento familiar en los términos previstos en la legislación civil
  # aplicable». La asimilación es al colectivo, no a un grupo fijo: el grupo lo deciden la edad
  # cumplida y las dos ramas del art. 20.2.a) (ADR 021 §2, precisión 1).
  label guardianship_or_foster_care_assimilation_art_26_2
  exception no_assimilation_rule_art_26
  definition effective_relationship_group
  under condition minor_under_guardianship_or_foster_care
  consequence equals assimilated_group

  # Art. 26.1: «se asimilarán a cónyuges los miembros de uniones de hecho que cumplan los requisitos
  # establecidos en la Ley 11/2001 [...] y se encuentren inscritas en el Registro de Uniones de Hecho
  # [...] o en registros análogos». Los cónyuges son grupo II del art. 20.2.a) sin atender a la edad,
  # así que esta asimilación sí fija un grupo. Se encadena como excepción de la del apartado 2 —y no
  # como hermana suya— para que la concurrencia de las dos no produzca un `Conflict`: la tutela o el
  # acogimiento familiar exigen un vínculo de minoría con el transmitente que la unión de hecho
  # inscrita con él excluye, y en el supuesto degenerado manda el apartado que el artículo enuncia
  # primero (AGENTS.md §1.2).
  label de_fact_union_assimilation_art_26_1
  exception guardianship_or_foster_care_assimilation_art_26_2
  definition effective_relationship_group
  under condition registered_de_fact_union_with_donor
  consequence equals GroupII

  # Art. 26: la asimilación se aplica cuando concurre alguna de las dos circunstancias del artículo.
  definition assimilation_applied equals
    registered_de_fact_union_with_donor or minor_under_guardianship_or_foster_care
```

## Notas de modelado

1. **La asimilación es al colectivo, no a un grupo concreto (`ADR 021` §2).** El art. 26.1 asimila a
   «cónyuges», que el art. 20.2.a) sitúa en el grupo II sin mirar la edad. El art. 26.2 asimila a
   «descendientes y adoptados», colectivo que el art. 20.2.a) parte en dos por la edad cumplida del
   adquirente: grupo I mientras no se cumplen los veintiún años y grupo II desde ahí. Por eso el
   *scope* recibe `donee_completed_age` y no puede devolver un grupo fijo para los menores en tutela
   o acogimiento. «Menores de veintiún años» es `completed_age < 21` y «de veintiuno o más años» es
   `completed_age >= 21`, las dos lecturas complementarias que fija `ADR 002`.

2. **El parentesco bruto entra como hecho del llamador.** `relationship_group` es el encuadramiento
   que resulta del parentesco acreditado antes de la asimilación y el *scope* no lo deduce: los
   vínculos de hecho y la tutela se acreditan con la inscripción registral y con la resolución civil,
   no con los datos del impuesto (`ADR 012` §8). Sin asimilación, el grupo efectivo es ese mismo
   grupo y `assimilation_applied` es `false`.

3. **Las dos asimilaciones se encadenan como excepciones, no como hermanas.** El art. 26.1 prevalece
   sobre el art. 26.2 cuando las dos circunstancias concurren, para que la regla no dependa del orden
   de las condiciones ni produzca un `Conflict` que el texto no autoriza (`AGENTS.md` §1.2). El
   supuesto es degenerado —quien está en una unión de hecho inscrita con el transmitente no es, en
   los términos de la legislación civil, un menor vinculado a él por tutela o acogimiento familiar— y
   el módulo lo resuelve por el apartado que el artículo enuncia primero. La asimilación a cónyuges
   lleva al grupo II aunque el parentesco bruto sea un colateral de cuarto grado o un extraño.

4. **No hay aritmética de importes y no hay redondeo.** El módulo reasigna una enumeración y publica
   un booleano: la única comparación numérica es la edad, que llega como entero ya calculado con
   `Fiscal_types.CompletedAge` (`ADR 002`) y no se redondea. No hay `money` intermedio, ni producto,
   ni división, ni suelo de `$0` que aplicar (`ADR 003` §3.d no llega a actuar).

5. **La numeración duplicada del art. 26.1 se transcribe tal cual.** El texto consolidado encabeza el
   artículo con «1. Uniones de hecho y menores acogidos y tutelados» y repite «1.» en el párrafo
   siguiente; el Planner no enmienda el BOE y el Coder tampoco (`AGENTS.md` §1.1, `ADR 021` §2,
   precisión 3).

6. **Alcance.** El módulo no modela ninguna otra asimilación: las uniones de hecho no inscritas, el
   acogimiento de personas mayores y los parentescos por afinidad se quedan con el grupo que el
   llamador acredite. Tampoco calcula las reducciones ni los coeficientes que consumen el grupo
   efectivo: son los tickets `W5-ISD-MD-02` a `W5-ISD-MD-05`.
