from .base_parser import BaseParser
from src.decorator import proxy_parser
from src.utils import do_print_parser_log, move_file_to_dir
from typing import Union
from src.tools import txt_to_markdown_tool, image_to_txt_tool
from langchain_core.runnables import RunnableLambda

class ImageParser(BaseParser):
    """
    markdown 解析器
    """

    @proxy_parser
    def parser(self) -> Union[str, None]:
        """
        图片内容 parser方法

        :return: 返回实际的markdown内容
        """

        do_print_parser_log(ImageParser.__name__, self.file_path)

        process = (RunnableLambda(lambda x: x["input"]) |
                   RunnableLambda(lambda y: {"file_path": y}) |
                   image_to_txt_tool |
                   RunnableLambda(lambda z: {"input_data": z, "is_file": False}) |
                   txt_to_markdown_tool)
        return process.invoke({"input": move_file_to_dir(file_path=self.file_path)})