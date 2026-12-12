> Module LaRioja_vehicle_deductions
> Using Fiscal_types

# W2-LR-08 — Deducciones por adquisición de vehículos eléctricos nuevos y de bicicletas de pedaleo no asistido (art. 32.7 y 32.13)

Texto literal copiado sin modificar de `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md`
(`BOE-A-2017-13750`, commit `6342b51e829deabc0e0147bf848b84ec08e7c152`, fijado en
`sources/MANIFEST.json`): Ley 10/2017, de 27 de octubre, por la que se consolidan las disposiciones
legales de la Comunidad Autónoma de La Rioja en materia de impuestos propios y tributos cedidos. Se
copian los tres bloques fijados por el Planner para este ticket y se transcriben las dos notas
`<small>` de consolidación de la disposición adicional tercera sin el `>` inicial que el BOE usa
para citarlas, porque Catala lee cualquier `>` al principio de línea como directiva de módulo.

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-08`, artículos La Rioja 32.7 y 32.13; huella
`13285aa2128930fdb52af385559211197b6ea56b39d86b5d17bcf42e48834523`) y se reproducen aquí completos
y sin cambios:

```catala-metadata
declaration enumeration LaRiojaElectricVehicleCategory:
  # Art. 32.7.1: categorías definidas en la Directiva 2007/46/CE y en el Reglamento (UE)
  # 168/2013.
  -- PassengerCarM1
  -- LightTruckN1
  -- MopedL1e
  -- TricycleL2e
  -- LightQuadricycleL6e
  -- HeavyQuadricycleL7e
  -- MotorcycleL3e
  -- TricycleL5e
  -- PowerAssistedBicycle

declaration structure LaRiojaElectricVehiclePurchase:
  # Art. 32.7.1 y 32.7.2.d): «una deducción del 15 % del importe de aquellas», con el requisito «Vehículos
  # cuyo importe de adquisición no supere los 50.000 euros».
  data acquisition_amount content money
  data category content LaRiojaElectricVehicleCategory

declaration structure LaRiojaBicyclePurchase:
  # Art. 32.13: «Las adquisiciones de bicicletas de pedaleo no asistido darán derecho a practicar una deducción del 15 % del importe de aquellas, con un límite máximo de 50 euros por vehículo y, a su vez, de 2 vehículos por unidad familiar».
  data acquisition_amount content money

declaration scope LaRiojaElectricVehicleDeduction:
  # Art. 32.7.1: «una deducción del 15 % del importe de aquellas». El llamador entrega un solo
  # vehículo por contribuyente y en el período en que se matricula («cada contribuyente solo
  # podrá aplicar la deducción por un vehículo por periodo impositivo»).
  input purchases content list of LaRiojaElectricVehiclePurchase
  # Disposición adicional tercera: la deducción del art. 32.7 «no será de aplicación en tanto esté
  # vigente la deducción por la adquisición de vehículos eléctricos “enchufables” y de pila de
  # combustible y puntos de recarga, prevista en la disposición adicional quincuagésima octava de
  # la Ley 35/2006», salvo «los vehículos comprendidos en los párrafos b), c), d), i) del
  # apartado 1».
  input state_electric_vehicle_deduction_in_force content boolean
  # Un importe por vehículo en `decimal`, con el tope por declaración: 300 euros si hay algún
  # vehículo de las letras a) a h) y 225 euros si todos son bicicletas del apartado i)
  # (ADR 006 §11).
  internal purchase_amounts content list of decimal
  internal maximum_deduction content money
  output electric_vehicle_deduction content money

declaration scope LaRiojaBicycleDeduction:
  # Art. 32.13: el 15 % con «un límite máximo de 50 euros por vehículo».
  input bicycles content list of LaRiojaBicyclePurchase
  # «Cuando haya más de un titular de la factura, el importe satisfecho y el límite máximo de
  # deducción por vehículo se prorrateará entre ellos» (Manual de Renta 2025). Precondición: >= 1.
  input invoice_holders content integer
  # «En el caso de matrimonios en régimen de gananciales que presenten declaraciones individuales,
  # se prorrateará el importe de las deducciones por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal bicycle_amounts content list of decimal
  output bicycle_deduction content money
