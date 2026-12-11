> Module CastileAndLeon_heritage_deductions
> Using Fiscal_types

# W2-CL-12 — Deducciones para la recuperación del patrimonio cultural y natural y por donaciones para su recuperación

Las tres primeras letras del art. 9 del Decreto Legislativo 1/2013 de Castilla y León: el 15 % de
las cantidades destinadas por los titulares de bienes inmuebles a su restauración, rehabilitación o
reparación (letra a), el 15 % de las cantidades destinadas por los titulares de bienes naturales en
espacios de la Red Natura 2000 (letra b) y el 15 % de las cantidades donadas para la rehabilitación
o conservación de bienes del patrimonio histórico o cultural a favor de las administraciones
públicas, la Iglesia Católica y las confesiones con acuerdos de cooperación y las fundaciones o
asociaciones del tercer guion (letra c). El límite de renta del art. 10.1 condiciona las tres. El
`scope` publica el importe que corresponde a la declaración; la aplicación a la cuota líquida
autonómica y el tope conjunto del art. 10.3.b) son del Integrador y del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 426 a 444 para el art. 9, 474 para el límite de
renta del art. 10.1 y 502 para el tope conjunto del art. 10.3.b). Se omiten las notas `<small>` de
consolidación del art. 9 (historial de reformas), que no forman parte del texto articulado
(`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Las letras a) y b) comparten tipo y base, y por eso un solo `scope`.** El párrafo primero del
   art. 9 fija «el 15 % de las siguientes cantidades» para todas las letras y las letras a) y b)
   describen dos clases de titular —de bienes inmuebles y de bienes naturales— cuyas cantidades
   destinadas a la misma finalidad —restauración, rehabilitación, reparación o recuperación— suman
   una sola base. La entrada `heritage_investment_amounts` recibe esa suma y el llamador entrega el
   importe que corresponda a uno u otro titular, sin duplicar el 15 %.
2. **Los dos requisitos de la letra a) llegan como dos booleanos y la letra b) usa los mismos.** El
   primer guion de la letra a) exige la inscripción en el Registro de Bienes de Interés Cultural de
   Castilla y León, la afectación por la declaración de Bien de Interés Cultural o la inclusión
   conforme a la Ley de Patrimonio Cultural de Castilla y León —con las condiciones del art. 61 del
   Real Decreto 111/1986—; el segundo guion exige la autorización de las obras por el órgano
   competente de la Comunidad, de la Administración del Estado o del Ayuntamiento. La letra b) sitúa
   el bien en un espacio natural o lugar de la Red Natura 2000 de Castilla y León, que es la
   condición equivalente a la declaración del primer guion, y exige que las actuaciones «hayan sido
   autorizadas o informadas favorablemente» por el órgano competente de la Comunidad, la misma
   condición del segundo. `requirements_met` es la conjunción de los dos booleanos y el llamador
   afirma en el primero la condición de sitio protegido que corresponda a la letra de que se trate
   (ADR 003 §4.2: los hechos acreditados entran ya determinados y el módulo no los comprueba).
3. **El límite de renta del art. 10.1 sí se aplica a estas tres letras.** La lista de excepciones
   del precepto —«salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8
   y artículo 9 [letras f) y g)]»— no incluye las letras a), b) ni c), así que los dos `scope`
   reciben las bases, el mínimo estatal y la modalidad.
4. **La base imponible total es general más ahorro, y el mínimo que se resta es el estatal.** El
   art. 10.2.h) define «la base imponible total es igual a la base imponible general más la base
   imponible del ahorro» y el art. 10.2.i) remite el mínimo personal y familiar al «establecido por
   la normativa estatal». «Supere» es `>` (ADR 003 §1.1), de modo que el derecho se conserva hasta el
   umbral incluido: `<=` 18.900 euros en tributación individual y `<=` 31.500 en conjunta.
5. **Los signos de las bases se conservan.** Una base imponible general negativa es un supuesto legal
   de los arts. 48.a) y 50.3 LIRPF: se suma con su signo, la diferencia baja y el límite se cumple
   igual. El ADR 003 §4.1 solo admite el suelo en `$0` en la deducción misma.
6. **Un solo redondeo y suelo en `$0` (ADR 003 §3.c.1, §3.d.1 y §4.1).** Cada deducción es un único
   producto —el 15 % de la base— compuesto en `decimal` y convertido a `money` una sola vez con
   `$1.00 * (…)`, que es donde se redondea al céntimo. El suelo impide que una cantidad negativa
   —dato fuera de dominio del llamador, ADR 003 §4.4— devuelva una deducción negativa.
7. **El tope del 10 % del art. 10.3.b) no se calcula aquí.** «La suma de las bases de las
   deducciones previstas en las letras a) a f) del artículo 9 no podrá exceder del 10 por 100 de la
   base liquidable del contribuyente» abarca las cinco deducciones de dos tickets (W2-CL-12 y
   W2-CL-13), y ninguno de los dos `scope` recibe la base liquidable ni las bases de las letras que
   no son suyas. El tope se declara en `global_caps` del fragmento de la comunidad y lo aplica el
   Integrador al componer el conjunto de deducciones autonómicas que entrega a W2-CL-15.
8. **La justificación documental del art. 10.4.b) es un hecho acreditado del llamador.** «El
   contribuyente que se aplique las deducciones reguladas en las letras c), d) y e) del artículo 9
   deberá estar en posesión de la justificación documental a que se refiere la Ley 49/2002»: el
   documento y sus requisitos son un dato del contrato, no una comprobación del módulo.

## Texto literal

### Artículo 9. Párrafo primero y letras a), b) y c).

###### Artículo 9. Deducciones para la recuperación del patrimonio cultural y natural, por donaciones a fundaciones y para el fomento de la investigación, el desarrollo y la innovación y para el fomento de la movilidad sostenible.

Los contribuyentes podrán deducirse el 15 % de las siguientes cantidades:

a) Las cantidades destinadas por los titulares de bienes inmuebles ubicados en Castilla y León a la restauración, rehabilitación o reparación de los mismos, siempre que concurran las siguientes condiciones:

– Que estén inscritos en el Registro de Bienes de Interés Cultural de Castilla y León o afectados por la declaración de Bien de Interés Cultural, o incluidos de acuerdo con la Ley de Patrimonio Cultural de Castilla y León, siendo necesario que los inmuebles reúnan las condiciones determinadas en el artículo 61 del Real Decreto 111/1986, de 10 de enero, de desarrollo parcial de la Ley de Patrimonio Histórico Español o las determinadas en la Ley de Patrimonio Cultural de Castilla y León.

– Que las obras de restauración, rehabilitación o reparación hayan sido autorizadas por el órgano competente de la Comunidad, de la Administración del Estado o, en su caso, por el Ayuntamiento correspondiente.

b) Las cantidades destinadas por los titulares de bienes naturales ubicados en espacios naturales y lugares integrados en la Red Natura 2000 sitos en el territorio de Castilla y León, siempre que estas actuaciones hayan sido autorizadas o informadas favorablemente por el órgano competente de la Comunidad.

c) Las cantidades donadas para la rehabilitación o conservación de bienes que se encuentren en el territorio de Castilla y León, que formen parte del Patrimonio Histórico Español, o del Patrimonio Cultural de Castilla y León y que estén inscritos en el Registro General de Bienes de Interés Cultural o incluidos en el Inventario General a que se refiere la Ley 16/1985, de Patrimonio Histórico Español o en los registros o inventarios equivalentes previstos en la Ley 12/2002, de 11 de julio, de Patrimonio Cultural de Castilla y León, cuando se realicen a favor de las siguientes entidades:

– Las administraciones públicas, así como las entidades e instituciones dependientes de las mismas.

– La Iglesia Católica y las iglesias, confesiones o comunidades religiosas que tengan acuerdos de cooperación con el Estado Español.

– Las fundaciones o asociaciones que, reuniendo los requisitos establecidos en la Ley 49/2002, de 23 de diciembre, de Régimen Fiscal de Entidades sin Fines Lucrativos y de los Incentivos Fiscales al Mecenazgo, incluyan entre sus fines específicos, la reparación, conservación o restauración del patrimonio histórico.

### Artículo 10. Normas comunes en la aplicación de las deducciones. Apartado 1.

1\. Las deducciones reguladas en este capítulo, salvo las previstas en los artículos 3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso de tributación conjunta.

### Artículo 10. Apartado 3. Reglas de aplicación de las deducciones. Letra b).

b) La suma de las bases de las deducciones previstas en las letras a) a f) del artículo 9 no podrá exceder del 10 por 100 de la base liquidable del contribuyente.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-12`, huella `65f0fb6b5ed9b7892acca1c742a9cf8f670b6655827f85028f05c491407df213`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonHeritageInvestmentDeduction:
  # Art. 9.a) y b): 15 % de las cantidades destinadas por los titulares de bienes inmuebles a
  # su restauración, rehabilitación o reparación, y por los titulares de bienes naturales a su
  # recuperación en espacios naturales y lugares de la Red Natura 2000.
  input heritage_investment_amounts content money
  # Art. 9.a) y b): inscripción en el Registro de Bienes de Interés Cultural o en el catálogo
  # equivalente y autorización o informe favorable del órgano competente. Son hechos
  # acreditados del llamador.
  input property_registered_or_declared content boolean
  input works_authorised_by_competent_body content boolean
  # Art. 10.1: límite de renta de la base imponible total menos el mínimo personal y familiar.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output heritage_investment_deduction content money

declaration scope CastileAndLeonHeritageDonationDeduction:
  # Art. 9.c): 15 % de las cantidades donadas para la rehabilitación o conservación de bienes
  # del patrimonio histórico o cultural a favor de las administraciones públicas, la Iglesia
  # Católica y las confesiones con acuerdos de cooperación y las fundaciones o asociaciones
  # del art. 9.c) tercer guion.
  input donated_amounts content money
  # Art. 9.c) y art. 10.4.b): justificación documental conforme al art. 24 de la Ley 49/2002.
  input donation_requirements_met content boolean
  # Art. 10.1: límite de renta.
  input general_tax_base content money
  input savings_tax_base content money
  input state_personal_and_family_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal requirements_met content boolean
  internal coefficient content decimal
  output heritage_donation_deduction content money
```

## Implementación

```catala
scope CastileAndLeonHeritageInvestmentDeduction:
  # Art. 9, párrafo primero: «Los contribuyentes podrán deducirse el 15 % de las siguientes
  # cantidades». Es un tipo único para las tres letras del ticket (decisión 1).
  definition coefficient equals 15%

  # Art. 9.a), primer y segundo guion, y art. 9.b): la inscripción o declaración del bien —en la
  # letra b), la integración del bien natural en un espacio natural o lugar de la Red Natura 2000—
  # y la autorización o informe favorable de las actuaciones son las dos condiciones del precepto y
  # se exigen juntas (decisión 2). El módulo no las comprueba: las recibe como hechos acreditados
  # del llamador (ADR 003 §4.2).
  definition requirements_met equals
    property_registered_or_declared and works_authorised_by_competent_body

  # Art. 10.1 con el art. 10.2.h) y el 10.2.i): «la base imponible total, menos el mínimo personal y
  # familiar, supere la cuantía de 18.900 euros en tributación individual o 31.500 euros en el caso
  # de tributación conjunta». La base imponible total es la general más la del ahorro y el mínimo es
  # el estatal. «Supere» es `>` (ADR 003 §1.1), así que el derecho se conserva hasta el umbral
  # incluido en las dos modalidades. Las bases entran con su signo, porque una base imponible general
  # negativa es un supuesto legal de los arts. 48.a) y 50.3 LIRPF y el art. 10.1 compara la
  # diferencia tal como resulta (decisión 5).
  definition income_limit_met equals
    ((general_tax_base + savings_tax_base) - state_personal_and_family_allowance)
      <= (if filing_mode = Joint then $31,500.00 else $18,900.00)

  # Art. 9.a) y b) y art. 10.1: regla general del `scope`. Sin los requisitos del precepto o
  # superando el límite de renta no hay deducción y la cuota es 0,00. La condición no se niega en
  # ninguna otra rama (AGENTS.md §1.2 y ADR 003 §4.3).
  label no_right_to_heritage_investment_deduction_art_9_a_and_b
  definition heritage_investment_deduction equals $0

  # Art. 9, párrafo primero: «el 15 % de las siguientes cantidades», una vez cumplidos los
  # requisitos de la letra que corresponda y el límite del art. 10.1. El porcentaje se compone en
  # `decimal` y la conversión a `money` es la única de la cadena, que es donde se redondea al céntimo
  # (ADR 003 §3.c.1 y §3.d.1); el suelo en `0.0` cubre una cantidad negativa fuera de dominio, que
  # no puede devolver una deducción negativa (ADR 003 §4.1 y §4.4).
  label heritage_investment_deduction_art_9_a_and_b
  exception no_right_to_heritage_investment_deduction_art_9_a_and_b
  definition heritage_investment_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    $1.00 * (Decimal.max of (0.0, ((decimal of heritage_investment_amounts) * coefficient)))
```

```catala
scope CastileAndLeonHeritageDonationDeduction:
  # Art. 9, párrafo primero: el mismo 15 % de las cantidades donadas de la letra c).
  definition coefficient equals 15%

  # Art. 9.c) y art. 10.4.b): la donación a una de las tres clases de entidad de los guiones
  # —administraciones públicas y sus entidades, la Iglesia Católica y las confesiones con acuerdos de
  # cooperación, y las fundaciones o asociaciones de la Ley 49/2002 con la reparación, conservación o
  # restauración del patrimonio histórico entre sus fines específicos— y la justificación documental
  # del art. 24 de la Ley 49/2002 son hechos acreditados del llamador (decisión 8, ADR 003 §4.2).
  definition requirements_met equals donation_requirements_met

  # Art. 10.1: el mismo límite de renta que en la letra a) y b), porque la letra c) no está en la
  # lista de excepciones del precepto (decisión 3). La base imponible total es la general más la del
  # ahorro (art. 10.2.h), el mínimo es el estatal (art. 10.2.i) y «supere» es `>` (ADR 003 §1.1):
  # `<=` el umbral de la modalidad conserva el derecho.
  definition income_limit_met equals
    ((general_tax_base + savings_tax_base) - state_personal_and_family_allowance)
      <= (if filing_mode = Joint then $31,500.00 else $18,900.00)

  # Art. 9.c) y art. 10.1: sin los requisitos del precepto o superando el límite de renta no hay
  # deducción. La regla general del `scope` no niega la condición en ninguna otra rama
  # (AGENTS.md §1.2).
  label no_right_to_heritage_donation_deduction_art_9_c
  definition heritage_donation_deduction equals $0

  # Art. 9, párrafo primero: el 15 % de las cantidades donadas. El porcentaje se compone en
  # `decimal` y la conversión a `money` es única (ADR 003 §3.c.1 y §3.d.1); el suelo en `0.0` cubre
  # una donación negativa fuera de dominio (ADR 003 §4.1 y §4.4).
  label heritage_donation_deduction_art_9_c
  exception no_right_to_heritage_donation_deduction_art_9_c
  definition heritage_donation_deduction
  under condition requirements_met and income_limit_met
  consequence equals
    $1.00 * (Decimal.max of (0.0, ((decimal of donated_amounts) * coefficient)))
```
