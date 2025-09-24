from enum import Enum

class EnvEnumModel(Enum):
    """
    环境配置相关的 枚举类型
    """
    ROOT_PREFIX = "ROOT_PREFIX"
    LOG_LEVEL = "LOG_LEVEL"

    ## 表示选择的模型
    CHOOSE_LLM = "CHOOSE_LLM"

    ## llm suffix
    MODEL_NAME = "MODEL_NAME"
    API_KEY = "API_KEY"
    BASE_URL = "BASE_URL"

    ## ocr
    CHOOSE_OCR = "CHOOSE_OCR"
    DEPLOY_PATH = "DEPLOY_PATH"
    EXEC_SCRIPT= "EXEC_SCRIPT"
    CUDA_VISIBLE_DEVICES="CUDA_VISIBLE_DEVICES"

    ## 解析成功之后回调
    PARSER_SUCCESS_CALLBACK = "PARSER_SUCCESS_CALLBACK"

