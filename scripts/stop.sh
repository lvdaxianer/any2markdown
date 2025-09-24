#!/bin/bash

cd $(dirname "$0")
cd ..
BASE_DIR=$(pwd)

PID=$(cat "$BASE_DIR/logs/server.pid")
kill -2 "$PID"
echo "p kll success."

ss -lantp | grep :8000