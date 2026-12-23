> Using Movable_capital_income_2025

# Tests de frontera — arts. 25 y 26 LIRPF y RIRPF 17 a 21 (W1-05)

Cada umbral u del texto legal se prueba en 0, u - 0.01, u y u + 0.01.

# Art. 25.1.e), párrafo 1.º: frontera u = $0 del exceso (exceso nulo).
```catala
#[test]
declaration scope Test_Movable_capital_income_Share_Premium_Zero_Excess_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Share_Premium_Zero_Excess_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $1,000
  definition result.share_acquisition_value equals $1,000
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.1.e), párrafo 1.º: u - 0.01, el importe no llega a anular el valor de adquisición.
```catala
#[test]
declaration scope Test_Movable_capital_income_Share_Premium_Minus_One_Cent_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Share_Premium_Minus_One_Cent_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $999.99
  definition result.share_acquisition_value equals $1,000
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.1.e), párrafo 1.º: u + 0.01, solo el exceso tributa.
```catala
#[test]
declaration scope Test_Movable_capital_income_Share_Premium_Plus_One_Cent_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Share_Premium_Plus_One_Cent_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $1,000.01
  definition result.share_acquisition_value equals $1,000
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0.01
```

# Art. 25.1.e), párrafo 2.º: frontera u = $0 de la diferencia de fondos propios (no es positiva, rige el párrafo 1.º).
```catala
#[test]
declaration scope Test_Movable_capital_income_Unlisted_Equity_Difference_Zero_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Unlisted_Equity_Difference_Zero_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $1,000
  definition result.share_acquisition_value equals $5,000
  definition result.share_premium_from_unlisted_securities equals true
  definition result.equity_value_of_last_closed_year equals $5,000
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.1.e), párrafo 2.º: u - 0.01, diferencia negativa, rige el párrafo 1.º.
```catala
#[test]
declaration scope Test_Movable_capital_income_Unlisted_Equity_Difference_Minus_One_Cent_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Unlisted_Equity_Difference_Minus_One_Cent_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $1,000
  definition result.share_acquisition_value equals $5,000
  definition result.share_premium_from_unlisted_securities equals true
  definition result.equity_value_of_last_closed_year equals $4,999.99
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.1.e), párrafo 2.º: u + 0.01, se computa con el límite de la diferencia positiva.
```catala
#[test]
declaration scope Test_Movable_capital_income_Unlisted_Equity_Difference_Plus_One_Cent_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Unlisted_Equity_Difference_Plus_One_Cent_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $1,000
  definition result.share_acquisition_value equals $5,000
  definition result.share_premium_from_unlisted_securities equals true
  definition result.equity_value_of_last_closed_year equals $5,000.01
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0.01
```

# Art. 25.1.e), párrafo 3.º: el valor de los fondos propios se minora en beneficios repartidos y reservas indisponibles; límite 5.000 - 4.500 = 500.
```catala
#[test]
declaration scope Test_Movable_capital_income_Unlisted_Equity_Value_Reductions_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Unlisted_Equity_Value_Reductions_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $1,000
  definition result.share_acquisition_value equals $4,500
  definition result.share_premium_from_unlisted_securities equals true
  definition result.equity_value_of_last_closed_year equals $10,000
  definition result.benefits_distributed_from_equity_reserves equals $4,000
  definition result.unavailable_reserves_generated_after_acquisition equals $1,000
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $500
```

