"""Clientes HTTP compatibles con Chat Completions y OCR local opcional."""

from __future__ import annotations

import base64
import json
import shutil
import subprocess
import urllib.request
from typing import Any, Callable, Iterator, Mapping, Sequence
from urllib.error import HTTPError

from .extractor import Attachment, SemanticBackend


def _pymupdf():
    try:
        import pymupdf as fitz
    except ImportError as exc:
        raise RuntimeError("Se necesita PyMuPDF (fitz) para renderizar páginas") from exc
    return fitz


def _page_png(document, page_num: int, dpi: int) -> bytes:
    if page_num < 1:
        raise ValueError("Las páginas se numeran desde 1")
    return document[page_num - 1].get_pixmap(dpi=dpi).tobytes("png")


def _images(attachment: Attachment) -> Iterator[bytes]:
    data = attachment.data
    png_header = b"\x89PNG\r\n\x1a\n"
    if attachment.media_type == "image/png" and not data.startswith(png_header):
        data = base64.b64decode(data, validate=True)
        if not data.startswith(png_header):
            raise ValueError("El adjunto no es un PNG")
    if data.startswith(png_header):
        yield data
        return
    # Un PDF mixto contiene también páginas con PII. Solo se renderizan las autorizadas.
    with _pymupdf().open(stream=data) as document:
        for page_num in attachment.pages:
            yield _page_png(document, page_num, 150)


class OpenAICompatibleBackend(SemanticBackend):
    """Trata todo endpoint HTTP como externo, incluso si hay un proxy en localhost."""

    is_local = False

    def __init__(
        self,
        model: str,
        base_url: str = "http://localhost:11434/v1",
        api_key: str | None = None,
        timeout_s: float = 120.0,
        use_json_schema: bool = True,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout_s = timeout_s
        self.use_json_schema = use_json_schema
        self._headers = dict(extra_headers or {})
        if api_key:
            self._headers["Authorization"] = f"Bearer {api_key}"

    def _post(self, body: dict[str, Any]) -> dict[str, Any]:
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        for name, value in self._headers.items():
            request.add_unredirected_header(name, value)
        with urllib.request.urlopen(request, timeout=self.timeout_s) as response:
            return json.load(response)

    def extract(
        self, prompt: str, schema: Mapping[str, Any], attachments: Sequence[Attachment] = ()
    ) -> dict[str, Any]:
        content: str | list[dict[str, Any]] = prompt
        if attachments:
            content = [{"type": "text", "text": prompt}]
            for attachment in attachments:
                for png in _images(attachment):
                    encoded = base64.b64encode(png).decode("ascii")
                    content.append({"type": "image_url", "image_url": {"url": f"data:image/png;base64,{encoded}"}})
        body = {
            "model": self.model,
            "messages": [{"role": "user", "content": content}],
            "temperature": 0,
            "response_format": {"type": "json_object"},
        }
        if self.use_json_schema:
            body["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": "fiscal_extraction", "strict": True, "schema": schema},
            }
        try:
            response = self._post(body)
        except HTTPError as exc:
            if not self.use_json_schema or exc.code not in (400, 422):
                raise
            with exc:
                detail = exc.read(8192).strip().lower().replace(b" ", b"_")
            # Algunos servidores solo devuelven el código de estado.
            if detail and b"schema" not in detail and b"response_format" not in detail:
                raise
            body["response_format"] = {"type": "json_object"}
            response = self._post(body)

        text = response["choices"][0]["message"]["content"].strip()
        if text.startswith("```") and text.endswith("```"):
            text = text[3:-3].strip()
            if text[:4].lower() == "json":
                text = text[4:].lstrip()
        return json.loads(text)


def ollama_backend(
    model: str = "qwen2.5:3b", host: str = "http://localhost:11434", **kwargs: Any
) -> OpenAICompatibleBackend:
    return OpenAICompatibleBackend(model, base_url=f"{host.rstrip('/')}/v1", **kwargs)


def make_tesseract_ocr(lang: str = "spa", dpi: int = 200) -> Callable[[bytes, int], str]:
    """Crea un lector local de páginas para apply_ocr o ingest_documents, sin ficheros temporales."""
    fitz = _pymupdf()
    executable = shutil.which("tesseract")
    if executable is None:
        raise RuntimeError("No se encontró tesseract en PATH. Instala Tesseract y los datos del idioma de OCR.")

    def ocr(raw_bytes: bytes, page_num: int) -> str:
        with fitz.open(stream=raw_bytes) as document:
            png = _page_png(document, page_num, dpi)
        result = subprocess.run(
            [executable, "stdin", "stdout", "-l", lang], input=png, capture_output=True, check=True,
        )
        return result.stdout.decode("utf-8")

    return ocr
