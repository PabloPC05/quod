> Module Bizkaia_residence
> Using Fiscal_types

# W2-BI-01 — Residencia habitual en el Territorio Histórico de Bizkaia y ámbito subjetivo (arts. 2 y 3)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-01`; artículos: Bizkaia 2, Bizkaia 3). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5a9d452049f5a9d4c70c3bc18951c8a6c7fa3de6650edc531dc0af8febe0e769`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BizkaiaResidence:
  # Art. 3.1: reglas aplicadas sucesivamente. Regla 1.ª: permaneciendo en el País Vasco un mayor
  # número de días del período impositivo, más días en Bizkaia que en cada uno de los otros dos
  # Territorios Históricos.
  input days_in_basque_country content integer
  input days_in_bizkaia content integer
  input days_in_alava content integer
  input days_in_gipuzkoa content integer
  # Art. 3.2: no permanecer más de 183 días en España y radicar aquí el núcleo de intereses.
  input days_in_spain content integer
  input core_of_interests_in_bizkaia content boolean
  # Art. 3.1 reglas 2.ª y 3.ª: mayor parte de la base imponible y última residencia declarada.
  input share_of_tax_base_in_bizkaia content decimal
  input share_of_tax_base_in_alava content decimal
  input share_of_tax_base_in_gipuzkoa content decimal
  input last_declared_residence_in_bizkaia content boolean
  output has_habitual_residence_in_bizkaia content boolean
  output residence_rule_applied content integer
```
