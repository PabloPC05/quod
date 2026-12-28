> Using Ip_cantabria
> Using Fiscal_types
> Using Fiscal_math

# Tests (Coder) — W7-IPC-06 — Ip_cantabria

```catala

#[test]
declaration scope Test_Ip_cantabria_Boundary_0:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_0:
  definition result.liquidable_base equals $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Ip_cantabria_Boundary_1:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_1:
  definition result.liquidable_base equals $0.01
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Ip_cantabria_Boundary_2:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_2:
  definition result.liquidable_base equals $167,129.44
  assertion result.regional_gross_tax = $401.11

#[test]
declaration scope Test_Ip_cantabria_Boundary_3:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_3:
  definition result.liquidable_base equals $167,129.45
  assertion result.regional_gross_tax = $401.11

#[test]
declaration scope Test_Ip_cantabria_Boundary_4:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_4:
  definition result.liquidable_base equals $167,129.46
  assertion result.regional_gross_tax = $401.11

#[test]
declaration scope Test_Ip_cantabria_Boundary_5:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_5:
  definition result.liquidable_base equals $334,252.87
  assertion result.regional_gross_tax = $1,002.75

#[test]
declaration scope Test_Ip_cantabria_Boundary_6:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_6:
  definition result.liquidable_base equals $334,252.88
  assertion result.regional_gross_tax = $1,002.75

#[test]
declaration scope Test_Ip_cantabria_Boundary_7:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_7:
  definition result.liquidable_base equals $334,252.89
  assertion result.regional_gross_tax = $1,002.75

#[test]
declaration scope Test_Ip_cantabria_Boundary_8:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_8:
  definition result.liquidable_base equals $668,499.74
  assertion result.regional_gross_tax = $3,041.66

#[test]
declaration scope Test_Ip_cantabria_Boundary_9:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_9:
  definition result.liquidable_base equals $668,499.75
  assertion result.regional_gross_tax = $3,041.66

#[test]
declaration scope Test_Ip_cantabria_Boundary_10:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_10:
  definition result.liquidable_base equals $668,499.76
  assertion result.regional_gross_tax = $3,041.66

#[test]
declaration scope Test_Ip_cantabria_Boundary_11:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_11:
  definition result.liquidable_base equals $699,999.99
  assertion result.regional_gross_tax = $3,385.01

#[test]
declaration scope Test_Ip_cantabria_Boundary_12:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_12:
  definition result.liquidable_base equals $700,000.00
  assertion result.regional_gross_tax = $3,385.01

#[test]
declaration scope Test_Ip_cantabria_Boundary_13:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_13:
  definition result.liquidable_base equals $700,000.01
  assertion result.regional_gross_tax = $3,385.01

#[test]
declaration scope Test_Ip_cantabria_Boundary_14:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_14:
  definition result.liquidable_base equals $1,336,999.50
  assertion result.regional_gross_tax = $10,328.31

#[test]
declaration scope Test_Ip_cantabria_Boundary_15:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_15:
  definition result.liquidable_base equals $1,336,999.51
  assertion result.regional_gross_tax = $10,328.31

#[test]
declaration scope Test_Ip_cantabria_Boundary_16:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_16:
  definition result.liquidable_base equals $1,336,999.52
  assertion result.regional_gross_tax = $10,328.31

#[test]
declaration scope Test_Ip_cantabria_Boundary_17:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_17:
  definition result.liquidable_base equals $2,673,999.00
  assertion result.regional_gross_tax = $31,319.20

#[test]
declaration scope Test_Ip_cantabria_Boundary_18:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_18:
  definition result.liquidable_base equals $2,673,999.01
  assertion result.regional_gross_tax = $31,319.20

#[test]
declaration scope Test_Ip_cantabria_Boundary_19:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_19:
  definition result.liquidable_base equals $2,673,999.02
  assertion result.regional_gross_tax = $31,319.20

#[test]
declaration scope Test_Ip_cantabria_Boundary_20:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_20:
  definition result.liquidable_base equals $5,347,998.02
  assertion result.regional_gross_tax = $86,403.58

#[test]
declaration scope Test_Ip_cantabria_Boundary_21:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_21:
  definition result.liquidable_base equals $5,347,998.03
  assertion result.regional_gross_tax = $86,403.58

#[test]
declaration scope Test_Ip_cantabria_Boundary_22:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_22:
  definition result.liquidable_base equals $5,347,998.04
  assertion result.regional_gross_tax = $86,403.58

#[test]
declaration scope Test_Ip_cantabria_Boundary_23:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_23:
  definition result.liquidable_base equals $10,695,996.05
  assertion result.regional_gross_tax = $222,242.73

#[test]
declaration scope Test_Ip_cantabria_Boundary_24:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_24:
  definition result.liquidable_base equals $10,695,996.06
  assertion result.regional_gross_tax = $222,242.73

#[test]
declaration scope Test_Ip_cantabria_Boundary_25:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Boundary_25:
  definition result.liquidable_base equals $10,695,996.07
  assertion result.regional_gross_tax = $222,242.73

#[test]
declaration scope Test_Ip_cantabria_Negative_Base:
  output result scope Ip_cantabria.IpCantabriaRegionalGrossTax

scope Test_Ip_cantabria_Negative_Base:
  definition result.liquidable_base equals -$100.00
  assertion result.regional_gross_tax = $0.00
```
