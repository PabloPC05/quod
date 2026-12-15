> Using Isd_madrid_relationship_assimilation
> Using Isd_state_tariff_and_tax

# Tests (Oracle) — W5-ISD-MD-01 Asimilación madrileña de los grupos de parentesco: uniones de hecho inscritas y menores en tutela o acogimiento

Oracle ciego del ticket `W5-ISD-MD-01` (art. 26 del Decreto Legislativo 1/2010 de la Comunidad de
Madrid, en su remisión a los grupos del art. 20.2.a) de la Ley 29/1987). Los valores esperados de
este fichero están deducidos **a mano** del texto fijado, con el razonamiento escrito junto a cada
caso, y no proceden de ninguna ejecución del módulo (`AGENTS.md` §2, regla 2, y §5.2). Si un caso
falla, el hallazgo es que el módulo o la spec están mal: se escala con el cierre JSON, no se ajusta
el caso.

Texto fijado: `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md` (BOCM-m-2010-90068, commit
3541f55f01fc55603cde3709eb2757139a51af09) [CCAA_MADRID]; grupos de parentesco en
`sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
ecc4d995586c21893790b4a1b83594d88cdb9b58) [ISD_29_1987]. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave5_backlog/isd_donaciones_madrid.json`, con huella
`b811c289a31bbcea81d6847301087e481133fd8743038171138e41e7cf03cd3a`.

## 0. Convenciones que fijan los valores esperados

- **El art. 26 no hace aritmética.** Reasigna una enumeración y publica un booleano: no hay
  importes, ni porcentajes, ni divisores, ni escalas, ni listas. Por eso el ticket no declara
  `edge_classes` ni `zero_divisor_fields`, y no hay tripleta `u - 0.01 / u / u + 0.01` en dinero: el
  único umbral es la edad de veintiún años, que entra como entero ya calculado
  (`donee_completed_age`, ADR 002).
- **La asimilación es al colectivo, no a un grupo** (ADR 021 §2.1). El art. 26.1 asimila a
  «cónyuges», que el art. 20.2.a) sitúa en el grupo II sin ninguna condición de edad. El art. 26.2
  asimila a «descendientes y adoptados», colectivo que el art. 20.2.a) parte en dos por la edad del
  adquirente: grupo I en «menores de veintiún años» y grupo II en «de veintiuno o más años».
- **Frontera de los 21 años.** El límite es del tramo inferior en su literalidad: «menores de
  veintiún años» es el grupo I y «de veintiuno o más años» el grupo II. Con la edad como entero, la
  tripleta de frontera es `20` (equivalente a `u - 0.01`: el último año que aún es «menor de
  veintiuno»), `21` (equivalente a `u`: el primer año que ya es «de veintiuno o más») y `22`
  (equivalente a `u + 0.01`). No existe un punto intermedio representable: `20.99` años no es un
  valor de `integer`.
- **Extremos de la edad.** `0` (recién nacido) es el extremo inferior del umbral y solo asimila si
  concurre el vínculo del art. 26.2; la edad sola no crea descendencia. `90` cierra el extremo
  superior. Una edad negativa queda fuera del dominio del llamador (ADR 002: la edad cumplida no es
  negativa) y no se prueba aquí para no inventar una regla que el texto no tiene.
- **El grupo bruto no se conserva nunca cuando la asimilación concurre.** El art. 26 se aplica «a
  efectos de la aplicación de lo dispuesto en este capítulo», así que el grupo del art. 20.2.a) que
  el llamador acredita antes de la asimilación cede ante el grupo asimilado. Los casos con grupo
  bruto III y IV lo prueban expresamente.
- **`assimilation_applied`.** El texto no define el booleano más allá de la asimilación misma. Este
  fichero lo afirma `true` cuando concurre una condición del art. 26 y el grupo efectivo cambia, y
  `false` cuando no concurre ninguna; en los casos en que la condición concurre pero el grupo
  efectivo coincide con el bruto (por ejemplo, una unión de hecho inscrita cuyo grupo acreditado ya
  es el II) se afirma solo el grupo, porque el sentido del booleano en ese solapamiento no está
  fijado ni por el BOE ni por la spec congelada (duda abierta en el cierre del ticket).

