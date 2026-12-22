import os
import socket
import time

from flask import Flask, Response, abort, jsonify, request
from werkzeug.middleware.proxy_fix import ProxyFix

MAX_DELAY_SECONDS = 10
MASKED_HEADERS = {'authorization', 'cookie', 'proxy-authorization', 'x-api-key'}


def env_flag(name: str) -> bool:
    return os.environ.get(name, '').lower() in {'1', 'true', 'yes'}


app = Flask(__name__)

trusted_proxies = int(os.environ.get('TRUSTED_PROXIES', '0'))
if trusted_proxies > 0:
    app.wsgi_app = ProxyFix(
        app.wsgi_app,
        x_for=trusted_proxies,
        x_host=trusted_proxies,
        x_proto=trusted_proxies,
    )


@app.route('/')
def show_address() -> Response:
    ip_address = request.remote_addr
    host = request.host
    return Response(
        f"It's working!\nYou are {ip_address}\nI'm {host}\n",
        mimetype='text/plain',
    )


@app.route('/health')
def health() -> Response:
    return Response("OK\n", mimetype='text/plain')


@app.route('/ready')
def ready() -> Response:
    if env_flag('FAIL_READINESS'):
        return Response("NOT READY\n", status=503, mimetype='text/plain')
    return Response("READY\n", mimetype='text/plain')


@app.route('/info')
def info() -> Response:
    return jsonify(
        hostname=socket.gethostname(),
        version=os.environ.get('APP_VERSION', 'dev'),
        client_ip=request.remote_addr,
        host=request.host,
        scheme=request.scheme,
    )


@app.route('/headers')
def headers() -> Response:
    return jsonify({
        name: '***' if name.lower() in MASKED_HEADERS else value
        for name, value in request.headers.items()
    })


@app.route('/delay/<int:seconds>')
def delay(seconds: int) -> Response:
    if not env_flag('ENABLE_FAULTS'):
        abort(404)
    if seconds > MAX_DELAY_SECONDS:
        abort(400, f"Maximum delay is {MAX_DELAY_SECONDS} seconds")
    time.sleep(seconds)
    return Response(f"Waited {seconds}s\n", mimetype='text/plain')


@app.route('/status/<int:code>')
def status(code: int) -> Response:
    if not env_flag('ENABLE_FAULTS'):
        abort(404)
    if not 200 <= code <= 599:
        abort(400, "Status code must be between 200 and 599")
    return Response(f"Status {code}\n", status=code, mimetype='text/plain')


if __name__ == '__main__':
    app.run()
