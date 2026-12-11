# Generador determinista de escalas, mínimos y cierres autonómicos (mejora 1/4 de la Oleada 2B)

- **Fecha:** 2026-12-11
- **Rama:** `feat/pipe-gen-ccaa`
- **Alcance:** `docs/PLAN.md` §Oleada 2, «Mejoras del flujo para la Oleada 2B», punto 3
  (generadores deterministas de escala autonómica, mínimos y cierre).
- **Entregables:** `scripts/generate_ccaa_modules.py`,
  `scripts/tests/test_generate_ccaa_modules.py` y este informe.
- **No se ha tocado** nada de `src/`, `clerk.toml` ni `docs/wave2_backlog/*.json`. Toda la
  validación con Catala se ha hecho sobre una **copia del repo en `mktemp -d`**.

## 1. Qué se ha construido

`scripts/generate_ccaa_modules.py` tiene dos comandos:

| Comando | Qué hace |
| :--- | :--- |
| `audit [--ccaa X] [--json]` | Recorre los 15 fragmentos de `docs/wave2_backlog/` y clasifica cada ticket en generable (plantilla `scale`, `settlement`, `minimum`, `percent_with_cap` o `fixed_per_unit`) o `custom`, con el motivo concreto. |
| `generate <ticket_id> --out <dir>` | Escribe el `.catala_en.md` completo en `<dir>/<target_file>` (o por pantalla con `--stdout`). |

El módulo generado lleva la `catala-metadata` congelada del ticket **tal cual**, el texto legal
copiado **byte a byte** desde `sources/` por las `source_lines` del ticket y el bloque `catala` de la
plantilla. Las reglas de modelado no son del script: son las del repo (ADR 003 §1.1 y §3, ADR 003
§4.1 para los suelos en `$0`, ADR 004 §4 para el fallecido del art. 61.4.ª y
`Fiscal_math.ProgressiveScale` para las escalas).

La plantilla `scale` no transcribe la tabla a mano: **la lee del BOE y la verifica**. Cada fila tiene
que cumplir `base[i+1] = base[i] + resto[i]` y `cuota[i+1] − cuota[i] = resto[i] × tipo[i]` al
céntimo, que es la prueba aritmética de que el límite del tramo pertenece al tramo inferior
(ADR 003 §1.2). Si no cierra, el ticket es `custom`: nunca se emite una tabla que compile pero que no
cuadre.

La plantilla `minimum` lee las cuantías de las frases que las introducen en el artículo
(«Con carácter general, 5.789 euros anuales», «2.503 euros anuales por el primer descendiente»…) y las
**contrasta con el `fixed_amounts` del fragmento** cuando existe. Si falta un ancla o las dos fuentes
discrepan, el ticket es `custom`.

### Regla fail-fast

El generador se niega a inventar. Un ticket es `custom` cuando la interfaz congelada no es
exactamente la de la plantilla, cuando el nombre de las líneas de `sources/` no resuelve una única
fuente, cuando la tabla no cierra al céntimo, cuando falta un ancla literal de una cuantía o cuando la
deducción no declara su patrón. `docs/PLAN.md` pide exactamente eso: ante cualquier particularidad,
derivar el ticket a un agente.

## 2. Cuánto trabajo ahorra: cifras reales del `audit`

Auditoría completa sobre los 15 fragmentos (246 tickets):

| Grupo | Tickets | Generables | Escala | Cierre | Mínimo |
| :--- | ---: | ---: | ---: | ---: | ---: |
| CCAA ya implementadas (Galicia, Madrid, Andalucía, Cataluña, Comunidad Valenciana) | 82 | 6 | 2 | 3 | 1 |
| **2B pendiente (las 10 restantes)** | **164** | **9** | **5** | **4** | **0** |
| **Total** | **246** | **15** | **7** | **7** | **1** |

Los 9 tickets de la 2B que se ahorran sin Coder:

| Ticket | Módulo | Plantilla |
| :--- | :--- | :--- |
| `W2-AR-01` | `Aragon_scale` | `scale` |
| `W2-CA-01` | `Canarias_scale` | `scale` |
| `W2-CB-01` | `Cantabria_scale` | `scale` |
| `W2-CB-18` | `Cantabria_tax_liability` | `settlement` |
| `W2-CM-01` | `CastileLaMancha_scale` | `scale` |
| `W2-CM-14` | `CastileLaMancha_tax_liability` | `settlement` |
| `W2-CL-15` | `CastileAndLeon_tax_liability` | `settlement` |
| `W2-EX-01` | `Extremadura_scale` | `scale` |
| `W2-IB-15` | `BalearicIslands_tax_liability` | `settlement` |

