> Using Joint_filing_2025
> Using Fiscal_types

# Tests de frontera — `Joint_filing_2025` (W1-12, arts. 82, 83 y 84 LIRPF)

Cubre la determinación de la modalidad de unidad familiar del art. 82.1 (incluidos los requisitos de los hijos de las reglas 1.ª y 2.ª), los requisitos de la opción de los arts. 82.2 y 83, el régimen de declaración del art. 83.2 y las dos reducciones de base imponible del art. 84.2.3.º y 4.º con sus fronteras: `$0`, `$2,150.00` y `$3,400.00`, cada umbral en `0`, `u - 0.01`, `u` y `u + 0.01`.

Los datos de la unidad familiar se describen a 31 de diciembre del ejercicio (art. 82.3 LIRPF). El apartado 8 añade la base imponible general negativa del art. 48.a: la reducción del art. 84.2.3.º y 4.º solo alcanza a la parte positiva de la base, la base negativa pasa intacta (art. 50.3) y el remanente nunca supera la reducción ni es negativo.

## 1. Modalidad de unidad familiar (art. 82.1)

```catala
#[test]
declaration scope Test_Spouses_Modality_Without_Children_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Legally_Separated_Spouses_Do_Not_Form_Spouses_Modality_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Parent_And_Children_Modality_After_Legal_Separation_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Parent_And_Children_Modality_Without_Marital_Bond_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Childless_Taxpayer_Is_Not_In_A_Family_Unit_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Minor_Child_Living_Independently_Is_Excluded_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Minor_Child_Not_Cohabiting_Is_Excluded_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Adult_Child_Without_Judicial_Incapacity_Is_Excluded_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Adult_Child_Under_Prorogued_Authority_Is_Included_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Spouses_Modality_With_Mixed_Children_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025
```

```catala
scope Test_Spouses_Modality_Without_Children_2025:
  # Regla 1.ª: los cónyuges no separados legalmente forman unidad familiar
  # aunque no haya hijos («y, si los hubiera»).
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion (number of unit.children_meeting_rule_1_requirements) = 0
  assertion unit.family_unit_modality = SpousesModality

scope Test_Legally_Separated_Spouses_Do_Not_Form_Spouses_Modality_2025:
  # Separados legalmente y sin hijos: no encajan en la regla 1.ª (exige
  # «cónyuges no separados legalmente») ni en la regla 2.ª (exige hijos).
  definition unit.marital_bond equals true
  definition unit.legally_separated equals true
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = NotInFamilyUnit

scope Test_Parent_And_Children_Modality_After_Legal_Separation_2025:
  definition unit.marital_bond equals true
  definition unit.legally_separated equals true
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: true
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: true
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = ParentAndChildrenModality

scope Test_Parent_And_Children_Modality_Without_Marital_Bond_2025:
  # Regla 2.ª: «o cuando no existiera vínculo matrimonial».
  definition unit.marital_bond equals false
  definition unit.legally_separated equals false
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: true
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: true
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = ParentAndChildrenModality

scope Test_Childless_Taxpayer_Is_Not_In_A_Family_Unit_2025:
  definition unit.marital_bond equals false
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = NotInFamilyUnit
  assertion unit.may_file_jointly = false
  assertion unit.filing_mode = Individual

scope Test_Minor_Child_Living_Independently_Is_Excluded_2025:
  # Regla 1.ª a): «con excepción de los que, con el consentimiento de los
  # padres, vivan independientes de éstos».
  definition unit.marital_bond equals false
  definition unit.legally_separated equals false
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: true
        -- lives_independently_with_parental_consent: true
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: true
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion (number of unit.children_meeting_rule_1_requirements) = 0
  assertion unit.family_unit_modality = NotInFamilyUnit

scope Test_Minor_Child_Not_Cohabiting_Is_Excluded_2025:
  # Regla 2.ª: «todos los hijos que convivan con uno u otro».
  definition unit.marital_bond equals false
  definition unit.legally_separated equals false
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: true
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: false
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = NotInFamilyUnit

scope Test_Adult_Child_Without_Judicial_Incapacity_Is_Excluded_2025:
  # Regla 1.ª b) exige «incapacitados judicialmente» y «patria potestad
  # prorrogada o rehabilitada»; un hijo mayor de edad no afectado no integra la
  # unidad familiar.
  definition unit.marital_bond equals false
  definition unit.legally_separated equals false
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: false
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: true
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = NotInFamilyUnit

scope Test_Adult_Child_Under_Prorogued_Authority_Is_Included_2025:
  definition unit.marital_bond equals false
  definition unit.legally_separated equals false
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: false
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: true
        -- subject_to_prorogued_or_rehabilitated_parental_authority: true
        -- cohabits_with_taxpayer: true
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = ParentAndChildrenModality

scope Test_Spouses_Modality_With_Mixed_Children_2025:
  # Tres hijos: uno menor que convive, uno menor que vive independiente con
  # consentimiento de los padres (excluido por la regla 1.ª a) y uno mayor de
  # edad incapacitado judicialmente sujeto a patria potestad prorrogada
  # (incluido por la regla 1.ª b)). Integran la unidad familiar dos de los tres.
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: true
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: true
      };
      Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: true
        -- lives_independently_with_parental_consent: true
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: false
      };
      Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: false
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: true
        -- subject_to_prorogued_or_rehabilitated_parental_authority: true
        -- cohabits_with_taxpayer: true
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion (number of unit.children_meeting_rule_1_requirements) = 2
  assertion unit.family_unit_modality = SpousesModality
```

