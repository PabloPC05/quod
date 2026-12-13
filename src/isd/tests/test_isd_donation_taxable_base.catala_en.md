> Using Isd_donation_taxable_base

# Tests (Coder) — W5-ISD-03 Base imponible de la donación: valor de los bienes, valor de referencia de los inmuebles, cargas y deudas deducibles

Cubre los tres `scope` del módulo: el valor de los bienes y derechos de los arts. 9.2 y 9.3
(`IsdDonationAssetValue`), las cargas y deudas deducibles de los arts. 16 y 17
(`IsdDonationDeductibleAmounts`) y el valor neto del art. 9.1.b) (`IsdDonationTaxableBase`).

Umbrales del backlog, con sus literales:

- **$0.** El art. 9.2 y el párrafo tercero del art. 9.3 toman el mayor de dos magnitudes y el
  art. 9.1.b) minora: el punto inferior se prueba en `$0.00` y en `$0.01`, porque un importe
  negativo no es un valor de bien ni una base.
- El importe declarado se prueba en los dos lados de cada valor de referencia: un céntimo por
  debajo, igual y un céntimo por encima (`$199,999.99`, `$200,000.00` y `$200,000.01` frente a
  `$200,000.00` de valor de referencia), porque el precepto dice «superior a».
- Ni la base ni las dos minoraciones se acotan en `$0`: el art. 9.1.b) ordena minorar y los arts. 16
  y 17 ordenan deducir un importe sin declarar que el resultado no pueda ser negativo, así que las
  cargas y deudas negativas se propagan con su signo (ADR 003 §4.1 y §4.4, ADR 031 §1).

```catala
#[test]
declaration scope Test_Art9_2_Solo_Valor_De_Mercado:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Solo_Valor_De_Mercado:
  # Art. 9.2: sin valor declarado, la base es el valor de mercado.
  definition result.market_value equals $100,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $100,000.00
```

```catala
#[test]
declaration scope Test_Art9_2_Valor_De_Mercado_Cero:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Valor_De_Mercado_Cero:
  # Art. 9.2 en el umbral inferior: valor de mercado de $0.00.
  definition result.market_value equals $0.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.00
```

```catala
#[test]
declaration scope Test_Art9_2_Valor_De_Mercado_Un_Centimo:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Valor_De_Mercado_Un_Centimo:
  # Art. 9.2 un céntimo por encima del umbral: $0.01.
  definition result.market_value equals $0.01
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $0.01
```

```catala
#[test]
declaration scope Test_Art9_2_Valor_De_Mercado_Negativo:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Valor_De_Mercado_Negativo:
  # Un valor de mercado negativo es un dato del llamador fuera de dominio: el módulo no lo corrige porque el art. 9.2 no acota el valor en $0 (ADR 003 §4.4).
  definition result.market_value equals -$5,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = -$5,000.00
```

```catala
#[test]
declaration scope Test_Art9_2_Declarado_Superior:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Declarado_Superior:
  # Art. 9.2, segunda frase: el valor declarado superior al de mercado se toma como base.
  definition result.market_value equals $100,000.00
  definition result.declared_value equals Present content $150,000.00
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $150,000.00
```

```catala
#[test]
declaration scope Test_Art9_2_Declarado_Un_Centimo_Por_Debajo:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Declarado_Un_Centimo_Por_Debajo:
  # Art. 9.2: un céntimo por debajo del valor de mercado no desplaza la base.
  definition result.market_value equals $100,000.00
  definition result.declared_value equals Present content $99,999.99
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $100,000.00
```

```catala
#[test]
declaration scope Test_Art9_2_Declarado_Igual_Al_De_Mercado:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Declarado_Igual_Al_De_Mercado:
  # Art. 9.2: declarado igual al de mercado; «superior» exige estrictamente más.
  definition result.market_value equals $100,000.00
  definition result.declared_value equals Present content $100,000.00
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $100,000.00
```

```catala
#[test]
declaration scope Test_Art9_2_Declarado_Un_Centimo_Por_Encima:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Declarado_Un_Centimo_Por_Encima:
  # Art. 9.2: un céntimo por encima del valor de mercado ya se toma como base.
  definition result.market_value equals $100,000.00
  definition result.declared_value equals Present content $100,000.01
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $100,000.01
```

