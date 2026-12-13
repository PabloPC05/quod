> Using Iva_deduction_limits

# Tests (Coder) — W4-IVA-06 Limitaciones y exclusiones del derecho a deducir (LIVA 95 y 96)

Cubre los tres `scope` del módulo: la afectación del art. 95.uno y las cinco causas del apartado dos
(`IvaAffectationDeduction`), la presunción del 50 y del 100 por 100 y la regularización del art.
95.tres (`IvaInvestmentGoodsAffectationDeduction`) y las exclusiones y vías de rescate del art. 96
(`IvaNonDeductibleExpenses`).

Umbrales del backlog, con sus tres literales cada uno. Los tres son porcentajes, así que la frontera
se prueba sobre la fracción de utilización empresarial, que es lo que el módulo publica:

- **0 %.** El art. 95.uno deja la fracción en 0 cuando el bien no se afecta en ninguna proporción y
  el art. 96.uno excluye las cuotas «en ninguna proporción». En la regla 1.ª del art. 95.tres el
  grado previsible se prueba en `-1 %` (que la acotación `[0, 1]` lleva a `0`, porque un grado
  negativo es un dato fuera de dominio), en `0 %` y en `1 %`. El importe `$0` se prueba en `$0.00` y
  en `$0.01`.
- **50 %.** La regla 2.ª del art. 95.tres presume los vehículos afectados «en la proporción del 50
  por 100»: un grado previsible del `49.99 %` no desplaza la presunción, y el `50 %` exacto y el
  `50.01 %` tampoco; en los demás bienes de inversión el grado previsible se publica tal cual y se
  fija en `49.99 %`, `50 %` y `50.01 %`.
- **100 %.** La regla 2.ª, párrafo segundo, presume el 100 por 100 en los vehículos de las letras a)
  a f): el grado previsible del `99.99 %` no la desplaza, el `100 %` exacto da la unidad y un
  `100.01 %` se acota en `1`, porque la fracción que prorratea no pasa del total.

La clase de entrada obligatoria del ticket, `negative_money`, se cubre con una cuota soportada de
`-$1,000.00` en las dos ramas del art. 96: con la deducción reconocida devuelve `$0.00`, porque toda
deducción en cuota se acota en `$0` (ADR 003 §4.1 y ADR 026 §3.1), y con la cuota excluida devuelve
también `$0.00`.

Los importes y las fracciones esperados están calculados a mano desde los arts. 95 y 96 y desde la
`catala-metadata` congelada, sin ejecutar el módulo.

## 1. Art. 95.uno y 95.dos — la afectación directa y exclusiva y sus cinco causas