## 2. Requisitos de la opción (arts. 82.2 y 83.1 y 83.2)

```catala
#[test]
declaration scope Test_Not_All_Members_Are_Taxpayers_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Membership_Of_Another_Family_Unit_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Member_Filing_Individually_Forces_Individual_Regime_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025
```

```catala
scope Test_Not_All_Members_Are_Taxpayers_2025:
  # Art. 83.1: «siempre que todos sus miembros sean contribuyentes por este
  # impuesto». La modalidad subsiste, pero no se puede optar por la conjunta.
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals false
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.family_unit_modality = SpousesModality
  assertion unit.may_file_jointly = false
  assertion unit.filing_mode = Individual

scope Test_Membership_Of_Another_Family_Unit_2025:
  # Art. 82.2: «nadie podrá formar parte de dos unidades familiares al mismo
  # tiempo».
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals true
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.may_file_jointly = false
  assertion unit.filing_mode = Individual

scope Test_Member_Filing_Individually_Forces_Individual_Regime_2025:
  # Art. 83.2: «si uno de ellos presenta declaración individual, los restantes
  # deberán utilizar el mismo régimen».
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals true
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.may_file_jointly = false
  assertion unit.filing_mode = Individual
```

## 3. Régimen de declaración (art. 83)

```catala
#[test]
declaration scope Test_Filing_Mode_Individual_Without_Option_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Filing_Mode_Joint_With_Option_And_Declaration_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Filing_Mode_Individual_When_No_Declaration_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025

#[test]
declaration scope Test_Filing_Mode_Joint_When_Option_Manifested_Within_Ten_Days_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025
```

```catala
scope Test_Filing_Mode_Individual_Without_Option_2025:
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals false
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.may_file_jointly = true
  assertion unit.filing_mode = Individual

scope Test_Filing_Mode_Joint_With_Option_And_Declaration_2025:
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.may_file_jointly = true
  assertion unit.filing_mode = Joint

scope Test_Filing_Mode_Individual_When_No_Declaration_2025:
  # Art. 83.2, párrafo tercero: «en caso de falta de declaración, los
  # contribuyentes tributarán individualmente».
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals true
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  assertion unit.may_file_jointly = true
  assertion unit.filing_mode = Individual

scope Test_Filing_Mode_Joint_When_Option_Manifested_Within_Ten_Days_2025:
  # Art. 83.2, párrafo tercero: «salvo que manifiesten expresamente su opción en
  # el plazo de 10 días a partir del requerimiento».
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals false
  assertion unit.may_file_jointly = true
  assertion unit.filing_mode = Joint
```

## 4. Reducción de la primera modalidad: umbral `$3,400.00` (art. 84.2.3.º)

