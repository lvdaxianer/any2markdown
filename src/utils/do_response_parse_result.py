import requests
from loguru import logger
from .do_get_env_or_default import get_env_or_default
from src.models import EnvEnumModel


def response_parse_result(token: str, response = None, error_message = ""):
    """
    响应解析结果

    Args:
        error_message: 错误的消息 只有失败的时候，这个值才会有值的
        token: 唯一的token值
        response: 表示相应结果 如果存在值的话，表示成功了 反之 就是失败了
    """

    markdown_callback_path = get_env_or_default(EnvEnumModel.PARSER_SUCCESS_CALLBACK.value)

    try:
        req = requests.post(
            markdown_callback_path,
            json = {"token": token, "content": response, "status": "1" if response else "2", "message": error_message},
        )
        logger.info(
            f">>> token: {token}, file parse success and reqeust send success. response code: {req.status_code}, response body: {req.text}")

    except requests.exceptions.RequestException as e:
        logger.error(f">>> token: {token}, request exception: {e}")