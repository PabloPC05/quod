> Using Iva_simplified_settlement

# Tests de frontera — `Iva_simplified_settlement` (W4-IVR-02)

_Arts. 123 LIVA y 38, 39 y 42 RIVA. El régimen simplificado determina la cuota por índices y módulos y
deduce las cuotas soportadas en el orden A → B → C del art. 123.uno. Los importes esperados se calculan
con la aritmética de `money` documentada en `src/core/fiscal_types.catala_en.md` §4 (dos decimales,
redondeo alejándose de cero en cada operación) y con una sola conversión por magnitud compuesta
(ADR 003 §3.d)._

## Umbrales del ticket

| Umbral | Precepto | Casos |
| --- | --- | --- |
| `$0` | art. 123.uno.A) a C): «la cuota a ingresar puede resultar nula y el resultado puede ser negativo antes del importe mínimo de RIVA 38.1, párrafo segundo» | cuota devengada y deducciones a `$0` con el resultado en `$0`; cuota devengada de `$0.01`; cuota devengada de `$0` con cuotas soportadas positivas y cuota a ingresar nula; cuotas de activos fijos de `-$400.00` con deducción y cuota a ingresar en `$0` (letra C), ADR 027 §4.2) |
| `1 %` | art. 123.uno.A), letra e): el 1 por ciento de la cuota devengada del párrafo primero en concepto de cuotas soportadas de difícil justificación | cuota devengada de `$0` y de `$0.01` (producto nulo al céntimo), de `$99.99` (0,9999 → `$1.00`), de `$100.00` (`$1.00`) y de `$100.01` (1,0001 → `$1.00`) |

## Clases de entrada del ticket

| Clase | Caso |
| --- | --- |
| `negative_money` | cuotas soportadas negativas (`input_vat_on_current_operations` en `-$1,000.00`, la bolsa común en `-$200.00` y cuotas de desplazamiento y hostelería en `-$800.00` sobre una base de `$500.00`), activos fijos negativos (`input_vat_on_fixed_assets` en `-$400.00`) y un resultado anual negativo en el ingreso a cuenta (`annual_settlement_result` en `-$1,000.00`): los suelos y el signo se comprueban en los dos sentidos (ADR 003 §4.1) |

## 1. Cuota anual del régimen simplificado (`IvaSimplifiedAnnualSettlement`)

```catala
#[test]
declaration scope Test_W4IVR02_All_Zero:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_One_Cent_Accrued:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Hard_To_Justify_One_Percent:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Hard_To_Justify_Ninety_Nine_Cents:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Hard_To_Justify_One_Hundred:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Hard_To_Justify_One_Hundred_And_One_Cent:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Travel_Excluded_In_Determined_Premises:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Travel_Deductible_Outside_Determined_Premises:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Common_Acquisitions_Half_Effective_Use:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Common_Acquisitions_Full_Effective_Use:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Common_Acquisitions_Zero_Effective_Use:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Common_Acquisitions_Share_Capped_Above:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Common_Acquisitions_Share_Capped_Below:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Agricultural_Compensations_Added:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Negative_Agricultural_Compensations_Floor:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Letter_B_Operations_Added:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Letter_C_Fixed_Assets:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Minimum_Amount_Lifts_The_Result:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Minimum_Amount_Does_Not_Lower_The_Result:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Negative_Result_And_Zero_Minimum:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Negative_Input_Current_Operations:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Travel_Above_Current_Operations:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Negative_Common_Acquisitions_Floor:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Travel_Excluded_With_Common_Acquisitions:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement

#[test]
declaration scope Test_W4IVR02_Negative_Fixed_Assets_Floor:
  output settlement scope Iva_simplified_settlement.IvaSimplifiedAnnualSettlement
```

