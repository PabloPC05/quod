> Using CastileAndLeon_heritage_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CL-12. Deducciones para la recuperación del patrimonio cultural y natural y por donaciones (art. 9.a, 9.b y 9.c y arts. 10.1 y 10.3.b de Castilla y León)

Los tres umbrales del ticket se prueban en sus puntos de frontera. Los dos del art. 10.1 se comparan
con una magnitud en `money` y llevan `u - 0,01`, `u` y `u + 0,01`; el 15 % es un tipo fijo que la ley
no compara con nada, así que se fija con importes que lo hacen discriminante y con el primer céntimo
de deducción posible:

| Umbral | Precepto | Dónde se prueba | Resultado esperado |
| :--- | :--- | :--- | :--- |
| `$18,900.00` | art. 10.1, límite individual | base imponible total (general más ahorro) menos el mínimo personal y familiar, declaración individual | 150,00 euros en 18.899,99 y en 18.900,00; `$0.00` en 18.900,01 |
| `$31,500.00` | art. 10.1, límite conjunto | idem, declaración conjunta | 150,00 euros en 31.499,99 y en 31.500,00; `$0.00` en 31.500,01 |
| `15 %` | art. 9, párrafo primero | cantidades destinadas o donadas | 150,00 euros sobre 1.000,00; `$185.18` sobre 1.234,56 (185,184 redondeado una sola vez); `$0.01` sobre 0,04, que es el primer céntimo de deducción; `$0.00` sobre 0,01 |

Las bases de cada deducción se prueban además en `$0` y en `$0.01`: el 15 % de un céntimo no llega
al céntimo de deducción.

La clase de entrada del ticket se cubre así:

- `negative_money`: una cantidad destinada o donada negativa es un dato fuera de dominio del llamador
  y la deducción se acota en `$0` (ADR 003 §4.1, regla de las deducciones en cuota); una base
  imponible general negativa —supuesto legal de los arts. 48.a y 50.3 LIRPF— se conserva con su signo
  y el límite del art. 10.1 se cumple igual; y un mínimo personal y familiar mayor que la base deja la
  diferencia en negativo, que también cumple el límite.

Los importes esperados están calculados a mano desde el art. 9 con una sola conversión a `money` por
deducción (ADR 003 §3.c.1 y §3.d.1): `15 % × cantidades` si se cumplen los requisitos de la letra y
la diferencia del art. 10.1 no supera el umbral de la modalidad, y `$0` en otro caso.

## 1. Artículo 9.a) y 9.b) — `CastileAndLeonHeritageInvestmentDeduction`

