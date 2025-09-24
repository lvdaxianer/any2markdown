from loguru import logger

def do_print_parser_log(parser_name: str, parser_base_url: str):
    """
    打印解析器日志

    :param parser_name: 解析器名称
    :param parser_base_url: 解析基本URL
    """

    logger.info ( f">>> call function name: {parser_name}" )
    logger.info ( f">>> call function parser path: {parser_base_url}" )