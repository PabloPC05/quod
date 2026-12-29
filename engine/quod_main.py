"""Punto de entrada local. Cada adaptador conserva su propio contrato de argumentos."""

import argparse
import sys


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    parser = argparse.ArgumentParser(prog="quod", description="Motor fiscal local de Quod")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, description in (
        ("api", "API HTTP local en loopback"),
        ("irpf", "expediente de IRPF 2025"),
        ("impuestos", "borradores de IVA, Patrimonio, autónomos e ISD"),
        ("mcp", "servidor MCP por stdio"),
        ("install", "conectar o desconectar clientes de IA"),
        ("doctor", "diagnosticar el entorno local y sus integraciones"),
    ):
        commands.add_parser(name, help=description, description=description)

    command = parser.parse_args(args[:1]).command
    rest = args[1:]
    if command in ("install", "doctor"):
        from . import install_ai

        return install_ai.main(command, rest)
    if command == "irpf":
        from . import cli

        return cli.main(rest)
    if command == "impuestos":
        from . import cli_impuestos

        return cli_impuestos.main(rest)
    if command == "mcp":
        parser.parse_args(args)
        from . import mcp_server

        return mcp_server.main()

    from .api import __main__ as api

    # El adaptador HTTP solo admite sys.argv.
    original = sys.argv
    try:
        sys.argv = ["quod api", *rest]
        return api.main()
    finally:
        sys.argv = original


if __name__ == "__main__":
    sys.exit(main())
