> Module Asturias_subsidy_and_celiac_deductions
> Using Fiscal_types

# W2-AS-16 — Ayudas a enfermos de ELA y gastos de la enfermedad celíaca (arts. 14 quaterdecies y 14 novodecies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-16`; artículos: Asturias 14 quaterdecies, Asturias 14 novodecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e8b08b1a517ae9d024ed006fb8f2cf1f35e2f6f4bf30f70cede192f051e70680`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasAlsSubsidyDeduction:
  # Art. 14 quaterdecies: cuando el contribuyente haya integrado en la base imponible
  # general una subvención o ayuda pública del Principado a enfermos de esclerosis lateral
  # amiotrófica, la deducción es el importe que resulte de aplicar los tipos medios de
  # gravamen a la cuantía que se integre en la base liquidable.
  # El art. 2 no aprueba escala para la base del ahorro, así que el tipo medio que se aplica
  # es el general autonómico del art. 74.2 LIRPF que publica W2-AS-01, devuelto como
  # fracción en [0, 1] y `Absent` si la base liquidable general es cero (ADR 003 §3.e.2 y
  # §3.e.4). Lectura de precedente: ADR 005 §9 para el art. 612-13 de Cataluña.
  input subsidy_integrated_in_general_base content money
  input regional_general_average_tax_rate content optional of decimal
  internal applicable_rate content decimal
  output als_subsidy_deduction content money

declaration scope AsturiasCeliacDeduction:
  # Art. 14 novodecies.1: 100 euros por los gastos asociados a la enfermedad celíaca
  # diagnosticada por cada miembro de la unidad familiar diagnosticado. Art. 14
  # novodecies.2: a estos efectos son miembros de la unidad familiar el propio
  # contribuyente, su cónyuge en los casos de declaración conjunta y las personas que
  # generen derecho al mínimo por ascendientes o descendientes de la normativa estatal.
  # Art. 14 novodecies.3: prorrateo por partes iguales entre los contribuyentes con derecho
  # por los mismos ascendientes o descendientes. Art. 14 novodecies.5: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta.
  input celiac_family_members content integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output celiac_deduction content money
```
