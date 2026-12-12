> Using Galicia_isd_agrarian_and_forest_reductions

# Tests de frontera — W5-ISD-GA-03. Reducciones gallegas del 99 % del art. 8 (apartados Cinco,
# Siete y Nueve) sobre explotaciones agrarias, fincas forestales en gestión conjunta y fincas
# rústicas

El artículo tiene un solo umbral en dinero, `$0`, y el porcentaje del 99 %, que no es una frontera
de la base sino el tipo que el texto fija. El `$0` se prueba en sus dos puntos —`$0.00` y
`$0.01`— y el 99 % se prueba en el céntimo de la reducción resultante: `$98.99`, `$99.00` y
`$99.01` salen del mismo valor de 100 euros movido un céntimo. El resto de los umbrales del ticket
—`1 año`, `2 años`, `4 años` y `5 años`— no llegan al módulo como fechas: el texto los describe
como plazos que el llamador acredita y el `scope` recibe ya depurados (ADR 003 §4.2), igual que la
edad de 65 años del art. 8.Cinco.a), que se prueba en 64, 65 y 66 años cumplidos.

Los importes esperados están calculados a mano desde el texto, sin ejecutar el módulo: el 99 % del
valor de adquisición (art. 8.Cinco y 8.Siete) y el 99 % del valor de las fincas una vez restada la
construcción que el párrafo quinto del art. 8.Nueve deja fuera de la reducción. Cada reducción es un
único producto sobre un importe legal, con un solo redondeo al céntimo (ADR 003 §3.d.1), y el suelo
en `$0` de toda minoración (ADR 003 §4.1).

Las clases de entrada del ticket se cubren así: `negative_money`, con un valor de adquisición
negativo en los tres `scope`, que el suelo en `$0` deja en una reducción de cero; y
`boundary_dates`, con la fecha de devengo de fin de mes `|2026-12-31|` del caso de abandono del
art. 8.Nueve.c), que fija el vencimiento del plazo de un año en `|2027-12-31|` y deja escrito qué
lado del umbral representa cada caso. El módulo no tiene entradas de tipo `date` —los plazos son
hechos del llamador—, así que la clase se acredita en el comentario del caso, no en un `definition`.

## Artículo 8.Cinco. Explotaciones agrarias y fincas rústicas

