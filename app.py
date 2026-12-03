#AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"

import os
from flask import Flask, jsonify, request

app = Flask(__name__)


def is_strong_password(password: str) -> bool:
    if len(password) < 8:
        return False
    if any(c.isspace() for c in password):
        return False
    if not any(not c.isalnum() for c in password):
        return False
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    if not has_upper or not has_digit:
        return False

    normalized = "".join(c.lower() for c in password if c.isalnum())
    for index in range(len(normalized) - 2):
        triple = normalized[index:index + 3]
        if all(c.isascii() and c.isalpha() for c in triple):
            first_step = ord(triple[1]) - ord(triple[0])
            second_step = ord(triple[2]) - ord(triple[1])
            if first_step == second_step and first_step in (1, -1):
                return False
        if all(c.isdigit() for c in triple):
            first_step = ord(triple[1]) - ord(triple[0])
            second_step = ord(triple[2]) - ord(triple[1])
            if first_step == second_step and first_step in (1, -1):
                return False

    keyboard_rows = ("qwertyuiop", "asdfghjkl", "zxcvbnm")
    for row in keyboard_rows:
        for sequence in (row, row[::-1]):
            for start in range(len(sequence) - 2):
                for end in range(start + 3, len(sequence) + 1):
                    if sequence[start:end] in normalized:
                        return False

    return True


@app.route("/health")
def health():
    # Read environment variable that will be injected securely later
    env_name = os.getenv("APP_ENV", "local")
    return jsonify({"status": "ok", "environment": env_name})


@app.route("/validate", methods=["POST"])
def validate():
    data = request.get_json() or {}
    pwd = data.get("password", "")
    return jsonify({"valid": is_strong_password(pwd)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