```catala
#[test]
declaration scope Test_W2CL12_Coder_01_Limite_Individual_Frontera_Inferior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_01_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual: 18.899,99 euros de base imponible total con mínimo
  # cero, con 1.000,00 euros destinados a las obras -> 150,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_02_Limite_Individual_En_El_Umbral:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_02_Limite_Individual_En_El_Umbral:
  # Frontera `u` del límite individual: «supere la cuantía de 18.900 euros» es `>` (ADR 003 §1.1),
  # así que los 18.900,00 euros exactos conservan el derecho -> 150,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_03_Limite_Individual_Frontera_Superior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_03_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01` del límite individual: 18.900,01 euros superan la cuantía y la deducción es
  # 0,00.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_04_Limite_Conjunto_Frontera_Inferior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_04_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 31.499,99 euros y declaración conjunta -> 150,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_05_Limite_Conjunto_En_El_Umbral:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_05_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite conjunto: los 31.500,00 euros exactos conservan el derecho -> 150,00
  # euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_06_Limite_Conjunto_Frontera_Superior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_06_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: 31.500,01 euros superan la cuantía -> 0,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_07_Base_Total_Es_General_Mas_Ahorro_Y_Se_Resta_El_Minimo:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_07_Base_Total_Es_General_Mas_Ahorro_Y_Se_Resta_El_Minimo:
  # Art. 10.2.h) y 10.2.i): 30.000,00 de base general más 1.500,00 de base del ahorro son 31.500,00
  # de base imponible total; menos 0,01 de mínimo personal y familiar quedan 31.499,99, que en
  # tributación conjunta no superan el umbral -> 150,00 euros. Sin sumar el ahorro la base sería
  # 30.000,00 y el caso no discriminaría; sin restar el mínimo el resultado sería el mismo, y por eso
  # la resta se fija en el test 08, que la lleva al otro lado del umbral.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $1,500.00
  definition result.state_personal_and_family_allowance equals $0.01
  definition result.filing_mode equals Joint
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_08_El_Minimo_Reduce_La_Base_Del_Limite:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_08_El_Minimo_Reduce_La_Base_Del_Limite:
  # Art. 10.1: la cuantía se compara con «la base imponible total, menos el mínimo personal y
  # familiar». 30.000,00 de base general menos 11.100,01 de mínimo dejan 18.899,99, que no superan el
  # umbral individual -> 150,00 euros; sin restar el mínimo la base sería 30.000,00 y no habría
  # deducción.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $11,100.01
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_09_Base_Imponible_General_Negativa:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_09_Base_Imponible_General_Negativa:
  # Clase `negative_money`: una base imponible general de menos 12.000,00 euros es el supuesto legal
  # de los arts. 48.a y 50.3 LIRPF; se conserva con su signo, la diferencia con el ahorro
  # (5.000,00) baja a menos 7.000,00 y el límite del art. 10.1 se cumple -> 150,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals -$12,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_10_Minimo_Mayor_Que_La_Base:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_10_Minimo_Mayor_Que_La_Base:
  # Clase `negative_money`: un mínimo personal y familiar de 20.000,00 euros sobre 5.000,00 de base
  # deja la diferencia en menos 15.000,00; el art. 10.1 compara esa diferencia tal como resulta y no
  # la recorta, así que el límite se cumple -> 150,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $5,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $20,000.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_11_Sin_Inscripcion_Registro:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_11_Sin_Inscripcion_Registro:
  # Art. 9.a), primer guion: el bien tiene que estar inscrito, declarado o incluido conforme a la Ley
  # de Patrimonio Cultural de Castilla y León (en la letra b, integrado en un espacio natural o lugar
  # de la Red Natura 2000). Sin esa condición no hay deducción aunque la autorización exista y el
  # límite de renta se cumpla -> 0,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals false
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_12_Sin_Autorizacion_De_Las_Obras:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_12_Sin_Autorizacion_De_Las_Obras:
  # Art. 9.a), segundo guion, y art. 9.b): las obras tienen que estar autorizadas por el órgano
  # competente de la Comunidad, de la Administración del Estado o del Ayuntamiento, o informadas
  # favorablemente por el de la Comunidad. Sin esa condición no hay deducción -> 0,00 euros.
  definition result.heritage_investment_amounts equals $1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_13_Base_Cero:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_13_Base_Cero:
  # Art. 9, párrafo primero: el 15 % de 0,00 euros es 0,00. Frontera monetaria inferior.
  definition result.heritage_investment_amounts equals $0.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_14_Base_De_Un_Centimo:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_14_Base_De_Un_Centimo:
  # Art. 9, párrafo primero: el 15 % de 0,01 euros son 0,0015, que no llegan al céntimo de deducción
  # y se redondean a 0,00 en la única conversión a `money` (ADR 003 §3.d.1).
  definition result.heritage_investment_amounts equals $0.01
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_15_Primer_Centimo_De_Deduccion:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_15_Primer_Centimo_De_Deduccion:
  # Art. 9, párrafo primero: el 15 % de 0,04 euros son 0,006, el primer importe que alcanza el céntimo
  # de deducción -> 0,01 euros. Fija el tipo del precepto en la frontera inferior del dinero.
  definition result.heritage_investment_amounts equals $0.04
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.01

#[test]
declaration scope Test_W2CL12_Coder_16_Tipo_Del_Quince_Por_Ciento_Con_Milesimas:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_16_Tipo_Del_Quince_Por_Ciento_Con_Milesimas:
  # Art. 9, párrafo primero: el 15 % de 1.234,56 euros son 185,184, que se redondean a 185,18 en la
  # única conversión a `money` (ADR 003 §3.d.1). Un 10 % daría 123,46 y un 20 %, 246,91: el caso fija
  # el tipo del precepto.
  definition result.heritage_investment_amounts equals $1,234.56
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $185.18

#[test]
declaration scope Test_W2CL12_Coder_17_Cantidades_Negativas:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageInvestmentDeduction

scope Test_W2CL12_Coder_17_Cantidades_Negativas:
  # Clase `negative_money`: una cantidad destinada negativa es un dato fuera de dominio del llamador
  # y no puede devolver una deducción negativa; el suelo en `$0` la deja en 0,00 (ADR 003 §4.1).
  definition result.heritage_investment_amounts equals -$1,000.00
  definition result.property_registered_or_declared equals true
  definition result.works_authorised_by_competent_body equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_investment_deduction = $0.00
```

## 2. Artículo 9.c) — `CastileAndLeonHeritageDonationDeduction`

```catala
#[test]
declaration scope Test_W2CL12_Coder_18_Limite_Individual_Frontera_Inferior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_18_Limite_Individual_Frontera_Inferior:
  # Frontera `u - 0,01` del límite individual en la letra c): 18.899,99 euros de base imponible total
  # con 1.000,00 donados -> 150,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,899.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_19_Limite_Individual_En_El_Umbral:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_19_Limite_Individual_En_El_Umbral:
  # Frontera `u` del límite individual: 18.900,00 euros exactos conservan el derecho -> 150,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_20_Limite_Individual_Frontera_Superior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_20_Limite_Individual_Frontera_Superior:
  # Frontera `u + 0,01` del límite individual: 18.900,01 euros superan la cuantía -> 0,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $18,900.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_21_Limite_Conjunto_Frontera_Inferior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_21_Limite_Conjunto_Frontera_Inferior:
  # Frontera `u - 0,01` del límite conjunto: 31.499,99 euros y declaración conjunta -> 150,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,499.99
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_donation_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_22_Limite_Conjunto_En_El_Umbral:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_22_Limite_Conjunto_En_El_Umbral:
  # Frontera `u` del límite conjunto: 31.500,00 euros exactos conservan el derecho -> 150,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,500.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_donation_deduction = $150.00