# Art. 25.2.b): frontera u = $0 de la diferencia entre valor de transmisión y de adquisición.
```catala
#[test]
declaration scope Test_Movable_capital_income_Debt_Securities_Zero_Difference_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Debt_Securities_Zero_Difference_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $1,000
  definition result.debt_securities_acquisition_value equals $1,000
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.2.b) y 25.6: u - 0.01, el rendimiento negativo se computa (la transmisión no es lucrativa).
```catala
#[test]
declaration scope Test_Movable_capital_income_Debt_Securities_Minus_One_Cent_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Debt_Securities_Minus_One_Cent_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $999.99
  definition result.debt_securities_acquisition_value equals $1,000
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = -$0.01
```

# Art. 25.2.b): u + 0.01.
```catala
#[test]
declaration scope Test_Movable_capital_income_Debt_Securities_Plus_One_Cent_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Debt_Securities_Plus_One_Cent_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $1,000.01
  definition result.debt_securities_acquisition_value equals $1,000
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0.01
```

# Art. 25.2.b): los gastos accesorios de adquisición y enajenación se computan en la cuantificación.
```catala
#[test]
declaration scope Test_Movable_capital_income_Debt_Securities_Accessory_Expenses_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Debt_Securities_Accessory_Expenses_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $1,000
  definition result.debt_securities_acquisition_value equals $900
  definition result.debt_securities_accessory_expenses equals $50
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $50
```

# Art. 25.6: no existe rendimiento en la transmisión lucrativa por causa de muerte.
```catala
#[test]
declaration scope Test_Movable_capital_income_Debt_Securities_Transmission_By_Death_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Debt_Securities_Transmission_By_Death_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $1,000
  definition result.debt_securities_acquisition_value equals $500
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals true
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.6: no se computa el rendimiento negativo de la transmisión lucrativa inter vivos.
```catala
#[test]
declaration scope Test_Movable_capital_income_Debt_Securities_Gratuitous_Inter_Vivos_Negative_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Debt_Securities_Gratuitous_Inter_Vivos_Negative_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $400
  definition result.debt_securities_acquisition_value equals $500
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals true
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.6: la exclusión alcanza solo al rendimiento negativo.
```catala
#[test]
declaration scope Test_Movable_capital_income_Debt_Securities_Gratuitous_Inter_Vivos_Positive_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Debt_Securities_Gratuitous_Inter_Vivos_Positive_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $600
  definition result.debt_securities_acquisition_value equals $500
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals true
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $100
```

# Art. 25.5: la contraprestación por aplazamiento del precio de la actividad económica habitual no es rendimiento del capital mobiliario.
```catala
#[test]
declaration scope Test_Movable_capital_income_Price_Deferral_Excluded_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Price_Deferral_Excluded_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $200
  definition result.deferred_price_in_habitual_economic_activity equals true
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $0
```

# Art. 25.5: fuera del supuesto de la actividad económica habitual, la contraprestación sí es rendimiento.
```catala
#[test]
declaration scope Test_Movable_capital_income_Price_Deferral_Included_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Price_Deferral_Included_2025:
  definition result.profit_participation_income equals $0
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $0
  definition result.price_deferral_consideration equals $200
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $0
  definition result.debt_securities_acquisition_value equals $0
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $0
  assertion result.gross_savings_movable_capital_income = $200
```

# Arts. 25.1, 25.2 y 25.3: renta del ahorro (art. 46.a LIRPF).
```catala
#[test]
declaration scope Test_Movable_capital_income_Savings_Categories_Sum_2025:
  output result scope Movable_capital_income_2025.SavingsMovableCapital2025

scope Test_Movable_capital_income_Savings_Categories_Sum_2025:
  definition result.profit_participation_income equals $100
  definition result.share_premium_distribution_amount equals $0
  definition result.share_acquisition_value equals $0
  definition result.share_premium_from_unlisted_securities equals false
  definition result.equity_value_of_last_closed_year equals $0
  definition result.benefits_distributed_from_equity_reserves equals $0
  definition result.unavailable_reserves_generated_after_acquisition equals $0
  definition result.interest_income equals $500
  definition result.price_deferral_consideration equals $0
  definition result.deferred_price_in_habitual_economic_activity equals false
  definition result.debt_securities_transfer_value equals $300
  definition result.debt_securities_acquisition_value equals $100
  definition result.debt_securities_accessory_expenses equals $0
  definition result.transmission_by_reason_of_death equals false
  definition result.gratuitous_inter_vivos_transmission equals false
  definition result.capitalization_insurance_and_annuity_income equals $200.50
  assertion result.gross_savings_movable_capital_income = $1,000.50
```

# Art. 25.4: renta general.
```catala
#[test]
declaration scope Test_Movable_capital_income_General_All_Categories_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope Test_Movable_capital_income_General_All_Categories_2025:
  definition result.intellectual_property_income equals $100
  definition result.intellectual_property_author_is_taxpayer equals false
  definition result.intellectual_property_affected_to_economic_activity equals false
  definition result.technical_assistance_income equals $200
  definition result.technical_assistance_in_economic_activity equals false
  definition result.movable_property_lease_income equals $300
  definition result.movable_property_lease_is_economic_activity equals false
  definition result.image_rights_income equals $400
  definition result.image_rights_in_economic_activity equals false
  assertion result.gross_general_movable_capital_income = $1,000
```

# Art. 25.4.a): no es rendimiento si el contribuyente es el autor.
```catala
#[test]
declaration scope Test_Movable_capital_income_General_Intellectual_Property_Author_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope Test_Movable_capital_income_General_Intellectual_Property_Author_2025:
  definition result.intellectual_property_income equals $100
  definition result.intellectual_property_author_is_taxpayer equals true
  definition result.intellectual_property_affected_to_economic_activity equals false
  definition result.technical_assistance_income equals $0
  definition result.technical_assistance_in_economic_activity equals false
  definition result.movable_property_lease_income equals $0
  definition result.movable_property_lease_is_economic_activity equals false
  definition result.image_rights_income equals $0
  definition result.image_rights_in_economic_activity equals false
  assertion result.gross_general_movable_capital_income = $0
