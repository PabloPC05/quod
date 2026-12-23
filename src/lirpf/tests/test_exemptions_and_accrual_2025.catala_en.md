> Using Exemptions_and_accrual_2025

# Tests W1-01 — Hecho imponible, rentas exentas y devengo/imputación temporal

- Fronteras cubiertas: `$0`, `$60,100.00`, `$180,000.00`, tres veces y una vez y media el indicador público de renta de efectos múltiples y la fecha de devengo `|2025-12-31|`, cada una con los puntos `0`, `u - 0.01`, `u` y `u + 0.01` (o el día anterior, el día y el día siguiente en las fronteras de fecha).
- El punto `u - 0.01` del umbral `$0` no es una hipótesis legal (no existen rentas exentas negativas): se prueban `$0` y `$0.01`, que son los dos valores con significado del umbral.
- Los inputs no citados en cada test toman el valor neutro del bloque (`$0.00`, `false`, `0`) o, en `TemporalImputation`, el período 2025 sin fallecimiento.

## 1. Indemnizaciones por despido o cese (art. 7.e LIRPF y art. 1 RIRPF)

```catala
#[test]
declaration scope Test_Severance_Importe_Cero_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Importe_Minimo_Positivo_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Limite_Bajo_180000_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Limite_En_180000_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Limite_Sobre_180000_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Percibido_Sobre_La_Cuantia_Obligatoria_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Despido_Colectivo_En_Limite_Improcedente_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Despido_Colectivo_Sobre_Limite_Improcedente_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Despido_Colectivo_Sobre_180000_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Sin_Despido_Colectivo_No_Aplica_Improcedente_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025

#[test]
declaration scope Test_Severance_Sin_Desvinculacion_Efectiva_2025:
  output result scope Exemptions_and_accrual_2025.SeveranceExemption2025
```

