> Using Iva_cash_basis_scope

# Tests (Coder) — W4-IVR-08. Criterio de caja: requisitos subjetivos, opción, exclusión y ámbito objetivo

El módulo no calcula ninguna magnitud: compara dos importes en `money` con dos constantes en `money`,
publica la lista de causas de exclusión que concurren y dos booleanos. No hay redondeo que ordenar
(ADR 003 §3.d), no hay divisor que blindar y no hay suelo `$0` que aplicar: los dos importes son datos
del llamador y las dos fronteras del ticket son los dos umbrales del texto.

Fronteras probadas, con los tres literales de `AGENTS.md` §3:

- **$2,000,000.00**, el volumen de operaciones del año natural anterior (art. 163 decies.uno y RIVA 61
  nonies, párrafo primero). El precepto dice que quien **no** haya superado el importe puede aplicar el
  régimen, y la exclusión del Reglamento alcanza a quien lo haya superado: el importe exacto del umbral
  **no** excluye, de modo que `u-0.01` y `u` dejan la lista vacía y solo `u+0.01` excluye.
- **$100,000.00**, los cobros en efectivo respecto de un mismo destinatario (art. 163 decies.cinco,
  concretado por RIVA 61 nonies, párrafo tercero), con la misma comparación estricta.
- **$0**, probado en `$0` y en `$0.01` en los dos importes a la vez.

Las dos clases de entrada del ticket se cubren así: `negative_money` con un volumen y unos cobros
negativos, que no superan ningún umbral y no generan causa de exclusión; y `empty_and_singleton_list`
con la lista vacía de los casos sin causa y con la lista de un solo elemento de cada causa aislada.

Los valores esperados están calculados a mano desde los arts. 163 decies a 163 duodecies de la LIVA y
61 septies a 61 nonies del RIVA, y desde el ADR 027 §3.2 para la renuncia y para el art. 163 decies.tres,
sin ejecutar el módulo.

| Bloque | Casos | Qué fija |
| :--- | :--- | :--- |
| Frontera de $2,000,000.00 | 1, 2, 3 | El umbral del art. 163 decies.uno es estricto sobre el importe exacto. |
| Frontera de $100,000.00 | 4, 5, 6 | El umbral de RIVA 61 nonies, párrafo tercero, es estricto sobre el importe exacto. |
| `$0` y `$0.01` | 7, 8 | El extremo inferior de los dos importes no genera causa de exclusión. |
| Opción y renuncia | 9, 10, 11, 12 | La renuncia publica `NoOptionForTheRegime` y `applicable` nunca es falso con la lista vacía (ADR 027 §3.2). |
| Art. 163 decies.tres | 13, 14 | El apartado tres suspende la comparación del volumen del apartado uno, y solo esa. |
| `negative_money` | 15 | Un importe negativo no supera ningún umbral y conserva su signo en la entrada. |
| Causas concurrentes | 16 | Las causas se publican todas, en el orden de la enumeración congelada. |
| Ámbito objetivo | 17, 18, 19, 20 | El territorio es la regla general y la exclusión del art. 163 duodecies.dos la excepción; `Absent` no excluye. |

## 1. La frontera de $2,000,000.00 en el volumen de operaciones

```catala
#[test]
declaration scope Test_W4IVR08Coder_Volumen_U_Menos:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Volumen_U_Menos:
  # Art. 163 decies.uno: «cuyo volumen de operaciones durante el año natural anterior no haya superado
  # los 2.000.000 de euros». u-0.01 no supera el umbral y el sujeto pasivo, que ha optado, aplica el
  # régimen.
  definition result.prior_year_operations_volume equals $1,999,999.99
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Volumen_U:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Volumen_U:
  # Art. 163 decies.uno: el importe exacto de los 2.000.000 de euros todavía «no haya superado» el
  # umbral, así que no hay causa de exclusión.
  definition result.prior_year_operations_volume equals $2,000,000.00
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Volumen_U_Mas:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Volumen_U_Mas:
  # Art. 163 decies.uno leído con RIVA 61 nonies, párrafo primero: u+0.01 supera el umbral y el sujeto
  # pasivo queda excluido aunque haya optado. La lista es de un solo elemento (borde
  # `empty_and_singleton_list`).
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [PriorYearOperationsVolumeExceeded]
  assertion result.applicable = false
```

## 2. La frontera de $100,000.00 en los cobros en efectivo

