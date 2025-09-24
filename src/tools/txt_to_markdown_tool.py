from langchain.tools import tool
from src.utils import get_text
from langchain_core.runnables import RunnableLambda
from src.llm import binding_chat_runnable
from typing import Union
from loguru import  logger

@tool
def do_txt_to_markdown_tool(input_data: str, is_file = True) -> Union[str, None]:
    """
    文本转换工具，将 txt 转换为 markdown内容

    :param input_data: 文件路径
    :param is_file: 是否是文件
    :return: 返回读取到的内容
    """

    logger.debug ( f">> call tool, name is {do_txt_to_markdown_tool.name}, params is input_data[{input_data}],is_file[{is_file}]" )
    if not input_data:
        return input_data

    ## 1. 获取文件内容
    content = input_data
    if is_file:
        content = get_text(file_path=input_data)
        if content is None:
            return content


    response = content

    try:
        ## 执行 llm process
        process = RunnableLambda ( lambda x : { "input" : x } ) | binding_chat_runnable ( )
        return process.invoke({"input": content})
    except Exception as e:
        logger.error(f">> {e}")
        return response