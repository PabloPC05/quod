> Using Murcia_transport_rate

# Pruebas de CCAA_MURCIA:2026:art-14

```catala
#[test]
declaration scope Test_MurciaTransportRate_1:
  output result scope Murcia_transport_rate.MurciaTransportRate

scope Test_MurciaTransportRate_1:
  definition result.heading equals 0
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_MurciaTransportRate_2:
  output result scope Murcia_transport_rate.MurciaTransportRate

scope Test_MurciaTransportRate_2:
  definition result.heading equals 3
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_MurciaTransportRate_3:
  output result scope Murcia_transport_rate.MurciaTransportRate

scope Test_MurciaTransportRate_3:
  definition result.heading equals 4
  assertion result.applicable = true
  assertion result.applicable_rate = 0.159

#[test]
declaration scope Test_MurciaTransportRate_4:
  output result scope Murcia_transport_rate.MurciaTransportRate

scope Test_MurciaTransportRate_4:
  definition result.heading equals 5
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_MurciaTransportRate_5:
  output result scope Murcia_transport_rate.MurciaTransportRate

scope Test_MurciaTransportRate_5:
  definition result.heading equals 8
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_MurciaTransportRate_6:
  output result scope Murcia_transport_rate.MurciaTransportRate

scope Test_MurciaTransportRate_6:
  definition result.heading equals 9
  assertion result.applicable = true
  assertion result.applicable_rate = 0.159

#[test]
declaration scope Test_MurciaTransportRate_7:
  output result scope Murcia_transport_rate.MurciaTransportRate

scope Test_MurciaTransportRate_7:
  definition result.heading equals 10
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
