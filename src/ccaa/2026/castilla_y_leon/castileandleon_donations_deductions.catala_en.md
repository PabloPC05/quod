> Module CastileAndLeon_donations_deductions
> Using Fiscal_types

# W2-CL-13 — Deducciones por donaciones a espacios naturales, a fundaciones de Castilla y León y para el fomento de la investigación

Deducciones de la cuota íntegra autonómica de Castilla y León por donaciones: el 15 % de las
cantidades donadas para la recuperación, conservación o mejora de espacios naturales y lugares de la
Red Natura 2000 a favor de las administraciones públicas y de sus entidades dependientes (art.
9.d)), el 15 % de las cantidades donadas a fundaciones inscritas en el Registro de Fundaciones de
Castilla y León con fines culturales, asistenciales o ecológicos (art. 9.e)) y el 15 % de las
cantidades donadas a las universidades públicas de la Comunidad y a las fundaciones e instituciones
de investigación, desarrollo e innovación para proyectos desarrollados en Castilla y León (art.
9.f)). El límite de renta del art. 10.1 alcanza a las letras d) y e) y no a la f), que el propio
párrafo exceptúa. La aplicación a la cuota líquida autonómica, el reparto entre contribuyentes del
art. 10.3.a) y el límite conjunto del art. 10.3.b) son de los tickets de cierre de la comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 426 y 428 para el título y el párrafo primero
del art. 9, 446, 448 y 450 para sus letras d), e) y f), 474 para el límite de renta del art. 10.1,
492 para la base imponible total del art. 10.2.h), 502 para el límite conjunto del art. 10.3.b) y
512 para la justificación documental del art. 10.4.b). Se omiten las cuatro notas `<small>` de
consolidación del art. 9, que son historial de reformas y no texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **El 15 % es un producto único sobre la donación, con un solo redondeo.** El párrafo primero del
   art. 9 fija el tipo —«Los contribuyentes podrán deducirse el 15 % de las siguientes cantidades»—
   y cada letra fija su base: el importe donado, ya calificado por el llamador. La cadena se
   arrastra en `decimal` y se convierte a `money` una sola vez con `$1.00 * ((decimal of donación)
   * 15%)`, que es el patrón que la nota de redondeo del ticket fija (ADR 003 §3.c.1 y §3.d.1). No
   hay ningún importe intermedio que la ley nombre, de modo que no se encadena un segundo producto.
2. **El límite del art. 10.1 se mide sobre la base imponible total del art. 10.2.h) menos el mínimo
   personal y familiar, y se cumple cuando no la supera.** El precepto dice «no serán de aplicación a
   los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la
   cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación
   conjunta»: el art. 10.2.h) define la base imponible total como «la base imponible general más la
   base imponible del ahorro», y el operador es `<=` porque el supuesto de exclusión es *superar* la
   cuantía (ADR 003 §1.2). La suma y la resta son exactas: las tres magnitudes son importes legales
   en `money` (ADR 003 §3.b). Una base imponible general negativa se conserva con su signo (arts.
   48.a y 50.3 LIRPF, ADR 003 §4.1) y hace que el límite se cumpla con más holgura.
3. **La letra f) no está sujeta al límite de renta.** El art. 10.1 exceptúa expresamente «artículo 9
   [letras f) y g)]», de modo que la deducción por donaciones a universidades públicas e
   instituciones de investigación se aplica cualquiera que sea la base imponible; por eso su `scope`
   no recibe ni las bases ni el mínimo personal y familiar. Es la nota del backlog y lo que confirma
   el Manual de Renta 2025 al no publicar comprobación de bases en su página del fomento de la
   investigación (duda D-8).
