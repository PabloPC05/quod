> Module CastileAndLeon_electric_vehicle_deduction
> Using Fiscal_types

# W2-CL-14 — Deducción para el fomento de la movilidad sostenible: adquisición de vehículo eléctrico

La deducción del art. 9.g) de la Ley 4/2024 de Castilla y León por la adquisición de un vehículo
turismo nuevo eléctrico puro, eléctrico con autonomía extendida o híbrido enchufable con autonomía
en modo eléctrico de más de 40 kilómetros: el 15 % de las cantidades destinadas a la adquisición,
con un tope de 4.000 euros por vehículo, sujeto a las cuatro condiciones del precepto y minorado
por la deducción estatal de la disposición adicional quincuagésima octava de la LIRPF. El `scope`
se invoca una vez por vehículo y publica el importe que corresponde a la declaración del
contribuyente; la aplicación a la cuota líquida autonómica, la suma con el resto de deducciones de
la comunidad y la regularización del art. 10.3.d) son del ticket de cierre.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md`
(norma `CCAA_CASTILLA_Y_LEON` del `sources/MANIFEST.json`, commit
`fc8b325b6bc25f43f1be19f97fd7af0dec512274`), líneas 452 a 470 para el art. 9.g), 496 para el
procedimiento WLTP del art. 10.2.j) y 506 para la pérdida del derecho del art. 10.3.d). Se omiten
las cuatro notas `<small>` de consolidación del art. 9.g) (historial de reformas), que no forman
parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Las cuatro condiciones del precepto son conjuntas y condicionan el derecho entero.** El art.
   9.g) dice que «su aplicación está sujeta al cumplimiento de las siguientes condiciones» y las
   enumera sin prelación: el valor de adquisición con impuestos incluidos dentro de 40.000 euros,
   no estar afecto a actividades profesionales o empresariales, matricularse en el período
   impositivo y mantenerse cuatro años en el patrimonio del contribuyente. Se exigen todas a la vez
   en una sola conjunción y el importe tiene regla general `$0` con una única `exception`, de modo
   que no hay `Conflict` que silenciar ni condición negativa artificial (`AGENTS.md` §1.2 y ADR 003
   §4.3).
2. **«No podrá superar los 40.000 euros» no excluye el valor exacto del límite.** «No superar U» se
   traduce a `<= U` (ADR 003 §1.1): un valor de adquisición de 40.000,00 euros con impuestos
   incluidos todavía cumple y uno de 40.000,01 ya no. El umbral se compara en `money`, que es la
   unidad en que el precepto lo expresa.
3. **«El vehículo adquirido no podrá estar afecto a actividades profesionales o empresariales» es
   una negación literal del BOE.** La condición negativa del `under condition` no es el atajo que
   prohíbe `AGENTS.md` §1.2: el precepto niega el supuesto, y por eso el llamador entrega el hecho
   positivo —el vehículo está afecto— y el módulo lo niega.
4. **Los 40 kilómetros de autonomía no son una entrada del contrato congelado.** El art. 9.g)
   describe el vehículo subvencionable —«híbrido enchufable con autonomía en modo eléctrico de más
   de 40 kilómetros»— y el art. 10.2.j) remite esa autonomía al procedimiento WLTP o al que le
   sustituya a efectos del Impuesto sobre Determinados Medios de Transporte. Ni el dato de
   homologación ni el procedimiento están en `sources/`: el hecho de que el vehículo tenga esa
   consideración entra ya determinado por el llamador, igual que el grado de discapacidad del art.
   10.2.c) en el resto de la comunidad (ADR 003 §4.2), y el módulo no recibe ninguna magnitud de
   autonomía que comparar con el umbral. Queda anotado como duda del cierre.
5. **El tope de 4.000 euros es por vehículo y se minora con la deducción estatal del mismo
   vehículo.** El párrafo final del art. 9.g) manda que, «en el supuesto de que el contribuyente
   tuviera derecho a la deducción a que se refiere la Disposición adicional quincuagésima octava de
   la Ley 35/2006 …, la cuantía de la misma minorará el importe máximo de deducción de 4.000
   euros». La minoración alcanza al tope y no a la base: el importe máximo aplicable es
   `4.000,00 − deducción estatal`, acotado en `$0` para que una deducción estatal superior a 4.000
   euros deje el tope en cero en lugar de en un importe negativo (ADR 003 §4.1).
6. **La deducción estatal entra ya calculada por el llamador.** La disposición adicional
   quincuagésima octava pertenece a la LIRPF estatal y su cuantía no se recalcula aquí; el contrato
   congelado la recibe como importe (ADR 003 §4.2).
7. **El tope de 4.000 euros no se prorratea en este `scope`.** El precepto dice que el importe
   máximo «se prorrateará, en su caso, entre los adquirentes», pero el contrato congelado no lleva
   número de adquirentes ni cuota de titularidad: la cuota entra ya aplicada en
   `vehicle_acquisition_amount`, que son «las cantidades destinadas por el contribuyente», y el
   `scope` se invoca una vez por vehículo y adquirente. Un prorrateo con un divisor inventado
   rompería el contrato de la spec congelada.
8. **Un solo redondeo (ADR 003 §3.d.1).** El 15 % se queda en `decimal` (`coefficient`) y sobre la
   base hay un único producto, cuya conversión a `money` es la única de la cadena; el tope legal
   entra después con `Money.min` sobre ese importe ya redondeado y la minoración de la DA 58.ª es
   una resta exacta entre dos `money` (ADR 003 §3.b). No hay dos productos ni dos divisiones
   encadenados sobre `money`.
9. **El suelo en `$0` se declara en los dos eslabones (ADR 003 §4.1).** En `maximum_deduction`,
   porque el tope minorado no puede ser negativo, y en el importe de la deducción, porque una
   cantidad destinada negativa —dato fuera de dominio del llamador— no puede generar una deducción
   negativa ni vencer al tope positivo del artículo.
10. **El límite de renta del art. 10.1 no se modela porque el propio precepto exceptúa esta
    deducción.** «Las deducciones reguladas en este capítulo, salvo las previstas en los artículos
    3, 4, artículo 7 (apartado 2 y 3), artículo 8 y artículo 9 [letras f) y g)], no serán de
    aplicación a los contribuyentes cuya base imponible total, menos el mínimo personal y familiar,
    supere…»: la letra g) del art. 9 está en la lista de excepciones, así que el `scope` no recibe
    ninguna magnitud de renta.
11. **La pérdida del derecho del art. 10.3.d) es una regularización de un ejercicio posterior, no
    un requisito del importe de este.** El precepto obliga a «sumar a la cuota líquida autonómica
    devengada en el ejercicio en que se hayan incumplido los requisitos las cantidades indebidamente
    deducidas, más los intereses de demora»: es una magnitud de otro período impositivo y de la
    liquidación, no de la deducción del período en que se aplica. Aquí solo se transcribe; el
    incumplimiento de los cuatro años llega como `vehicle_held_for_four_years` en el ejercicio en
    que se aplica la deducción y su regularización posterior es del ticket de cierre.

## Texto literal

### Artículo 9. Deducciones por el fomento de la movilidad sostenible. Letra g).

g) Las cantidades destinadas por el contribuyente a la adquisición de un vehículo turismo nuevo que tenga la consideración de vehículo eléctrico puro o de vehículo eléctrico con autonomía extendida o de vehículo híbrido enchufable con autonomía en modo eléctrico de más de 40 kilómetros. El importe máximo de la deducción, que se prorrateará, en su caso, entre los adquirentes, será de 4.000 euros por vehículo y su aplicación está sujeta al cumplimiento de las siguientes condiciones:

– El valor de adquisición del vehículo, impuestos incluidos, no podrá superar los 40.000 euros.

– El vehículo adquirido no podrá estar afecto a actividades profesionales o empresariales, cualquiera que sea el titular de estas actividades.

– La deducción solamente será de aplicación en el periodo impositivo en el cual se matricule el vehículo cuya adquisición genera el derecho a aplicar la deducción.

– El vehículo adquirido deberá mantenerse en el patrimonio del contribuyente al menos durante cuatro años desde su adquisición.

En el supuesto de que el contribuyente tuviera derecho a la deducción a que se refiere la Disposición adicional quincuagésima octava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, la cuantía de la misma minorará el importe máximo de deducción de 4.000 euros establecido en el párrafo anterior.

### Artículo 10. Normas comunes en la aplicación de las deducciones. Apartado 2, letra j).

j) A efectos de la aplicación de la deducción establecida en la letra g) del artículo 9, la autonomía en modo eléctrico de los vehículos cuya adquisición genere el derecho a aplicar la deducción se determinará mediante la aplicación del procedimiento WLTP (Worldwide harmonized Light vehicles Test Procedure) o del procedimiento que le sustituya a efectos del Impuesto sobre Determinados Medios de Transporte.

### Artículo 10. Apartado 3. Reglas de aplicación de las deducciones. Letra d).

d) Cuando en períodos impositivos posteriores al de su aplicación se pierda el derecho, en todo o en parte, a las deducciones practicadas en aplicación de lo dispuesto en los apartados uno, dos y tres del artículo 7 y en el artículo 8, o se incumplan los requisitos para la aplicación de la deducción regulada en la letra g) del artículo 9, el contribuyente estará obligado a sumar a la cuota líquida autonómica devengada en el ejercicio en que se hayan incumplido los requisitos las cantidades indebidamente deducidas, más los intereses de demora a que se refiere el artículo 26.6 de la Ley 58/2003, de 17 de diciembre, General Tributaria.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_y_leon.json`, ticket
`W2-CL-14`, huella `d8fe8786e3a9c7f1f42925f029cf443f9acbc2d425f01b82747bcf22eaa1865d`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileAndLeonElectricVehicleDeduction:
  # Art. 9.g): 15 % de las cantidades destinadas a la adquisición de un vehículo turismo nuevo
  # eléctrico puro, eléctrico con autonomía extendida o híbrido enchufable con autonomía en modo
  # eléctrico de más de 40 kilómetros, con un importe máximo de deducción de 4.000 euros por
  # vehículo.
  input vehicle_acquisition_amount content money
  # Art. 9.g): el valor de adquisición, impuestos incluidos, no puede superar 40.000 euros; el
  # vehículo no puede estar afecto a actividades profesionales o empresariales; la deducción
  # solo se aplica en el período impositivo en que se matricule y el vehículo debe mantenerse
  # en el patrimonio del contribuyente al menos cuatro años desde su adquisición (cuyo
  # incumplimiento obliga a sumar lo deducido, art. 10.3.d).
  input vehicle_value_including_taxes content money
  input vehicle_affected_to_professional_activity content boolean
  input vehicle_registered_in_tax_period content boolean
  input vehicle_held_for_four_years content boolean
  # Art. 9.g), párrafo final: la deducción de la disposición adicional quincuagésima octava de
  # la LIRPF minora el importe máximo de deducción de 4.000 euros de ese vehículo.
  input state_electric_vehicle_deduction content money
  internal maximum_deduction content money
  internal coefficient content decimal
  internal requirements_met content boolean
  output electric_vehicle_deduction content money
