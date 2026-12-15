> Using Lsc_director_remuneration

# Tests (Coder) — W4-LSC-05 Carácter gratuito del cargo, límite de la remuneración anual y contrato del consejero ejecutivo

Cubre el carácter gratuito del cargo y el sistema estatutario del art. 217.1, el tope anual del
conjunto de administradores del art. 217.3 con la enumeración de los siete conceptos del art. 217.2,
y la regla del contrato del consejero con funciones ejecutivas de los arts. 249.3 y 249.4.

Umbral: el backlog declara `$0` para esta línea, que es el suelo de las magnitudes y no una acotación
del precepto. Se prueba en `$0` y en `$0.01`, que son los dos literales que la red de seguridad pide
para ese umbral; el punto inferior sería un importe negativo, que aquí no es una base deducible sino
un dato fuera de dominio del llamador (ADR 003 §4.4), y se prueba aparte con `-$1,234.56` para dejar
fijado que el módulo conserva el signo (ADR 003 §4.1 y ADR 023 §2).

Clases de entrada declaradas por el ticket: `negative_money`, con el importe negativo de
`Test_Art217_3_Remuneracion_Negativa_Fuera_De_Dominio` y el de
`Test_Art249_4_Devengado_Negativo_Fuera_De_Dominio`, y `empty_and_singleton_list`, con la lista vacía
de `Test_Art217_3_Lista_Vacia_Maximo_Cero` y la lista de un solo elemento de
`Test_Art217_3_Lista_Unitaria_Un_Centimo`.

## 1. Art. 217.1 — el cargo es gratuito salvo sistema estatutario

```catala
#[test]
declaration scope Test_Art217_1_Sin_Sistema_En_Estatutos_Cargo_Gratuito:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationRegime

scope Test_Art217_1_Sin_Sistema_En_Estatutos_Cargo_Gratuito:
  # Art. 217.1: «El cargo de administrador es gratuito, a menos que los estatutos sociales
  # establezcan lo contrario determinando el sistema de remuneración».
  definition result.remuneration_system_set_in_bylaws equals false
  assertion result.office_is_gratuitous = true
```

```catala
#[test]
declaration scope Test_Art217_1_Con_Sistema_En_Estatutos_Cargo_Retribuido:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationRegime

scope Test_Art217_1_Con_Sistema_En_Estatutos_Cargo_Retribuido:
  # Art. 217.1: los estatutos establecen lo contrario y determinan el sistema de remuneración, que
  # es la única excepción que el precepto admite al carácter gratuito.
  definition result.remuneration_system_set_in_bylaws equals true
  assertion result.office_is_gratuitous = false
```

## 2. Art. 217.3 — el máximo aprobado por la junta general sobre el conjunto del consejo

```catala
#[test]
declaration scope Test_Art217_3_Lista_Vacia_Maximo_Cero:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_Art217_3_Lista_Vacia_Maximo_Cero:
  # Art. 217.3: ningún administrador devenga retribución en su condición de tal y el máximo aprobado
  # es `$0`. Primer extremo del recorrido de la lista y umbral `$0` del backlog.
  definition result.annual_maximum_approved_by_general_meeting equals $0
  definition result.directors_remuneration equals []
  assertion result.total_annual_remuneration = $0
  assertion result.excess_remuneration = $0
  assertion result.remuneration_within_approved_maximum = true
```

```catala
#[test]
declaration scope Test_Art217_3_Lista_Unitaria_Un_Centimo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_Art217_3_Lista_Unitaria_Un_Centimo:
  # Art. 217.3: un único administrador devenga un céntimo de asignación fija del art. 217.2.a)
  # contra un máximo aprobado de `$0`. Segundo extremo de la lista y umbral `$0.01`.
  definition result.annual_maximum_approved_by_general_meeting equals $0
  definition result.directors_remuneration equals [
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: FixedAllowance
      -- amount: $0.01
    }]
  assertion result.total_annual_remuneration = $0.01
  assertion result.excess_remuneration = $0.01
  assertion result.remuneration_within_approved_maximum = false
```