```catala
#[test]
declaration scope Test_W5GA03_Cinco_Todos_Los_Requisitos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Todos_Los_Requisitos:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 66
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco: «una reducción [...] del 99 % del valor de adquisición» con las cinco
  # condiciones de las letras a) a e) cumplidas: el 99 % de 100.000,00 son 99.000,00.
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Edad_64:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Edad_64:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 64
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco.a): «65 o más años», lado que falla del umbral —64 años cumplidos y sin
  # incapacidad—. Sin la letra a) no hay reducción y la salida queda en 0,00 aunque el 99 % del
  # valor sean 99.000,00.
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Edad_65_Exacta:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Edad_65_Exacta:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 65
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco.a): «65 o más años» en su valor exacto, que queda dentro (ADR 003 §1.2).
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Edad_67:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Edad_67:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 67
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco.a): «65 o más años», lado que pasa del umbral.
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Incapacidad_Sin_Edad:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Incapacidad_Sin_Edad:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 40
  definition result.donor_permanent_absolute_or_greater_disability equals true
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco.a) es disyuntiva: «o esté en situación de incapacidad permanente en grado de
  # absoluta o gran invalidez». Con 40 años y la incapacidad acreditada, la letra a) se cumple.
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Sin_Perdida_De_La_Condicion:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Sin_Perdida_De_La_Condicion:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals false
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco.b): el donante no ha perdido la condición de agricultor profesional como
  # consecuencia de la donación. Sin la letra b) no hay reducción.
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Parentesco_Fuera_De_Grado:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Parentesco_Fuera_De_Grado:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco.c): el adquirente no es cónyuge, descendiente o adoptado, ascendiente o adoptante
  # ni colateral hasta el cuarto grado incluido. Fuera del parentesco no hay reducción.
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Sin_Mantenimiento_Cinco_Anios:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Sin_Mantenimiento_Cinco_Anios:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals false
  definition result.exploitation_activity_over_two_years equals true
  # Art. 8.Cinco.d): no se mantienen la explotación y la condición de agricultor profesional
  # «durante los cinco años siguientes al devengo». Es el lado que falla del plazo de cinco años,
  # que el llamador acredita (ADR 003 §4.2).
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Actividad_Dos_Anios_Justos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Actividad_Dos_Anios_Justos:
  definition result.donated_agrarian_exploitation_value equals $100,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals false
  # Art. 8.Cinco.e): la actividad agraria se exige «durante un periodo superior a los dos años
  # anteriores al devengo»; el caso representa el lado que falla del plazo de dos años (exactamente
  # dos años, no más), que el llamador acredita (ADR 003 §4.2).
  assertion result.agrarian_exploitation_reduction_applies = false
  assertion result.agrarian_exploitation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Valor_Cero:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Valor_Cero:
  definition result.donated_agrarian_exploitation_value equals $0.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Frontera inferior del importe en `$0`: el 99 % de 0,00 es 0,00 y el módulo no inventa cuantía.
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Valor_Un_Centimo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Valor_Un_Centimo:
  definition result.donated_agrarian_exploitation_value equals $0.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Primer céntimo de valor: el 99 % de 0,01 son 0,0099 y el único redondeo de la cadena lleva la
  # reducción a 0,01 (ADR 003 §3.d.1).
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $0.01
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Valor_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Valor_Negativo:
  definition result.donated_agrarian_exploitation_value equals -$1,000.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Clase de entrada `negative_money`: un valor de adquisición negativo está fuera de dominio y una
  # reducción es una minoración, así que el suelo en `$0` impide que devuelva -990,00 (ADR 003
  # §4.1). El supuesto de hecho del art. 8.Cinco sigue cumpliéndose.
  assertion result.agrarian_exploitation_reduction_applies = true
  assertion result.agrarian_exploitation_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Noventa_Y_Nueve_Por_Ciento_Frontera_Baja:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Noventa_Y_Nueve_Por_Ciento_Frontera_Baja:
  definition result.donated_agrarian_exploitation_value equals $99.99
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # El 99 % de 99,99 son 98,9901 y la conversión única al céntimo más próximo da 98,99: el valor
  # un céntimo por debajo de los 100,00 que producen la reducción redonda de 99,00.
  assertion result.agrarian_exploitation_reduction = $98.99
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Noventa_Y_Nueve_Por_Ciento_Exacto:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Noventa_Y_Nueve_Por_Ciento_Exacto:
  definition result.donated_agrarian_exploitation_value equals $100.00
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # El 99 % del art. 8.Cinco en su valor exacto: 99 % de 100,00 son 99,00, y el 1 % restante —1,00
  # euro— sigue en la base imponible.
  assertion result.agrarian_exploitation_reduction = $99.00
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Noventa_Y_Nueve_Por_Ciento_Frontera_Alta:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Noventa_Y_Nueve_Por_Ciento_Frontera_Alta:
  definition result.donated_agrarian_exploitation_value equals $100.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # El 99 % de 100,01 son 99,0099, que redondea a 99,01: el valor un céntimo por encima de los
  # 100,00.
  assertion result.agrarian_exploitation_reduction = $99.01
```
```catala
#[test]
declaration scope Test_W5GA03_Cinco_Redondeo_Unico:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdAgrarianExploitationReduction
scope Test_W5GA03_Cinco_Redondeo_Unico:
  definition result.donated_agrarian_exploitation_value equals $10,000.01
  definition result.donor_completed_age equals 70
  definition result.donor_permanent_absolute_or_greater_disability equals false
  definition result.donor_was_professional_farmer_and_lost_condition equals true
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.donee_keeps_exploitation_and_farmer_condition_five_years equals true
  definition result.exploitation_activity_over_two_years equals true
  # Un solo redondeo (ADR 003 §3.d.1): el 99 % de 10.000,01 son 9.900,0099 y la conversión única al
  # céntimo más próximo lleva la reducción a 9.900,01. Un doble redondeo —redondear primero el
  # valor y luego el 99 %— daría el mismo importe en este caso, pero el módulo hace un único
  # producto.
  assertion result.agrarian_exploitation_reduction = $9,900.01
```