```catala
scope Test_Severance_Importe_Cero_2025:
  definition result.severance_paid equals $0.00
  definition result.mandatory_severance_amount equals $0.00
  definition result.improper_dismissal_mandatory_amount equals $0.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.severance_exemption_limit = $0.00
  assertion result.exempt_severance_income = $0.00
  assertion result.taxable_severance_income = $0.00

scope Test_Severance_Importe_Minimo_Positivo_2025:
  definition result.severance_paid equals $0.01
  definition result.mandatory_severance_amount equals $0.01
  definition result.improper_dismissal_mandatory_amount equals $0.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.exempt_severance_income = $0.01
  assertion result.taxable_severance_income = $0.00

scope Test_Severance_Limite_Bajo_180000_2025:
  definition result.severance_paid equals $179,999.99
  definition result.mandatory_severance_amount equals $179,999.99
  definition result.improper_dismissal_mandatory_amount equals $0.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.severance_exemption_limit = $179,999.99
  assertion result.exempt_severance_income = $179,999.99
  assertion result.taxable_severance_income = $0.00

scope Test_Severance_Limite_En_180000_2025:
  definition result.severance_paid equals $180,000.00
  definition result.mandatory_severance_amount equals $180,000.00
  definition result.improper_dismissal_mandatory_amount equals $0.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.severance_exemption_limit = $180,000.00
  assertion result.exempt_severance_income = $180,000.00
  assertion result.taxable_severance_income = $0.00

scope Test_Severance_Limite_Sobre_180000_2025:
  definition result.severance_paid equals $180,000.01
  definition result.mandatory_severance_amount equals $180,000.01
  definition result.improper_dismissal_mandatory_amount equals $0.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.severance_exemption_limit = $180,000.00
  assertion result.exempt_severance_income = $180,000.00
  assertion result.taxable_severance_income = $0.01

scope Test_Severance_Percibido_Sobre_La_Cuantia_Obligatoria_2025:
  definition result.severance_paid equals $100,000.00
  definition result.mandatory_severance_amount equals $40,000.00
  definition result.improper_dismissal_mandatory_amount equals $0.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.exempt_severance_income = $40,000.00
  assertion result.taxable_severance_income = $60,000.00

scope Test_Severance_Despido_Colectivo_En_Limite_Improcedente_2025:
  definition result.severance_paid equals $40,000.00
  definition result.mandatory_severance_amount equals $100,000.00
  definition result.improper_dismissal_mandatory_amount equals $40,000.00
  definition result.is_collective_or_objective_dismissal equals true
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.severance_exemption_limit = $40,000.00
  assertion result.exempt_severance_income = $40,000.00
  assertion result.taxable_severance_income = $0.00

scope Test_Severance_Despido_Colectivo_Sobre_Limite_Improcedente_2025:
  definition result.severance_paid equals $50,000.00
  definition result.mandatory_severance_amount equals $100,000.00
  definition result.improper_dismissal_mandatory_amount equals $40,000.00
  definition result.is_collective_or_objective_dismissal equals true
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.exempt_severance_income = $40,000.00
  assertion result.taxable_severance_income = $10,000.00

scope Test_Severance_Despido_Colectivo_Sobre_180000_2025:
  definition result.severance_paid equals $300,000.00
  definition result.mandatory_severance_amount equals $100,000.00
  definition result.improper_dismissal_mandatory_amount equals $300,000.00
  definition result.is_collective_or_objective_dismissal equals true
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.severance_exemption_limit = $180,000.00
  assertion result.exempt_severance_income = $180,000.00
  assertion result.taxable_severance_income = $120,000.00

scope Test_Severance_Sin_Despido_Colectivo_No_Aplica_Improcedente_2025:
  definition result.severance_paid equals $300,000.00
  definition result.mandatory_severance_amount equals $40,000.00
  definition result.improper_dismissal_mandatory_amount equals $300,000.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals false
  assertion result.severance_exemption_limit = $40,000.00
  assertion result.exempt_severance_income = $40,000.00

scope Test_Severance_Sin_Desvinculacion_Efectiva_2025:
  definition result.severance_paid equals $50,000.00
  definition result.mandatory_severance_amount equals $50,000.00
  definition result.improper_dismissal_mandatory_amount equals $0.00
  definition result.is_collective_or_objective_dismissal equals false
  definition result.resumed_service_with_same_or_linked_employer equals true
  assertion result.exempt_severance_income = $0.00
  assertion result.taxable_severance_income = $50,000.00
```

## 2. Trabajos realizados en el extranjero (art. 7.p LIRPF y art. 6 RIRPF)

```catala
#[test]
declaration scope Test_Extranjero_Sin_Dias_Desplazado_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Importe_Minimo_Positivo_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Limite_Bajo_60100_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Limite_En_60100_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Limite_Sobre_60100_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Reparto_Proporcional_Por_Dias_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Retribuciones_Especificas_Mas_Reparto_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Sobre_Limite_Con_Especificas_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Anio_Bisiesto_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Sin_Entidad_No_Residente_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Sin_Impuesto_Identico_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025

#[test]
declaration scope Test_Extranjero_Regimen_De_Excesos_2025:
  output result scope Exemptions_and_accrual_2025.ForeignWorkExemption2025
```

