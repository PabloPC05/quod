> Using LaRioja_foster_care_deduction
> Using Fiscal_types

# Tests de frontera — W2-LR-07. Deducción por menor en acogimiento familiar o guarda con fines de adopción (art. 32.4 de la Ley 10/2017 de La Rioja)

Los importes esperados están calculados a mano desde el texto del artículo, sin ejecutar el módulo.
Todos los supuestos de las secciones 1 a 5 son de declaración conjunta con un solo contribuyente
salvo donde se indique otra cosa, de modo que el resultado es la suma de las cuantías legales sin
ningún prorrateo.

**Cómo se prueban los dos umbrales del ticket.** Los umbrales son de días, no de dinero, así que no
existen los puntos `u - 0.01` y `u + 0.01`: el día es la unidad mínima del dato y los vecinos de un
umbral entero son `u - 1` y `u + 1`. El umbral de 90 días se prueba en 89, 90 y 91 días de una
estancia, y también sobre la suma del grupo de estancias cortas en 90 y 93 días; el de 183 días, en
182, 183 y 184 días de una estancia y en 181, 182 y 183 días de la suma del grupo.

**Las dos cuantías fijas se prueban al céntimo por los dos lados**, porque son techos de una
deducción de importe fijo: `$150.00` en `$149.99` y `$150.01`, y `$300.00` en `$299.99` y `$300.01`.
El suelo `$0` se prueba en `$0.00` —ni un céntimo, ni un céntimo negativo— y con la cota `$0.01`, que
es el primer importe que ya no es cero.

**Las clases de entrada del ticket** se cubren en la sección 6: `empty_and_singleton_list` con la
lista vacía y con listas de un solo menor; `zero_divisor` con `taxpayers_sharing_deduction` a cero,
que es la precondición del contrato que alimenta el divisor del prorrateo.

## 1. Umbral de 90 días — estancia de un solo menor

```catala
#[test]
declaration scope Test_W2LR07_Coder_Estancia_89_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Estancia_89_Dias:
  # Art. 32.4, párrafo tercero y cuarto: con 89 días de convivencia la estancia no llega al tramo
  # de 150 euros —«superior a 90 días» es `>` (ADR 003 §1.1)— y la suma del grupo tampoco supera los
  # 90 días, así que no hay deducción.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 89
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction >= $0.00
  assertion result.foster_care_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Estancia_90_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Estancia_90_Dias:
  # Art. 32.4, párrafo cuarto: el umbral exacto de 90 días queda fuera de los dos tramos del párrafo
  # tercero («fuese inferior a 183 días y superior a 90 días») y no supera el plazo del grupo
  # («siempre que la suma de los periodos de los distintos acogimientos sí supere, al menos, dicho
  # plazo»): la frontera pertenece al tramo inferior y no devenga nada.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 90
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction >= $0.00
  assertion result.foster_care_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Estancia_91_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Estancia_91_Dias:
  # Art. 32.4, párrafo tercero: «Si el tiempo de convivencia durante el periodo impositivo fuese
  # inferior a 183 días y superior a 90 días, la deducción será de 150 euros por cada menor acogido».
  # Un día más de convivencia ya devenga, y el importe se fija por los dos lados del céntimo.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 91
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction > $149.99
  assertion result.foster_care_deduction < $150.01
```

## 2. Umbral de 183 días — estancia de un solo menor