```catala
#[test]
declaration scope Test_W4IVA06_Coder_Afectacion_Directa_Y_Exclusiva:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Afectacion_Directa_Y_Exclusiva:
  # Art. 95.uno: el bien afecto directa y exclusivamente a la actividad se deduce íntegro, y
  # `Absent` en la clase significa que no concurre ninguna de las cinco causas del apartado dos.
  definition result.goods_affected_directly_and_exclusively equals true
  definition result.non_affectation_class equals Absent
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 100%

#[test]
declaration scope Test_W4IVA06_Coder_Sin_Afectacion_Por_Causa_No_Enumerada:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Sin_Afectacion_Por_Causa_No_Enumerada:
  # Art. 95.dos, «entre otros»: la no afectación por una causa que el precepto no enumera deja la
  # fracción en 0 sin obligar al llamador a afirmar una de las cinco.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Absent
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0.0

#[test]
declaration scope Test_W4IVA06_Coder_Causa_1_Alternativos:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_1_Alternativos:
  # Art. 95.dos.1.º: bienes destinados habitualmente a la actividad y a otras de naturaleza no
  # empresarial por períodos de tiempo alternativos.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedAlternatelyInNonBusinessActivities
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0.0

#[test]
declaration scope Test_W4IVA06_Coder_Causa_2_Simultaneos:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_2_Simultaneos:
  # Art. 95.dos.2.º: bienes o servicios utilizados simultáneamente para la actividad y para
  # necesidades privadas.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedSimultaneouslyInBusinessAndPrivateNeeds
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0.0

#[test]
declaration scope Test_W4IVA06_Coder_Causa_3_Sin_Contabilidad:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_3_Sin_Contabilidad:
  # Art. 95.dos.3.º: bienes o derechos que no figuran en la contabilidad o registros oficiales.
  # El art. 95.tres.5.ª añade que estos bienes no se entienden afectos en ninguna proporción.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content NotRecordedInOfficialBooksOrRegisters
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0.0

#[test]
declaration scope Test_W4IVA06_Coder_Causa_4_No_Integrados:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_4_No_Integrados:
  # Art. 95.dos.4.º: bienes y derechos adquiridos que no se integran en el patrimonio empresarial.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content NotIntegratedInBusinessAssets
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0.0

#[test]
declaration scope Test_W4IVA06_Coder_Causa_5_Sin_Excepcion:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_5_Sin_Excepcion:
  # Art. 95.dos.5.º sin ninguna de sus dos excepciones: el bien destinado a necesidades personales
  # del empresario o del personal no se afecta.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 0.0

#[test]
declaration scope Test_W4IVA06_Coder_Causa_5_Alojamiento_Gratuito:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_5_Alojamiento_Gratuito:
  # Art. 95.dos.5.º, excepción final: «los destinados al alojamiento gratuito en los locales o
  # instalaciones de la empresa del personal encargado de la vigilancia y seguridad».
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals true
  definition result.economic_and_socio_cultural_services_for_staff equals false
  assertion result.deductible_share = 100%

#[test]
declaration scope Test_W4IVA06_Coder_Causa_5_Servicios_Socio_Culturales:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_5_Servicios_Socio_Culturales:
  # Art. 95.dos.5.º, excepción final: «los servicios económicos y socio-culturales del personal al
  # servicio de la actividad».
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedForPersonalNeedsOfTheTaxpayerOrStaff
  definition result.free_lodging_for_surveillance_and_security_staff equals false
  definition result.economic_and_socio_cultural_services_for_staff equals true
  assertion result.deductible_share = 100%

#[test]
declaration scope Test_W4IVA06_Coder_Causa_1_Con_Las_Dos_Excepciones:
  output result scope Iva_deduction_limits.IvaAffectationDeduction

scope Test_W4IVA06_Coder_Causa_1_Con_Las_Dos_Excepciones:
  # Las dos excepciones del número 5.º exceptúan esa causa y no las demás: un bien destinado a la
  # actividad y a otros fines por períodos alternativos no se afecta aunque concurran.
  definition result.goods_affected_directly_and_exclusively equals false
  definition result.non_affectation_class equals Present content UsedAlternatelyInNonBusinessActivities
  definition result.free_lodging_for_surveillance_and_security_staff equals true
  definition result.economic_and_socio_cultural_services_for_staff equals true
  assertion result.deductible_share = 0.0
```

## 2. Art. 95.tres — presunción de afectación de los bienes de inversión y vehículos

