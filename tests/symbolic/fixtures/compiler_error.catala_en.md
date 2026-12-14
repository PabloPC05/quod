# Fixture del piloto `scripts/verify_symbolic.py`: el módulo **no compila**. El piloto tiene que
# publicar el error del compilador (fichero y línea) como hallazgo bloqueante, en vez de analizar
# el IR de otro programa o de fallar sin decir dónde.

```catala-metadata
declaration scope Compiler_error:
  input completed_age content integer
  output deduction content money
```

```catala
scope Compiler_error:
  definition deduction equals "no es un importe"
```
