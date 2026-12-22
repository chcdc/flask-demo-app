# Python flask app for docker

### How to use

```sh
docker run -d -p 5000:5000 chcdc/flask-demo-app

$ curl localhost:5000
It's working!
You are 172.17.0.1
I'm localhost:5000
```


You can change the port, passing via env

e.g.:
```sh
docker run -d -e "PORT=2000" -p 2000:2000 chcdc/flask-demo-app
It's working!
You are 172.17.0.1
I'm localhost:2000
```

### Endpoints

| Path | Response |
|---|---|
| `/` | Client IP and host, as plain text |
| `/info` | JSON with container hostname, app version, client IP, host and scheme |
| `/headers` | JSON with the request headers. `Authorization`, `Proxy-Authorization`, `Cookie` and `X-Api-Key` are masked |
| `/health` | Liveness, always `200` |
| `/ready` | Readiness, `200` or `503` when `FAIL_READINESS=true` |
| `/delay/<seconds>` | Waits up to 10 seconds before responding |
| `/status/<code>` | Responds with the given status code, from 200 to 599 |

`/delay` and `/status` return `404` unless `ENABLE_FAULTS=true`. The app runs a single worker, so a request to `/delay` blocks all the others, including `/health`.

### Behind a proxy

By default the app ignores `X-Forwarded-For`, `X-Forwarded-Host` and `X-Forwarded-Proto`, because any client can forge them. Set `TRUSTED_PROXIES` to the number of proxies in front of the app to use these headers:

```sh
docker run -d -e "TRUSTED_PROXIES=1" -p 5000:5000 chcdc/flask-demo-app
```
