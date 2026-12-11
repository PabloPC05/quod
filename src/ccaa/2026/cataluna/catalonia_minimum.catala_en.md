> Module Catalonia_minimum
> Using Fiscal_types

# W2-CT-02 — Mínimo personal y familiar autonómico: cuantía general del contribuyente (art. 611-2)

Mínimo personal y familiar del gravamen autonómico catalán. Cataluña solo aprueba la cuantía
general del mínimo del contribuyente (art. 611-2 del Decreto Legislativo 1/2024), así que este
módulo fija ese importe, le suma los aumentos por edad del art. 57.2 LIRPF —que la ley catalana no
ha modificado— y, en el segundo `scope`, compone el mínimo personal y familiar del art. 56.3 LIRPF
con los mínimos estatales por descendientes, ascendientes y discapacidad que publica
`Minimo_personal` (W1-11). La diferencia con el mínimo estatal y su reparto entre las bases
general y del ahorro son del ticket de cierre `W2-CT-13`.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 246 a 248, y de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (norma `LIRPF_35_2006`),
líneas 2112 a 2116 para el art. 57. Se omite la nota `<small>` de consolidación del art. 57, que
no forma parte del texto articulado. El art. 611-2 tiene la redacción de origen del Decreto
Legislativo 1/2024 y es idéntico en la instantánea `pre2027` de la comunidad.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **La comunidad sustituye una cuantía, no el supuesto.** El art. 611-2 fija el importe del
   mínimo del contribuyente «con carácter general» y no toca los aumentos por edad: el párrafo
   segundo del art. 57.2 LIRPF sigue rigiendo sin cambios, con sus 1.150 euros y sus 1.400 euros
   adicionales, y el segundo aumento se acumula sobre el primero (ADR 004 §4, regla general de que
   la Comunidad solo desplaza lo que aprueba). El Manual práctico de Renta 2025 confirma la
   lectura: el cuadro de mínimos de Cataluña es «igual que los mínimos estatales» (ADR 005 §11).
2. **La edad se computa a la fecha de devengo.** El art. 61.3.ª LIRPF ancla las circunstancias
   personales y familiares —y el mínimo del art. 57 es una de ellas— en la fecha de devengo, así
   que el `scope` recibe las dos fechas y calcula la edad cumplida con
   `Fiscal_types.CompletedAge` (ADR 001 y ADR 003 §1.3). El llamador aporta fechas, no edades, y
   `accrual_date` es la que publica `Fiscal_types.TaxPeriod.accrual_date`.
3. **«Edad superior a 65 años» y «superior a 75 años» son 65 y 75 años cumplidos o más.** Los dos
   umbrales se modelan con `>=` sobre la edad cumplida (ADR 002, integrado en ADR 003 §1.3): quien
   cumple 65 el propio día del devengo ya tiene el aumento. El aniversario se recorta al último día
   del mes cuando el día de nacimiento no existe en el año de referencia, de modo que un nacido el
   29 de febrero cumple en años no bisiestos el 28 de febrero.
4. **Los dos aumentos se encadenan, no se hermanan** (ADR 003 §4.3). Con 75 años o más se cumplen
   a la vez la condición de los 65 y la de los 75, de modo que la regla general del aumento es
   `$0`, la primera excepción es la de los 65 y la de los 75 es excepción de la anterior: el
   aumento de los 75 años es «adicional» y se acumula, nunca sustituye. La cuantía general del
   art. 611-2 no es objeto de ninguna excepción —la ley catalana no aprueba otra para el mínimo
   del contribuyente— y por eso es una definición sin `label`.
5. **Los mínimos de los arts. 58, 59 y 60 LIRPF son los estatales.** El art. 56.3 LIRPF forma el
   mínimo personal y familiar con los arts. 57, 58, 59 y 60 «incrementados o disminuidos … en los
   importes que … hayan sido aprobados por la Comunidad Autónoma», y Cataluña no aprueba importe
   propio alguno para descendientes, ascendientes ni discapacidad. Esos tres importes entran como
   `input` ya depurados y prorrateados por `Minimo_personal` (W1-11) y este módulo no reclasifica a
   nadie ni vuelve a prorratear (AGENTS.md §1.3 y ADR 003 §4.4). La sustitución del art. 61.4.ª
   LIRPF para el descendiente o ascendiente fallecido (ADR 004 §4) llega hecha por la misma vía.
6. **Sin cadena que redondear (ADR 003 §3.c.2).** El mínimo del contribuyente y el aumento por edad
   son dos importes legales en `money` y su suma es la suma de dos importes ya redondeados al
   céntimo; el mínimo personal y familiar del art. 56.3 es la suma de cuatro importes legales, tres
   de ellos recibidos del llamador. No hay producto ni división que arrastrar en `decimal`, así que
   la conversión única del ADR 003 §3.d.1 no tiene aquí ningún paso donde aplicarse.
7. **Sin prorrateo en este ticket.** El mínimo del contribuyente no se prorratea (art. 61.1.ª
   LIRPF) y los mínimos por descendientes, ascendientes y discapacidad llegan ya prorrateados por
   `Minimo_personal` entre los contribuyentes con derecho a cada persona.
