"""Local-only portal and Ollama chat proxy; never executes or writes model output."""

import hmac
import json
import mimetypes
import secrets
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[2]
ASSETS = {
    "/": "index.html",
    "/index.html": "index.html",
    "/portal.js": "portal.js",
    "/chat.js": "chat.js",
    "/wallet-transfer.js": "wallet-transfer.js",
    "/qr-scan.js": "qr-scan.js",
    "/vendor/tonconnect-ui.min.js": "vendor/tonconnect-ui.min.js",
    "/tonconnect-manifest.json": "tonconnect-manifest.json",
    "/tonconnect-icon.png": "tonconnect-icon.png",
    "/bridge/REGISTER.json": "bridge/REGISTER.json",
    "/README.md": "README.md",
    "/umsetzung.md": "umsetzung.md",
    "/ReadyPlayerOneTON-SAI.md": "ReadyPlayerOneTON-SAI.md",
    "/kern.md": "kern.md",
    "/gesamter_chatverlauf.md": "gesamter_chatverlauf.md",
}
MAX_REQUEST = 65536
MAX_RESPONSE = 1048576


class ChatServer(ThreadingHTTPServer):
    def __init__(self, port: int):
        super().__init__(("127.0.0.1", port), ChatHandler)
        self.token = secrets.token_urlsafe(32)
        self.origin = f"http://127.0.0.1:{self.server_port}"


class ChatHandler(BaseHTTPRequestHandler):
    server: ChatServer

    def _send(self, status: int, data: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, status: int, data: object) -> None:
        self._send(status, json.dumps(data, ensure_ascii=False).encode(), "application/json; charset=utf-8")

    def _host_valid(self) -> bool:
        return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

    def do_GET(self) -> None:
        if not self._host_valid():
            self._json(403, {"error": "Ungültiger Host"})
            return
        if self.path == "/api/chat/session":
            self._json(200, {"token": self.server.token})
            return
        asset = ASSETS.get(self.path)
        if not asset:
            self._json(404, {"error": "Nicht gefunden"})
            return
        try:
            data = (ROOT / asset).read_bytes()
        except OSError:
            self._json(500, {"error": "Portal-Datei konnte nicht geladen werden"})
            return
        mime = mimetypes.guess_type(asset)[0] or "application/octet-stream"
        self._send(200, data, mime)

    def do_POST(self) -> None:
        token = self.headers.get("X-SAI-Token", "")
        if (not self._host_valid() or self.headers.get("Origin") != self.server.origin
                or not token.isascii() or not hmac.compare_digest(token, self.server.token)):
            self._json(403, {"error": "Anfrage nicht autorisiert"})
            return
        if self.path not in ("/api/chat", "/api/tgram"):
            self._json(404, {"error": "Nicht gefunden"})
            return
        if self.headers.get_content_type() != "application/json":
            self._json(415, {"error": "JSON erforderlich"})
            return
        try:
            length = int(self.headers.get("Content-Length", ""))
            if not 0 < length <= MAX_REQUEST:
                raise ValueError("Anfrage zu groß oder leer")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError("JSON-Objekt erforderlich")
            if self.path == "/api/tgram":
                prompt = data.get("prompt")
                if not isinstance(prompt, str) or not 1 <= len(prompt) <= 4000:
                    raise ValueError("TGRAM-Nachricht muss 1 bis 4000 Zeichen lang sein")
                body = json.dumps({"prompt": prompt, "kind": "ai"}).encode()
                request = Request("https://tgram-tau.vercel.app/api/copilot", body, {"Content-Type": "application/json"})
                with build_opener(ProxyHandler({})).open(request, timeout=120) as response:
                    raw = response.read(MAX_RESPONSE + 1)
                if len(raw) > MAX_RESPONSE:
                    raise ValueError("TGRAM-Antwort zu groß")
                result = json.loads(raw)
                answer = result.get("answer") if isinstance(result, dict) and result.get("ok") is True else None
                if not isinstance(answer, str) or not answer:
                    raise ValueError("TGRAM lieferte keine gültige Antwort")
                self._json(200, {"ok": True, "answer": answer})
                return
            model, messages = data.get("model"), data.get("messages")
            if not isinstance(model, str) or not model.strip() or len(model) > 120 or any(ord(c) < 32 for c in model):
                raise ValueError("Ungültiger Modellname")
            if not isinstance(messages, list) or not 1 <= len(messages) <= 40:
                raise ValueError("Ungültiger Gesprächsverlauf")
            clean_messages = []
            for message in messages:
                if (not isinstance(message, dict) or message.get("role") not in ("user", "assistant")
                        or not isinstance(message.get("content"), str)
                        or not 0 < len(message["content"]) <= 16000):
                    raise ValueError("Ungültige Nachricht")
                clean_messages.append({"role": message["role"], "content": message["content"]})
            if messages[-1]["role"] != "user":
                raise ValueError("Die letzte Nachricht muss vom Nutzer stammen")
            body = json.dumps({"model": model, "messages": clean_messages, "stream": False}).encode()
            request = Request("http://127.0.0.1:11434/api/chat", body, {"Content-Type": "application/json"})
            with build_opener(ProxyHandler({})).open(request, timeout=120) as response:
                raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE:
                raise ValueError("Ollama-Antwort zu groß")
            result = json.loads(raw)
            message = result.get("message") if isinstance(result, dict) else None
            content = message.get("content") if isinstance(message, dict) else None
            if not isinstance(content, str) or not content or len(content) > 16000:
                raise ValueError("Ollama lieferte keine Antwort")
            self._json(200, {"content": content})
        except (ValueError, UnicodeDecodeError, KeyError) as error:
            self._json(400, {"error": str(error)})
        except HTTPError as error:
            dienst = "TGRAM" if self.path == "/api/tgram" else "Ollama"
            self._json(502, {"error": f"{dienst} meldet HTTP {error.code}"})
        except (OSError, URLError, socket.timeout) as error:
            dienst = "TGRAM" if self.path == "/api/tgram" else "Ollama"
            self._json(502, {"error": f"{dienst} nicht erreichbar oder Anfrage fehlgeschlagen: {error}"})


def serve(port: int = 0) -> None:
    with ChatServer(port) as server:
        print(f"SAI-Portal: {server.origin}/ (nur lokal; Beenden mit Strg+C)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nSAI-Portal beendet.")