4. **Requisito acreditado y límite de renta se conjuntan en una sola condición positiva.** El art.
   10.4.b) exige, para las letras c), d) y e), «la justificación documental a que se refiere la Ley
   49/2002», que es un hecho del expediente del contribuyente y no un importe (ADR 003 §4.2);
   `requirements_met` es la conjunción de ese hecho con el límite del art. 10.1. Sin derecho, la
   regla general devuelve 0,00 y el derecho es la única `exception`, encadenada con `label`
   (AGENTS.md §1.2 y ADR 003 §4.3): no hay condición negativa que silencie un `Conflict`.
5. **La calificación de la entidad y el destino de la donación son datos del llamador.** Que el
   espacio natural esté integrado en la Red Natura 2000 y en el territorio de Castilla y León y que
   la donación se haga a favor de las administraciones públicas o de sus entidades dependientes (art.
   9.d)); que la fundación esté inscrita en el Registro de Fundaciones de Castilla y León y prevea en
   sus estatutos actividades culturales, asistenciales o ecológicas (art. 9.e)); y que la donación se
   destine a una universidad pública de la Comunidad o a una fundación o institución cuya actividad
   principal sea la investigación, el desarrollo y la innovación, para financiar proyectos
   desarrollados en Castilla y León (art. 9.f)) son condiciones del expediente, no importes: entran
   en `donation_requirements_met` y el módulo no las recalcula (ADR 003 §4.2).
6. **Estos `scope` no dividen ni prorratean.** El prorrateo del art. 10.3.a) alcanza a «las
   deducciones establecidas en los artículos 3 a 5» y no a las del art. 9, así que no hay divisor
   que proteger con `Integer.max of (…, 1)` (`zero_divisor_fields` está vacío en el ticket y la
   clase `zero_divisor` no se declara). Tampoco hay porcentaje que prorratee ni fracción que acotar
   en `[0, 1]` (ADR 003 §3.e.2): el 15 % es un tipo, no una cuota de titularidad.
7. **Suelo en `$0` en cada deducción (ADR 003 §4.1).** Una donación negativa es un dato fuera de
   dominio del llamador (ADR 003 §4.4) y una deducción en cuota es una minoración que nunca vale
   menos que cero: la salida se acota con `Money.max of $0, (…)` y el recorte no toca las entradas.
8. **El límite conjunto del 10 % del art. 10.3.b) no se modela en estos `scope`.** La letra acota
   «la suma de las bases de las deducciones previstas en las letras a) a f) del artículo 9» contra
   «el 10 por 100 de la base liquidable del contribuyente»: es una cota agregada que necesita las
   bases de las seis letras y la base liquidable, y la `catala-metadata` congelada no recibe ninguna
   de las dos. El Planner lo declara en `global_caps` (duda D-9 del fragmento) y se reproduce aquí
   como texto fijado, sin cálculo.
9. **Ninguno de los apartados de ADR que nombran Castilla y León resuelve estas letras.** El ADR 006
   §9 decide cómo se compone el porcentaje del art. 4.4 sobre las cuantías del art. 4.1, que es otro
   precepto y otro ticket; el art. 9.d) a f) no tiene ambigüedad propia y se modela con la letra del
   BOE y las convenciones del ADR 003.

## Texto literal

### Artículo 9. Deducciones para la recuperación del patrimonio cultural y natural, por donaciones a fundaciones y para el fomento de la investigación, el desarrollo y la innovación y para el fomento de la movilidad sostenible.

Los contribuyentes podrán deducirse el 15 % de las siguientes cantidades:

d) Las cantidades donadas para la recuperación, conservación o mejora de espacios naturales y lugares integrados en la Red Natura 2000, ubicados en el territorio de Castilla y León cuando se realicen a favor de las administraciones públicas así como de las entidades o instituciones dependientes de las mismas.

e) Las cantidades donadas a fundaciones inscritas en el Registro de Fundaciones de Castilla y León, en cuyos estatutos se prevea, para el cumplimiento de sus fines, la realización de actividades culturales, asistenciales o ecológicas.