```catala
#[test]
declaration scope Test_Spouses_Reduction_General_Base_Below_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Spouses_Reduction_General_Base_At_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Spouses_Reduction_General_Base_Above_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Spouses_Reduction_From_Zero_General_Base_Spills_To_Savings_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Spouses_Reduction_Savings_Base_Below_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Spouses_Reduction_Savings_Base_At_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Spouses_Reduction_Savings_Base_Above_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Spouses_Reduction_With_Zero_Bases_Never_Negative_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025
```

```catala
scope Test_Spouses_Reduction_General_Base_Below_Threshold_2025:
  # u - 0.01: la reducción consume toda la base general y el remanente de 0,01 €
  # pasa a la base del ahorro.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $3,399.99
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $3,400.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $999.99

scope Test_Spouses_Reduction_General_Base_At_Threshold_2025:
  # u: la base general queda exactamente en cero y la del ahorro no se toca.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $3,400.00
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $3,400.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00

scope Test_Spouses_Reduction_General_Base_Above_Threshold_2025:
  # u + 0.01: sobran 0,01 € en la base general y no hay remanente.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $3,400.01
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $3,400.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0.01
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00

scope Test_Spouses_Reduction_From_Zero_General_Base_Spills_To_Savings_2025:
  # Base general 0 (umbral $0): no se minora y los 3.400 € íntegros van a la
  # base del ahorro.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $5,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $3,400.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,600.00

scope Test_Spouses_Reduction_Savings_Base_Below_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $3,399.99
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0

scope Test_Spouses_Reduction_Savings_Base_At_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $3,400.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0

scope Test_Spouses_Reduction_Savings_Base_Above_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $3,400.01
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0.01

scope Test_Spouses_Reduction_With_Zero_Bases_Never_Negative_2025:
  # «sin que pueda resultar negativa como consecuencia de tal minoración»: con
  # base general y del ahorro nulas la reducción no puede aplicarse.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $0
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $3,400.00
  assertion reduction.reduction_applied_to_general_base = $0
  assertion reduction.reduction_applied_to_savings_base = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0
```

## 5. Reducción de la segunda modalidad: umbral `$2,150.00` (art. 84.2.4.º)

```catala
#[test]
declaration scope Test_Parent_And_Children_Reduction_General_Base_Below_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Parent_And_Children_Reduction_General_Base_At_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Parent_And_Children_Reduction_General_Base_Above_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Parent_And_Children_Reduction_Savings_Base_Below_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Parent_And_Children_Reduction_Savings_Base_At_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Parent_And_Children_Reduction_Savings_Base_Above_Threshold_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Parent_And_Children_Reduction_Excluded_By_Cohabitation_With_Childs_Parent_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025
```

```catala
scope Test_Parent_And_Children_Reduction_General_Base_Below_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $2,149.99
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $2,150.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $999.99

scope Test_Parent_And_Children_Reduction_General_Base_At_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $2,150.00
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $2,150.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00

scope Test_Parent_And_Children_Reduction_General_Base_Above_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $2,150.01
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $2,150.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0.01
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00

scope Test_Parent_And_Children_Reduction_Savings_Base_Below_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $2,149.99
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0

scope Test_Parent_And_Children_Reduction_Savings_Base_At_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $2,150.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0

scope Test_Parent_And_Children_Reduction_Savings_Base_Above_Threshold_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $0
  definition reduction.savings_tax_base equals $2,150.01
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0.01

scope Test_Parent_And_Children_Reduction_Excluded_By_Cohabitation_With_Childs_Parent_2025:
  # Art. 84.2.4.º, párrafo final: «no se aplicará esta reducción cuando el
  # contribuyente conviva con el padre o la madre de alguno de los hijos».
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $10,000.00
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals true
  assertion reduction.joint_filing_reduction = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = $10,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00
```

## 6. Sin reducción: tributación individual y fuera de la unidad familiar

```catala
#[test]
declaration scope Test_No_Reduction_In_Individual_Filing_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_No_Reduction_Outside_A_Family_Unit_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_No_Reduction_For_COhabitation_Exclusion_In_Individual_Filing_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025
```

