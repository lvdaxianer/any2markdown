from fastapi import APIRouter, BackgroundTasks
from src.models import ResponseModel, EnvEnumModel, ParserTypeModel, TokenVariableModel
from pydantic import BaseModel
from src.utils import is_file, get_env_or_default, response_parse_result
from src.parser import discover_parser
from loguru import logger
from datetime import datetime
import threading

## body 请求体
class PathModel(BaseModel):
    path: str

## 这里 构建单个实例
router = APIRouter()

def get_time() -> str:
    """
    获取时间

    Returns: 返回时分秒 年月日
    """
    now = datetime.now()
    formatted_time = now.strftime("%Y年%m月%d日 %H时%M分%S秒")

    return formatted_time

async def async_parse_file(file_path: str, token: str):
    """
    异步的形式解析文件

    :param file_path: 文件路径
    :param token: 文件凭证id
    """

    logger.info(f"pid: {threading.get_ident()}, 开始时间: {get_time()}")
    response = discover_parser.invoke({"file_path": file_path, "token": token})
    logger.info(f"pid: {threading.get_ident()}, 结束时间: {get_time()}")

    ## 解析失败的核心 日志
    if response is None:
        logger.error(f">>> token: {token}, file parse fail.")
    else:
        logger.info(f">>> token: {token}, parse result: {response}")

    response_parse_result(token=token, response=response)

@router.post("/to-markdown/{token}")
async def convert_markdown(item: PathModel, token: str, background_tasks: BackgroundTasks) -> 'ResponseModel':
    """
    通过 path路径 转换为markdown

    :param item: 传递的body
    :param token: 文档凭证
    :param background_tasks: 异步任务
    :returns: 'ResponseModel' 这里返回响应的body
    """

    if not item.path:
        return ResponseModel.fail(f"parser fail, body.path is empty.")
    if not is_file(item.path):
        return ResponseModel.fail(f"parser fail, {item.path} not found.")

    if not ParserTypeModel.contains_suffix(item.path):
        return ResponseModel.fail(f"parser fail, {item.path} not supported. but, support type is [{",".join(ParserTypeModel.all_values())}]")


    ## 开启异步解析
    background_tasks.add_task(async_parse_file, item.path, token=token)

    return ResponseModel.ok(data="async task started, please observe callback")