```catala
#[test]
declaration scope Test_Art9_3_Inmueble_Sin_Valor_Declarado:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_3_Inmueble_Sin_Valor_Declarado:
  # Art. 9.3, párrafo primero: en el inmueble el valor es el de referencia del catastro, aunque el de mercado sea menor.
  definition result.market_value equals $180,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.00
```

```catala
#[test]
declaration scope Test_Art9_3_Declarado_Un_Centimo_Por_Encima_Del_De_Referencia:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_3_Declarado_Un_Centimo_Por_Encima_Del_De_Referencia:
  # Art. 9.3, párrafo segundo: un céntimo por encima del valor de referencia se toma como base.
  definition result.market_value equals $180,000.00
  definition result.declared_value equals Present content $200,000.01
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.01
```

```catala
#[test]
declaration scope Test_Art9_3_Declarado_Igual_Al_De_Referencia:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_3_Declarado_Igual_Al_De_Referencia:
  # Art. 9.3, párrafo segundo: declarado igual al de referencia; «superior» exige más.
  definition result.market_value equals $180,000.00
  definition result.declared_value equals Present content $200,000.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.00
```

```catala
#[test]
declaration scope Test_Art9_3_Declarado_Un_Centimo_Por_Debajo_Del_De_Referencia:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_3_Declarado_Un_Centimo_Por_Debajo_Del_De_Referencia:
  # Art. 9.3, párrafo segundo: declarado un céntimo por debajo; manda el de referencia.
  definition result.market_value equals $180,000.00
  definition result.declared_value equals Present content $199,999.99
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Present content $200,000.00
  assertion result.asset_value = $200,000.00
```

```catala
#[test]
declaration scope Test_Art9_3_Inmueble_Sin_Valor_De_Referencia:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_3_Inmueble_Sin_Valor_De_Referencia:
  # Art. 9.3, párrafo tercero: sin valor de referencia certificable y sin declarado, la base es el valor de mercado.
  definition result.market_value equals $180,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $180,000.00
```

```catala
#[test]
declaration scope Test_Art9_3_Inmueble_Sin_Referencia_Declarado_Superior:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_3_Inmueble_Sin_Referencia_Declarado_Superior:
  # Art. 9.3, párrafo tercero: «la mayor de las siguientes magnitudes», con el declarado por encima del de mercado.
  definition result.market_value equals $180,000.00
  definition result.declared_value equals Present content $185,000.00
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $185,000.00
```

```catala
#[test]
declaration scope Test_Art9_3_Inmueble_Sin_Referencia_Declarado_Inferior:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_3_Inmueble_Sin_Referencia_Declarado_Inferior:
  # Art. 9.3, párrafo tercero: el declarado por debajo del de mercado no desplaza la base.
  definition result.market_value equals $180,000.00
  definition result.declared_value equals Present content $179,999.99
  definition result.assets_are_real_estate equals true
  definition result.cadastral_reference_value equals Absent
  assertion result.asset_value = $180,000.00
```

```catala
#[test]
declaration scope Test_Art9_2_Bien_Mueble_Ignora_El_Valor_De_Referencia:
  output result scope Isd_donation_taxable_base.IsdDonationAssetValue

scope Test_Art9_2_Bien_Mueble_Ignora_El_Valor_De_Referencia:
  # Art. 9.3 solo alcanza a los bienes inmuebles: un valor de referencia presente en un bien mueble no desplaza el valor de mercado del art. 9.2.
  definition result.market_value equals $100,000.00
  definition result.declared_value equals Absent
  definition result.assets_are_real_estate equals false
  definition result.cadastral_reference_value equals Present content $300,000.00
  assertion result.asset_value = $100,000.00
```

