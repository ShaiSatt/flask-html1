#!/bin/sh
source .venv/bin/activate
export FLASK_APP=main
export FLASK_DEBUG=1
# Use port 8080 if $PORT is not set
PORT=${PORT:-8080}
python -m flask run --host=0.0.0.0 --port=$PORT
