import os

from flask import Flask, Response, request
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)

trusted_proxies = int(os.environ.get('TRUSTED_PROXIES', '0'))
if trusted_proxies > 0:
    app.wsgi_app = ProxyFix(
        app.wsgi_app, x_for=trusted_proxies, x_host=trusted_proxies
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


if __name__ == '__main__':
    app.run()
