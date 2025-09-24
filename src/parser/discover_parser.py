from typing import Dict, Any
from src.models import ParserTypeModel
from .markdown_parser import MarkdownParser
from .pdf_parser import PdfParser
from .txt_parser import TxtParser
from .image_parser import ImageParser
from .docx_parser import DocxParser
from .base_parser import BaseParser
from pathlib import Path
from langchain.tools import tool

## 文件映射解析器
file_mapping_parser: Dict[ParserTypeModel, type[BaseParser]] = {
    ParserTypeModel.md: MarkdownParser,
    ParserTypeModel.txt: TxtParser,
    ParserTypeModel.pdf: PdfParser,
    ParserTypeModel.jpg: ImageParser,
    ParserTypeModel.png : ImageParser ,
    ParserTypeModel.jpeg: ImageParser,
    ParserTypeModel.docx: DocxParser,
    ParserTypeModel.doc: DocxParser,
    }

@tool
def discover_parser(file_path: str, token: str) -> Any:
    """
    根据文件路径，识别出文件解析器，从而解析出 pdf 或是 markdown 或是 word中的内容
    返回文件中的内容

    :param file_path: 文件路径
    :param token: 请求token
    :return: 返回的结果
    """

    ## 文件后缀
    file_suffix = Path(file_path).suffix.lstrip(".")
    ## 通过 code 拿到枚举值
    status = ParserTypeModel.from_value(file_suffix)
    ## 拿到解析器
    current_parser = file_mapping_parser[status]

    ## 执行解析器
    current_parser_instance = current_parser(file_path=file_path, token=token)
    return current_parser_instance.parser()