```catala
#[test]
declaration scope Test_W4IVA06_Coder_Otro_Bien_Menos_Uno_Por_Ciento:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Otro_Bien_Menos_Uno_Por_Ciento:
  # Art. 95.tres, regla 1.ª: el grado previsible del llamador, acotado en `[0, 1]`. Un grado
  # negativo es un dato fuera de dominio y la fracción se queda en 0.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals -1%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 0.0
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Otro_Bien_Cero_Por_Ciento:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Otro_Bien_Cero_Por_Ciento:
  # Art. 95.tres, regla 1.ª, frontera inferior del 0 por 100.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 0%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 0.0
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Otro_Bien_Uno_Por_Ciento:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Otro_Bien_Uno_Por_Ciento:
  # Art. 95.tres, regla 1.ª, frontera superior del 0 por 100: el céntimo de fracción ya se deduce.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 1%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 1%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Otro_Bien_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Otro_Bien_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  # Art. 95.tres, regla 1.ª, frontera inferior del 50 por 100: en los bienes que no son vehículos no
  # hay presunción y el grado del llamador se publica tal cual.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 49.99%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 49.99%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Otro_Bien_Cincuenta_Por_Ciento:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Otro_Bien_Cincuenta_Por_Ciento:
  # Art. 95.tres, regla 1.ª, umbral del 50 por 100 exacto.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Otro_Bien_Cincuenta_Con_Cero_Uno:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Otro_Bien_Cincuenta_Con_Cero_Uno:
  # Art. 95.tres, regla 1.ª, frontera superior del 50 por 100.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50.01%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50.01%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Vehiculo_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Vehiculo_Cuarenta_Y_Nueve_Con_Noventa_Y_Nueve:
  # Art. 95.tres, regla 2.ª: la presunción del 50 por 100 no la desplaza un grado previsible del
  # 49,99 por 100, porque la presunción sustituye el grado de la regla 1.ª.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 49.99%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Vehiculo_Cincuenta_Por_Ciento:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Vehiculo_Cincuenta_Por_Ciento:
  # Art. 95.tres, regla 2.ª: «se presumirán afectados [...] en la proporción del 50 por 100».
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Vehiculo_Cincuenta_Con_Cero_Uno:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Vehiculo_Cincuenta_Con_Cero_Uno:
  # Art. 95.tres, regla 2.ª, frontera superior del 50 por 100: la presunción tampoco se desplaza
  # hacia arriba con el grado de la regla 1.ª.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50.01%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Vehiculo_De_La_Lista_Noventa_Y_Nueve_Con_Noventa_Y_Nueve:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Vehiculo_De_La_Lista_Noventa_Y_Nueve_Con_Noventa_Y_Nueve:
  # Art. 95.tres, regla 2.ª, párrafo segundo, frontera inferior del 100 por 100: la presunción del
  # 100 no depende del grado previsible del llamador.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals true
  definition result.expected_business_use_share equals 99.99%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Vehiculo_De_La_Lista_Cien_Por_Ciento:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Vehiculo_De_La_Lista_Cien_Por_Ciento:
  # Art. 95.tres, regla 2.ª, párrafo segundo: «se presumirán afectados [...] en la proporción del 100
  # por 100» los vehículos de las letras a) a f).
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals true
  definition result.expected_business_use_share equals 100%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Otro_Bien_Cien_Con_Cero_Uno:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Otro_Bien_Cien_Con_Cero_Uno:
  # Art. 95.tres, regla 1.ª, frontera superior del 100 por 100: un grado previsible del 100,01 por
  # 100 se acota en `1`, porque la fracción prorratea la cuota y no pasa del total (ADR 003 §3.e.2).
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 100.01%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false
```

## 3. Art. 95.tres.3.ª — la regularización cuando el grado efectivo difiere

```catala
#[test]
declaration scope Test_W4IVA06_Coder_Regularizacion_Diferencia_Por_Debajo:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Regularizacion_Diferencia_Por_Debajo:
  # Art. 95.tres.3.ª: «deberán regularizarse cuando se acredite que el grado efectivo de utilización
  # [...] es diferente del que se haya aplicado inicialmente». El céntimo de fracción ya es
  # diferente.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50%
  definition result.proven_effective_business_use_share equals Present content 49.99%
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = true

#[test]
declaration scope Test_W4IVA06_Coder_Regularizacion_Mismo_Grado:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Regularizacion_Mismo_Grado:
  # Art. 95.tres.3.ª: con el mismo grado efectivo no hay nada que regularizar.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50%
  definition result.proven_effective_business_use_share equals Present content 50%
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = false

#[test]
declaration scope Test_W4IVA06_Coder_Regularizacion_Diferencia_Por_Encima:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Regularizacion_Diferencia_Por_Encima:
  # Art. 95.tres.3.ª, frontera superior: un grado efectivo del 50,01 por 100 difiere del aplicado.
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50%
  definition result.proven_effective_business_use_share equals Present content 50.01%
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = true

#[test]
declaration scope Test_W4IVA06_Coder_Regularizacion_Grado_Efectivo_Por_Encima_Del_Total:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Regularizacion_Grado_Efectivo_Por_Encima_Del_Total:
  # Art. 95.tres.3.ª: el grado efectivo se compara tal como llega, sin acotarlo, así que un 100,01
  # por 100 acreditado difiere del 50 por 100 aplicado (ADR 026 §3.4.2).
  definition result.vehicle_class equals PassengerCarTrailerMotorcycleOrMoped
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 50%
  definition result.proven_effective_business_use_share equals Present content 100.01%
  assertion result.applied_business_use_share = 50%
  assertion result.regularisation_required = true

#[test]
declaration scope Test_W4IVA06_Coder_Regularizacion_Sin_Grado_Acreditado:
  output result scope Iva_deduction_limits.IvaInvestmentGoodsAffectationDeduction

scope Test_W4IVA06_Coder_Regularizacion_Sin_Grado_Acreditado:
  # Art. 95.tres.3.ª y 4.ª: sin grado efectivo acreditado no hay regularización, porque lo que la
  # obliga es la acreditación de un grado distinto.
  definition result.vehicle_class equals OtherInvestmentGood
  definition result.vehicle_in_full_attribution_list equals false
  definition result.expected_business_use_share equals 100%
  definition result.proven_effective_business_use_share equals Absent
  assertion result.applied_business_use_share = 100%
  assertion result.regularisation_required = false
```