Clases de entrada: el ticket no declara ninguna (`edge_classes: []`), porque el módulo no recibe
importes, divisores, listas ni fechas. Cuatro entradas y dos salidas, todas enumeradas en §1.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 26.1 — `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1162-1166`

```text
###### Artículo 26. Uniones de hecho y menores acogidos y tutelados.

1\. Uniones de hecho y menores acogidos y tutelados.

1\. A efectos de la aplicación de lo dispuesto en este capítulo, se asimilarán a cónyuges los miembros de uniones de hecho que cumplan los requisitos establecidos en la Ley 11/2001, de 19 de diciembre, de Uniones de Hecho de la Comunidad de Madrid y se encuentren inscritas en el Registro de Uniones de Hecho de la Comunidad de Madrid o en registros análogos existentes en otras Administraciones públicas, dentro o fuera del ámbito español.
```

### Artículo 26.2 — `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1168`

```text
2\. Asimismo, se asimilan a descendientes y adoptados a los menores vinculados al transmitente por razón de tutela o acogimiento familiar en los términos previstos en la legislación civil aplicable.
```

### Grupos del art. 20.2.a) ISD — `sources/isd_29_1987/2026/BOE-A-1987-28141.md:332-340`

```text
a) La que corresponda de las incluidas en los grupos siguientes:

Grupo I: adquisiciones por descendientes y adoptados menores de veintiún años, 15.956,87 euros, más 3.990,72 euros por cada año menos de veintiuno que tenga el causahabiente, sin que la reducción pueda exceder de 47.858,59 euros.

Grupo II: adquisiciones por descendientes y adoptados de veintiuno o más años, cónyuges, ascendientes y adoptantes, 15.956,87 euros.

Grupo III: adquisiciones por colaterales de segundo y tercer grado, ascendientes y descendientes por afinidad, 7.993,46 euros.

Grupo IV: en las adquisiciones por colaterales de cuarto grado, grados más distantes y extraños, no habrá lugar a reducción.
```

### Notas de vigencia del art. 26 — `sources/ccaa/2026/madrid/BOCM-m-2010-90068.md:1170-1172`

Notas de consolidación del BOE copiadas sin el `>` inicial, porque en un `.catala_en.md` un `>`
inicial es directiva de módulo:

```text
<small>Se modifica, con efectos desde el 1 de enero de 2023, por la disposición final 3 de la Ley 15/2023, de 27 de diciembre. [Ref. BOE-A-2024-10765](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-10765)</small>

<small>Se modifica, con efectos desde el 1 de enero de 2023, por el art. único.10 de la Ley 3/2023, de 16 de marzo. [Ref. BOE-A-2023-14346](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-14346)</small>
```

Ninguna de las dos notas introduce una redacción posterior a 2026 en el capítulo III: son las
modificaciones de 2023 que ya están incorporadas al texto fijado (ADR 021 §1).

### Interfaz probada

| Entrada | Tipo | Precepto |
| :--- | :--- | :--- |
| `registered_de_fact_union_with_donor` | `boolean` | art. 26.1: requisitos de la Ley 11/2001 e inscripción registral |
| `minor_under_guardianship_or_foster_care` | `boolean` | art. 26.2: tutela o acogimiento familiar |
| `donee_completed_age` | `integer` | art. 20.2.a) ISD: grupo I por debajo de 21 años, grupo II desde 21 |
| `relationship_group` | `IsdRelationshipGroup` | art. 20.2.a) ISD: encuadramiento previo, hecho del llamador |

| Salida | Tipo | Qué fija |
| :--- | :--- | :--- |
| `effective_relationship_group` | `IsdRelationshipGroup` | el grupo del art. 20.2.a) aplicable al capítulo III madrileño |
| `assimilation_applied` | `boolean` | si concurrió la asimilación del art. 26 |

## 2. Sin asimilación — el grupo acreditado se publica intacto