## Artículo 8.Siete. Fincas forestales en gestión y comercialización conjunta

```catala
#[test]
declaration scope Test_W5GA03_Siete_Todos_Los_Requisitos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Todos_Los_Requisitos:
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # Art. 8.Siete: «una reducción del 99% del valor de dichas fincas» con las parcelas en la
  # agrupación, el justificante de la consellería y la propiedad mantenida: el 99 % de 50.000,00 son
  # 49.500,00.
  assertion result.forest_land_reduction_applies = true
  assertion result.forest_land_reduction = $49,500.00
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Sin_Justificante:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Sin_Justificante:
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals false
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # Art. 8.Siete, párrafo segundo: sin los justificantes «expedidos por la consellería competente en
  # materia de medio rural» no hay reducción.
  assertion result.forest_land_reduction_applies = false
  assertion result.forest_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Fuera_De_La_Agrupacion:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Fuera_De_La_Agrupacion:
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals false
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # Art. 8.Siete: las parcelas no forman parte de la superficie de gestión y comercialización
  # conjunta de una agrupación de propietarios forestales con personalidad jurídica.
  assertion result.forest_land_reduction_applies = false
  assertion result.forest_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Sin_Mantenimiento_De_La_Propiedad:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Sin_Mantenimiento_De_La_Propiedad:
  definition result.forest_plots_value equals $50,000.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals false
  # Art. 8.Siete: no se mantiene la propiedad «por el plazo, contenido en los estatutos sociales,
  # que reste para el cumplimiento del compromiso de la agrupación de permanencia obligatoria». El
  # artículo no fija año alguno: el plazo estatutario lo acredita el llamador (ADR 003 §4.2).
  assertion result.forest_land_reduction_applies = false
  assertion result.forest_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Valor_Cero:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Valor_Cero:
  definition result.forest_plots_value equals $0.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # Frontera inferior del importe en `$0`: el 99 % de 0,00 es 0,00.
  assertion result.forest_land_reduction_applies = true
  assertion result.forest_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Valor_Un_Centimo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Valor_Un_Centimo:
  definition result.forest_plots_value equals $0.01
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # Primer céntimo de valor: el 99 % de 0,01 son 0,0099, que la conversión única redondea a 0,01
  # (ADR 003 §3.d.1).
  assertion result.forest_land_reduction_applies = true
  assertion result.forest_land_reduction = $0.01
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Valor_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Valor_Negativo:
  definition result.forest_plots_value equals -$2,500.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # Clase de entrada `negative_money`: el suelo en `$0` impide que un valor negativo devuelva una
  # reducción de -2.475,00 (ADR 003 §4.1).
  assertion result.forest_land_reduction_applies = true
  assertion result.forest_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Noventa_Y_Nueve_Por_Ciento_Frontera_Baja:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Noventa_Y_Nueve_Por_Ciento_Frontera_Baja:
  definition result.forest_plots_value equals $99.99
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # El 99 % de 99,99 son 98,9901 y la conversión única al céntimo más próximo da 98,99: el valor un
  # céntimo por debajo de los 100,00 que producen la reducción redonda de 99,00.
  assertion result.forest_land_reduction = $98.99
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Noventa_Y_Nueve_Por_Ciento_Exacto:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Noventa_Y_Nueve_Por_Ciento_Exacto:
  definition result.forest_plots_value equals $100.00
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # El 99 % del art. 8.Siete en su valor exacto: 99 % de 100,00 son 99,00.
  assertion result.forest_land_reduction = $99.00
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Noventa_Y_Nueve_Por_Ciento_Frontera_Alta:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Noventa_Y_Nueve_Por_Ciento_Frontera_Alta:
  definition result.forest_plots_value equals $100.01
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # El 99 % de 100,01 son 99,0099, que redondea a 99,01: el valor un céntimo por encima de los
  # 100,00.
  assertion result.forest_land_reduction = $99.01
```
```catala
#[test]
declaration scope Test_W5GA03_Siete_Redondeo_Unico:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdForestLandReduction
scope Test_W5GA03_Siete_Redondeo_Unico:
  definition result.forest_plots_value equals $1,234.57
  definition result.plots_in_forest_owners_joint_management_association equals true
  definition result.association_certificate_provided equals true
  definition result.ownership_kept_for_remaining_commitment_term equals true
  # Un solo redondeo (ADR 003 §3.d.1): el 99 % de 1.234,57 son 1.222,2243 y la conversión única al
  # céntimo más próximo da 1.222,22.
  assertion result.forest_land_reduction = $1,222.22
```

