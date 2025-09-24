from typing import Union
import sys
from pathlib import Path
import os
from loguru import  logger
from .get_file_real_name import do_get_file_real_name
from .do_response_parse_result import response_parse_result

def do_docx_convert_pdf(input_path: str, output_path: str, token: str) -> Union[str, None]:
    """
    docx 转换 pdf 的处理

    :param input_path: 输入 docx 路径
    :param output_path: 这是输出地址
    :param token: 请求的token
    :returns: str 输出地址 Node 异常情况
    """
    return to_win(input_path=input_path, output_path=output_path, token=token) if sys.platform.startswith("win") else to_linux(input_path=input_path, output_path=output_path, token=token)

def get_name(input_path: str) -> str:
    """获取文件名称"""

    path_str = Path(input_path)
    return path_str.name

def to_win(input_path: str, output_path: str, token: str) -> Union[str, None]:
    """进行 平台兼容 win"""
    from docx2pdf import convert

    try:
        convert(input_path=input_path, output_path=output_path)
        return os.path.join(output_path, f"{do_get_file_real_name(file_path=input_path)}.pdf")
    except Exception as e:
        logger.error(e)
        response_parse_result(token=token, error_message=str(e))
        return ""

def to_linux(input_path: str, output_path: str, token: str) -> str:
    """进行 平台兼容 ubuntu"""
    from .run_remote_script import do_run_remote_script

    try:
        do_run_remote_script(
            commands = [
                'libreoffice', '--headless', '--convert-to', 'pdf',
                '--outdir', output_path, input_path
            ]
        )

        return os.path.join(output_path, f"{do_get_file_real_name(file_path=input_path)}.pdf")
    except Exception as e:
        logger.error(e)
        response_parse_result(token=token, error_message=str(e))
        return ""