Ninguna de las dos condiciones del art. 26 concurre, así que `effective_relationship_group` es el
grupo de entrada en sus cuatro valores y `assimilation_applied` es `false`. Los dos últimos casos
fijan que **la edad no asimila por sí sola**: el art. 26.2 exige el vínculo de tutela o acogimiento,
y el art. 20.2.a) clasifica por parentesco, no por edad.

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Identity_Group_I:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Identity_Group_I:
  # Ninguna condición del art. 26: el descendiente menor de veintiún años sigue en el grupo I del
  # art. 20.2.a) y la asimilación no se aplica.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 5
  definition result.relationship_group equals GroupI
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = false
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Identity_Group_II:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Identity_Group_II:
  # Ninguna condición del art. 26: el cónyuge de cuarenta y cinco años sigue en el grupo II.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 45
  definition result.relationship_group equals GroupII
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = false
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Identity_Group_III:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Identity_Group_III:
  # Ninguna condición del art. 26: el colateral de segundo o tercer grado sigue en el grupo III.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 60
  definition result.relationship_group equals GroupIII
  assertion result.effective_relationship_group = GroupIII
  assertion result.assimilation_applied = false
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Identity_Group_IV:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Identity_Group_IV:
  # Ninguna condición del art. 26: el extraño del grupo IV sigue en el grupo IV («no habrá lugar a
  # reducción»).
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 30
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupIV
  assertion result.assimilation_applied = false
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Identity_Group_IV_Newborn:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Identity_Group_IV_Newborn:
  # Un recién nacido sin tutela ni acogimiento y sin unión de hecho con el transmitente es un
  # extraño para el art. 20.2.a): la edad de 0 años no lo convierte en descendiente del grupo I.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 0
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupIV
  assertion result.assimilation_applied = false
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Identity_Group_IV_Age_Twenty_One:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Identity_Group_IV_Age_Twenty_One:
  # El umbral de los veintiún años no basta por sí solo: sin el vínculo del art. 26.2 ni la unión
  # inscrita del art. 26.1, la edad exacta del umbral no toca el grupo IV.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 21
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupIV
  assertion result.assimilation_applied = false
```

## 3. Art. 26.1 — la unión de hecho inscrita se asimila a cónyuge y lleva al grupo II

«Se asimilarán a cónyuges los miembros de uniones de hecho que cumplan los requisitos establecidos
en la Ley 11/2001 [...] y se encuentren inscritas». El art. 20.2.a) sitúa a los cónyuges en el grupo
II sin ninguna condición de edad, así que la asimilación a cónyuge:
(I) lleva al grupo II a cualquier grupo bruto, incluido el I de un descendiente menor de veintiún
años y el III y el IV de los colaterales y extraños; (II) no mira la edad del donatario, porque el
art. 26.1 no la menciona —el reparto por edad es exclusivo del art. 26.2—. El caso de grupo II de
partida comprueba que el grupo efectivo sigue siendo el II cuando el bruto ya coincidía.

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Union_Group_III:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Union_Group_III:
  # Art. 26.1: unión de hecho inscrita con el donatario. La asimilación a cónyuge desplaza el grupo
  # III del colateral de segundo o tercer grado y lleva la adquisición al grupo II del art. 20.2.a).
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 40
  definition result.relationship_group equals GroupIII
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Union_Group_I:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Union_Group_I:
  # Art. 26.1: el miembro de la unión inscrita es descendiente menor de veintiún años (grupo I
  # bruto), pero se asimila a cónyuge y los cónyuges están en el grupo II del art. 20.2.a): el grupo
  # I no se conserva.
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 10
  definition result.relationship_group equals GroupI
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Union_Group_IV:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Union_Group_IV:
  # Art. 26.1: el extraño del grupo IV que es miembro de la unión inscrita con el donatario se
  # asimila a cónyuge y entra en el grupo II.
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 30
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Union_Age_Seventeen:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Union_Age_Seventeen:
  # Art. 26.1 sin reparto por edad: la asimilación a cónyuge lleva al grupo II aunque el donatario
  # tenga menos de veintiún años. Si el módulo aplicara el reparto del art. 26.2 a esta rama
  # devolvería el grupo I y el caso fallaría.
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 17
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Union_Group_II_Overlap:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Union_Group_II_Overlap:
  # Art. 26.1 sobre un grupo bruto que ya es el II (por ejemplo, un descendiente de veintiuno o más
  # años): el grupo efectivo es el II. Solo se afirma el grupo: cuando la asimilación concurre pero
  # no cambia el grupo, el sentido de `assimilation_applied` no está fijado por el BOE ni por la
  # spec congelada (duda abierta en el cierre del ticket).
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 50
  definition result.relationship_group equals GroupII
  assertion result.effective_relationship_group = GroupII
```

