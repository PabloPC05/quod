> Module Iva_deduction_limits
> Using Fiscal_types

# W4-IVA-06 — Limitaciones y exclusiones del derecho a deducir: afectación, vehículos y gastos excluidos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-06`; artículos: LIVA 95, LIVA 96). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8a65da66489cc3419a7591e5b6e7b852fc690d009f3f0c3044b124f01950070c`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaNonAffectationClass:
  # Art. 95.dos, números 1.º a 5.º
  -- UsedAlternatelyInNonBusinessActivities
  -- UsedSimultaneouslyInBusinessAndPrivateNeeds
  -- NotRecordedInOfficialBooksOrRegisters
  -- NotIntegratedInBusinessAssets
  -- UsedForPersonalNeedsOfTheTaxpayerOrStaff

declaration scope IvaAffectationDeduction:
  # Art. 95.uno y 95.dos: bienes que no se afectan directa y exclusivamente.
  # `non_affectation_class` es opcional: ausente significa que no concurre
  # ninguna de las cinco causas enumeradas del 95.dos, sea porque el bien está
  # afecto directa y exclusivamente (95.uno) o porque la causa de no afectación
  # es una de las que el precepto admite «entre otros» (ADR 022 §2).
  input goods_affected_directly_and_exclusively content boolean
  input non_affectation_class content optional of IvaNonAffectationClass
  # Art. 95.dos.5.º, excepción final: el alojamiento gratuito en los locales o
  # instalaciones de la empresa del personal encargado de la vigilancia y
  # seguridad de los mismos y los servicios económicos y socio-culturales del
  # personal al servicio de la actividad quedan fuera del número 5.º, luego no
  # caen en la no afectación y se deducen (ADR 022 §2).
  input free_lodging_for_surveillance_and_security_staff content boolean
  input economic_and_socio_cultural_services_for_staff content boolean
  output deductible_share content decimal

declaration enumeration IvaVehicleClass:
  # Art. 95.tres, regla 2.ª
  -- PassengerCarTrailerMotorcycleOrMoped
  -- OtherInvestmentGood

declaration scope IvaInvestmentGoodsAffectationDeduction:
  # Art. 95.tres: presunción del 50 por 100 y supuestos del 100 por 100.
  input vehicle_class content IvaVehicleClass
  input vehicle_in_full_attribution_list content boolean
  input expected_business_use_share content decimal
  input proven_effective_business_use_share content optional of decimal
  internal presumed_share content decimal
  # Art. 95.tres.3.ª: `applied_business_use_share` es la fracción aplicada
  # inicialmente —el grado previsible de la regla 1.ª o la presunción del 50 o
  # del 100 por 100 de la regla 2.ª— y nunca el grado efectivo acreditado, que es
  # el que obliga a regularizar por el procedimiento del capítulo I del título
  # VIII (ADR 022 §2).
  output applied_business_use_share content decimal
  output regularisation_required content boolean

declaration enumeration IvaNonDeductibleExpenseClass:
  # Art. 96.uno, números 1.º, 3.º, 4.º, 5.º y 6.º
  -- JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  -- FoodBeveragesAndTobacco
  -- ShowsAndRecreationalServices
  -- AttentionToClientsEmployeesOrThirdParties
  -- TravelAccommodationAndRestorationServices

declaration scope IvaNonDeductibleExpenses:
  # Art. 96.uno, 96.dos y 96.tres: exclusiones y restricciones del derecho a
  # deducir.
  input expense_class content IvaNonDeductibleExpenseClass
  input quota_amount content money
  input free_samples_or_low_value_advertising content boolean
  # Cubre las dos excepciones que el art. 96.dos enuncia por separado —número 2.º, bienes
  # destinados exclusivamente a ser objeto de entrega o cesión de uso a título oneroso, y
  # número 3.º, servicios recibidos para ser prestados como tales a título oneroso—, porque
  # el hecho que las activa es el mismo y la interfaz tiene un solo booleano (ADR 026 §3.2).
  input destined_to_be_delivered_for_consideration content boolean
  input exclusively_industrial_commercial_agrarian_clinical_or_scientific content boolean
  input fiscally_deductible_for_irpf_or_corporate_income_tax content boolean
  internal deduction_allowed content boolean
  # Las excepciones de los números 5.º a) y b) y 6.º del apartado uno y de los números 1.º a
  # 3.º del apartado dos son hechos independientes que pueden concurrir sobre la misma
  # cuota: la regla que las exprese no puede levantar `Conflict` ni usar condiciones
  # negativas, y una cadena de `exception` de la misma consecuencia las resuelve como la
  # disyunción que la Ley enuncia (ADR 003 §4.3 y ADR 026 §3.2).
  # `deductible_amount` es una deducción en cuota y se acota en $0: una cuota soportada
  # negativa no minora la liquidación por debajo de cero (ADR 003 §4.1, ADR 023 §2 y
  # ADR 026 §3.1).
  output deductible_amount content money
  output prorrata_rule_applies content boolean
```
