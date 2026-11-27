#!/usr/bin/env python3
"""
Loves Me, Loves Me Not — Interactive Viral Trend Web App in Python
Runs with Flask (if installed) or Python's built-in WSGI server (zero dependencies required!).
Supports custom URL parameters:
  ?from=YourName&to=CrushName&msg=Custom+final+message
"""

import json
import os
import random
from pathlib import Path
from urllib.parse import parse_qs

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "templates" / "index.html"


def get_flower_config(query_params: dict) -> dict:
    """
    Generate flower configuration.
    To guarantee we ALWAYS finish on "Loves me! ❤️" when alternating:
      Petal 1: Loves me 💖
      Petal 2: Loves me not 💔
      Petal 3: Loves me 💖
      ...
      Petal N (ODD number): Loves me! ❤️
    So an ODD number of petals (e.g. 9, 11, or 13) starting with "Loves me"
    ALWAYS ends on "Loves me! ❤️"!
    """
    odd_counts = [9, 11, 13]
    requested = query_params.get("petals", [None])[0]
    if requested and str(requested).isdigit():
        count = int(requested)
        if count % 2 == 0:
            count += 1  # Ensure odd so it always finishes on "Loves me!"
        count = max(5, min(21, count))
    else:
        count = random.choice(odd_counts)

    to_name = query_params.get("to", [""])[0].strip()
    from_name = query_params.get("from", [""])[0].strip()
    custom_msg = query_params.get("msg", [""])[0].strip()

    sequence = []
    for i in range(count):
        is_loves_me = (i % 2 == 0)
        is_last = (i == count - 1)
        if is_last:
            text = "HE/SHE LOVES ME!! ❤️✨" if not from_name else f"{from_name} LOVES YOU!! ❤️✨"
            status = "final_love"
        elif is_loves_me:
            text = "Loves me 💖"
            status = "love"
        else:
            text = "Loves me not 🥺"
            status = "not"
        sequence.append({
            "index": i,
            "isLovesMe": is_loves_me,
            "isLast": is_last,
            "text": text,
            "status": status,
        })

    return {
        "petalCount": count,
        "toName": to_name,
        "fromName": from_name,
        "customMsg": custom_msg,
        "sequence": sequence,
    }


def render_index(query_params: dict) -> bytes:
    html = TEMPLATE_PATH.read_text(encoding="utf-8")
    config = get_flower_config(query_params)
    html = html.replace("__INITIAL_CONFIG_JSON__", json.dumps(config))
    return html.encode("utf-8")


# Try using Flask if installed, otherwise provide a clean WSGI application
try:
    from flask import Flask, jsonify, request

    app = Flask(__name__)

    @app.route("/")
    def index():
        params = {k: [v] for k, v in request.args.items()}
        return render_index(params).decode("utf-8")

    @app.route("/api/flower")
    def api_flower():
        params = {k: [v] for k, v in request.args.items()}
        return jsonify(get_flower_config(params))

except ImportError:
    from wsgiref.simple_server import make_server

    def app(environ, start_response):
        path = environ.get("PATH_INFO", "/")
        query_params = parse_qs(environ.get("QUERY_STRING", ""))

        if path == "/api/flower":
            body = json.dumps(get_flower_config(query_params)).encode("utf-8")
            start_response(
                "200 OK",
                [
                    ("Content-Type", "application/json; charset=utf-8"),
                    ("Content-Length", str(len(body))),
                ],
            )
            return [body]

        body = render_index(query_params)
        start_response(
            "200 OK",
            [
                ("Content-Type", "text/html; charset=utf-8"),
                ("Content-Length", str(len(body))),
            ],
        )
        return [body]


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    print(f"🌸 Loves Me, Loves Me Not server running on http://0.0.0.0:{port}")
    try:
        from flask import Flask  # noqa: F401
        app.run(host="0.0.0.0", port=port, debug=False)
    except ImportError:
        from wsgiref.simple_server import make_server
        with make_server("0.0.0.0", port, app) as httpd:
            httpd.serve_forever()
