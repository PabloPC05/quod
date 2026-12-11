> Module Valencia_energy_installation_deduction
> Using Fiscal_types

# W2-CV-12 — Deducción por instalaciones de autoconsumo y de energía renovable en la vivienda (art. 4.Uno.o)

La letra o) del apartado uno del art. 4 de la Ley 13/1997, de 23 de diciembre, del tramo autonómico
del Impuesto sobre la Renta de las Personas Físicas y restantes tributos cedidos de la Comunitat
Valenciana: el 40 % de las cantidades invertidas en instalaciones de autoconsumo eléctrico y de
producción de energía renovable en la vivienda, con el 20 % cuando la vivienda es segunda residencia
y con la base anual acotada en 8.800 euros por vivienda y ejercicio.

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), líneas 482 a 506, que son el bloque `instalaciones` del
ticket. Es la redacción vigente en el ejercicio 2026: el cuerpo del fichero incorpora el art. 18 de la
Ley 5/2026, de 31 de julio, con efectos 1 de enero de 2026, y la redacción con efectos 1 de enero de
2027 que el mismo fichero lleva en una nota «Téngase en cuenta» no se transcribe ni se usa
(`sources/README.md`, «Comunitat Valenciana»: las dos redacciones entraron en el mismo commit, así que
no hay instantánea `pre2027`; `AGENTS.md` §5.10).

