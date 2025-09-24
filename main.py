from fastapi import FastAPI
from dotenv import load_dotenv
from src.models import EnvEnumModel
from src.routes import mount_routes
from src.middlewares import mount_middlewares
from src.utils import init_server, get_env_or_default
from loguru import logger

load_dotenv(override=True, dotenv_path=".custom.env")
init_server()

app = FastAPI(
    version="0.0.1",
    title="web service",
    description="[any to markdown] web service",
    root_path=get_env_or_default(EnvEnumModel.ROOT_PREFIX.value)
)

## 挂载 子页面的路由
mount_routes(app=app)
## 挂载 中间件
mount_middlewares(app=app)

## 打印定义的路由
for route in app.routes:
    logger.info(
        f"Path: {get_env_or_default(EnvEnumModel.ROOT_PREFIX.value)}{route.path}, Allow Methods: {route.methods}"
    )