Por comunidad de la 2B: Cantabria y Castilla-La Mancha ahorran 2 tickets cada una; Aragón, Canarias,
Castilla y León, Extremadura e Illes Balears, 1 cada una; Asturias, La Rioja y Murcia, ninguno (su
interfaz congelada no sigue la forma canónica: escalas con el mínimo integrado y mínimos repartidos en
tres tickets).

Los 15 módulos suman **4.854 líneas** de `.catala_en.md` (escalas de 415 a 450 líneas, cierres de 165
a 238, el mínimo de Galicia 483) que no hay que escribir a mano.

### Por qué los otros 231 son `custom`

| Motivo | Tickets |
| :--- | ---: |
| Deducción sin patrón declarado en el fragmento (`deduction_pattern`) | 202 |
| Escala o cierre con interfaz no canónica | 13 |
| Mínimo fuera de la plantilla (repartido en 2 o 3 *scope*, internos propios o varias fuentes) | 12 |
| Tabla del BOE no verificable | 3 |
| Mínimo con cuantías no ancladas en el texto fijado | 1 |
| **Total `custom`** | **231** |

## 3. Validación empírica

Método, en un `mktemp -d` (nunca en `/tmp` fijo ni en el worktree):

```bash
TMP=$(mktemp -d)
cp -a . "$TMP/repo"                                 # copia del worktree
python3 scripts/generate_ccaa_modules.py generate W2-XX-NN --out "$TMP/repo"
# se cablean los módulos generados en la copia de clerk.toml con wire_wave2.add_modules
cd "$TMP/repo"
LD_LIBRARY_PATH= nix develop --command clerk typecheck
LD_LIBRARY_PATH= nix develop --command clerk test <ficheros de test>
python3 scripts/check_legal_text.py
```

| Comprobación | Resultado |
| :--- | :--- |
| `clerk typecheck` con 12 módulos generados | **OK** (7 escalas, 4 cierres, 1 mínimo) |
| `clerk test` (intérprete) de Galicia y Andalucía | **423/423** |
| `clerk test --backend ocaml` de los mismos ficheros | **423/423** |
| `scripts/check_legal_text.py` | **OK**: 2.612 párrafos, 1.911 idénticos byte a byte, 0 errores |

Los 423 casos son los tests que existen hoy, uno por uno:

| Fichero de tests | Casos | Estado con el módulo generado |
| :--- | ---: | :--- |
| `test_galicia_scale` (Coder) | 59 | pasan |
| `test_galicia_scale_oracle` (Oracle) | 71 | pasan |
| `test_galicia_minimum` (Coder) | 60 | pasan |
| `test_galicia_minimum_oracle` (Oracle) | 58 | pasan |
| `test_galicia_tax_liability` (Coder) | 17 | pasan |
| `test_galicia_tax_liability_oracle` (Oracle) | 31 | pasan |
| `test_andalucia_scale` (Coder) | 58 | pasan |
| `test_andalucia_scale_oracle` (Oracle) | 69 | pasan |

Es el criterio que `docs/PLAN.md` §2B exige a un pipeline semiautomático: **reproducir el 100 % de los
casos ciegos de una comunidad ya auditada sin una sola discrepancia**. El generador reproduce Galicia
entera (escala, mínimo y cierre) y la escala de Andalucía. Los cierres de Andalucía y Cataluña no
suman casos porque sus tests son todavía los esqueletos «Pendiente.» de `wire_wave2.py`: esos dos
módulos generados solo están validados por `typecheck`.

Los tres cierres de Castilla y León, Cataluña e Illes Balears **no se han podido compilar**: su
módulo de escala no es generable (§4.4), así que el `> Using` del cierre apunta a un módulo que
todavía no existe. Se generan igual (texto completo) y compilarán cuando el Coder escriba la escala.

## 4. Limitaciones reales

### 4.1 Las deducciones son el 82 % de los tickets y no son generables hoy

202 de los 246 tickets son deducciones autonómicas y **ninguna** es generable. El motivo no es la
plantilla —`percent_with_cap` y `fixed_per_unit` están implementadas y probadas— sino que el fragmento
del Planner **no declara el patrón**: ni el `schema.json` del fragmento ni un solo ticket tienen el
campo `deduction_pattern`. Sin él no se puede saber si un tope de 300 € recae sobre la base
(«los primeros 300 euros») o sobre la cuota («con un límite de 300 euros»), y esa diferencia cambia el
importe. Es exactamente el caso en que `PLAN.md` manda no inventar la regla.

Para activarlas hace falta que el Planner emita, por ticket:

