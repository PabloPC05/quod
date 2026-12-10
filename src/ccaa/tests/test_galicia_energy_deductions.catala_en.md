> Using Galicia_energy_deductions

# Tests de frontera — W2-GA-10. Deducción por climatización con energías renovables y por obras de mejora de eficiencia energética

Los umbrales en dinero del ticket —280, 9.000 y 150 euros— se prueban en `u-0.01`, `u` y `u+0.01`, y
las bases de las dos deducciones en `$0` y `$0.01`. El 5 % y el 15 % son coeficientes y no umbrales:
se prueban por el importe que producen (50,00 euros sobre 1.000 y 150,00 euros sobre 1.000).

Los tres topes cortan el resultado por arriba, así que su `u+0.01` no es alcanzable como importe
final y se prueba sobre el producto sin tope, que el límite devuelve al importe legal:

- **280 euros por sujeto pasivo (art. 5.Trece.1).** El tope acota la deducción del contribuyente
  después del prorrateo del párrafo tercero (nota 2 del módulo): la base que lo agota en propiedad
  horizontal es 280 ÷ 5 % ÷ cuota de participación. Con cuota 0,25 el tope muerde en una base de
  22.400 euros, así que el caso de base alta lo fija en 100.000 euros, donde el producto sin tope
  serían 1.250 euros.
- **9.000 euros por sujeto pasivo sobre la base (art. 5.Dieciocho.1.a).** El tope acota la base y el
  15 % de 9.000 son 1.350 euros exactos, de modo que los tres puntos del umbral dan el mismo
  importe final: el `u-0.01` (8.999,99 euros) produce 1.349,9985 y el redondeo único lo lleva a
  1.350,00, y el `u+0.01` (9.000,01) queda acotado en el mismo importe. Que el tope existe y muerde
  lo fija el caso de base alta, con 20.000 euros invertidos, que también devuelve 1.350,00 y no los
  3.000 de la base sin acotar.
- **150 euros de honorarios y tasas (art. 5.Dieciocho.1.b).** El tope y el importe se prorratean los
  dos (nota 6 del módulo), así que el punto superior se prueba además con cuota 0,5: 200 euros de
  honorarios dan 75,00 y no los 100,00 del importe sin tope.

Las dos clases de entrada que el ticket declara se cubren así: `zero_divisor`, con las dos bases y
la cuota de titularidad a `$0` y `0.0`, que son los datos que el llamador puede aportar a cero en un
`scope` sin ningún cociente y que la frontera tiene que dejar en `$0`; y `negative_money`, con una
base negativa en cada `scope` y unos honorarios negativos, que el módulo acota en `$0` porque el
importe de una deducción en cuota nunca es negativo (ADR 003 §4.1, nota 9 del módulo).

Los importes esperados están calculados a mano desde los arts. 5.Trece y 5.Dieciocho del Decreto
Legislativo 1/2011, sin ejecutar el módulo.

## Artículo 5.Trece. Deducción por climatización con energías renovables

