"""脆弱性スキャンのデモ用アプリ。依存関係は意図的に古いバージョンに固定している。"""
from flask import Flask, jsonify, request
import requests
import yaml

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/parse-yaml")
def parse_yaml():
    data = yaml.safe_load(request.get_data(as_text=True))
    return jsonify(parsed=data)


@app.get("/zen")
def zen():
    resp = requests.get("https://api.github.com/zen", timeout=5)
    return jsonify(message=resp.text)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