```catala
#[test]
declaration scope Test_W2LR07_Coder_Estancia_182_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Estancia_182_Dias:
  # Art. 32.4, párrafo tercero: con 182 días el tiempo de convivencia sigue siendo «inferior a 183
  # días y superior a 90 días», de modo que la deducción es de 150 euros.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 182
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction > $149.99
  assertion result.foster_care_deduction < $150.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Estancia_183_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Estancia_183_Dias:
  # Art. 32.4, párrafo primero y tercero: «haber convivido ... 183 o más días» es `>= 183`, así que
  # el día exacto devenga los 300 euros y no los 150 (ADR 003 §1.1: «igual o superior a U»).
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 183
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Estancia_184_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Estancia_184_Dias:
  # Art. 32.4, párrafo primero: por encima de 183 días la cuantía se mantiene en 300 euros por menor
  # y no crece con los días.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 184
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

## 3. Agregación de estancias cortas — los tres ejemplos del Manual

```catala
#[test]
declaration scope Test_W2LR07_Coder_Tres_Estancias_De_40_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Tres_Estancias_De_40_Dias:
  # Art. 32.4, párrafo cuarto y primer ejemplo del Manual de Renta: tres acogimientos de 40 días —120
  # en total, ninguno por encima de 90— devengan la deducción correspondiente al grupo, 150 euros, y
  # no 450 (no hay una cuantía por menor en el grupo).
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 40
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 40
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 40
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction > $149.99
  assertion result.foster_care_deduction < $150.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Tres_Estancias_De_70_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Tres_Estancias_De_70_Dias:
  # Art. 32.4, párrafo cuarto y segundo ejemplo del Manual: 70 + 70 + 70 = 210 días, que alcanza los
  # 183 y aplica al grupo el tramo de 300 euros, no el de 150.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 70
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 70
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 70
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Estancia_Larga_Mas_Dos_Cortas:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Estancia_Larga_Mas_Dos_Cortas:
  # Art. 32.4, párrafos tercero y cuarto y tercer ejemplo del Manual: un acogimiento de 200 días
  # devenga 300 euros por su tramo y los dos de 60 días (120 en total) forman el grupo, que devenga
  # 150; la deducción es 300 + 150 = 450 euros.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 60
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 60
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $450.00
  assertion result.foster_care_deduction > $449.99
  assertion result.foster_care_deduction < $450.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Grupo_Suma_90_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Grupo_Suma_90_Dias:
  # Art. 32.4, párrafo cuarto: dos estancias de 45 días suman exactamente 90, y el texto exige que la
  # suma «sí supere» el plazo —`>`, ADR 003 §1.1—, de modo que la frontera del grupo no devenga.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 45
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 45
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction >= $0.00
  assertion result.foster_care_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Grupo_Suma_93_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Grupo_Suma_93_Dias:
  # Art. 32.4, párrafo cuarto: tres estancias de 31 días suman 93, un solo día por encima del plazo
  # del grupo, y ya devengan los 150 euros del tramo inferior.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 31
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 31
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 31
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction > $149.99
  assertion result.foster_care_deduction < $150.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Grupo_Suma_181_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Grupo_Suma_181_Dias:
  # Art. 32.4, párrafo cuarto con los tramos del párrafo tercero: 60 + 60 + 61 = 181 días, por debajo
  # de 183, de modo que el grupo devenga los 150 euros y no los 300.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 60
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 60
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 61
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction > $149.99
  assertion result.foster_care_deduction < $150.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Grupo_Suma_182_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Grupo_Suma_182_Dias:
  # Art. 32.4, párrafo cuarto: 60 + 61 + 61 = 182 días en el grupo, el día anterior al tramo alto de
  # los 183, y la deducción sigue siendo de 150 euros.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 60
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 61
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 61
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction > $149.99
  assertion result.foster_care_deduction < $150.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Grupo_Suma_183_Dias:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Grupo_Suma_183_Dias:
  # Art. 32.4, párrafo cuarto: 61 + 61 + 61 = 183 días, el umbral exacto del tramo alto, que el grupo
  # alcanza y hace devengar 300 euros.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 61
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 61
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 61
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

## 4. Adopción por la misma familia dentro del período