```catala
#[test]
declaration scope Test_W4IVR08Coder_Cobros_U_Menos:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Cobros_U_Menos:
  # Art. 163 decies.cinco con RIVA 61 nonies, párrafo tercero: u-0.01 no «supere la cuantía de 100.000
  # euros» y no excluye.
  definition result.prior_year_operations_volume equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $99,999.99
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Cobros_U:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Cobros_U:
  # Art. 163 decies.cinco con RIVA 61 nonies, párrafo tercero: el importe exacto de 100.000 euros no
  # supera la cuantía y no excluye.
  definition result.prior_year_operations_volume equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Cobros_U_Mas:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Cobros_U_Mas:
  # Art. 163 decies.cinco con RIVA 61 nonies, párrafo tercero: u+0.01 supera la cuantía de 100.000
  # euros de cobros en efectivo de un mismo destinatario y excluye del régimen.
  definition result.prior_year_operations_volume equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [CashCollectionsFromTheSameRecipientExceeded]
  assertion result.applicable = false
```

## 3. Los dos importes en $0 y en $0.01

```catala
#[test]
declaration scope Test_W4IVR08Coder_Dos_Importes_En_Cero:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Dos_Importes_En_Cero:
  # El extremo inferior de los dos importes del ticket: un volumen de operaciones y unos cobros nulos no
  # superan ninguno de los dos umbrales y el sujeto pasivo que ha optado aplica el régimen.
  definition result.prior_year_operations_volume equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Dos_Importes_En_Un_Centimo:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Dos_Importes_En_Un_Centimo:
  # Un céntimo sigue muy por debajo de los dos umbrales: 2.000.000 de euros de volumen y 100.000 euros
  # de cobros en efectivo.
  definition result.prior_year_operations_volume equals $0.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

## 4. La opción y la renuncia (art. 163 undecies; RIVA 61 octies)

```catala
#[test]
declaration scope Test_W4IVR08Coder_Sin_Opcion:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Sin_Opcion:
  # Art. 163 undecies: el régimen exige «opten por su aplicación». Sin opción no hay régimen y la causa
  # que lo explica es `NoOptionForTheRegime`, de modo que `applicable` no es falso con la lista vacía
  # (ADR 027 §3.2).
  definition result.prior_year_operations_volume equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals false
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [NoOptionForTheRegime]
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Renuncia:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Renuncia:
  # Art. 163 undecies: «La opción se entenderá prorrogada salvo renuncia»; RIVA 61 octies: la renuncia
  # se comunica en la declaración censal de diciembre. La renuncia destruye la prórroga aunque el sujeto
  # pasivo hubiera optado, y publica `NoOptionForTheRegime` (ADR 027 §3.2).
  definition result.prior_year_operations_volume equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals true
  assertion result.exclusion_causes = [NoOptionForTheRegime]
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Renuncia_Sin_Opcion_Previa:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Renuncia_Sin_Opcion_Previa:
  # Art. 163 undecies y ADR 027 §3.2: renunciar sin opción previa no añade una segunda causa. Las dos
  # formas de no tener opción vigente —no haber optado y haber renunciado— comparten la única variante
  # del género, así que la lista sigue teniendo un solo elemento.
  definition result.prior_year_operations_volume equals $0
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals false
  definition result.renounced_the_regime equals true
  assertion result.exclusion_causes = [NoOptionForTheRegime]
  assertion result.applicable = false
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Renuncia_Con_Volumen_Excedido:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Renuncia_Con_Volumen_Excedido:
  # Art. 163 decies.uno y art. 163 undecies con ADR 027 §3.4: las dos causas concurren y se publican en
  # el orden de la enumeración congelada, el volumen antes que la falta de opción.
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals true
  assertion result.exclusion_causes =
    [PriorYearOperationsVolumeExceeded; NoOptionForTheRegime]
  assertion result.applicable = false
```

## 5. El artículo 163 decies.tres suspende la comparación del apartado uno

```catala
#[test]
declaration scope Test_W4IVR08Coder_Sin_Actividad_Previa_Con_Volumen:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Sin_Actividad_Previa_Con_Volumen:
  # Art. 163 decies.tres: «Cuando el sujeto pasivo no hubiera iniciado la realización de actividades …
  # en el año natural anterior, podrá aplicar este régimen especial en el año natural en curso». El
  # apartado uno mide el volumen «durante el año natural anterior», que en este supuesto no existe, así
  # que el apartado tres suspende la comparación: con un volumen por encima de los dos millones la lista
  # siguen vacía y el régimen se aplica (ADR 027 §3.2).
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals true
  definition result.cash_collections_from_the_same_recipient equals $0
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Sin_Actividad_Previa_Con_Cobros:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Sin_Actividad_Previa_Con_Cobros:
  # Art. 163 decies.tres frente al apartado cinco: la suspensión alcanza solo al volumen del apartado
  # uno. Los cobros en efectivo de un mismo destinatario son una exclusión propia y con u+0.01 siguen
  # excluyendo al sujeto pasivo que no había iniciado actividad antes del año en curso.
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals true
  definition result.cash_collections_from_the_same_recipient equals $100,000.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = [CashCollectionsFromTheSameRecipientExceeded]
  assertion result.applicable = false