## 4. Art. 26.2 — el menor en tutela o acogimiento se asimila a descendiente y adoptado

«Se asimilan a descendientes y adoptados a los menores vinculados al transmitente por razón de
tutela o acogimiento familiar». La asimilación es al colectivo «descendientes y adoptados», que el
art. 20.2.a) parte por la edad: grupo I en «menores de veintiún años» y grupo II en «de veintiuno o
más años». La frontera se prueba en `20`, `21` y `22` años, y en los extremos `0` y `90`. Los casos
con grupo bruto III y IV prueban que la asimilación desplaza el encuadramiento previo también en
esta rama.

Nota de lectura: el art. 26.2 habla de «menores», que en la legislación civil son los menores de
edad; la spec congelada resuelve el encuadramiento con la edad cumplida y el corte de los veintiún
años del art. 20.2.a) (ADR 021 §2.1). Para un menor de edad real (menos de 18 años) las dos
lecturas coinciden en el grupo I; solo difieren en la banda de 18 a 20 años, que el texto fijado no
contempla. La duda queda abierta en el cierre del ticket.

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Age_Fifteen:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Age_Fifteen:
  # Art. 26.2: menor de quince años vinculado por tutela o acogimiento, asimilado a descendiente y,
  # por ser menor de veintiún años, en el grupo I del art. 20.2.a). El grupo IV bruto decae.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 15
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Age_Eighteen:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Age_Eighteen:
  # Art. 26.2: el menor de dieciocho años sigue siendo «menor de veintiún años» para el art.
  # 20.2.a): grupo I.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 18
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Limit_Age_20_Below:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Limit_Age_20_Below:
  # Frontera inferior del umbral de veintiún años (u - 0.01 en años enteros): veinte años cumplidos
  # todavía es «menor de veintiún años», así que el grupo es el I.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 20
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Limit_Age_21_At:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Limit_Age_21_At:
  # Frontera exacta (u): «de veintiuno o más años» es el grupo II del art. 20.2.a). El límite no se
  # queda en el grupo I: los veintiún años cumplidos dejan de ser «menor de veintiún años».
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 21
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Limit_Age_22_Above:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Limit_Age_22_Above:
  # Frontera superior (u + 0.01): veintidós años, también «de veintiuno o más», grupo II.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 22
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Age_Zero:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Age_Zero:
  # Extremo inferior de la edad: recién nacido bajo tutela o acogimiento, grupo I.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 0
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Age_Ninety:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Age_Ninety:
  # Extremo superior de la edad con el vínculo del art. 26.2: noventa años es «de veintiuno o más»,
  # grupo II. La asimilación no se desactiva por la edad, solo cambia de grupo.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 90
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Group_III_Age_Twenty:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Group_III_Age_Twenty:
  # Art. 26.2 sobre un grupo bruto III (colateral de segundo o tercer grado): el vínculo de tutela o
  # acogimiento y los veinte años llevan al grupo I, que sustituye al III.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 20
  definition result.relationship_group equals GroupIII
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Group_III_Age_Twenty_One:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Group_III_Age_Twenty_One:
  # Art. 26.2 sobre un grupo bruto III con veintiún años cumplidos: grupo II del art. 20.2.a), que
  # sustituye al III.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 21
  definition result.relationship_group equals GroupIII
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Group_I_Age_Twenty_One:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Group_I_Age_Twenty_One:
  # Grupo bruto I con veintiún años cumplidos y vínculo del art. 26.2: el grupo I exige ser «menor
  # de veintiún años», así que el encuadramiento previo se corrige al grupo II.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 21
  definition result.relationship_group equals GroupI
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Minor_Group_I_Age_Ten_Overlap:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Minor_Group_I_Age_Ten_Overlap:
  # Grupo bruto I con diez años y vínculo del art. 26.2: el grupo efectivo sigue siendo el I. Solo
  # se afirma el grupo, por la misma razón que en `Test_Isd_Madrid_Assim_Union_Group_II_Overlap`:
  # el solapamiento no cambia el resultado y el sentido del booleano en ese punto no está fijado.
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 10
  definition result.relationship_group equals GroupI
  assertion result.effective_relationship_group = GroupI
