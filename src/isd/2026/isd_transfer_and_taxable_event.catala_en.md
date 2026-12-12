> Module Isd_transfer_and_taxable_event

# W5-ISD-01 — Calificación de la entrega (donación del art. 618 CC frente a deuda exigible del art. 619 CC) y hecho imponible de la donación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave5_backlog/isd_donaciones.json`, ticket `W5-ISD-01`; artículos: ISD 3, CC 618, CC 619). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b8f08396541991b69b965a4f4f76b91c377db48dc3d9a9741a0a9516d530bf8d`) al implementar el bloque `catala`.

```catala-metadata
# Arts. 618 y 619 del Código Civil y art. 3.1.b) de la Ley 29/1987: calificación de la entrega
# y hecho imponible de la donación. Las naturalezas que grava el art. 3.1.b) son las gratuitas
# «inter vivos» —la donación de los arts. 618 y 619 y «cualquier otro negocio jurídico a título
# gratuito»—; el título sucesorio y el seguro sobre la vida lo están por los arts. 3.1.a) y 3.1.c).
# Las dos no lucrativas son la renta o la contraprestación del perceptor en el IRPF (art. 6.4
# LIRPF) o en el ITP y AJD, fuera de esta oleada.
declaration enumeration IsdTransferNature:
  -- LucrativeInterVivos
  -- RemuneratoryInterVivos
  # Art. 3.1.b) ISD: «cualquier otro negocio jurídico a título gratuito, «intervivos»». Es la
  # entrega gratuita que no llega a ser donación porque el llamador no acredita la liberalidad o
  # la aceptación, y la cláusula residual del precepto la sujeta igualmente al impuesto (ADR 024 §1).
  -- OtherGratuitousInterVivos
  -- PayableServicePayment
  -- OnerousTransmission
  -- SuccessionOrLifeInsurance

declaration scope IsdTransferClassification:
  # Art. 618 CC: «La donación es un acto de liberalidad por el cual una persona dispone
  # gratuitamente de una cosa en favor de otra, que la acepta». La liberalidad y la aceptación
  # son hechos que solo el llamador puede acreditar; el scope no los presume.
  input liberality_proven content boolean
  # Art. 618 CC, «en favor de otra, que la acepta», y art. 623 CC: «La donación se perfecciona
  # desde que el donante conoce la aceptación del donatario». La aceptación es requisito de toda
  # donación, también de las dos ramas del art. 619 (art. 622 CC), no solo de la del art. 618
  # (ADR 024 §3).
  input donee_acceptance_proven content boolean
  # Art. 619 CC: «Es también donación la que se hace a una persona por sus méritos o por los
  # servicios prestados al donante, siempre que no constituyan deudas exigibles».
  input merit_or_service_rendered_to_donor content boolean
  input service_constitutes_payable_debt content boolean
  # Art. 619 CC, segunda parte: «o aquella en que se impone al donatario un gravamen inferior
  # al valor de lo donado». El gravamen no excluye la donación: minora la base (arts. 9.1.b y
  # 16), y por eso la naturaleza sigue siendo lucrativa.
  input donee_bears_charge_below_value content boolean
  # Art. 3.1.b) ISD: la adquisición se hace «a título gratuito».
  input onerous_consideration_paid content boolean
  # Arts. 3.1.a) y 3.1.c) ISD: títulos sucesorios y seguros sobre la vida. Fuera del alcance de
  # la Oleada 5B, que solo modela la donación: se declaran para que la clasificación sea total.
  input title_is_succession_or_life_insurance content boolean
  # Art. 33.3.c) LIRPF: «No existe ganancia o pérdida patrimonial [...] con ocasión de las
  # transmisiones lucrativas de empresas o participaciones a las que se refiere el apartado 6
  # del artículo 20 de la Ley 29/1987». Lo decide el ticket W5-ISD-04, que modela el art. 20.6.
  input assets_covered_by_article_20_6 content boolean
  internal article_618_donation content boolean
  internal article_619_donation content boolean
  output transfer_nature content IsdTransferNature
  output subject_to_inheritance_and_gift_tax content boolean
  # Art. 6.4 LIRPF: «No estará sujeta a este impuesto la renta que se encuentre sujeta al
  # Impuesto sobre Sucesiones y Donaciones». Es la negación exacta de la sujeción al ISD.
  output donee_income_subject_to_personal_income_tax content boolean
  # Arts. 33.1, 34.1.a) y 36 LIRPF: la donación es una alteración en la composición del
  # patrimonio del donante y su ganancia o pérdida se mide por la diferencia entre los valores
  # de adquisición y de transmisión, tomando este último de las normas del ISD. La entrega
  # gratuita que no llega a ser donación también es transmisión lucrativa (ADR 024 §1).
  output donor_capital_gain_subject_to_personal_income_tax content boolean

declaration scope IsdDonationTaxableEvent:
  input transfer_nature content IsdTransferNature
  # Art. 3.2 ISD: «Los incrementos de patrimonio a que se refiere el número anterior, obtenidos
  # por personas jurídicas, no están sujetos a este impuesto y se someterán al Impuesto sobre
  # Sociedades».
  input recipient_is_legal_person content boolean
  output subject_to_inheritance_and_gift_tax content boolean
  # Art. 3.2 ISD: la remisión alcanza solo a los incrementos del número anterior, es decir a los
  # que estarían sujetos al ISD; la renta societaria que no nace de ellos se integra por la
  # normativa del Impuesto sobre Sociedades, que este scope no declara (ADR 024 §5).
  output subject_to_corporate_income_tax content boolean

```
