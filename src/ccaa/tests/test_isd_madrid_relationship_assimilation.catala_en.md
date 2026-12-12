> Using Isd_madrid_relationship_assimilation
> Using Isd_state_tariff_and_tax

# Tests de frontera — `Isd_madrid_relationship_assimilation` (W5-ISD-MD-01, art. 26 del Decreto Legislativo 1/2010 de Madrid)

El módulo no calcula importes: reasigna el grupo de parentesco del art. 20.2.a) de la Ley 29/1987 con
el que el donatario entra en el capítulo III madrileño. Los casos se agrupan por lo que cada uno fija:
la asimilación a cónyuges de la unión de hecho inscrita (art. 26.1), la asimilación a descendientes y
adoptados de los menores en tutela o acogimiento (art. 26.2) y su reparto entre los grupos I y II por
la edad, la frontera de los veintiún años, el grupo acreditado cuando no hay asimilación y la
concurrencia de las dos asimilaciones.

Los esperados están calculados a mano desde el texto fijado, sin ejecutar el módulo: el art. 26.1
asimila a «cónyuges» —grupo II del art. 20.2.a), sin atender a la edad— y el art. 26.2 asimila al
colectivo «descendientes y adoptados», que el art. 20.2.a) separa entre «menores de veintiún años»
(grupo I) y «de veintiuno o más años» (grupo II). La edad llega como entero de años cumplidos
(`ADR 002`), de modo que la frontera se prueba en los literales `19`, `20`, `21`, `22` y `0`: los
veinte años cumplidos siguen siendo «menor de veintiún años» y los veintiuno ya son «de veintiuno o
más años».

Como el módulo no produce ni consume importes, no hay umbrales en dinero que probar ni suelo de `$0`
que acotar; la única frontera del ticket es la de los veintiún años.

## 1. Art. 26.1 — unión de hecho inscrita, asimilada a cónyuge

```catala
# Unión de hecho inscrita en el Registro de Uniones de Hecho de la Comunidad de Madrid y donatario
# colateral de cuarto grado: el art. 26.1 lo asimila a cónyuge y el art. 20.2.a) sitúa al cónyuge en
# el grupo II, sin atender a la edad.
#[test]
declaration scope Test_W5ISDMD01_Coder_Union_De_Hecho_Inscrita_Art_26_1:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Union_De_Hecho_Inscrita_Art_26_1:
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 35
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
# El donatario ya era grupo II por el parentesco acreditado: la asimilación se aplica igual y deja el
# grupo donde estaba. Es la prueba de que `assimilation_applied` describe la circunstancia del art. 26
# y no un cambio de grupo.
#[test]
declaration scope Test_W5ISDMD01_Coder_Union_De_Hecho_Grupo_II_Acreditado_Art_26_1:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Union_De_Hecho_Grupo_II_Acreditado_Art_26_1:
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 48
  definition result.relationship_group equals GroupII
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

## 2. Art. 26.2 — menor en tutela o acogimiento familiar, asimilado a descendiente

```catala
# Menor en acogimiento familiar del transmitente que, por el parentesco acreditado, era un colateral
# de segundo grado (grupo III del art. 20.2.a). El art. 26.2 lo asimila a descendiente y, con cero
# años cumplidos, el art. 20.2.a) lo coloca en el grupo I: el punto inferior de la frontera de edad.
#[test]
declaration scope Test_W5ISDMD01_Coder_Menor_En_Acogimiento_Cero_Anios_Art_26_2:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Menor_En_Acogimiento_Cero_Anios_Art_26_2:
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 0
  definition result.relationship_group equals GroupIII
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = true
```

```catala
# Umbral de los veintiún años, literal inferior: veinte años cumplidos sigue siendo «menor de
# veintiún años» y por tanto grupo I.
#[test]
declaration scope Test_W5ISDMD01_Coder_Menor_En_Tutela_Veinte_Anios_Frontera_Art_20_2_a:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Menor_En_Tutela_Veinte_Anios_Frontera_Art_20_2_a:
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 20
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = true
```

```catala
# Umbral de los veintiún años, literal exacto: con veintiún años cumplidos el donatario ya es «de
# veintiuno o más años» y la asimilación del art. 26.2 lo lleva al grupo II, no al grupo I.
#[test]
declaration scope Test_W5ISDMD01_Coder_Menor_En_Tutela_Veintiun_Anios_Frontera_Art_20_2_a:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Menor_En_Tutela_Veintiun_Anios_Frontera_Art_20_2_a:
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 21
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

