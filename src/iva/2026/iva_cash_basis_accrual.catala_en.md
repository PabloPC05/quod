> Module Iva_cash_basis_accrual

# W4-IVR-09 — Régimen especial del criterio de caja: devengo diferido, derecho a la deducción y efectos del concurso

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-09`; artículos: LIVA 163 terdecies, LIVA 163 quinquiesdecies, LIVA 163 sexiesdecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `8eb549bab6010a3425062999282a309b2d95257425f8d041f72579e69651866c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaCashBasisAccrual:
  # Art. 163 terdecies.uno y dos: devengo diferido al cobro. La rama la decide el constructor
  # de `collection_date` —`Absent` es «no se ha producido el cobro»— y la cuota es el tipo por
  # el importe percibido o, si no lo hubo, por `total_operation_amount`, el precio pendiente
  # (ADR 027 §5).
  input operation_date content date
  input collection_date content optional of date
  input collected_amount content money
  input total_operation_amount content money
  input vat_rate_of_the_operation content decimal
  internal deferred_accrual_deadline content date
  output vat_accrual_date content date
  output vat_accrued_in_the_period content money

declaration scope IvaCashBasisDeduction:
  # Art. 163 terdecies.tres: nacimiento, ejercicio y caducidad del derecho a la deducción. Sin
  # pago, el derecho nace con la cuota soportada entera y `paid_amount` no elige la rama
  # (ADR 027 §5).
  input operation_date content date
  input payment_date content optional of date
  input paid_amount content money
  input input_vat_amount content money
  input deduction_right_arose_on content date
  input deduction_exercised_on content date
  internal deferred_deduction_deadline content date
  output deduction_right_date content date
  output deductible_vat_in_the_period content money
  output deduction_right_lapsed content boolean

declaration scope IvaCashBasisRecipientDeduction:
  # Art. 163 quinquiesdecies.uno: derecho a la deducción del destinatario no acogido.
  # `recipient_is_under_the_cash_basis_regime` identifica el precepto aplicable y no anula la
  # salida: el destinatario acogido deduce por el art. 163 terdecies.tres.a), con la misma
  # fecha y la misma cuota (ADR 027 §5).
  input recipient_is_under_the_cash_basis_regime content boolean
  input operation_date content date
  input payment_date content optional of date
  input paid_amount content money
  input input_vat_amount content money
  internal deferred_deduction_deadline content date
  output deduction_right_date content date
  output deductible_vat_in_the_period content money

declaration scope IvaCashBasisInsolvency:
  # Art. 163 sexiesdecies: efectos del auto de declaración del concurso.
  input insolvency_order_date content date
  input pending_accrued_vat_amount content money
  input pending_input_vat_amount content money
  input deduction_right_arose_on content date
  output vat_accrued_on_the_insolvency_order_date content money
  output deductible_vat_on_the_insolvency_order_date content money
  output deduction_right_lapsed_before_the_insolvency content boolean
