from flask import Flask, request
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_host=1)


@app.route('/')
def show_address():
    ip_address = request.remote_addr
    host = request.host
    return f"It's working!\nYou are {ip_address}\nI'm {host}\n"


@app.route('/health')
def health():
    return "OK\n"


if __name__ == '__main__':
    app.run()