La `catala-metadata` es la congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json` (ticket `W2-CV-12`, huella
`0094a12e67843dc4f0f4619500d5f950a503aeb2d2e563cacf4486673489e70a`) y se reproduce más abajo completa
y sin cambios. No lleva sub-scopes.

Decisiones de modelado que la letra del artículo no cierra y que se aplican en este módulo:

1. **La base es lo satisfecho menos la parte subvencionada, y ese resultado se acota en 8.800 euros.**
   «La base de esta deducción estará constituida por las cantidades efectivamente satisfechas en el
   ejercicio por el contribuyente» y «La parte de la inversión apoyada, en su caso, con subvenciones
   públicas no dará derecho a deducción»: la parte subvencionada no forma parte de la base, de modo
   que se resta antes de aplicar el máximo del párrafo siguiente. «La base máxima anual de esta
   deducción se establece en 8.800 euros por vivienda y ejercicio» es un tope de la base y no del
   importe, así que se compara con la base ya neta de subvención.
2. **El tope de 8.800 euros es por vivienda, no por contribuyente.** El último párrafo permite que, en
   los conjuntos en propiedad horizontal con instalaciones compartidas, «esta deducción podrá ser
   aplicada por cada uno de los contribuyentes individualmente según el coeficiente de participación
   que corresponda a la vivienda»: cada contribuyente recibe su parte de la inversión ya atribuida en
   `investment_amount` y el *scope* no reparte ni prorratea nada, porque el tope es de la vivienda y el
   reparto por coeficiente es del llamador (nota del ticket).
3. **El porcentaje es un dato de la vivienda y no del importe.** El 40 % del párrafo primero y el 20 %
   de las segundas residencias son dos porcentajes alternativos —«en este supuesto el porcentaje de
   deducción será del 20 %»—, no dos tramos acumulables: la entrada `second_residence` los selecciona.
   La ley excluye además las segundas residencias «relacionadas con el ejercicio de una actividad
   económica»; ese hecho es del llamador y no se recibe como entrada (decisión 5).
4. **Las instalaciones obligatorias por el CTE no dan derecho a la deducción.** «No darán derecho a
   practicar esta deducción aquellas instalaciones que sean de carácter obligatorio en virtud de la
   aplicación del Real decreto 314/2006, de 17 de marzo, por el que se aprueba el Código técnico de la
   edificación (CTE)» es una exclusión que convive con el supuesto general del párrafo primero y no la
   niega: se modela como la regla general del importe más una `exception` con la condición positiva
   `mandatory_by_building_code`, encadenada y no hermana (`AGENTS.md` §1.2 y ADR 003 §4.3), sin ninguna
   condición negativa que silencie un `Conflict`.
5. **Los requisitos que el texto no convierte en magnitud llegan acreditados.** La finalidad de las
   letras a), b) y c) —autoconsumo inscrito en el Registro administrativo de la Comunitat Valenciana,
   electrificación de viviendas aisladas con certificado de instalaciones eléctricas de baja tensión
   diligenciado, o producción de energía térmica dada de alta en el registro del certificado—, que la
   instalación se realice «en la vivienda habitual del contribuyente o en instalaciones colectivas del
   edificio», que la vivienda esté situada «en el territorio de la Comunitat Valenciana», que la
   segunda residencia no esté afecta a una actividad económica, que el pago se haya hecho por los medios
   de la disposición adicional dieciséis, que se conserven los justificantes y que se cumpla el
   requisito de incremento del patrimonio comprobado del art. 4.Dos, al que la letra o) está sujeta,
   son precondiciones del llamador: el contrato congelado no las recibe como entradas y el *scope* no
   las inventa (ADR 003 §4.4). `investment_amount` es, por tanto, la cantidad satisfecha que da derecho
   a la deducción, ya depurada por el llamador a esos efectos.
6. **Redondeo único (ADR 003 §3.d.1 y `AGENTS.md` §5.4).** El 40 % o el 20 % se aplica en `decimal`
   sobre la base acotada y la conversión a `money` es una sola, al final:
   `$1.00 * (Decimal.max of 0.0, ((decimal of deductible_base) * deduction_percentage))`. Los dos
   porcentajes son exactos (0,4 y 0,2), de modo que la única fracción de céntimo posible viene del
   segundo decimal de la base.
7. **Suelo en `$0` (ADR 003 §4.1).** Una deducción en cuota es una minoración y su importe nunca es
   negativo: el suelo se aplica a la base —una subvención mayor que la inversión es un dato fuera de
   dominio— y al importe. La acotación no cambia el redondeo único, porque las dos se hacen en
   `decimal` antes de la única conversión a `money`.
8. **No se modela el arrastre de los cuatro ejercicios.** «Las cantidades correspondientes al periodo
   impositivo no deducidas por insuficiencia de cuota íntegra podrán aplicarse en las liquidaciones de
   los periodos impositivos que concluyan en los cuatro años inmediatos y sucesivos» es una regla del
   llamador sobre la cuota líquida —este *scope* no recibe la cuota íntegra— y su aplicación al
   ejercicio siguiente es del llamador, como el resto de reglas que no son una magnitud de la
   deducción (ADR 003 §4.2).

## Artículo 4, apartado Uno, letra o). Instalaciones de autoconsumo y de energía renovable

o) Los contribuyentes podrán deducirse un 40 % del importe de las cantidades invertidas en instalaciones realizadas en la vivienda habitual del contribuyente o en instalaciones colectivas del edificio donde este figure, si están destinadas a alguna de las finalidades que se indican a continuación:

a) Instalaciones de autoconsumo eléctrico conectadas a la red de transporte o distribución de energía eléctrica en cualquiera de las modalidades contempladas en el artículo 9.1 de la Ley 24/2013, de 16 de diciembre, del sector eléctrico y la normativa que la desarrolla, que hayan sido inscritas en el Registro administrativo de autoconsumo de la Comunidad Valenciana.

b) Instalaciones de producción de energía eléctrica a partir de energía solar fotovoltaica o eólica, para electrificación de viviendas aisladas de la red eléctrica de distribución, que cuenten con el certificado de instalaciones eléctricas de baja tensión diligenciado por el organismo competente.

c) Instalaciones de producción de energía térmica a partir de la energía solar, de la biomasa o de la energía geotérmica para generación de agua caliente sanitaria, calefacción o climatización. Cuando sea preceptivo, deberán haber sido dadas de alta en el registro del certificado de la instalación gestionado por el órgano competente de la Comunitat Valenciana.

No darán derecho a practicar esta deducción aquellas instalaciones que sean de carácter obligatorio en virtud de la aplicación del Real decreto 314/2006, de 17 de marzo, por el que se aprueba el Código técnico de la edificación (CTE).

Esta deducción podrá aplicarse a las inversiones realizadas en las viviendas que constituyan segundas residencias, siempre que estas no se encuentren relacionadas con el ejercicio de una actividad económica, de conformidad con la normativa estatal reguladora del impuesto, si bien en este supuesto el porcentaje de deducción será del 20 %.

A efectos de la aplicación de esta deducción, se estará al concepto de vivienda contenido en la normativa autonómica reguladora de la vivienda.

Las viviendas tendrán que estar situadas en el territorio de la Comunitat Valenciana.

La base de esta deducción estará constituida por las cantidades efectivamente satisfechas en el ejercicio por el contribuyente, mediante los medios de pago relacionados en la disposición adicional dieciséis de esta ley.

La base máxima anual de esta deducción se establece en 8.800 euros por vivienda y ejercicio. La parte de la inversión apoyada, en su caso, con subvenciones públicas no dará derecho a deducción.

Las cantidades correspondientes al periodo impositivo no deducidas por insuficiencia de cuota íntegra podrán aplicarse en las liquidaciones de los periodos impositivos que concluyan en los cuatro años inmediatos y sucesivos.

En el caso de conjuntos de viviendas en régimen de propiedad horizontal en las que se lleven a cabo estas instalaciones de forma compartida, siempre que tengan cobertura legal, esta deducción podrá ser aplicada por cada uno de los contribuyentes individualmente según el coeficiente de participación que corresponda a la vivienda, siempre que cumpla con el resto de requisitos establecidos.

Para aplicar la deducción se tendrán que conservar los justificantes de gasto y de pago, los cuales tendrán que cumplir lo dispuesto en su normativa de aplicación.

```catala-metadata
declaration scope ValenciaEnergyInstallationDeduction:
  # Art. 4.Uno.o): «Los contribuyentes podrán deducirse un 40 % del importe de las cantidades
  # invertidas en instalaciones realizadas en la vivienda habitual del contribuyente o en
  # instalaciones colectivas del edificio» con las finalidades de las letras a), b) y c).
  input investment_amount content money
  # «Esta deducción podrá aplicarse a las inversiones realizadas en las viviendas que constituyan
  # segundas residencias ... si bien en este supuesto el porcentaje de deducción será del 20 %».
  input second_residence content boolean
  # «No darán derecho a practicar esta deducción aquellas instalaciones que sean de carácter
  # obligatorio en virtud de la aplicación del Real decreto 314/2006».
  input mandatory_by_building_code content boolean
  # «La parte de la inversión apoyada, en su caso, con subvenciones públicas no dará derecho a
  # deducción».
  input public_subsidy_amount content money
  # «La base máxima anual de esta deducción se establece en 8.800 euros por vivienda y ejercicio».
  internal deduction_percentage content decimal
  internal deductible_base content money
  output energy_installation_deduction content money
