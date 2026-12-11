> Module Asturias_taxpayer_and_ascendants_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-AS-02 — Mínimo del contribuyente y mínimo por ascendientes (arts. 2 bis y 2 quater)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-02`; artículos: Asturias 2 bis, Asturias 2 quater). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7e15f78b867b228fd1878c3601262ac6989ec97d29510ebcc02f4039083eeb34`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasTaxpayerMinimum:
  # Art. 2 bis.1: «El mínimo del contribuyente será, con carácter general, de 6.105 euros
  # anuales». Art. 2 bis.2: se aumenta en 1.265 euros si la edad es superior a 65 años y
  # adicionalmente en 1.540 euros si es superior a 75. La edad se computa a la fecha de
  # devengo (art. 61.3.ª LIRPF) con `Fiscal_types.CompletedAge`, y «superior a 65/75 años»
  # se aplica con 65 y 75 años cumplidos (ADR 002 y ADR 003 §1.1).
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  output regional_taxpayer_minimum content money

declaration scope AsturiasAscendantsMinimum:
  # Art. 2 quater.1: 1.265 euros anuales por cada ascendiente mayor de 65 años o con
  # discapacidad, cualquiera que sea su edad, que conviva con el contribuyente y no tenga
  # rentas anuales, excluidas las exentas, superiores a 8.000 euros. Art. 2 quater.2: se
  # aumenta en 1.540 euros si el ascendiente es mayor de 75 años.
  # Precondición del llamador: la lista llega ya filtrada por el art. 2 quater.1 (edad,
  # discapacidad, convivencia y umbral de rentas); el scope suma y no vuelve a comprobarlos.
  # `taxpayers_sharing_minimum` de `Minimo_personal.Ascendant` es el divisor del art. 61.1.ª
  # LIRPF, que el llamador entrega ya resuelto para cada persona.
  input accrual_date content date
  input allowance_generating_ascendants content list of Minimo_personal.Ascendant
  internal ascendant_ages content list of integer
  internal amount_per_ascendant content list of decimal
  output regional_ascendants_allowance content money
```
