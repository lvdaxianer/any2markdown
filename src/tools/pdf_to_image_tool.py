from langchain.tools import tool
from typing import Union
from src.utils import do_is_exist_path, do_pdf_convert_image, replace_slashes
from loguru import logger

@tool
def do_pdf_to_image_tool(file_path: str, output_folder: str, token: str) -> Union[str, None]:
    """
    这是一个pdf 转换 image 的tool

    :param file_path: 文件路径
    :param output_folder: 输出文件地址
    :param token: 表示请求 token

    :returns: str -> 图片目录, None -> 报错了
    """

    file_path = replace_slashes(text=file_path)
    output_folder = replace_slashes(text=output_folder)

    logger.debug(f">> call tool, name is {do_pdf_to_image_tool.name}, params is file_path[{file_path}], output_folder[{output_folder}]")
    if not file_path:
        logger.error(f"exec tool >> {do_pdf_to_image_tool.name}, transfer param is empty")
        return None

    if not do_is_exist_path(file_path):
        return None

    convert_status = do_pdf_convert_image(
        pdf_path=file_path,
        output_folder=output_folder,
        token=token
    )
    if not convert_status:
        return None

    return output_folder