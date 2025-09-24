from pdf2image import convert_from_path
import sys
import os
import time
from loguru import logger
from .do_response_parse_result import response_parse_result

def do_pdf_convert_image(pdf_path: str, output_folder: str, token: str) -> bool:
    """
    pdf转换image工具方法

    :param pdf_path: pdf地址
    :param output_folder: 输出文件夹
    :param token: 请求的token

    :return: True 转换成功 反之，转换失败
    """

    start_time = time.time()
    logger.debug("pdf2image start: pdf_path={}, output_folder={}", pdf_path, output_folder)

    try:
        if sys.platform.startswith("win"):
            poppler_path = os.path.join(os.getcwd(), "poppler", "Library", "bin")

            convert_from_path(
                pdf_path=pdf_path,
                dpi=50,
                output_folder=output_folder,
                poppler_path=poppler_path,
                fmt="jpg"
            )
        else:
            convert_from_path(
                pdf_path=pdf_path,
                dpi=50,
                output_folder=output_folder,
                fmt="jpg"
            )

        return True
    except RuntimeError as e:
        response_parse_result(token=token, error_message=str(e))
        return False

    finally:
        logger.debug("pdf2image end: spend_time={}s", time.time() - start_time)