```

Decisiones de modelado que la letra de la ley y la spec congelada dejan abiertas y que se aplican
aquí:

1. **El vehículo sin derecho no entra en el cómputo.** El art. 32.7.2.d) somete la deducción a que
   el importe de adquisición no pase de 50.000 euros y la disposición adicional tercera aparta
   ciertas categorías mientras el llamador declare vigente la deducción estatal. El filtro de
   `purchase_amounts` deja fuera esas adquisiciones en lugar de restarlas del resultado, de modo
   que el tope por declaración se elige sobre los vehículos que la declaración computa
   (ADR 006 §11) y no sobre los que no dan derecho a nada.
2. **El tope por declaración se elige por la categoría más alta presente.** 300,00 euros en cuanto
   hay un vehículo de las letras a) a h) —aunque el otro sea una bicicleta de pedaleo asistido— y
   225,00 euros cuando todos los computados son del apartado i). Es la lectura que el ADR 006 §11
   fija para el caso de dos bicicletas en declaración conjunta, que ni el BOE ni el Manual
   resuelven, y el tope se aplica a la suma de los importes, no vehículo a vehículo.
3. **Un solo redondeo por declaración.** El 15 % de cada adquisición se arrastra en `decimal` y la
   suma se convierte a `money` una única vez; el tope es una cifra legal en `money` que se aplica
   con `Money.min` sobre el importe ya compuesto (ADR 003 §3.d.1). No se encadenan dos productos
   sobre `money` en ningún punto del módulo.
4. **El reparto del art. 32.13 alcanza al importe y al límite del vehículo a la vez.** El texto
   prorratea «el importe satisfecho y el límite máximo de deducción por vehículo», así que la
   fracción multiplica el mínimo ya formado —`min(15 % × importe; 50,00)`— y se lleva en `decimal`
   hasta la conversión única a `money` (ADR 003 §3.d.1). Titulares de la factura y declarantes que
   comparten la deducción son el mismo reparto entre las mismas personas, así que no se acumulan:
   la fracción es `1 ÷ max(titulares; declarantes; 1)` (ADR 009 §5), se acota en `[0, 1]` y el
   divisor se acota a 1, porque las dos entradas son una precondición del llamador y un cero o un
   negativo no pueden llegar al denominador (ADR 003 §3.e.2 y §4.4).
5. **El tope de dos vehículos por unidad familiar no es un tope de la declaración.** El art. 32.13
   lo fija para la unidad familiar, no para la autoliquidación, así que la lista de bicicletas
   llega con las dos como máximo por cuenta del llamador y el *scope* no recorta la lista.
6. **Cada sumando se acota en cero por separado.** Un importe negativo está fuera de contrato y no
   puede restar de otro vehículo: el 15 % se calcula sobre el importe acotado en `0,00` y cada
   importe por vehículo se acota en cero antes de sumarse (ADR 003 §4.1). La salida se acota además
   en `$0`, porque una deducción en cuota nunca es negativa.

## Artículo 32.7. Deducción por adquisición de vehículos eléctricos nuevos.

7\. Deducción por adquisición de vehículos eléctricos nuevos.

1\. Las adquisiciones de vehículos eléctricos nuevos darán derecho a practicar una deducción del 15 % del importe de aquellas, siempre que pertenezcan a alguna de las siguientes categorías definidas en la Directiva 2007/46/CE del Parlamento y del Consejo, de 5 de septiembre de 2007, y en el Reglamento (UE) 168/2013 del Parlamento y del Consejo, de 15 de enero de 2013:

a) Turismos M1: Vehículos de motor concebidos y fabricados principalmente para el transporte de personas y su equipaje, que tengan, además del asiento del conductor, ocho plazas como máximo.

b) Furgonetas o camiones ligeros N1: Vehículos de motor concebidos y fabricados principalmente para el transporte de mercancías cuya masa máxima no sea superior a 3,5 toneladas.

c) Ciclomotores L1e: Vehículos de dos ruedas con una velocidad máxima por construcción no superior a 45 km/h y potencia continua nominal no superior a 4 kW.

d) Triciclos L2e: Vehículos de tres ruedas con una velocidad máxima por construcción no superior a 45 km/h y potencia continua nominal no superior a 4 kW.

e) Cuadriciclos ligeros L6e: Cuadriciclos ligeros cuya masa en vacío sea inferior o igual a 350 kg, no incluida la masa de las baterías, cuya velocidad máxima por construcción sea inferior o igual a 45 km/h, y potencia máxima inferior o igual a 4 kW.

f) Cuadriciclos pesados L7e: Cuadriciclos cuya masa en vacío sea inferior o igual a 400 kg (550 kg para vehículos destinados al transporte de mercancías), no incluida la masa de las baterías, y potencia máxima inferior o igual a 15 kW.

g) Motocicletas L3e: Vehículos de dos ruedas sin sidecar con un motor de cilindrada superior a 50 cm³ y/o con una velocidad máxima por construcción superior a 45 km/h.

h) Categoría L5e: Vehículos de tres ruedas simétricas con un motor de cilindrada superior a 50 cm³ y/o con una velocidad máxima por construcción superior a 45 km/h.

i) Bicicletas de pedaleo asistido por motor eléctrico.

2\. Para aplicar la deducción, los vehículos relacionados en el apartado anterior deberán cumplir los siguientes requisitos:

a) Vehículos no afectos a actividades profesionales o empresariales del adquiriente.

b) Vehículos pertenecientes a las categorías M y N:

1.º Vehículos propulsados por motores de combustión interna que puedan utilizar combustibles fósiles alternativos homologados como GLP/Autogas, Gas Natural Comprimido (GNC), Gas Natural Licuado (GNL) o bifuel gasolina-gas.

2.º Eléctricos puros (BEV).

3.º Eléctricos de autonomía extendida (REEV), propulsados totalmente mediante motores eléctricos.

c) Vehículos pertenecientes a la categoría L y bicicletas eléctricas: estar propulsados exclusivamente por motores eléctricos, y estar homologados como vehículos eléctricos.

d) Vehículos cuyo importe de adquisición no supere los 50.000 euros.

Además:

a) Las motocicletas eléctricas (categorías L3e y L5e) deberán tener baterías de litio con una potencia igual o superior a 3 kW/h y una autonomía mínima en modo eléctrico de 70 km.

b) Las bicicletas de pedaleo asistido por motor eléctrico deberán tener baterías de litio y cumplir con las prescripciones de las normas armonizadas que resulten de aplicación y en particular la Norma UNE-EN 15194:2009.

El importe máximo deducible por declaración será de 300 euros para los vehículos detallados en el punto 1, apartados a) a h); y de 225 euros para los del apartado i). Asimismo, cada contribuyente solo podrá aplicar la deducción por un vehículo por periodo impositivo, debiendo imputarse en aquel en el que se formalice su matriculación.


El apartado 1 enumera las nueve categorías y fija el 15 por 100; el apartado 2 somete la deducción
a los requisitos de destino, propulsión y precio de la letra d) —que es el umbral de 50.000,00 euros
de este ticket— y añade los dos requisitos de batería de las motocicletas L3e y L5e y de las
bicicletas de pedaleo asistido; el párrafo final fija los dos topes por declaración y la regla de un
vehículo por contribuyente y período impositivo, que es una precondición del llamador.

```catala
scope LaRiojaElectricVehicleDeduction:
  # Art. 32.7.1 y 32.7.2: «Las adquisiciones de vehículos eléctricos nuevos darán derecho a
  # practicar una deducción del 15 % del importe de aquellas», con el requisito de la letra d) del
  # apartado 2 —«Vehículos cuyo importe de adquisición no supere los 50.000 euros»— y la salvedad
  # de la disposición adicional tercera —«excepto para los vehículos comprendidos en los párrafos
  # b), c), d), i) del apartado 1»—. «No supere» es `<=` (ADR 003 §1.1): los 50.000,00 euros
  # exactos conservan el derecho y 50.000,01 lo retiran. El importe de cada vehículo se acota en
  # `0,00` antes de aplicarle el porcentaje, porque un importe negativo está fuera de contrato
  # (ADR 003 §4.1), y la composición se queda en `decimal` para que la declaración se convierta a
  # `money` una sola vez (ADR 003 §3.d.1). Los vehículos que no cumplen no entran en el cómputo
  # (decisión 1): no hay `Conflict` que silenciar, son reglas que excluyen vehículos distintos
  # (AGENTS.md §1.2).
  definition purchase_amounts equals
    map each purchase among
      (list of purchase among purchases such that
         (purchase.acquisition_amount <= $50,000.00
          and (not (state_electric_vehicle_deduction_in_force)
               or purchase.category = LightTruckN1
               or purchase.category = MopedL1e
               or purchase.category = TricycleL2e
               or purchase.category = PowerAssistedBicycle))) to
      (15% * (Decimal.max of (decimal of purchase.acquisition_amount), 0.00))

  # Art. 32.7, párrafo final: «El importe máximo deducible por declaración será de 300 euros para
  # los vehículos detallados en el punto 1, apartados a) a h); y de 225 euros para los del apartado
  # i)». El tope es uno por declaración y se elige por la categoría de los vehículos que la
  # declaración computa: 300,00 euros en cuanto hay algún vehículo de las letras a) a h) —la
  # bicicleta de pedaleo asistido es la única del apartado i)— y 225,00 euros cuando todos son de
  # ese apartado i), que es el caso de dos bicicletas en conjunta que resuelve el ADR 006 §11
  # (decisión 2). La lista de categorías se reduce a un indicador numérico en `decimal` para no
  # duplicar la regla del tope por vehículo.
  definition maximum_deduction equals
    if (Decimal.sum of
          (map each purchase among
             (list of purchase among purchases such that
                (purchase.acquisition_amount <= $50,000.00
                 and (not (state_electric_vehicle_deduction_in_force)
                      or purchase.category = LightTruckN1
                      or purchase.category = MopedL1e
                      or purchase.category = TricycleL2e
                      or purchase.category = PowerAssistedBicycle))) to
             (if purchase.category = PowerAssistedBicycle then 0.00 else 1.00))) > 0.00
    then $300.00
    else $225.00

  # Art. 32.7.1 y 32.7.2: sin ningún vehículo que cumpla los requisitos del apartado 2 y la
  # salvedad de la disposición adicional tercera no hay deducción. Es la regla general del `scope`
  # y el derecho entra como su única `exception`, con condición positiva (AGENTS.md §1.2).
  label no_right_to_electric_vehicle_deduction_art_32_7
  definition electric_vehicle_deduction equals $0

  # Art. 32.7: la suma de los importes por vehículo, ya en `decimal`, se convierte a `money` una
  # sola vez (ADR 003 §3.d.1), se acota con el tope por declaración de la categoría (decisión 2) y
  # se acota en `$0` porque una deducción en cuota no es negativa (ADR 003 §4.1). Una lista vacía
  # de vehículos da cero sin una regla aparte.
  label electric_vehicle_deduction_art_32_7
  exception no_right_to_electric_vehicle_deduction_art_32_7
  definition electric_vehicle_deduction
  under condition (Decimal.sum of purchase_amounts) > 0.00
  consequence equals
    Money.max of $0,
      (Money.min of maximum_deduction,
        ($1.00 * (Decimal.sum of purchase_amounts)))