f) Las cantidades donadas a las Universidades públicas de la Comunidad y las cantidades donadas a las fundaciones y otras instituciones cuya actividad principal sea la investigación, el desarrollo y la innovación empresarial para la financiación de proyectos desarrollados en Castilla y León con alguna de estas finalidades.

### Artículo 10. Normas comunes en la aplicación de las deducciones. Apartado 1.

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

### Artículo 10. Apartado 2. Base imponible total.

h) La base imponible total es igual a la base imponible general más la base imponible del ahorro.

### Artículo 10. Apartado 3. Reglas de aplicación de las deducciones.

b) La suma de las bases de las deducciones previstas en las letras a) a f) del artículo 9 no podrá exceder del 10 por 100 de la base liquidable del contribuyente.

### Artículo 10. Apartado 4. Justificación documental.

b) El contribuyente que se aplique las deducciones reguladas en las letras c), d) y e) del artículo 9 deberá estar en posesión de la justificación documental a que se refiere la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de las Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-13`, huella `6644a72c98c2050bc6211853a48535ea0dea8136c51e8c156289281775289c94`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonNaturalSpaceDonationDeduction:
  # Art. 9.d): 15 % de las cantidades donadas para la recuperación, conservación o mejora de
  # espacios naturales y lugares integrados en la Red Natura 2000 a favor de las
  # administraciones públicas y de las entidades o instituciones dependientes de las mismas.
  input donated_amounts content money
  input donation_requirements_met content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output natural_space_donation_deduction content money

declaration scope CastileAndLeonFoundationDonationDeduction:
  # Art. 9.e): 15 % de las cantidades donadas a fundaciones inscritas en el Registro de
  # Fundaciones de Castilla y León en cuyos estatutos se prevea la realización de actividades
  # culturales, asistenciales o ecológicas.
  input donated_amounts content money
  # Art. 9.e) y art. 10.4.b): justificación documental conforme al art. 24 de la Ley 49/2002.
  input donation_requirements_met content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output foundation_donation_deduction content money

declaration scope CastileAndLeonResearchDonationDeduction:
  # Art. 9.f): 15 % de las cantidades donadas a las universidades públicas de la Comunidad y a
  # las fundaciones e instituciones cuya actividad principal sea la investigación, el
  # desarrollo y la innovación empresarial, para la financiación de proyectos desarrollados en
  # Castilla y León. El art. 10.1 excluye esta letra del límite de renta.
  input donated_amounts content money
  input donation_requirements_met content boolean
  internal coefficient content decimal
  output research_donation_deduction content money
```

## Implementación

