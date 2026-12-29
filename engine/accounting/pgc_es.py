"""Subconjunto del cuadro PGC. La naturaleza es el lado normal, no una prohibición de contrapartidas."""

from dataclasses import dataclass
import re
from types import MappingProxyType
from typing import Literal


@dataclass(frozen=True)
class Account:
    name: str
    root: Literal["Assets", "Liabilities", "Equity", "Expenses", "Income"]
    nature: Literal["deudora", "acreedora"]


PGC = MappingProxyType({
    "100": Account("Capital social", "Equity", "acreedora"),
    "102": Account("Capital", "Equity", "acreedora"),
    "129": Account("Resultado del ejercicio", "Equity", "acreedora"),
    "213": Account("Maquinaria", "Assets", "deudora"),
    "216": Account("Mobiliario", "Assets", "deudora"),
    "217": Account("Equipos para procesos de información", "Assets", "deudora"),
    "218": Account("Elementos de transporte", "Assets", "deudora"),
    "281": Account("Amortización acumulada del inmovilizado material", "Assets", "acreedora"),
    "300": Account("Mercaderías", "Assets", "deudora"),
    "400": Account("Proveedores", "Liabilities", "acreedora"),
    "410": Account("Acreedores por prestaciones de servicios", "Liabilities", "acreedora"),
    "430": Account("Clientes", "Assets", "deudora"),
    "438": Account("Anticipos de clientes", "Liabilities", "acreedora"),
    "470": Account("Hacienda Pública, deudora por diversos conceptos", "Assets", "deudora"),
    "472": Account("Hacienda Pública, IVA soportado", "Assets", "deudora"),
    "473": Account("Hacienda Pública, retenciones y pagos a cuenta", "Assets", "deudora"),
    "475": Account("Hacienda Pública, acreedora por conceptos fiscales", "Liabilities", "acreedora"),
    "476": Account("Organismos de la Seguridad Social, acreedores", "Liabilities", "acreedora"),
    "477": Account("Hacienda Pública, IVA repercutido", "Liabilities", "acreedora"),
    "523": Account("Proveedores de inmovilizado a corto plazo", "Liabilities", "acreedora"),
    "570": Account("Caja, euros", "Assets", "deudora"),
    "572": Account("Bancos e instituciones de crédito c/c vista, euros", "Assets", "deudora"),
    "600": Account("Compras de mercaderías", "Expenses", "deudora"),
    "621": Account("Arrendamientos y cánones", "Expenses", "deudora"),
    "623": Account("Servicios de profesionales independientes", "Expenses", "deudora"),
    "628": Account("Suministros", "Expenses", "deudora"),
    "629": Account("Otros servicios", "Expenses", "deudora"),
    "640": Account("Sueldos y salarios", "Expenses", "deudora"),
    "642": Account("Seguridad Social a cargo de la empresa", "Expenses", "deudora"),
    "681": Account("Amortización del inmovilizado material", "Expenses", "deudora"),
    "700": Account("Ventas de mercaderías", "Income", "acreedora"),
    "705": Account("Prestaciones de servicios", "Income", "acreedora"),
})


def account(code: str) -> Account:
    """Admite la cuenta o su desarrollo numérico, conservando ceros de subcuenta."""
    if not isinstance(code, str) or not re.fullmatch(r"[1-7][0-9]{2,11}", code) or code[:3] not in PGC:
        raise ValueError("Cuenta PGC desconocida o código inválido")
    return PGC[code[:3]]
