#!/bin/bash

## 执行脚本的 PATH
cd "$(dirname "$0")"
cd ..
BASE_PWD=$(pwd)

# 定义默认值（可选）
DEFAULT_HOST="0.0.0.0"
DEFAULT_PORT=8000

## 日志目录
LOG_DIR="$BASE_PWD/logs"
# 创建日志目录
mkdir -p "$LOG_DIR" || { echo "无法创建日志目录"; exit 1; }

# 使用环境变量或默认值
HOST="${WEB_SERVER_HOST:-$DEFAULT_HOST}"
PORT="${WEB_SERVER_PORT:-$DEFAULT_PORT}"

# 检查依赖项
if ! command -v uvicorn &> /dev/null; then
  echo "错误：未找到 uvicorn，请先安装 FastAPI：pip install fastapi uvicorn"
  exit 1
fi

# 检查 main.py 和应用对象
if [ ! -f "main.py" ]; then
  echo "错误：当前目录未找到 main.py 文件"
  exit 1
fi

# 启动 Uvicorn 服务器并在后台运行
echo "启动 Uvicorn 服务（后台模式）：host=$HOST, port=$PORT"
uvicorn main:app \
  --host "$HOST" \
  --port "$PORT" \
  --no-server-header \
  --log-level debug > "$LOG_DIR/server.log" 2>&1 &

# 获取并存储进程PID
echo $! > "$LOG_DIR/server.pid"
echo "服务已在后台运行，PID: $!，日志输出到 $LOG_DIR/server.log"