```

## 5. Concurrencia de las dos condiciones del art. 26

El texto fijado no ordena las dos asimilaciones, y la situación es ajena a su dominio: la unión de
hecho inscrita y la tutela o el acogimiento de un mismo donatario respecto del mismo transmitente no
son compatibles en la legislación civil que el art. 26.2 invoca. Por eso el caso solo afirma que la
asimilación se aplica (ambas condiciones concurren, luego el booleano es `true` bajo cualquier
lectura) y **no** afirma el grupo efectivo: podría ser el I por el art. 26.2 o el II por el art.
26.1. La duda queda abierta en el cierre del ticket.

```catala
#[test]
declaration scope Test_Isd_Madrid_Assim_Union_And_Minor_Concurrent:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_Isd_Madrid_Assim_Union_And_Minor_Concurrent:
  # Art. 26.1 y art. 26.2 concurrentes sobre el mismo donatario: la asimilación se aplica en
  # cualquiera de las dos lecturas. El grupo efectivo no se afirma porque el texto no da precedencia
  # entre las dos asimilaciones.
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 10
  definition result.relationship_group equals GroupIV
  assertion result.assimilation_applied = true
```

## 6. Resumen de casos para la auditoría *streaming*

| Caso | `union` | `minor` | edad | grupo bruto | `effective_relationship_group` | `assimilation_applied` |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| `Identity_Group_I` | false | false | 5 | I | I | false |
| `Identity_Group_II` | false | false | 45 | II | II | false |
| `Identity_Group_III` | false | false | 60 | III | III | false |
| `Identity_Group_IV` | false | false | 30 | IV | IV | false |
| `Identity_Group_IV_Newborn` | false | false | 0 | IV | IV | false |
| `Identity_Group_IV_Age_Twenty_One` | false | false | 21 | IV | IV | false |
| `Union_Group_III` | true | false | 40 | III | II | true |
| `Union_Group_I` | true | false | 10 | I | II | true |
| `Union_Group_IV` | true | false | 30 | IV | II | true |
| `Union_Age_Seventeen` | true | false | 17 | IV | II | true |
| `Union_Group_II_Overlap` | true | false | 50 | II | II | sin afirmar |
| `Minor_Age_Fifteen` | false | true | 15 | IV | I | true |
| `Minor_Age_Eighteen` | false | true | 18 | IV | I | true |
| `Limit_Age_20_Below` | false | true | 20 | IV | I | true |
| `Limit_Age_21_At` | false | true | 21 | IV | II | true |
| `Limit_Age_22_Above` | false | true | 22 | IV | II | true |
| `Minor_Age_Zero` | false | true | 0 | IV | I | true |
| `Minor_Age_Ninety` | false | true | 90 | IV | II | true |
| `Minor_Group_III_Age_Twenty` | false | true | 20 | III | I | true |
| `Minor_Group_III_Age_Twenty_One` | false | true | 21 | III | II | true |
| `Minor_Group_I_Age_Twenty_One` | false | true | 21 | I | II | true |
| `Minor_Group_I_Age_Ten_Overlap` | false | true | 10 | I | I | sin afirmar |
| `Union_And_Minor_Concurrent` | true | true | 10 | IV | sin afirmar | true |

## 7. Fuera de alcance de este fichero

- **Importes.** El art. 26 no cuantifica nada: las reducciones de los arts. 22, 22 bis y 25 y la
  tabla del art. 24 son tickets distintos (`W5-ISD-MD-02` a `W5-ISD-MD-05`) y aquí solo se prueba el
  grupo que los alimenta.
- **Requisitos de la Ley 11/2001.** El módulo recibe la unión ya cualificada e inscrita como hecho
  del llamador; la concurrencia de los requisitos de la Ley 11/2001 no se recalcula (ADR 021 §2).
- **Cómputo de la edad.** `donee_completed_age` llega calculado con `Fiscal_types.CompletedAge`
  (ADR 002): la fecha de nacimiento y el día del devengo no se prueban aquí, y por eso no hay casos
  de `boundary_dates`.
- **Edades imposibles.** Una edad negativa queda fuera del dominio del llamador (ADR 002) y no se
  prueba: el texto no da regla para ella y no se inventa (`AGENTS.md` §1.1).
