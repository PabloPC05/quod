> Module Lgt_penalty_assessment_and_refunds
> Using Fiscal_types

> Using Lgt_penalty_common_rules

# W6-SAN-04 — Declaraciones para practicar liquidaciones y obtención indebida de devoluciones (arts. 192 y 193)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_sanciones.json`, ticket `W6-SAN-04`; artículos: LGT 192, LGT 193). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `02bc355b62ae52b54d127320a60745d8f373b54aec2291b61e1bde2272b9aa5a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LgtPenaltyIncompleteDeclaration:
  # Art. 192 LGT: declaraciones o documentos incompletos o incorrectos para practicar liquidaciones.
  # Art. 192.1: la infracción no se comete «salvo que se regularice con arreglo al artículo 27 de
  # esta ley», así que el hecho entra como booleano del llamador y `infringement_exists` publica la
  # exclusión; la clase, la base y los porcentajes describen la infracción cuando se comete.
  input declaration_filed content boolean
  input assessment_amount content money
  input amount_resulting_from_declared_data content money
  input ocultation_exists content boolean
  input fraudulent_means_used content boolean
  input false_or_falsified_documents_used content boolean
  input incorrect_bookkeeping_incidence_share content decimal
  input regularisation_under_article_27 content boolean
  internal sanction_base_amount content money
  output infringement_exists content boolean
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output minimum_penalty_percentage content decimal
  output maximum_penalty_percentage content decimal

declaration scope LgtPenaltyImproperRefunds:
  # Art. 193 LGT: obtener indebidamente devoluciones derivadas de la normativa de cada tributo.
  input refund_obtained_amount content money
  input ocultation_exists content boolean
  input fraudulent_means_used content boolean
  input false_or_falsified_documents_used content boolean
  input incorrect_bookkeeping_incidence_share content decimal
  output infringement_class content Lgt_penalty_common_rules.LgtInfringementClass
  output sanction_base content money
  output minimum_penalty_percentage content decimal
  output maximum_penalty_percentage content decimal
```
