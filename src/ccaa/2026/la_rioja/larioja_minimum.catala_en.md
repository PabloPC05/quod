> Module LaRioja_minimum
> Using Fiscal_types
> Using Minimo_personal

# W2-LR-02 — Mínimo personal y familiar autonómico: el incremento del 10 % del mínimo por discapacidad de descendientes (art. 31 bis)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-02`; artículos: La Rioja 31 bis, LIRPF 60, LIRPF 61). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `18a7fc51e88b8511f13c645642920dc7a315fe1d1b8ba0b56c4fcc243faa7169`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LaRiojaDescendantsDisabilityAllowance:
  # Art. 31 bis de la Ley 10/2017: «se incrementa en un 10 % el mínimo por discapacidad de
  # descendientes establecido en el artículo 60.2 de la Ley 35/2006»; «el mínimo por
  # discapacidad de descendientes será de 3.300 euros anuales. Dicho importe será de 9.900 euros
  # anuales cuando se acredite un grado de discapacidad igual o superior al 65 %». El aumento de
  # 3.000 euros «en concepto de gastos de asistencia» no se modifica.
  # Arts. 60.2, 60.3 y 61 LIRPF: los supuestos y el prorrateo siguen siendo estatales.
  input accrual_date content date
  input allowance_generating_descendants content list of Minimo_personal.Descendant
  internal descendants_disability_amounts content list of money
  internal descendants_prorated_disability_amounts content list of decimal
  output regional_descendants_disability_allowance content money

declaration scope LaRiojaPersonalAndFamilyAllowance:
  # Arts. 56.3, 57, 58, 59 y 60 LIRPF: el mínimo del contribuyente, el de descendientes, el de
  # ascendientes y el de discapacidad del contribuyente y de ascendientes son los estatales; el
  # art. 31 bis solo cambia el de discapacidad de descendientes. La Ley 10/2017 no aprueba
  # cuantías propias para 2026 (el art. 31 ter no ha deflactado nada) ni una cuantía propia para
  # el fallecido del art. 61.4.ª (ADR 004 §4).
  input state_personal_and_family_allowance content money
  input state_descendants_disability_allowance content money
  input regional_descendants_disability_allowance content money
  output regional_personal_and_family_allowance content money
```
