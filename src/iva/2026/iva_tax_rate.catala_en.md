> Module Iva_tax_rate
> Using Fiscal_types

# W4-IVA-04 — Tipos impositivos: tipo general del 21 por ciento, tipos reducidos del 10, 4 y 0 por ciento y calificación de la operación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-04`; artículos: LIVA 90, LIVA 91). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `01632e13c0c55c3d8d6eabcb897a3c340260fbe0a2dc4a2514aeb36a9336047c`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaOperationQualification:
  # Arts. 4 y 5 con el art. 7 y las exenciones de los arts. 20 a 25: la sujeción
  # y la exención entran calificadas por el llamador y no se enumeran.
  -- SubjectAndNotExempt
  -- Exempt
  -- NotSubject

declaration enumeration IvaTaxRateClass:
  # Art. 90.uno: 21 por ciento. Art. 91.uno: 10 por ciento. Art. 91.dos: 4 por
  # ciento. Art. 91.cuatro: 0 por ciento.
  -- GeneralRate
  -- ReducedRate
  -- SuperReducedRate
  -- ZeroRate

declaration scope IvaTaxableEvent:
  # Arts. 4, 5, 7 y 20 a 25: consecuencia de la calificación de la operación.
  input operation_qualification content IvaOperationQualification
  output is_subject_to_tax content boolean
  output is_exempt_from_tax content boolean
  output is_taxable_operation content boolean

declaration scope IvaTaxRate:
  # Art. 90.uno y dos y art. 91: tipo aplicable a la operación.
  input operation_qualification content IvaOperationQualification
  input operation_rate_class content IvaTaxRateClass
  input accrual_date content date
  output applicable_rate_class content IvaTaxRateClass
  output applicable_tax_rate content decimal
  output tax_rate_applies content boolean

declaration scope IvaTaxAmount:
  # Arts. 90 y 91 sobre la base imponible de los arts. 78 y 79: cuota devengada,
  # con un único redondeo al céntimo.
  input taxable_base content money
  input operation_qualification content IvaOperationQualification
  input operation_rate_class content IvaTaxRateClass
  input accrual_date content date
  internal vat_rate content decimal
  output accrued_vat_amount content money
```