```

## Artículo 32.13. Deducción por adquisición de bicicletas de pedaleo no asistido.

13\. Deducción por adquisición de bicicletas de pedaleo no asistido.

Las adquisiciones de bicicletas de pedaleo no asistido darán derecho a practicar una deducción del 15 % del importe de aquellas, con un límite máximo de 50 euros por vehículo y, a su vez, de 2 vehículos por unidad familiar. En el caso de matrimonios en régimen de gananciales que presenten declaraciones individuales, se prorrateará el importe de las deducciones por partes iguales.

La práctica de esta deducción quedará condicionada a su justificación documental mediante la correspondiente factura.


El precepto fija el 15 por 100, el tope de 50,00 euros por vehículo y el de dos bicicletas por
unidad familiar, prorratea las deducciones «por partes iguales» entre los cónyuges en gananciales
con declaraciones individuales y condiciona la práctica a la factura. El Manual de Renta 2025 añade
que, con varios titulares de la factura, se prorratean entre ellos tanto el importe satisfecho como
el límite por vehículo.

```catala
scope LaRiojaBicycleDeduction:
  # Art. 32.13: «una deducción del 15 % del importe de aquellas, con un límite máximo de 50 euros
  # por vehículo», con el reparto «por partes iguales» entre los titulares de la factura y entre los
  # cónyuges en gananciales que presenten declaraciones individuales. El reparto alcanza al importe
  # y al límite a la vez, así que la fracción multiplica el mínimo ya formado —`min(15 % ×
  # importe; 50,00)`— y todo se arrastra en `decimal` hasta la conversión única a `money` (ADR 003
  # §3.d.1; decisión 4). `invoice_holders` y `taxpayers_sharing_deduction` describen el mismo
  # reparto entre las mismas personas, así que no se multiplican: la fracción es `1 ÷
  # max(titulares; declarantes; 1)` (ADR 009 §5). Se acota en `[0, 1]` y el divisor se acota a 1,
  # porque titulares y declarantes son una precondición del llamador y un cero o un negativo no
  # pueden llegar al denominador (ADR 003 §3.e.2 y §4.4). Un importe negativo está fuera de
  # dominio: el sumando se acota en cero (ADR 003 §4.1).
  definition bicycle_amounts equals
    map each bicycle among bicycles to
      (Decimal.max of 0.0,
        ((Decimal.min of
            (15% * (decimal of bicycle.acquisition_amount),
             50.00))
         * (Decimal.max of 0.00,
            (Decimal.min of 1.00,
              (1.0 / (Decimal.max of 1.0,
                 (Decimal.max of ((decimal of invoice_holders),
                    (decimal of taxpayers_sharing_deduction)))))))))

  # Art. 32.13: sin bicicletas adquiridas y justificadas con factura no hay deducción. Es la regla
  # general del `scope`; el derecho entra como su única `exception`, con condición positiva
  # (AGENTS.md §1.2).
  label no_right_to_bicycle_deduction_art_32_13
  definition bicycle_deduction equals $0

  # Art. 32.13: la suma de los importes por bicicleta, ya en `decimal`, se convierte a `money` una
  # sola vez y se acota en `$0` porque una deducción en cuota no es negativa (ADR 003 §3.d.1 y
  # §4.1). Una lista vacía de bicicletas da cero sin una regla aparte.
  label bicycle_deduction_art_32_13
  exception no_right_to_bicycle_deduction_art_32_13
  definition bicycle_deduction
  under condition (Decimal.sum of bicycle_amounts) > 0.00
  consequence equals
    Money.max of $0, ($1.00 * (Decimal.sum of bicycle_amounts))