```

## Reglas del `scope`

La única salida es una cuantía de la cuota íntegra autonómica y nunca es negativa. La regla general es
el importe del art. 4.Uno.o) —base neta de subvención, acotada en 8.800 euros, por el 40 % o el 20 %— y
su única `exception` es la exclusión de las instalaciones obligatorias por el CTE, con condición
positiva: no hay aquí una regla que niegue a otra ni un `Conflict` que silenciar (`AGENTS.md` §1.2).

```catala
scope ValenciaEnergyInstallationDeduction:
  # Art. 4.Uno.o), párrafos primero y quinto: «Los contribuyentes podrán deducirse un 40 %» y, para
  # las segundas residencias, «el porcentaje de deducción será del 20 %». Los dos porcentajes son
  # alternativos y se seleccionan con el dato de la vivienda (nota 3).
  definition deduction_percentage equals
    if second_residence then 20% else 40%

  # Art. 4.Uno.o): «La base de esta deducción estará constituida por las cantidades efectivamente
  # satisfechas en el ejercicio por el contribuyente» y «La parte de la inversión apoyada, en su caso,
  # con subvenciones públicas no dará derecho a deducción»: la parte subvencionada se resta antes de
  # acotar, y «La base máxima anual de esta deducción se establece en 8.800 euros por vivienda y
  # ejercicio» es un tope de la base (nota 1). El suelo en `$0` cubre una inversión o una subvención
  # fuera de dominio, que son datos del llamador (ADR 003 §4.1 y §4.4).
  definition deductible_base equals
    Money.min of
      (Money.max of $0, (investment_amount - public_subsidy_amount)),
      $8,800.00

  # Art. 4.Uno.o), párrafo primero: «Los contribuyentes podrán deducirse un 40 % del importe de las
  # cantidades invertidas en instalaciones realizadas en la vivienda habitual del contribuyente o en
  # instalaciones colectivas del edificio». ADR 003 §3.d.1: el producto se arrastra en `decimal` y la
  # conversión a `money` es una sola; el suelo en cero impide que un dato negativo fuera de dominio
  # produzca una deducción negativa (ADR 003 §4.1 y nota 7).
  label energy_installation_deduction_art_4_uno_o
  definition energy_installation_deduction equals
    $1.00 * (Decimal.max of 0.0,
             ((decimal of deductible_base) * deduction_percentage))

  # Art. 4.Uno.o), párrafo cuarto: «No darán derecho a practicar esta deducción aquellas instalaciones
  # que sean de carácter obligatorio en virtud de la aplicación del Real decreto 314/2006, de 17 de
  # marzo, por el que se aprueba el Código técnico de la edificación (CTE)». Es la única excepción y
  # lleva condición positiva, encadenada a la regla general (`AGENTS.md` §1.2, ADR 003 §4.3 y nota 4).
  label installations_mandatory_by_building_code_cte
  exception energy_installation_deduction_art_4_uno_o
  definition energy_installation_deduction
  under condition mandatory_by_building_code
  consequence equals $0
```
