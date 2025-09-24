<center><h1>any2markdown</h1></center>

> implementation based on large models to convert any document to Markdown format


## Execution Flow
<img src="flow.png">

## Supported Conversion Formats

- `markdown -> markdown` √
- `txt -> markdown` √
- `image -> markdown` √
- `pdf(include image/table) -> markdown` √
- `docx -> markdown` √
- `xlsx -> markdown` (待完成)

> Note: PDFs may contain complex formats such as text + images + tables.

## Supported Models

- `Qwen`
- `Deepseek`
- More to be integrated...

## Environment Variables

### File Location
`any2markdown/.cutsom.env`

### Configuration Settings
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

ROOT_PREFIX: Web service prefix. Default: /v1/api

CHOOSE_LLM: Selected LLM provider. Options: [QWEN, DEEPSEEK]. Default: None

LLM Configuration:

[xx]_MODEL_NAME: Model name
[xx]_API_KEY: API key (not required for local models)
[xx]_BASE_URL: Base URL for model requests

CHOOSE_OCR: Selected OCR engine. Options: [MonkeyOCR]. Default: MonkeyOCR

OCR Configuration:

[xx]_BATCH_SIZE: Batch processing size
[xx]_DEPLOY_PATH: Deployment path for OCR engine
[xx]_EXEC_SCRIPT: Execution script for OCR
PARSER_SUCCESS_CALLBACK: Callback URL after successful parsing


## Deployment

> Deployment directory: /deploy

### Create Conda Environment
```shell
conda create -n any2markdown python=3.12 -y
conda activate any2markdown
```

### Clone Repository & Install Dependencies 
```shell
cd /deploy

git clone https://github.com/a572251465/any2markdown.git
cd any2markdown
pip install -r requirements.txt
```

### Install MonkeyOCR Engine

```shell
cd /deploy
git clone https://github.com/a572251465/MonkeyOCR-v1.git
```

- Project forked from Yuliang-Liu/MonkeyOCR
- Python 3.12 compatible
- Both projects must share the same Conda environment

### Configure Environment File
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
MonkeyOCR_DEPLOY_PATH=/deploy/MonkeyOCR-v1
MonkeyOCR_EXEC_SCRIPT=parse.py

## Callback URL 
PARSER_SUCCESS_CALLBACK=http://10.100.30.112:9999/callback
```

### Run Service

#### Development Mode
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

#### Production Mode
```bash
cd script
./start.sh
```

### Verify Service Status
```shell
C:\Users\Admin>curl localhost:8000/v1/api/try/ping
{"code":200,"message":"","status":true,"data":"pong"}
```

## Q&A
- Q: What happens if no large language model (LLM) is provided?
- A: The system uses LLMs for semantic restructuring (e.g., converting unstructured text to Markdown). Without an LLM, content will be returned directly without formatting optimization.