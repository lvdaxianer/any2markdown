from .base_parser import BaseParser
from src.decorator import proxy_parser
from src.utils import do_print_parser_log, get_random_file_name, sure_dir
from src.models import ConstantsEnumModel
from langchain_core.runnables import  RunnableLambda
from src.tools import pdf_to_image_tool, image_to_txt_tool, txt_to_markdown_tool
import os

class PdfParser(BaseParser):
    """
    pdf 解析器
    """

    @proxy_parser
    def parser(self) -> str:
        """
        pdf 解析器 parser方法

        returns: 以 markdown 文字的返回实际的pdf内容
        """

        do_print_parser_log(PdfParser.__name__, self.file_path)
        ## 输出文件
        output_folder = os.path.join(os.getcwd(), ConstantsEnumModel.TO_IMAGE_PARSER_DIR.value, get_random_file_name())
        sure_dir(output_folder)

        process = ((RunnableLambda(lambda x: x["input"]) |
                   RunnableLambda(lambda x: {"file_path": x, "output_folder": output_folder, "token": self.token})) |
                   pdf_to_image_tool |
                   RunnableLambda(lambda y: {"file_path": y, "token": self.token}) |
                   image_to_txt_tool |
                   RunnableLambda(lambda z: {"input_data": z, "is_file": False}) |
                   txt_to_markdown_tool)
        return process.invoke({"input": self.file_path})