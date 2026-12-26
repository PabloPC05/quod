> Module Navarre_family_unit

# W2-NA-43 — Unidad familiar y opción por la tributación conjunta

Texto literal copiado sin modificar de `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

###### Artículo 70. Opción por la tributación conjunta.

Las personas físicas integradas en una unidad familiar podrán optar, en cualquier período impositivo, por tributar conjuntamente en el impuesto, con arreglo a las normas generales y a las disposiciones del presente Título.

###### Artículo 71. Concepto de unidad familiar.

1\. A efectos de este impuesto son unidades familiares:

a) La integrada por los cónyuges no separados legalmente y, si los hubiere, los hijos menores de edad, con excepción de los que, con el consentimiento de los padres, vivan independientes de estos, y los hijos mayores de edad sujetos a curatela representativa.

b) La integrada por una pareja estable, según su legislación específica y, si los hubiere, los hijos menores de edad, con excepción de los que, con el consentimiento de los padres, vivan independientes de estos, y los hijos mayores de edad sujetos a curatela representativa.

c) En los casos de separación legal, o cuando no existiera vínculo matrimonial ni pareja estable, la formada por el padre o la madre y todos los hijos que convivan con uno u otro y que reúnan los requisitos a que se refieren los apartados anteriores.

A efectos de lo previsto en las letras a), b) y c) se asimilarán a los hijos las personas vinculadas al sujeto pasivo por razón de tutela o acogimiento en los términos establecidos en la legislación civil aplicable. También se asimilarán a los hijos aquellas personas cuya guarda y custodia esté atribuida al sujeto pasivo por resolución judicial, en situaciones diferentes a las anteriores.

2\. Nadie podrá formar parte de dos unidades familiares al mismo tiempo.

3\. La determinación de los miembros de la unidad familiar se realizará atendiendo a la situación existente a 31 de diciembre de cada año, salvo en el caso de fallecimiento durante el año de algún miembro de la unidad familiar, en cuyo caso los restantes miembros de la misma podrán optar por la tributación conjunta, incluyendo las rentas del fallecido.

Tal opción no procederá en el supuesto de fallecimiento de uno de los cónyuges, cuando con anterioridad a la finalización del año el cónyuge supérstite contraiga matrimonio.






###### Artículo 72. Ejercicio de la opción.

1\. La opción por la tributación conjunta debe abarcar a la totalidad de los miembros de la unidad familiar. Si uno de ellos presenta declaración individual los restantes deberán tributar también individualmente.

2\. La opción ejercitada inicialmente para un período impositivo no podrá ser modificada una vez finalizado el plazo reglamentario de declaración, pero no vinculará para períodos sucesivos.

3\. En caso de falta de declaración, los sujetos pasivos tributarán individualmente, salvo que manifiesten expresamente lo contrario en el plazo de diez días a partir del requerimiento de la Administración.

```catala-metadata
declaration enumeration NavarreMaritalStatus:
  # Art. 71.1: cónyuges no separados legalmente, pareja estable, y separación legal o
  # ausencia de vínculo matrimonial y de pareja estable.
  -- MarriedNotLegallySeparated
  -- StablePartner
  -- LegallySeparatedOrSingle

declaration enumeration NavarreFamilyUnitType:
  # Art. 71.1.a), b) y c): las tres modalidades de unidad familiar.
  -- SpousesAndChildren
  -- StablePartnerAndChildren
  -- SingleParentAndChildren

declaration scope NavarreFamilyUnit:
  # Art. 71.1: las tres modalidades de unidad familiar; la pareja estable se rige por su
  # legislación específica y la disposición adicional segunda está derogada.
  input marital_status content NavarreMaritalStatus
  input children_minor_or_with_curatorship_count content integer
  input children_living_independently_with_consent_count content integer
  input guardianship_or_foster_care_count content integer
  input judicial_custody_count content integer
  # Art. 71.3: la unidad se determina el 31 de diciembre, salvo el supuesto del art. 77.
  input member_death_date content optional of date
  # Art. 71.3: el supérstite que contrae matrimonio antes de fin de año no puede optar por conjunta.
  input surviving_spouse_remarried_before_year_end content boolean
  # Art. 70 y 72: la opción por la conjunta alcanza a toda la unidad familiar.
  input joint_filing_elected content boolean
  input all_members_wish_joint_filing content boolean
  output family_unit_type content NavarreFamilyUnitType
  output family_unit_member_count content integer
  output joint_filing_applies content boolean
```

```catala
scope NavarreFamilyUnit:
  definition family_unit_type equals
    match marital_status with pattern
    -- MarriedNotLegallySeparated: NavarreFamilyUnitType.SpousesAndChildren
    -- StablePartner: NavarreFamilyUnitType.StablePartnerAndChildren
    -- LegallySeparatedOrSingle: NavarreFamilyUnitType.SingleParentAndChildren
  definition family_unit_member_count equals
    (if marital_status = LegallySeparatedOrSingle then 1 else 2) + children_minor_or_with_curatorship_count - (Integer.min of (children_minor_or_with_curatorship_count, Integer.max of (children_living_independently_with_consent_count, 0))) + guardianship_or_foster_care_count + judicial_custody_count - (if member_death_date != Absent then 1 else 0)
  label joint_filing_denied_by_remarriage
  definition joint_filing_applies equals false
  label joint_filing_permitted
  exception joint_filing_denied_by_remarriage
  definition joint_filing_applies
  under condition joint_filing_elected and (all_members_wish_joint_filing or member_death_date != Absent) and (member_death_date = Absent or marital_status != MarriedNotLegallySeparated or surviving_spouse_remarried_before_year_end = false)
  consequence equals true
```
