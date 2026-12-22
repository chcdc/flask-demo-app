FROM python:3-alpine

LABEL maintainer="Carlos Carvalho <carlos@chcdc.com.br>"
LABEL version="2.0"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py entrypoint.sh ./

ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}
ENV PORT=5000
EXPOSE ${PORT}

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s \
  CMD python3 -c "import urllib.request,os; urllib.request.urlopen(f'http://127.0.0.1:{os.environ[\"PORT\"]}/health').read()" || exit 1

ENTRYPOINT ["/bin/sh","/app/entrypoint.sh"]