```catala
scope Test_W4IVR02_All_Zero:
  # -- accrued_vat_and_retail_surcharge_from_modules: $0.00 (art. 123.uno.A), párrafo primero)
  # -- input_vat_on_current_operations: $0.00 (párrafo segundo)
  # -- input_vat_on_travel_hospitality_and_restaurants: $0.00 (letra a))
  # -- activity_is_carried_out_in_determined_premises: false (letra a))
  # -- input_vat_on_agricultural_compensations_paid: $0.00 (letra d))
  # -- effective_use_share_of_common_acquisitions: 0.0 (letra c))
  # -- vat_on_intra_community_acquisitions: $0.00 (letra B) 1.º)
  # -- vat_on_reverse_charge_operations: $0.00 (letra B) 2.º)
  # -- vat_on_fixed_asset_disposals: $0.00 (letra B) 3.º)
  # -- input_vat_on_fixed_assets: $0.00 (letra C))
  # -- minimum_amount_fixed_by_the_minister: $0.00 (RIVA 38.1, párrafo segundo: sin mínimo)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 0.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  assertion settlement.deductible_input_vat = $0.00
  assertion settlement.settlement_result = $0.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_One_Cent_Accrued:
  # -- accrued_vat_and_retail_surcharge_from_modules: $0.01 (art. 123.uno.A), párrafo primero)
  # -- effective_use_share_of_common_acquisitions: 1.0 (letra c): sin adquisiciones comunes)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.01
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # El 1 por ciento de un céntimo son 0,0001 y el producto se redondea al céntimo.
  assertion settlement.deductible_input_vat = $0.00
  assertion settlement.settlement_result = $0.01
  assertion settlement.amount_to_be_paid = $0.01

scope Test_W4IVR02_Hard_To_Justify_One_Percent:
  # -- accrued_vat_and_retail_surcharge_from_modules: $10,000.00 (art. 123.uno.A), párrafo primero)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Art. 123.uno.A), letra e): 1 por ciento de 10.000,00 = 100,00.
  assertion settlement.deductible_input_vat = $100.00
  assertion settlement.settlement_result = $9,900.00
  assertion settlement.amount_to_be_paid = $9,900.00

scope Test_W4IVR02_Hard_To_Justify_Ninety_Nine_Cents:
  # -- accrued_vat_and_retail_surcharge_from_modules: $99.99 (art. 123.uno.A), letra e))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $99.99
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # 99,99 × 1 % = 0,9999: el único redondeo del producto da 1,00.
  assertion settlement.deductible_input_vat = $1.00
  assertion settlement.settlement_result = $98.99

scope Test_W4IVR02_Hard_To_Justify_One_Hundred:
  # -- accrued_vat_and_retail_surcharge_from_modules: $100.00 (art. 123.uno.A), letra e))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $100.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  assertion settlement.deductible_input_vat = $1.00
  assertion settlement.settlement_result = $99.00

scope Test_W4IVR02_Hard_To_Justify_One_Hundred_And_One_Cent:
  # -- accrued_vat_and_retail_surcharge_from_modules: $100.01 (art. 123.uno.A), letra e))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $100.01
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # 100,01 × 1 % = 1,0001: un solo redondeo, 1,00.
  assertion settlement.deductible_input_vat = $1.00
  assertion settlement.settlement_result = $99.01

scope Test_W4IVR02_Travel_Excluded_In_Determined_Premises:
  # -- accrued_vat_and_retail_surcharge_from_modules: $10,000.00
  # -- input_vat_on_current_operations: $1,000.00 (incluye las cuotas de la letra a))
  # -- input_vat_on_travel_hospitality_and_restaurants: $200.00 (letra a))
  # -- activity_is_carried_out_in_determined_premises: true (letra a))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition settlement.input_vat_on_current_operations equals $1,000.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $200.00
  definition settlement.activity_is_carried_out_in_determined_premises equals true
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Deducible: (1.000,00 − 200,00) + 1 por ciento de 10.000,00 = 800,00 + 100,00.
  assertion settlement.deductible_input_vat = $900.00
  assertion settlement.settlement_result = $9,100.00

scope Test_W4IVR02_Travel_Deductible_Outside_Determined_Premises:
  # -- input_vat_on_current_operations: $1,000.00, con $200.00 de viajes, hostelería y
  #    restauración que son deducibles porque la actividad no se desarrolla en local
  #    determinado (art. 123.uno.A), letra a), a contrario)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $10,000.00
  definition settlement.input_vat_on_current_operations equals $1,000.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $200.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  assertion settlement.deductible_input_vat = $1,100.00
  assertion settlement.settlement_result = $8,900.00

scope Test_W4IVR02_Common_Acquisitions_Half_Effective_Use:
  # -- input_vat_on_current_operations: $800.00 (operaciones corrientes afectadas solo a esta
  #    actividad, párrafo segundo)
  # -- input_vat_on_common_acquisitions: $200.00 (adquisiciones comunes a dos actividades, letra c))
  # -- effective_use_share_of_common_acquisitions: 0.5 (art. 123.uno.A), letra c))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $800.00
  definition settlement.input_vat_on_common_acquisitions equals $200.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 0.5
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Art. 123.uno.A), letra c): el prorrateo alcanza solo a la bolsa común; la fracción no
  # toca las operaciones corrientes afectadas solo a esta actividad: 800,00 + 200,00 × 0,5.
  # El resultado antes del mínimo conserva su signo: 0,00 − 900,00.
  # Sin mínimo en la Orden, la cuota a ingresar es nula y no negativa.
  assertion settlement.deductible_input_vat = $900.00
  assertion settlement.settlement_result = $0.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Common_Acquisitions_Full_Effective_Use:
  # -- input_vat_on_current_operations: $800.00 (operaciones corrientes no comunes)
  # -- input_vat_on_common_acquisitions: $200.00 (adquisiciones comunes)
  # -- effective_use_share_of_common_acquisitions: 1.0 (letra c): el prorrateo no minora)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $800.00
  definition settlement.input_vat_on_common_acquisitions equals $200.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # 800,00 + 200,00 × 1,0 = 1.000,00.
  assertion settlement.deductible_input_vat = $1,000.00
  assertion settlement.settlement_result = $0.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Common_Acquisitions_Zero_Effective_Use:
  # -- input_vat_on_current_operations: $800.00 (operaciones corrientes no comunes: no se
  #    prorratean)
  # -- input_vat_on_common_acquisitions: $200.00 (adquisiciones comunes)
  # -- effective_use_share_of_common_acquisitions: 0.0 (letra c): ninguna utilización en
  #    la actividad, así que la cuota a deducir de la bolsa común es nula
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals $800.00
  definition settlement.input_vat_on_common_acquisitions equals $200.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 0.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Deducible: 800,00 de operaciones corrientes no comunes + 0,00 de la bolsa común (200,00 ×
  # 0,0) + 1 por ciento de 1.000,00 de difícil justificación.
  assertion settlement.deductible_input_vat = $810.00
  assertion settlement.settlement_result = $190.00
  assertion settlement.amount_to_be_paid = $190.00

scope Test_W4IVR02_Common_Acquisitions_Share_Capped_Above:
  # -- effective_use_share_of_common_acquisitions: 1.5 (entrada fuera de dominio: una
  #    fracción de utilización se acota en 1, ADR 003 §3.e.2)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $800.00
  definition settlement.input_vat_on_common_acquisitions equals $200.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.5
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # La fracción acotada en 1,0: 800,00 + 200,00 × 1,0 = 1.000,00.
  assertion settlement.deductible_input_vat = $1,000.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Common_Acquisitions_Share_Capped_Below:
  # -- effective_use_share_of_common_acquisitions: -0.5 (entrada fuera de dominio: se
  #    acota en 0, ADR 003 §3.e.2)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $800.00
  definition settlement.input_vat_on_common_acquisitions equals $200.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals -0.5
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # La fracción acotada en 0,0: 800,00 + 200,00 × 0,0 = 800,00.
  assertion settlement.deductible_input_vat = $800.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Negative_Common_Acquisitions_Floor:
  # -- input_vat_on_current_operations: $800.00 (operaciones corrientes no comunes)
  # -- input_vat_on_common_acquisitions: -$200.00 (entrada fuera de dominio: unas cuotas
  #    soportadas no pueden ser negativas); el suelo por sumando del ADR 003 §4.1 la deja en $0
  # -- effective_use_share_of_common_acquisitions: 0.5 (letra c))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $800.00
  definition settlement.input_vat_on_common_acquisitions equals -$200.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 0.5
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # El sumando común prorrateado (−100,00) no resta de la deducción: 800,00.
  assertion settlement.deductible_input_vat = $800.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Travel_Excluded_With_Common_Acquisitions:
  # -- input_vat_on_current_operations: $1,000.00, con $200.00 de viajes, hostelería y
  #    restauración (letra a))
  # -- input_vat_on_common_acquisitions: $400.00 (adquisiciones comunes, sin cuotas de la
  #    letra a): el llamador no las incluye en esta bolsa, ADR 027 §4.2)
  # -- effective_use_share_of_common_acquisitions: 0.5 (letra c))
  # -- activity_is_carried_out_in_determined_premises: true (letra a))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $1,000.00
  definition settlement.input_vat_on_common_acquisitions equals $400.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $200.00
  definition settlement.activity_is_carried_out_in_determined_premises equals true
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 0.5
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # La letra a) resta los viajes de la bolsa no común y no alcanza a la común, que se
  # prorratea: (1.000,00 − 200,00) + 400,00 × 0,5 = 800,00 + 200,00.
  assertion settlement.deductible_input_vat = $1,000.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Negative_Fixed_Assets_Floor:
  # -- input_vat_on_fixed_assets: -$400.00 (entrada fuera de dominio: unas cuotas soportadas
  #    de activos fijos no pueden ser negativas); la letra C) es una deducción en cuota y su
  #    sumando se acota en $0 (ADR 023 §2 y ADR 027 §4.2)
  # -- el resto de las entradas, en $0.00
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals -$400.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Unas cuotas de activos fijos negativas no son una deducción negativa ni aumentan la
  # cuota a ingresar: la deducción total queda en 0,00 y la cuota a ingresar también.
  assertion settlement.deductible_input_vat = $0.00
  assertion settlement.settlement_result = $0.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Agricultural_Compensations_Added:
  # -- input_vat_on_agricultural_compensations_paid: $300.00 (art. 123.uno.A), letra d))
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $300.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Deducible: 300,00 + 1 por ciento de 1.000,00.
  assertion settlement.deductible_input_vat = $310.00
  assertion settlement.settlement_result = $690.00

scope Test_W4IVR02_Negative_Agricultural_Compensations_Floor:
  # -- input_vat_on_agricultural_compensations_paid: -$50.00 (entrada fuera de dominio)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals -$50.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Cada sumando lleva su suelo de $0 (ADR 003 §4.1): el sumando negativo no resta.
  assertion settlement.deductible_input_vat = $10.00
  assertion settlement.settlement_result = $990.00

scope Test_W4IVR02_Letter_B_Operations_Added:
  # -- vat_on_intra_community_acquisitions: $500.00 (art. 123.uno.B) 1.º)
  # -- vat_on_reverse_charge_operations: $700.00 (letra B) 2.º, art. 84.uno.2.º)
  # -- vat_on_fixed_asset_disposals: $900.00 (letra B) 3.º)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $500.00
  definition settlement.vat_on_reverse_charge_operations equals $700.00
  definition settlement.vat_on_fixed_asset_disposals equals $900.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Resultado de la letra A): 1.000,00 − 10,00; después se añaden las tres de la letra B).
  assertion settlement.deductible_input_vat = $10.00
  assertion settlement.settlement_result = $3,090.00

scope Test_W4IVR02_Letter_C_Fixed_Assets:
  # -- input_vat_on_fixed_assets: $400.00 (art. 123.uno.C); RIVA 38.2)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $400.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  # Cuotas soportadas deducibles del año: corrientes (10,00) y de activos fijos (400,00).
  assertion settlement.deductible_input_vat = $410.00
  assertion settlement.settlement_result = $590.00

scope Test_W4IVR02_Minimum_Amount_Lifts_The_Result:
  # -- minimum_amount_fixed_by_the_minister: $1,000.00 (RIVA 38.1, párrafo segundo)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $1,000.00
  assertion settlement.deductible_input_vat = $10.00
  assertion settlement.settlement_result = $1,000.00
  assertion settlement.amount_to_be_paid = $1,000.00

scope Test_W4IVR02_Minimum_Amount_Does_Not_Lower_The_Result:
  # -- minimum_amount_fixed_by_the_minister: $500.00 (por debajo del resultado: no lo minora)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals $0.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $500.00
  assertion settlement.deductible_input_vat = $10.00
  assertion settlement.settlement_result = $990.00
  assertion settlement.amount_to_be_paid = $990.00

scope Test_W4IVR02_Negative_Result_And_Zero_Minimum:
  # -- cuota devengada y cuotas soportadas de modo que el resultado antes del mínimo sea
  #    negativo y la Orden no fije mínimo: la cuota a ingresar es nula, no negativa
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $0.01
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  assertion settlement.deductible_input_vat = $0.01
  assertion settlement.settlement_result = $0.00
  assertion settlement.amount_to_be_paid = $0.00

scope Test_W4IVR02_Negative_Input_Current_Operations:
  # -- input_vat_on_current_operations: -$1,000.00 (entrada fuera de dominio: unas cuotas
  #    soportadas no pueden ser negativas); el suelo del ADR 003 §4.1 la deja en $0
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $1,000.00
  definition settlement.input_vat_on_current_operations equals -$1,000.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $0.00
  definition settlement.activity_is_carried_out_in_determined_premises equals false
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  assertion settlement.deductible_input_vat = $10.00
  assertion settlement.settlement_result = $990.00

scope Test_W4IVR02_Travel_Above_Current_Operations:
  # -- input_vat_on_current_operations: $500.00 con $800.00 de desplazamiento, hostelería
  #    y restauración: la diferencia es negativa y la letra a) no puede generar una
  #    deducción negativa, así que el suelo de $0 la deja en $0 (ADR 003 §4.1)
  definition settlement.accrued_vat_and_retail_surcharge_from_modules equals $0.00
  definition settlement.input_vat_on_current_operations equals $500.00
  definition settlement.input_vat_on_common_acquisitions equals $0.00
  definition settlement.input_vat_on_travel_hospitality_and_restaurants equals $800.00
  definition settlement.activity_is_carried_out_in_determined_premises equals true
  definition settlement.input_vat_on_agricultural_compensations_paid equals $0.00
  definition settlement.effective_use_share_of_common_acquisitions equals 1.0
  definition settlement.vat_on_intra_community_acquisitions equals $0.00
  definition settlement.vat_on_reverse_charge_operations equals $0.00
  definition settlement.vat_on_fixed_asset_disposals equals $0.00
  definition settlement.input_vat_on_fixed_assets equals $0.00
  definition settlement.minimum_amount_fixed_by_the_minister equals $0.00
  assertion settlement.deductible_input_vat = $0.00
  assertion settlement.settlement_result = $0.00
  assertion settlement.amount_to_be_paid = $0.00
```