```catala
scope Test_No_Reduction_In_Individual_Filing_2025:
  # Art. 84: las reducciones son normas «aplicables en la tributación conjunta».
  definition reduction.filing_mode equals Individual
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $10,000.00
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = $10,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00

scope Test_No_Reduction_Outside_A_Family_Unit_2025:
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals NotInFamilyUnit
  definition reduction.general_tax_base equals $10,000.00
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = $10,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00

scope Test_No_Reduction_For_COhabitation_Exclusion_In_Individual_Filing_2025:
  # La exclusión del art. 84.2.4.º y la falta de tributación conjunta concurren
  # sin conflicto: las dos reglas dan cero.
  definition reduction.filing_mode equals Individual
  definition reduction.family_unit_modality equals ParentAndChildrenModality
  definition reduction.general_tax_base equals $10,000.00
  definition reduction.savings_tax_base equals $1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals true
  assertion reduction.joint_filing_reduction = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = $10,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,000.00
```

## 7. Encadenado unidad familiar -> reducción (arts. 82, 83 y 84)

```catala
#[test]
declaration scope Test_Chained_Spouses_Joint_Filing_Reduction_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Chained_Separated_Parent_Joint_Filing_Reduction_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Chained_Individual_Filing_Has_No_Reduction_2025:
  output unit scope Joint_filing_2025.FamilyUnitEligibility2025
  output reduction scope Joint_filing_2025.JointFilingReduction2025
```

```catala
scope Test_Chained_Spouses_Joint_Filing_Reduction_2025:
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  definition reduction.filing_mode equals unit.filing_mode
  definition reduction.family_unit_modality equals unit.family_unit_modality
  definition reduction.general_tax_base equals $20,000.00
  definition reduction.savings_tax_base equals $3,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion unit.family_unit_modality = SpousesModality
  assertion unit.filing_mode = Joint
  assertion reduction.joint_filing_reduction = $3,400.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $16,600.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $3,000.00

scope Test_Chained_Separated_Parent_Joint_Filing_Reduction_2025:
  definition unit.marital_bond equals true
  definition unit.legally_separated equals true
  definition unit.children equals
    [ Joint_filing_2025.FamilyUnitChild2025 {
        -- is_minor: true
        -- lives_independently_with_parental_consent: false
        -- judicially_incapacitated: false
        -- subject_to_prorogued_or_rehabilitated_parental_authority: false
        -- cohabits_with_taxpayer: true
      } ]
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals true
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  definition reduction.filing_mode equals unit.filing_mode
  definition reduction.family_unit_modality equals unit.family_unit_modality
  definition reduction.general_tax_base equals $10,000.00
  definition reduction.savings_tax_base equals $2,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion unit.family_unit_modality = ParentAndChildrenModality
  assertion unit.filing_mode = Joint
  assertion reduction.joint_filing_reduction = $2,150.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = $7,850.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $2,000.00

scope Test_Chained_Individual_Filing_Has_No_Reduction_2025:
  definition unit.marital_bond equals true
  definition unit.legally_separated equals false
  definition unit.children equals []
  definition unit.belongs_to_another_family_unit equals false
  definition unit.all_members_are_taxpayers equals true
  definition unit.joint_filing_option_expressed equals false
  definition unit.some_member_files_individually equals false
  definition unit.no_declaration_filed equals false
  definition unit.option_not_manifested_within_10_days_of_requirement equals true
  definition reduction.filing_mode equals unit.filing_mode
  definition reduction.family_unit_modality equals unit.family_unit_modality
  definition reduction.general_tax_base equals $20,000.00
  definition reduction.savings_tax_base equals $3,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion unit.family_unit_modality = SpousesModality
  assertion unit.filing_mode = Individual
  assertion reduction.joint_filing_reduction = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = $20,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $3,000.00
```

## 8. Base imponible general negativa (arts. 48.a y 50.3)

El art. 48.a integra en la base imponible general «sin limitación alguna» el saldo de los rendimientos y las imputaciones de renta, de modo que la base puede ser negativa. La cláusula del art. 84.2.3.º y 4.º —«sin que pueda resultar negativa como consecuencia de tal minoración»— acota el efecto de la reducción, no el signo de la base: la reducción se limita a la parte positiva, la base negativa pasa intacta para que el art. 50.3 la compense en los cuatro años siguientes y el remanente nunca supera la reducción ni es negativo.

