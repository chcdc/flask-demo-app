#!/usr/bin/env sh
set -e

exec gunicorn --bind 0.0.0.0:${PORT} main:app
