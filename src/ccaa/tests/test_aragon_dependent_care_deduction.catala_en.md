> Using Aragon_dependent_care_deduction
> Using Fiscal_types

# Tests de frontera — W2-AR-04. Deducción por el cuidado de personas dependientes (art. 110-5) con el régimen de fiscalidad diferenciada (art. 160-2.4)

Los tres umbrales en dinero del ticket se prueban en sus tres puntos. El de la letra b) —«superiores
a 8.000 euros»— se prueba en 7.999,99, 8.000,00 y 8.000,01 euros de rentas de la persona
dependiente. Los de la letra c) se prueban sobre la magnitud que el precepto nombra, la suma de las
bases imponibles menos los dos mínimos: 20.999,99, 21.000,00 y 21.000,01 euros de resultado en
declaración individual y 34.999,99, 35.000,00 y 35.000,01 en conjunta, con un mínimo del contribuyente
de 5.550,00 euros, de modo que las bases que se introducen son 26.549,99, 26.550,00 y 26.550,01 en un
caso y 40.549,99, 40.550,00 y 40.550,01 en el otro. El cuarto umbral del backlog —los 75 años de la
letra a)— no se puede probar desde esta interfaz: el contrato congelado no lleva fecha de nacimiento
ni grado de discapacidad, porque la calificación de persona dependiente llega hecha por el llamador
(decisión 2 de la cabecera del módulo).

La mitad del período impositivo se prueba con 5, 6 y 7 meses de convivencia: el módulo compara
`2 × meses >= 12`, así que 6 meses es el punto exacto que abre el derecho y 5 lo deja cerrado. Los
importes legales de 150 y 300 euros no son umbrales de comparación, sino cuantías que se contrastan
al céntimo en cada caso.

Las tres clases de entrada del ticket se cubren así: `negative_money` con una base imponible general
y unas rentas de la persona dependiente negativas; `zero_divisor` con
`taxpayers_sharing_deduction` a 0, que es el divisor de la letra d) y que el módulo acota a 1 con
`Integer.max`; y `empty_and_singleton_list` con la lista de personas dependientes vacía y con una de
un solo elemento.

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo:
150 euros por persona dependiente y 300 con el régimen de fiscalidad diferenciada, divididos entre
los contribuyentes con derecho a esa persona. Cada sumando se redondea a céntimos una sola vez,
porque el importe prorrateado de cada persona es un importe legal propio de la letra d) (ADR 003
§3.c.1 y §3.c.2, `rounding_notes` del ticket), y los sumandos se agregan después en céntimos exactos.
El caso de control del ADR 006 §1 —dos personas dependientes, ninguna compartida, 300 euros— y su
variante de prorrateo —una compartida por dos, 225 euros— están entre los casos.

## 1. Art. 110-5.b) — rentas anuales de la persona dependiente

