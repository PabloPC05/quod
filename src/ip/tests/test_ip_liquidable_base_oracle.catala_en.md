> Using Ip_liquidable_base

# Tests (Oracle) — W5-IP-16

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — arts. 28.uno y 28.dos

El mínimo aprobado sustituye al supletorio; el mínimo supletorio es 700.000 euros. Se prueba el cero y los cuatro puntos en torno a 700.000.

```catala
#[test]
declaration scope Test_W5IP16_Base_Cero_Oracle:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_W5IP16_Base_Cero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP16_Bajo_Minimo_Oracle:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_W5IP16_Bajo_Minimo_Oracle:
  definition result.taxable_base equals $699,999.99
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP16_En_Minimo_Oracle:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_W5IP16_En_Minimo_Oracle:
  definition result.taxable_base equals $700,000.00
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP16_Sobre_Minimo_Oracle:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_W5IP16_Sobre_Minimo_Oracle:
  definition result.taxable_base equals $700,000.01
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.01
```

```catala
#[test]
declaration scope Test_W5IP16_Negativo_Oracle:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_W5IP16_Negativo_Oracle:
  definition result.taxable_base equals -$1.00
  definition result.exempt_minimum equals $700,000.00
  assertion result.liquidable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP16_Minimo_Regional_Oracle:
  output result scope Ip_liquidable_base.IpLiquidableBase

scope Test_W5IP16_Minimo_Regional_Oracle:
  definition result.taxable_base equals $800,000.00
  definition result.exempt_minimum equals $500,000.00
  assertion result.liquidable_base = $300,000.00
```
