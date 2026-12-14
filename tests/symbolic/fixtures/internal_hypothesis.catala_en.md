# Fixture del piloto `scripts/verify_symbolic.py`: el conflicto simbólico habla solo de variables
# **internas dependientes** (`first_rule_applies`, `second_rule_applies`), que el `scope` define
# con otras reglas y que son mutuamente excluyentes. Ninguna entrada del runtime puede hacerlas
# ciertas a la vez, así que el testigo es **inviable**: el piloto tiene que publicarlo como
# hipótesis, no como conflicto real.

```catala-metadata
declaration scope Internal_hypothesis:
  input tenant content boolean
  input landlord content boolean
  input dependent content boolean
  input disabled content boolean
  input large_family content boolean
  input rural content boolean
  input single_parent content boolean
  internal first_rule_applies content boolean
  internal second_rule_applies content boolean
  output deduction content money
```

```catala
scope Internal_hypothesis:
  definition first_rule_applies equals tenant and not landlord
  definition second_rule_applies equals landlord and not tenant

  label base_rule
  definition deduction equals $0.00

  exception base_rule
  definition deduction under condition first_rule_applies consequence equals $1,000.00

  exception base_rule
  definition deduction under condition second_rule_applies consequence equals $2,000.00
```
