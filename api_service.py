#!/usr/bin/env python3
"""Backend API service for the text analysis mini program.

The service prefers Flask when it is installed. If Flask is unavailable, it
falls back to Python's standard-library HTTP server so the project can still
run locally without third-party dependencies.
"""

from __future__ import annotations

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import urlparse


try:
    from flask import Flask, jsonify, request
    from flask_cors import CORS
except ImportError:
    Flask = None
    CORS = None
    jsonify = None
    request = None


SIMULATION_MODE = True
agent = None

try:
    from deep_semantic_agent import DeepSemanticAgent

    api_key = os.getenv("TOKEN_AFFINITY_API_KEY", "")
    if api_key:
        agent = DeepSemanticAgent(api_key)
        SIMULATION_MODE = False
except Exception:
    agent = None
    SIMULATION_MODE = True


def simulate_analysis(text: str) -> dict[str, Any]:
    return {
        "success": True,
        "data": {
            "text": text,
            "prototype": {
                "name": "表达受挫型",
                "tag": "需要被认真看见",
                "description": "文本中包含希望被重视、被理解或被回应的信号。",
            },
            "motivation": {
                "levels": [
                    {"level": "表层", "content": "表达当前感受或不满"},
                    {"level": "中层", "content": "寻求确认、解释或公平对待"},
                    {"level": "深层", "content": "希望关系中的重要性被承认"},
                ]
            },
            "cognitive": {
                "count": 2,
                "list": [
                    {
                        "name": "过度概括",
                        "description": "可能把局部经历推广为稳定结论。",
                        "example": text[:80],
                    },
                    {
                        "name": "读心倾向",
                        "description": "可能推测了他人的想法或态度。",
                        "example": "需要更多事实验证。",
                    },
                ],
            },
            "emotion": {
                "complexity": "中等复杂度",
                "list": [
                    {"name": "委屈", "intensity": 75},
                    {"name": "失望", "intensity": 60},
                    {"name": "防御", "intensity": 45},
                ],
            },
            "interpersonal": {
                "power": "感到影响力不足",
                "action": "回避与对抗并存",
                "invitation": "希望对方解释、安抚或调整行为",
            },
            "instruction": "请对方认真重视这段表达，并给出具体回应。",
            "suggestions": [
                "先确认感受，再讨论事实。",
                "把推测改写成可验证的问题。",
                "提出一个具体、可执行的下一步请求。",
            ],
        },
        "message": "分析完成（模拟模式）",
    }


def error_response(message: str, code: int) -> tuple[dict[str, Any], int]:
    return {"success": False, "error": message, "code": code}, code


def validate_text(value: Any) -> tuple[str | None, tuple[dict[str, Any], int] | None]:
    if not isinstance(value, str):
        return None, error_response("text 必须是字符串", 400)

    text = value.strip()
    if not text:
        return None, error_response("文本不能为空", 400)

    if len(text) > 500:
        return None, error_response("文本长度不能超过 500 字符", 400)

    return text, None


def analyze_text(text: str) -> dict[str, Any]:
    if SIMULATION_MODE or agent is None:
        return simulate_analysis(text)

    analysis_result = agent.analyze_structured(text)
    if isinstance(analysis_result, dict) and "error" in analysis_result:
        return {
            "success": False,
            "error": "真实模型返回结果无法解析",
            "details": analysis_result.get("error"),
            "code": 502,
        }

    return {
        "success": True,
        "data": {
            "text": text,
            "raw": analysis_result,
        },
        "message": "分析完成",
    }


def handle_analyze_payload(payload: dict[str, Any]) -> tuple[dict[str, Any], int]:
    text, error = validate_text(payload.get("text"))
    if error:
        return error
    return analyze_text(text), 200


def handle_batch_payload(payload: dict[str, Any]) -> tuple[dict[str, Any], int]:
    texts = payload.get("texts")
    if not isinstance(texts, list) or not texts:
        return error_response("texts 必须是非空数组", 400)

    if len(texts) > 10:
        return error_response("一次最多分析 10 个文本", 400)

    results = []
    for value in texts:
        text, error = validate_text(value)
        if error:
            body, status = error
            return {"success": False, "error": body["error"], "code": status}, status
        results.append(analyze_text(text))

    return {"success": True, "data": results, "count": len(results)}, 200


def service_info() -> dict[str, Any]:
    return {
        "service": "言外之意 - 文本分析 API",
        "version": "1.0.0",
        "mode": "simulation" if SIMULATION_MODE else "real",
        "endpoints": {
            "/api/analyze": "POST - 分析单个文本",
            "/api/analyze/batch": "POST - 批量分析文本",
            "/api/health": "GET - 健康检查",
        },
    }


if Flask is not None:
    app = Flask(__name__)
    CORS(app)

    @app.route("/")
    def index():
        return jsonify(service_info())

    @app.route("/api/health")
    def health():
        return jsonify({"status": "healthy", "mode": service_info()["mode"]})

    @app.route("/api/analyze", methods=["POST"])
    def analyze():
        payload = request.get_json(silent=True) or {}
        body, status = handle_analyze_payload(payload)
        return jsonify(body), status

    @app.route("/api/analyze/batch", methods=["POST"])
    def batch_analyze():
        payload = request.get_json(silent=True) or {}
        body, status = handle_batch_payload(payload)
        return jsonify(body), status

else:
    app = None


class StdlibHandler(BaseHTTPRequestHandler):
    def _send_json(self, body: dict[str, Any], status: int = 200) -> None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self) -> None:
        self._send_json({})

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/":
            self._send_json(service_info())
        elif path == "/api/health":
            self._send_json({"status": "healthy", "mode": service_info()["mode"]})
        else:
            self._send_json({"success": False, "error": "Not found", "code": 404}, 404)

    def do_POST(self) -> None:
        try:
            length = int(self.headers.get("Content-Length", "0"))
            raw_body = self.rfile.read(length).decode("utf-8")
            payload = json.loads(raw_body or "{}")
        except Exception:
            self._send_json({"success": False, "error": "Invalid JSON", "code": 400}, 400)
            return

        path = urlparse(self.path).path
        if path == "/api/analyze":
            body, status = handle_analyze_payload(payload)
        elif path == "/api/analyze/batch":
            body, status = handle_batch_payload(payload)
        else:
            body, status = {"success": False, "error": "Not found", "code": 404}, 404

        self._send_json(body, status)

    def log_message(self, format: str, *args: Any) -> None:
        return


def run_stdlib_server(host: str = "127.0.0.1", port: int = 5000) -> None:
    server = ThreadingHTTPServer((host, port), StdlibHandler)
    print(f"API service running at http://{host}:{port}")
    print(f"Mode: {service_info()['mode']}")
    server.serve_forever()


if __name__ == "__main__":
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "5000"))
    if app is not None:
        app.run(host=host, port=port, debug=os.getenv("FLASK_DEBUG") == "1")
    else:
        run_stdlib_server(host, port)