## Artículo 8.Nueve. Fincas rústicas

```catala
#[test]
declaration scope Test_W5GA03_Nueve_Sin_Construccion:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Sin_Construccion:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Art. 8.Nueve: «una reducción del 99 % del mencionado valor» sin construcción sobre el suelo
  # rústico: el 99 % de 100.000,00 son 99.000,00.
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Construccion_No_Afecta:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Construccion_No_Afecta:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $10,000.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Art. 8.Nueve, párrafo quinto: la reducción «no se extenderá» al valor de la construcción no
  # afecta a una explotación agraria en funcionamiento ni al suelo sobre el que se asienta. La base
  # es 100.000,00 − 10.000,00 = 90.000,00 y el 99 % son 89.100,00; los 10.000,00 quedan en la base
  # liquidable.
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $89,100.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Construccion_Afecta_A_Explotacion:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Construccion_Afecta_A_Explotacion:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $10,000.00
  definition result.construction_affect_to_operating_exploitation equals true
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Art. 8.Nueve, párrafo quinto: la exclusión solo alcanza a la construcción «que no esté afecta a
  # una explotación agraria en funcionamiento». Afecta, la base vuelve a ser 100.000,00 y el 99 %
  # son 99.000,00.
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Construccion_Incorporada_A_Instrumentos:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Construccion_Incorporada_A_Instrumentos:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $10,000.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals true
  # Art. 8.Nueve, párrafo quinto, segunda salvedad: si las fincas «se incorporen a polígonos
  # agroforestales, proyectos de aldeas modelo o agrupaciones de gestión conjunta previstos en la
  # Ley 11/2021 [...] la reducción sí comprenderá el valor de las construcciones». El 99 % de
  # 100.000,00 son 99.000,00.
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $99,000.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Construccion_Mayor_Que_Las_Fincas:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Construccion_Mayor_Que_Las_Fincas:
  definition result.rural_plots_value equals $10,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $15,000.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Párrafo quinto del art. 8.Nueve con una construcción que vale más que las fincas: la base de la
  # reducción es 10.000,00 − 15.000,00 = −5.000,00, que se acota en 0,00 antes del producto —una
  # base de reducción negativa no tiene encaje legal (ADR 003 §4.1)—, de modo que la reducción es
  # 0,00 y no un importe negativo.
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Sin_Escritura_Publica:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Sin_Escritura_Publica:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals false
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Art. 8.Nueve.b): «Que la adquisición se formalice en escritura pública». Sin ella no hay
  # reducción.
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Parentesco_Fuera_De_Grado:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Parentesco_Fuera_De_Grado:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals false
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Art. 8.Nueve.a): el adquirente no es cónyuge, descendiente o adoptado, ascendiente o adoptante
  # ni colateral hasta el cuarto grado incluido. Sin parentesco no hay reducción.
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Abandono_No_Revertido_En_Un_Anio:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Abandono_No_Revertido_En_Un_Anio:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals false
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Art. 8.Nueve.c): las fincas están en situación de abandono y no la cambian «en el plazo de un
  # año desde la adquisición». El devengo del caso es |2026-12-31|, último día del mes y del año: el
  # plazo de un año vence el |2027-12-31| y el caso representa el lado que falla —la situación no ha
  # cambiado al vencer—, que el llamador acredita (ADR 003 §4.2).
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Sin_Mantenimiento_Cinco_Anios:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Sin_Mantenimiento_Cinco_Anios:
  definition result.rural_plots_value equals $100,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals false
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Art. 8.Nueve.d): no se mantienen las fincas «al margen de una situación de abandono durante, al
  # menos, un plazo de cinco años». Es el lado que falla del plazo de cinco años, que el llamador
  # acredita (ADR 003 §4.2).
  assertion result.rural_land_reduction_applies = false
  assertion result.rural_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Valor_Cero:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Valor_Cero:
  definition result.rural_plots_value equals $0.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Frontera inferior del importe en `$0`: la base es 0,00 − 0,00 = 0,00 y el 99 % de 0,00 es 0,00.
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Valor_Un_Centimo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Valor_Un_Centimo:
  definition result.rural_plots_value equals $0.01
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Primer céntimo de valor: el 99 % de 0,01 son 0,0099, que la conversión única redondea a 0,01
  # (ADR 003 §3.d.1).
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $0.01
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Valor_Negativo:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Valor_Negativo:
  definition result.rural_plots_value equals -$1,000.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Clase de entrada `negative_money`: la base de la reducción es -1.000,00 − 0,00 = -1.000,00, que
  # el suelo en `$0` deja en 0,00 antes del producto (ADR 003 §4.1).
  assertion result.rural_land_reduction_applies = true
  assertion result.rural_land_reduction = $0.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Noventa_Y_Nueve_Por_Ciento_Frontera_Baja:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Noventa_Y_Nueve_Por_Ciento_Frontera_Baja:
  definition result.rural_plots_value equals $99.99
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # El 99 % de 99,99 son 98,9901 y la conversión única al céntimo más próximo da 98,99: el valor un
  # céntimo por debajo de los 100,00 que producen la reducción redonda de 99,00.
  assertion result.rural_land_reduction = $98.99
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Noventa_Y_Nueve_Por_Ciento_Exacto:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Noventa_Y_Nueve_Por_Ciento_Exacto:
  definition result.rural_plots_value equals $100.00
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # El 99 % del art. 8.Nueve en su valor exacto: 99 % de 100,00 son 99,00.
  assertion result.rural_land_reduction = $99.00
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Noventa_Y_Nueve_Por_Ciento_Frontera_Alta:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Noventa_Y_Nueve_Por_Ciento_Frontera_Alta:
  definition result.rural_plots_value equals $100.01
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # El 99 % de 100,01 son 99,0099, que redondea a 99,01: el valor un céntimo por encima de los
  # 100,00.
  assertion result.rural_land_reduction = $99.01
```
```catala
#[test]
declaration scope Test_W5GA03_Nueve_Redondeo_Unico:
  output result scope Galicia_isd_agrarian_and_forest_reductions.GaliciaIsdRuralLandReduction
scope Test_W5GA03_Nueve_Redondeo_Unico:
  definition result.rural_plots_value equals $1,234.57
  definition result.donee_relationship_within_allowed_degrees equals true
  definition result.acquisition_formalized_in_public_deed equals true
  definition result.plots_not_abandoned_or_abandonment_reverted_within_one_year equals true
  definition result.plots_kept_out_of_abandonment_five_years equals true
  definition result.construction_on_rural_land_value equals $0.00
  definition result.construction_affect_to_operating_exploitation equals false
  definition result.construction_incorporated_to_land_management_instruments equals false
  # Un solo redondeo (ADR 003 §3.d.1): el 99 % de 1.234,57 son 1.222,2243 y la conversión única al
  # céntimo más próximo da 1.222,22.
  assertion result.rural_land_reduction = $1,222.22
```