```catala
#[test]
declaration scope Test_W2LR07_Coder_Menor_Adoptado_En_El_Periodo:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Menor_Adoptado_En_El_Periodo:
  # Art. 32.4, párrafo quinto: «No procederá la deducción por acogimiento familiar cuando se hubiese
  # producido la adopción del menor por la misma familia durante el periodo impositivo». El menor
  # convivió 200 días, pero su adopción en el período le quita los 300 euros.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: true
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction >= $0.00
  assertion result.foster_care_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Menor_Adoptado_No_Computa_En_El_Grupo:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Menor_Adoptado_No_Computa_En_El_Grupo:
  # Art. 32.4, párrafos cuarto y quinto: los tres acogimientos son de 40 días, pero uno de los menores
  # fue adoptado en el período y no computa; la suma baja de 120 a 80 días, que no supera el plazo, y
  # la deducción se queda en cero. Sin el párrafo quinto serían 150 euros.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 40
       -- adopted_by_same_family_in_period: true
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 40
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 40
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction >= $0.00
  assertion result.foster_care_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Adoptado_No_Resta_Al_Otro_Menor:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Adoptado_No_Resta_Al_Otro_Menor:
  # Art. 32.4, párrafos primero y quinto: el menor adoptado en el período no devenga, pero tampoco
  # anula al que sí: los 200 días del primero siguen dando 300 euros y el segundo aporta cero.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 100
       -- adopted_by_same_family_in_period: true
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

## 5. Modalidad de tributación y reparto entre declarantes

```catala
#[test]
declaration scope Test_W2LR07_Coder_Conjunta_Importe_Integro:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Conjunta_Importe_Integro:
  # Art. 32.4, párrafo segundo: el 50 % solo se aplica «si se optase por declaraciones individuales»;
  # en la declaración conjunta la declaración es una sola y la deducción entra entera, aunque el
  # llamador declare dos contribuyentes con derecho sobre el mismo menor.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Individual_Dos_Declarantes_50_Por_Ciento:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Individual_Dos_Declarantes_50_Por_Ciento:
  # Art. 32.4, párrafo segundo: «Si se optase por declaraciones individuales, cada uno de los
  # contribuyentes con derecho a la deducción se aplicará el 50 % de la misma». Con dos declarantes
  # cada uno aplica la mitad de los 300 euros: 150.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $150.00
  assertion result.foster_care_deduction > $149.99
  assertion result.foster_care_deduction < $150.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Individual_Tres_Declarantes:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Individual_Tres_Declarantes:
  # Art. 32.4, párrafo segundo: el reparto es por partes iguales entre los contribuyentes con
  # derecho, y con tres declarantes cada uno aplica un tercio de los 300 euros, 100, de modo que la
  # deducción no se multiplica por tres.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.foster_care_deduction = $100.00
  assertion result.foster_care_deduction > $99.99
  assertion result.foster_care_deduction < $100.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Individual_Un_Solo_Declarante:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Individual_Un_Solo_Declarante:
  # Art. 32.4, párrafo segundo: con un solo contribuyente con derecho el reparto por partes iguales
  # le deja la deducción entera —300 euros—, que es el límite superior del prorrateo: la fracción no
  # pasa de 1 (ADR 003 §3.e.2).
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Individual_Prorratea_Tambien_El_Grupo:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Individual_Prorratea_Tambien_El_Grupo:
  # Art. 32.4, párrafos segundo y cuarto: el 50 % se aplica a la deducción completa, también a la
  # cuantía del grupo de estancias cortas. 300 (estancia de 200 días) + 150 (grupo de 120 días) =
  # 450, y la mitad son 225.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 60
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 60
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.foster_care_deduction = $225.00
  assertion result.foster_care_deduction > $224.99
  assertion result.foster_care_deduction < $225.01
```

## 6. Suelo cero y clases de entrada del ticket

```catala
#[test]
declaration scope Test_W2LR07_Coder_Lista_Vacia:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Lista_Vacia:
  # Clase `empty_and_singleton_list`, extremo inferior: sin ningún menor en acogimiento no hay
  # deducción. El suelo es exactamente cero y no un céntimo negativo.
  definition result.foster_placements equals []
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction >= $0.00
  assertion result.foster_care_deduction < $0.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Divisor_Cero:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Divisor_Cero:
  # Clase `zero_divisor` y ADR 003 §4.4: `taxpayers_sharing_deduction` es el divisor del reparto y
  # su precondición es >= 1; con un cero fuera de contrato el divisor se acota a 1 y el declarante
  # individual se queda la deducción entera, sin romper el cálculo.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 200
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.foster_care_deduction = $300.00
  assertion result.foster_care_deduction > $299.99
  assertion result.foster_care_deduction < $300.01
```

```catala
#[test]
declaration scope Test_W2LR07_Coder_Dias_Negativos:
  output result scope LaRioja_foster_care_deduction.LaRiojaFosterCareDeduction

scope Test_W2LR07_Coder_Dias_Negativos:
  # Art. 32.4 y ADR 003 §4.1: un número de días negativo es un dato fuera de dominio del llamador y
  # no puede restar de la suma del grupo; la deducción se queda en el suelo de cero.
  definition result.foster_placements equals
    [LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: -5
       -- adopted_by_same_family_in_period: false
     };
     LaRioja_foster_care_deduction.LaRiojaFosterPlacement {
       -- cohabitation_days: 40
       -- adopted_by_same_family_in_period: false
     }]
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.foster_care_deduction = $0.00
  assertion result.foster_care_deduction >= $0.00
  assertion result.foster_care_deduction < $0.01
```