```catala
#[test]
declaration scope Test_W2GA10_Trece_Requisitos_No_Cumplidos:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Requisitos_No_Cumplidos:
  definition result.installation_deduction_base equals $6,000.00
  definition result.ownership_share equals 1.0
  # Sin el registro en la OVI y el código de la instalación en la declaración (art. 5.Trece.3 y 4)
  # no hay derecho a la deducción, aunque el 5 % de 6.000 sean 300 euros.
  definition result.requirements_met equals false
  assertion result.renewable_climatization_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Base_Cero:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Base_Cero:
  definition result.installation_deduction_base equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Base de la deducción a cero: el 5 % de nada es nada y no hay división que blindar.
  assertion result.renewable_climatization_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Base_Un_Centimo:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Base_Un_Centimo:
  definition result.installation_deduction_base equals $0.01
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Un céntimo de base: el 5 % son 0,0005 euros y el redondeo único de la conversión a `money` los
  # deja en cero céntimos.
  assertion result.renewable_climatization_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Porcentaje_Cinco:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Porcentaje_Cinco:
  definition result.installation_deduction_base equals $1,000.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # El 5 % del art. 5.Trece.1 sobre una base unifamiliar (cuota 1,0): 50 euros.
  assertion result.renewable_climatization_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Tope_Doscientos_Ochenta_U_Menos:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Tope_Doscientos_Ochenta_U_Menos:
  definition result.installation_deduction_base equals $5,599.80
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u-0.01 del tope de 280 euros: el 5 % de 5.599,80 son 279,99, que aún no alcanza el límite.
  assertion result.renewable_climatization_deduction = $279.99
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Tope_Doscientos_Ochenta_U:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Tope_Doscientos_Ochenta_U:
  definition result.installation_deduction_base equals $5,600.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u del tope de 280 euros: el 5 % de 5.600 son exactamente los 280 euros del límite.
  assertion result.renewable_climatization_deduction = $280.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Tope_Doscientos_Ochenta_U_Mas:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Tope_Doscientos_Ochenta_U_Mas:
  definition result.installation_deduction_base equals $5,600.20
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u+0.01 del tope de 280 euros: el producto sin tope sería $280.01 y el límite lo devuelve a
  # 280,00. El resultado no puede pasar el importe legal, así que el punto superior del umbral se
  # prueba sobre el importe sin tope.
  assertion result.renewable_climatization_deduction = $280.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Tope_Base_Alta:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Tope_Base_Alta:
  definition result.installation_deduction_base equals $100,000.00
  definition result.ownership_share equals 0.25
  definition result.requirements_met equals true
  # El tope de 280 euros se aplica a la deducción del sujeto pasivo después del prorrateo (nota 2):
  # el 5 % de 100.000 por la cuota de 0,25 son 1.250 euros, que el límite reduce a 280.
  assertion result.renewable_climatization_deduction = $280.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Prorrateo:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Prorrateo:
  definition result.installation_deduction_base equals $2,000.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  # Art. 5.Trece.1, párrafo tercero: el propietario aplica la deducción en su porcentaje de la
  # comunidad. El 5 % de 2.000 son 100 euros y su mitad, 50, por debajo del tope.
  assertion result.renewable_climatization_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Prorrateo_Cero:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Prorrateo_Cero:
  definition result.installation_deduction_base equals $2,000.00
  definition result.ownership_share equals 0.0
  definition result.requirements_met equals true
  # Cuota de participación nula: el contribuyente no soportó ninguna parte de la instalación.
  assertion result.renewable_climatization_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Trece_Base_Negativa:
  output result scope Galicia_energy_deductions.GaliciaRenewableClimatizationDeduction
scope Test_W2GA10_Trece_Base_Negativa:
  definition result.installation_deduction_base equals -$1,000.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Una cantidad satisfecha negativa es un dato fuera de dominio del llamador: el 5 % serían -50
  # euros y la deducción se acota en cero (ADR 003 §4.1).
  assertion result.renewable_climatization_deduction = $0.00
```