```catala
scope Test_Extranjero_Sin_Dias_Desplazado_2025:
  definition result.annual_fixed_employment_income equals $100,000.00
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 0
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $0.00
  assertion result.foreign_work_taxable_income = $0.00

scope Test_Extranjero_Importe_Minimo_Positivo_2025:
  definition result.annual_fixed_employment_income equals $0.00
  definition result.specific_foreign_services_income equals $0.01
  definition result.days_abroad equals 0
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $0.01
  assertion result.foreign_work_taxable_income = $0.00

scope Test_Extranjero_Limite_Bajo_60100_2025:
  definition result.annual_fixed_employment_income equals $60,099.99
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $60,099.99
  assertion result.foreign_work_taxable_income = $0.00

scope Test_Extranjero_Limite_En_60100_2025:
  definition result.annual_fixed_employment_income equals $60,100.00
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $60,100.00
  assertion result.foreign_work_taxable_income = $0.00

scope Test_Extranjero_Limite_Sobre_60100_2025:
  definition result.annual_fixed_employment_income equals $60,100.01
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $60,100.00
  assertion result.foreign_work_taxable_income = $0.01

scope Test_Extranjero_Reparto_Proporcional_Por_Dias_2025:
  definition result.annual_fixed_employment_income equals $73,000.00
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 183
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.prorated_foreign_income = $36,600.00
  assertion result.foreign_work_exempt_income = $36,600.00

scope Test_Extranjero_Retribuciones_Especificas_Mas_Reparto_2025:
  definition result.annual_fixed_employment_income equals $36,500.00
  definition result.specific_foreign_services_income equals $10,000.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $46,500.00
  assertion result.foreign_work_taxable_income = $0.00

scope Test_Extranjero_Sobre_Limite_Con_Especificas_2025:
  definition result.annual_fixed_employment_income equals $50,000.00
  definition result.specific_foreign_services_income equals $20,000.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $60,100.00
  assertion result.foreign_work_taxable_income = $9,900.00

scope Test_Extranjero_Anio_Bisiesto_2025:
  definition result.annual_fixed_employment_income equals $36,600.00
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 366
  definition result.days_in_year equals 366
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $36,600.00

scope Test_Extranjero_Sin_Entidad_No_Residente_2025:
  definition result.annual_fixed_employment_income equals $50,000.00
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals false
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $0.00
  assertion result.foreign_work_taxable_income = $50,000.00

scope Test_Extranjero_Sin_Impuesto_Identico_2025:
  definition result.annual_fixed_employment_income equals $50,000.00
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals false
  definition result.excess_regime_applies equals false
  assertion result.foreign_work_exempt_income = $0.00

scope Test_Extranjero_Regimen_De_Excesos_2025:
  definition result.annual_fixed_employment_income equals $50,000.00
  definition result.specific_foreign_services_income equals $0.00
  definition result.days_abroad equals 365
  definition result.days_in_year equals 365
  definition result.works_for_non_resident_entity equals true
  definition result.taxed_abroad_on_identical_or_analogous_tax equals true
  definition result.excess_regime_applies equals true
  assertion result.foreign_work_exempt_income = $0.00
```

## 3. Resto de rentas exentas (art. 6.4 y art. 7.d, r, w e y LIRPF)

```catala
#[test]
declaration scope Test_General_Renta_Sujeta_A_Sucesiones_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Renta_No_Sujeta_A_Sucesiones_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Danos_Personales_Cero_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Danos_Personales_Importe_Minimo_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Danos_Personales_Limite_Cuantia_Reconocida_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Danos_Mediacion_Limite_Valoracion_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Danos_Mediacion_Sin_Requisitos_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Seguro_Accidentes_Limite_Valoracion_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Seguro_Accidentes_Primas_Deducibles_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Entierro_Limite_Gastos_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Entierro_Gastos_Sobre_La_Prestacion_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Patrimonios_Protegidos_Bajo_Tres_Iprem_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Patrimonios_Protegidos_En_Tres_Iprem_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Patrimonios_Protegidos_Sobre_Tres_Iprem_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Renta_Minima_Bajo_Uno_Y_Medio_Iprem_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Renta_Minima_En_Uno_Y_Medio_Iprem_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Renta_Minima_Sobre_Uno_Y_Medio_Iprem_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Otras_Letras_Del_Articulo_Siete_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025

#[test]
declaration scope Test_General_Suma_De_Rentas_Exentas_2025:
  output result scope Exemptions_and_accrual_2025.GeneralExemptions2025
```

