# Fixture del piloto `scripts/verify_symbolic.py`: el conflicto depende de una variable **interna**
# (`both_conditions`), así que el testigo simbólico no es un JSON de entrada. El piloto tiene que
# buscar la entrada que lo reproduce en el runtime y quedarse con la que lo levanta.

```catala-metadata
declaration scope Internal_conflict:
  input first_condition content boolean
  input second_condition content boolean
  internal both_conditions content boolean
  output deduction content money
```

```catala
scope Internal_conflict:
  definition both_conditions equals first_condition and second_condition

  label base
  definition deduction equals $0
  exception base
  definition deduction under condition both_conditions consequence equals $1,000.00
  exception base
  definition deduction under condition both_conditions consequence equals $2,000.00
```