```catala
#[test]
declaration scope Test_Negative_General_Base_With_Zero_Reduction_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Negative_General_Base_Minus_One_Cent_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Negative_General_Base_Keeps_Passed_Through_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Negative_General_Base_Remainder_Does_Not_Exceed_Reduction_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_Negative_Savings_Base_Does_Not_Generate_Remainder_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025

#[test]
declaration scope Test_First_Cent_General_Base_Remainder_Is_Reduction_Minus_One_Cent_2025:
  output reduction scope Joint_filing_2025.JointFilingReduction2025
```

```catala
scope Test_Negative_General_Base_With_Zero_Reduction_2025:
  # Base general de −5.000 € (art. 48.a) y reducción de $0 (tributación
  # individual): ni la base ni el remanente se mueven.
  definition reduction.filing_mode equals Individual
  definition reduction.family_unit_modality equals NotInFamilyUnit
  definition reduction.general_tax_base equals -$5,000.00
  definition reduction.savings_tax_base equals $0
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $0
  assertion reduction.reduction_applied_to_general_base = $0
  assertion reduction.reduction_applied_to_savings_base = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = -$5,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $0

scope Test_Negative_General_Base_Minus_One_Cent_2025:
  # Frontera inferior de la parte positiva de la base: un céntimo negativo no
  # admite minoración alguna, así que la reducción no se aplica.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals -$0.01
  definition reduction.savings_tax_base equals $0
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.reduction_applied_to_general_base = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = -$0.01

scope Test_Negative_General_Base_Keeps_Passed_Through_2025:
  # Base general de −5.000 € con la reducción de 3.400 € de la primera
  # modalidad: la base general no se toca (art. 50.3 la conserva para los cuatro
  # años siguientes) y el remanente íntegro de 3.400 € minora la base del ahorro
  # (art. 84.2.3.º, párrafo segundo).
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals -$5,000.00
  definition reduction.savings_tax_base equals $5,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.joint_filing_reduction = $3,400.00
  assertion reduction.reduction_applied_to_general_base = $0
  assertion reduction.reduction_applied_to_savings_base = $3,400.00
  assertion reduction.general_tax_base_after_joint_filing_reduction = -$5,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,600.00

scope Test_Negative_General_Base_Remainder_Does_Not_Exceed_Reduction_2025:
  # Con la base general negativa y una base del ahorro mayor que la reducción, el
  # remanente es exactamente la reducción: el cálculo anterior restaba
  # 3.400 − (−5.000) = 8.400 € a la base del ahorro y la anulaba.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals -$5,000.00
  definition reduction.savings_tax_base equals $20,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.reduction_applied_to_savings_base = $3,400.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $16,600.00

scope Test_Negative_Savings_Base_Does_Not_Generate_Remainder_2025:
  # La base del ahorro negativa no está prevista por el art. 49.1, pero si llega
  # no admite minoración: la reducción se aplica con $0 y la base pasa intacta.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals -$5,000.00
  definition reduction.savings_tax_base equals -$1,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.reduction_applied_to_general_base = $0
  assertion reduction.reduction_applied_to_savings_base = $0
  assertion reduction.general_tax_base_after_joint_filing_reduction = -$5,000.00
  assertion reduction.savings_tax_base_after_joint_filing_reduction = -$1,000.00

scope Test_First_Cent_General_Base_Remainder_Is_Reduction_Minus_One_Cent_2025:
  # Base general positiva de 0,01 €: la reducción consume el céntimo y el
  # remanente es 3.400 − 0,01 = 3.399,99 €, sin superar la reducción.
  definition reduction.filing_mode equals Joint
  definition reduction.family_unit_modality equals SpousesModality
  definition reduction.general_tax_base equals $0.01
  definition reduction.savings_tax_base equals $5,000.00
  definition reduction.lives_with_parent_of_a_member_child equals false
  assertion reduction.reduction_applied_to_general_base = $0.01
  assertion reduction.reduction_applied_to_savings_base = $3,399.99
  assertion reduction.general_tax_base_after_joint_filing_reduction = $0
  assertion reduction.savings_tax_base_after_joint_filing_reduction = $1,600.01
```