```catala
scope CastileAndLeonNaturalSpaceDonationDeduction:
  # Art. 9, párrafo primero: «Los contribuyentes podrán deducirse el 15 % de las siguientes
  # cantidades». Es el tipo único de las tres letras del ticket (decisión 1).
  definition coefficient equals 15%

  # Art. 10.1 con la base imponible total del art. 10.2.h): «la base imponible total, menos el
  # mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o
  # 31.500 euros en el caso de tributación conjunta». Las tres magnitudes son importes legales en
  # `money`, de modo que la suma y la resta son exactas (ADR 003 §3.b); el límite se cumple cuando
  # no se supera la cuantía, es decir con `<=` (ADR 003 §1.2 y decisión 2). Una base negativa se
  # conserva con su signo (ADR 003 §4.1).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $18,900.00
    else (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $31,500.00

  # Art. 10.4.b) y art. 9.d): la justificación documental de la Ley 49/2002 es un hecho acreditado
  # del llamador, y el art. 10.1 añade su límite de renta; los dos se conjuntan con `and` en una
  # condición positiva (decisión 4).
  definition requirements_met equals donation_requirements_met and income_limit_met

  # Art. 9.d) con el art. 10.1: sin la justificación documental o con la base imponible total menos
  # el mínimo por encima de la cuantía, no hay deducción. Es la regla general del `scope`, y el
  # derecho es la única `exception` (AGENTS.md §1.2 y ADR 003 §4.3).
  label requirements_not_met_art_9_d
  definition natural_space_donation_deduction equals $0

  # Art. 9.d): el 15 % de las cantidades donadas para la recuperación, conservación o mejora de
  # espacios naturales y lugares de la Red Natura 2000 del territorio de Castilla y León a favor de
  # las administraciones públicas y de sus entidades dependientes (la calificación de la entidad es
  # del llamador, decisión 5). Un solo producto en `decimal` y una sola conversión a `money`
  # (ADR 003 §3.c.1 y §3.d.1); el suelo en `$0` deja escrito que la deducción nunca es negativa
  # (ADR 003 §4.1 y decisión 7).
  label natural_space_donation_deduction_art_9_d
  exception requirements_not_met_art_9_d
  definition natural_space_donation_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, ($1.00 * ((decimal of donated_amounts) * coefficient))

scope CastileAndLeonFoundationDonationDeduction:
  # Art. 9, párrafo primero: el mismo tipo del 15 % (decisión 1).
  definition coefficient equals 15%

  # Art. 10.1 con la base imponible total del art. 10.2.h): mismo límite de renta que la letra d),
  # porque la lista de excepciones del párrafo solo alcanza a las letras f) y g) (ADR 003 §1.2,
  # §3.b y decisión 2).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $18,900.00
    else (general_tax_base + savings_tax_base - state_personal_and_family_allowance) <= $31,500.00

  # Art. 10.4.b), que nombra expresamente la letra e): justificación documental de la Ley 49/2002,
  # más el límite de renta del art. 10.1 (decisión 4).
  definition requirements_met equals donation_requirements_met and income_limit_met

  # Art. 10.1: sin justificación documental o por encima del límite de renta no hay deducción. Regla
  # general del `scope` y derecho como única `exception` (AGENTS.md §1.2).
  label requirements_not_met_art_9_e
  definition foundation_donation_deduction equals $0

  # Art. 9.e): el 15 % de las cantidades donadas a fundaciones inscritas en el Registro de
  # Fundaciones de Castilla y León en cuyos estatutos se prevea la realización de actividades
  # culturales, asistenciales o ecológicas (condiciones del expediente en el llamador, decisión 5).
  # Un solo producto en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1) con suelo en
  # `$0` (ADR 003 §4.1).
  label foundation_donation_deduction_art_9_e
  exception requirements_not_met_art_9_e
  definition foundation_donation_deduction
  under condition requirements_met
  consequence equals
    Money.max of $0, ($1.00 * ((decimal of donated_amounts) * coefficient))

scope CastileAndLeonResearchDonationDeduction:
  # Art. 9, párrafo primero: el mismo tipo del 15 % (decisión 1).
  definition coefficient equals 15%

  # Art. 9.f) con el art. 10.1: la letra f) está exceptuada del límite de renta —«salvo […] artículo
  # 9 [letras f) y g)]»—, de modo que el `scope` no recibe bases ni mínimo personal y familiar
  # (decisión 3).
  label requirements_not_met_art_9_f
  definition research_donation_deduction equals $0

  # Art. 9.f): el 15 % de las cantidades donadas a las universidades públicas de la Comunidad y a
  # las fundaciones e instituciones cuya actividad principal sea la investigación, el desarrollo y
  # la innovación empresarial, para la financiación de proyectos desarrollados en Castilla y León
  # (condiciones del expediente en el llamador, decisión 5). Sin límite de renta, un solo producto
  # en `decimal` y una sola conversión a `money` (ADR 003 §3.d.1), con suelo en `$0` (§4.1).
  label research_donation_deduction_art_9_f
  exception requirements_not_met_art_9_f
  definition research_donation_deduction
  under condition donation_requirements_met
  consequence equals
    Money.max of $0, ($1.00 * ((decimal of donated_amounts) * coefficient))
```
