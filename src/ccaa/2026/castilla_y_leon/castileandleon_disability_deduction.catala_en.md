> Module CastileAndLeon_disability_deduction
> Using Fiscal_types

# W2-CL-08 — Deducción por discapacidad del contribuyente (art. 6) y límite de renta (art. 10.1)

La deducción del art. 6 del Decreto Legislativo 1/2013 de Castilla y León: la cuantía de 300 euros de
la letra a) en sus dos supuestos alternativos —menos de 65 años con un grado del 65 % o más, o 65
años o más con un grado del 33 % o más— y la cuantía de 656 euros de la letra b), que sustituye a la
anterior cuando el grado alcanza también el 65 % a partir de esa edad. El `scope` publica además si
se cumple el límite de renta del art. 10.1, que el propio precepto no exceptúa para esta deducción, y
la cuantía que corresponde a la declaración del contribuyente. La aplicación a la cuota líquida
autonómica y la suma con el resto de deducciones de la comunidad son del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (norma
`CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 296 a 302 para el art. 6, 474 para el límite de
renta del art. 10.1 y 482 para el baremo del grado de discapacidad del art. 10.2.c). Se omiten las
notas `<small>` de consolidación (historial de reformas), que no forman parte del texto articulado
(`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Las dos letras del art. 6 se encadenan con `label`/`exception` en el orden que fija el texto.** La
   letra b) dice expresamente «La deducción de la letra anterior será de 656 euros», de modo que
   sustituye a la letra a) y no se suma a ella: es una excepción de la letra a) y no un supuesto
   hermano. La letra a) contiene a su vez dos hipótesis unidas por «o» —edad por debajo de los 65 con
   grado del 65 %, o edad de 65 en adelante con grado del 33 %— que se modelan como dos escalones del
   mismo importe y que no pueden cumplirse a la vez (ADR 003 §4.3). Ninguna condición es negativa y
   no hay `Conflict` que silenciar (`AGENTS.md` §1.2).
2. **Los dos umbrales de grado se resuelven con los constructores de `Fiscal_types.DisabilityLevel`
   y no con comparaciones sobre un número.** «Igual o superior al 33 %» es `Between33And65` o
   `AtLeast65`; «igual o superior al 65 %» es `AtLeast65` (ADR 003 §1.1). El grado llega ya
   determinado por el llamador contra el baremo del art. 10.2.c), que remite a la Seguridad Social y
   no está en `sources/` (ADR 003 §4.2): el módulo no lo calcula ni lo reinterpreta. `None` no
   alcanza ningún umbral.
3. **La edad se mide a la fecha de devengo** (art. 61.3.ª LIRPF) con `Fiscal_types.CompletedAge`:
   «menos de 65 años de edad» es `completed_age < 65` e «igual o superior a 65 años» es
   `completed_age >= 65` (ADR 002 y ADR 003 §1.3), de modo que quien cumple los 65 el mismo día del
   devengo ya está en el segundo lado. El aniversario del 29 de febrero se recorta al 28 en los años
   no bisiestos, como en el resto de la flota.
4. **El requisito de residencia es del llamador y se modela como condición positiva del derecho, no
   como excepción oculta.** El párrafo primero del art. 6 exige que el contribuyente «no sea usuario
   de residencias públicas o concertadas de la Comunidad»; el módulo lo recibe como hecho acreditado
   (`public_or_concerted_residence_user`) y el requisito completo —grado acreditado y no ser usuario
   de esas residencias— se publica como `requirements_met`. La negación se escribe con `not (…)` y
   paréntesis, y no silencia ningún conflicto.
5. **El límite de renta del art. 10.1 sí se aplica a esta deducción.** El precepto excluye de su
   ámbito «las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9
   [letras f) y g)]»: el art. 6 no está en esa lista, así que la deducción por discapacidad deja de
   aplicarse cuando la base imponible total menos el mínimo personal y familiar «supere la cuantía de
   18.900 euros en tributación individual o 31.500 euros … en el caso de tributación conjunta».
   «Supere» es `>` (ADR 003 §1.1), de modo que el importe exactamente igual al umbral todavía cumple
   el límite y el céntimo siguiente ya no. La base imponible total es la suma de la general y la del
   ahorro, y el mínimo personal y familiar es el estatal, que es el que la letra nombra; las dos bases
   pueden ser negativas —los arts. 48.a y 50.3 LIRPF conservan el signo— y el módulo no las acota en
   `$0` porque la ley no lo manda para una base (ADR 003 §4.1).
6. **Cero operaciones aritméticas sobre importes.** La salida es una de las dos cuantías legales
   —300,00 o 656,00 euros— o `$0.00`: no hay producto, prorrateo ni porcentaje que redondear, así que
   la regla del redondeo único (ADR 003 §3.d.1) se cumple por construcción. El suelo en `$0` es
   estructural y queda escrito en la regla general de la cadena, que es el único resultado posible
   cuando falta el grado, cuando el contribuyente es usuario de una residencia pública o concertada y
   cuando el art. 10.1 deja la deducción sin efecto (ADR 003 §4.1).
7. **La deducción es por contribuyente y no se prorratea.** El art. 6 cuantifica la deducción «Los
   contribuyentes que estén afectados…» y el art. 10.3.a) reparte solo las deducciones de los
   artículos 3 a 5, entre los que no está el art. 6; el `scope` no recibe ningún número de
   contribuyentes con derecho.

## Texto literal

### Artículo 6. Deducción por discapacidad.

Los contribuyentes que estén afectados por un grado de discapacidad y no sean usuarios de residencias públicas o concertadas de la Comunidad podrán deducirse:

a) 300 euros, si tienen menos de 65 años de edad y su grado de discapacidad es igual o superior al 65 % o, si tienen una edad igual o superior a 65 años, su grado de discapacidad es igual o superior al 33 %.

