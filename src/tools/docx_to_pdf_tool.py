from langchain.tools import tool
from typing import Union
from src.utils import docx_convert_pdf, replace_slashes
from loguru import logger

@tool
def do_docx_to_pdf_tool(file_path: str, output_folder: str, token: str) -> Union[str, None]:
    """
    这是一个docx 转换 pdf 的tool

    :param file_path: 文件路径
    :param output_folder: 输出文件地址
    :param token: 请求的token

    :returns: str -> pdf地址, None -> 报错了
    """

    file_path = replace_slashes(text=file_path)
    output_folder = replace_slashes(text=output_folder)

    logger.debug(f">> call tool, name is {do_docx_to_pdf_tool.name}, params is file_path[{file_path}], output_folder[{output_folder}]")
    convert_status = docx_convert_pdf(
        input_path=file_path,
        output_path=output_folder,
        token=token
    )
    if not convert_status:
        return None

    return convert_status