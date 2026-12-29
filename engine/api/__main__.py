"""Arranque local de Quod."""

import argparse
from pathlib import Path

import uvicorn

from . import create_app


def main() -> None:
    parser = argparse.ArgumentParser(description="API local de Quod")
    parser.add_argument("--host", choices=("127.0.0.1", "::1", "localhost"), default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--work-root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    host = "127.0.0.1" if args.host == "localhost" else args.host
    uvicorn.run(create_app(work_root=args.work_root), host=host, port=args.port,
                access_log=False, proxy_headers=False)


if __name__ == "__main__":
    main()