## 2. Periodificación: ingreso a cuenta y declaración final (`IvaSimplifiedInstalmentPayments`)

```catala
#[test]
declaration scope Test_W4IVR02_Instalments_First_Quarter:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_After_Three_Quarters:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_Share_Zero:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_Share_One:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_Share_Capped_Above:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_Share_Capped_Below:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_Rounded_To_The_Cent:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_Negative_Annual_Result:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments

#[test]
declaration scope Test_W4IVR02_Instalments_Zero_Annual_Result:
  output instalments scope Iva_simplified_settlement.IvaSimplifiedInstalmentPayments
```

```catala
scope Test_W4IVR02_Instalments_First_Quarter:
  # -- annual_settlement_result: $1,000.00 (art. 39, párrafo primero, RIVA)
  # -- ministerial_instalment_share: 0.25 (procedimiento del Ministro)
  # -- instalments_already_made: 0
  definition instalments.annual_settlement_result equals $1,000.00
  definition instalments.ministerial_instalment_share equals 0.25
  definition instalments.instalments_already_made equals 0
  assertion instalments.instalment_amount = $250.00
  assertion instalments.final_declaration_amount = $1,000.00

scope Test_W4IVR02_Instalments_After_Three_Quarters:
  # -- instalments_already_made: 3 (los tres primeros trimestres del año natural)
  definition instalments.annual_settlement_result equals $1,000.00
  definition instalments.ministerial_instalment_share equals 0.25
  definition instalments.instalments_already_made equals 3
  assertion instalments.instalment_amount = $250.00
  assertion instalments.final_declaration_amount = $250.00

scope Test_W4IVR02_Instalments_Share_Zero:
  # -- ministerial_instalment_share: 0.0 (no hay parte a ingresar a cuenta)
  definition instalments.annual_settlement_result equals $1,000.00
  definition instalments.ministerial_instalment_share equals 0.0
  definition instalments.instalments_already_made equals 3
  assertion instalments.instalment_amount = $0.00
  assertion instalments.final_declaration_amount = $1,000.00

scope Test_W4IVR02_Instalments_Share_One:
  # -- ministerial_instalment_share: 1.0 (se ingresa a cuenta el resultado entero)
  definition instalments.annual_settlement_result equals $1,000.00
  definition instalments.ministerial_instalment_share equals 1.0
  definition instalments.instalments_already_made equals 1
  assertion instalments.instalment_amount = $1,000.00
  assertion instalments.final_declaration_amount = $0.00

scope Test_W4IVR02_Instalments_Share_Capped_Above:
  # -- ministerial_instalment_share: 1.5 (fuera de dominio: la fracción se acota en 1,
  #    ADR 003 §3.e.2)
  definition instalments.annual_settlement_result equals $1,000.00
  definition instalments.ministerial_instalment_share equals 1.5
  definition instalments.instalments_already_made equals 0
  assertion instalments.instalment_amount = $1,000.00

scope Test_W4IVR02_Instalments_Share_Capped_Below:
  # -- ministerial_instalment_share: -0.25 (fuera de dominio: se acota en 0)
  definition instalments.annual_settlement_result equals $1,000.00
  definition instalments.ministerial_instalment_share equals -0.25
  definition instalments.instalments_already_made equals 0
  assertion instalments.instalment_amount = $0.00
  assertion instalments.final_declaration_amount = $1,000.00

scope Test_W4IVR02_Instalments_Rounded_To_The_Cent:
  # -- annual_settlement_result: $1,000.01 con una parte del 25 % da 250,0025: un solo
  #    redondeo al céntimo (ADR 003 §3.d.1)
  definition instalments.annual_settlement_result equals $1,000.01
  definition instalments.ministerial_instalment_share equals 0.25
  definition instalments.instalments_already_made equals 3
  assertion instalments.instalment_amount = $250.00
  assertion instalments.final_declaration_amount = $250.01

scope Test_W4IVR02_Instalments_Negative_Annual_Result:
  # -- annual_settlement_result: -$1,000.00 (resultado negativo del año: el signo se
  #    conserva, ADR 003 §4.1)
  definition instalments.annual_settlement_result equals -$1,000.00
  definition instalments.ministerial_instalment_share equals 0.25
  definition instalments.instalments_already_made equals 3
  assertion instalments.instalment_amount = -$250.00
  assertion instalments.final_declaration_amount = -$250.00

scope Test_W4IVR02_Instalments_Zero_Annual_Result:
  # -- annual_settlement_result: $0.00 (el umbral `$0` del ticket en el ingreso a cuenta)
  definition instalments.annual_settlement_result equals $0.00
  definition instalments.ministerial_instalment_share equals 0.25
  definition instalments.instalments_already_made equals 2
  assertion instalments.instalment_amount = $0.00
  assertion instalments.final_declaration_amount = $0.00
```