8. **El ajuste del art. 56.3 lo publica el cierre.** Como la cuantía general catalana coincide con
   la estatal (5.550 euros) y los aumentos por edad también, la diferencia entre este mínimo y
   `state_personal_and_family_allowance` es `$0` mientras no haya una reforma que separe las dos
   cuantías; el cálculo del ajuste es de `Catalonia_tax_liability` (W2-CT-13).

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, huella
`23c9cf332a77d8f95fc7b3c0660d945732bb91c64118f831e8ef528b58e9a68d`). No se modifica sin pasar por
el Planner, y el Coder la reproduce completa y sin cambios.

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

## Artículo 611-2 del Decreto Legislativo 1/2024. Mínimo del contribuyente

El importe del mínimo personal del contribuyente es, con carácter general, de 5.550 euros anuales.

La cuantía es la misma que la del art. 57.1 LIRPF transcrito abajo: Cataluña no se separa del
mínimo estatal en 2026 y el valor entra como literal en el bloque `catala`, no como dato del
llamador (`AGENTS.md` §1.1 y nota 8 del módulo).

## Artículo 57 de la Ley 35/2006 (LIRPF). Mínimo del contribuyente

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

2\. Cuando el contribuyente tenga una edad superior a 65 años, el mínimo se aumentará en 1.150 euros anuales. Si la edad es superior a 75 años, el mínimo se aumentará adicionalmente en 1.400 euros anuales.

Los dos aumentos del apartado 2 son importes que la ley estatal no ha cedido a la comunidad —la
Ley 22/2009 solo permite a la comunidad aprobar «importes» de los mínimos de los arts. 57 a 60— y
Cataluña no los ha ejercido: se aplican tal cual sobre la cuantía general del art. 611-2 (nota 1).
Con 75 años o más la suma es 5.550 + 1.150 + 1.400 = 8.100 euros anuales (nota 4).

## Mínimo personal y familiar autonómico del art. 56.3 LIRPF

El art. 56.3 LIRPF forma el mínimo con los arts. 57, 58, 59 y 60 «incrementados o disminuidos a
efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la
Ley 22/2009 …, hayan sido aprobados por la Comunidad Autónoma». Cataluña aprueba solo el importe
del art. 611-2, así que los otros tres sumandos son los estatales y llegan del llamador ya
depurados y prorrateados (nota 5). El `scope` no comprueba su importe ni su procedencia: un mínimo
por descendientes entregado sin prorratear es un error de quien llama (ADR 003 §4.4).

```catala
scope CataloniaTaxpayerAllowance:
  # Art. 61.3.ª LIRPF: las circunstancias personales y familiares —y el mínimo del
  # contribuyente es una de ellas— se determinan a la fecha de devengo del Impuesto.
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 611-2: «El importe del mínimo personal del contribuyente es, con carácter general,
  # de 5.550 euros anuales». La ley catalana no aprueba ninguna otra cuantía para este
  # mínimo, así que la definición no tiene excepción y no lleva `label` (nota 4).
  definition regional_general_taxpayer_allowance equals $5,550

  # Art. 57.2 LIRPF: sin edad superior a 65 años no hay aumento. Es la regla general de la
  # cadena del aumento por edad.
  label no_age_increase_art_57_2
  definition taxpayer_age_increase equals $0

  # Art. 57.2 LIRPF, primer inciso: «Cuando el contribuyente tenga una edad superior a 65
  # años, el mínimo se aumentará en 1.150 euros anuales». «Superior a 65 años» son 65 años
  # cumplidos o más (ADR 002 y ADR 003 §1.3).
  label over_65_increase_art_57_2
  exception no_age_increase_art_57_2
  definition taxpayer_age_increase
  under condition taxpayer_age >= 65
  consequence equals $1,150

  # Art. 57.2 LIRPF, segundo inciso: «Si la edad es superior a 75 años, el mínimo se
  # aumentará adicionalmente en 1.400 euros anuales». El aumento es adicional: se acumula
  # sobre los 1.150 euros de los 65 años, no los sustituye (nota 4).
  label over_75_additional_increase_art_57_2
  exception over_65_increase_art_57_2
  definition taxpayer_age_increase
  under condition taxpayer_age >= 75
  consequence equals $1,150 + $1,400

  # Art. 611-2 con los aumentos del art. 57.2 LIRPF: dos importes legales en `money` ya
  # redondeados al céntimo, sin cadena que arrastrar (nota 6).
  definition regional_taxpayer_personal_allowance equals
    regional_general_taxpayer_allowance + taxpayer_age_increase
```

```catala
scope CataloniaPersonalAndFamilyAllowance:
  # Art. 56.3 LIRPF: el mínimo personal y familiar es el resultado de sumar el mínimo del
  # contribuyente y los mínimos por descendientes, ascendientes y discapacidad. Son cuatro
  # importes legales en `money` ya redondeados —los tres estatales llegan depurados y
  # prorrateados por Minimo_personal—, así que la suma no redondea nada (nota 6).
  definition regional_personal_and_family_allowance equals
    regional_taxpayer_personal_allowance
    + state_descendants_allowance
    + state_ascendants_allowance
    + state_disability_allowance
```