## 4. Art. 96.uno — las cinco clases excluidas «en ninguna proporción»

```catala
#[test]
declaration scope Test_W4IVA06_Coder_Joyas_Y_Objetos_De_Oro:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Joyas_Y_Objetos_De_Oro:
  # Art. 96.uno.1.º sin ninguna vía de rescate: la cuota soportada no es deducible.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false

#[test]
declaration scope Test_W4IVA06_Coder_Alimentos_Bebidas_Y_Tabaco:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Alimentos_Bebidas_Y_Tabaco:
  # Art. 96.uno.3.º sin vía de rescate.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false

#[test]
declaration scope Test_W4IVA06_Coder_Espectaculos_Y_Servicios_Recreativos:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Espectaculos_Y_Servicios_Recreativos:
  # Art. 96.uno.4.º sin vía de rescate.
  definition result.expense_class equals ShowsAndRecreationalServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false

#[test]
declaration scope Test_W4IVA06_Coder_Atenciones_Sin_Excepcion:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Atenciones_Sin_Excepcion:
  # Art. 96.uno.5.º sin ninguna de sus dos excepciones ni el apartado dos.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false

#[test]
declaration scope Test_W4IVA06_Coder_Desplazamiento_Sin_Gasto_Deducible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Desplazamiento_Sin_Gasto_Deducible:
  # Art. 96.uno.6.º: los servicios de desplazamiento, hostelería y restauración no son deducibles
  # salvo que su importe sea gasto fiscalmente deducible a efectos del IRPF o del IS.
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```

## 5. Art. 96 — las vías de rescate del apartado uno y del apartado dos

```catala
#[test]
declaration scope Test_W4IVA06_Coder_Muestras_Gratuitas:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Muestras_Gratuitas:
  # Art. 96.uno.5.º, letra a): las muestras gratuitas y los objetos publicitarios de escaso valor
  # «no tendrán esta consideración» de atenciones.
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true

#[test]
declaration scope Test_W4IVA06_Coder_Bienes_Para_Entrega_Onerosa:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Bienes_Para_Entrega_Onerosa:
  # Art. 96.dos.2.º: los bienes destinados exclusivamente a ser objeto de entrega o cesión de uso a
  # título oneroso quedan fuera de la exclusión del apartado uno.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals true
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00
  assertion result.prorrata_rule_applies = true

#[test]
declaration scope Test_W4IVA06_Coder_Servicios_Para_Prestacion_Onerosa:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Servicios_Para_Prestacion_Onerosa:
  # Art. 96.dos.3.º: los servicios recibidos para ser prestados como tales a título oneroso
  # comparten el booleano del número 2.º (ADR 026 §3.3).
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals true
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00

#[test]
declaration scope Test_W4IVA06_Coder_Gasto_Fiscalmente_Deducible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Gasto_Fiscalmente_Deducible:
  # Art. 96.uno.6.º: la salvedad del gasto fiscalmente deducible a efectos del IRPF o del IS.
  definition result.expense_class equals TravelAccommodationAndRestorationServices
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $1,000.00

#[test]
declaration scope Test_W4IVA06_Coder_Exclusiva_Aplicacion_Industrial:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Exclusiva_Aplicacion_Industrial:
  # Art. 96.dos.1.º: «los bienes que objetivamente considerados sean de exclusiva aplicación
  # industrial, comercial, agraria, clínica o científica» quedan exceptuados del apartado uno.
  definition result.expense_class equals FoodBeveragesAndTobacco
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals true
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $1,000.00

#[test]
declaration scope Test_W4IVA06_Coder_Concurrencia_Muestras_Y_Gasto_Deducible:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Concurrencia_Muestras_Y_Gasto_Deducible:
  # La letra a) del número 5.º y el número 6.º son hechos independientes que concurren sobre la
  # misma cuota: la consecuencia es la deducción y no un conflicto (ADR 026 §3.2).
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $1,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $1,000.00

#[test]
declaration scope Test_W4IVA06_Coder_Concurrencia_Apartado_Dos_Y_Numero_Seis:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Concurrencia_Apartado_Dos_Y_Numero_Seis:
  # Una letra del número 5.º, el apartado dos y la entrega onerosa a la vez: la cuota se deduce
  # igualmente y sin conflicto (ADR 026 §3.2).
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $2,500.50
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals true
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals true
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals true
  assertion result.deductible_amount = $2,500.50
  assertion result.prorrata_rule_applies = true
```

