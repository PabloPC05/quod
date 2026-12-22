> Using Andalucia_transport_rate

# Pruebas de CCAA_ANDALUCIA:2026:art-57

```catala
#[test]
declaration scope Test_AndaluciaTransportRate_1:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_1:
  definition result.heading equals 0
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AndaluciaTransportRate_2:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_2:
  definition result.heading equals 3
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AndaluciaTransportRate_3:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_3:
  definition result.heading equals 4
  assertion result.applicable = true
  assertion result.applicable_rate = 0.1475

#[test]
declaration scope Test_AndaluciaTransportRate_4:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_4:
  definition result.heading equals 5
  assertion result.applicable = true
  assertion result.applicable_rate = 0.12

#[test]
declaration scope Test_AndaluciaTransportRate_5:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_5:
  definition result.heading equals 6
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AndaluciaTransportRate_6:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_6:
  definition result.heading equals 8
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AndaluciaTransportRate_7:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_7:
  definition result.heading equals 9
  assertion result.applicable = true
  assertion result.applicable_rate = 0.1475

#[test]
declaration scope Test_AndaluciaTransportRate_8:
  output result scope Andalucia_transport_rate.AndaluciaTransportRate

scope Test_AndaluciaTransportRate_8:
  definition result.heading equals 10
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