```

## Texto legal literal de la LIVA

###### Artículo 163 terdecies. Contenido del régimen especial del criterio de caja.

Uno. En las operaciones a las que sea de aplicación este régimen especial, el Impuesto se devengará en el momento del cobro total o parcial del precio por los importes efectivamente percibidos o si este no se ha producido, el devengo se producirá el 31 de diciembre del año inmediato posterior a aquel en que se haya realizado la operación.

A estos efectos, deberá acreditarse el momento del cobro, total o parcial, del precio de la operación.

Dos. La repercusión del Impuesto en las operaciones a las que sea de aplicación este régimen especial deberá efectuarse al tiempo de expedir y entregar la factura correspondiente, pero se entenderá producida en el momento del devengo de la operación determinado conforme a lo dispuesto en el apartado anterior.

Tres. Los sujetos pasivos a los que sea de aplicación este régimen especial podrán practicar sus deducciones en los términos establecidos en el Título VIII de esta Ley, con las siguientes particularidades:

a) El derecho a la deducción de las cuotas soportadas por los sujetos pasivos acogidos a este régimen especial nace en el momento del pago total o parcial del precio por los importes efectivamente satisfechos, o si este no se ha producido, el 31 de diciembre del año inmediato posterior a aquel en que se haya realizado la operación.

Lo anterior será de aplicación con independencia del momento en que se entienda realizado el hecho imponible.

A estos efectos, deberá acreditarse el momento del pago, total o parcial, del precio de la operación.

b) El derecho a la deducción solo podrá ejercitarse en la declaración-liquidación relativa al periodo de liquidación en que haya nacido el derecho a la deducción de las cuotas soportadas o en las de los sucesivos, siempre que no hubiera transcurrido el plazo de cuatro años, contados a partir del nacimiento del mencionado derecho.

c) El derecho a la deducción de las cuotas soportadas caduca cuando el titular no lo hubiera ejercitado en el plazo establecido en la letra anterior.

Cuatro. Reglamentariamente se determinarán las obligaciones formales que deban cumplir los sujetos pasivos que apliquen este régimen especial.

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

###### Artículo 163 quaterdecies. Efectos de la renuncia o exclusión del régimen especial del criterio de caja.

La renuncia o exclusión de la aplicación del régimen especial del criterio de caja determinará el mantenimiento de las normas reguladas en el mismo respecto de las operaciones efectuadas durante su vigencia en los términos señalados en el artículo anterior.

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

###### Artículo 163 quinquiesdecies. Operaciones afectadas por el régimen especial del criterio de caja.

Uno. El nacimiento del derecho a la deducción de los sujetos pasivos no acogidos al régimen especial del criterio de caja, pero que sean destinatarios de las operaciones incluidas en el mismo, en relación con las cuotas soportadas por esas operaciones, se producirá en el momento del pago total o parcial del precio de las mismas, por los importes efectivamente satisfechos, o, si este no se ha producido, el 31 de diciembre del año inmediato posterior a aquel en que se haya realizado la operación.

Lo anterior será de aplicación con independencia del momento en que se entienda realizado el hecho imponible.

A estos efectos, deberá acreditarse el momento del pago, total o parcial, del precio de la operación.

Reglamentariamente se determinarán las obligaciones formales que deban cumplir los sujetos pasivos que sean destinatarios de las operaciones afectadas por el régimen especial del criterio de caja.

Dos. La modificación de la base imponible a que se refiere el apartado cuatro del artículo 80 de esta Ley, efectuada por sujetos pasivos que no se encuentren acogidos al régimen especial del criterio de caja, determinará el nacimiento del derecho a la deducción de las cuotas soportadas por el sujeto pasivo deudor, acogido a dicho régimen especial correspondientes a las operaciones modificadas y que estuvieran aún pendientes de deducción en la fecha en que se realice la referida modificación de la base imponible.

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

###### Artículo 163 sexiesdecies. Efectos del auto de declaración del concurso.

La declaración de concurso del sujeto pasivo acogido al régimen especial de criterio de caja o del sujeto pasivo destinatario de sus operaciones determinará, en la fecha del auto de declaración de concurso:

a) el devengo de las cuotas repercutidas por el sujeto pasivo acogido al régimen especial del criterio de caja que estuvieran aún pendientes de devengo en dicha fecha;

b) el nacimiento del derecho a la deducción de las cuotas soportadas por el sujeto pasivo respecto de las operaciones que haya sido destinatario y a las que haya sido de aplicación el régimen especial del criterio de caja que estuvieran pendientes de pago y en las que no haya transcurrido el plazo previsto en el artículo 163.terdecies.Tres, letra a), en dicha fecha;

c) el nacimiento del derecho a la deducción de las cuotas soportadas por el sujeto pasivo concursado acogido al régimen especial del criterio de caja, respecto de las operaciones que haya sido destinatario no acogidas a dicho régimen especial que estuvieran aún pendientes de pago y en las que no haya transcurrido el plazo previsto en el artículo 163.terdecies.Tres, letra a), en dicha fecha.

El sujeto pasivo en concurso deberá declarar las cuotas devengadas y ejercitar la deducción de las cuotas soportadas referidas en los párrafos anteriores en la declaración-liquidación prevista reglamentariamente, correspondiente a los hechos imponibles anteriores a la declaración de concurso. Asimismo, el sujeto pasivo deberá declarar en dicha declaración-liquidación, las demás cuotas soportadas que estuvieran pendientes de deducción a dicha fecha.

<small>Se añade por el art. 23.2 de la Ley 14/2013, de 27 de septiembre. [Ref. BOE-A-2013-10074](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-10074).</small>

### CAPÍTULO XI. Regímenes especiales aplicables a las ventas a distancia y a determinadas entregas interiores de bienes y prestaciones de servicios.

<small>Se modifica el nombre, con efectos de 1 de julio de 2021, por el art. 10.18 del Real Decreto-ley 7/2021, de 27 de abril. [Ref. BOE-A-2021-6872#ad](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-6872)</small>

<small>Se añade por el art. 1.35 de la Ley 28/2014, de 27 de noviembre. [Ref. BOE-A-2014-12329](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12329).</small>

#### Sección 1.ª Disposiciones comunes

```catala
scope IvaCashBasisAccrual:
  definition deferred_accrual_deadline equals
    Date.of_year_month_day of (Date.get_year of operation_date + 1, 12, 31)
  definition vat_accrual_date equals
    match collection_date with pattern
    -- Absent: deferred_accrual_deadline
    -- Present content date_of_collection: date_of_collection
  definition vat_accrued_in_the_period equals
    match collection_date with pattern
    -- Absent: $1.00 * ((decimal of total_operation_amount) * vat_rate_of_the_operation)
    -- Present content date_of_collection:
      $1.00 * ((decimal of collected_amount) * vat_rate_of_the_operation)

scope IvaCashBasisDeduction:
  definition deferred_deduction_deadline equals
    Date.of_year_month_day of (Date.get_year of operation_date + 1, 12, 31)
  definition deduction_right_date equals
    match payment_date with pattern
    -- Absent: deferred_deduction_deadline
    -- Present content date_of_payment: date_of_payment
  definition deductible_vat_in_the_period equals
    if deduction_exercised_on < deduction_right_arose_on
      or deduction_exercised_on > (Date.add_round_down of deduction_right_arose_on, 4 year)
    then $0.00
    else Money.max of $0, input_vat_amount
  definition deduction_right_lapsed equals
    deduction_exercised_on > (Date.add_round_down of deduction_right_arose_on, 4 year)

scope IvaCashBasisRecipientDeduction:
  definition deferred_deduction_deadline equals
    Date.of_year_month_day of (Date.get_year of operation_date + 1, 12, 31)
  definition deduction_right_date equals
    match payment_date with pattern
    -- Absent: deferred_deduction_deadline
    -- Present content date_of_payment: date_of_payment
  definition deductible_vat_in_the_period equals
    Money.max of $0, input_vat_amount

scope IvaCashBasisInsolvency:
  definition vat_accrued_on_the_insolvency_order_date equals pending_accrued_vat_amount
  definition deductible_vat_on_the_insolvency_order_date equals
    if insolvency_order_date > (Date.add_round_down of deduction_right_arose_on, 4 year)
    then $0.00
    else Money.max of $0, pending_input_vat_amount
  definition deduction_right_lapsed_before_the_insolvency equals
    insolvency_order_date > (Date.add_round_down of deduction_right_arose_on, 4 year)
```