## 6. Fronteras de importe: `$0`, `$0.01` y la cuota soportada negativa

```catala
#[test]
declaration scope Test_W4IVA06_Coder_Cuota_Cero_Con_Deduccion_Reconocida:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Cuota_Cero_Con_Deduccion_Reconocida:
  # Frontera `$0`: la cuota soportada es nula y la deducción está reconocida, así que la deducción
  # es nula y la remisión del art. 96.tres sigue valiendo, porque el precepto no la gradúa por el
  # importe (ADR 022, dudas del mismo lote, punto 3).
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $0.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = true

#[test]
declaration scope Test_W4IVA06_Coder_Cuota_Un_Centimo_Con_Deduccion_Reconocida:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Cuota_Un_Centimo_Con_Deduccion_Reconocida:
  # Frontera `$0.01`: el céntimo de cuota soportada con la deducción reconocida se deduce entero y
  # no hay producto que redondear (ADR 003 §3.d).
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals $0.01
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.01
  assertion result.prorrata_rule_applies = true

#[test]
declaration scope Test_W4IVA06_Coder_Cuota_Cero_Excluida:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Cuota_Cero_Excluida:
  # Frontera `$0` con la cuota excluida por el art. 96.uno.1.º.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals $0.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false

#[test]
declaration scope Test_W4IVA06_Coder_Cuota_Un_Centimo_Excluida:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Cuota_Un_Centimo_Excluida:
  # Frontera `$0.01` con la cuota excluida: la exclusión del art. 96.uno alcanza al céntimo.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals $0.01
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00

#[test]
declaration scope Test_W4IVA06_Coder_Cuota_Negativa_Con_Deduccion_Reconocida:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Cuota_Negativa_Con_Deduccion_Reconocida:
  # Clase `negative_money`: una cuota soportada negativa con la deducción reconocida —una
  # rectificación de compra— no aumenta la cuota a ingresar. El suelo es la regla de las deducciones
  # en cuota y no una lectura del art. 96 (ADR 003 §4.1 y ADR 026 §3.1).
  definition result.expense_class equals AttentionToClientsEmployeesOrThirdParties
  definition result.quota_amount equals -$1,000.00
  definition result.free_samples_or_low_value_advertising equals true
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = true

#[test]
declaration scope Test_W4IVA06_Coder_Cuota_Negativa_Excluida:
  output result scope Iva_deduction_limits.IvaNonDeductibleExpenses

scope Test_W4IVA06_Coder_Cuota_Negativa_Excluida:
  # Clase `negative_money`: la cuota negativa de una clase excluida no se deduce, y la deducción es
  # nula por las dos razones a la vez.
  definition result.expense_class equals JewelleryPreciousStonesPearlsOrGoldOrPlatinumObjects
  definition result.quota_amount equals -$1,000.00
  definition result.free_samples_or_low_value_advertising equals false
  definition result.destined_to_be_delivered_for_consideration equals false
  definition result.exclusively_industrial_commercial_agrarian_clinical_or_scientific equals false
  definition result.fiscally_deductible_for_irpf_or_corporate_income_tax equals false
  assertion result.deductible_amount = $0.00
  assertion result.prorrata_rule_applies = false
```