```catala
#[test]
declaration scope Test_W2AR04_Coder_B_Uno_Rentas_Por_Debajo:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_B_Uno_Rentas_Por_Debajo:
  # `u - 0.01` del umbral de la letra b): 7.999,99 euros de rentas conservan el derecho. Neto de
  # bases: 15.000,00 − 5.550,00 = 9.450,00, dentro del límite individual.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $7,999.99 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_B_Uno_Rentas_En_El_Umbral:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_B_Uno_Rentas_En_El_Umbral:
  # `u` del umbral de la letra b): «superiores a 8.000 euros» deja dentro los 8.000,00 exactos.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_B_Uno_Rentas_Sobre_El_Umbral:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_B_Uno_Rentas_Sobre_El_Umbral:
  # `u + 0.01` del umbral de la letra b): 8.000,01 euros de rentas retiran la deducción.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.01 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_B_Uno_Solo_Excluida:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_B_Uno_Solo_Excluida:
  # El límite de la letra b) es por persona: con una persona por encima de 8.000 euros y otra por
  # debajo, solo la segunda aporta su sumando (150 euros ÷ 1).
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.01 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

## 2. Art. 110-5.c) — límite de 21.000 euros en declaración individual

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Individual_Por_Debajo:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Individual_Por_Debajo:
  # `u - 0.01` del límite individual: 26.549,99 − 5.550,00 = 20.999,99 euros, por debajo de
  # 21.000,00.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,999.99 + $5,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Individual_En_El_Umbral:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Individual_En_El_Umbral:
  # `u` del límite individual: «no puede ser superior a» deja dentro los 21.000,00 exactos.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.00 + $5,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Individual_Sobre_El_Umbral:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Individual_Sobre_El_Umbral:
  # `u + 0.01` del límite individual: 21.000,01 euros de resultado retiran la deducción.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.01 + $5,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Resto_De_La_Resta:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Resto_De_La_Resta:
  # Art. 110-5.c): el resultado se obtiene restando los dos mínimos (el del contribuyente y el de
  # los descendientes), no solo el primero: 30.000,00 + 2.000,00 − 5.550,00 − 4.000,00 = 22.450,00,
  # por encima de 21.000,00 en individual.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

## 3. Art. 110-5.c) — límite de 35.000 euros en declaración conjunta

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Conjunta_Por_Debajo:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Conjunta_Por_Debajo:
  # `u - 0.01` del límite conjunto: 40.549,99 − 5.550,00 = 34.999,99 euros, por debajo de
  # 35.000,00.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $34,999.99 + $5,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Conjunta_En_El_Umbral:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Conjunta_En_El_Umbral:
  # `u` del límite conjunto: 35.000,00 euros exactos conservan la deducción.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,000.00 + $5,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Conjunta_Sobre_El_Umbral:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Conjunta_Sobre_El_Umbral:
  # `u + 0.01` del límite conjunto: 35.000,01 euros de resultado retiran la deducción.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,000.01 + $5,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Misma_Magnitud_Dos_Limites:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Misma_Magnitud_Dos_Limites:
  # Art. 110-5.c): la misma magnitud —30.000,00 euros de resultado— queda dentro del límite
  # conjunto (35.000,00) y fuera del individual (21.000,00). La modalidad de declaración la aporta
  # el llamador en `filing_mode`, no el tamaño de la unidad familiar.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_C_Misma_Magnitud_Individual:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_C_Misma_Magnitud_Individual:
  # La otra cara del caso anterior: los mismos 30.000,00 euros en declaración individual superan
  # los 21.000,00 y dejan la deducción en cero.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,550.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

## 4. Art. 110-5, párrafo primero — mitad del período impositivo

```catala
#[test]
declaration scope Test_W2AR04_Coder_Mitad_Del_Periodo_Cinco_Meses:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Mitad_Del_Periodo_Cinco_Meses:
  # `u - 1` meses: 2 × 5 = 10 < 12, no se alcanza la mitad del período impositivo.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 5 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Mitad_Del_Periodo_Seis_Meses:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Mitad_Del_Periodo_Seis_Meses:
  # `u` meses: 2 × 6 = 12, exactamente la mitad del período impositivo; abre el derecho.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 6 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Mitad_Del_Periodo_Siete_Meses:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Mitad_Del_Periodo_Siete_Meses:
  # `u + 1` meses: 2 × 7 = 14 ≥ 12, la mitad del período se supera.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Mitad_Del_Periodo_Dos_Personas:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Mitad_Del_Periodo_Dos_Personas:
  # Caso de control del ADR 006 §1: dos personas dependientes que conviven 7 meses cada una
  # (2 × 7 = 14 ≥ 12, cumple la mitad del período) y ninguna compartida aportan 150,00 + 150,00 =
  # 300,00 euros, no los 150,00 de la lectura «por declaración».
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 };
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $300.00
```

## 5. Art. 110-5.d) — prorrateo por partes iguales

```catala
#[test]
declaration scope Test_W2AR04_Coder_D_Prorrateo_Variante_Del_ADR:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_D_Prorrateo_Variante_Del_ADR:
  # Variante de prorrateo del ADR 006 §1: la segunda persona es compartida por dos contribuyentes y
  # no aplica el régimen de fiscalidad diferenciada, así que su sumando es 150,00 ÷ 2 = 75,00 y el
  # total 150,00 + 75,00 = 225,00.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $8,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 1 };
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 7 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $6,000.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $225.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_D_Prorrateo_Entre_Tres:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_D_Prorrateo_Entre_Tres:
  # Persona compartida por tres contribuyentes: 150,00 ÷ 3 = 50,00 euros.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_D_Prorrateo_Redondeo_Por_Persona:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_D_Prorrateo_Redondeo_Por_Persona:
  # Dos personas dependientes de 300 euros cada una compartidas por siete contribuyentes. Cada
  # sumando es un importe legal propio y se redondea una sola vez: 300,00 ÷ 7 = 42,857… → 42,86
  # cada una; el total es 42,86 + 42,86 = 85,72 euros (ADR 003 §3.c.2). Redondear el agregado daría
  # 600,00 ÷ 7 = 85,714… → 85,71.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 7 };
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $4,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 7 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $85.72
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_D_Prorrateo_Medio_Centimo_Por_Persona:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_D_Prorrateo_Medio_Centimo_Por_Persona:
  # Empate exacto al medio céntimo, resuelto persona a persona: 150,00 ÷ 16 = 9,375 → 9,38 (la mitad
  # se aleja de cero, `src/core/fiscal_types.catala_en.md` §4) y dos personas suman 9,38 + 9,38 =
  # 18,76 euros. Redondear el agregado de una vez daría 300,00 ÷ 16 = 18,75, y truncar cada sumando,
  # 9,37 + 9,37 = 18,74.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 16 };
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $5,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 16 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $18.76
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_D_Prorrateo_300_Compartida_Por_Dos:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_D_Prorrateo_300_Compartida_Por_Dos:
  # Art. 160-2.4 y art. 110-5.d): con el régimen de fiscalidad diferenciada la cuantía es 300 euros
  # y se prorratea igual: 300,00 ÷ 2 = 150,00.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $150.00