```catala
#[test]
declaration scope Test_Art16_Y_17_Cargas_Y_Deudas_Deducibles:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art16_Y_17_Cargas_Y_Deudas_Deducibles:
  # Arts. 16 y 17: la carga que reúne los requisitos del art. 12 y la deuda garantizada y asumida se deducen íntegras.
  definition result.charges_amount equals $1,000.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $2,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_charges = $1,000.00
  assertion result.deductible_debts = $2,000.00
  assertion result.non_deductible_debt_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art16_Carga_Sin_Los_Requisitos_Del_Art12:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art16_Carga_Sin_Los_Requisitos_Del_Art12:
  # Art. 16: la carga que no reúne los requisitos del art. 12 no se deduce.
  definition result.charges_amount equals $1,000.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $0.00
```

```catala
#[test]
declaration scope Test_Art16_Carga_Cero:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art16_Carga_Cero:
  # Art. 16 en el umbral inferior: carga de $0.00 con los requisitos cumplidos.
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $0.00
```

```catala
#[test]
declaration scope Test_Art16_Carga_Un_Centimo:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art16_Carga_Un_Centimo:
  # Art. 16 un céntimo por encima del umbral: $0.01.
  definition result.charges_amount equals $0.01
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = $0.01
```

```catala
#[test]
declaration scope Test_Art16_Carga_Negativa:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art16_Carga_Negativa:
  # El art. 16 ordena deducir «el importe» de la carga y no lo acota en $0: una carga de -$5,000.00 es un dato del llamador fuera de dominio y se propaga con su signo (ADR 003 §4.1 y §4.4, ADR 023 §2, ADR 031 §1).
  definition result.charges_amount equals -$5,000.00
  definition result.charges_meet_article_12_requirements equals true
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_charges = -$5,000.00
```

```catala
#[test]
declaration scope Test_Art17_Deuda_No_Asumida:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art17_Deuda_No_Asumida:
  # Art. 17, párrafo primero y segundo: garantizada pero no asumida, la deuda no se deduce y el importe queda como no deducible a efectos de la devolución.
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $2,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $2,000.00
```

```catala
#[test]
declaration scope Test_Art17_Deuda_Sin_Derecho_Real:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art17_Deuda_Sin_Derecho_Real:
  # Art. 17, párrafo primero: asumida pero no garantizada con derechos reales sobre los bienes transmitidos, la deuda no se deduce. El párrafo segundo no le abre devolución, porque «esta obligación» es la de la deuda garantizada: nada queda afectado (ADR 031 §3.1).
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $2,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art17_Deuda_Sin_Garantia_Ni_Asuncion:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art17_Deuda_Sin_Garantia_Ni_Asuncion:
  # Art. 17: sin ninguna de las dos circunstancias del párrafo primero no hay deducción ni importe afectado por la devolución del párrafo segundo (ADR 031 §3.1).
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $2,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals false
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art17_Deuda_Cero:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art17_Deuda_Cero:
  # Art. 17 en el umbral inferior: deuda de $0.00 garantizada y asumida.
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $0.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art17_Deuda_Un_Centimo:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art17_Deuda_Un_Centimo:
  # Art. 17 un céntimo por encima del umbral: $0.01 deducible y nada no deducible.
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals $0.01
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_debts = $0.01
  assertion result.non_deductible_debt_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art17_Deuda_Negativa_No_Asumida:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art17_Deuda_Negativa_No_Asumida:
  # Art. 17, párrafo segundo: garantizada y no asumida, el importe afectado por la devolución es el de la deuda, que conserva su signo porque el precepto no lo acota en $0 (ADR 003 §4.4, ADR 031 §1 y §2.3).
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals -$5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals false
  assertion result.deductible_debts = $0.00
  assertion result.non_deductible_debt_amount = -$5,000.00
```

```catala
#[test]
declaration scope Test_Art17_Deuda_Negativa_Asumida:
  output result scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts

scope Test_Art17_Deuda_Negativa_Asumida:
  # Art. 17, párrafo primero: la deuda garantizada y asumida se deduce íntegra y con su signo; no hay importe afectado por la devolución del párrafo segundo (ADR 003 §4.4, ADR 031 §1).
  definition result.charges_amount equals $0.00
  definition result.charges_meet_article_12_requirements equals false
  definition result.debts_amount equals -$5,000.00
  definition result.debts_secured_by_real_rights_on_donated_assets equals true
  definition result.donee_feasibly_assumed_debt_payment equals true
  assertion result.deductible_debts = -$5,000.00
  assertion result.non_deductible_debt_amount = $0.00
```