```catala
scope Test_General_Renta_Sujeta_A_Sucesiones_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals true
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.income_subject_to_irpf = false

scope Test_General_Renta_No_Sujeta_A_Sucesiones_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.income_subject_to_irpf = true

scope Test_General_Danos_Personales_Cero_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_damages_income = $0.00
  assertion result.general_exempt_income = $0.00

scope Test_General_Danos_Personales_Importe_Minimo_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.01
  definition result.damages_recognised_amount equals $0.01
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_damages_income = $0.01
  assertion result.general_exempt_income = $0.01

scope Test_General_Danos_Personales_Limite_Cuantia_Reconocida_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $10,000.00
  definition result.damages_recognised_amount equals $8,000.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_damages_income = $8,000.00

scope Test_General_Danos_Mediacion_Limite_Valoracion_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $12,000.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $10,000.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_damages_income = $10,000.00

scope Test_General_Danos_Mediacion_Sin_Requisitos_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $12,000.00
  definition result.mediation_requirements_met equals false
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $10,000.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_damages_income = $0.00

scope Test_General_Seguro_Accidentes_Limite_Valoracion_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $5,000.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $4,000.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_damages_income = $4,000.00

scope Test_General_Seguro_Accidentes_Primas_Deducibles_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $5,000.00
  definition result.accident_insurance_premiums_deductible equals true
  definition result.damages_valuation_system_amount equals $4,000.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_damages_income = $0.00

scope Test_General_Entierro_Limite_Gastos_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $3,000.00
  definition result.burial_expenses_incurred equals $2,500.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_burial_income = $2,500.00

scope Test_General_Entierro_Gastos_Sobre_La_Prestacion_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $2,000.00
  definition result.burial_expenses_incurred equals $2,500.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_burial_income = $2,000.00

scope Test_General_Patrimonios_Protegidos_Bajo_Tres_Iprem_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $21,599.99
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $7,200.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_protected_assets_income = $21,599.99

scope Test_General_Patrimonios_Protegidos_En_Tres_Iprem_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $21,600.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $7,200.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_protected_assets_income = $21,600.00

scope Test_General_Patrimonios_Protegidos_Sobre_Tres_Iprem_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $21,600.01
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $7,200.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_protected_assets_income = $21,600.00

scope Test_General_Renta_Minima_Bajo_Uno_Y_Medio_Iprem_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $10,799.99
  definition result.public_income_indicator equals $7,200.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_minimum_income_support_income = $10,799.99

scope Test_General_Renta_Minima_En_Uno_Y_Medio_Iprem_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $10,800.00
  definition result.public_income_indicator equals $7,200.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_minimum_income_support_income = $10,800.00

scope Test_General_Renta_Minima_Sobre_Uno_Y_Medio_Iprem_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $10,800.01
  definition result.public_income_indicator equals $7,200.00
  definition result.other_article_7_exempt_income equals $0.00
  assertion result.exempt_minimum_income_support_income = $10,800.00

scope Test_General_Otras_Letras_Del_Articulo_Siete_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $0.00
  definition result.damages_recognised_amount equals $0.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $0.00
  definition result.burial_income equals $0.00
  definition result.burial_expenses_incurred equals $0.00
  definition result.protected_assets_income equals $0.00
  definition result.minimum_income_support_income equals $0.00
  definition result.public_income_indicator equals $0.00
  definition result.other_article_7_exempt_income equals $5,000.01
  assertion result.general_exempt_income = $5,000.01

scope Test_General_Suma_De_Rentas_Exentas_2025:
  definition result.income_subject_to_inheritance_and_gift_tax equals false
  definition result.damages_recognised_income equals $10,000.00
  definition result.damages_recognised_amount equals $10,000.00
  definition result.mediated_damages_income equals $0.00
  definition result.mediation_requirements_met equals true
  definition result.accident_insurance_damages_income equals $0.00
  definition result.accident_insurance_premiums_deductible equals false
  definition result.damages_valuation_system_amount equals $4,000.00
  definition result.burial_income equals $3,000.00
  definition result.burial_expenses_incurred equals $2,500.00
  definition result.protected_assets_income equals $25,000.00
  definition result.minimum_income_support_income equals $12,000.00
  definition result.public_income_indicator equals $7,200.00
  definition result.other_article_7_exempt_income equals $5,000.00
  assertion result.exempt_damages_income = $10,000.00
  assertion result.exempt_burial_income = $2,500.00
  assertion result.exempt_protected_assets_income = $21,600.00
  assertion result.exempt_minimum_income_support_income = $10,800.00
  assertion result.general_exempt_income = $49,900.00
```