```catala
#[test]
declaration scope Test_Art217_3_Exacto_En_El_Maximo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_Art217_3_Exacto_En_El_Maximo:
  # Art. 217.3: dos administradores que devengan justo el importe máximo aprobado por la junta. El
  # importe igual al máximo está dentro del acuerdo: el techo del precepto es «el importe máximo».
  definition result.annual_maximum_approved_by_general_meeting equals $100,000.00
  definition result.directors_remuneration equals [
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: FixedAllowance
      -- amount: $60,000.00
    };
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: AttendanceFees
      -- amount: $40,000.00
    }]
  assertion result.total_annual_remuneration = $100,000.00
  assertion result.excess_remuneration = $0
  assertion result.remuneration_within_approved_maximum = true
```

```catala
#[test]
declaration scope Test_Art217_3_Un_Centimo_Por_Debajo:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_Art217_3_Un_Centimo_Por_Debajo:
  # Art. 217.3: el conjunto devenga un céntimo menos que el máximo aprobado, de modo que el acuerdo
  # de la junta cubre toda la retribución y no hay exceso.
  definition result.annual_maximum_approved_by_general_meeting equals $100,000.00
  definition result.directors_remuneration equals [
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: FixedAllowance
      -- amount: $99,999.99
    }]
  assertion result.total_annual_remuneration = $99,999.99
  assertion result.excess_remuneration = $0
  assertion result.remuneration_within_approved_maximum = true
```

```catala
#[test]
declaration scope Test_Art217_3_Un_Centimo_Por_Encima:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_Art217_3_Un_Centimo_Por_Encima:
  # Art. 217.3: el conjunto devenga un céntimo más que el máximo aprobado y ese céntimo es el exceso
  # que no cabe en el acuerdo de la junta, que «permanecerá vigente en tanto no se apruebe su
  # modificación».
  definition result.annual_maximum_approved_by_general_meeting equals $100,000.00
  definition result.directors_remuneration equals [
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: FixedAllowance
      -- amount: $100,000.01
    }]
  assertion result.total_annual_remuneration = $100,000.01
  assertion result.excess_remuneration = $0.01
  assertion result.remuneration_within_approved_maximum = false
```

```catala
#[test]
declaration scope Test_Art217_3_Siete_Conceptos_Por_Encima:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_Art217_3_Siete_Conceptos_Por_Encima:
  # Art. 217.2, letras a) a g): los siete conceptos que el sistema de remuneración puede fijar,
  # cada uno con su importe, suman 120.000,00 frente a un máximo de 100.000,00 aprobado por la junta
  # general (art. 217.3).
  definition result.annual_maximum_approved_by_general_meeting equals $100,000.00
  definition result.directors_remuneration equals [
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: FixedAllowance
      -- amount: $60,000.00
    };
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: AttendanceFees
      -- amount: $5,000.00
    };
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: ProfitParticipation
      -- amount: $20,000.00
    };
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: VariableRemunerationWithIndicators
      -- amount: $10,000.00
    };
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: SharesOrShareLinkedRemuneration
      -- amount: $15,000.00
    };
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: SeveranceIndemnities
      -- amount: $8,000.00
    };
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: SavingsOrPensionSchemes
      -- amount: $2,000.00
    }]
  assertion result.total_annual_remuneration = $120,000.00
  assertion result.excess_remuneration = $20,000.00
  assertion result.remuneration_within_approved_maximum = false
```

```catala
#[test]
declaration scope Test_Art217_3_Remuneracion_Negativa_Fuera_De_Dominio:
  output result scope Lsc_director_remuneration.LscDirectorRemunerationMaximum

scope Test_Art217_3_Remuneracion_Negativa_Fuera_De_Dominio:
  # Art. 217.3: una retribución devengada negativa es un dato fuera de dominio del llamador y el
  # módulo la conserva con su signo en vez de recortarla a `$0` (ADR 003 §4.1 y §4.4); el exceso
  # medido contra un máximo de `$0` es el suelo del propio exceso.
  definition result.annual_maximum_approved_by_general_meeting equals $0
  definition result.directors_remuneration equals [
    Lsc_director_remuneration.LscDirectorRemunerationItem {
      -- concept: FixedAllowance
      -- amount: -$1,234.56
    }]
  assertion result.total_annual_remuneration = -$1,234.56
  assertion result.excess_remuneration = $0
  assertion result.remuneration_within_approved_maximum = true
```

## 3. Arts. 249.3 y 249.4 — contrato del consejero con funciones ejecutivas

