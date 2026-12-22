"""Ejecuta cada GGUF en localhost, tras verificar la huella de su revisión."""
import argparse
import hashlib
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

MODELS = {
    "ty": ("jasonjimnz/tyness-boe-2.6b-pre-alpha-2-instruct",
           "b0df01850e8a7a19ccc3d4ea0c0cc53712dd8be6", "gguf/merged-bf16-q4_k_m.gguf",
           "55ffc728648d84df0ea179bb5d73f00a271dffb4161b4775d1d78becae3367d0"),
    "ex": ("inigo99/boe-extractor", "6ad12992cf2f007880b9b44ffb8612a006ecc92e",
           "Qwen2.5-1.5B-Instruct.Q4_K_M.gguf",
           "5df0c75a1432af46a4d381ec8c07928130ce5d2438427f369f8a2bcfbc45b04d"),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", choices=MODELS)
    parser.add_argument("path", type=Path)
    parser.add_argument("--port", type=int, default=18572)
    parser.add_argument("--schema", action="store_true")
    parser.add_argument("--grammar", action="store_true")
    args = parser.parse_args()
    repo, revision, filename, sha = MODELS[args.model]
    if not args.path.is_file():
        subprocess.run(["curl", "-fsSL", "--retry", "2", "-o", str(args.path),
                        f"https://huggingface.co/{repo}/resolve/{revision}/{filename}"], check=True)
    with args.path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != sha:
            raise ValueError("GGUF distinto")
    start = time.perf_counter()
    server = subprocess.Popen(["llama-server", "-m", str(args.path), "--host", "127.0.0.1",
                               "--port", str(args.port), "-c", "4096", "-np", "1",
                               "--alias", sha] + (["--reasoning", "off"] if args.schema else []), stdout=subprocess.DEVNULL)
    try:
        while server.poll() is None and time.perf_counter()-start < 120:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{args.port}/v1/models", timeout=2) as r:
                    if json.load(r)["data"][0]["id"] != sha:
                        raise ValueError("servidor ajeno")
                break
            except OSError:
                time.sleep(.2)
        else:
            raise RuntimeError("no se pudo cargar el modelo")
        print(f"load_seconds={time.perf_counter()-start:.3f}", file=sys.stderr)
        subprocess.run([sys.executable, str(Path(__file__).with_name("extract.py")),
                        args.model, "--port", str(args.port)] + (["--schema"] if args.schema else ["--grammar"] if args.grammar else []), check=True)
    finally:
        server.terminate()
        server.wait(timeout=30)


if __name__ == "__main__":
    main()