```json
"deduction_pattern": {"kind": "percent_with_cap", "rate": "15 %", "cap": "$300.00",
                      "base_input": "school_materials_expense", "output": "school_materials_deduction"}
```

El generador valida el patrón contra la interfaz congelada (una sola entrada del tipo correcto, una
sola salida `money`, sin internos ni sub-*scope*, porcentaje y tope presentes en
`boundary_thresholds`) y, si algo no encaja, el ticket vuelve a ser `custom`. Con eso, las deducciones
de patrón exacto pasarían a generarse; el resto (listas de estructuras, bases de renta, prorrateos)
sigue siendo de un Coder.

### 4.2 Trece tickets con interfaz no canónica

La plantilla cubre la forma mayoritaria de cada módulo, no la de cada comunidad. Quedan fuera, con su
motivo:

| Ticket | Por qué no encaja |
| :--- | :--- |
| `W2-AS-01` (Asturias) | `AsturiasGrossTax` recibe los cuatro mínimos autonómicos y publica el total: el mínimo se integra en el cierre y no hay `*MinimumAllocation`. |
| `W2-M-01` (Madrid) | No tiene `*MinimumAllocation`; sus salidas son `general_base_regional_gross_tax` y `general_average_tax_rate`, sin prefijo `regional_`. |
| `W2-MU-01` (Murcia) | `MurciaGeneralScale` no recibe el mínimo autonómico y `MurciaSavingsScale` no publica la tabla del ahorro. |
| `W2-CV-01`, `W2-LR-01` | Escala con internos propios (`scale_base`, `full_scale_gross_tax`, `minimum_scale_gross_tax`) en lugar de los dos de la plantilla. |
| `W2-AR-14` | Cierre que recibe las dos cuotas íntegras como entrada y no llama al sub-*scope* de la escala. |
| `W2-EX-16` | Cierre que no publica el ajuste del art. 56.3 y recibe las cuotas íntegras. |
| `W2-AS-20` | Cierre que exige los cuatro mínimos regionales por separado. |
| `W2-CA-18` | Cierre con las deducciones de vivienda en dos listas y la cuota íntegra total como salida añadida. |
| `W2-CV-24` | Cierre con la deducción por dos o más descendientes dentro del propio *scope*. |
| `W2-LR-16`, `W2-M-18`, `W2-MU-18` | Cierre con `total_regional_deductions` en `money` (en vez de `list of money`), internos propios y el ajuste del art. 56.3 publicado desde otro sitio. |

Todos son ampliaciones de la plantilla, no defectos del ticket: con una variante por familia
(§5, puntos 3 y 4) pasarían a generarse.

### 4.3 Doce mínimos fuera de la plantilla

Ocho tickets declaran el mínimo en dos o tres *scope* sueltos y no en los cinco de la plantilla:
`W2-AS-02`, `W2-AS-03`, `W2-AS-04`, `W2-M-02`, `W2-M-03`, `W2-M-04`, `W2-CT-02` y `W2-LR-02`. La
plantilla `minimum` solo acepta la forma completa y solo Galicia la tiene entera en un ticket.

Los otros cuatro fallan por motivos distintos, todos accionables:

- **`W2-AN-02` (Andalucía):** el artículo es idéntico al gallego y las 16 cuantías se leen sin
  problema, pero el fragmento declara **10** en `fixed_amounts`. No se pueden emparejar una a una, así
  que el ticket es `custom` hasta que el Planner declare las 16 (o un mapa con el papel de cada una).
  Es la única discrepancia entre el fragmento y el BOE que ha detectado el generador.
- **`W2-CA-02` (Canarias):** cinco *scope* correctos, pero con internos propios (`over_65_increase`,
  `over_75_increase`, `taxpayer_disability_allowance`…) y la entrada de discapacidad renombrada.
- **`W2-CL-02` y `W2-CV-02`:** citan el mínimo con **cuatro** entradas de `source_lines`
  (`minimo_contribuyente`, `minimo_descendientes`, …), una por bloque. La plantilla necesita un único
  artículo con la estructura numerada: es una forma de citar, no una regla distinta, y basta con que el
  Planner añada una entrada con el rango completo.
- **`W2-IB-02` (Illes Balears):** el precepto no fija cuantías, **incrementa las estatales en un 10 %**
  («Se incrementan en un 10 % los importes correspondientes a los mínimos…»). Es otra regla, no otra
  tabla: la escribe un Coder.

### 4.4 Tres tablas del BOE que no se pueden verificar

