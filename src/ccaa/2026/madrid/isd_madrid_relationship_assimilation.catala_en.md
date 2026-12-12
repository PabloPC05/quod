> Module Isd_madrid_relationship_assimilation
> Using Isd_state_tariff_and_tax

# W5-ISD-MD-01 — Asimilación madrileña de los grupos de parentesco: uniones de hecho inscritas y menores en tutela o acogimiento

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones_madrid.json`, ticket `W5-ISD-MD-01`; artículos: Madrid 26). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b811c289a31bbcea81d6847301087e481133fd8743038171138e41e7cf03cd3a`) al implementar el bloque `catala`.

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
