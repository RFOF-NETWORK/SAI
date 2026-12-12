import http.client
import json
import threading
import unittest
from unittest.mock import patch

from sai.core.chat_server import ChatServer


class ChatServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ChatServer(0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def request(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            connection.request(method, path, body=body, headers=headers or {})
            response = connection.getresponse()
            return response.status, response.read()
        finally:
            connection.close()

    def post(self, payload, path="/api/chat", **overrides):
        headers = {
            "Origin": self.server.origin,
            "X-SAI-Token": self.server.token,
            "Content-Type": "application/json",
        }
        headers.update(overrides)
        return self.request("POST", path, json.dumps(payload).encode(), headers)

    def test_assets_are_allowlisted_and_host_is_checked(self):
        self.assertEqual(self.request("GET", "/")[0], 200)
        self.assertEqual(self.request("GET", "/chat.js")[0], 200)
        self.assertEqual(self.request("GET", "/.git/config")[0], 404)
        self.assertEqual(self.request("GET", "/api/chat/session", headers={"Host": "evil.example"})[0], 403)

    def test_cross_origin_and_missing_token_are_rejected(self):
        payload = {"model": "model", "messages": [{"role": "user", "content": "Hallo"}]}
        self.assertEqual(self.post(payload, Origin="https://evil.example")[0], 403)
        self.assertEqual(self.post(payload, **{"X-SAI-Token": ""})[0], 403)

    def test_request_validation_and_ollama_proxy(self):
        payload = {"model": "model", "messages": [{"role": "user", "content": "Hallo", "images": ["ignored"]}]}

        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, *_args):
                pass

            def read(self, _limit):
                return b'{"message":{"content":"Hallo zurueck"}}'

        with patch("sai.core.chat_server.build_opener") as opener:
            opener.return_value.open.return_value = FakeResponse()
            status, body = self.post(payload)
            self.assertEqual(status, 200)
            self.assertEqual(json.loads(body), {"content": "Hallo zurueck"})
            request = opener.return_value.open.call_args.args[0]
            self.assertEqual(request.full_url, "http://127.0.0.1:11434/api/chat")
            self.assertEqual(json.loads(request.data)["messages"], [{"role": "user", "content": "Hallo"}])

        self.assertEqual(self.post({"model": "model", "messages": [{"role": "system", "content": "x"}]})[0], 400)
        self.assertEqual(self.post({"model": "model", "messages": []})[0], 400)

    def test_ollama_failure_is_reported(self):
        with patch("sai.core.chat_server.build_opener") as opener:
            opener.return_value.open.side_effect = OSError("offline")
            status, body = self.post({"model": "model", "messages": [{"role": "user", "content": "Hallo"}]})
        self.assertEqual(status, 502)
        self.assertIn("offline", json.loads(body)["error"])

    def test_tgram_proxy_is_explicit_and_never_forwards_session_token(self):
        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, *_args):
                pass

            def read(self, _limit):
                return b'{"ok":true,"answer":"TGRAM antwortet"}'

        payload = {"prompt": "Hallo", "kind": "ai"}
        self.assertEqual(self.post(payload, path="/api/tgram", Origin="https://evil.example")[0], 403)
        with patch("sai.core.chat_server.build_opener") as opener:
            opener.return_value.open.return_value = FakeResponse()
            status, body = self.post(payload, path="/api/tgram")
            self.assertEqual(status, 200)
            self.assertEqual(json.loads(body), {"ok": True, "answer": "TGRAM antwortet"})
            request = opener.return_value.open.call_args.args[0]
            self.assertEqual(request.full_url, "https://tgram-tau.vercel.app/api/copilot")
            self.assertNotIn("X-sai-token", request.headers)
            self.assertEqual(json.loads(request.data), payload)
        self.assertEqual(self.post({"prompt": "x" * 4001}, path="/api/tgram")[0], 400)


if __name__ == "__main__":
    unittest.main()
