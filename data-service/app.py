import time
from urllib.request import urlopen
from flask import Flask, jsonify

app = Flask(__name__)


@app.after_request
def allow_frontend(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response


@app.get("/health")
def health():
    return jsonify(status="data-ok")


if __name__ == "__main__":
    for attempt in range(10):
        try:
            with urlopen("http://auth-service:5100/health", timeout=2) as response:
                print("auth-service:", response.read().decode(), flush=True)
            break
        except OSError as error:
            print(f"auth-service недоступен: {error}", flush=True)
            if attempt < 9:
                time.sleep(2)

    app.run(host="0.0.0.0", port=5100)