- **`W2-CL-01` (Castilla y León):** el texto fijado trae `| 53.407,20 | 7.518,83 | En adelante | 21,5» |`.
  Ese `»` suelto es una errata del BOE consolidado. El generador se detiene con
  `importe ilegible: «21,5»»` en vez de interpretarlo como 21,5 % y seguir. Con la errata corregida o
  citada, el ticket pasa a generable.
- **`W2-CT-01` (Cataluña):** las `source_lines` de `escala_ahorro_art_76` apuntan a las líneas
  2679-2697 de la LIRPF, que **empiezan después de la tabla** (la tabla está en 2668-2678). El
  generador no encuentra tabla y no la busca por su cuenta en otro sitio: la cita hay que recongelarla.
- **`W2-IB-01` (Illes Balears):** el ticket solo cita una fuente (`escala`) y no la del ahorro
  (art. 76 LIRPF), que la plantilla necesita.

### 4.5 Lo que la plantilla no hace

- **No escribe los tests** (ni del Coder ni del Oracle). El Oracle sigue siendo obligatorio: los tests
  del generador salen del mismo JSON que el código, así que por sí solos no prueban nada.
- **La prosa es de plantilla.** El texto legal va copiado byte a byte y las notas de modelado son las
  del repo, pero el análisis por módulo que escriben los Coders (por qué este precepto se lee así) no
  se genera.
- **No cablea nada:** no toca `clerk.toml`, `docs/COVERAGE.md` ni `SYMBOLS_INDEX.md`. Eso lo sigue
  haciendo `wire_wave2.py`.
- **No compila el 100 % de lo que genera:** los tres cierres de §3 dependen de una escala que hoy no
  es generable.

## 5. Qué haría falta para subir el ahorro

Por orden de rentabilidad medida:

1. **Campo `deduction_pattern` en el esquema del fragmento y en el prompt del Planner.** Desbloquea
   hasta 202 tickets, los que hoy son el 82 % del trabajo de la 2B.
2. **Recongelar cuatro citas:** `W2-CL-01` (errata del BOE), `W2-CT-01` (rango que no incluye la
   tabla), `W2-IB-01` (falta la fuente del art. 76) y `W2-AN-02` (`fixed_amounts` incompleto). Son 4
   tickets que ya tienen todo lo demás y hoy se pierden por la cita, no por la regla.
3. **Plantilla `minimum` por *scope* suelto** (contribuyente / descendientes / ascendientes /
   discapacidad) para Asturias, Madrid, Cataluña y La Rioja: 8 tickets más, a cambio de escribir 4
   sub-plantillas y aceptar que la de Illes Balears (el +10 % sobre el mínimo estatal) sigue siendo
   manual.
4. **Plantilla `settlement` con las cuotas íntegras como entrada** (Aragón, Comunidad Valenciana, La
   Rioja, Extremadura): 4 tickets.

Con 1 a 4 el techo teórico pasa de 15 a unos 230 tickets de los 246. Sin el punto 1, el techo es 28.

## 6. Veredicto

**El generador funciona y su ahorro es real, pero menor de lo que sugiere el tamaño de la Oleada 2B:
15 de 246 tickets (9 de los 164 de la 2B) salen sin Coder.**

Lo que sí queda demostrado:

- Las tres plantillas que genera producen código que **compila** (`clerk typecheck` con 12 módulos) y
  que **pasa los tests ya auditados**: 423/423 en intérprete y en el backend OCaml, con el texto legal
  intacto según `check_legal_text.py`. El generador reproduce Galicia entera y la escala de Andalucía
  al céntimo, que es la condición que `PLAN.md` pone a cualquier automatización de la Oleada 2.
- La verificación de las tablas (cierre al céntimo tramo a tramo) y el contraste de las cuantías con
  `fixed_amounts` convierten dos posibles fuentes de error silencioso en errores explícitos. En esta
  pasada han cazado una errata del BOE, una cita incompleta, una fuente que faltaba y un
  `fixed_amounts` que no cubre el artículo.
- El fail-fast no es teórico: los 231 `custom` llevan su motivo escrito y son accionables (§5).

Lo que no conviene vender:

- El 82 % de la 2B son deducciones y siguen necesitando un Coder hasta que el Planner declare el
  patrón. Sin ese cambio, este generador ahorra ~2.000 líneas de código de escala y cierre por oleada,
  no una fracción apreciable del trabajo total.
- Madrid no se reproduce con las plantillas actuales: su interfaz no es la canónica. El criterio de
  `PLAN.md` («reproduce Galicia **y Madrid**») se cumple con Galicia y con la escala de Andalucía; para
  Madrid harían falta las variantes de §4.2.
- El generador no sustituye al Oracle: los módulos generados hay que seguir contrastándolos con el
  texto del BOE por un agente que no haya visto el código.