```

## 6. Art. 160-2.4 — régimen de fiscalidad diferenciada

```catala
#[test]
declaration scope Test_W2AR04_Coder_160_2_Cuatro_Sin_Regimen:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_160_2_Cuatro_Sin_Regimen:
  # Art. 110-5, párrafo primero, sin el régimen del art. 160-2.4: 150 euros por persona.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_160_2_Cuatro_Con_Regimen:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_160_2_Cuatro_Con_Regimen:
  # Art. 160-2.4: «será de 300 euros cuando resulte aplicable el régimen de fiscalidad
  # diferenciada».
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_160_2_Cuatro_Dos_Personas:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_160_2_Cuatro_Dos_Personas:
  # El incremento del art. 160-2.4 es por persona, como la cuantía base: dos personas dependientes
  # con el régimen aplicable suman 300,00 + 300,00 = 600,00 euros.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 };
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $4,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_160_2_Cuatro_Fuera_Del_Limite:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_160_2_Cuatro_Fuera_Del_Limite:
  # El incremento del art. 160-2.4 no levanta el límite de bases de la letra c): por encima de
  # 21.000,00 euros en declaración individual la deducción sigue siendo cero.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $0
```

## 7. Clases de entrada: lista vacía y de un solo elemento, divisor cero e importes negativos

```catala
#[test]
declaration scope Test_W2AR04_Coder_Clase_Lista_Vacia:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Clase_Lista_Vacia:
  # Sin personas dependientes no hay sumandos y la deducción es $0: `Money.sum` de una lista
  # vacía es cero.
  definition result.dependents equals []
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Clase_Lista_Vacia_Con_Regimen:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Clase_Lista_Vacia_Con_Regimen:
  # El régimen de fiscalidad diferenciada multiplica la cuantía de cada persona, no crea personas:
  # la lista vacía sigue dando $0.
  definition result.dependents equals []
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals true
  assertion result.dependent_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Clase_Divisor_Cero:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Clase_Divisor_Cero:
  # `zero_divisor`: el número de contribuyentes que comparten la deducción es una precondición del
  # llamador (entero ≥ 1, ADR 003 §4.4) y el módulo acota el divisor con `Integer.max`: un 0 fuera
  # de contrato no divide y la persona aporta sus 150 euros enteros.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Clase_Cero_Meses:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Clase_Cero_Meses:
  # Cero meses de convivencia no alcanzan la mitad del período (2 × 0 = 0 < 12) y el divisor cero
  # tampoco altera el resultado: la persona no aporta sumando.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 0 -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Clase_Importes_Negativos:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Clase_Importes_Negativos:
  # `negative_money`: una base imponible general negativa y unas rentas negativas de la persona
  # dependiente. La base se conserva con su signo (arts. 48.a y 50.3 LIRPF), la suma queda dentro
  # del límite y las rentas negativas no son «superiores a 8.000 euros»; la deducción no cambia de
  # signo ni resta (ADR 003 §4.1).
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: -$1,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AR04_Coder_Clase_Base_Negativa_Fuera_Del_Limite:
  output result scope Aragon_dependent_care_deduction.AragonDependentCareDeduction

scope Test_W2AR04_Coder_Clase_Base_Negativa_Fuera_Del_Limite:
  # Un mínimo del contribuyente negativo es un dato fuera de contrato y la aritmética no lo
  # corrige: 15.000,00 − (−10.000,00) = 25.000,00 supera el límite individual y la deducción es
  # cero. El módulo no inventa una regla que el texto no tiene.
  definition result.dependents equals [
              Aragon_dependent_care_deduction.AragonDependentPerson { -- annual_income_excluding_exempt: $3,000.00 -- cohabitation_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0
  definition result.taxpayer_personal_allowance equals -$10,000.00
  definition result.descendants_allowance equals $0
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.dependent_care_deduction = $0
```
