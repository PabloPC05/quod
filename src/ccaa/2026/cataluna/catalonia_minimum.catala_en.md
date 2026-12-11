> Module Catalonia_minimum
> Using Fiscal_types

# W2-CT-02 — Mínimo personal y familiar autonómico: cuantía general del contribuyente (art. 611-2)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-02`; artículos: Cataluña 611-2, LIRPF 57). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `23c9cf332a77d8f95fc7b3c0660d945732bb91c64118f831e8ef528b58e9a68d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaTaxpayerAllowance:
  # Art. 611-2 del Decreto Legislativo 1/2024: «El importe del mínimo personal del
  # contribuyente es, con carácter general, de 5.550 euros anuales».
  # Art. 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  internal taxpayer_age content integer
  # Art. 611-2: cuantía general autonómica del mínimo del contribuyente.
  internal regional_general_taxpayer_allowance content money
  # Art. 57.2 LIRPF: 1.150 euros si la edad es superior a 65 años y 1.400 euros adicionales
  # si es superior a 75 años. La ley catalana fija solo la cuantía general, así que los
  # aumentos estatales no modificados siguen aplicándose (ADR 004 §4).
  internal taxpayer_age_increase content money
  output regional_taxpayer_personal_allowance content money

declaration scope CataloniaPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar autonómico es el de los arts. 57, 58,
  # 59 y 60 con los importes que apruebe la Comunidad. Cataluña solo aprueba la cuantía
  # general del mínimo del contribuyente (art. 611-2), así que los mínimos por
  # descendientes, ascendientes y discapacidad son los estatales y llegan ya depurados y
  # prorrateados por Minimo_personal (W1-11, tanda anterior fusionada en main).
  input regional_taxpayer_personal_allowance content money
  input state_descendants_allowance content money
  input state_ascendants_allowance content money
  input state_disability_allowance content money
  output regional_personal_and_family_allowance content money
```