#[test]
declaration scope Test_W2CL12_Coder_23_Limite_Conjunto_Frontera_Superior:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_23_Limite_Conjunto_Frontera_Superior:
  # Frontera `u + 0,01` del límite conjunto: 31.500,01 euros superan la cuantía -> 0,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $31,500.01
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Joint
  assertion result.heritage_donation_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_24_Base_Del_Ahorro_Suma_Para_El_Limite:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_24_Base_Del_Ahorro_Suma_Para_El_Limite:
  # Art. 10.2.h): la base imponible total es la general más la del ahorro. 17.000,00 más 1.900,01 son
  # 18.900,01 y el umbral individual se supera -> 0,00 euros; sin la base del ahorro serían 17.000,00
  # y habría 150,00 euros, así que el caso fija la suma de las dos bases en el límite.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $17,000.00
  definition result.savings_tax_base equals $1,900.01
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_25_Sin_Justificacion_Documental:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_25_Sin_Justificacion_Documental:
  # Art. 10.4.b): la letra c) exige estar en posesión de la justificación documental del art. 24 de la
  # Ley 49/2002. Sin ella no hay deducción aunque la donación y el límite de renta se cumplan -> 0,00
  # euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_26_Donacion_Cero:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_26_Donacion_Cero:
  # Art. 9, párrafo primero: el 15 % de 0,00 euros donados es 0,00. Frontera monetaria inferior.
  definition result.donated_amounts equals $0.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_27_Donacion_De_Un_Centimo:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_27_Donacion_De_Un_Centimo:
  # Art. 9, párrafo primero: el 15 % de 0,01 euros son 0,0015 y no llegan al céntimo de deducción
  # (ADR 003 §3.d.1).
  definition result.donated_amounts equals $0.01
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_28_Primer_Centimo_De_Deduccion:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_28_Primer_Centimo_De_Deduccion:
  # Art. 9, párrafo primero: el 15 % de 0,04 euros son 0,006, el primer importe que alcanza el céntimo
  # de deducción -> 0,01 euros.
  definition result.donated_amounts equals $0.04
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.01

#[test]
declaration scope Test_W2CL12_Coder_29_Tipo_Del_Quince_Por_Ciento_Con_Milesimas:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_29_Tipo_Del_Quince_Por_Ciento_Con_Milesimas:
  # Art. 9, párrafo primero: el 15 % de 1.234,56 euros donados son 185,184, que se redondean a 185,18
  # en la única conversión a `money` (ADR 003 §3.d.1).
  definition result.donated_amounts equals $1,234.56
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $185.18

#[test]
declaration scope Test_W2CL12_Coder_30_Donacion_Negativa:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_30_Donacion_Negativa:
  # Clase `negative_money`: una donación negativa es un dato fuera de dominio del llamador y el suelo
  # en `$0` la deja en 0,00 (ADR 003 §4.1).
  definition result.donated_amounts equals -$1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $0.00

#[test]
declaration scope Test_W2CL12_Coder_31_Minimo_Que_Deja_La_Base_Negativa:
  output result scope CastileAndLeon_heritage_deductions.CastileAndLeonHeritageDonationDeduction

scope Test_W2CL12_Coder_31_Minimo_Que_Deja_La_Base_Negativa:
  # Clase `negative_money`: con 8.000,00 de base y 9.000,00 de mínimo la diferencia del art. 10.1 es
  # menos 1.000,00 y el límite se cumple -> 150,00 euros.
  definition result.donated_amounts equals $1,000.00
  definition result.donation_requirements_met equals true
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $0.00
  definition result.state_personal_and_family_allowance equals $9,000.00
  definition result.filing_mode equals Individual
  assertion result.heritage_donation_deduction = $150.00
```

## 3. Nota sobre el tope conjunto del art. 10.3.b)

El tope del 10 % de la base liquidable sobre la suma de las bases de las letras a) a f) del art. 9 no
se prueba aquí: abarca las cinco deducciones de W2-CL-12 y W2-CL-13 y lo aplica el Integrador al
componer el conjunto de deducciones autonómicas, como declara `global_caps` en
`docs/wave2_backlog/castilla_y_leon.json`. Ninguno de los dos `scope` recibe la base liquidable ni las
bases de las letras que no son suyas.
