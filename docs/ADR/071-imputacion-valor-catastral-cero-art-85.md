# ADR-071: Valor catastral cero o no positivo en imputación de rentas inmobiliarias (art. 85.1 LIRPF)

- **Fecha:** 2026-12-23
- **Estado:** Aceptado
- **Artículos afectados:** LIRPF art. 85.1, párrafo tercero (`Imputed_income_2025` / `Imputed_income`).
- **Fuentes:** `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md` (art. 85.1).

## Contexto

En `ImputedRealEstateIncome2025`, la entrada `cadastral_value` es `optional of money` y el *scope* determina `cadastral_value_missing` como `(not cadastral_value_notified) or reference_cadastral_value <= $0`, tratando `Present $0` (o un valor no positivo) igual que `Absent` para activar la regla subsidiaria del párrafo tercero del art. 85.1 LIRPF (1,1 % sobre el 50 % del mayor entre valor comprobado y valor de adquisición).

Un auditor ciego (`L122`) señaló que el texto del art. 85.1 distingue entre carecer de valor catastral y tener valor catastral notificado, requiriendo decisión formal sobre si `Present $0` debe equipararse a ausencia de valor catastral.

## Texto legal relevante

Copia literal de `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`, artículo 85.1, párrafo tercero:

> Si a la fecha de devengo del impuesto el inmueble careciera de valor catastral o éste no hubiera sido notificado al titular, el porcentaje será del 1,1 por ciento y se aplicará sobre el 50 por ciento del mayor de los siguientes valores: el comprobado por la Administración a efectos de otros tributos o el precio, contraprestación o valor de la adquisición.

## Decisión

1. **Un inmueble urbano o rústico edificado con valor catastral determinado tiene siempre un valor catastral estrictamente positivo (`> $0`)** en el Catastro Inmobiliario (RDL 1/2004, TRLCI). En los ficheros de datos fiscales de la AEAT y en las entradas de simuladores, un valor catastral `0,00 €` (o negativo por entrada fuera de dominio) representa ausencia de valor catastral asignado o pendiente de alteración catastral, nunca un inmueble urbano valorado en cero euros.
2. En consecuencia, **`reference_cadastral_value <= $0` se equipara a carencia de valor catastral a efectos del párrafo tercero del art. 85.1 LIRPF**, activando el régimen subsidiario del 1,1 % sobre el 50 % del mayor entre el valor comprobado por la Administración y el precio, contraprestación o valor de adquisición.
3. No se modifica la `catala-metadata` congelada de `ImputedRealEstateIncome2025` ni el comportamiento probado por Coder y Oracle.
