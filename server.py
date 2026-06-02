"""Flask server exposing the emotion detection application.

Also includes a helper to run static code analysis (pylint).
"""
from typing import Tuple
import subprocess

from flask import Flask, jsonify, request

from emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/detect", methods=("POST",))
def detect():
    """HTTP endpoint to detect emotions from JSON payload.

    Expects JSON `{"text": "..."}`. Returns 400 for blank input.
    """
    payload = request.get_json(silent=True) or {}
    text = payload.get("text") if isinstance(payload, dict) else None
    result = emotion_detector(text)
    if isinstance(result, dict) and result.get("status") == 400:
        return jsonify({"error": result.get("error", "Bad Request")}), 400
    return jsonify(result)


def run_static_analysis() -> Tuple[int, str]:
    """Run pylint against this module and return (exit_code, output).

    This function demonstrates static analysis execution for the task.
    """
    try:
        completed = subprocess.run(
            ["pylint", "server.py"], check=False, capture_output=True, text=True
        )
    except FileNotFoundError:
        return 1, "pylint not installed"
    return completed.returncode, completed.stdout + "\n" + completed.stderr


if __name__ == "__main__":
    print("Starting Flask server (for testing use run_static_analysis())")