```

## Implementación

```catala
scope CastileAndLeonElectricVehicleDeduction:
  # Art. 9, párrafo primero: «Los contribuyentes podrán deducirse el 15 % de las siguientes
  # cantidades». El porcentaje se queda en `decimal` hasta la única conversión a `money` de la
  # cadena (nota 8 y ADR 003 §3.c.1).
  definition coefficient equals 15%

  # Art. 9.g), párrafo final: «la cuantía de la misma minorará el importe máximo de deducción de
  # 4.000 euros establecido en el párrafo anterior». La minoración alcanza al tope y no a la base
  # (nota 5); la resta es exacta entre dos `money` (ADR 003 §3.b) y el suelo en `$0` impide que una
  # deducción estatal superior a 4.000 euros convierta el tope en un importe negativo (ADR 003
  # §4.1).
  definition maximum_deduction equals
    Money.max of $0, ($4,000.00 - state_electric_vehicle_deduction)

  # Art. 9.g), párrafo primero: las cuatro condiciones se exigen a la vez (nota 1). «No podrá
  # superar los 40.000 euros» es `<=` (nota 2 y ADR 003 §1.1); «no podrá estar afecto» es una
  # negación literal del BOE (nota 3); la matriculación en el período y el mantenimiento durante
  # cuatro años entran como hechos del llamador (notas 1 y 11).
  definition requirements_met equals
    vehicle_value_including_taxes <= $40,000.00
    and not (vehicle_affected_to_professional_activity)
    and vehicle_registered_in_tax_period
    and vehicle_held_for_four_years

  # Art. 9.g): regla general, sin las condiciones del precepto no hay deducción (nota 1).
  label no_right_to_electric_vehicle_deduction_art_9_g
  definition electric_vehicle_deduction equals $0

  # Art. 9.g): con las cuatro condiciones cumplidas, el 15 % de las cantidades destinadas a la
  # adquisición, cortado por el tope de 4.000 euros ya minorado por la deducción de la DA 58.ª. El
  # 15 % es un solo producto sobre `decimal` y una sola conversión a `money`, y el tope entra
  # después con `Money.min` sobre ese importe (nota 8 y ADR 003 §3.d.1); el suelo en `$0` deja
  # escrito que una cantidad destinada negativa no genera una deducción negativa ni vence al tope
  # (nota 9 y ADR 003 §4.1).
  label electric_vehicle_deduction_art_9_g
  exception no_right_to_electric_vehicle_deduction_art_9_g
  definition electric_vehicle_deduction
  under condition requirements_met
  consequence equals
    let gross_deduction equals
          Money.max of $0, (vehicle_acquisition_amount * coefficient) in
    Money.min of gross_deduction, maximum_deduction
```
