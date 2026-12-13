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
  definition result.executive_functions_remuneration equals $50,000.00
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.all_concepts_provided_in_contract equals true
  assertion result.payable_executive_remuneration = $50,000.00
  assertion result.non_contractual_remuneration = $0
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Un_Centimo_Por_Debajo_Del_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Un_Centimo_Por_Debajo_Del_Contrato:
  # Art. 249.4: lo devengado queda un céntimo por debajo de la cuantía del contrato, de modo que se
  # percibe todo lo devengado y no hay retribución al margen del contrato.
  definition result.contract_approved_by_the_board equals true
  definition result.executive_functions_remuneration equals $49,999.99
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.all_concepts_provided_in_contract equals true
  assertion result.payable_executive_remuneration = $49,999.99
  assertion result.non_contractual_remuneration = $0
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Un_Centimo_Por_Encima_Del_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Un_Centimo_Por_Encima_Del_Contrato:
  # Art. 249.4: lo devengado excede en un céntimo la cuantía prevista en el contrato y ese céntimo es
  # retribución por funciones ejecutivas cuya cantidad no está prevista en él.
  definition result.contract_approved_by_the_board equals true
  definition result.executive_functions_remuneration equals $50,000.01
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.all_concepts_provided_in_contract equals true
  assertion result.payable_executive_remuneration = $50,000.00
  assertion result.non_contractual_remuneration = $0.01
```

```catala
#[test]
declaration scope Test_Art249_4_Exceso_Sobre_El_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Exceso_Sobre_El_Contrato:
  # Art. 249.4: el consejero devenga 60.000,00 por funciones ejecutivas y el contrato solo detalla
  # 50.000,00; los 10.000,00 restantes no están previstos en él y no son percibibles.
  definition result.contract_approved_by_the_board equals true
  definition result.executive_functions_remuneration equals $60,000.00
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.all_concepts_provided_in_contract equals true
  assertion result.payable_executive_remuneration = $50,000.00
  assertion result.non_contractual_remuneration = $10,000.00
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
  definition result.executive_functions_remuneration equals $50,000.00
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.all_concepts_provided_in_contract equals true
  assertion result.payable_executive_remuneration = $0
  assertion result.non_contractual_remuneration = $50,000.00
```

```catala
#[test]
declaration scope Test_Art249_4_Conceptos_No_Detallados_Se_Percibe_Lo_Previsto:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Conceptos_No_Detallados_Se_Percibe_Lo_Previsto:
  # Art. 249.4: el contrato está aprobado y prevé una cuantía de 100.000,00, pero no detalla todos
  # los conceptos por los que el consejero devenga 120.000,00. La prohibición alcanza a la
  # retribución «cuyas cantidades o conceptos no estén previstos en ese contrato», es decir a los
  # 20.000,00 que exceden la cuantía prevista, y no a la parte que el contrato sí prevé
  # (ADR 030 §5.2).
  definition result.contract_approved_by_the_board equals true
  definition result.executive_functions_remuneration equals $120,000.00
  definition result.amount_provided_in_contract equals $100,000.00
  definition result.all_concepts_provided_in_contract equals false
  assertion result.payable_executive_remuneration = $100,000.00
  assertion result.non_contractual_remuneration = $20,000.00
```

```catala
#[test]
declaration scope Test_Art249_4_Conceptos_No_Detallados_No_Alteran_El_Importe:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Conceptos_No_Detallados_No_Alteran_El_Importe:
  # Art. 249.4: el hecho de que el contrato no detalle todos los conceptos califica el motivo de la
  # retribución no contractual, pero no altera el importe, porque la parte del concepto ausente ya
  # queda fuera de la cuantía prevista (ADR 030 §5.2.3). Con la misma cuantía que el devengado, el
  # resultado es el mismo que con todos los conceptos detallados.
  definition result.contract_approved_by_the_board equals true
  definition result.executive_functions_remuneration equals $50,000.00
  definition result.amount_provided_in_contract equals $50,000.00
  definition result.all_concepts_provided_in_contract equals false
  assertion result.payable_executive_remuneration = $50,000.00
  assertion result.non_contractual_remuneration = $0
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Cero_Sin_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Cero_Sin_Contrato:
  # Art. 249.4: no hay retribución devengada por funciones ejecutivas y tampoco contrato aprobado.
  # Umbral `$0` del backlog.
  definition result.contract_approved_by_the_board equals false
  definition result.executive_functions_remuneration equals $0
  definition result.amount_provided_in_contract equals $0
  definition result.all_concepts_provided_in_contract equals false
  assertion result.payable_executive_remuneration = $0
  assertion result.non_contractual_remuneration = $0
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Un_Centimo_Sin_Contrato:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Un_Centimo_Sin_Contrato:
  # Art. 249.4: un céntimo devengado sin contrato aprobado que lo prevea no es percibible y se
  # publica como retribución no contractual. Umbral `$0.01`.
  definition result.contract_approved_by_the_board equals false
  definition result.executive_functions_remuneration equals $0.01
  definition result.amount_provided_in_contract equals $0
  definition result.all_concepts_provided_in_contract equals false
  assertion result.payable_executive_remuneration = $0
  assertion result.non_contractual_remuneration = $0.01
```

```catala
#[test]
declaration scope Test_Art249_4_Devengado_Negativo_Fuera_De_Dominio:
  output result scope Lsc_director_remuneration.LscExecutiveDirectorContract

scope Test_Art249_4_Devengado_Negativo_Fuera_De_Dominio:
  # Art. 249.4: una retribución ejecutiva devengada negativa es un dato fuera de dominio del
  # llamador. El importe percibible conserva su signo —no se acota en `$0`— y la parte no
  # contractual es la resta exacta, de modo que las dos salidas suman siempre lo devengado
  # (ADR 030 §5.2 y §5.3.3, ADR 023 §2 y ADR 003 §4.4).
  definition result.contract_approved_by_the_board equals true
  definition result.executive_functions_remuneration equals -$2,000.00
  definition result.amount_provided_in_contract equals $0
  definition result.all_concepts_provided_in_contract equals true
  assertion result.payable_executive_remuneration = -$2,000.00
  assertion result.non_contractual_remuneration = $0
```
