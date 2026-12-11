> Module LaRioja_vehicle_deductions
> Using Fiscal_types

# W2-LR-08 — Deducciones por adquisición de vehículos eléctricos nuevos y de bicicletas de pedaleo no asistido (art. 32.7 y 32.13)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-08`; artículos: La Rioja 32.7, La Rioja 32.13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `13285aa2128930fdb52af385559211197b6ea56b39d86b5d17bcf42e48834523`) al implementar el bloque `catala`.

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