```

# Art. 25.4.a): no es rendimiento si la propiedad industrial está afecta a actividades económicas.
```catala
#[test]
declaration scope Test_Movable_capital_income_General_Intellectual_Property_Economic_Activity_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope Test_Movable_capital_income_General_Intellectual_Property_Economic_Activity_2025:
  definition result.intellectual_property_income equals $100
  definition result.intellectual_property_author_is_taxpayer equals false
  definition result.intellectual_property_affected_to_economic_activity equals true
  definition result.technical_assistance_income equals $0
  definition result.technical_assistance_in_economic_activity equals false
  definition result.movable_property_lease_income equals $0
  definition result.movable_property_lease_is_economic_activity equals false
  definition result.image_rights_income equals $0
  definition result.image_rights_in_economic_activity equals false
  assertion result.gross_general_movable_capital_income = $0
```

# Art. 25.4.b): salvo que la prestación tenga lugar en el ámbito de una actividad económica.
```catala
#[test]
declaration scope Test_Movable_capital_income_General_Technical_Assistance_Economic_Activity_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope Test_Movable_capital_income_General_Technical_Assistance_Economic_Activity_2025:
  definition result.intellectual_property_income equals $0
  definition result.intellectual_property_author_is_taxpayer equals false
  definition result.intellectual_property_affected_to_economic_activity equals false
  definition result.technical_assistance_income equals $200
  definition result.technical_assistance_in_economic_activity equals true
  definition result.movable_property_lease_income equals $0
  definition result.movable_property_lease_is_economic_activity equals false
  definition result.image_rights_income equals $0
  definition result.image_rights_in_economic_activity equals false
  assertion result.gross_general_movable_capital_income = $0
```

# Art. 25.4.c): los arrendamientos que constituyan actividad económica no están en el apartado.
```catala
#[test]
declaration scope Test_Movable_capital_income_General_Lease_Economic_Activity_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope Test_Movable_capital_income_General_Lease_Economic_Activity_2025:
  definition result.intellectual_property_income equals $0
  definition result.intellectual_property_author_is_taxpayer equals false
  definition result.intellectual_property_affected_to_economic_activity equals false
  definition result.technical_assistance_income equals $0
  definition result.technical_assistance_in_economic_activity equals false
  definition result.movable_property_lease_income equals $300
  definition result.movable_property_lease_is_economic_activity equals true
  definition result.image_rights_income equals $0
  definition result.image_rights_in_economic_activity equals false
  assertion result.gross_general_movable_capital_income = $0
```

# Art. 25.4.d): salvo que la cesión tenga lugar en el ámbito de una actividad económica.
```catala
#[test]
declaration scope Test_Movable_capital_income_General_Image_Rights_Economic_Activity_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope Test_Movable_capital_income_General_Image_Rights_Economic_Activity_2025:
  definition result.intellectual_property_income equals $0
  definition result.intellectual_property_author_is_taxpayer equals false
  definition result.intellectual_property_affected_to_economic_activity equals false
  definition result.technical_assistance_income equals $0
  definition result.technical_assistance_in_economic_activity equals false
  definition result.movable_property_lease_income equals $0
  definition result.movable_property_lease_is_economic_activity equals false
  definition result.image_rights_income equals $400
  definition result.image_rights_in_economic_activity equals true
  assertion result.gross_general_movable_capital_income = $0
```

# Art. 25.4: la exclusión es por rendimiento, no del apartado completo.
```catala
#[test]
declaration scope Test_Movable_capital_income_General_Partial_Exclusion_2025:
  output result scope Movable_capital_income_2025.GeneralMovableCapital2025

scope Test_Movable_capital_income_General_Partial_Exclusion_2025:
  definition result.intellectual_property_income equals $100
  definition result.intellectual_property_author_is_taxpayer equals true
  definition result.intellectual_property_affected_to_economic_activity equals false
  definition result.technical_assistance_income equals $200
  definition result.technical_assistance_in_economic_activity equals false
  definition result.movable_property_lease_income equals $0
  definition result.movable_property_lease_is_economic_activity equals false
  definition result.image_rights_income equals $0
  definition result.image_rights_in_economic_activity equals false
  assertion result.gross_general_movable_capital_income = $200
```

# Art. 26.2: frontera u = $0 de la base de la reducción.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_Zero_Base_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_Zero_Base_2025:
  definition result.gross_movable_capital_income equals $0
  definition result.gross_general_movable_capital_income equals $0
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $0
  assertion result.net_movable_capital_income = $0
```