```

## 6. La clase `negative_money`

```catala
#[test]
declaration scope Test_W4IVR08Coder_Importes_Negativos:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Importes_Negativos:
  # Un volumen de operaciones y unos cobros negativos son un dato fuera del dominio de la ley: no
  # superan ningún umbral y no generan causa de exclusión. El `scope` no los corrige ni inventa un
  # resultado, y el importe negativo se lee tal cual.
  definition result.prior_year_operations_volume equals -$1,000.00
  definition result.activity_started_in_the_prior_year equals true
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals -$1,000.00
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes = []
  assertion result.applicable = true
```

## 7. Las dos causas del artículo 163 decies concurren

```catala
#[test]
declaration scope Test_W4IVR08Coder_Volumen_Y_Cobros_Excedidos:
  output result scope Iva_cash_basis_scope.IvaCashBasisApplicability

scope Test_W4IVR08Coder_Volumen_Y_Cobros_Excedidos:
  # Art. 163 decies.uno y cinco: los dos requisitos del precepto se incumplen a la vez y la lista
  # publica las dos causas en el orden de la enumeración congelada, con la opción vigente.
  definition result.prior_year_operations_volume equals $2,000,000.01
  definition result.activity_started_in_the_prior_year equals false
  definition result.activity_not_started_before_the_current_year equals false
  definition result.cash_collections_from_the_same_recipient equals $100,000.01
  definition result.opted_for_the_regime equals true
  definition result.renounced_the_regime equals false
  assertion result.exclusion_causes =
    [PriorYearOperationsVolumeExceeded; CashCollectionsFromTheSameRecipientExceeded]
  assertion result.applicable = false
```

## 8. El ámbito objetivo (art. 163 duodecies)

```catala
#[test]
declaration scope Test_W4IVR08Coder_Operacion_Cubierta:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_W4IVR08Coder_Operacion_Cubierta:
  # Art. 163 duodecies.uno: la operación se entiende realizada en el territorio de aplicación del
  # Impuesto y no concurre ninguna de las seis letras del apartado dos (`Absent`), así que el régimen
  # se refiere a ella.
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Absent
  assertion result.operation_covered_by_the_regime = true
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Importacion_Excluida:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_W4IVR08Coder_Importacion_Excluida:
  # Art. 163 duodecies.dos.e): «Las importaciones y las operaciones asimiladas a las importaciones»
  # quedan excluidas del régimen, también cuando la operación se entiende realizada en el territorio de
  # aplicación del Impuesto.
  definition result.operation_performed_in_the_application_territory equals true
  definition result.operation_exclusion equals Present content ImportationOrOperationAssimilatedToAnImportation
  assertion result.operation_covered_by_the_regime = false
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Fuera_Del_Territorio:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_W4IVR08Coder_Fuera_Del_Territorio:
  # Art. 163 duodecies.uno: el régimen alcanza a «las operaciones que se entiendan realizadas en el
  # territorio de aplicación del Impuesto». Sin esa condición la operación no está cubierta, aunque no
  # concurra ninguna de las exclusiones del apartado dos.
  definition result.operation_performed_in_the_application_territory equals false
  definition result.operation_exclusion equals Absent
  assertion result.operation_covered_by_the_regime = false
```

```catala
#[test]
declaration scope Test_W4IVR08Coder_Adquisicion_Intracomunitaria_Excluida:
  output result scope Iva_cash_basis_scope.IvaCashBasisObjectiveScope

scope Test_W4IVR08Coder_Adquisicion_Intracomunitaria_Excluida:
  # Art. 163 duodecies.dos.c): «Las adquisiciones intracomunitarias de bienes» quedan excluidas. La
  # excepción del apartado dos y la regla general del territorio llevan al mismo resultado y la cadena
  # de `label`/`exception` no produce ningún conflicto.
  definition result.operation_performed_in_the_application_territory equals false
  definition result.operation_exclusion equals Present content IntraCommunityAcquisition
  assertion result.operation_covered_by_the_regime = false
```
