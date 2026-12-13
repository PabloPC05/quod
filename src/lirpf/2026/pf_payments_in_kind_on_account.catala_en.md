> Module Pf_payments_in_kind_on_account

# W4-PF-06 — Ingresos a cuenta sobre retribuciones en especie del trabajo y del capital mobiliario

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/pagos_a_cuenta.json`, ticket `W4-PF-06`; artículos: RIRPF 102, RIRPF 103). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6131ff57f9a3f6e4dbeabcaa7ccdf17c6a42f68df658437036c1f4c3dedee47e`) al implementar el bloque `catala`.

```catala-metadata
declaration scope PfEmploymentPaymentInKindOnAccount:
  # Art. 102.1 RIRPF: la cuantía del ingreso a cuenta es el resultado de aplicar al valor de la
  # retribución en especie, determinado conforme al art. 43.1 LIRPF, el tipo que corresponda de los
  # previstos en el art. 80 RIRPF. El tipo llega como entrada de
  # Withholdings.EmploymentWithholdingRate o de Withholdings.FixedWithholdings (W1-18).
  # `payment_on_account_required` no depende del importe: la única exclusión es la del art.
  # 102.2 y una cuantía que redondea a cero no extingue la obligación (ADR 028 §6.2).
  input payment_in_kind_value content money
  input employment_withholding_rate content decimal
  # Art. 102.2: no existe obligación de ingresar a cuenta por las contribuciones satisfechas por
  # los promotores de planes de pensiones, de planes de previsión social empresarial y de
  # mutualidades de previsión social que reduzcan la base imponible.
  input promoter_contribution_to_pension_plan_reducing_tax_base content boolean
  output payment_on_account_required content boolean
  output payment_on_account_amount content money

declaration scope PfMovableCapitalPaymentInKindOnAccount:
  # Art. 103.1 RIRPF: el porcentaje del art. 101.4 LIRPF sobre el resultado de incrementar en un 20
  # por ciento el valor de adquisición o el coste para el pagador. El porcentaje se consume de
  # Withholdings.FixedWithholdings (W1-18).
  input acquisition_value_or_cost_for_payer content money
  input movable_capital_withholding_rate content decimal
  # Art. 103.2: cuando la obligación nace del ajuste secundario del art. 18.11 LIS, la base es la
  # diferencia entre el valor convenido y el valor de mercado.
  input secondary_adjustment_under_article_18_11_lis content boolean
  input agreed_value content money
  input market_value content money
  # La base del art. 103.1 es el resultado de incrementar el valor en un 20 por ciento: un
  # intermedio de una sola cadena, que se arrastra en `decimal` para no redondear dos veces
  # (ADR 003 §3.c.1 y §3.d.1; ADR 023 §1.2; ADR 028 §6.1). La conversión a `money` es única, en
  # el importe.
  internal payment_on_account_base content decimal
  output payment_on_account_amount content money
```