```catala
#[test]
declaration scope Test_Art9_1b_Sin_Minoraciones:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Art9_1b_Sin_Minoraciones:
  # Art. 9.1.b) sin cargas ni deudas: el valor neto es el valor de los bienes.
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $100,000.00
```

```catala
#[test]
declaration scope Test_Art9_1b_Valor_Cero:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Art9_1b_Valor_Cero:
  # Art. 9.1.b) en el umbral inferior: valor de los bienes de $0.00.
  definition result.asset_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_Art9_1b_Valor_Un_Centimo:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Art9_1b_Valor_Un_Centimo:
  # Art. 9.1.b) un céntimo por encima del umbral: $0.01.
  definition result.asset_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_Art9_1b_Cargas_Y_Deudas_Deducibles:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Art9_1b_Cargas_Y_Deudas_Deducibles:
  # Art. 9.1.b): «minorado por las cargas y deudas que fueren deducibles».
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $12,000.00
  definition result.deductible_debts equals $8,000.00
  assertion result.taxable_base = $80,000.00
```

```catala
#[test]
declaration scope Test_Art9_1b_Minoracion_De_Un_Centimo:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Art9_1b_Minoracion_De_Un_Centimo:
  # Art. 9.1.b): una minoración de $0.01 deja la base un céntimo por debajo del valor.
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $0.01
  definition result.deductible_debts equals $0.00
  assertion result.taxable_base = $99,999.99
```

```catala
#[test]
declaration scope Test_Art9_1b_Cargas_Superiores_Al_Valor:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Art9_1b_Cargas_Superiores_Al_Valor:
  # El art. 9.1.b) no acota la base en $0: si las cargas y deudas superan el valor de lo donado el valor neto es negativo y el signo se conserva (ADR 003 §4.1 y §4.4, ADR 031 §1).
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals $60,000.00
  definition result.deductible_debts equals $60,000.00
  assertion result.taxable_base = -$20,000.00
```

```catala
#[test]
declaration scope Test_Art9_1b_Minoraciones_Negativas:
  output result scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Art9_1b_Minoraciones_Negativas:
  # Las dos minoraciones conservan su signo y el art. 9.1.b) no las acota en $0: restar un importe negativo es sumarlo, y el llamador que lo produce se equivoca (ADR 003 §4.4, ADR 023 §2, ADR 031 §1).
  definition result.asset_value equals $100,000.00
  definition result.deductible_charges equals -$5,000.00
  definition result.deductible_debts equals -$5,000.00
  assertion result.taxable_base = $110,000.00
```

```catala
#[test]
declaration scope Test_Cadena_Completa_Donacion_De_Inmueble:
  output asset scope Isd_donation_taxable_base.IsdDonationAssetValue
  output amounts scope Isd_donation_taxable_base.IsdDonationDeductibleAmounts
  output base scope Isd_donation_taxable_base.IsdDonationTaxableBase

scope Test_Cadena_Completa_Donacion_De_Inmueble:
  # Arts. 9.3, 16 y 17 y 9.1.b) encadenados: valor de referencia del inmueble, menos la carga que
  # reúne los requisitos del art. 12 y la deuda garantizada y asumida.
  definition asset.market_value equals $180,000.00
  definition asset.declared_value equals Absent
  definition asset.assets_are_real_estate equals true
  definition asset.cadastral_reference_value equals Present content $200,000.00
  definition amounts.charges_amount equals $12,000.00
  definition amounts.charges_meet_article_12_requirements equals true
  definition amounts.debts_amount equals $8,000.00
  definition amounts.debts_secured_by_real_rights_on_donated_assets equals true
  definition amounts.donee_feasibly_assumed_debt_payment equals true
  definition base.asset_value equals asset.asset_value
  definition base.deductible_charges equals amounts.deductible_charges
  definition base.deductible_debts equals amounts.deductible_debts
  assertion base.taxable_base = $180,000.00
```