## Artículo 5.Dieciocho. Deducción por obras de mejora de eficiencia energética

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Requisitos_No_Cumplidos:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Requisitos_No_Cumplidos:
  definition result.works_deduction_base equals $10,000.00
  definition result.certificate_fees_and_rates equals $200.00
  definition result.ownership_share equals 1.0
  # Sin el salto de letra acreditado, el certificado inscrito y el número de inscripción en la
  # declaración (números 3 y 4) no hay deducción, ni por las obras ni por los honorarios.
  definition result.requirements_met equals false
  assertion result.energy_efficiency_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Cero:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Cero:
  definition result.works_deduction_base equals $0
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Las dos bases a cero: el 15 % de nada son cero euros y los honorarios tampoco existen.
  assertion result.energy_efficiency_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Un_Centimo:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Un_Centimo:
  definition result.works_deduction_base equals $0.01
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Un céntimo invertido: el 15 % son 0,0015 euros y el redondeo único los deja en cero céntimos.
  assertion result.energy_efficiency_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Porcentaje_Quince:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Porcentaje_Quince:
  definition result.works_deduction_base equals $1,000.00
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # El 15 % del art. 5.Dieciocho.1.a) sobre 1.000 euros son 150, muy por debajo de la base máxima.
  assertion result.energy_efficiency_works_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Maxima_U_Menos:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Maxima_U_Menos:
  definition result.works_deduction_base equals $8,999.99
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u-0.01 de la base máxima de 9.000 euros: el 15 % de 8.999,99 son 1.349,9985 y el redondeo
  # único de la conversión a `money` los lleva a 1.350,00, el mismo importe que en el límite.
  assertion result.energy_efficiency_works_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Maxima_U:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Maxima_U:
  definition result.works_deduction_base equals $9,000.00
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u de la base máxima: el 15 % de 9.000 son 1.350 euros exactos y la base cabe justa en el tope.
  assertion result.energy_efficiency_works_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Maxima_U_Mas:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Maxima_U_Mas:
  definition result.works_deduction_base equals $9,000.01
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u+0.01 de la base máxima: el céntimo que excede de 9.000 ya no se computa, así que el importe
  # se queda en los 1.350,00 del límite en lugar de crecer.
  assertion result.energy_efficiency_works_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Maxima_Base_Alta:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Maxima_Base_Alta:
  definition result.works_deduction_base equals $20,000.00
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # El tope de 9.000 euros muerde: el 15 % de 20.000 serían 3.000 euros y la base acotada deja la
  # deducción en 1.350.
  assertion result.energy_efficiency_works_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Sin_Tope:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Sin_Tope:
  definition result.works_deduction_base equals $8,000.00
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Por debajo de la base máxima el tope no interviene: el 15 % de 8.000 son 1.200 euros.
  assertion result.energy_efficiency_works_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Honorarios_U_Menos:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Honorarios_U_Menos:
  definition result.works_deduction_base equals $0
  definition result.certificate_fees_and_rates equals $149.99
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u-0.01 del tope de 150 euros de la letra b): los honorarios y tasas se deducen al 100 % y aún
  # no alcanzan el límite.
  assertion result.energy_efficiency_works_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Honorarios_U:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Honorarios_U:
  definition result.works_deduction_base equals $0
  definition result.certificate_fees_and_rates equals $150.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u del tope de 150 euros: los honorarios coinciden exactamente con el límite.
  assertion result.energy_efficiency_works_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Honorarios_U_Mas:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Honorarios_U_Mas:
  definition result.works_deduction_base equals $0
  definition result.certificate_fees_and_rates equals $150.01
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # u+0.01 del tope de 150 euros: el céntimo que excede se queda fuera de la deducción.
  assertion result.energy_efficiency_works_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Honorarios_Prorrateados_Tope:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Honorarios_Prorrateados_Tope:
  definition result.works_deduction_base equals $0
  definition result.certificate_fees_and_rates equals $200.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  # El límite y el importe se prorratean los dos (nota 6): 150 euros de tope por la cuota de 0,5 son
  # 75, que es menos que los 100 euros que daría el importe sin acotar. Un `u+0.01` del tope con
  # cuota 0,5 se queda en el mismo importe legal.
  assertion result.energy_efficiency_works_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Honorarios_Prorrateados:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Honorarios_Prorrateados:
  definition result.works_deduction_base equals $0
  definition result.certificate_fees_and_rates equals $100.00
  definition result.ownership_share equals 0.5
  definition result.requirements_met equals true
  # Por debajo del tope el prorrateo solo reparte el gasto: el copropietario deduce su mitad de los
  # 100 euros de honorarios y tasas.
  assertion result.energy_efficiency_works_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Honorarios_Prorrateo_Cero:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Honorarios_Prorrateo_Cero:
  definition result.works_deduction_base equals $0
  definition result.certificate_fees_and_rates equals $150.00
  definition result.ownership_share equals 0.0
  definition result.requirements_met equals true
  # Porcentaje de titularidad nulo: el contribuyente no soportó los honorarios del certificado.
  assertion result.energy_efficiency_works_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Suma_De_Las_Dos_Letras:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Suma_De_Las_Dos_Letras:
  definition result.works_deduction_base equals $5,000.00
  definition result.certificate_fees_and_rates equals $150.01
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Las dos letras del número 1 se suman con su propio redondeo final (nota 5): 750 euros del 15 %
  # de 5.000 y 150 de los honorarios acotados.
  assertion result.energy_efficiency_works_deduction = $900.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Redondeo_Independiente:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Redondeo_Independiente:
  definition result.works_deduction_base equals $1,234.56
  definition result.certificate_fees_and_rates equals $100.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # El 15 % de 1.234,56 son 185,184 y se redondea a 185,18 en su propia conversión a `money`; la
  # suma con los 100,00 euros de honorarios es exacta: 285,18.
  assertion result.energy_efficiency_works_deduction = $285.18
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Honorarios_Negativos:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Honorarios_Negativos:
  definition result.works_deduction_base equals $1,000.00
  definition result.certificate_fees_and_rates equals -$50.00
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Unos honorarios negativos son un dato fuera de dominio: la letra b) se acota en cero y solo
  # queda el 15 % de la letra a) (ADR 003 §4.1).
  assertion result.energy_efficiency_works_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2GA10_Dieciocho_Base_Negativa:
  output result scope Galicia_energy_deductions.GaliciaEnergyEfficiencyWorksDeduction
scope Test_W2GA10_Dieciocho_Base_Negativa:
  definition result.works_deduction_base equals -$5,000.00
  definition result.certificate_fees_and_rates equals $0
  definition result.ownership_share equals 1.0
  definition result.requirements_met equals true
  # Una inversión negativa no puede producir una deducción negativa: la letra a) se acota en cero.
  assertion result.energy_efficiency_works_deduction = $0.00
```
