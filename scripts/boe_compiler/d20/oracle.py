"""Frozen manual reading independent of generation. Integer arithmetic in cents."""
import json
from pathlib import Path
# Percentage of the projected monetary operand, source lines, unresolved obligations.
rules=[
(None,"3","Complemento hasta un beneficio total. Faltan reducción anterior, valor del bien, transmisión y requisitos de Ley 19/1995."),
(100,"3–7","Cuota proporcional de empresas emergentes ya distribuida. Permanencia, financiación, amortización anual y vigencia intraanual."),
(25,"3–9","Primera categoría de mecenazgo, suponiendo cuota suficiente. Destino, plazo, censo, crédito, revocación, intereses y segunda categoría del 99 % sobre otra cuota. Interpretación alternativa de regla general."),
(100,"3–9","Importe aportado con cuota suficiente. Proyecto aprobado, año posterior, prelación estatal y certificado."),
(99,"3–13","Cuota de grupos I y II. Parentesco, forma notarial, alternativa bancaria, origen, convivencia y acreditación."),
(0,"3–5","El alcance expreso es 2022. En 2026 no aplicar el 50 %. No acredita certificación ni cálculo histórico."),
(None,"3–25","Orden, umbrales según modalidad, incompatibilidades, discapacidad, prorrateo y remisiones. No hay porcentaje autónomo de cuantía."),
(None,"3–11 y nota de derogación","Tipo reducido, no ahorro sin tipo de referencia. Familia, discapacidad, solidaridad, gananciales y derogación del apartado 2."),
(100,"3–9","Cuota de suelo rústico susceptible. Exclusión de construcción, segregación y escritura simultánea, recuperación e intereses."),
(100,"3–25","Primera categoría I y II. Otros parentescos, valores inmobiliarios, alternativa con base y suelo cero, fondos y declaración."),
(100,"3","Cuota resultante positiva tras deducciones y bonificaciones estatales. Falta integrar orden y acreditar vigencia."),
(90,"3–13","Cuota de rifas y tómbolas de entidad no lucrativa. Tipos de apuestas y combinaciones e identificación del sujeto quedan fuera."),
(99,"3–17","Primera categoría de cuota con base liquidable baja. Base distinta de cuota, segundo tramo, discapacidad, acumulación, documentos, origen y plazos."),
(95,"3–5","Cuota TPO. Forma de expediente, finca, explotación y arts. 7.2.c y 631-22. Vigencia de modificación de 2026 por revisar."),
(95,"3–57","Cuota AJD de adquisición. Solera, epígrafes IAE, alternativas de negocio o arrendamiento, continuidad, declaración y reintegro."),
(100,"3–21","Primera rama joven sin discapacidad. Edad estricta. Rama alternativa de discapacidad, residencia, propiedad, vivienda, renta, hipoteca y regularización."),
(50,"3–7","Cuota AJD documental. Transformación bajo 641-13, préstamo hipotecario, incumplimiento y regularización."),
(50,"3–9","Cuota TPO. Oficinas o estructura, VPO, calificación provisional, plazos, prescripción y regularización."),
(100,"3–11","Cuota AJD bajo el límite de base, que es otra magnitud. Novación, partes, tipo o plazo, Ley 2/1994 y vivienda según IRPF."),
(100,"3–5","Cuota AJD. Edad inclusiva. Vivienda, renta minorada y apartados 2 y 3 del 641-5 no disponibles.")
]
def build():
    out={}
    for i,(rate,lines,pending) in enumerate(rules,1):
        cases=[]
        if rate is not None:
            # Monetary amounts in cents. All other unrepresented prerequisites assumed.
            for base in (0,1,5,50,99,100,101,12345,100000):
                cases.append([base,25,0,(base*rate+50)//100])
            if i in (16,20):
                for age in ((0,29,30,31) if i==16 else (0,34,35,36)):
                    cases.append([12345,age,0,12345 if age<=(29 if i==16 else 35) else 0])
        out[f"D{i:02}"]=dict(lines=lines,pending=pending,percent=rate,cases=cases)
    return out
if __name__=="__main__":
    Path(__file__).with_name("oracle.json").write_text(json.dumps(build(),ensure_ascii=False,indent=2)+"\n")
