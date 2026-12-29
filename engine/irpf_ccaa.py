"""Enrutamiento de la liquidación autonómica del IRPF por residencia.

Este módulo solo conecta scopes Catala. Las especificaciones de cada comunidad conservan el
cálculo de escala, mínimos y cuota; aquí se elige el cierre territorial y se adaptan los nombres
de sus interfaces.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any

import vertical_catala as vc
from vertical_states import Evidence

CCAA = "ccaa_2026"

# Los códigos de los tickets territoriales difieren de los de residencia en dos casos.
_ALIASES = {"CA": "CN", "MU": "MC"}


def _residence(code: str) -> str:
    key = code.strip().upper()
    return _ALIASES.get(key, key)


# La clave es la salida monetaria del scope. El llamador solo selecciona deducciones
# de su territorio y no puede indicar un módulo, una salida arbitraria o un importe.
DEDUCTIONS = {
    "AN": {
        "birth_adoption_or_foster_deduction": (
            "Andalucia_birth_and_adoption_deductions", "AndaluciaBirthAdoptionOrFosterDeduction",
        ),
        "international_adoption_deduction": (
            "Andalucia_birth_and_adoption_deductions", "AndaluciaInternationalAdoptionDeduction",
        ),
        "disabled_person_assistance_deduction": (
            "Andalucia_care_deductions", "AndaluciaDisabledPersonAssistanceDeduction",
        ),
        "dependent_care_contributions_deduction": (
            "Andalucia_care_deductions", "AndaluciaDependentCareContributionsDeduction",
        ),
        "company_investment_deduction": ("Andalucia_company_investment_deduction", "AndaluciaCompanyInvestmentDeduction"),
        "taxpayer_disability_deduction": ("Andalucia_disability_deductions", "AndaluciaTaxpayerDisabilityDeduction"),
        "spouse_disability_deduction": ("Andalucia_disability_deductions", "AndaluciaSpouseDisabilityDeduction"),
        "single_parent_family_deduction": ("Andalucia_family_deductions", "AndaluciaSingleParentFamilyDeduction"),
        "large_family_deduction": ("Andalucia_family_deductions", "AndaluciaLargeFamilyDeduction"),
        "primary_residence_investment_deduction": (
            "Andalucia_housing_deductions", "AndaluciaPrimaryResidenceInvestmentDeduction",
        ),
        "primary_residence_rent_deduction": ("Andalucia_housing_deductions", "AndaluciaPrimaryResidenceRentDeduction"),
        "ecological_donations_deduction": (
            "Andalucia_legal_defence_and_donations_deductions", "AndaluciaEcologicalDonationsDeduction",
        ),
    },
    "AR": {
        "international_adoption_deduction": (
            "Aragon_adoption_and_first_child_deductions", "AragonInternationalAdoptionDeduction",
        ),
        "first_and_second_child_rural_deduction": (
            "Aragon_adoption_and_first_child_deductions", "AragonFirstAndSecondChildRuralDeduction",
        ),
        "third_or_later_child_deduction": ("Aragon_birth_and_disability_deductions", "AragonThirdOrLaterChildDeduction"),
        "disabled_child_birth_deduction": ("Aragon_birth_and_disability_deductions", "AragonDisabledChildBirthDeduction"),
        "childcare_deduction": ("Aragon_childcare_deduction", "AragonChildcareDeduction"),
        "dependent_care_deduction": ("Aragon_dependent_care_deduction", "AragonDependentCareDeduction"),
        "ecological_and_research_donations_deduction": (
            "Aragon_ecological_and_research_donations_deduction", "AragonEcologicalAndResearchDonationsDeduction",
        ),
        "new_company_investment_deduction": ("Aragon_investment_deductions", "AragonNewCompanyInvestmentDeduction"),
        "social_economy_investment_deduction": ("Aragon_investment_deductions", "AragonSocialEconomyInvestmentDeduction"),
        "dacion_en_pago_rent_deduction": ("Aragon_rent_deductions", "AragonDacionEnPagoRentDeduction"),
        "social_housing_rent_deduction": ("Aragon_rent_deductions", "AragonSocialHousingRentDeduction"),
        "over_70_deduction": ("Aragon_senior_and_transport_deductions", "AragonOver70Deduction"),
    },
    "AS": {
        "international_adoption_deduction": (
            "Asturias_birth_and_adoption_deductions", "AsturiasInternationalAdoptionDeduction",
        ),
        "multiple_birth_deduction": ("Asturias_birth_and_adoption_deductions", "AsturiasMultipleBirthDeduction"),
        "depopulation_birth_deduction": ("Asturias_birth_and_adoption_deductions", "AsturiasDepopulationBirthDeduction"),
        "childcare_deduction": ("Asturias_childcare_deductions", "AsturiasChildcareDeduction"),
        "descendant_care_deduction": ("Asturias_childcare_deductions", "AsturiasDescendantCareDeduction"),
        "company_investment_deduction": ("Asturias_company_investment_deduction", "AsturiasCompanyInvestmentDeduction"),
        "large_family_deduction": ("Asturias_family_deductions", "AsturiasLargeFamilyDeduction"),
        "single_parent_family_deduction": ("Asturias_family_deductions", "AsturiasSingleParentFamilyDeduction"),
        "non_remunerated_foster_care_deduction": (
            "Asturias_foster_care_deductions", "AsturiasNonRemuneratedFosterCareDeduction",
        ),
        "family_foster_care_deduction": ("Asturias_foster_care_deductions", "AsturiasFamilyFosterCareDeduction"),
        "disabled_housing_deduction": ("Asturias_home_acquisition_deductions", "AsturiasDisabledHousingDeduction"),
        "rent_deduction": ("Asturias_rent_deductions", "AsturiasRentDeduction"),
    },
    "IB": {
        "birth_deduction": ("BalearicIslands_birth_and_adoption_deductions", "BalearicIslandsBirthDeduction"),
        "adoption_deduction": ("BalearicIslands_birth_and_adoption_deductions", "BalearicIslandsAdoptionDeduction"),
        "elderly_or_disabled_care_deduction": (
            "BalearicIslands_care_deductions", "BalearicIslandsElderlyOrDisabledCareDeduction",
        ),
        "childcare_deduction": ("BalearicIslands_care_deductions", "BalearicIslandsChildcareDeduction"),
        "company_investment_deduction": (
            "BalearicIslands_company_investment_deduction", "BalearicIslandsCompanyInvestmentDeduction",
        ),
        "research_donations_deduction": (
            "BalearicIslands_cultural_and_research_donations_deductions", "BalearicIslandsResearchDonationsDeduction",
        ),
        "disability_deduction": ("BalearicIslands_disability_and_ela_deductions", "BalearicIslandsDisabilityDeduction"),
        "catalan_language_donations_deduction": (
            "BalearicIslands_language_and_third_sector_donations_deductions", "BalearicIslandsCatalanLanguageDonationsDeduction",
        ),
        "third_sector_donations_deduction": (
            "BalearicIslands_language_and_third_sector_donations_deductions", "BalearicIslandsThirdSectorDonationsDeduction",
        ),
        "primary_residence_rent_deduction": (
            "BalearicIslands_rent_deductions", "BalearicIslandsPrimaryResidenceRentDeduction",
        ),
    },
    "CN": {
        "birth_or_adoption_deduction": ("Canarias_birth_and_large_family_deductions", "CanariasBirthOrAdoptionDeduction"),
        "large_family_deduction": ("Canarias_birth_and_large_family_deductions", "CanariasLargeFamilyDeduction"),
        "built_heritage_restoration_deduction": (
            "Canarias_built_heritage_and_home_investment_deductions", "CanariasBuiltHeritageRestorationDeduction",
        ),
        "primary_residence_investment_deduction": (
            "Canarias_built_heritage_and_home_investment_deductions", "CanariasPrimaryResidenceInvestmentDeduction",
        ),
        "company_investment_deduction": ("Canarias_company_investment_deduction", "CanariasCompanyInvestmentDeduction"),
        "cultural_donations_deduction": (
            "Canarias_cultural_and_nonprofit_donations", "CanariasCulturalDonationsDeduction",
        ),
        "non_profit_donations_deduction": (
            "Canarias_cultural_and_nonprofit_donations", "CanariasNonProfitDonationsDeduction",
        ),
        "ecological_donations_deduction": (
            "Canarias_ecological_and_heritage_donations", "CanariasEcologicalDonationsDeduction",
        ),
        "heritage_donations_deduction": (
            "Canarias_ecological_and_heritage_donations", "CanariasHeritageDonationsDeduction",
        ),
        "foster_care_deduction": ("Canarias_foster_care_and_childcare_deductions", "CanariasFosterCareDeduction"),
        "childcare_deduction": ("Canarias_foster_care_and_childcare_deductions", "CanariasChildcareDeduction"),
        "disabled_dependent_deduction": ("Canarias_health_and_care_deductions", "CanariasDisabledDependentDeduction"),
        "energy_rehabilitation_deduction": ("Canarias_home_works_deductions", "CanariasEnergyRehabilitationDeduction"),
        "disability_home_adaptation_deduction": (
            "Canarias_home_works_deductions", "CanariasDisabilityHomeAdaptationDeduction",
        ),
        "taxpayer_circumstances_deduction": (
            "Canarias_personal_circumstances_deductions", "CanariasTaxpayerCircumstancesDeduction",
        ),
        "single_parent_family_deduction": (
            "Canarias_personal_circumstances_deductions", "CanariasSingleParentFamilyDeduction",
        ),
        "primary_residence_rent_deduction": (
            "Canarias_primary_residence_rent_deductions", "CanariasPrimaryResidenceRentDeduction",
        ),
        "deed_in_lieu_rent_deduction": ("Canarias_primary_residence_rent_deductions", "CanariasDeedInLieuRentDeduction"),
    },
    "CB": {
        "childcare_deduction": ("Cantabria_childcare_deductions", "CantabriaChildcareDeduction"),
        "donations_deduction": ("Cantabria_donations_deduction", "CantabriaDonationsDeduction"),
        "family_care_deduction": ("Cantabria_family_care_and_birth_deductions", "CantabriaFamilyCareDeduction"),
        "birth_or_adoption_deduction": (
            "Cantabria_family_care_and_birth_deductions", "CantabriaBirthOrAdoptionDeduction",
        ),
        "foster_care_deduction": ("Cantabria_foster_and_single_parent_deductions", "CantabriaFosterCareDeduction"),
        "single_parent_family_deduction": (
            "Cantabria_foster_and_single_parent_deductions", "CantabriaSingleParentFamilyDeduction",
        ),
        "new_company_investment_deduction": ("Cantabria_investment_deductions", "CantabriaNewCompanyInvestmentDeduction"),
        "primary_residence_rent_deduction": ("Cantabria_rent_deductions", "CantabriaPrimaryResidenceRentDeduction"),
        "depopulation_rent_deduction": ("Cantabria_rent_deductions", "CantabriaDepopulationRentDeduction"),
    },
    "CM": {
        "birth_or_adoption_deduction": (
            "CastileLaMancha_birth_and_family_deductions", "CastileLaManchaBirthOrAdoptionDeduction",
        ),
        "large_family_deduction": ("CastileLaMancha_birth_and_family_deductions", "CastileLaManchaLargeFamilyDeduction"),
        "single_parent_family_deduction": (
            "CastileLaMancha_birth_and_family_deductions", "CastileLaManchaSingleParentFamilyDeduction",
        ),
        "taxpayer_disability_deduction": (
            "CastileLaMancha_disability_and_elderly_deductions", "CastileLaManchaTaxpayerDisabilityDeduction",
        ),
        "dependent_disability_deduction": (
            "CastileLaMancha_disability_and_elderly_deductions", "CastileLaManchaDependentDisabilityDeduction",
        ),
        "taxpayer_over_75_deduction": (
            "CastileLaMancha_disability_and_elderly_deductions", "CastileLaManchaElderlyDeduction",
        ),
        "elderly_care_deduction": (
            "CastileLaMancha_disability_and_elderly_deductions", "CastileLaManchaElderlyDeduction",
        ),
        "development_cooperation_donations_deduction": (
            "CastileLaMancha_donations_deductions", "CastileLaManchaDevelopmentCooperationDonationsDeduction",
        ),
        "research_donations_deduction": (
            "CastileLaMancha_donations_deductions", "CastileLaManchaResearchDonationsDeduction",
        ),
        "cultural_heritage_donations_deduction": (
            "CastileLaMancha_donations_deductions", "CastileLaManchaCulturalHeritageDonationsDeduction",
        ),
        "large_family_rent_deduction": (
            "CastileLaMancha_family_rent_deductions", "CastileLaManchaLargeFamilyRentDeduction",
        ),
        "single_parent_rent_deduction": (
            "CastileLaMancha_family_rent_deductions", "CastileLaManchaSingleParentRentDeduction",
        ),
        "disabled_tenant_rent_deduction": (
            "CastileLaMancha_family_rent_deductions", "CastileLaManchaDisabledTenantRentDeduction",
        ),
        "foster_care_deduction": ("CastileLaMancha_foster_care_deductions", "CastileLaManchaFosterCareDeduction"),
        "elderly_foster_care_deduction": (
            "CastileLaMancha_foster_care_deductions", "CastileLaManchaElderlyFosterCareDeduction",
        ),
        "company_shares_investment_deduction": (
            "CastileLaMancha_investment_deductions", "CastileLaManchaCompanySharesInvestmentDeduction",
        ),
        "social_economy_investment_deduction": (
            "CastileLaMancha_investment_deductions", "CastileLaManchaSocialEconomyInvestmentDeduction",
        ),
        "young_tenant_rent_deduction": ("CastileLaMancha_rent_deductions", "CastileLaManchaYoungTenantRentDeduction"),
        "debt_relief_rent_deduction": ("CastileLaMancha_rent_deductions", "CastileLaManchaDebtReliefTenantRentDeduction"),
    },
    "CL": {
        "birth_or_adoption_deduction": (
            "CastileAndLeon_birth_and_adoption_deductions", "CastileAndLeonBirthOrAdoptionDeduction",
        ),
        "disability_deduction": ("CastileAndLeon_disability_deduction", "CastileAndLeonDisabilityDeduction"),
        "natural_space_donation_deduction": (
            "CastileAndLeon_donations_deductions", "CastileAndLeonNaturalSpaceDonationDeduction",
        ),
        "foundation_donation_deduction": (
            "CastileAndLeon_donations_deductions", "CastileAndLeonFoundationDonationDeduction",
        ),
        "research_donation_deduction": ("CastileAndLeon_donations_deductions", "CastileAndLeonResearchDonationDeduction"),
        "entrepreneurship_deduction": (
            "CastileAndLeon_entrepreneurship_deduction", "CastileAndLeonEntrepreneurshipDeduction",
        ),
        "heritage_investment_deduction": (
            "CastileAndLeon_heritage_deductions", "CastileAndLeonHeritageInvestmentDeduction",
        ),
        "heritage_donation_deduction": ("CastileAndLeon_heritage_deductions", "CastileAndLeonHeritageDonationDeduction"),
        "large_family_deduction": ("CastileAndLeon_large_family_deduction", "CastileAndLeonLargeFamilyDeduction"),
        "adoption_expenses_deduction": (
            "CastileAndLeon_multiple_birth_and_adoption_expenses_deductions", "CastileAndLeonAdoptionExpensesDeduction",
        ),
        "young_tenant_deduction": ("CastileAndLeon_young_tenant_deductions", "CastileAndLeonYoungTenantDeduction"),
    },
    "CT": {
        "angel_investor_deduction": ("Catalonia_angel_investor_deduction", "CataloniaAngelInvestorDeduction"),
        "birth_or_adoption_deduction": ("Catalonia_birth_and_foster_deductions", "CataloniaBirthOrAdoptionDeduction"),
        "foster_care_deduction": ("Catalonia_birth_and_foster_deductions", "CataloniaBirthOrAdoptionDeduction"),
        "environment_donations_deduction": (
            "Catalonia_environment_and_forest_deductions", "CataloniaEnvironmentDonationsDeduction",
        ),
        "forest_investment_deduction": (
            "Catalonia_environment_and_forest_deductions", "CataloniaForestInvestmentDeduction",
        ),
        "primary_residence_investment_deduction": (
            "Catalonia_housing_deductions", "CataloniaPrimaryResidenceInvestmentDeduction",
        ),
        "language_donations_deduction": (
            "Catalonia_language_and_research_donations_deductions", "CataloniaLanguageDonationsDeduction",
        ),
        "research_donations_deduction": (
            "Catalonia_language_and_research_donations_deductions", "CataloniaResearchDonationsDeduction",
        ),
        "primary_residence_rent_deduction": ("Catalonia_rent_deductions", "CataloniaPrimaryResidenceRentDeduction"),
        "gender_violence_rent_deduction": ("Catalonia_rent_deductions", "CataloniaGenderViolenceRentDeduction"),
        "widowhood_deduction": ("Catalonia_widowhood_and_celiac_deductions", "CataloniaWidowhoodDeduction"),
    },
    "CV": {
        "birth_or_adoption_deduction": ("Valencia_birth_and_foster_deductions", "ValenciaBirthOrAdoptionDeduction"),
        "foster_care_deduction": ("Valencia_birth_and_foster_deductions", "ValenciaFosterCareDeduction"),
        "business_investment_deduction": (
            "Valencia_business_investment_deduction", "ValenciaBusinessInvestmentDeduction",
        ),
        "childcare_deduction": ("Valencia_childcare_and_reconciliation_deductions", "ValenciaChildcareDeduction"),
        "work_family_reconciliation_deduction": (
            "Valencia_childcare_and_reconciliation_deductions", "ValenciaWorkFamilyReconciliationDeduction",
        ),
        "valencian_language_donations_deduction": (
            "Valencia_cultural_patronage_donations", "ValenciaValencianLanguageDonationsDeduction",
        ),
        "cultural_patronage_donations_deduction": (
            "Valencia_cultural_patronage_donations", "ValenciaCulturalPatronageDonationsDeduction",
        ),
        "disabled_taxpayer_deduction": (
            "Valencia_disabled_and_ascendants_deductions", "ValenciaDisabledTaxpayerDeduction",
        ),
        "ascendants_deduction": ("Valencia_disabled_and_ascendants_deductions", "ValenciaAscendantsDeduction"),
        "ecological_donations_deduction": (
            "Valencia_ecological_and_heritage_donations", "ValenciaEcologicalDonationsDeduction",
        ),
        "heritage_donations_deduction": (
            "Valencia_ecological_and_heritage_donations", "ValenciaHeritageDonationsDeduction",
        ),
        "multiple_birth_deduction": ("Valencia_family_structure_deductions", "ValenciaMultipleBirthDeduction"),
        "disabled_child_birth_deduction": ("Valencia_family_structure_deductions", "ValenciaDisabledChildBirthDeduction"),
        "large_or_single_parent_family_deduction": (
            "Valencia_family_structure_deductions", "ValenciaLargeOrSingleParentFamilyDeduction",
        ),
        "disabled_home_acquisition_deduction": (
            "Valencia_home_acquisition_deductions", "ValenciaDisabledHomeAcquisitionDeduction",
        ),
        "primary_residence_lease_deduction": ("Valencia_home_lease_deductions", "ValenciaPrimaryResidenceLeaseDeduction"),
    },
    "EX": {
        "multiple_birth_deduction": ("Extremadura_birth_and_foster_deductions", "ExtremaduraMultipleBirthDeduction"),
        "birth_or_adoption_deduction": ("Extremadura_birth_and_foster_deductions", "ExtremaduraBirthOrAdoptionDeduction"),
        "foster_care_deduction": ("Extremadura_birth_and_foster_deductions", "ExtremaduraFosterCareDeduction"),
        "company_investment_deduction": (
            "Extremadura_business_investment_deduction", "ExtremaduraCompanyInvestmentDeduction",
        ),
        "disabled_relative_care_deduction": ("Extremadura_care_deductions", "ExtremaduraDisabledRelativeCareDeduction"),
        "child_care_deduction": ("Extremadura_care_deductions", "ExtremaduraChildCareDeduction"),
        "widowhood_deduction": ("Extremadura_employment_and_widowhood_deductions", "ExtremaduraWidowhoodDeduction"),
        "cultural_and_sports_patronage_deduction": (
            "Extremadura_patronage_donations_deduction", "ExtremaduraCulturalAndSportsPatronageDeduction",
        ),
        "primary_residence_rent_deduction": (
            "Extremadura_primary_housing_deductions", "ExtremaduraPrimaryResidenceRentDeduction",
        ),
    },
    "LR": {
        "birth_or_adoption_deduction": ("LaRioja_birth_and_adoption_deduction", "LaRiojaBirthOrAdoptionDeduction"),
        "small_municipality_childcare_deduction": (
            "LaRioja_childcare_deductions", "LaRiojaSmallMunicipalityChildcareDeduction",
        ),
        "childcare_deduction": ("LaRioja_childcare_deductions", "LaRiojaChildcareDeduction"),
        "foster_care_deduction": ("LaRioja_foster_care_deduction", "LaRiojaFosterCareDeduction"),
        "promotion_donations_deduction": (
            "LaRioja_patronage_and_heritage_deductions", "LaRiojaPatronageDonationsDeduction",
        ),
        "heritage_patronage_donations_deduction": (
            "LaRioja_patronage_and_heritage_deductions", "LaRiojaPatronageDonationsDeduction",
        ),
        "cultural_companies_donations_deduction": (
            "LaRioja_patronage_and_heritage_deductions", "LaRiojaCulturalCompaniesDonationsDeduction",
        ),
        "authors_cultural_goods_donation_deduction": (
            "LaRioja_patronage_and_heritage_deductions", "LaRiojaAuthorsCulturalGoodsDonationDeduction",
        ),
        "heritage_conservation_deduction": (
            "LaRioja_patronage_and_heritage_deductions", "LaRiojaHeritageConservationDeduction",
        ),
        "disability_home_works_deduction": (
            "LaRioja_rural_and_disability_works_deductions", "LaRiojaDisabilityHomeWorksDeduction",
        ),
        "young_home_investment_deduction": ("LaRioja_young_home_deductions", "LaRiojaYoungHomeInvestmentDeduction"),
        "young_home_rent_deduction": ("LaRioja_young_home_deductions", "LaRiojaYoungHomeRentDeduction"),
    },
    "MC": {
        "birth_or_adoption_deduction": ("Murcia_birth_and_disability_deductions", "MurciaBirthOrAdoptionDeduction"),
        "taxpayer_disability_deduction": ("Murcia_birth_and_disability_deductions", "MurciaTaxpayerDisabilityDeduction"),
        "new_entity_investment_deduction": (
            "Murcia_business_investment_deductions", "MurciaNewEntityInvestmentDeduction",
        ),
        "mab_investment_deduction": ("Murcia_business_investment_deductions", "MurciaMabInvestmentDeduction"),
        "social_economy_investment_deduction": (
            "Murcia_business_investment_deductions", "MurciaSocialEconomyInvestmentDeduction",
        ),
        "childcare_deduction": ("Murcia_childcare_deduction", "MurciaChildcareDeduction"),
        "cultural_patronage_donation_deduction": (
            "Murcia_donations_deductions", "MurciaCulturalPatronageDonationDeduction",
        ),
        "biosanitary_research_donation_deduction": (
            "Murcia_donations_deductions", "MurciaBiosanitaryResearchDonationDeduction",
        ),
        "cultural_heritage_asset_donation_deduction": (
            "Murcia_donations_deductions", "MurciaCulturalHeritageAssetDonationDeduction",
        ),
        "unpaid_foster_care_deduction": ("Murcia_foster_care_deduction", "MurciaUnpaidFosterCareDeduction"),
        "housing_investment_deduction": ("Murcia_housing_deductions", "MurciaHousingInvestmentDeduction"),
        "primary_residence_rent_deduction": ("Murcia_rent_deduction", "MurciaPrimaryResidenceRentDeduction"),
        "single_parent_family_deduction": ("Murcia_single_parent_family_deduction", "MurciaSingleParentFamilyDeduction"),
    },
    "MD": {
        "primary_residence_lease_deduction": ("Madrid_housing_lease_deductions", "MadridPrimaryResidenceLeaseDeduction"),
        "birth_or_adoption_deduction": ("Madrid_birth_and_adoption_deductions", "MadridBirthOrAdoptionDeduction"),
        "international_adoption_deduction": ("Madrid_birth_and_adoption_deductions", "MadridInternationalAdoptionDeduction"),
        "birth_or_adoption_housing_deduction": (
            "Madrid_deferred_housing_deductions", "MadridBirthOrAdoptionHousingDeduction",
        ),
        "education_expenses_deduction": ("Madrid_education_deductions", "MadridEducationExpensesDeduction"),
        "studies_loan_interest_deduction": ("Madrid_studies_deductions", "MadridStudiesLoanInterestDeduction"),
        "young_studies_deduction": ("Madrid_studies_deductions", "MadridYoungStudiesDeduction"),
        "new_entity_investment_deduction": ("Madrid_investment_deductions", "MadridNewEntityInvestmentDeduction"),
        "household_employee_contributions_deduction": (
            "Madrid_education_deductions", "MadridHouseholdEmployeeContributionsDeduction",
        ),
        "ascendants_care_deduction": ("Madrid_ascendants_and_selfemployment_deductions", "MadridAscendantsCareDeduction"),
        "family_foster_care_deduction": ("Madrid_foster_care_deductions", "MadridFamilyFosterCareDeduction"),
        "unpaid_elderly_foster_care_deduction": ("Madrid_foster_care_deductions", "MadridUnpaidElderlyFosterCareDeduction"),
        "donations_deduction": ("Madrid_donations_deduction", "MadridDonationsDeduction"),
    },
    "GA": {
        "primary_residence_rent_deduction": ("Galicia_care_and_rent_deductions", "GaliciaPrimaryResidenceRentDeduction"),
        "birth_or_adoption_deduction": ("Galicia_birth_deduction", "GaliciaBirthOrAdoptionDeduction"),
        "school_materials_deduction": ("Galicia_school_materials_deduction", "GaliciaSchoolMaterialsDeduction"),
        "new_company_investment_deduction": ("Galicia_new_company_deductions", "GaliciaNewCompanyInvestmentDeduction"),
        "new_company_financing_deduction": ("Galicia_new_company_deductions", "GaliciaNewCompanyFinancingDeduction"),
        "childcare_deduction": ("Galicia_care_and_rent_deductions", "GaliciaChildcareDeduction"),
        "disabled_senior_assistance_deduction": (
            "Galicia_assistance_and_internet_deductions", "GaliciaDisabledSeniorAssistanceDeduction",
        ),
        "foster_care_deduction": ("Galicia_family_deductions", "GaliciaFosterCareDeduction"),
        "research_donations_deduction": ("Galicia_donations_and_agrarian_deductions", "GaliciaResearchDonationsDeduction"),
    },
}

Facts = Mapping[str, Any]
DeductionFacts = Mapping[str, Facts | list[Facts]]


@dataclass(frozen=True)
class SettlementWithDeductions:
    settlement: Any
    deduction_evidence: tuple[Evidence, ...]

    def __getattr__(self, name: str) -> Any:
        return getattr(self.settlement, name)


@dataclass(frozen=True)
class Route:
    code: str
    name: str
    module: str
    scope: str
    kind: str = "combined"


ROUTES: dict[str, Route] = {
    "AN": Route("AN", "Andalucía", "Andalucia_tax_liability", "AndaluciaTaxLiability"),
    "AR": Route("AR", "Aragón", "Aragon_tax_liability", "AragonTaxLiability", "external_gross"),
    "AS": Route("AS", "Asturias", "Asturias_tax_liability", "AsturiasTaxLiability"),
    "CN": Route("CN", "Canarias", "Canarias_tax_liability", "CanariasTaxLiability"),
    "CB": Route("CB", "Cantabria", "Cantabria_tax_liability", "CantabriaTaxLiability"),
    "CM": Route("CM", "Castilla-La Mancha", "CastileLaMancha_tax_liability", "CastileLaManchaTaxLiability"),
    "CL": Route("CL", "Castilla y León", "CastileAndLeon_tax_liability", "CastileAndLeonTaxLiability"),
    "CT": Route("CT", "Cataluña", "Catalonia_tax_liability", "CataloniaTaxLiability"),
    "EX": Route("EX", "Extremadura", "Extremadura_tax_liability", "ExtremaduraTaxLiability", "external_gross"),
    "GA": Route("GA", "Galicia", "Galicia_tax_liability", "GaliciaTaxLiability"),
    "MD": Route("MD", "Madrid", "Madrid_regional_settlement", "MadridRegionalSettlement", "madrid"),
    "MC": Route("MC", "Murcia", "Murcia_tax_liability", "MurciaTaxLiability"),
    "CV": Route(
        "CV", "Comunitat Valenciana", "Valencia_tax_liability", "ValenciaTaxLiability", "valencia"
    ),
    "IB": Route("IB", "Illes Balears", "BalearicIslands_tax_liability", "BalearicIslandsTaxLiability"),
    "LR": Route("LR", "La Rioja", "LaRioja_tax_liability", "LaRiojaTaxLiability", "la_rioja"),
}


def supported_residences() -> tuple[str, ...]:
    return tuple(ROUTES)


def has_output(route: Route, output: str, backend: Any = vc) -> bool:
    if hasattr(backend, "scope_spec"):
        return output in {name for name, _ in backend.scope_spec(route.module, route.scope, CCAA).outputs}
    generated = backend.module(route.module, CCAA)
    struct = getattr(generated, route.scope)
    return output in struct.fields


def _cents(value: Any) -> int:
    raw = getattr(value, "value", value)
    return int(raw)


def personal_minimum(
    code: str,
    birth_date: Any,
    accrual_date: Any,
    state_minimum: Any,
    *,
    descendants: Any | None = None,
    ascendants: Any | None = None,
    state_descendants_disability: Any | None = None,
    contributor_disability_level: Any | None = None,
    contributor_requires_assistance_or_reduced_mobility: Any | None = None,
    backend: Any = vc,
) -> Any:
    """Run the territorial taxpayer minimum where a closed module changes it.

    Family lists arrive after the state eligibility scopes so regional scales reuse the same
    legally filtered people. Regions without a territorial minimum return the state amount.
    """
    key = _residence(code)
    empty_list = backend.array([])
    descendants = empty_list if descendants is None else descendants
    ascendants = empty_list if ascendants is None else ascendants
    state_descendants_disability = (
        backend.money(0) if state_descendants_disability is None else state_descendants_disability
    )
    contributor_requires_assistance_or_reduced_mobility = (
        backend.boolean(False)
        if contributor_requires_assistance_or_reduced_mobility is None
        else contributor_requires_assistance_or_reduced_mobility
    )
    def regional_list(value: Any) -> Any:
        if not hasattr(backend, "scope_spec") or not isinstance(value, list):
            return value
        return backend.array([backend.Value(item.pointer) for item in value])

    if key == "IB":
        module = "BalearicIslands_minimum"
        disability_level = contributor_disability_level
        if disability_level is None or isinstance(disability_level, str):
            disability_level = backend.enum(
                backend.module("Fiscal_types", CCAA).DisabilityLevel,
                disability_level or "None",
            )
        taxpayer = backend.run(
            module, "BalearicIslandsTaxpayerAllowance", CCAA,
            taxpayer_birth_date=backend.date(birth_date.year, birth_date.month, birth_date.day),
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
        )
        regional_descendants = backend.run(
            module, "BalearicIslandsDescendantsAllowance", CCAA,
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
            allowance_generating_descendants=regional_list(descendants),
        )
        regional_ascendants = backend.run(
            module, "BalearicIslandsAscendantsAllowance", CCAA,
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
            allowance_generating_ascendants=regional_list(ascendants),
        )
        regional_disability = backend.run(
            module, "BalearicIslandsDisabilityAllowance", CCAA,
            contributor_disability_level=disability_level,
            contributor_requires_assistance_or_reduced_mobility=contributor_requires_assistance_or_reduced_mobility,
            allowance_generating_descendants=regional_list(descendants),
            allowance_generating_ascendants=regional_list(ascendants),
        )
        return backend.run(
            module, "BalearicIslandsPersonalAndFamilyAllowance", CCAA,
            regional_taxpayer_personal_allowance=taxpayer.regional_taxpayer_personal_allowance,
            regional_descendants_allowance=regional_descendants.regional_descendants_allowance,
            regional_ascendants_allowance=regional_ascendants.regional_ascendants_allowance,
            regional_disability_allowance=regional_disability.regional_disability_allowance,
        ).regional_personal_and_family_allowance
    if key == "LR":
        module = "LaRioja_minimum"
        regional_descendants = backend.run(
            module, "LaRiojaDescendantsDisabilityAllowance", CCAA,
            accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
            allowance_generating_descendants=regional_list(descendants),
        )
        return backend.run(
            module, "LaRiojaPersonalAndFamilyAllowance", CCAA,
            state_personal_and_family_allowance=state_minimum,
            state_descendants_disability_allowance=state_descendants_disability,
            regional_descendants_disability_allowance=regional_descendants.regional_descendants_disability_allowance,
        ).regional_personal_and_family_allowance
    config = {
        "AN": ("Andalucia_minimum", "AndaluciaTaxpayerAllowance", "AndaluciaPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "CN": ("Canarias_minimum", "CanariasTaxpayerAllowance", "CanariasPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "CL": ("CastileAndLeon_minimum", "CastileAndLeonTaxpayerAllowance", "CastileAndLeonPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "CT": ("Catalonia_minimum", "CataloniaTaxpayerAllowance", "CataloniaPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "GA": ("Galicia_minimum", "GaliciaTaxpayerAllowance", "GaliciaPersonalAndFamilyAllowance", "regional_taxpayer_personal_allowance"),
        "AS": ("Asturias_taxpayer_and_ascendants_minimum", "AsturiasTaxpayerMinimum", None, "regional_taxpayer_minimum"),
        "MD": ("Madrid_taxpayer_and_ascendants_minimum", "MadridTaxpayerPersonalAllowance", None, "regional_taxpayer_personal_allowance"),
        "CV": (
            "Valencia_minimum",
            "ValenciaTaxpayerAllowance",
            "ValenciaPersonalAndFamilyAllowance",
            "regional_taxpayer_personal_allowance",
        ),
    }
    if key not in config:
        return state_minimum
    module, taxpayer_scope, combined_scope, taxpayer_output = config[key]
    taxpayer = backend.run(module, taxpayer_scope, CCAA,
        taxpayer_birth_date=backend.date(birth_date.year, birth_date.month, birth_date.day),
        accrual_date=backend.date(accrual_date.year, accrual_date.month, accrual_date.day),
    )
    if combined_scope is None:
        return getattr(taxpayer, taxpayer_output)
    components = {
        "regional_descendants_allowance": backend.money(0),
        "regional_ascendants_allowance": backend.money(0),
        "regional_disability_allowance": backend.money(0),
        "state_descendants_allowance": backend.money(0),
        "state_ascendants_allowance": backend.money(0),
        "state_disability_allowance": backend.money(0),
    }
    result = backend.run(module, combined_scope, CCAA, **_scope_inputs(backend, module, combined_scope, {
        **components,
        taxpayer_output: getattr(taxpayer, taxpayer_output),
    }))
    return result.regional_personal_and_family_allowance


def _input_names(backend: Any, module: str, scope: str) -> set[str]:
    if hasattr(backend, "scope_spec"):
        return set(backend.scope_spec(module, scope, CCAA).input_names)
    generated = backend.module(module, CCAA)
    struct = getattr(generated, f"{scope}In")
    return {name[:-3] if name.endswith("_in") else name for name in struct.fields}


def _scope_inputs(backend: Any, module: str, scope: str, candidates: dict[str, Any]) -> dict[str, Any]:
    """Select inputs from the generated Catala declaration and reject unknown requirements."""
    names = _input_names(backend, module, scope)
    missing = names - candidates.keys()
    if missing:
        raise backend.ScopeError(f"{module}.{scope}: el enrutador no tiene hechos para: {', '.join(sorted(missing))}")
    return {name: candidates[name] for name in names}


_GROSS_TAX = {
    "CM": ("CastileLaMancha_scale", "CastileLaManchaGrossTax"),
    "CN": ("Canarias_scale", "CanariasGrossTax"),
    "CT": ("Catalonia_scale", "CataloniaGrossTax"),
    "GA": ("Galicia_scale", "GaliciaGrossTax"),
    "IB": ("BalearicIslands_scale", "BalearicIslandsGrossTax"),
}
_INCOME_LIMITS = {
    "CV": ("Valencia_deduction_limits", "ValenciaDeductionsIncomeLimits", (
        "general_income_limit_met", "deduction_amount_coefficient",
        "special_category_income_limit_met", "special_category_deduction_coefficient",
    )),
    "LR": ("LaRioja_deduction_limits", "LaRiojaDeductionsIncomeLimits", ("income_limit_met",)),
}


def _deduction_inputs(
    backend: Any, code: str, required: set[str],
    common: Facts, madrid_income: Facts | None, filing_mode: Any | None,
) -> dict[str, Any]:
    """Calcula una vez los límites compartidos que necesitan las deducciones solicitadas."""
    shared = {name: common[name] for name in required & common.keys()}
    if "regional_gross_tax" in required and "regional_gross_tax" not in shared:
        module, scope = _GROSS_TAX[code]
        gross = backend.run(module, scope, CCAA, **_scope_inputs(backend, module, scope, common))
        shared["regional_gross_tax"] = gross.regional_gross_tax

    bases = {name: common[name] for name in ("general_taxable_base", "savings_taxable_base")}
    if code in _INCOME_LIMITS:
        module, scope, limits = _INCOME_LIMITS[code]
        if required.intersection(limits):
            if filing_mode is None:
                raise ValueError(f"{code}: falta filing_mode para {scope}")
            result = backend.run(module, scope, CCAA, **bases, filing_mode=filing_mode)
            shared.update({name: getattr(result, name) for name in limits})
    if code == "CV" and "donations_base_limit" in required:
        result = backend.run(
            "Valencia_cultural_patronage_donations", "ValenciaDonationsBaseLimit", CCAA, **bases,
        )
        shared["donations_base_limit"] = result.donations_base_limit
    if code != "MD":
        return shared

    limits = (
        "articles_6_7_8_income_limit_met", "article_4_income_limit_met",
        "family_unit_income_limit_met", "articles_10_to_13_bis_income_limit_met", "donations_base_limit",
    )
    if madrid_income is None:
        if required.intersection(limits):
            raise ValueError("faltan los hechos de madrid_income para MadridDeductionsIncomeLimits")
        return {}
    result = backend.run(
        "Madrid_deduction_limits", "MadridDeductionsIncomeLimits", CCAA, **bases, **madrid_income,
    )
    return {**madrid_income, **{name: getattr(result, name) for name in limits}}


def _validate_deductions(code: str, deductions: DeductionFacts) -> None:
    if code not in DEDUCTIONS:
        raise ValueError(f"deducciones autonómicas no conectadas para {code}")
    if not isinstance(deductions, Mapping):
        raise ValueError("regional_deductions debe ser un mapa de deducciones y hechos")
    unknown = deductions.keys() - DEDUCTIONS[code].keys()
    if unknown:
        raise ValueError(f"deducciones no conectadas para {code}: {', '.join(sorted(map(str, unknown)))}")
    # Los hechos agregados de los apartados 9 y 10 no identifican las inversiones.
    # Sin esa identificación no se puede descartar que se deduzca dos veces la misma.
    if code == "GA" and {"new_company_investment_deduction", "new_company_financing_deduction"} <= deductions.keys():
        raise ValueError("GA: elige una sola deducción por inversión o financiación de la nueva empresa")


_CANARIAS_HOUSING = (
    "built_heritage_restoration_deduction", "primary_residence_investment_deduction",
    "energy_rehabilitation_deduction", "disability_home_adaptation_deduction",
)
_RIOJA_PATRONAGE = "LaRioja_patronage_and_heritage_deductions"
_PER_CHILD = {
    "BalearicIslandsBirthDeduction", "BalearicIslandsAdoptionDeduction",
    "GaliciaBirthOrAdoptionDeduction", "MurciaBirthOrAdoptionDeduction", "ValenciaBirthOrAdoptionDeduction",
}


def _settlement_deductions(
    backend: Any, code: str, amounts: list[tuple[str, Any]], common: Facts,
) -> dict[str, Any]:
    """Entrega cada importe una sola vez al cierre que aplica los límites conjuntos."""
    if code == "MD":
        return {"total_regional_deductions": backend.money(sum(_cents(v) for _, v in amounts))}
    if code == "CN":
        # El cierre recibe los arts. 6, 14, 14 bis y 14 ter en ese orden (art. 14 quater).
        by_name = dict(amounts)
        return {
            "housing_deductions": backend.array([by_name.get(k, backend.money(0)) for k in _CANARIAS_HOUSING]),
            "other_regional_deductions": backend.array([v for k, v in amounts if k not in _CANARIAS_HOUSING]),
        }
    if code == "LR":
        patronage = {k: v for k, v in amounts if DEDUCTIONS[code][k][0] == _RIOJA_PATRONAGE}
        if patronage:
            other = backend.array([v for k, v in amounts if k not in patronage])
            conservation = patronage.pop("heritage_conservation_deduction", backend.money(0))
            limited = backend.run(
                _RIOJA_PATRONAGE, "LaRiojaPatronageDeductionsLimit", CCAA,
                regional_gross_tax=common["regional_gross_tax"],
                article_68_2_to_68_5_deductions=common["article_68_2_to_68_5_deductions"],
                other_regional_deductions=other,
                section_14_deductions=backend.array(list(patronage.values())),
                section_15_deduction=conservation,
            )
            return {
                "regional_deductions": other,
                "patronage_and_heritage_deductions_total": limited.patronage_and_heritage_deductions_total,
            }
    return {"regional_deductions": backend.array([v for _, v in amounts])}


def _rioja_donations(backend: Any, deductions: DeductionFacts) -> Any:
    """Las dos salidas del art. 32.14 comparten tope y proceden de una sola ejecución."""
    inputs = {}
    for key, field in (
        ("promotion_donations_deduction", "promotion_donations"),
        ("heritage_patronage_donations_deduction", "heritage_donations"),
    ):
        if key not in deductions:
            inputs[field] = backend.money(0)
            continue
        item = deductions[key]
        if not isinstance(item, Mapping) or set(item) != {field}:
            raise ValueError(f"{key}: se requiere únicamente {field}")
        inputs[field] = item[field]
    return backend.run(_RIOJA_PATRONAGE, "LaRiojaPatronageDonationsDeduction", CCAA, **inputs)


def _evaluate_deductions(
    backend: Any, code: str, deductions: DeductionFacts,
    common: Facts, madrid_income: Facts | None, filing_mode: Any | None,
) -> tuple[dict[str, Any], tuple[Evidence, ...]]:
    names = {output: _input_names(backend, *DEDUCTIONS[code][output]) for output in deductions}
    shared = _deduction_inputs(backend, code, set().union(*names.values()), common, madrid_income, filing_mode)
    amounts = []
    evidence = []
    rioja_donations = None
    for output, facts in deductions.items():
        module, scope = DEDUCTIONS[code][output]
        inputs = {name: shared[name] for name in names[output] & shared.keys()}
        # Solo se repiten los scopes que reciben el ordinal de un único hijo.
        cases = facts if scope in _PER_CHILD and isinstance(facts, list) else [facts]
        if not cases:
            raise ValueError(f"{scope}: falta al menos un hijo")
        for case in cases:
            if not isinstance(case, Mapping):
                raise ValueError(f"{scope}: se esperaba un mapa de hechos")
            if case.keys() & inputs.keys():
                raise ValueError(f"{scope}: no se pueden sustituir las entradas calculadas o compartidas")
            if scope == "LaRiojaPatronageDonationsDeduction":
                if rioja_donations is None:
                    rioja_donations = _rioja_donations(backend, deductions)
                result = rioja_donations
            else:
                result = backend.run(module, scope, CCAA, **inputs, **case)
            amounts.append((output, getattr(result, output)))
            evidence.append(backend.reading(module, scope, result, output).evidence("Deducción autonómica"))

    return _settlement_deductions(backend, code, amounts, common), tuple(evidence)


def evaluate(
    code: str,
    *,
    general_taxable_base: Any,
    savings_taxable_base: Any,
    state_personal_and_family_allowance: Any,
    regional_personal_and_family_allowance: Any | None = None,
    food_annuities_to_children: Any | None = None,
    children_entitled_to_descendants_allowance: Any | None = None,
    article_68_2_to_68_5_deductions: Any | None = None,
    regional_deductions: DeductionFacts | None = None,
    madrid_income: Facts | None = None,
    filing_mode: Any | None = None,
    backend: Any = vc,
) -> tuple[Route, Any]:
    """Evalúa el cierre de 2026. Sin deducciones conserva el resultado Catala original.

    En regional_deductions cada clave de DEDUCTIONS selecciona un mapa de entradas
    Catala del backend. Para nacimientos y adopciones en IB, GA, MC y CV se admite
    una lista de mapas, uno por hijo.
    Si se requiere el art. 18, Madrid recibe en madrid_income sus hechos (general_tax_base,
    savings_tax_base, family_unit_tax_bases_sum, family_unit_members y filing_mode).
    En CV y LR los límites de renta requieren filing_mode en evaluate. Las bases
    liquidables, mínimos y cuota íntegra proceden de la cadena. Los hechos externos
    (p. ej. donations_base_limit remanente en Cantabria) y la selección de deducciones
    compatibles corresponden al llamador. Para los donativos del art. 32.14 de LR,
    cada clave recibe solo su base (promotion_donations o heritage_donations).
    Los importes de evidencia preceden a los topes conjuntos del cierre.
    El resultado con hechos incluye deduction_evidence en orden de invocación.
    """
    key = _residence(code)
    try:
        route = ROUTES[key]
    except KeyError as exc:
        raise ValueError(f"territorio fuera_de_alcance: {code!r}") from exc
    if regional_deductions:
        _validate_deductions(key, regional_deductions)

    zero = backend.money(0)
    regional_min = regional_personal_and_family_allowance or state_personal_and_family_allowance
    common = {
        "general_taxable_base": general_taxable_base,
        "savings_taxable_base": savings_taxable_base,
        "state_personal_and_family_allowance": state_personal_and_family_allowance,
        "regional_personal_and_family_allowance": regional_min,
        "food_annuities_to_children": food_annuities_to_children or zero,
        "children_entitled_to_descendants_allowance": children_entitled_to_descendants_allowance or backend.boolean(False),
        "article_68_2_to_68_5_deductions": article_68_2_to_68_5_deductions or zero,
        "regional_deductions": backend.array([]),
        "other_regional_deductions": backend.array([]),
        "housing_deductions": backend.array([]),
        "total_regional_deductions": zero,
    }
    if route.kind == "madrid":
        gross = backend.run(
            "Madrid_regional_gross_tax", "MadridGrossTax", CCAA,
            **_scope_inputs(backend, "Madrid_regional_gross_tax", "MadridGrossTax", {
                **common,
                "regional_taxpayer_personal_allowance": regional_min,
                "regional_descendants_allowance": zero,
                "regional_ascendants_allowance": zero,
                "regional_disability_allowance": zero,
            }),
        )
        common.update({
            "general_base_regional_gross_tax": gross.regional_general_gross_tax,
            "savings_base_regional_gross_tax": gross.regional_savings_gross_tax,
        })
    elif route.kind == "valencia":
        allocation = backend.run(
            "Valencia_scale", "ValenciaMinimumAllocation", CCAA,
            general_taxable_base=general_taxable_base,
            savings_taxable_base=savings_taxable_base,
            regional_personal_and_family_allowance=regional_min,
        )
        general = backend.run(
            "Valencia_scale", "ValenciaGeneralScale", CCAA,
            general_taxable_base=general_taxable_base,
            regional_personal_and_family_allowance=regional_min,
            regional_minimum_in_general_base=allocation.regional_minimum_in_general_base,
            food_annuities_to_children=common["food_annuities_to_children"],
            children_entitled_to_descendants_allowance=common["children_entitled_to_descendants_allowance"],
        )
        savings = backend.run(
            "Valencia_scale", "ValenciaSavingsScale", CCAA,
            savings_taxable_base=savings_taxable_base,
            regional_minimum_in_savings_base=allocation.regional_minimum_in_savings_base,
        )
        common.update({
            "general_base_regional_gross_tax": general.regional_general_gross_tax,
            "savings_base_regional_gross_tax": savings.regional_savings_gross_tax,
            # Sin hechos de la letra t) no se activa la deducción por dos descendientes.
            "family_unit_tax_bases_sum": zero,
            "two_or_more_allowance_generating_descendants": backend.boolean(False),
            "additional_provision_48_deduction_imputed_to_regional_quota": zero,
        })
    elif route.kind == "la_rioja":
        allocation = backend.run(
            "LaRioja_scale", "LaRiojaMinimumAllocation", CCAA,
            general_taxable_base=general_taxable_base,
            savings_taxable_base=savings_taxable_base,
            regional_personal_and_family_allowance=regional_min,
        )
        general = backend.run(
            "LaRioja_scale", "LaRiojaGeneralScale", CCAA,
            general_taxable_base=general_taxable_base,
            regional_personal_and_family_allowance=regional_min,
            regional_minimum_in_general_base=allocation.regional_minimum_in_general_base,
            food_annuities_to_children=common["food_annuities_to_children"],
            children_entitled_to_descendants_allowance=common["children_entitled_to_descendants_allowance"],
        )
        savings = backend.run(
            "LaRioja_scale", "LaRiojaSavingsScale", CCAA,
            savings_taxable_base=savings_taxable_base,
            regional_minimum_in_savings_base=allocation.regional_minimum_in_savings_base,
        )
        gross = backend.run(
            "LaRioja_scale", "LaRiojaGrossTax", CCAA,
            general_base_regional_gross_tax=general.regional_general_gross_tax,
            savings_base_regional_gross_tax=savings.regional_savings_gross_tax,
        )
        common.update({
            "general_base_regional_gross_tax": gross.regional_general_gross_tax,
            "savings_base_regional_gross_tax": gross.regional_savings_gross_tax,
            "regional_gross_tax": gross.regional_gross_tax,
            "patronage_and_heritage_deductions_total": zero,
        })
    elif route.kind == "external_gross":
        scale_module = "Aragon_scale" if key == "AR" else "Extremadura_scale"
        scale_scope = "AragonGrossTax" if key == "AR" else "ExtremaduraGrossTax"
        scale_inputs = {
            **common,
            "personal_and_family_allowance": state_personal_and_family_allowance,
            "regional_general_gross_tax": zero,
            "regional_savings_gross_tax": zero,
        }
        gross = backend.run(scale_module, scale_scope, CCAA, **_scope_inputs(backend, scale_module, scale_scope, scale_inputs))
        common.update({
            "general_base_regional_gross_tax": gross.regional_general_gross_tax,
            "savings_base_regional_gross_tax": gross.regional_savings_gross_tax,
            "regional_gross_tax": gross.regional_gross_tax,
            "regional_general_gross_tax": gross.regional_general_gross_tax,
            "regional_savings_gross_tax": gross.regional_savings_gross_tax,
        })

    evidence = ()
    if regional_deductions:
        inputs, evidence = _evaluate_deductions(backend, key, regional_deductions, common, madrid_income, filing_mode)
        common.update(inputs)
    result = backend.run(route.module, route.scope, CCAA, **_scope_inputs(backend, route.module, route.scope, common))
    if key == "EX":
        result = SimpleNamespace(
            regional_general_gross_tax=_cents(gross.regional_general_gross_tax),
            regional_savings_gross_tax=_cents(gross.regional_savings_gross_tax),
            regional_net_tax_liability=_cents(result.regional_net_tax_liability),
            gross_module=scale_module,
            gross_scope=scale_scope,
        )
    return route, SettlementWithDeductions(result, evidence) if evidence else result


def result_run(route: Route, result: Any, output: str) -> vc.ScopeRun:
    return vc.reading(route.module, route.scope, result, output)