```catala
#[test]
declaration scope Test_Art249_4_Contrato_Completo_Devengado_Igual_Al_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Contrato_Completo_Devengado_Igual_Al_Contrato:
  # Arts. 249.3 y 249.4: contrato aprobado por el consejo que detalla todos los conceptos y una
  # cuantía igual a lo devengado: toda la retribución ejecutiva es percibible y nada queda fuera del
  # contrato.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $50,000.00
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $50,000.00
  assertion result.non_contractual_remuneration = Present content $0
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Un_Centimo_Por_Debajo_Del_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Un_Centimo_Por_Debajo_Del_Contrato:
  # Art. 249.4: lo devengado queda un céntimo por debajo de la cuantía del contrato, de modo que se
  # percibe todo lo devengado y no hay retribución al margen del contrato.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $49,999.99
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $49,999.99
  assertion result.non_contractual_remuneration = Present content $0
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Un_Centimo_Por_Encima_Del_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Un_Centimo_Por_Encima_Del_Contrato:
  # Art. 249.4: lo devengado excede en un céntimo la cuantía prevista en el contrato y ese céntimo es
  # retribución por funciones ejecutivas cuya cantidad no está prevista en él.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $50,000.01
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $50,000.00
  assertion result.non_contractual_remuneration = Present content $0.01
```

```catala
#[test]
declaration scope Test_Art249_4_Exceso_Sobre_El_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Exceso_Sobre_El_Contrato:
  # Art. 249.4: el consejero devenga 60.000,00 por funciones ejecutivas y el contrato solo detalla
  # 50.000,00; los 10.000,00 restantes no están previstos en él y no son percibibles.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $60,000.00
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $50,000.00
  assertion result.non_contractual_remuneration = Present content $10,000.00
```

```catala
#[test]
declaration scope Test_Art249_3_Sin_Contrato_Aprobado_Nada_Percibible:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_3_Sin_Contrato_Aprobado_Nada_Percibible:
  # Art. 249.3: sin la aprobación previa del consejo no hay contrato, y el art. 249.4 no ampara
  # ninguna retribución por funciones ejecutivas; la cuantía que el llamador declara en el contrato
  # no se percibe.
  definition result.contract_approved_by_the_board equals false
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $50,000.00
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0
  assertion result.non_contractual_remuneration = Present content $50,000.00
```

```catala
#[test]
declaration scope Test_Art249_4_Contrato_No_Conforme_Con_La_Politica:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Contrato_No_Conforme_Con_La_Politica:
  # Art. 249.4, párrafo último: «El contrato deberá ser conforme con la política de retribuciones
  # aprobada, en su caso, por la junta general». El contrato está aprobado por el consejo, pero el
  # llamador acredita que no es conforme con la política: el precepto no ampara esa percepción y lo
  # percibible es `$0.00`, con todo lo devengado no contractual (ADR 045 §3).
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals false
  definition result.executive_functions_remuneration equals $80,000.00
  definition result.amount_provided_in_contract equals $80,000.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $80,000.00
```

