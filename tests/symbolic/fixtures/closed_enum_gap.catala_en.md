# Fixture del piloto `scripts/verify_symbolic.py`: enumeraciones **cerradas** frente a abiertas.
# En `Closed_enum_gap` las dos reglas cubren los dos únicos constructores, así que el hueco
# `filing_mode ≠ Individual ∧ ≠ Joint` es insatisfacible y no hay hallazgo. En `Open_enum_gap` hay
# un tercer constructor y el hueco existe de verdad: el testigo tiene que ser ese constructor, no
# «el primero de la lista» (una entrada que contradiría el testigo y produciría un `mismatch`
# falso). Es la regresión de un defecto real medido en `CataloniaBirthOrAdoptionDeduction`.

```catala-metadata
declaration enumeration FilingMode:
  -- Individual
  -- Joint

declaration enumeration ThreeWayMode:
  -- SingleDeclaration
  -- MarriedJointDeclaration
  -- SeparateDeclaration

declaration scope Closed_enum_gap:
  input filing_mode content FilingMode
  output deduction content money

declaration scope Open_enum_gap:
  input filing_mode content ThreeWayMode
  output deduction content money
```

```catala
scope Closed_enum_gap:
  label individual_rule
  definition deduction under condition filing_mode = Individual consequence equals $1,000.00

  label joint_rule
  definition deduction under condition filing_mode = Joint consequence equals $2,000.00

scope Open_enum_gap:
  label single_rule
  definition deduction under condition filing_mode = SingleDeclaration consequence equals $1,000.00

  label married_rule
  definition deduction under condition filing_mode = MarriedJointDeclaration consequence equals $2,000.00
```