# Art. 26.2: u - 0.01 del límite de 300.000 euros.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_300000_Minus_One_Cent_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_300000_Minus_One_Cent_2025:
  definition result.gross_movable_capital_income equals $299,999.99
  definition result.gross_general_movable_capital_income equals $299,999.99
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $90,000.00
  assertion result.net_movable_capital_income = $209,999.99
```

# Art. 26.2: u = 300.000 euros anuales.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_300000_Exact_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_300000_Exact_2025:
  definition result.gross_movable_capital_income equals $300,000
  definition result.gross_general_movable_capital_income equals $300,000
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $90,000.00
  assertion result.net_movable_capital_income = $210,000.00
```

# Art. 26.2: u + 0.01, la cuantía sobre la que se reduce queda topada.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_300000_Plus_One_Cent_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_300000_Plus_One_Cent_2025:
  definition result.gross_movable_capital_income equals $300,000.01
  definition result.gross_general_movable_capital_income equals $300,000.01
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $90,000.00
  assertion result.net_movable_capital_income = $210,000.01
```

# Art. 26.2: el tope de 300.000 euros opera sobre la cuantía reducible, no sobre la reducción.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_Far_Above_Cap_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_Far_Above_Cap_2025:
  definition result.gross_movable_capital_income equals $1,000,000
  definition result.gross_general_movable_capital_income equals $1,000,000
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $90,000.00
  assertion result.net_movable_capital_income = $910,000.00
```

# Art. 26.2: el 30 por ciento, sin tope.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_Well_Below_Cap_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_Well_Below_Cap_2025:
  definition result.gross_movable_capital_income equals $100,000
  definition result.gross_general_movable_capital_income equals $100,000
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $30,000.00
  assertion result.net_movable_capital_income = $70,000.00
```

# Art. 26.2: sin período de generación superior a dos años ni calificación de irregular, no hay reducción.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_Short_Generation_Period_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_Short_Generation_Period_2025:
  definition result.gross_movable_capital_income equals $100,000
  definition result.gross_general_movable_capital_income equals $100,000
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals false
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $0
  assertion result.net_movable_capital_income = $100,000
```

# Art. 26.2: la reducción exige imputación en un único período impositivo.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_Not_Single_Period_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_Not_Single_Period_2025:
  definition result.gross_movable_capital_income equals $100,000
  definition result.gross_general_movable_capital_income equals $100,000
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals false
  assertion result.movable_capital_income_reduction = $0
  assertion result.net_movable_capital_income = $100,000
```

# Art. 26.2 con RIRPF 21: rendimiento calificado reglamentariamente como notoriamente irregular en el tiempo.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_Irregular_Income_RIRPF_21_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_Irregular_Income_RIRPF_21_2025:
  definition result.gross_movable_capital_income equals $100,000
  definition result.gross_general_movable_capital_income equals $100,000
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals false
  definition result.irregularly_obtained_in_time equals true
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $30,000.00
  assertion result.net_movable_capital_income = $70,000.00
```

# Art. 26.2: u - 0.01 de la base de la reducción con cuantía neta negativa.
```catala
#[test]
declaration scope Test_Movable_capital_income_Reduction_Negative_Net_Income_Art_25_4_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Reduction_Negative_Net_Income_Art_25_4_2025:
  definition result.gross_movable_capital_income equals -$0.01
  definition result.gross_general_movable_capital_income equals -$0.01
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $0
  assertion result.net_movable_capital_income = -$0.01
```

# Art. 26.1.a) y b) con RIRPF 20: gastos deducibles del capital mobiliario.
```catala
#[test]
declaration scope Test_Movable_capital_income_Net_Income_Deductible_Expenses_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Net_Income_Deductible_Expenses_2025:
  definition result.gross_movable_capital_income equals $1,000
  definition result.gross_general_movable_capital_income equals $500
  definition result.administration_and_deposit_expenses equals $50
  definition result.assistance_technical_and_lease_expenses equals $100
  definition result.generation_period_exceeds_two_years equals false
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals false
  assertion result.net_movable_capital_income = $850
```

# Art. 26.2: reducción del 30 por ciento del rendimiento neto del art. 25.4.
```catala
#[test]
declaration scope Test_Movable_capital_income_Net_Income_With_Reduction_2025:
  output result scope Movable_capital_income_2025.NetMovableCapitalIncome2025

scope Test_Movable_capital_income_Net_Income_With_Reduction_2025:
  definition result.gross_movable_capital_income equals $1,000
  definition result.gross_general_movable_capital_income equals $500
  definition result.administration_and_deposit_expenses equals $0
  definition result.assistance_technical_and_lease_expenses equals $0
  definition result.generation_period_exceeds_two_years equals true
  definition result.irregularly_obtained_in_time equals false
  definition result.accrued_in_single_tax_period equals true
  assertion result.movable_capital_income_reduction = $150
  assertion result.net_movable_capital_income = $850
```
