> Module Galicia_birth_deduction
> Using Fiscal_types

# W2-GA-03 — Deducción por nacimiento o adopción de hijos

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/galicia.json`, ticket `W2-GA-03`; artículos: Galicia 5.Dos). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope GaliciaBirthOrAdoptionDeduction:
  # Art. 5.Dos.1: «por cada hijo nacido o adoptado en el período impositivo». 0 es el
  # período del nacimiento o adopción; 1 y 2, los dos períodos siguientes (apartado 2).
  input periods_since_birth_or_adoption content integer
  # Art. 5.Dos.1.a): «En caso de parto múltiple, esta deducción ascenderá a 360 euros
  # por cada hijo».
  input multiple_birth content boolean
  # Art. 5.Dos.1.b): «Esta cuantía será de 1.200 euros si se trata del segundo hijo y de
  # 2.400 si se trata del tercer hijo o siguientes».
  input child_position_among_qualifying_children content integer
  # Art. 5.Dos.1: «la base imponible total menos los mínimos personal y familiar para los
  # efectos del IRPF».
  input tax_base_minus_personal_and_family_allowance content money
  # Art. 5.Dos.1, último párrafo: residentes en municipios de menos de 5.000 habitantes y
  # en los resultantes de procedimientos de la fusión o incorporación.
  input municipality_population content integer
  input municipality_from_merger_or_incorporation content boolean
  # Art. 5.Dos.3: «la deducción se practicará por partes iguales en la declaración de
  # cada uno de ellos».
  input taxpayers_sharing_deduction content integer
  # Art. 5.Dos.4: «se duplicarán en el caso de que el nacido o adoptado tenga reconocido
  # un grado de discapacidad igual o superior al 33 %».
  input child_disability_level content Fiscal_types.DisabilityLevel
  internal base_deduction_amount content money
  # Incremento del 20 % (último párrafo), duplicación por discapacidad (apartado 4) y
  # prorrateo entre progenitores (apartado 3) en un solo coeficiente `decimal`: un único
  # producto y un único redondeo final (ADR 003 §3.d.1).
  internal increment_coefficient content decimal
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money
```