## 4. Imputación temporal (art. 14 LIRPF)

```catala
#[test]
declaration scope Test_Imputacion_Inicio_Del_Periodo_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Dia_Anterior_Al_Devengo_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_En_La_Fecha_De_Devengo_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Dia_Siguiente_Al_Devengo_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Fallecimiento_Antes_Del_Devengo_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Fallecimiento_El_Dia_Del_Devengo_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Ganancia_Patrimonial_Alteracion_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Pendiente_De_Resolucion_Judicial_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Ganancia_De_Ayuda_Publica_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Aplazamiento_Un_Dia_Antes_De_Un_Anio_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Aplazamiento_Justo_Un_Anio_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Aplazamiento_Un_Dia_Mas_De_Un_Anio_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Autoliquidacion_Complementaria_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Sin_Autoliquidacion_Complementaria_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Rentas_Pendientes_Por_Cambio_De_Residencia_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025

#[test]
declaration scope Test_Imputacion_Sin_Rentas_Pendientes_2025:
  output result scope Exemptions_and_accrual_2025.TemporalImputation2025
```

```catala
scope Test_Imputacion_Inicio_Del_Periodo_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-01-01|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_date = |2025-01-01|
  assertion result.imputed_tax_year = 2025
  assertion result.imputation_within_tax_period = true

scope Test_Imputacion_Dia_Anterior_Al_Devengo_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-12-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_date = |2025-12-30|
  assertion result.imputed_tax_year = 2025
  assertion result.imputation_within_tax_period = true

scope Test_Imputacion_En_La_Fecha_De_Devengo_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-12-31|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_date = |2025-12-31|
  assertion result.imputed_tax_year = 2025
  assertion result.imputation_within_tax_period = true

scope Test_Imputacion_Dia_Siguiente_Al_Devengo_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2027-01-01|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_date = |2027-01-01|
  assertion result.imputed_tax_year = 2027
  assertion result.imputation_within_tax_period = false

scope Test_Imputacion_Fallecimiento_Antes_Del_Devengo_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Present content |2025-06-30|
  definition result.employment_or_capital_income_due_date equals |2025-12-31|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.pending_income_imputed_to_final_period = true
  assertion result.imputation_within_tax_period = false

scope Test_Imputacion_Fallecimiento_El_Dia_Del_Devengo_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Present content |2025-06-30|
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_within_tax_period = true

scope Test_Imputacion_Ganancia_Patrimonial_Alteracion_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2027-02-01|
  definition result.is_capital_gain_or_loss equals true
  definition result.capital_gain_alteration_date equals |2025-03-15|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_date = |2025-03-15|
  assertion result.imputed_tax_year = 2025
  assertion result.imputation_within_tax_period = true

scope Test_Imputacion_Pendiente_De_Resolucion_Judicial_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-05-01|
  definition result.is_capital_gain_or_loss equals true
  definition result.capital_gain_alteration_date equals |2025-04-01|
  definition result.judicial_resolution_pending equals true
  definition result.judicial_resolution_final_date equals |2028-09-20|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_date = |2028-09-20|
  assertion result.imputed_tax_year = 2028
  assertion result.imputation_within_tax_period = false

scope Test_Imputacion_Ganancia_De_Ayuda_Publica_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-05-01|
  definition result.is_capital_gain_or_loss equals true
  definition result.capital_gain_alteration_date equals |2025-11-15|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals true
  definition result.public_aid_collection_date equals |2025-11-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.imputation_date = |2025-11-30|
  assertion result.imputed_tax_year = 2025
  assertion result.imputation_within_tax_period = true

scope Test_Imputacion_Aplazamiento_Un_Dia_Antes_De_Un_Anio_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-12-31|
  definition result.last_installment_due_date equals |2025-12-30|
  assertion result.installment_price_deferral_exceeds_one_year = false

scope Test_Imputacion_Aplazamiento_Justo_Un_Anio_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-12-31|
  definition result.last_installment_due_date equals |2025-12-31|
  assertion result.installment_price_deferral_exceeds_one_year = false

scope Test_Imputacion_Aplazamiento_Un_Dia_Mas_De_Un_Anio_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-12-31|
  definition result.last_installment_due_date equals |2027-01-01|
  assertion result.installment_price_deferral_exceeds_one_year = true

scope Test_Imputacion_Autoliquidacion_Complementaria_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals true
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.complementary_self_assessment_required = true

scope Test_Imputacion_Sin_Autoliquidacion_Complementaria_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.complementary_self_assessment_required = false

scope Test_Imputacion_Rentas_Pendientes_Por_Cambio_De_Residencia_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals true
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.pending_income_imputed_to_final_period = true

scope Test_Imputacion_Sin_Rentas_Pendientes_2025:
  definition result.tax_year equals 2025
  definition result.deceased_on equals Absent
  definition result.employment_or_capital_income_due_date equals |2025-06-30|
  definition result.is_capital_gain_or_loss equals false
  definition result.capital_gain_alteration_date equals |2025-06-30|
  definition result.judicial_resolution_pending equals false
  definition result.judicial_resolution_final_date equals |2025-06-30|
  definition result.public_aid_capital_gain equals false
  definition result.public_aid_collection_date equals |2025-06-30|
  definition result.received_in_later_tax_period equals false
  definition result.loses_contributor_status equals false
  definition result.delivery_date equals |2025-01-01|
  definition result.last_installment_due_date equals |2025-06-30|
  assertion result.pending_income_imputed_to_final_period = false
```

