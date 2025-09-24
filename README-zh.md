<center><h1>any2markdown</h1></center>

> 基于大模型的实现，将 任意文档转换为markdown文档


## 执行流程
<img src="flow.png">

## 转换格式

- `markdown -> markdown` √
- `txt -> markdown` √
- `image -> markdown` √
- `pdf(include image/table) -> markdown` √
- `docx -> markdown` √
- `xlsx -> markdown` (待完成)

> 注：pdf中不是单纯的文字，而是文字+图片+表格等复杂格式。

## 支持的模型

- `Qwen`
- `Deepseek`
- 待集成更多...

## 环境变量 

### 文件位置
`any2markdown/.cutsom.env`

### 配置解析
```bash
ROOT_PREFIX=/v1/api

#CHOOSE_LLM=DEEPSEEK
CHOOSE_LLM=QWEN
## qwen
QWEN_MODEL_NAME=/models/Qwen/Qwen2___5-72B-Instruct-GPTQ-Int4
QWEN_BASE_URL=http://111.34.142.xx:8001/v1
## deepseek
DEEPSEEK_MODEL_NAME=deepseek-chat
DEEPSEEK_API_KEY=sk-xxxxec1fe1d42eaae15b192219c4bb3
DEEPSEEK_BASE_URL=/v1

CHOOSE_OCR=MonkeyOCR

## MonkeyOCR
MonkeyOCR_BATCH_SIZE=1
MonkeyOCR_DEPLOY_PATH=/deploy/MonkeyOCR
MonkeyOCR_EXEC_SCRIPT=parse.py

PARSE_MARKDOWN_CALLBACK=/
```

- `ROOT_PREFIX` web服务前缀. 例如: `curl http://xx/v1/api/yy`. 默认值: `/v1/api`
- `CHOOSE_LLM` 可以选择的聊天模型。例如：`QWEN`. 可选范围: [QWEN, DEEPSEEK]. 默认值: None

- 支持的聊天模型配置:
  - `[xx]_MODEL_NAME` 模型名称
  - `[xx]_API_KEY` 模型 api key. 如果不设置的话，默认是离线模型
  - `[xx]_BASE_URL` 模型请求基础路径

- `CHOOSE_OCR` 表示选择的OCR模型. 可选范围: [MonkeyOCR], 默认值: MonkeyOCR
- 支持的OCR模型的配置
  - `[xx]_BATCH_SIZE` OCR模型批量处理的个数
  - `[xx]_DEPLOY_PATH` OCR模型部署地址
  - `[xx]_EXEC_SCRIPT` OCR模型 执行的脚本
- `PARSER_SUCCESS_CALLBACK` 解析成功的回调，通过 server 服务解析成功了


## 部署

> 部署目录是: `/deploy`

### 创建 conda 环境
```shell
conda create -n any2markdown python=3.12 -y
conda activate any2markdown
```

### 克隆代码 && 注册依赖
```shell
cd /deploy

git clone https://github.com/a572251465/any2markdown.git
cd any2markdown
pip install -r requirements.txt
```

### 注册 MonkeyOCR 模型

```shell
cd /deploy
git clone https://github.com/a572251465/MonkeyOCR-v1.git
```

> 详细的注册过程中 可以参照 fork后 的地址：https://github.com/a572251465/MonkeyOCR-v1?tab=readme-ov-file#locally-install, 但是有几个注意点需要说明下：
> 1. 项目【MonkeyOCR-v1】 fork来自于 https://github.com/Yuliang-Liu/MonkeyOCR， 所以安装时 参照原来的也是可以的。
> 2. 在 MonkeyOCR 的官网中使用的是 python3.10, 但是使用 python3.12 也是可以的
> 3. 项目【any2markdown】 以及 OCR模型【MonkeyOCR】 必须在同一个conda环境中，因为有远程命令调用的 

### 配置 env 文件
```shell
vi .custom.env

## ----------------------------------------------------------
# choose offline qwen llm
CHOOSE_LLM=QWEN
QWEN_MODEL_NAME=/models/Qwen/Qwen2___5-72B-Instruct-GPTQ-Int4
QWEN_BASE_URL=http://222.34.142.99:8001/v1

## choose MonkeyOCR
CHOOSE_OCR=MonkeyOCR

## MonkeyOCR
MonkeyOCR_BATCH_SIZE=3
## 上述步骤 【注册 MonkeyOCR 模型】的代码克隆地址 例如：
MonkeyOCR_DEPLOY_PATH=/deploy/MonkeyOCR-v1
MonkeyOCR_EXEC_SCRIPT=parse.py

## 解析成功之后，通知地址
PARSER_SUCCESS_CALLBACK=http://10.100.30.112:9999/callback
```

### 启动命令

#### 开发环境
```bash
$ uv run fastapi dev
[0/1] Installing wheels...                                                                                                                                                                                                                                  warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 287ms

FastAPI   Starting development server 🚀
 
Searching for package file structure from directories with __init__.py files
module   🐍 main.py

code   Importing the FastAPI app object from the module with the following code:

from main import app

app   Using import string: main:app

server   Server started at http://127.0.0.1:8000
server   Documentation at http://127.0.0.1:8000/docs
```

#### 生产环境 
```bash
cd script
./start.sh
```

### 验证服务启动
```shell
C:\Users\Admin>curl localhost:8000/v1/api/try/ping
{"code":200,"message":"","status":true,"data":"pong"}
```

### 如何访问接口

服务一旦部署之后，就可以访问地址：http://xx:8000/docs. 例如:

#### 转换服务
```shell
curl -X 'POST' \
  'http://localhost:8000/v1/api/convert/to-markdown/111' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "path": "1111"
}'
```
- `/convert/to-markdown/{token}` 表示文件标识
- `{path: "xxx"}` 表示文件地址

## Q&A
- question: 如果不提供大模型的话，会怎么样呢？？？
- answer: 其实程序内部，是利用大模型进行语义化分析的，因为txt 不是 markdown，语义化不明显，所以需要大模型调整结构，但是，如果不提供大模型的话，也是可以的。我们将其内容直接返回了