b) La deducción de la letra anterior será de 656 euros cuando, si tienen una edad igual o superior a 65 años, su grado de discapacidad es igual o superior al 65 %.

### Artículo 10. Normas comunes en la aplicación de las deducciones. Apartado 1.

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

### Artículo 10. Apartado 2. Grado de discapacidad.

c) El grado de discapacidad será el determinado conforme al baremo al que se refiere el artículo 148 del texto refundido de la Ley General de la Seguridad Social, aprobado por el Decreto Legislativo 1/1994, de 20 de junio o normativa que la sustituya. Igualmente, se considerará acreditado un grado de discapacidad igual o superior al 65 por 100 cuando se trate de discapacitados cuya incapacidad sea declarada judicialmente, aunque no se alcance dicho grado.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-08`, huella `66d72fd5d44b604ddb67c29f159aecef92c490cb4f45de5200c790a7aa5885dd`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonDisabilityDeduction:
  # Art. 6: contribuyentes afectados por un grado de discapacidad que no sean usuarios de
  # residencias públicas o concertadas de la Comunidad de Castilla y León.
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input public_or_concerted_residence_user content boolean
  # Art. 6.a) y b) y art. 61.3.ª LIRPF: la edad se determina a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal taxpayer_age content integer
  internal income_limit_met content boolean
  internal requirements_met content boolean
  output disability_deduction content money
```

## Implementación

```catala
scope CastileAndLeonDisabilityDeduction:
  # Art. 61.3.ª LIRPF: la determinación de las circunstancias personales y familiares se realiza
  # atendiendo a la situación existente en la fecha de devengo del Impuesto. La edad cumplida sale
  # de `Fiscal_types.CompletedAge`, que es la única fuente de verdad del cómputo (ADR 001 y ADR 003
  # §1.3): `birth_date` es la del contribuyente y `reference_date`, la del devengo.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 6, párrafo primero: el derecho exige estar «afectados por un grado de discapacidad» —es
  # decir, un grado acreditado distinto de `None`— y no ser usuario de las residencias públicas o
  # concertadas de la Comunidad (decisión 4). El grado llega ya determinado contra el baremo del
  # art. 10.2.c) y el requisito de residencia es un hecho acreditado del llamador (ADR 003 §4.2).
  definition requirements_met equals
    taxpayer_disability_level != None
    and not (public_or_concerted_residence_user)

  # Art. 10.1: «no serán de aplicación a los contribuyentes cuya base imponible total, menos el
  # mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500
  # euros en el caso de tributación conjunta». La base imponible total es la suma de la general y la
  # del ahorro, y «supere» es `>` (ADR 003 §1.1), así que el límite se cumple hasta el importe exacto
  # del umbral incluido. La comparación es entre importes en `money` y no recorta ninguna base
  # negativa (arts. 48.a y 50.3 LIRPF; decisión 5 y ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Joint
    then (general_tax_base + savings_tax_base
          - state_personal_and_family_allowance) <= $31,500.00
    else (general_tax_base + savings_tax_base
          - state_personal_and_family_allowance) <= $18,900.00

  # Art. 6, párrafo primero, y art. 10.1: la regla general de la cadena no concede nada. Es el
  # resultado de quien no acredita ningún grado de discapacidad, de quien es usuario de una
  # residencia pública o concertada y el de quien supera el límite de renta del art. 10.1, que este
  # precepto no exceptúa para el art. 6 (decisiones 4 y 5). Deja escrito el suelo en `$0` de toda la
  # deducción (ADR 003 §4.1): una minoración en cuota nunca es negativa.
  label no_deduction_art_6
  definition disability_deduction equals $0.00

  # Art. 6.a), primera hipótesis: «300 euros, si tienen menos de 65 años de edad y su grado de
  # discapacidad es igual o superior al 65 %». «Menos de 65 años» es `completed_age < 65` y el grado
  # del 65 % es el constructor `AtLeast65` (ADR 002, ADR 003 §1.1 y §1.3).
  label amount_under_65_art_6_a
  exception no_deduction_art_6
  definition disability_deduction
  under condition requirements_met
              and income_limit_met
              and taxpayer_age < 65
              and taxpayer_disability_level = AtLeast65
  consequence equals $300.00

  # Art. 6.a), segunda hipótesis: «o, si tienen una edad igual o superior a 65 años, su grado de
  # discapacidad es igual o superior al 33 %». El 33 % abarca los dos grados acreditados
  # —`Between33And65` y `AtLeast65`— y `None` queda fuera (decisión 2). Es un escalón del mismo
  # importe que el anterior, en el orden que sigue el texto de la letra a).
  label amount_from_65_art_6_a
  exception amount_under_65_art_6_a
  definition disability_deduction
  under condition requirements_met
              and income_limit_met
              and taxpayer_age >= 65
              and (taxpayer_disability_level = Between33And65
                   or taxpayer_disability_level = AtLeast65)
  consequence equals $300.00

  # Art. 6.b): «La deducción de la letra anterior será de 656 euros cuando, si tienen una edad igual
  # o superior a 65 años, su grado de discapacidad es igual o superior al 65 %». «Será de» sustituye
  # la cuantía de la letra a) en el supuesto que solapa con ella —65 años o más y grado del 65 % o
  # más—, y por eso es la excepción de ese escalón y no un supuesto hermano (decisión 1 y ADR 003
  # §4.3).
  label amount_from_65_with_65_percent_art_6_b
  exception amount_from_65_art_6_a
  definition disability_deduction
  under condition requirements_met
              and income_limit_met
              and taxpayer_age >= 65
              and taxpayer_disability_level = AtLeast65
  consequence equals $656.00
```