```catala
#[test]
declaration scope Test_Liberty_Dependency_Exemptions_Positive_2025:
  output result scope Exemptions_and_accrual_2025.LibertyAndDependencyExemptions2025

#[test]
declaration scope Test_Liberty_Dependency_Exemptions_Zero_2025:
  output result scope Exemptions_and_accrual_2025.LibertyAndDependencyExemptions2025

#[test]
declaration scope Test_Liberty_Dependency_Exemptions_Negative_2025:
  output result scope Exemptions_and_accrual_2025.LibertyAndDependencyExemptions2025
```

```catala
scope Test_Liberty_Dependency_Exemptions_Positive_2025:
  definition result.liberty_deprivation_compensation_income equals $12,345.67
  definition result.dependency_care_public_benefits_income equals $890.12
  assertion result.exempt_liberty_deprivation_compensation_income = $12,345.67
  assertion result.exempt_dependency_care_public_benefits_income = $890.12
  assertion result.liberty_and_dependency_exempt_income = $13,235.79

scope Test_Liberty_Dependency_Exemptions_Zero_2025:
  definition result.liberty_deprivation_compensation_income equals $0
  definition result.dependency_care_public_benefits_income equals $0
  assertion result.exempt_liberty_deprivation_compensation_income = $0
  assertion result.exempt_dependency_care_public_benefits_income = $0
  assertion result.liberty_and_dependency_exempt_income = $0

scope Test_Liberty_Dependency_Exemptions_Negative_2025:
  definition result.liberty_deprivation_compensation_income equals -$1.00
  definition result.dependency_care_public_benefits_income equals -$0.01
  assertion result.exempt_liberty_deprivation_compensation_income = $0
  assertion result.exempt_dependency_care_public_benefits_income = $0
  assertion result.liberty_and_dependency_exempt_income = $0
```