```

## Disposición adicional tercera. Incompatibilidad de las deducciones autonómica y estatal por adquisición de vehículo eléctrico.

###### Disposición adicional tercera. Incompatibilidad de las deducciones autonómica y estatal por adquisición de vehículo eléctrico.

Con efectos desde el 1 de enero de 2024 la deducción prevista en el artículo 32.7 de esta ley, excepto para los vehículos comprendidos en los párrafos b), c), d), i) del apartado 1, no será de aplicación en tanto esté vigente la deducción por la adquisición de vehículos eléctricos “enchufables” y de pila de combustible y puntos de recarga, prevista en la disposición adicional quincuagésima octava de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

<small>Se modifica por el art. 3 de la Ley 6/2025, de 21 de julio. [Ref. BOE-A-2025-16835](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-16835)</small>

<small>Se añade por el art. 1.4 de la Ley 13/2023, de 28 de diciembre. [Ref. BOE-A-2024-1778](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1778)</small>


La incompatibilidad es por vehículo y no por declaración: mientras el llamador declare vigente la
deducción estatal de la disposición adicional quincuagésima octava de la Ley 35/2006, la deducción
riojana del art. 32.7 sigue viva para las categorías de las letras b), c), d) e i) y decae solo para
las demás. Por eso el filtro de `purchase_amounts` aparta las adquisiciones afectadas una a una y no
hay ninguna regla que anule la salida entera.
