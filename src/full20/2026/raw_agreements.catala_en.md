> Module Raw_agreements

# R20-17

###### Artículo 143. Nulidad de pactos.

Será nulo todo pacto, individual o colectivo, por el cual el trabajador asuma la obligación de pagar total o parcialmente la prima o parte de cuota a cargo del empresario.

Igualmente, será nulo todo pacto que pretenda alterar las bases de cotización que se fijan en el artículo 147.

```catala-metadata
declaration scope RawAgreements:
  input agreement_kind content integer
  input premium_shift content money
  input contribution_shift content money
  input base_clause content boolean
  input agreed_base content money
  input recorded_base content money
  output payment_invalid content boolean
  output base_invalid content boolean
  output void_agreement content boolean

```

```catala
scope RawAgreements:
  input agreement_kind content integer
  input premium_shift content money
  input contribution_shift content money
  input base_clause content boolean
  input agreed_base content money
  input recorded_base content money
  output payment_invalid content boolean
  output base_invalid content boolean
  output void_agreement content boolean

  definition payment_invalid equals
    (agreement_kind = 1 or agreement_kind = 2)
    and (premium_shift > 0$ or contribution_shift > 0$)

  definition base_invalid equals
    base_clause and agreed_base != recorded_base

  definition void_agreement equals
    payment_invalid or base_invalid

# La remisión al artículo 147 no permite determinar aquí si una cláusula pretende alterar la base; se identifica el supuesto mediante base_clause y la diferencia entre agreed_base y recorded_base.
```