```catala
# Umbral de los veintiún años, literal superior: veintidós años cumplidos quedan en el grupo II.
#[test]
declaration scope Test_W5ISDMD01_Coder_Menor_En_Tutela_Veintidos_Anios_Art_20_2_a:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Menor_En_Tutela_Veintidos_Anios_Art_20_2_a:
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 22
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```

## 3. Sin asimilación — el grupo acreditado del art. 20.2.a)

```catala
# Ni unión de hecho inscrita ni tutela o acogimiento: el art. 26 no actúa y el grupo efectivo es el
# que acredita el parentesco. El donatario tiene diez años, pero la edad solo reparte a los
# descendientes y adoptados del art. 20.2.a); a un colateral no lo reasigna.
#[test]
declaration scope Test_W5ISDMD01_Coder_Sin_Asimilacion_Colateral_Art_26:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Sin_Asimilacion_Colateral_Art_26:
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 10
  definition result.relationship_group equals GroupIII
  assertion result.effective_relationship_group = GroupIII
  assertion result.assimilation_applied = false
```

```catala
# Descendiente propio de doce años: el grupo I llega por el parentesco del art. 20.2.a) y no por la
# asimilación del art. 26, que no se aplica.
#[test]
declaration scope Test_W5ISDMD01_Coder_Descendiente_Propio_Art_20_2_a:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Descendiente_Propio_Art_20_2_a:
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 12
  definition result.relationship_group equals GroupI
  assertion result.effective_relationship_group = GroupI
  assertion result.assimilation_applied = false
```

```catala
# Extraño que además está en una unión de hecho no inscrita: el art. 26.1 exige la inscripción
# registral, así que no hay asimilación y el grupo IV se mantiene.
#[test]
declaration scope Test_W5ISDMD01_Coder_Union_No_Inscrita_Sin_Asimilacion_Art_26_1:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Union_No_Inscrita_Sin_Asimilacion_Art_26_1:
  definition result.registered_de_fact_union_with_donor equals false
  definition result.minor_under_guardianship_or_foster_care equals false
  definition result.donee_completed_age equals 44
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupIV
  assertion result.assimilation_applied = false
```

## 4. Concurrencia de las dos asimilaciones

```catala
# Las dos circunstancias a la vez, con veinte años cumplidos: el art. 26.1 prevalece sobre el art.
# 26.2 y el grupo efectivo es el II de los cónyuges, no el I que daría la edad. El supuesto es
# degenerado —la tutela o el acogimiento familiar con el transmitente excluyen la unión inscrita con
# él— y el módulo encadena las excepciones para no depender del orden de las condiciones.
#[test]
declaration scope Test_W5ISDMD01_Coder_Concurrencia_Asimilaciones_Art_26:
  output result scope Isd_madrid_relationship_assimilation.IsdMadridRelationshipAssimilation

scope Test_W5ISDMD01_Coder_Concurrencia_Asimilaciones_Art_26:
  definition result.registered_de_fact_union_with_donor equals true
  definition result.minor_under_guardianship_or_foster_care equals true
  definition result.donee_completed_age equals 20
  definition result.relationship_group equals GroupIV
  assertion result.effective_relationship_group = GroupII
  assertion result.assimilation_applied = true
```
