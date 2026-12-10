> Module Galicia_new_company_deductions

# W2-GA-07 — Deducción por inversión en entidades nuevas o de reciente creación y por su financiación

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-07`; artículos: Galicia 5.Nueve, Galicia 5.Diez). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `c92f9527c6a1c7878a7f70aa9f6a6d98cc64759dcba7b526650b8b0f365c056c`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope GaliciaNewCompanyInvestmentDeduction:
  # Art. 5.Nueve.1: «con límite de 6.000 euros, el 30 % de las cantidades invertidas
  # durante el ejercicio en la adquisición de acciones o participaciones sociales».
  input investment_deduction_base content money
  # Art. 5.Nueve.1.a) a d): participación entre el 1 % y el 40 %, domicilio y actividad en
  # Galicia, una persona ocupada, tres años de mantenimiento y escritura pública.
  input participation_and_entity_requirements_met content boolean
  # Art. 5.Nueve.2: «podrá incrementarse en un 15 % adicional, con límite de 9.000 euros»
  # cuando concurra alguna de las circunstancias de sus letras a), b) y c).
  input innovative_technology_or_university_entity content boolean
  internal coefficient content decimal
  # El incremento del 15 % es una deducción adicional con su propio tope de 9.000 euros.
  internal additional_coefficient content decimal
  # Los números 9, 10 y 11 son incompatibles entre sí y el 15 con los tres: se calculan
  # todos y el llamador aplica uno (art. 77.1.b) sin silenciar el conflicto.
  output new_company_investment_deduction content money

declaration scope GaliciaNewCompanyFinancingDeduction:
  # Art. 5.Diez.1.a) y b): el 30 % de las cantidades invertidas y el 30 % de las
  # cantidades prestadas o garantizadas, «con límite conjunto de 20.000 euros».
  input investment_deduction_base content money
  input loaned_or_guaranteed_deduction_base content money
  # Art. 5.Diez, requisitos de las letras a) a e) del número 1.
  input participation_and_entity_requirements_met content boolean
  internal coefficient content decimal
  output new_company_financing_deduction content money
```