```catala
#[test]
declaration scope Test_Art249_4_Conceptos_No_Detallados_Se_Percibe_Lo_Previsto:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Conceptos_No_Detallados_Se_Percibe_Lo_Previsto:
  # Art. 249.4: el contrato está aprobado y prevé una cuantía de 100.000,00, pero no detalla todos
  # los conceptos por los que el consejero devenga 120.000,00: 20.000,00 corresponden a conceptos no
  # previstos. La prohibición alcanza a la retribución «cuyas cantidades o conceptos no estén
  # previstos en ese contrato», y el módulo resta ese importe (`min(120.000,00 − 20.000,00;
  # 100.000,00) = 100.000,00`), de modo que la parte que el contrato sí prevé no se anula
  # (ADR 045 §2).
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $100,000.00
  definition result.unforeseeable_concepts_remuneration equals $20,000.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $100,000.00
  assertion result.non_contractual_remuneration = Present content $20,000.00
```

```catala
#[test]
declaration scope Test_Art249_4_Concepto_No_Previsto_No_Se_Percibe_Aunque_La_Cuantia_Cubra_Lo_Devengado:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Concepto_No_Previsto_No_Se_Percibe_Aunque_La_Cuantia_Cubra_Lo_Devengado:
  # Art. 249.4: la cuantía del contrato (120.000,00) cubre lo devengado, pero 20.000,00 de ese
  # devengado corresponden a un concepto que el contrato no prevé y no se perciben:
  # `min(120.000,00 − 20.000,00; 120.000,00) = 100.000,00` percibibles y 20.000,00 no contractuales.
  # La prohibición es por partidas y el importe no previsto no queda amparado por una cuantía global
  # mayor (ADR 045 §2).
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $120,000.00
  definition result.unforeseeable_concepts_remuneration equals $20,000.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $100,000.00
  assertion result.non_contractual_remuneration = Present content $20,000.00
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Cero_Sin_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Cero_Sin_Contrato:
  # Art. 249.4: no hay retribución devengada por funciones ejecutivas y tampoco contrato aprobado.
  # Umbral `$0` del backlog.
  definition result.contract_approved_by_the_board equals false
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $0
  definition result.amount_provided_in_contract equals $0
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0
  assertion result.non_contractual_remuneration = Present content $0
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Un_Centimo_Sin_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Un_Centimo_Sin_Contrato:
  # Art. 249.4: un céntimo devengado sin contrato aprobado que lo prevea no es percibible y se
  # publica como retribución no contractual. Umbral `$0.01`.
  definition result.contract_approved_by_the_board equals false
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $0.01
  definition result.amount_provided_in_contract equals $0
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0
  assertion result.non_contractual_remuneration = Present content $0.01
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Negativo_Fuera_De_Dominio:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Negativo_Fuera_De_Dominio:
  # Art. 249.4 con ADR 049: una retribución ejecutiva devengada negativa es un dato fuera de
  # dominio del llamador y no una retribución. No se acota en `$0.00` ni se publica con su signo:
  # el estado es `InputOutOfDomain` y las dos cuantías quedan `Absent`, porque un cero de
  # sustitución se leería como una retribución determinada.
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals -$2,000.00
  definition result.amount_provided_in_contract equals $0
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = InputOutOfDomain
  assertion result.payable_executive_remuneration = Absent
  assertion result.non_contractual_remuneration = Absent

# Los conceptos no previstos no pueden exceder de lo devengado —una parte no excede el todo—: el
# reparto queda `InputOutOfDomain` con las dos salidas `Absent` y no se publica un devengo acotado
# que parecería determinado (ADR 049).
#[test]
declaration scope Test_Art249_4_No_Previsto_Excede_Devengado:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_No_Previsto_Excede_Devengado:
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $1,000.00
  definition result.amount_provided_in_contract equals $1,000.00
  definition result.unforeseeable_concepts_remuneration equals $1,500.00
  assertion result.remuneration_status = InputOutOfDomain
  assertion result.payable_executive_remuneration = Absent
  assertion result.non_contractual_remuneration = Absent

# La cuantía del contrato negativa es un dato fuera de dominio: el estado es `InputOutOfDomain` y
# las dos salidas quedan `Absent`, sin convertir el `$0.00` en lo percibible (ADR 049).
#[test]
declaration scope Test_Art249_4_Cuantia_Contractual_Negativa:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Cuantia_Contractual_Negativa:
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $1,000.00
  definition result.amount_provided_in_contract equals -$500.00
  definition result.unforeseeable_concepts_remuneration equals $0.00
  assertion result.remuneration_status = InputOutOfDomain
  assertion result.payable_executive_remuneration = Absent
  assertion result.non_contractual_remuneration = Absent

# Frontera: los conceptos no previstos igualan exactamente lo devengado; lo percibible es `$0.00`.
#[test]
declaration scope Test_Art249_4_No_Previsto_Igual_Al_Devengado:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_No_Previsto_Igual_Al_Devengado:
  definition result.contract_approved_by_the_board equals true
  definition result.contract_conforms_to_remuneration_policy equals true
  definition result.executive_functions_remuneration equals $1,000.00
  definition result.amount_provided_in_contract equals $1,000.00
  definition result.unforeseeable_concepts_remuneration equals $1,000.00
  assertion result.remuneration_status = RemunerationDetermined
  assertion result.payable_executive_remuneration = Present content $0.00
  assertion result.non_contractual_remuneration = Present content $1,000.00
```
